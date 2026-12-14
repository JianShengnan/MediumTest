# -*- coding: utf-8 -*-
"""parse_knowledge.py 解析单测：覆盖 front-matter、多条目、段落与表格转述。"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))

from parse_knowledge import parse_unit_md

SAMPLE = """---
- unit_id: u-034
- level: 初级
- course: 测试课程
---

# 测试课程 · 知识点

## kb-u-034-001 小型机硬件组件构成

- unit_id: u-034
- level: 初级
- course: 测试课程
- source_pdf: pdfs/初级/32-x.pdf
- source_pages: [7]
- disposition: keep
- examability: objective
- evidence: 原文证据
- verified: false

**要点**：HMC 用于小型机日常管理。

**图表转述**：

| 组件 | 说明 |
| --- | --- |
| HMC | 控制台 |
| CEC | 资源柜 |

**易错点**：P780 用 5802 扩展柜。

## kb-u-034-002 常用术语

- unit_id: u-034
- source_pages: [8, 9]
- disposition: keep
- examability: objective
- verified: true

**要点**：HMC 是控制台。
"""


class TestParseUnitMd(unittest.TestCase):
    def test_two_entries(self):
        cards = parse_unit_md(SAMPLE, "u-034")
        self.assertEqual(len(cards), 2)
        self.assertEqual(cards[0]["kb_id"], "kb-u-034-001")
        self.assertEqual(cards[1]["kb_id"], "kb-u-034-002")

    def test_meta(self):
        cards = parse_unit_md(SAMPLE, "u-034")
        self.assertEqual(cards[0]["title"], "小型机硬件组件构成")
        self.assertEqual(cards[0]["source_pages"], [7])
        self.assertIs(cards[0]["verified"], False)
        self.assertEqual(cards[1]["source_pages"], [8, 9])
        self.assertIs(cards[1]["verified"], True)

    def test_sections(self):
        cards = parse_unit_md(SAMPLE, "u-034")
        self.assertEqual(cards[0]["points_md"], "HMC 用于小型机日常管理。")
        self.assertIn("| HMC | 控制台 |", cards[0]["chart_md"])
        self.assertEqual(cards[0]["pitfalls_md"], "P780 用 5802 扩展柜。")
        self.assertEqual(cards[1]["chart_md"], "")
        self.assertEqual(cards[1]["pitfalls_md"], "")

    def test_missing_unit_id_falls_back(self):
        cards = parse_unit_md(SAMPLE, "u-034")
        self.assertEqual(cards[1]["unit_id"], "u-034")


if __name__ == "__main__":
    unittest.main()
