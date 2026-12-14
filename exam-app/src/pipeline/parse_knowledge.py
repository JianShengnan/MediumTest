# -*- coding: utf-8 -*-
"""解析 knowledge/<等级>/<unit_id>.md 为知识点卡片 dict（data-contract v1.0 条目）。

格式（实测 u-034/u-038/u-054/u-061 等 14 个文件一致）：
- 文件级 front-matter（--- ... ---）
- 每条以 '## kb-<unit>-<序号> 标题' 分隔
- 条目内 '- key: value' 元数据列表
- '**要点**：' / '**图表转述**：' / '**易错点**：' 段落
"""
from __future__ import annotations

import re
from typing import Any

from normalize import parse_pages

HEAD_RE = re.compile(r"^##\s+(kb-[\w-]+)\s+(.*)$")
META_RE = re.compile(r"^-\s*(\w+)\s*:\s*(.*)$")
SECTION_KEYS = ("要点", "图表转述", "易错点")
SECTION_RE = re.compile(r"^\*\*(.+?)\*\*\s*[：:]\s*(.*)$")


def _parse_meta_block(lines: list[str]) -> dict[str, str]:
    meta: dict[str, str] = {}
    for line in lines:
        m = META_RE.match(line.strip())
        if m:
            meta[m.group(1)] = m.group(2).strip()
    return meta


def _parse_sections(lines: list[str]) -> dict[str, str]:
    """把 '**要点**：...' 段落切出，值保留换行（表格转述含 Markdown 表）。"""
    sections: dict[str, list[str]] = {}
    current: str | None = None
    for line in lines:
        m = SECTION_RE.match(line.strip())
        if m and m.group(1).strip() in SECTION_KEYS:
            current = m.group(1).strip()
            first = m.group(2).strip()
            sections[current] = [first] if first else []
            continue
        stripped = line.strip()
        if stripped.startswith("## "):
            current = None
            continue
        if current is not None:
            sections[current].append(line.rstrip())
    return {k: "\n".join(v).strip() for k, v in sections.items()}


def parse_unit_md(text: str, unit_id: str) -> list[dict[str, Any]]:
    """解析一个单元 MD 文件，返回卡片条目列表。"""
    cards: list[dict[str, Any]] = []
    lines = text.splitlines()
    # 跳过文件级 front-matter
    start = 1 if lines and lines[0].strip() == "---" else 0
    if start:
        while start < len(lines) and lines[start].strip() != "---":
            start += 1
        start += 1
    # 按 '## kb-' 切条
    entry_starts = [i for i in range(start, len(lines)) if HEAD_RE.match(lines[i])]
    for idx, head in enumerate(entry_starts):
        end = entry_starts[idx + 1] if idx + 1 < len(entry_starts) else len(lines)
        head_m = HEAD_RE.match(lines[head])
        assert head_m is not None
        kb_id, title = head_m.group(1), head_m.group(2).strip()
        body = lines[head + 1 : end]
        meta = _parse_meta_block(body)
        sections = _parse_sections(body)
        cards.append(
            {
                "kb_id": kb_id,
                "unit_id": meta.get("unit_id") or unit_id,
                "title": title,
                "level": meta.get("level"),
                "course": meta.get("course"),
                "source_pdf": meta.get("source_pdf"),
                "source_pages": parse_pages(meta.get("source_pages")),
                "disposition": meta.get("disposition"),
                "examability": meta.get("examability"),
                "evidence": meta.get("evidence"),
                "verified": str(meta.get("verified", "false")).lower() == "true",
                "revision": int(meta.get("revision") or 1),
                "points_md": sections.get("要点", ""),
                "chart_md": sections.get("图表转述", ""),
                "pitfalls_md": sections.get("易错点", ""),
            }
        )
    return cards
