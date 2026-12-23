"""Tests of render_plan.py. Run: python3 -I test_render_plan.py"""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

_DIRS = []


def tmpdir():
    d = tempfile.mkdtemp()
    _DIRS.append(d)
    return d

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")
sys.path.insert(0, HERE)
import render_plan  # noqa: E402

TASK_BLOCKS = render_plan.TASK_BLOCKS


def example_config(dir_, **changes):
    """A config file built from plan-config.example.json, with its strings file beside it."""
    with open(os.path.join(ASSETS, "plan-config.example.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    cfg.update(changes)
    shutil.copy(os.path.join(ASSETS, "strings.en.json"), dir_)
    path = os.path.join(dir_, "plan-config.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(cfg, f)
    return path


MAP = ('flowchart TB\n  subgraph Core\n    A["<b>1</b> a.ts"]:::changed\n    B["b.ts"]:::reused\n  end\n  A --> B\n'
       "  classDef changed fill:#ffe7a3,stroke:#b8860b,color:#111\n  classDef reused fill:#e3e3e3,stroke:#888,color:#111")
RULES = 'flowchart TB\n  S["Start"] --> Q{"Ok?"}\n  Q -- yes --> E1(["R1: done"])\n  Q -- no --> E2(["R2: refused"])'


def minimal_plan():
    return {
        "key": "T-1", "kind": "task", "title": "Example", "chips": ["Small"],
        "status": "waiting for your approval", "chat_summary": "Summary.",
        "findings": [{"mark": "🟢", "text": "Finding."}],
        "business": [], "reuse": {"none": "no interface and no shared logic"},
        "quality": {"categories": [{"name": "Security and privacy", "applies": False, "why": "nothing is written"}]},
        "blocks": {"module_map": {"mermaid": MAP, "changes": [
            {"n": 1, "kind": "changed", "before": "old", "after": "new", "affected": "nobody"}]}},
        "left_out": [{"block": b, "reason": "does not apply"} for b in TASK_BLOCKS if b != "module_map"],
        "requirements": [{"id": "R1", "text": "Requirement.", "origin": "task"}],
        "tasks": [{"id": "T1", "what": "x", "files": "a.ts", "reqs": "R1", "test": "t", "depends": "", "model": "small"}],
        "questions": [{"n": 1, "text": "Question?", "recommendation": "Yes."}],
    }


class Validate(unittest.TestCase):
    def setUp(self):
        self.d = tmpdir()
        self.cfg, _, errors = render_plan.load_config(example_config(self.d))
        self.assertEqual(errors, [])
        self.plan = minimal_plan()

    def v(self):
        return render_plan.validate(self.plan, self.d, self.cfg)

    def test_minimal_plan_is_valid(self):
        self.assertEqual(self.v(), [])

    def test_block_must_be_present_or_left_out(self):
        self.plan["left_out"] = [x for x in self.plan["left_out"] if x["block"] != "sequence"]
        self.assertIn("sequence: neither in blocks nor in left_out", self.v())

    def test_left_out_needs_reason(self):
        self.plan["left_out"][0]["reason"] = ""
        self.assertIn(f"{self.plan['left_out'][0]['block']}: left out without a reason", self.v())

    def test_feature_blocks_refused_in_task(self):
        self.plan["blocks"]["feature_parts"] = {"mermaid": "flowchart LR\n  A --> B", "note": ""}
        self.assertIn("feature_parts: only in a feature plan", self.v())

    def test_feature_plan_needs_feature_blocks(self):
        self.plan["kind"] = "feature"
        self.assertIn("path_to_production: required in a feature plan", self.v())

    def _layout(self, layout):
        self.plan["left_out"] = [x for x in self.plan["left_out"] if x["block"] != "layout"]
        self.plan["blocks"]["layout"] = layout
        return self.v()

    def test_missing_screenshot_refused_per_configured_size_and_theme(self):
        r = self._layout({"before": "before", "states": [{"id": "after", "label": "After", "url": "/x", "tags": True}]})
        # 3 sizes x 2 themes x (before + after + after with tags)
        self.assertEqual(len([e for e in r if e.startswith("missing shot")]), 18)

    def test_shot_names_follow_the_config(self):
        self.cfg["sizes"] = [{"id": "wide", "label": "Wide", "width": 1600, "height": 900}]
        self.cfg["themes"] = {"mode": "none"}
        r = self._layout({"before": "before", "states": [{"id": "after", "label": "After", "url": "/x"}]})
        self.assertEqual(sorted(e for e in r if e.startswith("missing shot")),
                         ["missing shot shots/after-wide-default.png", "missing shot shots/before-wide-default.png"])

    def test_layout_without_states_refused(self):
        self.assertIn("layout.states: must be a non empty list", self._layout({"before": "before"}))

    def test_layout_state_needs_id_url_label(self):
        self.assertIn("layout.states[0]: needs id, url and label", self._layout({"before": "before", "states": [{"id": "after"}]}))

    def test_before_listed_in_states_refused(self):
        r = self._layout({"before": "before", "states": [{"id": "before", "label": "B", "url": "/x"}]})
        self.assertIn("layout.states: before state 'before' must not be listed in states", r)

    def test_question_needs_recommendation(self):
        self.plan["questions"][0]["recommendation"] = ""
        self.assertIn("question 1: no recommendation", self.v())

    def has(self, start):
        errors = self.v()
        self.assertTrue(any(e.startswith(start) for e in errors), errors)

    # ---- the sections every plan has

    def test_business_reuse_and_quality_are_required(self):
        for k in ("business", "reuse", "quality"):
            del self.plan[k]
        errors = self.v()
        for k in ("business", "reuse", "quality"):
            self.assertIn(f"{k}: missing", errors)

    def test_business_rule_needs_id_mark_and_text(self):
        self.plan["business"] = [{"id": "B1", "mark": "?", "text": ""}]
        self.has("business[0].mark: must be one of")
        self.has("business[0].text: missing or empty")

    def test_business_rule_may_be_a_conflict(self):
        self.plan["business"] = [{"id": "B1", "mark": "⚠", "text": "Two sources disagree."}]
        self.assertEqual(self.v(), [])

    def test_reuse_needs_rows_a_line_or_a_reason(self):
        self.plan["reuse"] = {}
        self.assertIn("reuse: needs rows, as_is, or none with the reason", self.v())

    def test_reuse_row_needs_a_known_choice(self):
        self.plan["reuse"] = {"rows": [{"piece": "Button", "choice": "copy", "what": "x", "why": "y"}]}
        self.has("reuse.rows[0].choice: must be one of adapt, create, reuse")

    def test_quality_category_needs_applies_and_why(self):
        self.plan["quality"] = {"categories": [{"name": "Mobile", "applies": "yes", "why": ""}]}
        self.has("quality.categories[0].applies: must be true or false")
        self.has("quality.categories[0].why: missing or empty")

    def test_requirement_needs_its_origin(self):
        del self.plan["requirements"][0]["origin"]
        self.assertIn("requirements[0].origin: missing or empty", self.v())

    def test_requirement_needs_a_task(self):
        self.plan["requirements"].append({"id": "R2", "text": "Other.", "origin": "task"})
        self.assertIn("requirement R2: no task covers it", self.v())

    # ---- questions, approval and the plan check

    def test_options_need_letters_and_a_lettered_recommendation(self):
        q = self.plan["questions"][0]
        q["options"] = ["a. one", "two"]
        self.has("question 1.options: each starts with its own letter")
        q["options"] = ["a. one", "b. two"]
        q["recommendation"] = "a sensible default"
        self.has("question 1.recommendation: must start with the letter of an option")
        q["recommendation"] = "b, because it is cheaper"
        q["weak"] = "c"
        self.has("question 1.weak: must be the letter of an option")
        q["weak"] = "a"
        self.assertEqual(self.v(), [])

    def approve(self):
        self.plan["approval"] = {"answer": "approved", "at": "2026-01-14"}
        self.plan["questions"][0]["answer"] = "approved as recommended"

    def test_an_approved_plan_records_every_answer(self):
        self.plan["approval"] = {"answer": "approved", "at": "2026-01-14"}
        self.assertIn("question 1: the plan is approved and this question has no answer", self.v())
        self.approve()
        self.assertEqual(self.v(), [])

    def test_plan_check_needs_an_approved_plan(self):
        self.plan["check"] = {"items": [{"id": "R1", "status": "done", "evidence": ""}]}
        self.assertIn("check: a plan that was not approved has no plan check", self.v())

    def test_plan_check_items_name_plan_items_and_carry_evidence(self):
        self.approve()
        self.plan["check"] = {"items": [
            {"id": "R1", "status": "done", "evidence": ""}, {"id": "Q1", "status": "done"},
            {"id": "C1", "status": "done"}, {"id": "T1", "status": "partial", "evidence": ""},
            {"id": "R9", "status": "done"}, {"id": "T1", "status": "finished"}]}
        errors = self.v()
        self.assertEqual(len(errors), 3, errors)
        self.has("check.items[3].evidence: needed when the status is not done")
        self.has("check.items[4].id: R9 is not a requirement")
        self.has("check.items[5].status: must be one of")

    # ---- rules that read the diagrams

    def test_legend_line_must_be_exact(self):
        self.plan["blocks"]["module_map"]["mermaid"] = MAP.replace("#ffe7a3", "#ffff00")
        self.has("module_map.mermaid: legend line must be exactly")

    def test_class_used_without_its_legend_line(self):
        self.plan["blocks"]["module_map"]["mermaid"] = MAP.replace("  classDef reused fill:#e3e3e3,stroke:#888,color:#111", "")
        self.has("module_map.mermaid: uses class 'reused' without defining it")

    def test_map_numbers_and_change_rows_must_match(self):
        self.plan["blocks"]["module_map"]["changes"].append({"n": 2, "kind": "new", "after": "x", "affected": "y"})
        self.assertIn("module_map: changes row 2 does not appear in the diagram", self.v())
        self.plan["blocks"]["module_map"]["changes"] = [{"n": 2, "kind": "new", "after": "x", "affected": "y"}]
        self.assertIn("module_map: number 1 is in the diagram and has no row in changes", self.v())

    def test_a_changed_piece_says_what_it_was(self):
        del self.plan["blocks"]["module_map"]["changes"][0]["before"]
        self.assertIn("module_map.changes[0].before: missing or empty", self.v())

    def _rules(self):
        self.plan["left_out"] = [x for x in self.plan["left_out"] if x["block"] != "rules"]
        self.plan["blocks"]["rules"] = {"mermaid": RULES}

    def test_every_requirement_is_an_end_of_the_rules_or_says_it_is_outside(self):
        self._rules()
        errors = self.v()
        self.assertIn("rules: R2 is in the diagram and is not a requirement", errors)
        self.plan["requirements"].append({"id": "R2", "text": "Refused.", "origin": "task"})
        self.plan["requirements"].append({"id": "R3", "text": "Never logs the token.", "origin": "N4"})
        self.plan["tasks"][0]["reqs"] = "R1, R2, R3"
        self.has("rules: requirement R3 does not appear in the diagram")
        self.plan["requirements"][2]["outside_rules"] = True
        self.assertEqual(self.v(), [])

    def test_state_arrow_needs_its_row(self):
        self.plan["left_out"] = [x for x in self.plan["left_out"] if x["block"] != "states"]
        self.plan["blocks"]["states"] = {"mermaid": "stateDiagram-v2\n  [*] --> A: t1\n  A --> B: t2",
                                         "transitions": [{"code": "t1", "from_to": "start → A", "cause": "created"}]}
        self.assertEqual(self.v(), ["states: arrow t2 has no row in transitions"])

    def test_concurrency_needs_both_cases_numbered(self):
        self.plan["left_out"] = [x for x in self.plan["left_out"] if x["block"] != "concurrency"]
        case = {"title": "A first", "result": "A wins", "mermaid": "sequenceDiagram\n  A->>DB: lock",
                "rows": [{"n": 1, "left": "locks", "db": "locked", "right": ""}]}
        self.plan["blocks"]["concurrency"] = {"scenario": "Two at once", "cases": [case]}
        self.has("concurrency.cases: needs both cases")
        self.has("concurrency.cases[0].mermaid: must contain autonumber")

    def test_database_block_needs_steps_and_production_answers(self):
        self.plan["left_out"] = [x for x in self.plan["left_out"] if x["block"] != "database"]
        self.plan["blocks"]["database"] = {"tables": [{"name": "t", "status": "new", "columns": [{"name": "id", "kind": "new"}]}],
                                           "steps": [], "production": []}
        self.has("database.steps: must be a non-empty list of strings")
        self.has("database.production: must not be empty")


class Config(unittest.TestCase):
    def test_missing_strings_file_refused(self):
        d = tmpdir()
        path = example_config(d, strings="strings.xx.json")
        _, _, errors = render_plan.load_config(path)
        self.assertTrue(any(e.startswith("config strings strings.xx.json") for e in errors), errors)

    def test_bad_theme_mode_and_size_refused(self):
        d = tmpdir()
        path = example_config(d, themes={"mode": "cookie"}, sizes=[{"id": "x"}])
        _, _, errors = render_plan.load_config(path)
        self.assertIn("config sizes[0]: needs id, label, width and height", errors)
        self.assertIn("config themes.mode: one of none, local_storage, query", errors)

    def test_strings_file_must_have_every_key(self):
        d = tmpdir()
        path = example_config(d, strings="strings.xx.json")
        with open(os.path.join(d, "strings.xx.json"), "w", encoding="utf-8") as f:
            json.dump({"plan": "Plano"}, f)
        _, _, errors = render_plan.load_config(path)
        self.assertTrue(any(e.startswith("config strings strings.xx.json: missing the keys") for e in errors), errors)

    def test_accent_must_be_a_hex_color(self):
        d = tmpdir()
        _, _, errors = render_plan.load_config(example_config(d, accent="blue"))
        self.assertIn("config accent: must be a hex color such as #2bd9e4", errors)

    def test_missing_config_names_the_example(self):
        _, _, errors = render_plan.load_config("/nonexistent/plan-config.json")
        self.assertIn("plan-config.example.json", errors[0])


class Embed(unittest.TestCase):
    def test_script_close_is_escaped(self):
        plan = minimal_plan()
        plan["findings"][0]["text"] = "</script><img src=x onerror=alert(1)>"
        out = render_plan.embed('<script id="plan-data" type="application/json">/*PLAN_DATA*/</script>', plan)
        self.assertNotIn("</script><img", out)
        self.assertIn("<\\/script>", out)

    def test_strings_and_sizes_are_embedded(self):
        out = render_plan.embed("/*PLAN_DATA*/", minimal_plan(), {"lang": "pt", "sizes": [{"id": "s"}]}, {"plan": "Plano"})
        data = json.loads(out)
        self.assertEqual(data["strings"]["plan"], "Plano")
        self.assertEqual(data["config"]["lang"], "pt")
        self.assertEqual(data["config"]["sizes"], [{"id": "s"}])

    def test_template_has_the_marker_once_and_every_text_it_asks_for(self):
        import re
        with open(os.path.join(ASSETS, "plan-template.html"), encoding="utf-8") as f:
            template = f.read()
        self.assertEqual(template.count(render_plan.MARKER), 1)
        with open(os.path.join(ASSETS, "strings.en.json"), encoding="utf-8") as f:
            strings = json.load(f)
        asked = set(re.findall(r"\bTF?\('([a-z_0-9]+)'", template))
        self.assertEqual(sorted(k for k in asked if k not in strings and not k.endswith("_")), [])


class Example(unittest.TestCase):
    def test_the_example_plan_is_valid(self):
        d = tmpdir()
        cfg, _, errors = render_plan.load_config(example_config(d))
        self.assertEqual(errors, [])
        with open(os.path.join(ASSETS, "example-plan", "plan.json"), encoding="utf-8") as f:
            plan = json.load(f)
        self.assertEqual(render_plan.validate(plan, d, cfg), [])


class Cli(unittest.TestCase):
    def run_cli(self, plan_dir, cfg_path):
        env = dict(os.environ, PLAN_CONFIG=cfg_path)
        return subprocess.run([sys.executable, "-I", os.path.join(HERE, "render_plan.py"), plan_dir],
                              capture_output=True, text=True, env=env)

    def test_writes_page_and_refuses_a_bad_plan(self):
        cfgdir = tmpdir()
        cfg = example_config(cfgdir)
        d = tmpdir()
        with open(os.path.join(d, "plan.json"), "w") as f:
            json.dump(minimal_plan(), f)
        r = self.run_cli(d, cfg)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(os.path.exists(os.path.join(d, "plan.html")))

        p = minimal_plan()
        p["left_out"] = []
        with open(os.path.join(d, "plan.json"), "w") as f:
            json.dump(p, f)
        r = self.run_cli(d, cfg)
        self.assertEqual(r.returncode, 2)
        self.assertIn("sequence: neither in blocks nor in left_out", r.stderr)
        self.assertFalse(os.path.exists(os.path.join(d, "plan.html")), "a failed render removes the old page")

    def test_bad_config_fails_without_a_page(self):
        d = tmpdir()
        with open(os.path.join(d, "plan.json"), "w") as f:
            json.dump(minimal_plan(), f)
        r = self.run_cli(d, "/nonexistent/plan-config.json")
        self.assertEqual(r.returncode, 2)
        self.assertFalse(os.path.exists(os.path.join(d, "plan.html")))


if __name__ == "__main__":
    try:
        unittest.main()
    finally:
        for d in _DIRS:
            shutil.rmtree(d, ignore_errors=True)
