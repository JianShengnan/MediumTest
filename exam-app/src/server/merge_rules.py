# -*- coding: utf-8 -*-
"""合并规则纯函数（PRD §6.2 冲突裁决矩阵）。

与传输/存储解耦，便于单测；服务端与客户端应使用同一套口径。
"""
from __future__ import annotations

from typing import Any

REVIEW_TS = "last"          # ReviewState 的时间戳字段（YYYY-MM-DD）
RECITE_TS = "last_viewed_at"  # ReciteEntry 的时间戳字段（ISO 8601）
MISTAKE_TS = "last_wrong_at"  # MistakeEntry 的时间戳字段（ISO 8601）


def merge_keep_latest(
    old: dict[str, dict[str, Any]] | None,
    new: dict[str, dict[str, Any]],
    ts_field: str,
) -> tuple[dict[str, dict[str, Any]], int]:
    """按条目时间戳做 last-write-wins，返回 (合并结果, 采纳的新条数)。

    规则（PRD §6.2）：同一 id 双端都有时取时间戳较大者；仅一端有则保留该端。
    """
    merged = dict(old or {})
    adopted = 0
    for key, entry in new.items():
        cur = merged.get(key)
        if cur is None or str(entry.get(ts_field, "")) >= str(cur.get(ts_field, "")):
            if cur is None or str(entry.get(ts_field, "")) != str(cur.get(ts_field, "")):
                adopted += 1
            merged[key] = entry
    return merged, adopted


def merge_union(old: dict[str, bool] | None, new: dict[str, bool]) -> tuple[dict[str, bool], int]:
    """收藏合并：值为 false 视为墓碑（删除），true 为标记。返回 (结果, 变更数)。"""
    merged = dict(old or {})
    changed = 0
    for key, val in new.items():
        if merged.get(key) != val:
            changed += 1
        if val:
            merged[key] = True
        else:
            merged.pop(key, None)
    return merged, changed


def dedupe_events(existing_ids: set[str], incoming: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """按 event_id 幂等去重（PRD FR-5.2 事件追加 + 幂等聚合）。"""
    seen = set(existing_ids)
    out = []
    for e in incoming:
        eid = str(e.get("event_id", ""))
        if eid and eid not in seen:
            seen.add(eid)
            out.append(e)
    return out
