"""Tests for tools/check.py. Standard library only."""

import ast
import contextlib
import importlib.util
import io
import json
import os
import tempfile
import time
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECK_PATH = os.path.join(REPO_ROOT, "tools", "check.py")


def load_check_module():
    spec = importlib.util.spec_from_file_location("check_tool", CHECK_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


check = load_check_module()


class ReportStructureTests(unittest.TestCase):
    def test_report_structure(self):
        report = check.run_checks()
        self.assertIn("checks", report)
        self.assertIn("summary", report)
        self.assertIn("cannot_check", report)
        self.assertIn("exit_code_note", report)
        self.assertEqual(len(report["checks"]), 7)
        for item in report["checks"]:
            self.assertEqual(
                set(item.keys()),
                {"id", "title", "status", "detail", "manual_step"},
            )
            self.assertIn(item["status"], check.STATES)
            self.assertTrue(item["detail"])
            self.assertTrue(item["manual_step"])
        total = sum(report["summary"].values())
        self.assertEqual(total, len(report["checks"]))
        self.assertTrue(report["cannot_check"])

    def test_text_report_has_honest_section(self):
        report = check.run_checks()
        report["checks"] = [
            check.make_check("a", "First", check.LOOKS_GOOD, "Fine.", "None."),
            check.make_check(
                "b", "Second", check.NEEDS_ATTENTION, "Fix it.", "Act."),
            check.make_check(
                "c", "Third", check.COULD_NOT_CHECK, "Unknown.", "Look."),
        ]
        report["summary"] = {state: 1 for state in check.STATES}
        text = check.render_text(report)
        self.assertIn("What this script cannot check:", text)
        self.assertIn("Exit code 0", text)
        for state in check.STATES:
            self.assertIn(state, text)


class JsonOutputTests(unittest.TestCase):
    def test_json_output_is_valid(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = check.main(["--json"])
        self.assertEqual(code, 0)
        report = json.loads(buffer.getvalue())
        self.assertEqual(len(report["checks"]), 7)
        self.assertIn("summary", report)


class UnknownSystemTests(unittest.TestCase):
    def test_unknown_operating_system_fails_soft(self):
        report = check.run_checks(system="Plan9")
        by_id = {item["id"]: item for item in report["checks"]}
        self.assertEqual(
            by_id["operating_system"]["status"], check.COULD_NOT_CHECK)
        for check_id in (
            "disk_encryption",
            "firewall",
            "automatic_updates",
            "screen_lock",
        ):
            self.assertEqual(
                by_id[check_id]["status"], check.COULD_NOT_CHECK)
            self.assertTrue(by_id[check_id]["manual_step"])


class BackupAgeTests(unittest.TestCase):
    def test_backup_without_path_could_not_check(self):
        result = check.check_backup(None)
        self.assertEqual(result["status"], check.COULD_NOT_CHECK)

    def test_backup_missing_folder_needs_attention(self):
        with tempfile.TemporaryDirectory() as folder:
            missing = os.path.join(folder, "no-such-folder")
            result = check.check_backup(missing)
        self.assertEqual(result["status"], check.NEEDS_ATTENTION)

    def test_backup_empty_folder_needs_attention(self):
        with tempfile.TemporaryDirectory() as folder:
            result = check.check_backup(folder)
        self.assertEqual(result["status"], check.NEEDS_ATTENTION)

    def test_backup_fresh_file_looks_good(self):
        now = time.time()
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "backup.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write("sample")
            os.utime(path, (now, now))
            result = check.check_backup(folder, now=now)
        self.assertEqual(result["status"], check.LOOKS_GOOD)

    def test_backup_old_file_needs_attention(self):
        now = time.time()
        old = now - (40 * 86400)
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "backup.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write("sample")
            os.utime(path, (old, old))
            result = check.check_backup(folder, now=now)
        self.assertEqual(result["status"], check.NEEDS_ATTENTION)


class SafetyTests(unittest.TestCase):
    def test_no_network_imports(self):
        with open(CHECK_PATH, "r", encoding="utf-8") as handle:
            source = handle.read()
        tree = ast.parse(source)
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imported.add(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imported.add(node.module.split(".")[0])
        for banned in ("socket", "urllib", "requests", "http"):
            self.assertNotIn(banned, imported)

    def test_main_returns_zero(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = check.main([])
        self.assertEqual(code, 0)
        self.assertIn("Basic digital protection check", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
