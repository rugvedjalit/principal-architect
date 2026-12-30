#!/usr/bin/env python3
"""
Automated unit tests for capacity_estimator.py and verify_handoff.py.
Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE).
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import capacity_estimator  # noqa: E402
import lookup_kb  # noqa: E402
import verify_handoff  # noqa: E402


class TestCapacityEstimator(unittest.TestCase):
    def test_lean_mvp_classifies_tier1(self) -> None:
        res = capacity_estimator.estimate_capacity(mau=4000, team_size=2)
        self.assertEqual(res["tier"]["number"], 1)
        self.assertGreater(res["traffic_rps"]["burst"], res["traffic_rps"]["expected_peak"])
        self.assertEqual(len(res["unit_economics"]), 3)
        self.assertEqual(res["unit_economics"][0]["scale"], "1x")
        self.assertEqual(res["unit_economics"][2]["scale"], "100x")

    def test_growth_saas_classifies_tier2(self) -> None:
        res = capacity_estimator.estimate_capacity(mau=100_000, dau_ratio=0.3, team_size=6)
        self.assertEqual(res["tier"]["number"], 2)
        self.assertGreater(res["db_connections"]["burst"], res["db_connections"]["expected"])

    def test_regulated_forces_tier3(self) -> None:
        res = capacity_estimator.estimate_capacity(mau=5000, team_size=3, regulated=True)
        self.assertEqual(res["tier"]["number"], 3)

    def test_ai_cost_driver_surfaces(self) -> None:
        res = capacity_estimator.estimate_capacity(
            mau=50_000, dau_ratio=0.3, ai_calls_per_dau=15, ai_cost_per_1k_calls=5.0
        )
        self.assertGreater(res["unit_economics"][0]["ai_monthly_usd_expected"], 0)
        self.assertTrue(any("AI/LLM" in d for d in res["top_cost_sensitivity_drivers"]))

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            capacity_estimator.estimate_capacity(mau=0)
        with self.assertRaises(ValueError):
            capacity_estimator.estimate_capacity(mau=1000, read_ratio=1.5)

    def test_markdown_output_contains_provenance(self) -> None:
        res = capacity_estimator.estimate_capacity(mau=10_000)
        md = capacity_estimator.format_markdown(res)
        self.assertIn("Provenance:", md)
        self.assertIn("100x", md)


class TestVerifyHandoff(unittest.TestCase):
    def _write_clean_tier1(self, root: Path) -> None:
        docs = root / "docs"
        docs.mkdir(parents=True, exist_ok=True)
        (root / "AGENTS.md").write_text(
            "# AGENTS.md\n\nEnv keys: DATABASE_URL, AUTH_SECRET\nEvidence: Verified\n" + "x" * 40,
            encoding="utf-8",
        )
        (root / ".env.example").write_text("DATABASE_URL=\nAUTH_SECRET=\n", encoding="utf-8")
        files = {
            "01-discovery-and-capacity.md": "# Discovery\nRegion: us-east | Date: 2026-12-30 | Estimate\nStatus: Assumed\n" + "a" * 50,
            "03-architecture-data-api.md": "# Architecture\nModular Monolith + Postgres. Evidence: Verified.\n" + "b" * 50,
            "07-build-plan.md": "# Build Plan\nSlice 0, Slice 1, Slice 2. Evidence: Assumed.\n" + "c" * 50,
            "08-security-delivery-cost.md": "# Security & Cost\nPricing Date: 2026-12-30 Region: us-east Estimate $45/mo. Evidence: Assumed.\n" + "d" * 50,
            "11-handoff-pack.md": "# Handoff Pack\nVerdict: GO\n| 1 | Capacity | PASS | None | Verified | Tech Lead |\n" + "e" * 50,
        }
        for name, body in files.items():
            (docs / name).write_text(body, encoding="utf-8")

    def test_clean_tier1_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write_clean_tier1(root)
            res = verify_handoff.verify_directory(root, tier=1)
            self.assertTrue(res["passed"], f"Unexpected errors: {res['errors']}")

    def test_unresolved_tbd_fails_outside_open_questions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write_clean_tier1(root)
            (root / "docs" / "07-build-plan.md").write_text(
                "# Build Plan\nSlice 1: TBD\n" + "a" * 50, encoding="utf-8"
            )
            res = verify_handoff.verify_directory(root, tier=1)
            self.assertFalse(res["passed"])
            self.assertTrue(any("TBD" in e for e in res["errors"]))

    def test_tbd_inside_open_questions_allowed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write_clean_tier1(root)
            (root / "docs" / "01-discovery-and-capacity.md").write_text(
                "# Discovery\nEstimate 2026-12-30 us-east Assumed\n\n## Assumptions & Open Questions\n- Q1: TBD by client\n" + "a" * 50,
                encoding="utf-8",
            )
            res = verify_handoff.verify_directory(root, tier=1)
            self.assertTrue(res["passed"], f"Unexpected errors: {res['errors']}")

    def test_secret_detection_blocks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write_clean_tier1(root)
            (root / "docs" / "08-security-delivery-cost.md").write_text(
                "# Security\nEstimate 2026-12-30\nkey=AKIAIOSFODNN7EXAMPLE\n" + "a" * 50,
                encoding="utf-8",
            )
            res = verify_handoff.verify_directory(root, tier=1)
            self.assertFalse(res["passed"])
            self.assertTrue(any("secret" in e.lower() for e in res["errors"]))

    def test_env_var_drift_blocks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write_clean_tier1(root)
            (root / ".env.example").write_text("DATABASE_URL=\nAUTH_SECRET=\nSTRIPE_WEBHOOK_SECRET=\n", encoding="utf-8")
            res = verify_handoff.verify_directory(root, tier=1)
            self.assertFalse(res["passed"])
            self.assertTrue(any("STRIPE_WEBHOOK_SECRET" in e for e in res["errors"]))

    def test_unowned_p0_blocks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write_clean_tier1(root)
            (root / "docs" / "11-handoff-pack.md").write_text(
                "# Handoff\n| 5 | Security | FAIL | P0 | Unverified | — |\n" + "a" * 50,
                encoding="utf-8",
            )
            res = verify_handoff.verify_directory(root, tier=1)
            self.assertFalse(res["passed"])
            self.assertTrue(any("P0" in e for e in res["errors"]))


class TestLookupKB(unittest.TestCase):
    def test_all_kb_files_parse_and_have_entries(self) -> None:
        res = lookup_kb.query_kb(limit=500)
        self.assertGreaterEqual(res["total_matches"], 110)
        self.assertEqual(res["stale_warnings"], [])

    def test_caching_domain_returns_valkey_and_caffeine(self) -> None:
        res = lookup_kb.query_kb(domain="caching", limit=50)
        names = [r["name"] for r in res["results"]]
        self.assertIn("Valkey", names)
        self.assertIn("Caffeine", names)
        self.assertIn("Cloudflare CDN", names)

    def test_permissive_only_filters_out_agpl_bsl_and_eol(self) -> None:
        res = lookup_kb.query_kb(domain="caching", permissive_only=True, limit=50)
        names = [r["name"] for r in res["results"]]
        self.assertIn("Valkey", names)
        self.assertIn("Garnet (Microsoft)", names)
        self.assertNotIn("Redis", names)
        self.assertNotIn("Dragonfly", names)
        self.assertNotIn("Aerospike", names)

    def test_stale_detection_triggers_past_180_days(self) -> None:
        self.assertTrue(lookup_kb.is_stale("2024-01-01"))
        self.assertFalse(lookup_kb.is_stale("2026-12-30"))


if __name__ == "__main__":
    unittest.main()
