# -*- coding: utf-8 -*-
"""sync_content 源文件过滤：macOS 传输带入的 ._ 元数据文件不得参与构建。"""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "pipeline"))

from sync_content import REPO_ROOT, is_real_source  # noqa: E402


class RealSourceFilterTest(unittest.TestCase):
    def test_apple_double_rejected(self):
        self.assertFalse(is_real_source(REPO_ROOT / "questions/中级/._u-054.jsonl"))
        self.assertFalse(is_real_source(REPO_ROOT / "knowledge/初级/.DS_Store"))

    def test_normal_unit_accepted(self):
        self.assertTrue(is_real_source(REPO_ROOT / "questions/中级/u-054.jsonl"))
        self.assertTrue(is_real_source(REPO_ROOT / "knowledge/初级/u-001.md"))


if __name__ == "__main__":
    unittest.main()
