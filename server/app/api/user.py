import secrets
import json
import secrets
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response, status
from fastapi.responses import JSONResponse, PlainTextResponse
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from ..config import settings as env_settings
from ..db import get_session
from ..deps import current_user, rate_limit
from ..models import Device, Plan, RefreshToken, Setting, User
from ..provisioning import is_entitled, load_links
from ..security import decrypt
from ..models import Setting, User
from ..config import settings as env_settings

router = APIRouter(prefix="/api/v1", tags=["user"])

import base64
import json
import secrets
from urllib.parse import quote

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response, status
from fastapi.responses import JSONResponse, PlainTextResponse
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession


@router.get("/sub/{sub_token}")
async def public_json_subscription(
    sub_token: str,
    fmt: str = Query("uri", alias="format"),
    session: AsyncSession = Depends(get_session),
):
    user = await session.scalar(select(User).where(User.sub_token == sub_token))
    if not user:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Подписка не найдена")

    links = await load_links(session, user.id)
    up_total = sum(l.up for l in links)
    down_total = sum(l.down for l in links)
    used_total = up_total + down_total
    active = is_entitled(user, used_total)

    expire_ts = int(user.expires_at.timestamp()) if user.expires_at else 0
    headers = {
        "Subscription-Userinfo": (
            f"upload={up_total}; download={down_total}; "
            f"total={user.traffic_limit_bytes}; expire={expire_ts}"
        ),
        "Profile-Title": "OverlordMasque Online",
        "Profile-Update-Interval": "6",
        "Cache-Control": "no-store",
    }

    active_links = [l for l in links if active and l.node.enabled and l.synced]
    active_links.sort(key=lambda l: (l.node.is_backup, l.node.priority, l.node.id))

    def clean_host(raw: str) -> str:
        return raw.replace("https://", "").replace("http://", "").strip("/")

    # Вариант 1: Полный Xray JSON-массив (?format=json) с правильным Basic Auth в masqueSettings.headers
    if fmt == "json":
        xray_profiles = []
        for l in active_links:
            host = clean_host(l.node.public_domain)
            secret = decrypt(l.node_password_enc)
            basic_token = base64.b64encode(f"{l.xui_email}:{secret}".encode("utf-8")).decode("ascii")
            xray_profiles.append({
                "remarks": l.node.name,
                "log": {"loglevel": "warning"},
                "inbounds": [
                    {
                        "tag": "socks",
                        "port": 10808,
                        "listen": "127.0.0.1",
                        "protocol": "socks",
                        "settings": {"auth": "noauth", "udp": True},
                        "sniffing": {"enabled": True, "destOverride": ["http", "tls", "quic"]},
                    }
                ],
                "outbounds": [
                    {
                        "tag": "proxy",
                        "protocol": "masque",
                        "settings": {
                            "address": host,
                            "port": l.node.public_port,
                            "remoteDNS": ["1.1.1.1", "1.0.0.1"],
                        },
                        "streamSettings": {
                            "network": "masque",
                            "security": "tls",
                            "tlsSettings": {
                                "serverName": host,
                                "alpn": ["h3"],
                            },
                            "masqueSettings": {
                                "host": host,
                                "path": "/",
                                "headers": {
                                    "Authorization": f"Basic {basic_token}",
                                },
                            },
                        },
                    },
                    {"tag": "direct", "protocol": "freedom"},
                    {"tag": "block", "protocol": "blackhole"},
                ],
                "routing": {
                    "domainStrategy": "AsIs",
                    "rules": [],
                },
            })
        return JSONResponse(content=xray_profiles, headers=headers)

    # Вариант 2 (по умолчанию): Base64-список нативных URI masque:// для v2rayNG
    uris = []
    for l in active_links:
        host = clean_host(l.node.public_domain)
        secret = decrypt(l.node_password_enc)
        remark = quote(l.node.name)
        basic_token = base64.b64encode(f"{l.xui_email}:{secret}".encode("utf-8")).decode("ascii")
        headers_json = quote(json.dumps({"Authorization": f"Basic {basic_token}"}, separators=(",", ":")))
        # userInfo оставляем пустым (чтобы v2rayNG не включал режим Cloudflare WARP),
        # а Basic-авторизацию передаём через query-параметр headers
        query = f"alpn=h3&sni={quote(host)}&host={quote(host)}&path=%2F&headers={headers_json}"
        uris.append(f"masque://@{host}:{l.node.public_port}?{query}#{remark}")

    b64_body = base64.b64encode("\n".join(uris).encode("utf-8")).decode("ascii")
    return PlainTextResponse(content=b64_body, headers=headers)

@router.post("/me/sub-token/rotate")
async def rotate_sub_token(
    user: User = Depends(current_user),
    session: AsyncSession = Depends(get_session),
):
    user.sub_token = secrets.token_urlsafe(24)
    await session.commit()
    return {"sub_token": user.sub_token}


@router.get("/me", dependencies=[rate_limit("me", 30, 60)])
async def get_me(user: User = Depends(current_user), session: AsyncSession = Depends(get_session)):
    links = await load_links(session, user.id)
    used = sum(l.up + l.down for l in links)
    entitled = is_entitled(user, used)
    devices = list(
        (
            await session.scalars(
                select(Device).where(Device.user_id == user.id).order_by(Device.last_seen_at.desc())
            )
        ).all()
    )

    return {
        "id": user.id,
        "login": user.login,
        "sub_token": user.sub_token,
        "is_admin": user.is_admin,
        "active": entitled,
        "expires_at": user.expires_at.isoformat() if user.expires_at else None,
        "traffic_used": used,
        "traffic_limit": user.traffic_limit_bytes,
        "max_devices": user.max_devices,
        "routes_revision": user.routes_revision,
        "nodes": [
            {
                "node_id": l.node_id,
                "name": l.node.name,
                "protocol": l.node.protocol,
                "is_backup": l.node.is_backup,
                "up": l.up,
                "down": l.down,
            }
            for l in links
        ],
        "devices": [
            {
                "id": d.id,
                "device_id": d.device_id,
                "device_name": d.device_name,
                "platform": d.platform,
                "last_seen_at": d.last_seen_at.isoformat(),
            }
            for d in devices
        ],
    }


@router.delete("/me/devices/{device_row_id}", dependencies=[rate_limit("dev_del", 15, 60)])
async def delete_device(
    device_row_id: int,
    user: User = Depends(current_user),
    session: AsyncSession = Depends(get_session),
):
    dev = await session.get(Device, device_row_id)
    if dev is None or dev.user_id != user.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Устройство не найдено")

    await session.execute(
        delete(RefreshToken).where(
            RefreshToken.user_id == user.id, RefreshToken.device_id == dev.device_id
        )
    )
    await session.delete(dev)
    await session.commit()
    return {"ok": True}


@router.get("/routes", dependencies=[rate_limit("routes", 30, 60)])
async def get_routes(
    request: Request,
    response: Response,
    user: User = Depends(current_user),
    session: AsyncSession = Depends(get_session),
):
    links = await load_links(session, user.id)
    used = sum(l.up + l.down for l in links)
    entitled = is_entitled(user, used)

    etag = f'"u{user.id}-r{user.routes_revision}-e{int(entitled)}"'
    if request.headers.get("if-none-match") == etag:
        return Response(status_code=status.HTTP_304_NOT_MODIFIED, headers={"ETag": etag})

    response.headers["ETag"] = etag

    if not entitled:
        return {
            "active": False,
            "revision": user.routes_revision,
            "expires_at": user.expires_at.isoformat() if user.expires_at else None,
            "routes": [],
        }

    active_links = [l for l in links if l.synced and l.node.enabled]
    active_links.sort(key=lambda l: (l.node.is_backup, l.node.priority, l.node.id))

    routes = [
        {
            "id": l.node.id,
            "name": l.node.name,
            "protocol": l.node.protocol,
            "is_backup": l.node.is_backup,
            "priority": l.node.priority,
            "domain": l.node.public_domain,
            "port": l.node.public_port,
            "user": l.xui_email,
            "password": decrypt(l.node_password_enc),
        }
        for l in active_links
    ]

    return {
        "active": True,
        "revision": user.routes_revision,
        "expires_at": user.expires_at.isoformat() if user.expires_at else None,
        "routes": routes,
    }


@router.get("/plans", dependencies=[rate_limit("plans", 30, 60)])
async def list_plans(session: AsyncSession = Depends(get_session)):
    plans = (await session.scalars(select(Plan).where(Plan.active.is_(True)).order_by(Plan.price.asc()))).all()
    return [
        {
            "id": p.id,
            "title": p.title,
            "days": p.days,
            "traffic_gb": p.traffic_gb,
            "price": float(p.price),
        }
        for p in plans
    ]

@router.get("/settings")
async def get_user_settings(session: AsyncSession = Depends(get_session)):
    # Получаем настройки из БД
    db_settings = {s.key: s.value for s in (await session.scalars(select(Setting))).all()}
    
    # Формируем ответ, приоритет у БД, затем .env
    return {
        "download_win": db_settings.get("download_win", env_settings.download_win),
        "download_android": db_settings.get("download_android", env_settings.download_android),
        "download_linux": db_settings.get("download_linux", env_settings.download_linux),
    }
