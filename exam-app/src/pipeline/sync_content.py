# -*- coding: utf-8 -*-
"""内容同步主程序（PRD v1.1 FR-3）。

读取上游产物（manifest / knowledge / questions），按准入规则过滤并归一化，
产出不可变内容包 content.json（含 content_version）。

用法（在仓库根执行）：
    python3 exam-app/src/pipeline/sync_content.py
可选参数：
    --output  内容包输出路径（默认 exam-app/src/web/public/content/content.json）
    --source  标注来源（默认 'working-tree'）
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from normalize import TYPE_JUDGE, TYPE_MULTI, TYPE_SINGLE, VALID_TYPES, normalize_question
from parse_knowledge import parse_unit_md

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT = REPO_ROOT / "exam-app/src/web/public/content/content.json"


def is_real_source(path: pathlib.Path) -> bool:
    """排除隐藏文件与 macOS AppleDouble 元数据（._xxx）。

    tar/scp 从 macOS 传到 Linux 时会带上 ._ 前缀的资源叉文件，
    其文件名形如 ._u-054.jsonl，若被当作单元产物会误判为非法 unit_id。
    """
    try:
        parts = path.relative_to(REPO_ROOT).parts
    except ValueError:
        parts = path.parts
    return not any(p.startswith(".") for p in parts)

COURSE_NAME_STRIP = re.compile(r"^\d+\s*[-—－]\s*")


def load_jsonl(path: pathlib.Path) -> list[dict]:
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def course_display_name(pdf_name: str, role: str) -> str:
    stem = pathlib.Path(pdf_name).stem
    return COURSE_NAME_STRIP.sub("", stem) + ("（真题集）" if role == "golden_set" else "")


def build_courses(manifest: list[dict]) -> list[dict]:
    courses = []
    for row in manifest:
        if row["role"] not in ("extract", "golden_set"):
            continue
        courses.append(
            {
                "unit_id": row["unit_id"],
                "level": row["level"],
                "role": row["role"],
                "name": course_display_name(pathlib.Path(row["path"]).name, row["role"]),
                "pdf_path": row["path"],
                "pdf_name": pathlib.Path(row["path"]).name,
                "pages": int(row["pages"]),
                "sha256": row["sha256"],
            }
        )
    return courses


def collect_questions(manifest: list[dict]) -> tuple[list[dict], list[dict]]:
    """返回 (formal, preview)。golden 基准集直接进 formal；生成题按 verified 分包。"""
    golden_unit = {r["unit_id"]: r for r in manifest if r["role"] == "golden_set"}
    formal: list[dict] = []
    preview: list[dict] = []
    # 真题基准集（golden_raw）：无 verified 字段，作为人工整理基准直接可用
    raw = load_jsonl(REPO_ROOT / "questions/golden/golden_raw.jsonl")
    for row in raw:
        qtype = row["type"]
        if qtype not in VALID_TYPES:
            raise ValueError(f"golden {row.get('golden_id')} illegal type {qtype}")
        unit_id = row.get("source_gid")
        if unit_id not in golden_unit:
            raise ValueError(f"golden {row.get('golden_id')} unknown source_gid {unit_id}")
        formal.append(normalize_question(row, qtype, unit_id, origin="source"))
    # 生成题
    for qfile in sorted(p for p in (REPO_ROOT / "questions").rglob("*.jsonl") if is_real_source(p)):
        if "golden" in str(qfile):
            continue
        unit_id = qfile.stem
        manifest_row = next((r for r in manifest if r.get("unit_id") == unit_id), None)
        if manifest_row is None or manifest_row["role"] != "extract":
            raise ValueError(f"{qfile} unit_id {unit_id} 不在 manifest 或角色非 extract")
        for row in load_jsonl(qfile):
            qtype = row["type"]
            if qtype not in VALID_TYPES:
                raise ValueError(f"{row.get('id')} illegal type {qtype}")
            item = normalize_question(row, qtype, unit_id, origin="generated")
            if item["unit_id"] != unit_id:
                item["unit_id"] = unit_id
            (formal if item["verified"] else preview).append(item)
    return formal, preview


def collect_cards() -> tuple[list[dict], list[dict]]:
    """返回 (formal, preview)。准入：disposition=keep 且 examability=objective；
    formal 需 verified=true，其余进 preview。"""
    formal: list[dict] = []
    preview: list[dict] = []
    for md_file in sorted(p for p in (REPO_ROOT / "knowledge").rglob("*.md") if is_real_source(p)):
        unit_id = md_file.stem
        cards = parse_unit_md(md_file.read_text(encoding="utf-8"), unit_id)
        for card in cards:
            if card["disposition"] != "keep" or card["examability"] != "objective":
                continue
            if card["unit_id"] != unit_id:
                card["unit_id"] = unit_id
            (formal if card["verified"] else preview).append(card)
    return formal, preview


def content_version(payload: dict) -> str:
    canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]


def build_package(source: str) -> dict:
    manifest = load_jsonl(REPO_ROOT / "manifest.jsonl")
    courses = build_courses(manifest)
    q_formal, q_preview = collect_questions(manifest)
    c_formal, c_preview = collect_cards()
    body = {
        "courses": courses,
        "cards": {"formal": c_formal, "preview": c_preview},
        "questions": {"formal": q_formal, "preview": q_preview},
    }
    return {
        "content_version": content_version(body),
        "generated_at": dt.datetime.now().isoformat(timespec="seconds"),
        "source": source,
        "pipeline": "sync_content.py (PRD v1.1 FR-3)",
        **body,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="内容同步管道")
    parser.add_argument("--output", default=str(DEFAULT_OUTPUT))
    parser.add_argument("--source", default="working-tree")
    args = parser.parse_args()

    pkg = build_package(args.source)
    out = pathlib.Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(pkg, ensure_ascii=False, indent=1), encoding="utf-8")

    n_formal_q = len(pkg["questions"]["formal"])
    n_preview_q = len(pkg["questions"]["preview"])
    n_formal_c = len(pkg["cards"]["formal"])
    n_preview_c = len(pkg["cards"]["preview"])
    print(f"content_version = {pkg['content_version']}")
    print(f"courses = {len(pkg['courses'])}")
    print(f"questions: formal={n_formal_q}, preview={n_preview_q}")
    print(f"cards:     formal={n_formal_c}, preview={n_preview_c}")
    print(f"output = {out}")


if __name__ == "__main__":
    main()
