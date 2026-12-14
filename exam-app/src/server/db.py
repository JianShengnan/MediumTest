# -*- coding: utf-8 -*-
"""SQLite 持久层（开发期用 SQLite；生产部署切 PostgreSQL 仅换连接串，表结构同构）。"""
from __future__ import annotations

import sqlite3
from typing import Any

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  email TEXT UNIQUE,
  phone TEXT UNIQUE,
  password_hash TEXT NOT NULL,
  created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS tokens (
  token TEXT PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  expires_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS events (
  user_id INTEGER NOT NULL,
  event_id TEXT NOT NULL,
  q_id TEXT NOT NULL,
  is_correct INTEGER NOT NULL,
  mode TEXT NOT NULL,
  occurred_at TEXT NOT NULL,
  PRIMARY KEY (user_id, event_id)
);
CREATE TABLE IF NOT EXISTS review (
  user_id INTEGER NOT NULL,
  kb_id TEXT NOT NULL,
  payload TEXT NOT NULL,
  PRIMARY KEY (user_id, kb_id)
);
CREATE TABLE IF NOT EXISTS recite (
  user_id INTEGER NOT NULL,
  q_id TEXT NOT NULL,
  payload TEXT NOT NULL,
  PRIMARY KEY (user_id, q_id)
);
CREATE TABLE IF NOT EXISTS favorites (
  user_id INTEGER NOT NULL,
  item_id TEXT NOT NULL,
  PRIMARY KEY (user_id, item_id)
);
CREATE TABLE IF NOT EXISTS mistakes (
  user_id INTEGER NOT NULL,
  q_id TEXT NOT NULL,
  payload TEXT NOT NULL,
  PRIMARY KEY (user_id, q_id)
);
"""


class Database:
    def __init__(self, path: str) -> None:
        self.path = path
        self._conn = sqlite3.connect(path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._conn.executescript(SCHEMA)
        self._conn.commit()

    # ---- 用户 ----
    def create_user(self, email: str | None, phone: str | None, password_hash: str, created_at: str) -> int:
        cur = self._conn.execute(
            "INSERT INTO users (email, phone, password_hash, created_at) VALUES (?, ?, ?, ?)",
            (email, phone, password_hash, created_at),
        )
        self._conn.commit()
        return int(cur.lastrowid)

    def find_user_by_login(self, login: str) -> sqlite3.Row | None:
        return self._conn.execute(
            "SELECT * FROM users WHERE email = ? OR phone = ?", (login, login)
        ).fetchone()

    def user_by_id(self, user_id: int) -> sqlite3.Row | None:
        return self._conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

    # ---- 会话 ----
    def save_token(self, token: str, user_id: int, expires_at: str) -> None:
        self._conn.execute(
            "INSERT OR REPLACE INTO tokens (token, user_id, expires_at) VALUES (?, ?, ?)",
            (token, user_id, expires_at),
        )
        self._conn.commit()

    def user_by_token(self, token: str) -> sqlite3.Row | None:
        row = self._conn.execute(
            "SELECT u.* FROM tokens t JOIN users u ON u.id = t.user_id WHERE t.token = ?",
            (token,),
        ).fetchone()
        return row

    # ---- 同步：事件追加（幂等） ----
    def existing_event_ids(self, user_id: int) -> set[str]:
        return {r["event_id"] for r in self._conn.execute(
            "SELECT event_id FROM events WHERE user_id = ?", (user_id,)
        )}

    def insert_events(self, user_id: int, events: list[dict[str, Any]]) -> None:
        self._conn.executemany(
            "INSERT OR IGNORE INTO events (user_id, event_id, q_id, is_correct, mode, occurred_at)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            [
                (
                    user_id,
                    str(e["event_id"]),
                    str(e["q_id"]),
                    1 if e["is_correct"] else 0,
                    str(e.get("mode", "practice")),
                    str(e["occurred_at"]),
                )
                for e in events
            ],
        )
        self._conn.commit()

    def load_events(self, user_id: int) -> list[dict[str, Any]]:
        return [
            {
                "event_id": r["event_id"],
                "q_id": r["q_id"],
                "is_correct": bool(r["is_correct"]),
                "mode": r["mode"],
                "occurred_at": r["occurred_at"],
            }
            for r in self._conn.execute(
                "SELECT * FROM events WHERE user_id = ? ORDER BY occurred_at", (user_id,)
            )
        ]

    # ---- 同步：KV 状态（review / recite / mistakes） ----
    def load_kv(self, table: str, key_col: str, user_id: int) -> dict[str, dict[str, Any]]:
        import json

        rows = self._conn.execute(
            f"SELECT {key_col} AS k, payload FROM {table} WHERE user_id = ?", (user_id,)
        )
        return {r["k"]: json.loads(r["payload"]) for r in rows}

    def save_kv(self, table: str, key_col: str, user_id: int, data: dict[str, dict[str, Any]]) -> None:
        import json

        self._conn.execute(f"DELETE FROM {table} WHERE user_id = ?", (user_id,))
        self._conn.executemany(
            f"INSERT INTO {table} (user_id, {key_col}, payload) VALUES (?, ?, ?)",
            [(user_id, k, json.dumps(v, ensure_ascii=False)) for k, v in data.items()],
        )
        self._conn.commit()

    # ---- 收藏 ----
    def load_favorites(self, user_id: int) -> dict[str, bool]:
        return {r["item_id"]: True for r in self._conn.execute(
            "SELECT item_id FROM favorites WHERE user_id = ?", (user_id,)
        )}

    def save_favorites(self, user_id: int, favorites: dict[str, bool]) -> None:
        self._conn.execute("DELETE FROM favorites WHERE user_id = ?", (user_id,))
        self._conn.executemany(
            "INSERT INTO favorites (user_id, item_id) VALUES (?, ?)",
            [(user_id, k) for k, v in favorites.items() if v],
        )
        self._conn.commit()
