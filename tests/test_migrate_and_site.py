"""Tests for portable repo migration script, benchmark fixture, and static site integrity."""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "evals"))

from fixture import generate_benchmark_backup  # noqa: E402


class MigrateAndSiteTests(unittest.TestCase):
    def test_fixture_generates_80_issues_with_deps_labels_comments(self) -> None:
        with tempfile.TemporaryDirectory(prefix="bleeds-fixture-") as tmp:
            bdir = pathlib.Path(tmp) / "backup"
            generate_benchmark_backup(bdir, count=80, prefix="bm")
            issues = [json.loads(line) for line in (bdir / "issues.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
            deps = [json.loads(line) for line in (bdir / "dependencies.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
            self.assertEqual(len(issues), 80)
            self.assertGreaterEqual(len(deps), 76)
            self.assertTrue((bdir / "labels.jsonl").exists())
            self.assertTrue((bdir / "comments.jsonl").exists())
            self.assertTrue((bdir / "config.jsonl").exists())

    def test_migrate_repos_dry_run_and_apply(self) -> None:
        bleeds_bin = REPO / "bleeds"
        if not bleeds_bin.exists():
            self.skipTest("Run `just build` first to compile ./bleeds")
        with tempfile.TemporaryDirectory(prefix="bleeds-mig-") as tmp:
            sample = pathlib.Path(tmp) / "sample-app"
            generate_benchmark_backup(sample / ".bleeds" / "backup", count=12, prefix="sa")

            r_dry = subprocess.run(
                [sys.executable, str(REPO / "scripts" / "migrate-repos.py"), "--root", tmp, "--bleeds-bin", str(bleeds_bin), "--bd-bin", "", "--dry-run"],
                capture_output=True,
                text=True,
                timeout=15,
                check=False,
            )
            self.assertEqual(r_dry.returncode, 0, r_dry.stderr)
            self.assertIn("sample-app", r_dry.stdout)
            self.assertFalse((sample / ".bleeds" / "bleeds.db").exists())

            r_run = subprocess.run(
                [sys.executable, str(REPO / "scripts" / "migrate-repos.py"), "--root", tmp, "--bleeds-bin", str(bleeds_bin), "--bd-bin", ""],
                capture_output=True,
                text=True,
                timeout=20,
                check=False,
            )
            self.assertEqual(r_run.returncode, 0, r_run.stderr)
            self.assertIn("1/1 ok", r_run.stdout)
            self.assertTrue((sample / ".bleeds" / "bleeds.db").exists())

    def test_site_routes_and_installer_present(self) -> None:
        required = [
            "site/index.html",
            "site/vs-beads/index.html",
            "site/docs/index.html",
            "site/agents/index.html",
            "site/terms/index.html",
            "site/privacy/index.html",
            "site/404.html",
            "site/install.sh",
            "site/llms.txt",
            "site/robots.txt",
            "site/sitemap.xml",
        ]
        for rel in required:
            p = REPO / rel
            self.assertTrue(p.is_file() and p.stat().st_size > 100, f"Missing or empty: {rel}")


if __name__ == "__main__":
    unittest.main()
