#!/usr/bin/env python3
"""Unit tests for aigw/scripts/check_screenshots.py."""

from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import check_screenshots as cs


class DenylistMatchingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.rules = cs.load_denylist()

    def test_catches_customer_names(self) -> None:
        hits = {m.rule_id for m in cs.match_rules("Org: Protego Prod | holcim-groq | linear-bain", self.rules)}
        self.assertIn("customer:protego", hits)
        self.assertIn("customer:holcim", hits)
        self.assertIn("customer:linear-bain", hits)

    def test_catches_credentials_and_identifiers(self) -> None:
        sample = (
            'google-oauth2|user_01KKTX2MJ0MBQ16HN7 '
            'https://59af-2406-7400-9a-db3c.ngrok-free.app/mcp '
            '"cf-connecting-ip": "103.180.45.236" '
            'thushara.shenoi@portkey.ai '
            'bc5042d1-051a-4d0d-a0fd-c5bbb8967a69'
        )
        hits = {m.rule_id for m in cs.match_rules(sample, self.rules)}
        self.assertIn("cred:oauth-token", hits)
        self.assertIn("cred:ngrok-tunnel", hits)
        self.assertIn("cred:client-ip-leaked", hits)
        self.assertIn("cred:personal-email-portkey", hits)
        self.assertIn("cred:azure-sub-id", hits)

    def test_allows_placeholder_emails_and_synthetic_tenant(self) -> None:
        clean = (
            "Acme Corp | Demo Workspace | alex.chen@example.com | demo@portkey.ai | "
            "support@portkey.ai | openai-prod | 192.0.2.1 | test_user | 999999999999"
        )
        hits = cs.match_rules(clean, self.rules)
        self.assertEqual(hits, [])

    def test_catches_employee_handles(self) -> None:
        hits = {m.rule_id for m in cs.match_rules("Created by: siddharth sambharia, naresh.c", self.rules)}
        self.assertIn("employee:siddharth-sambharia", hits)
        self.assertIn("employee:naren-c", hits)


class GateBehaviorTests(unittest.TestCase):
    def test_quarantine_file_is_valid_and_entries_exist(self) -> None:
        q = cs.load_quarantine()
        self.assertGreater(len(q), 0)
        for rel_path, meta in q.items():
            full = cs.REPO_ROOT / rel_path
            self.assertTrue(full.is_file(), f"Quarantined image missing from disk: {rel_path}")
            self.assertEqual(meta["sha256"], cs.file_sha256(full), f"SHA-256 mismatch for {rel_path}")

    def test_main_blocks_unquarantined_leak_and_allows_clean_image(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            clean_img = root / "clean.png"
            dirty_img = root / "dirty.png"
            clean_img.write_bytes(b"clean-bytes")
            dirty_img.write_bytes(b"dirty-bytes")
            q_file = root / "quarantine.json"
            q_file.write_text(json.dumps({"entries": {}}), encoding="utf-8")

            def fake_extract(path: pathlib.Path, max_gif_frames: int = 8):
                if path.name == "dirty.png":
                    return "Org: Protego Prod", None
                return "Org: Acme Corp | Demo Workspace", None

            with mock.patch.object(cs, "extract_text", side_effect=fake_extract):
                with mock.patch.object(cs, "REPO_ROOT", root):
                    rc_clean = cs.main([str(clean_img), "--quarantine", str(q_file)])
                    rc_dirty = cs.main([str(dirty_img), "--quarantine", str(q_file)])

            self.assertEqual(rc_clean, 0)
            self.assertEqual(rc_dirty, 1)

    def test_main_fails_when_quarantined_image_is_modified_and_still_dirty(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            img = root / "legacy.png"
            img.write_bytes(b"new-modified-bytes")
            q_file = root / "quarantine.json"
            q_file.write_text(
                json.dumps(
                    {
                        "entries": {
                            "legacy.png": {
                                "sha256": "0" * 64,
                                "source": "ocr",
                                "rules": ["customer:protego"],
                                "categories": ["customers"],
                            }
                        }
                    }
                ),
                encoding="utf-8",
            )

            with mock.patch.object(cs, "extract_text", return_value=("Protego Prod", None)):
                with mock.patch.object(cs, "REPO_ROOT", root):
                    rc = cs.main([str(img), "--quarantine", str(q_file)])
            self.assertEqual(rc, 1)


if __name__ == "__main__":
    unittest.main()
