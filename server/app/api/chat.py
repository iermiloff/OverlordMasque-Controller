from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, Request, status
from pydantic import BaseModel, Field
from sqlalchemy import delete, desc, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from ..db import get_session
from ..deps import get_current_user, require_admin
from ..models import ChatMessage, SystemSetting, User
from ..provisioning import is_entitled, load_links

router = APIRouter(prefix="/api/v1/chat", tags=["chat"])


class ChatSendIn(BaseModel):
    text: str = Field(min_length=1, max_length=1000)


async def _ensure_chat_access(session: AsyncSession, user: User, for_write: bool = False) -> None:
    if user.is_admin:
        return
    if for_write and user.chat_banned:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Вам ограничена отправка сообщений в чате администратором",
        )
    links = await load_links(session, user.id)
    used = sum(l.up + l.down for l in links)
    if not is_entitled(user, used):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Чат доступен только пользователям с активной подпиской",
        )


async def _rotate_chat(session: AsyncSession) -> None:
    days_row = await session.scalar(select(SystemSetting).where(SystemSetting.key == "chat_retention_days"))
    max_row = await session.scalar(select(SystemSetting).where(SystemSetting.key == "chat_max_messages"))

    retention_days = int(days_row.value) if days_row and days_row.value.isdigit() else 30
    max_messages = int(max_row.value) if max_row and max_row.value.isdigit() else 500

    if retention_days > 0:
        cutoff = datetime.now(timezone.utc) - timedelta(days=retention_days)
        await session.execute(delete(ChatMessage).where(ChatMessage.created_at < cutoff))

    if max_messages > 0:
        keep_ids = (
            await session.scalars(
                select(ChatMessage.id).order_by(desc(ChatMessage.id)).limit(max_messages)
            )
        ).all()
        if keep_ids:
            await session.execute(delete(ChatMessage).where(ChatMessage.id.not_in(keep_ids)))


@router.get("/messages")
async def get_messages(
    limit: int = 100,
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session),
):
    await _ensure_chat_access(session, user, for_write=False)
    rows = (
        await session.scalars(
            select(ChatMessage).order_by(desc(ChatMessage.id)).limit(min(limit, 200))
        )
    ).all()
    rows.reverse()

    # Подтягиваем статус бана авторов для отображения кнопки в интерфейсе админа
    banned_ids: set[int] = set()
    if user.is_admin and rows:
        user_ids = {r.user_id for r in rows}
        banned_ids = set(
            (await session.scalars(select(User.id).where(User.id.in_(user_ids), User.chat_banned.is_(True)))).all()
        )

    return {
        "can_write": user.is_admin or not user.chat_banned,
        "items": [
            {
                "id": m.id,
                "user_id": m.user_id,
                "login": m.sender_login,
                "is_admin": m.is_admin,
                "is_banned": m.user_id in banned_ids,
                "text": m.text,
                "created_at": m.created_at.isoformat(),
            }
            for m in rows
        ],
    }


@router.post("/messages")
async def send_message(
    body: ChatSendIn,
    request: Request,
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session),
):
    await _ensure_chat_access(session, user, for_write=True)

    if not user.is_admin:
        redis = request.app.state.redis
        rl_key = f"chat_rl:{user.id}"
        if await redis.exists(rl_key):
            raise HTTPException(status.HTTP_429_TOO_MANY_REQUESTS, "Не отправляйте сообщения так часто")
        await redis.setex(rl_key, 2, "1")

    clean_text = body.text.strip()
    if not clean_text:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Пустое сообщение")

    msg = ChatMessage(
        user_id=user.id,
        sender_login=user.login,
        is_admin=user.is_admin,
        text=clean_text,
    )
    session.add(msg)
    await session.commit()
    await _rotate_chat(session)
    await session.commit()
    return {"ok": True, "id": msg.id}


@router.delete("/messages/{msg_id}")
async def delete_message(
    msg_id: int,
    _: User = Depends(require_admin),
    session: AsyncSession = Depends(get_session),
):
    await session.execute(delete(ChatMessage).where(ChatMessage.id == msg_id))
    await session.commit()
    return {"ok": True}


@router.post("/ban/{target_user_id}")
async def ban_user_in_chat(
    target_user_id: int,
    purge: bool = True,
    admin: User = Depends(require_admin),
    session: AsyncSession = Depends(get_session),
):
    if target_user_id == admin.id:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Нельзя забанить самого себя")
    target = await session.get(User, target_user_id)
    if not target:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Пользователь не найден")

    target.chat_banned = True
    if purge:
        await session.execute(delete(ChatMessage).where(ChatMessage.user_id == target_user_id))
    await session.commit()
    return {"ok": True}


@router.delete("/ban/{target_user_id}")
async def unban_user_in_chat(
    target_user_id: int,
    _: User = Depends(require_admin),
    session: AsyncSession = Depends(get_session),
):
    await session.execute(update(User).where(User.id == target_user_id).values(chat_banned=False))
    await session.commit()
    return {"ok": True}

