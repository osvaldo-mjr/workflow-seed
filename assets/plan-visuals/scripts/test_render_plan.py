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


def minimal_plan():
    return {
        "key": "T-1", "kind": "task", "title": "Example", "chips": ["Small"],
        "status": "waiting for your approval", "chat_summary": "Summary.",
        "findings": [{"mark": "🟢", "text": "Finding."}],
        "blocks": {"module_map": {"mermaid": "flowchart LR\n  A --> B", "changes": []}},
        "left_out": [{"block": b, "reason": "does not apply"} for b in TASK_BLOCKS if b != "module_map"],
        "requirements": [{"id": "R1", "text": "Requirement."}],
        "tasks": [{"id": "T1", "what": "x", "files": "a.ts", "reqs": "R1", "test": "t", "depends": "", "model": "small"}],
        "parallel_note": "",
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
