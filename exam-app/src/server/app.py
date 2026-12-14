# -*- coding: utf-8 -*-
"""exam-app 服务端：账号体系与多端云同步（PRD FR-5 / §6.2）。

启动：uvicorn app:app --port 8787（在 exam-app/src/server 目录）
数据：SQLite（EXAM_APP_DB 环境变量可覆盖路径）
"""
from __future__ import annotations

import os
import sys
from datetime import datetime, timezone

from fastapi import Cookie, FastAPI, HTTPException, Response
from pydantic import BaseModel, Field

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from auth import hash_password, new_token, token_expiry, validate_login, verify_password  # noqa: E402
from db import Database  # noqa: E402
from merge_rules import (  # noqa: E402
    MISTAKE_TS,
    RECITE_TS,
    REVIEW_TS,
    dedupe_events,
    merge_keep_latest,
    merge_union,
)

DB_PATH = os.environ.get("EXAM_APP_DB", os.path.join(os.path.dirname(__file__), "exam_app.db"))
COOKIE_NAME = "ea_session"


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class RegisterIn(BaseModel):
    login: str = Field(description="邮箱或 11 位手机号")
    password: str


class LoginIn(BaseModel):
    login: str
    password: str


class SyncPushIn(BaseModel):
    events: list[dict] = []
    review: dict[str, dict] = {}
    recite: dict[str, dict] = {}
    mistakes: dict[str, dict] = {}
    favorites: dict[str, bool] = {}


def create_app(db_path: str | None = None, secure_cookie: bool | None = None) -> FastAPI:
    db = Database(db_path or DB_PATH)
    # 生产默认 secure=True（HTTPS）；本地 http 部署或测试时置 False
    if secure_cookie is None:
        secure_cookie = os.environ.get("EXAM_APP_INSECURE_COOKIE", "") != "1"
    app = FastAPI(title="exam-app server", version="0.1.0")

    def require_user(ea_session: str | None) -> int:
        if not ea_session:
            raise HTTPException(401, "未登录")
        row = db.user_by_token(ea_session)
        if not row:
            raise HTTPException(401, "会话无效或已过期")
        return int(row["id"])

    def set_session(response: Response, user_id: int) -> None:
        token = new_token()
        db.save_token(token, user_id, token_expiry())
        response.set_cookie(
            COOKIE_NAME, token,
            httponly=True, samesite="lax", secure=secure_cookie, max_age=30 * 24 * 3600,
        )

    @app.get("/api/health")
    def health() -> dict:
        return {"ok": True, "time": now_iso()}

    @app.post("/api/register")
    def register(body: RegisterIn, response: Response) -> dict:
        err = validate_login(body.login, body.password)
        if err:
            raise HTTPException(400, err)
        if db.find_user_by_login(body.login):
            raise HTTPException(409, "账号已存在")
        field = "email" if "@" in body.login else "phone"
        user_id = db.create_user(
            email=body.login if field == "email" else None,
            phone=body.login if field == "phone" else None,
            password_hash=hash_password(body.password),
            created_at=now_iso(),
        )
        set_session(response, user_id)
        return {"user_id": user_id, "login": body.login}

    @app.post("/api/login")
    def login(body: LoginIn, response: Response) -> dict:
        row = db.find_user_by_login(body.login)
        if not row or not verify_password(body.password, row["password_hash"]):
            raise HTTPException(401, "账号或密码错误")
        set_session(response, int(row["id"]))
        return {"user_id": int(row["id"]), "login": body.login}

    @app.post("/api/logout")
    def logout(response: Response, ea_session: str | None = Cookie(default=None, alias=COOKIE_NAME)) -> dict:
        response.delete_cookie(COOKIE_NAME)
        return {"ok": True}

    @app.get("/api/me")
    def me(ea_session: str | None = Cookie(default=None, alias=COOKIE_NAME)) -> dict:
        user_id = require_user(ea_session)
        row = db.user_by_id(user_id)
        return {"user_id": user_id, "email": row["email"], "phone": row["phone"]}

    @app.post("/api/sync/push")
    def sync_push(
        body: SyncPushIn, ea_session: str | None = Cookie(default=None, alias=COOKIE_NAME)
    ) -> dict:
        user_id = require_user(ea_session)
        adopted = {"events": 0, "review": 0, "recite": 0, "mistakes": 0, "favorites": 0}

        # 事件：幂等追加
        fresh = dedupe_events(db.existing_event_ids(user_id), body.events)
        db.insert_events(user_id, fresh)
        adopted["events"] = len(fresh)

        # review / recite / mistakes：按各自时间戳 last-write-wins
        for table, key_col, ts, prop in (
            ("review", "kb_id", REVIEW_TS, "review"),
            ("recite", "q_id", RECITE_TS, "recite"),
            ("mistakes", "q_id", MISTAKE_TS, "mistakes"),
        ):
            merged, n = merge_keep_latest(db.load_kv(table, key_col, user_id), getattr(body, prop), ts)
            db.save_kv(table, key_col, user_id, merged)
            adopted[prop] = n

        # 收藏：union + 墓碑删除
        merged_fav, n = merge_union(db.load_favorites(user_id), body.favorites)
        db.save_favorites(user_id, merged_fav)
        adopted["favorites"] = n

        return {"adopted": adopted, "server_time": now_iso()}

    @app.get("/api/sync/pull")
    def sync_pull(ea_session: str | None = Cookie(default=None, alias=COOKIE_NAME)) -> dict:
        user_id = require_user(ea_session)
        return {
            "events": db.load_events(user_id),
            "review": db.load_kv("review", "kb_id", user_id),
            "recite": db.load_kv("recite", "q_id", user_id),
            "mistakes": db.load_kv("mistakes", "q_id", user_id),
            "favorites": db.load_favorites(user_id),
            "server_time": now_iso(),
        }

    return app


app = create_app()
