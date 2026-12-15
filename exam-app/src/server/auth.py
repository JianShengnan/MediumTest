# -*- coding: utf-8 -*-
"""口令哈希（PBKDF2-HMAC-SHA256）与 opaque 会话令牌。标准库实现，无第三方依赖。"""
from __future__ import annotations

import hashlib
import hmac
import secrets
from datetime import datetime, timedelta, timezone

PBKDF2_ITERATIONS = 100_000
TOKEN_TTL_DAYS = 30


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), PBKDF2_ITERATIONS)
    return f"pbkdf2${PBKDF2_ITERATIONS}${salt}${dk.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        _, iters, salt, expected = stored.split("$")
        dk = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), int(iters))
        return hmac.compare_digest(dk.hex(), expected)
    except (ValueError, TypeError):
        return False


def new_token() -> str:
    return secrets.token_urlsafe(32)


def token_expiry() -> str:
    return (datetime.now(timezone.utc) + timedelta(days=TOKEN_TTL_DAYS)).isoformat()


def validate_login(login: str, password: str) -> str | None:
    """注册/登录入参校验，返回错误信息或 None。"""
    if not login or not password:
        return "账号与密码不能为空"
    is_email = "@" in login
    if is_email and (len(login) > 254 or login.startswith("@") or login.endswith("@")):
        return "邮箱格式不正确"
    if not is_email and (not login.isdigit() or len(login) != 11):
        return "手机号需为 11 位数字"
    if len(password) < 8:
        return "密码至少 8 位"
    return None
