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

    def test_every_known_framework_is_found_as_people_write_it(self) -> None:
        for name in ("Hono", "ElysiaJS", "Koa.js", "AdonisJS", "µWebSockets.js", "Ts.ED", "Encore.ts", "tRPC", "BlackSheep", "Gin", "Go-zero", "Actix Web", "Axum", "Litestar", "Aiohttp", "Symfony", "Vert.x", "Quarkus", "Sinatra", "Hummingbird", "Phoenix", "Dart Frog", "Serverpod", "Drogon"):
            self.assertTrue(lookup_kb.query_kb(domain="frameworks", query=name)["results"], name)

    def test_every_kind_of_technology_has_a_wide_choice(self) -> None:
        known = {"ui": "MUI", "orm": "Prisma", "testing": "Cypress", "loadtest": "k6", "scanners": "Trivy", "databases": "MariaDB", "dataengineering": "Airflow", "ml": "PyTorch", "aiapps": "LangChain", "cloud": "Azure", "cicd": "Jenkins", "kubernetes": "Helm", "baas": "Firebase", "auth": "Keycloak", "payments": "PayPal", "monitoring": "Jaeger", "flags": "Unleash", "cms": "Drupal", "automation": "n8n", "queues": "Sidekiq", "realtime": "SignalR", "email": "Nodemailer", "mobile": "Capacitor", "games": "Godot", "devices": "Zephyr", "languages": "Kotlin", "vpn": "OpenVPN"}
        for domain, name in known.items():
            self.assertTrue(lookup_kb.query_kb(domain=domain, query=name)["results"], f"{domain}: {name}")
            self.assertGreaterEqual(lookup_kb.query_kb(domain=domain)["total_matches"], 15, domain)
        for domain, files in lookup_kb.DOMAIN_MAP.items():
            for name in [files] if isinstance(files, str) else files:
                self.assertTrue((lookup_kb.KB_DIR / name).is_file(), f"{domain}: {name}")

    def test_no_tool_stands_in_two_tables(self) -> None:
        names = [r["name"] for p in lookup_kb.KB_DIR.glob("*.md") for r in lookup_kb.parse_kb_file(p) if p.name in lookup_kb.MORE]
        self.assertEqual(sorted({n for n in names if names.count(n) > 1}), [])

    def test_the_asked_subject_comes_first_and_a_wrong_subject_still_finds_the_tool(self) -> None:
        self.assertEqual(lookup_kb.query_kb(domain="payments")["results"][0]["name"], "Stripe")
        self.assertEqual(lookup_kb.query_kb(domain="ui")["results"][0]["name"], "React")
        self.assertEqual([r["name"] for r in lookup_kb.query_kb(domain="databases", query="jenkins")["results"]], ["Jenkins"])

    def test_every_tool_says_where_when_and_why(self) -> None:
        reasons = []
        for path in sorted(lookup_kb.KB_DIR.glob("*.md")):
            guide = lookup_kb.load_guide(path.name)
            for row in lookup_kb.parse_kb_file(path):
                with self.subTest(tool=row["name"]):
                    told = guide[row["name"]]
                    self.assertTrue(told["where"] and told["when"] and len(told["why"]) > 35)
                    if row["main_use"].startswith("None"):
                        self.assertNotRegex(told["where"], "^(Any|All|Every|New)")
                    reasons.append((row["name"], told["why"]))
        texts = [why for _, why in set(reasons)]
        self.assertEqual(len(texts), len(set(texts)), "two tools must not share the same reason")

    def test_the_reason_is_shown_for_few_results_and_stays_out_of_wide_ones(self) -> None:
        one, wide = lookup_kb.query_kb(query="qdrant"), lookup_kb.query_kb(domain="databases")
        self.assertIn("When: pgvector is proven too slow", lookup_kb.format_markdown(one))
        self.assertNotIn("When: ", lookup_kb.format_markdown(wide))
        self.assertIn("When: ", lookup_kb.format_markdown(wide, why=True))

    def test_old_tools_are_out_of_the_tables_and_name_a_replacement(self) -> None:
        tables = " | ".join(r["name"] for p in lookup_kb.KB_DIR.glob("*.md") for r in lookup_kb.parse_kb_file(p))
        for name, better in (("MinIO", "SeaweedFS"), ("Hapi.js", "Fastify"), ("yii", "Laravel"), ("RedwoodJS", "Next.js"), ("Cordova", "Capacitor"), ("Chef", "Ansible"), ("Spark (Java)", "Javalin")):
            self.assertIn(better, lookup_kb.retired(name)["use_instead"], name)
            self.assertIn(better, tables)
            self.assertIn("Do not start with", lookup_kb.format_markdown(lookup_kb.query_kb(query=name)))
        for name in ("Spark", "Apache Spark", "Jenkins", "Go", "Node.js", "Next.js", "Koa", ""):
            self.assertIsNone(lookup_kb.retired(name), name)

    def test_short_words_stand_alone_and_no_stopped_project_is_listed(self) -> None:
        go = lookup_kb.query_kb(domain="frameworks", query="go", limit=60)["results"]
        self.assertEqual(go[0]["name"], "Go")
        self.assertNotIn("Django", [r["name"] for r in go])
        self.assertFalse([r["name"] for p in lookup_kb.KB_DIR.glob("*.md") for r in lookup_kb.parse_kb_file(p) if lookup_kb.is_over(r)], "stopped projects belong in retired.json")
        self.assertTrue(lookup_kb.is_over({"license_and_gotcha": "**MIT** (**QUIET: last release in 2022**)"}))
        self.assertIn("DO NOT START WITH IT", lookup_kb.describe_fact({"product": "X", "stopped": "it ended"}))

    def test_trial_versions_are_not_the_newest_release(self) -> None:
        import refresh_kb
        answers = {"latest": {"tag_name": "v2.0.0-beta.1"}, "page": [{"tag_name": "v2.0.0-rc.1"}, {"tag_name": "v1.9.0", "prerelease": True}, {"tag_name": "v1.8.2"}]}
        before = refresh_kb.get_json
        refresh_kb.get_json = lambda url, token=None: answers["latest" if url.endswith("/latest") else "page"]
        try:
            self.assertEqual(refresh_kb.newest_release("a/b", None, None)["tag_name"], "v1.8.2")
            self.assertIsNone(refresh_kb.newest_release("a/b", False, None))
        finally:
            refresh_kb.get_json = before

    def test_a_long_quiet_project_is_shown_as_quiet(self) -> None:
        self.assertIn("QUIET: no change since 2020-01-01", lookup_kb.describe_fact({"product": "X", "last_commit": "2020-01-01"}))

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
