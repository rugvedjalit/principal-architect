#!/usr/bin/env python3
"""
Automated unit tests for capacity_estimator.py and lookup_kb.py.
Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE).
"""

from __future__ import annotations

import datetime
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import capacity_estimator  # noqa: E402
import lookup_kb  # noqa: E402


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


class TestLookupKB(unittest.TestCase):
    def test_all_kb_files_parse_and_have_entries(self) -> None:
        res = lookup_kb.query_kb(limit=500)
        self.assertGreaterEqual(res["total_matches"], 110)
        self.assertTrue(all(len(r["license_and_gotcha"]) > 2 for r in res["results"]))

    def test_facts_show_support_dates_and_old_versions(self) -> None:
        line = lookup_kb.describe_fact({"product": "X", "site": "https://x", "cycles": [{"cycle": "1", "eol": "2026-04-30"}, {"cycle": "2", "eol": "2028-04-30"}]}, datetime.date(2027, 1, 1))
        self.assertIn("2 (until 2028-04-30)", line)
        self.assertNotIn("2026-04-30", line)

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
        self.assertFalse(lookup_kb.is_stale(datetime.date.today().isoformat()))


if __name__ == "__main__":
    unittest.main()
