# -*- coding: utf-8 -*-
"""服务端单测：注册/登录鉴权 + 同步幂等合并 + 冲突裁决规则。"""
import os
import sys
import tempfile
import unittest

SERVER_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "server")
sys.path.insert(0, SERVER_DIR)

from fastapi.testclient import TestClient  # noqa: E402

from app import create_app  # noqa: E402
from merge_rules import dedupe_events, merge_keep_latest, merge_union  # noqa: E402


class MergeRulesTest(unittest.TestCase):
    def test_review_keep_latest(self):
        old = {"kb-1": {"last": "2026-12-13", "reps": 3}}
        new = {"kb-1": {"last": "2026-12-14", "reps": 4}, "kb-2": {"last": "2026-12-14", "reps": 1}}
        merged, adopted = merge_keep_latest(old, new, "last")
        self.assertEqual(merged["kb-1"]["reps"], 4)  # 新的更晚 → 采纳
        self.assertEqual(merged["kb-2"]["reps"], 1)
        self.assertEqual(adopted, 2)

    def test_review_old_does_not_overwrite(self):
        old = {"kb-1": {"last": "2026-12-15", "reps": 5}}
        new = {"kb-1": {"last": "2026-12-14", "reps": 9}}
        merged, adopted = merge_keep_latest(old, new, "last")
        self.assertEqual(merged["kb-1"]["reps"], 5)
        self.assertEqual(adopted, 0)

    def test_recite_view_count_semantics(self):
        # PRD：同一题背题进度双端不同 → 取 last_viewed_at 较大者
        old = {"q-1": {"view_count": 2, "marked_memorized": False, "last_viewed_at": "2026-12-14T10:00:00"}}
        new = {"q-1": {"view_count": 1, "marked_memorized": True, "last_viewed_at": "2026-12-14T12:00:00"}}
        merged, _ = merge_keep_latest(old, new, "last_viewed_at")
        self.assertTrue(merged["q-1"]["marked_memorized"])
        self.assertEqual(merged["q-1"]["view_count"], 1)

    def test_favorites_union_and_tombstone(self):
        old = {"q-1": True, "q-2": True}
        merged, changed = merge_union(old, {"q-3": True, "q-2": False})
        self.assertIn("q-1", merged)
        self.assertIn("q-3", merged)
        self.assertNotIn("q-2", merged)
        self.assertEqual(changed, 2)

    def test_events_dedupe(self):
        existing = {"e-1"}
        incoming = [
            {"event_id": "e-1", "q_id": "q-1", "is_correct": True, "occurred_at": "a"},
            {"event_id": "e-2", "q_id": "q-1", "is_correct": False, "occurred_at": "b"},
            {"event_id": "", "q_id": "q-1", "is_correct": True, "occurred_at": "c"},
        ]
        out = dedupe_events(existing, incoming)
        self.assertEqual([e["event_id"] for e in out], ["e-2"])  # e-1 已存在，空 id 丢弃


class ServerApiTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        self.tmp.close()
        os.unlink(self.tmp.name)
        self.app = create_app(self.tmp.name, secure_cookie=False)  # 测试走 http，secure cookie 不回传
        self.client = TestClient(self.app)

    def tearDown(self):
        if os.path.exists(self.tmp.name):
            os.unlink(self.tmp.name)

    def _register(self, login="a@test.com", pw="password8"):
        return self.client.post("/api/register", json={"login": login, "password": pw})

    def test_health(self):
        r = self.client.get("/api/health")
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r.json()["ok"])

    def test_register_login_roundtrip(self):
        r = self._register()
        self.assertEqual(r.status_code, 200)
        self.assertIn("ea_session", r.cookies)

        me = self.client.get("/api/me")
        self.assertEqual(me.status_code, 200)
        self.assertEqual(me.json()["email"], "a@test.com")

        # 重复注册被拒
        r2 = self._register()
        self.assertEqual(r2.status_code, 409)

        # 正确/错误密码
        self.client.post("/api/logout")
        self.assertEqual(self.client.post("/api/login", json={"login": "a@test.com", "password": "wrong-pass"}).status_code, 401)
        self.assertEqual(self.client.post("/api/login", json={"login": "a@test.com", "password": "password8"}).status_code, 200)

    def test_validation(self):
        self.assertEqual(self._register(pw="short").status_code, 400)
        self.assertEqual(self._register(login="bad-login").status_code, 400)
        self.assertEqual(self._register(login="13800138000").status_code, 200)

    def test_sync_push_pull_idempotent(self):
        self._register()
        payload = {
            "events": [
                {"event_id": "e-1", "q_id": "q-1", "is_correct": False, "mode": "exam", "occurred_at": "2026-12-14T10:00:00"},
            ],
            "review": {"kb-1": {"ease": 2.5, "interval": 1, "due": "2026-12-15", "reps": 1, "lapses": 0, "last": "2026-12-14"}},
            "recite": {"q-1": {"view_count": 1, "marked_memorized": False, "last_viewed_at": "2026-12-14T10:00:00"}},
            "favorites": {"q-1": True},
            "mistakes": {"q-1": {"wrong_count": 1, "last_wrong_at": "2026-12-14T10:00:00", "consecutive_correct": 0}},
        }
        r1 = self.client.post("/api/sync/push", json=payload)
        self.assertEqual(r1.status_code, 200)
        self.assertEqual(r1.json()["adopted"]["events"], 1)

        # 同一事件重复推送：幂等，不再采纳
        r2 = self.client.post("/api/sync/push", json=payload)
        self.assertEqual(r2.json()["adopted"]["events"], 0)

        pull = self.client.get("/api/sync/pull").json()
        self.assertEqual(len(pull["events"]), 1)
        self.assertEqual(pull["review"]["kb-1"]["reps"], 1)
        self.assertEqual(pull["favorites"], {"q-1": True})

    def test_sync_conflict_resolution(self):
        self._register()
        # 先推入较新的状态
        self.client.post("/api/sync/push", json={
            "review": {"kb-1": {"ease": 2.5, "interval": 6, "due": "2026-12-20", "reps": 2, "lapses": 0, "last": "2026-12-14"}},
        })
        # 再推入更旧的状态：不得覆盖
        self.client.post("/api/sync/push", json={
            "review": {"kb-1": {"ease": 2.5, "interval": 1, "due": "2026-12-15", "reps": 1, "lapses": 0, "last": "2026-12-13"}},
        })
        pull = self.client.get("/api/sync/pull").json()
        self.assertEqual(pull["review"]["kb-1"]["reps"], 2)

    def test_unauthenticated_sync_rejected(self):
        self.assertEqual(self.client.post("/api/sync/push", json={}).status_code, 401)
        self.assertEqual(self.client.get("/api/sync/pull").status_code, 401)

    def test_pdf_range_streaming(self):
        import json
        import tempfile as tf

        with tf.TemporaryDirectory() as repo:
            content = b"%PDF-1.4 fake-pdf-bytes-for-range-test"
            pdf_path = os.path.join(repo, "pdfs", "t")
            os.makedirs(pdf_path)
            with open(os.path.join(pdf_path, "a.pdf"), "wb") as f:
                f.write(content)
            with open(os.path.join(repo, "manifest.jsonl"), "w") as f:
                f.write(json.dumps({"unit_id": "u-t1", "path": "pdfs/t/a.pdf"}) + "\n")

            os.environ["EXAM_APP_REPO"] = repo
            try:
                app = create_app(self.tmp.name + "-pdf", secure_cookie=False)
                client = TestClient(app)
                full = client.get("/pdf/u-t1")
                self.assertEqual(full.status_code, 200)
                self.assertEqual(full.content, content)
                self.assertEqual(full.headers["accept-ranges"], "bytes")

                part = client.get("/pdf/u-t1", headers={"Range": "bytes=0-4"})
                self.assertEqual(part.status_code, 206)
                self.assertEqual(part.content, content[:5])
                self.assertEqual(part.headers["content-range"], f"bytes 0-4/{len(content)}")

                bad = client.get("/pdf/u-t1", headers={"Range": f"bytes={len(content)}-999"})
                self.assertEqual(bad.status_code, 416)
                self.assertEqual(client.get("/pdf/u-none").status_code, 404)
            finally:
                os.environ.pop("EXAM_APP_REPO", None)
                if os.path.exists(self.tmp.name + "-pdf"):
                    os.unlink(self.tmp.name + "-pdf")


if __name__ == "__main__":
    unittest.main()
