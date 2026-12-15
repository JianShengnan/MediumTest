# -*- coding: utf-8 -*-
"""normalize.py 归一化纯函数单测：覆盖生成题/真题全部枚举组合与边界输入。"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))

from normalize import (
    GOLDEN_DIFFICULTY,
    infer_difficulty,
    infer_score,
    normalize_answer,
    normalize_options,
    normalize_question,
    parse_pages,
)


class TestParsePages(unittest.TestCase):
    def test_forms(self):
        self.assertEqual(parse_pages("[7]"), [7])
        self.assertEqual(parse_pages("[1, 91]"), [1, 91])
        self.assertEqual(parse_pages([12, 13]), [12, 13])
        self.assertEqual(parse_pages(7), [7])
        self.assertEqual(parse_pages(None), [])
        self.assertEqual(parse_pages(""), [])

    def test_illegal(self):
        with self.assertRaises(ValueError):
            parse_pages("[a,b]")


class TestNormalizeOptions(unittest.TestCase):
    def test_generated_plain_list(self):
        out = normalize_options("single", ["外部网线", "串口线", "光纤直接连接", "无线网络"])
        self.assertEqual([o["key"] for o in out], ["A", "B", "C", "D"])
        self.assertEqual(out[0]["text"], "外部网线")

    def test_generated_keyed_list(self):
        out = normalize_options("single", ["A. 建、用、管", "B. 设计、开发、维护"])
        self.assertEqual(out[0], {"key": "A", "text": "建、用、管"})

    def test_generated_judge_pair(self):
        out = normalize_options("judge", ["正确", "错误"])
        self.assertEqual(out, [{"key": "A", "text": "正确"}, {"key": "B", "text": "错误"}])

    def test_golden_dict_with_e(self):
        out = normalize_options("multi", {"A": "甲", "B": "乙", "C": "丙", "D": "丁", "E": "戊"})
        self.assertEqual([o["key"] for o in out], ["A", "B", "C", "D", "E"])

    def test_golden_judge_empty(self):
        out = normalize_options("judge", {})
        self.assertEqual(out, [{"key": "A", "text": "正确"}, {"key": "B", "text": "错误"}])

    def test_golden_judge_reversed_keys(self):
        out = normalize_options("judge", {"A": "错误", "B": "正确"})
        self.assertEqual(out[0]["key"], "A")
        self.assertEqual(out[0]["text"], "正确")

    def test_illegal_type_and_payload(self):
        with self.assertRaises(ValueError):
            normalize_options("fill", ["x"])
        with self.assertRaises(ValueError):
            normalize_options("single", "not-a-list")


class TestNormalizeAnswer(unittest.TestCase):
    def test_generated_single(self):
        self.assertEqual(normalize_answer("single", "B"), ["B"])

    def test_generated_multi_list(self):
        self.assertEqual(normalize_answer("multi", ["A", "C"]), ["A", "C"])

    def test_golden_multi_concat(self):
        self.assertEqual(normalize_answer("multi", "ABDE"), ["A", "B", "D", "E"])

    def test_golden_judge_true_false(self):
        self.assertEqual(normalize_answer("judge", "正确"), ["A"])
        self.assertEqual(normalize_answer("judge", "错误"), ["B"])

    def test_illegal(self):
        with self.assertRaises(ValueError):
            normalize_answer("single", "X")
        with self.assertRaises(ValueError):
            normalize_answer("judge", "对")
        with self.assertRaises(ValueError):
            normalize_answer("multi", "AX")


class TestDifficultyScore(unittest.TestCase):
    def test_generated_kept(self):
        self.assertEqual(infer_difficulty("multi", "generated", 3), (3, False))

    def test_golden_inferred(self):
        for t, v in GOLDEN_DIFFICULTY.items():
            self.assertEqual(infer_difficulty(t, "source", None), (v, True))

    def test_score(self):
        self.assertEqual(infer_score(2, "source", 2), 2)
        self.assertEqual(infer_score(1, "generated", None), 1)


class TestNormalizeQuestion(unittest.TestCase):
    def test_generated_full(self):
        raw = {
            "id": "q-u-034-001",
            "type": "single",
            "stem": "题干",
            "options": ["HMC", "FSP"],
            "answer": "A",
            "explanation": "解析",
            "difficulty": 1,
            "bloom": "remember",
            "source_kb_id": "kb-u-034-001",
            "source_ref": {"pdf": "pdfs/初级/32-x.pdf", "pages": [7]},
            "verified": False,
            "version": 1,
        }
        q = normalize_question(raw, "single", "u-034", "generated")
        self.assertEqual(q["id"], "q-u-034-001")
        self.assertEqual(q["unit_id"], "u-034")
        self.assertEqual(q["answer_keys"], ["A"])
        self.assertEqual(q["score"], 1)
        self.assertIs(q["verified"], False)
        self.assertEqual(q["source_pages"], [7])

    def test_golden_judge(self):
        raw = {
            "golden_id": "q-golden-036",
            "type": "judge",
            "stem": "题干",
            "options": {},
            "answer": "正确",
            "score": 2,
            "course": {"course": "商业银行基础(中级)", "chapter": 1},
            "source_gid": "g-03",
        }
        q = normalize_question(raw, "judge", "g-03", "source")
        self.assertEqual(q["options"], [{"key": "A", "text": "正确"}, {"key": "B", "text": "错误"}])
        self.assertEqual(q["answer_keys"], ["A"])
        self.assertEqual(q["difficulty"], 1)
        self.assertIs(q["difficulty_inferred"], True)
        self.assertEqual(q["bloom"], "remember")
        self.assertEqual(q["score"], 2)
        self.assertIs(q["verified"], True)
        self.assertIsNone(q["source_kb_id"])

    def test_golden_multi_concat(self):
        raw = {
            "golden_id": "q-golden-100",
            "type": "multi",
            "stem": "题干",
            "options": {"A": "1", "B": "2", "C": "3", "D": "4", "E": "5"},
            "answer": "ABDE",
            "score": 2,
            "source_gid": "g-06",
        }
        q = normalize_question(raw, "multi", "g-06", "source")
        self.assertEqual(q["answer_keys"], ["A", "B", "D", "E"])
        self.assertEqual(len(q["options"]), 5)


if __name__ == "__main__":
    unittest.main()
