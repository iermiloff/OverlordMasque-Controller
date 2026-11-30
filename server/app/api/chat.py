from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends, HTTPException, Request, status
from pydantic import BaseModel, Field
from sqlalchemy import delete, desc, select
from sqlalchemy.ext.asyncio import AsyncSession

from ..db import get_session
from ..deps import get_current_user, require_admin
from ..models import ChatMessage, SystemSetting, User
from ..provisioning import is_entitled, load_links

router = APIRouter(prefix="/api/v1/chat", tags=["chat"])


class ChatSendIn(BaseModel):
    text: str = Field(min_length=1, max_length=1000)


async def _ensure_chat_access(session: AsyncSession, user: User) -> None:
    if user.is_admin:
        return
    links = await load_links(session, user.id)
    used = sum(l.up + l.down for l in links)
    if not is_entitled(user, used):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Чат доступен только пользователям с активной подпиской",
        )


async def _rotate_chat(session: AsyncSession) -> None:
    # Читаем настройки ротации из SystemSetting (по умолчанию: 30 дней и 500 сообщений)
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
    await _ensure_chat_access(session, user)
    rows = (
        await session.scalars(
            select(ChatMessage).order_by(desc(ChatMessage.id)).limit(min(limit, 200))
        )
    ).all()
    rows.reverse()
    return [
        {
            "id": m.id,
            "login": m.sender_login,
            "is_admin": m.is_admin,
            "text": m.text,
            "created_at": m.created_at.isoformat(),
        }
        for m in rows
    ]


@router.post("/messages")
async def send_message(
    body: ChatSendIn,
    request: Request,
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session),
):
    await _ensure_chat_access(session, user)

    # Антиспам через Redis (1 сообщение в 2 сек)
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
