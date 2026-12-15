# -*- coding: utf-8 -*-
"""上游产物 → 应用统一模型的归一化纯函数（PRD v1.1 §3.3）。

所有函数无副作用、无 I/O；口径与前端 TS 侧 judge/srs 保持一致。
"""
from __future__ import annotations

import re
from typing import Any

OPTION_KEYS = "ABCDEFGHIJ"

TYPE_SINGLE = "single"
TYPE_MULTI = "multi"
TYPE_JUDGE = "judge"
VALID_TYPES = {TYPE_SINGLE, TYPE_MULTI, TYPE_JUDGE}

GOLDEN_DIFFICULTY = {TYPE_SINGLE: 2, TYPE_MULTI: 3, TYPE_JUDGE: 1}
JUDGE_TRUE_TEXT = "正确"
JUDGE_FALSE_TEXT = "错误"


def parse_pages(raw: Any) -> list[int]:
    """解析 source_pages：'[7]' / '[1, 91]' / [7] / 7 -> int 列表。"""
    if raw is None:
        return []
    if isinstance(raw, int):
        return [raw]
    if isinstance(raw, list):
        return [int(x) for x in raw]
    text = str(raw).strip()
    text = re.sub(r"^\[|\]$", "", text)
    return [int(x) for x in text.split(",") if x.strip()]


def _split_key_prefix(text: str) -> tuple[str, str]:
    """数组元素可能是 'A. xxx'（键名前缀）或纯文本。"""
    m = re.match(r"^([A-J])[.、．:：]\s*(.+)$", text.strip())
    if m:
        return m.group(1), m.group(2).strip()
    return "", text.strip()


def normalize_options(qtype: str, raw: Any) -> list[dict[str, str]]:
    """统一为 [{key, text}]。

    - golden judge 空 options -> 补 [正确, 错误]（A/B）
    - golden options 为对象 {"A": ...}（可能含 E 五选项）
    - 生成题为数组，元素或含 'A. ' 前缀或纯文本
    """
    if qtype not in VALID_TYPES:
        raise ValueError(f"illegal question type: {qtype!r}")
    if qtype == TYPE_JUDGE and (raw is None or (isinstance(raw, dict) and not raw)):
        return [
            {"key": "A", "text": JUDGE_TRUE_TEXT},
            {"key": "B", "text": JUDGE_FALSE_TEXT},
        ]
    result: list[dict[str, str]] = []
    if isinstance(raw, dict):
        for key, text in raw.items():
            result.append({"key": str(key).strip().upper(), "text": str(text).strip()})
    elif isinstance(raw, list):
        for i, item in enumerate(raw):
            key, text = _split_key_prefix(str(item))
            if not key:
                key = OPTION_KEYS[i]
            result.append({"key": key, "text": text.strip()})
    else:
        raise ValueError(f"illegal options payload: {raw!r}")
    if qtype == TYPE_JUDGE and len(result) == 2 and {r["text"] for r in result} == {
        JUDGE_TRUE_TEXT,
        JUDGE_FALSE_TEXT,
    }:
        result.sort(key=lambda r: 0 if r["text"] == JUDGE_TRUE_TEXT else 1)
        result[0]["key"], result[1]["key"] = "A", "B"
    return result


def normalize_answer(qtype: str, raw: Any) -> list[str]:
    """统一为排序后的键数组。

    - golden multi 为拼接串 'ABC' / 'ABDE'
    - golden judge 为 '正确'/'错误' -> A/B
    - 生成题 single/judge 为单键字符串，multi 为数组
    """
    if qtype not in VALID_TYPES:
        raise ValueError(f"illegal question type: {qtype!r}")
    keys: set[str] = set()
    if qtype == TYPE_JUDGE:
        text = str(raw).strip()
        if text == JUDGE_TRUE_TEXT:
            keys = {"A"}
        elif text == JUDGE_FALSE_TEXT:
            keys = {"B"}
        else:
            raise ValueError(f"illegal judge answer: {raw!r}")
    elif isinstance(raw, list):
        keys = {str(x).strip().upper() for x in raw}
    else:
        text = str(raw).strip().upper()
        if len(text) > 1 and all(c in OPTION_KEYS for c in text):
            keys = set(text)
        else:
            keys = {text}
    unknown = keys - set(OPTION_KEYS)
    if unknown:
        raise ValueError(f"illegal answer keys: {sorted(unknown)}")
    return sorted(keys)


def infer_difficulty(qtype: str, origin: str, raw: Any) -> tuple[int, bool]:
    """难度：生成题沿用；真题按题型推断 single=2 / multi=3 / judge=1。"""
    if origin != "source":
        v = int(raw) if raw is not None else 1
        if v not in (1, 2, 3):
            raise ValueError(f"illegal difficulty: {raw!r}")
        return v, False
    return GOLDEN_DIFFICULTY[qtype], True


def infer_score(difficulty: int, origin: str, raw: Any) -> int:
    """分值：真题沿用 score 字段；生成题按 difficulty 映射 1/2/3 分。"""
    if origin == "source" and raw is not None:
        return int(raw)
    return int(difficulty)


def normalize_question(raw_q: dict, qtype: str, unit_id: str, origin: str) -> dict:
    """把一条上游题目记录归一化为应用统一模型。"""
    options = normalize_options(qtype, raw_q.get("options"))
    answer_keys = normalize_answer(qtype, raw_q.get("answer"))
    if origin == "source":
        difficulty, diff_inferred = infer_difficulty(qtype, origin, None)
        bloom, bloom_inferred = "remember", True
        score = infer_score(difficulty, origin, raw_q.get("score"))
        course_info = raw_q.get("course") or {}
        source_pdf = raw_q.get("source_pdf") or ""
        source_pages: list[int] = []
        source_kb_id = None
        q_id = raw_q.get("golden_id") or raw_q.get("id")
    else:
        difficulty, diff_inferred = infer_difficulty(qtype, origin, raw_q.get("difficulty"))
        bloom = raw_q.get("bloom") or "remember"
        bloom_inferred = False
        score = infer_score(difficulty, origin, None)
        course_info = {}
        ref = raw_q.get("source_ref") or {}
        source_pdf = ref.get("pdf") or ""
        source_pages = parse_pages(ref.get("pages"))
        source_kb_id = raw_q.get("source_kb_id")
        q_id = raw_q.get("id")
    if not q_id:
        raise ValueError("question missing id")
    return {
        "id": q_id,
        "unit_id": unit_id,
        "type": qtype,
        "stem": str(raw_q.get("stem") or "").strip(),
        "options": options,
        "answer_keys": answer_keys,
        "explanation": str(raw_q.get("explanation") or "").strip(),
        "difficulty": difficulty,
        "difficulty_inferred": diff_inferred,
        "bloom": bloom,
        "bloom_inferred": bloom_inferred,
        "origin": origin,
        "score": score,
        "source_kb_id": source_kb_id,
        "source_pdf": source_pdf,
        "source_pages": source_pages,
        "course": course_info.get("course"),
        "chapter": course_info.get("chapter"),
        "verified": bool(raw_q.get("verified", origin == "source")),
        "version": int(raw_q.get("version") or 1),
    }
