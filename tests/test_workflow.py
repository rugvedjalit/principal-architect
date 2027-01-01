#!/usr/bin/env python3
"""
Tests for the approval gates, plan pack, proof runner and handoff checker.
Each test is a way the first version let a bad result through.
Developed by Rugved Jalit (Apache-2.0; see LICENSE and NOTICE).
"""

from __future__ import annotations

import contextlib
import copy
import datetime
import io
import json
import re
import sys
import tempfile
import unittest
import xml.dom.minidom
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import architecture  # noqa: E402
import capacity_estimator  # noqa: E402
import project as tracker  # noqa: E402
import prove  # noqa: E402
import render_pack  # noqa: E402
import verify_handoff  # noqa: E402

EXAMPLE = json.loads((ROOT / "templates" / "project.example.json").read_text(encoding="utf-8"))


def quiet(function, *args):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        code = function(*args)
    return code, out.getvalue()


def filled(template: str) -> str:
    """A template with its blanks replaced by ordinary words."""
    body = (ROOT / "templates" / template).read_text(encoding="utf-8")
    body = re.sub(r"`<[^`\n]*>`|<[a-zA-Z][^>\n]*>", "plain words that describe the library desk project", body)
    return body.replace("TBD", "")


class Project(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "docs").mkdir()
        self.data = copy.deepcopy(EXAMPLE)
        self.data["changes"] = []
        self.data["proofs"] = [
            {"id": f"T{n}", "kind": kind, "what": kind, "command": f"{sys.executable} -c \"print('checked {kind}')\"", "proves": ["R1", "R2", "R3"] if kind == "journey" else []}
            for n, kind in enumerate(prove.KINDS, 1)
        ]
        for r in self.data["requirements"]:
            r.pop("proof", None)
        self.write()

    def write(self) -> None:
        tracker.save(self.root, self.data)

    def reload(self) -> None:
        self.data = tracker.load(self.root)

    def approve(self, *gates: str) -> None:
        for gate in gates:
            code, out = quiet(tracker.main, ["approve", str(self.root), "--gate", gate, "--quote", "yes, go ahead"])
            self.assertEqual(code, 0, out)
        self.reload()

    def documents(self) -> None:
        (self.root / "docs" / "03-DESIGN.md").write_text(filled("small-design.md") + "\nDjango, Django templates, PostgreSQL, Caddy. 4 GB memory.\n", encoding="utf-8")
        (self.root / "docs" / "07-BUILD-PLAN.md").write_text(filled("07-build-plan.md") + "\nSlice 1 covers R1, R2 and R3.\n", encoding="utf-8")
        (self.root / "docs" / "08-SECURITY-AND-OPERATIONS.md").write_text(filled("small-security-and-operations.md"), encoding="utf-8")
        (self.root / "docs" / "11-HANDOFF-PACK.md").write_text(filled("11-handoff-pack.md"), encoding="utf-8")
        (self.root / "AGENTS.md").write_text(filled("AGENTS-contract.md") + "\nDjango, Django templates, PostgreSQL, Caddy\n", encoding="utf-8")

    def code(self) -> None:
        (self.root / "requirements.txt").write_text("Django==5.2\n", encoding="utf-8")
        (self.root / "app").mkdir(exist_ok=True)
        (self.root / "app" / "views.py").write_text("def reserve():\n    return 'saved'\n", encoding="utf-8")
        (self.root / "compose.yaml").write_text("services:\n  db:\n    image: postgres:18\n  caddy:\n    image: caddy:2\n", encoding="utf-8")
        self.code_places()

    def code_places(self) -> None:
        """Every place the deep dive names."""
        for p in self.data["architecture"]["parts"]:
            if p.get("code"):
                path = self.root / p["code"]
                (path if p["code"].endswith("/") else path.parent).mkdir(parents=True, exist_ok=True)
                if not p["code"].endswith("/"):
                    path.write_text("x\n", encoding="utf-8")

    def ready(self) -> None:
        self.approve("scope", "plan")
        self.documents()
        self.code()
        code, out = quiet(prove.main, [str(self.root)])
        self.assertEqual(code, 0, out)
        quiet(tracker.main, ["render", str(self.root)])

    def launch(self) -> dict:
        return verify_handoff.verify(self.root, "launch")

    def assertProblem(self, errors: list[str], words: str) -> None:
        self.assertTrue(any(words in e for e in errors), f"'{words}' not found in:\n" + "\n".join(errors))


class TestGates(Project):
    def test_skipped_question_blocks_until_asked_twice(self) -> None:
        q = next(q for q in self.data["questions"] if "hosting" in q["decides"])
        q.update(status="open", answer="")
        self.assertProblem(tracker.scope_ready(self.data), "hosting")
        q.update(status="assumed", answer="cloud", asked_times=1)
        self.assertProblem(tracker.scope_ready(self.data), "asked again")
        q["asked_times"] = 2
        self.assertEqual(tracker.scope_ready(self.data), [])

    def test_answer_must_make_sense_to_the_next_agent(self) -> None:
        self.data["questions"][1]["answer"] = "b"
        self.data["questions"][2]["ask"] = ""
        errors = tracker.scope_ready(self.data)
        self.assertProblem(errors, "in full words")
        self.assertProblem(errors, "save the full question")

    def test_user_requirement_needs_their_words(self) -> None:
        self.data["requirements"][0]["quote"] = ""
        self.assertProblem(tracker.scope_ready(self.data), "suggested")

    def test_plan_cannot_be_approved_before_scope(self) -> None:
        code, out = quiet(tracker.main, ["approve", str(self.root), "--gate", "plan", "--quote", "yes"])
        self.assertEqual(code, 1)
        self.assertIn("not approved the scope", out)

    def test_false_confirmation_is_caught(self) -> None:
        """The first version marked a database 'confirmed by user' after questions about other things."""
        self.data["decisions"][1]["confirmed_by"] = "Q2"
        self.assertProblem(tracker.plan_ready(self.data), "did not ask about 'database'")
        self.data["decisions"][1]["confirmed_by"] = "Confirmed by user intake"
        self.assertProblem(tracker.plan_ready(self.data), "neither")

    def test_adding_a_feature_after_approval_closes_the_gate(self) -> None:
        self.approve("scope", "plan")
        self.assertEqual(tracker.check_gate(self.root, self.data, "plan"), [])
        self.data["requirements"][3]["scope"] = "in"
        self.assertProblem(tracker.check_gate(self.root, self.data, "scope"), "changed after the user approved")

    def test_new_server_closes_the_plan(self) -> None:
        self.approve("scope", "plan")
        self.data["server"]["where"] = "Rented cloud server"
        self.assertProblem(tracker.check_gate(self.root, self.data, "plan"), "changed after the user approved")

    def test_screen_without_an_approved_request_is_caught(self) -> None:
        self.data["pages"].append({"id": "P9", "name": "TV board", "user": "Visitor", "purpose": "Shows numbers", "blocks": [{"type": "text", "text": "12"}]})
        self.assertProblem(tracker.plan_ready(self.data), "no approved requirement needs it")

    def test_old_fact_left_in_a_document_is_found(self) -> None:
        (self.root / "docs" / "09-DELIVERY.md").write_text("# Delivery\nRuns on Cloud Run in Mumbai.\n", encoding="utf-8")
        self.data["changes"] = [{"id": "C1", "fact": "own server", "affects": ["docs/09-DELIVERY.md"], "updated": ["docs/09-DELIVERY.md"], "old_terms": ["Cloud Run"]}]
        self.assertProblem(tracker.change_errors(self.root, self.data), "still says 'Cloud Run'")


class TestDataMap(Project):
    """Where each kind of data lives is decided before the plan is approved."""

    def problems(self) -> list[str]:
        return tracker.plan_ready(tracker.tidy(self.data))

    def test_example_is_complete(self) -> None:
        self.assertEqual(self.problems(), [])

    def test_plan_without_a_data_map_is_stopped(self) -> None:
        self.data["data_map"] = []
        self.assertProblem(self.problems(), "list each kind of data")

    def test_photos_inside_the_database_are_questioned(self) -> None:
        photo = {"what": "Covers", "kind": "image", "home": "PostgreSQL", "size": "2 GB", "keep": "always", "backup": "nightly"}
        self.data["data_map"].append(photo)
        self.assertProblem(self.problems(), "files belong in file storage")
        photo["home"] = "Server disk folder /srv/files"
        self.assertEqual(self.problems(), [])

    def test_every_home_is_a_planned_technology(self) -> None:
        self.data["data_map"][0]["home"] = "MongoDB"
        self.assertProblem(self.problems(), "not in the technology list")

    def test_a_copy_must_say_how_it_is_rebuilt(self) -> None:
        self.data["data_map"][0]["copies"] = [{"where": "PostgreSQL text search", "updated_by": "trigger", "max_age": "0 seconds"}]
        self.assertProblem(self.problems(), "'rebuild' is empty")

    def test_one_home_only(self) -> None:
        self.data["data_map"].append(dict(self.data["data_map"][0]))
        self.assertProblem(self.problems(), "exactly one home")

    def test_rules_cannot_be_forgotten(self) -> None:
        self.data["rules"] = None
        self.assertProblem(self.problems(), "rules: list the laws")

    def test_industry_file_must_exist(self) -> None:
        self.data["project"]["industry"] = "space travel"
        self.assertProblem(tracker.scope_ready(tracker.tidy(self.data)), "project.industry")
        self.data["project"]["industry"] = "other"
        self.assertEqual(tracker.scope_ready(self.data), [])

    def test_names_are_compared_by_words(self) -> None:
        same, other = tracker._same_part, self.assertFalse
        for a, b in (("PostgreSQL 18", "PostgreSQL text search"), ("PostgreSQL 18 with PostGIS", "PostgreSQL (PostGIS)"), ("Supabase", "Supabase Storage"), ("Cloudflare R2", "R2 bucket"), ("MariaDB", "MariaDB database on the server")):
            self.assertTrue(same(a, b), (a, b))
        for a, b in (("Go", "MongoDB"), ("Django", "a"), ("Database server", "My database"), ("Node.js 24", "Redis 24"), ("", "")):
            other(same(a, b), (a, b))

    def test_usual_places_for_files_are_accepted(self) -> None:
        photo = {"what": "Covers", "kind": "image", "size": "2 GB", "keep": "always", "backup": "nightly"}
        self.data["data_map"].append(photo)
        self.data["technologies"][1]["name"] = "Supabase"
        next(p for p in self.data["architecture"]["parts"] if p["id"] == "db")["tech"] = "Supabase"
        self.data["data_map"][0].update(home="Supabase", copies=[])
        for home in ("Supabase Storage", "Server folder /srv/files", "सर्वर फ़ोल्डर /srv/files", "Git repository", "C:\\files"):
            photo["home"] = home
            self.assertEqual(self.problems(), [], home)
        photo["home"] = "Supabase"
        self.assertProblem(self.problems(), "files belong in file storage")

    def test_files_beside_any_kind_of_database_data_are_questioned(self) -> None:
        self.data["data_map"][0]["kind"] = "map"
        self.data["data_map"][1]["home"] = "PostgreSQL"
        self.assertProblem(self.problems(), "files belong in file storage")

    def test_plain_texts_do_not_vanish(self) -> None:
        for key in ("rules", "to_arrange", "data_map"):
            good, self.data[key] = self.data[key], ["Buy a domain"]
            self.assertProblem(self.problems(), f"{key}: every entry must be an object")
            self.data[key] = good
        for copies in ("Meilisearch", ["Meilisearch"]):
            self.data["data_map"][0]["copies"] = copies
            self.assertProblem(self.problems(), "copies: every entry must be an object")

    def test_dropping_backup_or_rules_after_approval_closes_the_plan(self) -> None:
        self.approve("scope", "plan")
        approved = copy.deepcopy(self.data)
        for change in (lambda d: d["data_map"][0].update(backup="none"), lambda d: d.update(rules=[]), lambda d: d["data_map"][0].update(copies=[])):
            self.data = copy.deepcopy(approved)
            change(self.data)
            self.assertProblem(tracker.check_gate(self.root, self.data, "plan"), "changed after the user approved")

    def test_industry_may_be_written_in_several_ways(self) -> None:
        for value in ("industries/education.md", "Education, finance", ["real estate", "government-ngo"]):
            self.data["project"]["industry"] = value
            self.assertEqual(tracker.scope_ready(tracker.tidy(self.data)), [], value)
        self.data["project"]["industry"] = ["education", "finance", "other"]
        self.assertProblem(tracker.scope_ready(tracker.tidy(self.data)), "one or two")

    def test_price_is_not_bent_to_the_budget(self) -> None:
        """A trial planned an 8 GB government server for 300 rupees a month."""
        self.data["server"].update(already_owned=False, where="Rented cloud server in India", ram_gb="8")
        self.data["cost"].update(currency="INR", monthly_low="300 (estimate)", monthly_high="1000 (estimate)")
        errors = self.problems()
        self.assertProblem(errors, "too good to be true")
        self.assertProblem(errors, "server.price_from is empty")
        self.data["server"]["price_from"] = "DigitalOcean 4 vCPU / 8 GB, USD 48 a month, read 2027-01-01"
        self.data["cost"].update(monthly_low="4,500", monthly_high="6,500")
        self.assertEqual(self.problems(), [])
        self.assertIn("DigitalOcean", render_pack.plan_pack_md(self.data))
        self.data["server"]["price_from"] = "Free plan of a cloud provider, 8 GB, read 2027-01-01"
        self.data["cost"]["monthly_low"] = "0"
        self.assertEqual(self.problems(), [])
        self.data["server"].update(ram_gb="managed by provider", price_from="")
        self.assertEqual(self.problems(), [])

    def test_projects_from_version_2_0_still_work(self) -> None:
        for key in ("format", "data_map", "rules"):
            del self.data[key]
        del self.data["project"]["industry"]
        self.assertEqual(self.problems(), [])

    def test_projects_from_version_2_1_still_work(self) -> None:
        self.data["format"] = "2.1"
        for t in self.data["technologies"]:
            for key in ("layer", "version", "supported_until"):
                del t[key]
        self.assertEqual(self.problems(), [])

    def test_plan_does_not_start_on_a_tool_without_a_future(self) -> None:
        tech = self.data["technologies"][1]
        tech.update(name="Oak", version="17.0.0", supported_until="")
        found = [p for p in self.problems() if "Oak" in p]
        self.assertTrue(found)
        self.assertIn("Hono", found[0])
        tech["keep_because"] = "The shop runs on it today; it moves to Hono before June 2027"
        self.assertLess(len([p for p in self.problems() if "Oak" in p]), len(found))

    def test_plan_names_the_whole_stack_with_versions(self) -> None:
        tech = self.data["technologies"]
        for key, value, problem in (("layer", "", "'layer' must be"), ("version", "latest", "'version' needs the number"), ("supported_until", "", "'supported_until' is empty"), ("version", "12.4", "no security fixes since 2024-11-21")):
            before, tech[1][key] = tech[1][key], value
            self.assertProblem(self.problems(), problem)
            tech[1][key] = before
        tech[1].update(version="service", supported_until="")
        self.assertEqual(self.problems(), [])
        screens = tech.pop()
        self.assertProblem(self.problems(), "nothing is chosen for 'screens' (UI framework)")
        self.data["stack_notes"] = {"screens": "a ready-made product brings its own"}
        self.assertEqual(self.problems(), [])
        tech.append(screens)
        pack = render_pack.plan_pack_md(self.data)
        self.assertLess(pack.index("| UI framework | Django templates"), pack.index("| Backend | Django | 5.2.20 | 2028-04-30"))

    def test_another_main_version_needs_a_new_yes(self) -> None:
        self.approve("scope", "plan")
        self.data["technologies"][1]["version"] = "18.9"
        self.assertEqual(tracker.check_gate(self.root, self.data, "plan"), [])
        self.data["technologies"][1]["version"] = "19.0"
        self.assertProblem(tracker.check_gate(self.root, self.data, "plan"), "changed after the user approved")

    def test_moving_data_after_approval_closes_the_plan(self) -> None:
        self.approve("scope", "plan")
        self.data["data_map"][0]["home"] = "Django"
        self.assertProblem(tracker.check_gate(self.root, self.data, "plan"), "changed after the user approved")

    def test_user_sees_data_and_rules(self) -> None:
        files = render_pack.outputs(self.root, self.data)
        for name in ("00-PLAN-PACK.md", "00-preview.html"):
            self.assertIn("Your information and where it is kept", files[name])
            self.assertIn("Rules that apply", files[name])


class TestIndustries(unittest.TestCase):
    def test_every_file_is_complete_and_short(self) -> None:
        names = tracker.industries()
        self.assertEqual(len(names), 11)
        for name in names:
            body = (ROOT / "industries" / f"{name}.md").read_text(encoding="utf-8")
            self.assertNotIn("{{", body, name)
            self.assertLess(len(body.splitlines()), 75, name)
            self.assertIn("## Rules to check", body, name)
            self.assertRegex(body, r"Checked 20\d\d-\d\d-\d\d", name)
            if name != "other":
                for part in ("**People:**", "**First version", "## Questions worth asking", "## Must never go wrong", "## Data", "## Ready-made first", "## Common mistakes"):
                    self.assertIn(part, body, name)

    def test_links_inside_the_skill_work(self) -> None:
        for path in [*ROOT.glob("*.md"), *(p for folder in ("stages", "references", "industries", "modes", "protocol", "kb") for p in (ROOT / folder).glob("*.md"))]:
            for target in re.findall(r"\]\((\.{1,2}/[^)#\s]+)", path.read_text(encoding="utf-8")):
                self.assertTrue((path.parent / target).exists(), f"{path.name}: {target}")


class TestDevelopmentOnly(unittest.TestCase):
    def test_skill_says_it_never_spends_money(self) -> None:
        self.assertIn("never spend money", (ROOT / "SKILL.md").read_text(encoding="utf-8"))

    def test_only_the_refresh_script_uses_the_internet_and_only_reads(self) -> None:
        for path in (ROOT / "scripts").glob("*.py"):
            body = path.read_text(encoding="utf-8")
            if path.name != "refresh_kb.py":
                self.assertNotRegex(body, r"urllib|http\.client|import socket|import requests|smtplib", path.name)
            else:
                self.assertNotRegex(body, r"\bdata=|\"POST\"|\"PUT\"", path.name)

    def test_no_referral_links(self) -> None:
        for path in [ROOT / "README.md", ROOT / "kb" / "sources.json", *(ROOT / "kb").glob("*.md"), *(ROOT / "industries").glob("*.md"), *(ROOT / "references").glob("*.md")]:
            self.assertNotRegex(path.read_text(encoding="utf-8"), r"[?&](ref|aff|affiliate|utm_\w+|referral\w*)=", path.name)


class TestPlanPack(Project):
    def test_pack_answers_what_people_ask_for(self) -> None:
        files = render_pack.outputs(self.root, self.data)
        pack = files["00-PLAN-PACK.md"]
        for wanted in ("Who uses it", "Technology we will use", "Processor (vCPU)", "4 GB", "Monthly cost", "00-flow-1-journey.svg", "00-preview.html", "our suggestion", "Hard to change later"):
            self.assertIn(wanted, pack)

    def test_flowcharts_are_valid_images_with_every_box(self) -> None:
        for name, body in render_pack.outputs(self.root, self.data).items():
            if name.endswith(".svg"):
                xml.dom.minidom.parseString(body)
        flow = {"title": "Loop & <branch>", "nodes": [{"id": str(n), "label": f"Box {n}"} for n in range(6)], "edges": [{"from": "0", "to": "1"}, {"from": "1", "to": "2"}, {"from": "2", "to": "0", "label": "again"}, {"from": "0", "to": "5"}, {"from": "2", "to": "3"}, {"from": "3", "to": "4"}, {"from": "4", "to": "5"}, {"from": "3", "to": "3"}]}
        svg = render_pack.flow_svg(flow)
        xml.dom.minidom.parseString(svg)
        self.assertEqual(svg.count("Box "), 6)

    def test_user_text_cannot_inject_code_into_the_preview(self) -> None:
        self.data["pages"][0]["name"] = "<script>alert(1)</script>"
        self.assertNotIn("<script>alert(1)", render_pack.preview_html(self.data))

    def test_project_colour_keeps_text_readable(self) -> None:
        self.data["look"] = {"accent": "#FFE08A"}
        self.assertIn("color:#1A202C", render_pack.accent_css(self.data))
        self.data["look"] = {"accent": "red;}</style><script>"}
        self.assertEqual(render_pack.accent_css(self.data), "")

    def test_broken_button_is_caught(self) -> None:
        self.data["pages"][1]["blocks"][2]["buttons"][0]["goto"] = "P77"
        self.assertProblem(tracker.plan_ready(self.data), "unknown page 'P77'")


class TestHandoff(Project):
    def test_complete_project_passes(self) -> None:
        self.ready()
        report = self.launch()
        self.assertEqual(report["errors"], [])
        self.assertEqual(report["verdict"], "GO")

    def test_nonsense_documents_fail(self) -> None:
        """Eleven files saying 'Bananas are yellow' passed the first version."""
        self.ready()
        for path in (self.root / "docs").glob("[01]*.md"):
            if not path.name.startswith("00-"):
                path.write_text("# Doc\nBananas are yellow. Verified. Estimate. Region 2026-12-30.\n" * 9, encoding="utf-8")
        report = self.launch()
        self.assertEqual(report["verdict"], "NO-GO")
        self.assertProblem(report["errors"], "section")

    def test_planned_but_not_built_technology_fails(self) -> None:
        self.ready()
        (self.root / "compose.yaml").write_text("services:\n  db:\n    image: postgres:18\n", encoding="utf-8")
        self.assertProblem(self.launch()["errors"], "'Caddy' is in the approved plan but")

    def test_version_without_security_fixes_fails(self) -> None:
        self.ready()
        (self.root / "Dockerfile").write_text("FROM node:20-alpine\n", encoding="utf-8")
        self.assertProblem(self.launch()["errors"], "node 20 no longer gets security fixes")

    def test_default_secret_fails(self) -> None:
        self.ready()
        (self.root / "compose.yaml").write_text("image: postgres:18\ncaddy:\nPOSTGRES_PASSWORD: ${DB_PASSWORD:-letmein}\n", encoding="utf-8")
        self.assertProblem(self.launch()["errors"], "built-in default password")

    def test_password_on_the_login_screen_fails(self) -> None:
        for line in ("const [loginPass, setLoginPass] = useState('CampDemo#2026');", "function seed(db, demoPassword = 'CampDemo#2026') {}"):
            self.assertRegex(line, verify_handoff.PREFILLED_PASSWORD_RE)
        for line in ("const [password, setPassword] = useState('');", "<input type='password' placeholder='password' />"):
            self.assertNotRegex(line, verify_handoff.PREFILLED_PASSWORD_RE)

    def test_claim_without_a_run_fails(self) -> None:
        self.ready()
        (self.root / "docs" / "proof" / "results.json").unlink()
        self.assertProblem(self.launch()["errors"], "was never run")

    def test_code_changed_after_the_test_fails(self) -> None:
        self.ready()
        (self.root / "app.py").write_text("print('new')\n", encoding="utf-8")
        self.assertProblem(self.launch()["errors"], "older code")

    def test_failing_and_fake_commands(self) -> None:
        self.data["proofs"][0]["command"] = "echo ok"
        self.data["proofs"][1]["command"] = "exit 3"
        self.write()
        code, out = quiet(prove.main, [str(self.root)])
        self.assertEqual(code, 1)
        self.assertIn("REFUSED", out)
        self.assertIn("FAILED", out)

    def test_requirement_without_a_test_fails(self) -> None:
        for p in self.data["proofs"]:
            p["proves"] = ["R1"]
        self.write()
        self.ready()
        self.assertProblem(self.launch()["errors"], "R2 (Librarian can lend and return a book) has no test")

    def test_skipping_needs_the_users_words(self) -> None:
        self.data["proofs"] = [p for p in self.data["proofs"] if p["kind"] != "load"]
        self.data["waivers"] = [{"kind": "load", "reason": "no test machine"}]
        self.write()
        self.ready()
        self.assertProblem(self.launch()["errors"], "no 'load' proof")
        self.data["waivers"][0]["quote"] = "skip it, we are only 10 people"
        self.write()
        self.assertEqual(self.launch()["verdict"], "CONDITIONAL GO")

    def test_building_something_put_off_for_later_fails(self) -> None:
        self.ready()
        path = self.root / "docs" / "07-BUILD-PLAN.md"
        path.write_text(path.read_text(encoding="utf-8") + "\nSlice 9 covers R4\n", encoding="utf-8")
        self.assertProblem(self.launch()["errors"], "builds R4")

    def test_hand_edited_pack_is_noticed(self) -> None:
        self.ready()
        path = self.root / "docs" / "00-REQUIREMENTS.md"
        path.write_text(path.read_text(encoding="utf-8").replace("Passed", "Passed and audited"), encoding="utf-8")
        self.assertProblem(self.launch()["errors"], "does not match")

    def test_files_outside_the_product_do_not_count(self) -> None:
        """A build tool folder or an ignored server key must not undo the recorded tests."""
        (self.root / ".gitignore").write_text(".env\nbackup/ssh/\n*.pem\n", encoding="utf-8")
        self.ready()
        for name, body in {".venv-ui/pyvenv.cfg": "home = x", ".venv-ui/tool.py": "x = 1", "backup/ssh/id": "-----BEGIN OPENSSH PRIVATE KEY-----", "a.pem": "key"}.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf-8")
        self.assertEqual(self.launch()["errors"], [])
        (self.root / "backup" / "copy.sh").write_text("new code", encoding="utf-8")
        self.assertProblem(self.launch()["errors"], "older code")

    def test_section_that_does_not_apply_needs_one_line(self) -> None:
        self.ready()
        path = self.root / "docs" / "03-DESIGN.md"
        body = path.read_text(encoding="utf-8")
        heading = re.findall(r"(?m)^## (.+)$", body)[-1]
        without = body[: body.rindex("## " + heading)]
        path.write_text(without + "\nDjango, Django templates, PostgreSQL, Caddy. 4 GB memory.\n", encoding="utf-8")
        self.assertProblem(self.launch()["errors"], "is missing")
        name = re.sub(r"^\d+[.)]?\s*|\(.*?\)", "", heading)
        path.write_text(without + f"\nDjango, Django templates, PostgreSQL, Caddy. 4 GB memory.\n\nNot needed here: {name} (small project)\n", encoding="utf-8")
        self.assertEqual(self.launch()["errors"], [])

    def test_approved_pack_no_longer_asks_for_a_yes(self) -> None:
        self.ready()
        pack = (self.root / "docs" / "00-PLAN-PACK.md").read_text(encoding="utf-8")
        self.assertIn("You approved this plan", pack)
        self.assertNotIn("until you say yes", pack)


class TestCannotCheat(Project):
    """Ways an outside reviewer got a GO, or a crash, that was not deserved."""

    def change(self, **values) -> None:
        self.data.update(values)
        self.write()

    def test_every_section_marked_not_needed(self) -> None:
        self.ready()
        path = self.root / "docs" / "08-SECURITY-AND-OPERATIONS.md"
        names = [re.sub(r"^\d+[.)]?\s*", "", h) for h in re.findall(r"(?m)^## (.+)$", path.read_text(encoding="utf-8"))]
        path.write_text("Not needed here: " + "; ".join(names), encoding="utf-8")
        self.assertProblem(self.launch()["errors"], "section 'backup and recovery' is missing")

    def test_proof_in_code_must_point_to_code(self) -> None:
        self.data["technologies"][0]["proof_in_code"] = {"file": "docs/project.json", "contains": "Django"}
        self.write()
        self.ready()
        self.assertProblem(self.launch()["errors"], "is in the approved plan but")

    def test_no_program_at_all(self) -> None:
        self.ready()
        (self.root / "app" / "views.py").unlink()
        self.assertProblem(self.launch()["errors"], "no program code")

    def test_fake_commands_joined_together(self) -> None:
        for command in ("echo ok && true", "echo a; echo b", "true || exit 0", "", "cat result.txt"):
            self.assertTrue(prove.is_fake(command), command)
        for command in ("npm test", "echo start && ./test.sh", "python3 proof/load.py | tail"):
            self.assertFalse(prove.is_fake(command), command)

    def test_typed_result_without_an_output_file(self) -> None:
        self.ready()
        (self.root / "docs" / "proof" / "T1.log").unlink()
        self.assertProblem(self.launch()["errors"], "no matching output file")

    def test_secret_in_a_code_folder_named_data(self) -> None:
        self.ready()
        folder = self.root / "app" / "data"
        folder.mkdir()
        (folder / "db.py").write_text("KEY = 'AKIA" + "ABCDEFGHIJKLMNOP'\n", encoding="utf-8")
        errors = self.launch()["errors"]
        self.assertProblem(errors, "AWS access key")
        self.assertProblem(errors, "older code")

    def test_silent_changes_close_the_gate(self) -> None:
        self.approve("scope", "plan")
        approved = copy.deepcopy(self.data)
        for gate, edit in (
            ("scope", lambda d: d["project"].update(mode="plan-only")),
            ("plan", lambda d: d["project"].update(tier=3)),
            ("plan", lambda d: d["server"].update(os="Windows")),
            ("plan", lambda d: d["technologies"][0].update(monthly_cost="99")),
            ("plan", lambda d: d["flows"][0]["nodes"][0].update(label="Something else")),
            ("plan", lambda d: d["to_arrange"].pop()),
        ):
            data = copy.deepcopy(approved)
            edit(data)
            self.assertTrue(tracker.approval_errors(data, gate), gate)
        approved["server"]["os"] = "Windows"
        tracker.save(self.root, approved)
        self.assertIn("OUT OF DATE", quiet(tracker.main, ["status", str(self.root)])[1])

    def test_tick_list_does_not_say_passed_for_old_code(self) -> None:
        self.ready()
        (self.root / "app" / "views.py").write_text("raise RuntimeError\n", encoding="utf-8")
        quiet(tracker.main, ["render", str(self.root)])
        body = (self.root / "docs" / "00-REQUIREMENTS.md").read_text(encoding="utf-8")
        self.assertIn("Out of date", body)
        self.assertNotIn("| Passed |", body)

    def test_documents_in_another_language(self) -> None:
        self.ready()
        self.data["project"]["language"] = "Hindi"
        self.write()
        path = self.root / "docs" / "03-DESIGN.md"
        parts = "\n".join(f"## {n}. \u092d\u093e\u0917 {n}\n\u092f\u0939 \u092a\u0941\u0938\u094d\u0924\u0915\u093e\u0932\u092f \u0915\u093e \u0938\u0930\u0932 \u0935\u093f\u0935\u0930\u0923 \u0939\u0948 \u0914\u0930 \u0907\u0938\u092e\u0947\u0902 \u0938\u092c \u0932\u093f\u0916\u093e \u0939\u0948\u0964" for n in range(1, 7))
        path.write_text(parts + "\nDjango, Django templates, PostgreSQL, Caddy. 4 GiB\n", encoding="utf-8")
        self.assertEqual([e for e in self.launch()["errors"] if "03-DESIGN" in e], [])

    def test_ordinary_code_words_are_not_unfinished_text(self) -> None:
        self.ready()
        path = self.root / "docs" / "03-DESIGN.md"
        good = path.read_text(encoding="utf-8")
        path.write_text(good + "\nReturns Promise<Order> and blocks <script> text.\n", encoding="utf-8")
        self.assertEqual(self.launch()["errors"], [])
        path.write_text(good + "\nThe owner is <name of person>.\n", encoding="utf-8")
        self.assertProblem(self.launch()["errors"], "unfinished text")

    def test_history_may_name_the_old_fact(self) -> None:
        self.data["changes"] = [{"id": "C1", "date": "2027-01-01", "fact": "Switched from Cloud Run to the office PC", "affects": ["AGENTS.md"], "updated": ["AGENTS.md"], "old_terms": ["Cloud Run", ""]}]
        self.write()
        self.documents()
        quiet(tracker.main, ["render", str(self.root)])
        self.assertEqual(tracker.change_errors(self.root, self.data), [])
        self.data["changes"][0]["updated"] = self.data["changes"][0]["affects"] = ["docs/none.md"]
        self.assertProblem(tracker.change_errors(self.root, self.data), "does not exist")

    def test_small_mistakes_in_the_record_do_not_crash(self) -> None:
        self.data["project"]["tier"] = "Tier 2"
        self.data["questions"][0]["asked_times"] = "twice"
        self.data["requirements"][0]["pages"] = self.data["pages"][0]["id"]
        self.data["flows"][0].update(nodes=[], kind="user/journey")
        self.data["pages"][0]["blocks"].append({"type": "table", "columns": "Name", "rows": "none"})
        self.write()
        self.assertEqual(quiet(tracker.main, ["render", str(self.root)])[0], 0)
        self.assertEqual(quiet(tracker.main, ["check", str(self.root), "--gate", "plan", "--ready"])[0], 1)
        self.reload()
        self.assertEqual(self.data["requirements"][0]["pages"], [self.data["pages"][0]["id"]])
        verify_handoff.verify(self.root, "launch")
        self.change(server="my PC")
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(tracker.main(["status", str(self.root)]), 2)

    def test_one_question_cannot_settle_everything(self) -> None:
        self.data["questions"] = [{"id": "Q1", "ask": "All fine?", "answer": "yes, fine", "status": "answered", "decides": list(tracker.REQUIRED_TOPICS)}]
        self.assertProblem(tracker.scope_ready(self.data), "cannot settle 6 topics")

    def test_user_learns_what_to_arrange_before_saying_yes(self) -> None:
        for name in ("00-PLAN-PACK.md", "00-preview.html"):
            self.assertIn("What you need to arrange", render_pack.outputs(self.root, self.data)[name])
        self.data["to_arrange"] = None
        self.assertProblem(tracker.plan_ready(self.data), "to_arrange")

    def test_every_part_of_the_record_is_explained(self) -> None:
        """A small model got stuck reading the scripts to learn the fields."""
        blank = json.loads((ROOT / "templates" / "project.blank.json").read_text(encoding="utf-8"))
        self.assertEqual(set(blank) - set(tracker.FIELDS), {"gates", "format"})
        for name in [*tracker.FIELD_GROUPS, *tracker.FIELDS]:
            code, out = quiet(tracker.main, ["fields", name])
            self.assertEqual(code, 0, name)
            self.assertLess(len(out), 9000, name)

    def test_system_flowchart_shows_the_software(self) -> None:
        for flow in self.data["flows"]:
            for node in flow["nodes"]:
                node["kind"] = "person"
        self.assertProblem(tracker.plan_ready(self.data), "shows the software parts")

    def test_managed_hosting_has_no_odd_units(self) -> None:
        self.data["server"].update(vcpu="managed by provider", ram_gb="managed by provider", disk_gb="managed by provider")
        for body in render_pack.outputs(self.root, self.data).values():
            self.assertNotIn("provider GB", body)

    def test_old_versions_of_common_images(self) -> None:
        cycles = verify_handoff.support_cycles()
        for image, version in (("mysql", "5.7"), ("mariadb", "10.4"), ("ubuntu", "18.04"), ("mongo", "5.0"), ("aspnet", "6.0"), ("node", "16")):
            end = verify_handoff.end_of_support(image, version, cycles)
            self.assertTrue(end == "ended" or (end and end < "2027-01-01"), f"{image} {version}: {end}")


class TestEventSizing(unittest.TestCase):
    def test_says_when_desks_cannot_serve_everyone(self) -> None:
        res = capacity_estimator.estimate_event(30_000, 4, 8, [{"name": "Doctor", "minutes": 5, "desks": 45}])
        doctor = res["stations"][0]
        self.assertFalse(doctor["enough"])
        self.assertEqual(doctor["desks_needed"], 92)
        self.assertIn("Software cannot fix this", capacity_estimator.format_event(res))

    def test_warns_when_desks_are_only_just_enough(self) -> None:
        text = capacity_estimator.format_event(capacity_estimator.estimate_event(30_000, 4, 8, [{"name": "Doctor", "minutes": 5, "desks": 92}]))
        self.assertIn("JUST, no spare", text)
        self.assertIn("will be waiting for Doctor", text)

    def test_short_event_is_not_sized_like_a_yearly_service(self) -> None:
        res = capacity_estimator.estimate_event(30_000, 4, 8)
        self.assertLess(res["storage_gb"]["database"], 10)
        for key in ("vcpu", "ram_gb", "disk_gb"):
            self.assertGreater(res["server"][key], 0)

    def test_bad_station_is_explained(self) -> None:
        with self.assertRaises(ValueError):
            capacity_estimator.parse_station("Doctor")


class TestSkillFiles(unittest.TestCase):
    def test_links_and_size(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(skill.splitlines()), 180)
        for path in ROOT.rglob("*.md"):
            for target in re.findall(r"\]\((\.{1,2}/[^)#]+)\)", path.read_text(encoding="utf-8")):
                if path.parent.name == "templates" or target.startswith("./00-"):
                    continue  # templates link to files inside the user's project
                self.assertTrue((path.parent / target).exists(), f"{path.relative_to(ROOT)} links to missing {target}")

    def test_example_record_is_complete(self) -> None:
        self.assertEqual(tracker.plan_ready(copy.deepcopy(EXAMPLE)), [])


class TestDeepDive(Project):
    """An overview with six boxes is not an architecture."""

    def part(self, pid: str) -> dict:
        return next(p for p in self.data["architecture"]["parts"] if p["id"] == pid)

    def test_the_example_is_complete_and_written_down(self) -> None:
        self.assertEqual(architecture.errors(self.data), [])
        files = render_pack.outputs(self.root, self.data)
        paper = files["00-ARCHITECTURE.md"]
        self.assertIn("  - **Reservations** (Software): Holds one copy", paper)
        for words in ("POST /books/<id>/reserve", "one open hold for each copy (unique)", "does not wait", "Someone was faster", "Runs by itself"):
            self.assertIn(words, paper)
        self.assertIn("Find books, Reservations, Lending desk, End old holds", files["00-PLAN-PACK.md"])

    def test_a_new_plan_needs_it_and_an_old_one_does_not(self) -> None:
        del self.data["architecture"]
        self.assertProblem(tracker.plan_ready(self.data), "split the system into its parts")
        self.assertNotIn("00-ARCHITECTURE.md", render_pack.outputs(self.root, self.data))
        self.data["format"] = "2.2"
        self.assertEqual([e for e in tracker.plan_ready(self.data) if "architecture" in e], [])
        self.data["architecture"] = {"parts": [{"id": "a"}]}
        self.assertProblem(tracker.plan_ready(self.data), "architecture part 'a'")
        for broken in ([], "text", {"parts": "text", "links": [1], "paths": None}):
            self.data.update(format="2.3", architecture=broken)
            self.assertProblem(tracker.plan_ready(self.data), "split the system into its parts")

    def test_shallow_or_wrong_maps_are_refused(self) -> None:
        cases = [
            (lambda d: [p.update({"in": ""}) for p in d["parts"] if p.get("in") == "app"], "part 'app': look inside it"),
            (lambda d: self.part("reserve").pop("steps"), "'steps' is empty"),
            (lambda d: self.part("expire").pop("fails"), "'fails' is empty"),
            (lambda d: self.part("db").pop("holds"), "'holds' is empty"),
            (lambda d: self.part("reserve").update({"in": "shop"}), "inside 'shop', which does not exist"),
            (lambda d: self.part("app").update({"in": "reserve"}), "inside itself"),
            (lambda d: self.part("dump").update({"in": ""}), "only one component inside"),
            (lambda d: d["parts"].append(dict(self.part("db"))), "two parts have the id 'db'"),
            (lambda d: d["links"][0].update(to="cloud"), "part 'cloud' does not exist"),
            (lambda d: d["links"][0].update({"from": "app", "to": "reserve"}), "one is inside the other"),
            (lambda d: d["links"][2].update(how="", wait="sometimes"), "'how' is empty"),
            (lambda d: d["links"][2].update(wait="sometimes"), "'wait' must be"),
            (lambda d: d.update(links=[k for k in d["links"] if "lend" not in (k["from"], k["to"])]), "nothing is connected to it"),
            (lambda d: d.update(paths=[]), "at least one important action"),
            (lambda d: d["paths"][0]["steps"][1].update(to="check"), "no link joins 'web' and 'check'"),
            (lambda d: [s.pop("if_fails", 0) for s in d["paths"][0]["steps"]], "what happens 'if_fails'"),
            (lambda d: [p.update(requirements=["R1"]) for p in d["parts"]], "responsible for R2"),
            (lambda d: self.part("app").update(requirements=["R1", "R77"]), "R77, which is not a requirement"),
            (lambda d: self.part("web").update(tech="nginx", name="Door"), "'Caddy' is in the tech stack"),
        ]
        good = copy.deepcopy(self.data)
        for change, problem in cases:
            with self.subTest(problem):
                self.data = copy.deepcopy(good)
                change(self.data["architecture"])
                self.assertProblem(architecture.errors(self.data), problem)

    def test_the_whole_system_is_one_drawing(self) -> None:
        paper, pack = (render_pack.outputs(self.root, self.data)[n] for n in ("00-ARCHITECTURE.md", "00-PLAN-PACK.md"))
        for words in ("flowchart LR", 'subgraph z2["Office PC"]', "port 80, 443", "| Microservices | Five programs", "Load balancer", "22 only from the office network"):
            self.assertIn(words, paper)
        self.assertEqual(paper.count("subgraph "), paper.count("\n  end"))
        self.assertIn("Architecture: Modular monolith", pack)

    def test_the_drawing_must_be_complete(self) -> None:
        def services(d: dict) -> None:
            d["style"]["name"] = "Microservices"
            d["parts"].append({**self.part("app"), "id": "pay", "name": "Payments"})
            d["links"].append({"from": "pay", "to": "db", "what": "payments", "how": "SQL", "wait": "waits"})

        cases = [
            (lambda d: d.pop("style"), "architecture.style: 'name' is empty"),
            (lambda d: d["style"]["not_chosen"].pop(), "at least 2 other styles"),
            (lambda d: d.update(places=[]), "name every device, computer"),
            (lambda d: d["places"][2].pop("open"), "place 'pc': 'open' is empty"),
            (lambda d: d["places"][0].update(kind="phone"), "place 'hand': 'kind' must be"),
            (lambda d: d["places"][0].update({"in": "moon"}), "inside 'moon', which does not exist"),
            (lambda d: d["places"][0].update({"in": "hand"}), "place 'hand': it is inside itself"),
            (lambda d: d["places"].append({"id": "x", "name": "X", "kind": "device"}), "place 'x': nothing runs there"),
            (lambda d: d["places"].append(dict(d["places"][0])), "two places have the same id"),
            (lambda d: self.part("app").pop("tier"), "part 'app': 'tier' must be"),
            (lambda d: self.part("app").update(runs="cloud"), "part 'app': 'runs' must be"),
            (lambda d: self.part("db").pop("port"), "part 'db': 'port' is empty"),
            (lambda d: d["later"][0].pop("when"), "needs name, tier, does, and when"),
            (lambda d: d.update(later=[]), "name what is added first"),
            (lambda d: self.part("web").update(tier="care") or d["later"].pop(), "nothing stands in 'edge'"),
            (lambda d: d["style"].update(name="Microservices"), "at least 2 parts in tier 'app'"),
            (services, "2 services use the same store"),
        ]
        good = copy.deepcopy(self.data)
        for change, problem in cases:
            with self.subTest(problem):
                self.data = copy.deepcopy(good)
                change(self.data["architecture"])
                self.assertProblem(architecture.errors(self.data), problem)
        self.data = copy.deepcopy(good)
        services(self.data["architecture"])
        self.part("db")["tier"] = "async"  # a message broker may be shared
        self.assertEqual([e for e in architecture.errors(self.data) if "same store" in e], [])
        self.data = copy.deepcopy(good)
        for key in ("style", "places", "later"):  # a record from version 2.3 keeps its own rules
            self.data["architecture"].pop(key)
        self.data["format"] = "2.3"
        self.assertEqual(architecture.errors(self.data), [])

    def test_code_folders_are_looked_up_at_the_end(self) -> None:
        self.assertEqual(len(verify_handoff.missing_code(self.root, self.data)), 7)
        self.code_places()
        self.assertEqual(verify_handoff.missing_code(self.root, self.data), [])
        self.part("web")["code"] = "../outside"
        self.assertEqual(len(verify_handoff.missing_code(self.root, self.data)), 1)


if __name__ == "__main__":
    unittest.main()
