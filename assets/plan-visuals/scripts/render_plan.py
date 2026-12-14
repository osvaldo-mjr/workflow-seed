#!/usr/bin/env python3
"""Validate a visual plan (plan.json) and embed it into the plan template.

Usage: python3 -I render_plan.py <plan_dir>
The project settings come from PLAN_CONFIG, else ../assets/plan-config.json.
Writes <plan_dir>/plan.html and prints its path. Exit 2 lists every problem on
stderr, writes nothing and removes an older plan.html. See references/plan-visuals.md.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")
TEMPLATE = os.path.join(ASSETS, "plan-template.html")
MARKER = "/*PLAN_DATA*/"

TASK_BLOCKS = ["module_map", "rules", "sequence", "states", "database", "concurrency", "layout"]
FEATURE_BLOCKS = ["feature_parts", "path_to_production"]
REQUIRED = ["key", "kind", "title", "chat_summary", "findings", "blocks", "left_out",
            "requirements", "tasks", "questions"]
THEME_MODES = ("none", "local_storage", "query")


def config_path():
    return os.environ.get("PLAN_CONFIG") or os.path.join(ASSETS, "plan-config.json")


def load_config(path):
    """Return (config, strings, errors)."""
    try:
        with open(path, encoding="utf-8") as f:
            cfg = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        return None, None, [f"config {path}: {e} (copy plan-config.example.json to plan-config.json)"]
    errors = []
    sizes = cfg.get("sizes")
    if not isinstance(sizes, list) or not sizes:
        errors.append("config sizes: must be a non empty list")
    else:
        for i, z in enumerate(sizes):
            if not isinstance(z, dict) or not all(z.get(k) for k in ("id", "label", "width", "height")):
                errors.append(f"config sizes[{i}]: needs id, label, width and height")
    themes = cfg.get("themes") or {"mode": "none"}
    if themes.get("mode") not in THEME_MODES:
        errors.append(f"config themes.mode: one of {', '.join(THEME_MODES)}")
    elif themes["mode"] != "none" and not themes.get("values"):
        errors.append("config themes.values: needed unless mode is none")
    strings = None
    name = cfg.get("strings")
    if not name:
        errors.append("config strings: missing")
    else:
        try:
            with open(os.path.join(os.path.dirname(os.path.abspath(path)), name), encoding="utf-8") as f:
                strings = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            errors.append(f"config strings {name}: {e}")
    return cfg, strings, errors


def theme_values(cfg):
    themes = cfg.get("themes") or {"mode": "none"}
    return ["default"] if themes.get("mode") == "none" else list(themes["values"])


def _shot_names(layout, cfg):
    states = [{"id": layout.get("before", "before"), "tags": False}] + list(layout.get("states", []))
    for st in states:
        for sz in cfg["sizes"]:
            for th in theme_values(cfg):
                yield f"{st['id']}-{sz['id']}-{th}.png"
                if st.get("tags"):
                    yield f"{st['id']}-{sz['id']}-{th}-tags.png"


def _layout_shape(layout):
    states = layout.get("states") if isinstance(layout, dict) else None
    if not isinstance(states, list) or not states:
        return ["layout.states: must be a non empty list"]
    errors = []
    before = layout.get("before", "before")
    for i, st in enumerate(states):
        if not isinstance(st, dict) or not all(st.get(k) for k in ("id", "url", "label")):
            errors.append(f"layout.states[{i}]: needs id, url and label")
        elif st["id"] == before:
            errors.append(f"layout.states: before state '{before}' must not be listed in states")
    return errors


def validate(plan, plan_dir, cfg):
    errors = []
    for k in REQUIRED:
        if k not in plan:
            errors.append(f"{k}: missing")
    if errors:
        return errors
    kind = plan["kind"]
    if kind not in ("task", "feature"):
        errors.append("kind: must be task or feature")
    blocks = plan["blocks"]
    left = {x.get("block") for x in plan["left_out"]}
    for b in TASK_BLOCKS:
        if b not in blocks and b not in left:
            errors.append(f"{b}: neither in blocks nor in left_out")
        if b in blocks and b in left:
            errors.append(f"{b}: both in blocks and in left_out")
    for b in FEATURE_BLOCKS:
        if kind == "task" and b in blocks:
            errors.append(f"{b}: only in a feature plan")
        if kind == "feature" and b not in blocks:
            errors.append(f"{b}: required in a feature plan")
    for b in blocks:
        if b not in TASK_BLOCKS + FEATURE_BLOCKS:
            errors.append(f"{b}: unknown block")
    for x in plan["left_out"]:
        if not x.get("reason"):
            errors.append(f"{x.get('block')}: left out without a reason")
    if "layout" in blocks:
        layout_errors = _layout_shape(blocks["layout"])
        errors += layout_errors
        if not layout_errors:
            shots = os.path.join(plan_dir, "shots")
            for name in _shot_names(blocks["layout"], cfg):
                if not os.path.isfile(os.path.join(shots, name)):
                    errors.append(f"missing shot shots/{name}")
    for q in plan["questions"]:
        if not q.get("recommendation"):
            errors.append(f"question {q.get('n')}: no recommendation")
    return errors


def embed(template, plan, cfg=None, strings=None):
    cfg = cfg or {}
    data = {"plan": plan, "strings": strings or {},
            "config": {"lang": cfg.get("lang"), "sizes": cfg.get("sizes", []), "themes": cfg.get("themes")}}
    text = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    if MARKER not in template:
        raise ValueError("template has no plan data marker")
    return template.replace(MARKER, text, 1)


def display_path(path, cfg):
    """The page path as the developer opens it: posix, or the Windows path of a WSL file."""
    path = os.path.abspath(path)
    distro = os.environ.get("WSL_DISTRO_NAME")
    if cfg.get("path_display") == "wsl" and distro:
        return "\\\\wsl.localhost\\" + distro + path.replace("/", "\\")
    return path


def main(argv):
    if len(argv) != 2:
        print("usage: render_plan.py <plan_dir>", file=sys.stderr)
        return 2
    plan_dir = argv[1]
    out = os.path.join(plan_dir, "plan.html")
    cfg, strings, errors = load_config(config_path())
    if not errors:
        try:
            with open(os.path.join(plan_dir, "plan.json"), encoding="utf-8") as f:
                plan = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            errors = [f"plan.json: {e}"]
        else:
            errors = validate(plan, plan_dir, cfg)
    if errors:
        if os.path.exists(out):
            os.remove(out)
        for e in errors:
            print(e, file=sys.stderr)
        return 2
    with open(TEMPLATE, encoding="utf-8") as f:
        page = embed(f.read(), plan, cfg, strings)
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    print(display_path(out, cfg))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
