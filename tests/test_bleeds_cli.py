"""End-to-end CLI parity and multi-process concurrency test suite for bleeds."""
from __future__ import annotations

import pathlib
import sys
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "evals"))

import importlib.util  # noqa: E402


def _load_eval_module():
    spec = importlib.util.spec_from_file_location("bleeds_run_eval", REPO / "evals" / "run-eval.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


EVAL_MOD = _load_eval_module()


class BleedsCliTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        if not (REPO / "bleeds").exists():
            raise unittest.SkipTest("Run `just build` first to compile ./bleeds")

    def test_dropin_parity_contract(self) -> None:
        result = EVAL_MOD.eval_dropin_parity()
        failed = [c for c in result["checks"] if not c["ok"]]
        self.assertTrue(result["all_passed"], f"Failed parity checks: {failed}")
        self.assertGreaterEqual(result["total"], 30)

    def test_16_process_concurrency_and_sqlite_integrity(self) -> None:
        result = EVAL_MOD.eval_concurrency()
        self.assertTrue(result["ok"], f"Concurrency failure: {result}")
        self.assertEqual(result["claim_winners"], 1)
        self.assertEqual(result["claim_clean_rejects"], 15)
        self.assertEqual(result["claim_unexpected_errors"], 0)
        self.assertEqual(result["sqlite3_integrity"], "ok")


if __name__ == "__main__":
    unittest.main()
