#!/usr/bin/env python3
"""Validate a visual plan (plan.json) and embed it into the plan template.

Usage: python3 -I render_plan.py <plan_dir>
The project settings come from PLAN_CONFIG, else ../assets/plan-config.json.
Writes <plan_dir>/plan.html and prints its path. Exit 2 lists every problem on
stderr, one per line, writes nothing and removes an older plan.html.
Standard library only. See references/plan-visuals.md.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")
TEMPLATE = os.path.join(ASSETS, "plan-template.html")
BASE_STRINGS = os.path.join(ASSETS, "strings.en.json")
MARKER = "/*PLAN_DATA*/"

TASK_BLOCKS = ["module_map", "rules", "sequence", "states", "database", "concurrency", "layout"]
FEATURE_BLOCKS = ["feature_parts", "path_to_production"]
REQUIRED = ["key", "kind", "title", "chat_summary", "findings", "business", "reuse", "quality",
            "blocks", "left_out", "requirements", "tasks", "questions"]
THEME_MODES = ("none", "local_storage", "query")
MARKS = ["🟢", "🟡", "🔴"]
BUSINESS_MARKS = MARKS + ["⚠"]
CHANGE_KINDS = ["new", "changed", "removed"]
FIELD_KINDS = ["new", "changed", "removed", "same"]
TRANSITION_KINDS = ["forbidden", "no_arrow", "changed"]
CHOICES = ["adapt", "create", "reuse"]
STATUSES = ["done", "partial", "not_done", "changed", "not_in_diff"]
REUSE_LINES = ["as_is", "tokens", "raw", "not_drawn", "could_not", "updates"]

LEGEND = {
    "new": "classDef new fill:#b7ebc4,stroke:#2e7d32,color:#111",
    "changed": "classDef changed fill:#ffe7a3,stroke:#b8860b,color:#111",
    "reused": "classDef reused fill:#e3e3e3,stroke:#888,color:#111",
    "removed": "classDef removed fill:#f7b4b4,stroke:#b33,color:#111",
}


# ---- the project settings --------------------------------------------------

def config_path():
    return os.environ.get("PLAN_CONFIG") or os.path.join(ASSETS, "plan-config.json")


def base_string_keys():
    """The keys every texts file must have: those of strings.en.json."""
    try:
        with open(BASE_STRINGS, encoding="utf-8") as f:
            return list(json.load(f))
    except (OSError, json.JSONDecodeError):
        return []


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
    accent = cfg.get("accent")
    if accent is not None and not (isinstance(accent, str) and re.fullmatch(r"#[0-9a-fA-F]{3,8}", accent)):
        errors.append("config accent: must be a hex color such as #2bd9e4")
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
    if isinstance(strings, dict):
        missing = sorted(set(base_string_keys()) - set(strings))
        if missing:
            errors.append(f"config strings {name}: missing the keys {', '.join(missing)} (see strings.en.json)")
    return cfg, strings, errors


def theme_values(cfg):
    themes = cfg.get("themes") or {"mode": "none"}
    return ["default"] if themes.get("mode") == "none" else list(themes["values"])


# ---- small helpers ---------------------------------------------------------

def _text(v):
    return isinstance(v, str) and v.strip() != ""


def _is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def _obj(v):
    return v if isinstance(v, dict) else {}


def _objs(v):
    return [x for x in v if isinstance(x, dict)] if isinstance(v, list) else []


def _block(plan, name):
    return _obj(_obj(plan.get("blocks")).get(name))


def _mermaid_of(block, key="mermaid"):
    src = block.get(key)
    return src if _text(src) else None


def _dicts(value, path, errors, non_empty=True):
    """The items of a list of objects, or [] after recording why it is not one."""
    if not isinstance(value, list):
        errors.append(f"{path}: must be a list")
        return []
    if non_empty and not value:
        errors.append(f"{path}: must not be empty")
    items = []
    for i, item in enumerate(value):
        if isinstance(item, dict):
            items.append((i, item))
        else:
            errors.append(f"{path}[{i}]: must be an object")
    return items


def _need_text(item, fields, path, errors):
    for f in fields:
        if not _text(item.get(f)):
            errors.append(f"{path}.{f}: missing or empty")


def _need_oneof(item, field, allowed, path, errors):
    if item.get(field) not in allowed:
        errors.append(f"{path}.{field}: must be one of {', '.join(allowed)}")


def _optional_text(item, fields, path, errors):
    for f in fields:
        if f in item and not _text(item[f]):
            errors.append(f"{path}.{f}: must be a non-empty string when present")


# ---- the sections every plan has -------------------------------------------

def _check_top(plan, errors):
    for k in REQUIRED:
        if k not in plan:
            errors.append(f"{k}: missing")
    if "key" in plan and not (isinstance(plan["key"], str) and re.fullmatch(r"[A-Za-z0-9._-]+", plan["key"])):
        errors.append("key: letters, digits, dot, hyphen and underscore only")
    if "kind" in plan and plan["kind"] not in ("task", "feature"):
        errors.append("kind: must be task or feature")
    for k in ("title", "chat_summary"):
        if k in plan and not _text(plan[k]):
            errors.append(f"{k}: must be a non-empty string")
    _optional_text(plan, ["status", "parallel_note", "business_note"], "plan", errors)
    chips = plan.get("chips", [])
    if not isinstance(chips, list) or not all(_text(c) for c in chips):
        errors.append("chips: must be a list of non-empty strings")


def _check_findings(plan, errors):
    for i, f in _dicts(plan.get("findings", []), "findings", errors):
        _need_oneof(f, "mark", MARKS, f"findings[{i}]", errors)
        _need_text(f, ["text"], f"findings[{i}]", errors)


def _check_business(plan, errors):
    for i, b in _dicts(plan.get("business", []), "business", errors, non_empty=False):
        _need_text(b, ["id", "text"], f"business[{i}]", errors)
        _need_oneof(b, "mark", BUSINESS_MARKS, f"business[{i}]", errors)


def _check_reuse(plan, errors):
    if "reuse" not in plan:
        return
    reuse = plan["reuse"]
    if not isinstance(reuse, dict):
        errors.append("reuse: must be an object")
        return
    if "none" in reuse:
        if not _text(reuse["none"]):
            errors.append("reuse.none: must say why there is nothing to reuse")
        return
    for i, row in _dicts(reuse.get("rows", []), "reuse.rows", errors, non_empty=False):
        _need_text(row, ["piece", "what", "why"], f"reuse.rows[{i}]", errors)
        _need_oneof(row, "choice", CHOICES, f"reuse.rows[{i}]", errors)
    _optional_text(reuse, REUSE_LINES, "reuse", errors)
    if not reuse.get("rows") and not _text(reuse.get("as_is")):
        errors.append("reuse: needs rows, as_is, or none with the reason")


def _check_quality(plan, errors):
    if "quality" not in plan:
        return
    quality = plan["quality"]
    if not isinstance(quality, dict):
        errors.append("quality: must be an object")
        return
    if "none" in quality:
        if not _text(quality["none"]):
            errors.append("quality.none: must say why no category applies")
        return
    for i, c in _dicts(quality.get("categories", []), "quality.categories", errors):
        _need_text(c, ["name", "why"], f"quality.categories[{i}]", errors)
        if not isinstance(c.get("applies"), bool):
            errors.append(f"quality.categories[{i}].applies: must be true or false")
    neighbors = quality.get("neighbors", [])
    if not isinstance(neighbors, list) or not all(_text(n) for n in neighbors):
        errors.append("quality.neighbors: must be a list of non-empty strings")
    _optional_text(quality, ["changes", "walked", "left_out"], "quality", errors)


def _check_requirements_tasks(plan, errors):
    seen = set()
    for i, r in _dicts(plan.get("requirements", []), "requirements", errors):
        rid = r.get("id")
        if not (isinstance(rid, str) and re.fullmatch(r"R\d+", rid)):
            errors.append(f"requirements[{i}].id: must match R<number>")
        elif rid in seen:
            errors.append(f"requirements[{i}].id: {rid} is repeated")
        else:
            seen.add(rid)
        _need_text(r, ["text", "origin"], f"requirements[{i}]", errors)
        _optional_text(r, ["category", "hazard", "proof"], f"requirements[{i}]", errors)
        if "outside_rules" in r and not isinstance(r["outside_rules"], bool):
            errors.append(f"requirements[{i}].outside_rules: must be true or false")
    seen = set()
    for i, t in _dicts(plan.get("tasks", []), "tasks", errors):
        p = f"tasks[{i}]"
        _need_text(t, ["id", "what", "files", "reqs", "test", "model"], p, errors)
        if not isinstance(t.get("depends"), str):
            errors.append(f"{p}.depends: must be a string (may be empty)")
        if _text(t.get("id")):
            if t["id"] in seen:
                errors.append(f"{p}.id: {t['id']} is repeated")
            seen.add(t["id"])
    covered = set()
    for t in _objs(plan.get("tasks")):
        covered.update(re.findall(r"\bR\d+\b", str(t.get("reqs") or "")))
    for r in _objs(plan.get("requirements")):
        if isinstance(r.get("id"), str) and re.fullmatch(r"R\d+", r["id"]) and r["id"] not in covered:
            errors.append(f"requirement {r['id']}: no task covers it")


def _option_letters(q):
    letters = []
    for o in q.get("options") or []:
        m = re.match(r"\s*([a-z])[.)]\s*\S", o) if isinstance(o, str) else None
        letters.append(m.group(1) if m else None)
    return letters


def _check_questions(plan, errors):
    seen = set()
    approved = "approval" in plan
    for i, q in _dicts(plan.get("questions", []), "questions", errors, non_empty=False):
        p = f"question {q.get('n')}" if _is_int(q.get("n")) else f"questions[{i}]"
        if not _is_int(q.get("n")):
            errors.append(f"questions[{i}].n: must be an integer")
        elif q["n"] in seen:
            errors.append(f"questions[{i}].n: {q['n']} is repeated")
        else:
            seen.add(q["n"])
        _need_text(q, ["text"], p, errors)
        if not _text(q.get("recommendation")):
            errors.append(f"{p}: no recommendation")
        opts = q.get("options", [])
        if not isinstance(opts, list) or not all(_text(o) for o in opts):
            errors.append(f"{p}.options: must be a list of non-empty strings")
        elif opts:
            letters = _option_letters(q)
            if None in letters or len(set(letters)) != len(letters):
                errors.append(f"{p}.options: each starts with its own letter, as in 'a. text'")
            elif _text(q.get("recommendation")):
                m = re.match(r"\s*([a-z])\s*[,:.)]", q["recommendation"])
                if not m or m.group(1) not in letters:
                    errors.append(f"{p}.recommendation: must start with the letter of an option, as in 'a, because'")
            if "weak" in q and q["weak"] not in letters:
                errors.append(f"{p}.weak: must be the letter of an option")
        _optional_text(q, ["answer"], p, errors)
        if approved and not _text(q.get("answer")):
            errors.append(f"{p}: the plan is approved and this question has no answer")
    if approved:
        approval = plan["approval"]
        if not isinstance(approval, dict):
            errors.append("approval: must be an object")
        else:
            _need_text(approval, ["answer", "at"], "approval", errors)


def _check_plan_check(plan, errors):
    if "check" not in plan:
        return
    check = plan["check"]
    if not isinstance(check, dict):
        errors.append("check: must be an object")
        return
    if "approval" not in plan:
        errors.append("check: a plan that was not approved has no plan check")
    known = {r.get("id") for r in _objs(plan.get("requirements"))} | {t.get("id") for t in _objs(plan.get("tasks"))}
    known |= {f"Q{q.get('n')}" for q in _objs(plan.get("questions"))}
    for i, item in _dicts(check.get("items", []), "check.items", errors):
        p = f"check.items[{i}]"
        _need_text(item, ["id"], p, errors)
        _need_oneof(item, "status", STATUSES, p, errors)
        if not isinstance(item.get("evidence", ""), str):
            errors.append(f"{p}.evidence: must be a string")
        elif item.get("status") in ("partial", "not_done", "changed") and not _text(item.get("evidence")):
            errors.append(f"{p}.evidence: needed when the status is not done")
        ident = item.get("id")
        if _text(ident) and ident not in known and not re.fullmatch(r"[CL]\d+", ident):
            errors.append(f"{p}.id: {ident} is not a requirement, a task, a question (Q<n>), "
                          "a constraint (C<n>) or a left out item (L<n>)")
    not_in_plan = check.get("not_in_plan", [])
    if not isinstance(not_in_plan, list) or not all(_text(x) for x in not_in_plan):
        errors.append("check.not_in_plan: must be a list of non-empty strings")
    _optional_text(check, ["summary"], "check", errors)


# ---- which blocks are in the page and which are left out -------------------

def _check_block_membership(plan, errors):
    blocks = plan.get("blocks")
    if not isinstance(blocks, dict):
        errors.append("blocks: must be an object")
        return
    kind = plan.get("kind")
    left = set()
    for i, x in _dicts(plan.get("left_out"), "left_out", errors, non_empty=False):
        left.add(x.get("block"))
        if x.get("block") not in TASK_BLOCKS:
            errors.append(f"left_out[{i}].block: unknown block {x.get('block')!r}")
        if not _text(x.get("reason")):
            errors.append(f"{x.get('block')}: left out without a reason")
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


# ---- the shape of each block -----------------------------------------------

def _mermaid(block, path, errors, key="mermaid"):
    if not _text(block.get(key)):
        errors.append(f"{path}.{key}: must be a non-empty string")


def _check_module_map(b, errors, plan_dir, cfg):
    _mermaid(b, "module_map", errors)
    seen = set()
    for i, c in _dicts(b.get("changes", []), "module_map.changes", errors):
        p = f"module_map.changes[{i}]"
        if not _is_int(c.get("n")):
            errors.append(f"{p}.n: must be an integer")
        elif c["n"] in seen:
            errors.append(f"{p}.n: {c['n']} is repeated")
        else:
            seen.add(c["n"])
        _need_oneof(c, "kind", CHANGE_KINDS, p, errors)
        _need_text(c, ["after", "affected"] + ([] if c.get("kind") == "new" else ["before"]), p, errors)


def _check_states(b, errors, plan_dir, cfg):
    _mermaid(b, "states", errors)
    for i, t in _dicts(b.get("transitions", []), "states.transitions", errors):
        p = f"states.transitions[{i}]"
        _need_text(t, ["from_to", "cause"], p, errors)
        if "kind" in t:
            _need_oneof(t, "kind", TRANSITION_KINDS, p, errors)
        if t.get("kind") not in ("forbidden", "no_arrow"):
            _need_text(t, ["code"], p, errors)


def _check_database(b, errors, plan_dir, cfg):
    _optional_text(b, ["map_mermaid", "sql"], "database", errors)
    for i, d in _dicts(b.get("tables", []), "database.tables", errors):
        p = f"database.tables[{i}]"
        _need_text(d, ["name"], p, errors)
        _need_oneof(d, "status", ["new", "changed"], p, errors)
        for j, f in _dicts(d.get("columns", []), p + ".columns", errors):
            _need_text(f, ["name"], f"{p}.columns[{j}]", errors)
            _need_oneof(f, "kind", FIELD_KINDS, f"{p}.columns[{j}]", errors)
    steps = b.get("steps")
    if not isinstance(steps, list) or not steps or not all(_text(s) for s in steps):
        errors.append("database.steps: must be a non-empty list of strings")
    for i, e in _dicts(b.get("production", []), "database.production", errors):
        _need_text(e, ["q", "a"], f"database.production[{i}]", errors)


def _check_concurrency(b, errors, plan_dir, cfg):
    _need_text(b, ["scenario"], "concurrency", errors)
    cols = b.get("columns")
    if cols is not None and not (isinstance(cols, list) and len(cols) == 3 and all(_text(c) for c in cols)):
        errors.append("concurrency.columns: must be a list of three strings when present")
    cases = _dicts(b.get("cases", []), "concurrency.cases", errors)
    if len(cases) < 2:
        errors.append("concurrency.cases: needs both cases, each actor arriving first")
    for i, c in cases:
        p = f"concurrency.cases[{i}]"
        _need_text(c, ["title", "result"], p, errors)
        _mermaid(c, p, errors)
        if _text(c.get("mermaid")) and "autonumber" not in c["mermaid"]:
            errors.append(f"{p}.mermaid: must contain autonumber")
        for j, r in _dicts(c.get("rows", []), p + ".rows", errors):
            if not _is_int(r.get("n")):
                errors.append(f"{p}.rows[{j}].n: must be an integer")
            for side in ("left", "db", "right"):
                if not isinstance(r.get(side), str):
                    errors.append(f"{p}.rows[{j}].{side}: must be a string (may be empty)")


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


def _check_layout(b, errors, plan_dir, cfg):
    shape = _layout_shape(b)
    errors += shape
    if not shape:
        shots = os.path.join(plan_dir, "shots")
        for name in _shot_names(b, cfg):
            if not os.path.isfile(os.path.join(shots, name)):
                errors.append(f"missing shot shots/{name}")
    for i, c in _dicts(b.get("components", []), "layout.components", errors, non_empty=False):
        _need_text(c, ["name", "path", "detail"], f"layout.components[{i}]", errors)
        _need_oneof(c, "kind", FIELD_KINDS, f"layout.components[{i}]", errors)


def _check_plain(name):
    def check(b, errors, plan_dir, cfg):
        _mermaid(b, name, errors)
    return check


BLOCK_CHECKS = {
    "module_map": _check_module_map, "states": _check_states, "database": _check_database,
    "concurrency": _check_concurrency, "layout": _check_layout,
    "rules": _check_plain("rules"), "sequence": _check_plain("sequence"),
    "feature_parts": _check_plain("feature_parts"), "path_to_production": _check_plain("path_to_production"),
}


def _check_blocks(plan, errors, plan_dir, cfg):
    blocks = plan.get("blocks")
    if not isinstance(blocks, dict):
        return
    for name, check in BLOCK_CHECKS.items():
        if name in blocks:
            if isinstance(blocks[name], dict):
                check(blocks[name], errors, plan_dir, cfg)
            else:
                errors.append(f"{name}: must be an object")


# ---- rules that read the diagrams ------------------------------------------

def _diagrams(plan):
    """Every (name, source) of a non-empty mermaid string in the plan's blocks."""
    out = []
    for name in ("module_map", "rules", "sequence", "states"):
        src = _mermaid_of(_block(plan, name))
        if src:
            out.append((f"{name}.mermaid", src))
    src = _mermaid_of(_block(plan, "database"), "map_mermaid")
    if src:
        out.append(("database.map_mermaid", src))
    cases = _block(plan, "concurrency").get("cases")
    for i, c in enumerate(cases if isinstance(cases, list) else []):
        src = _mermaid_of(_obj(c))
        if src:
            out.append((f"concurrency.cases[{i}].mermaid", src))
    return out


def _check_legend(name, src, errors):
    used = set()
    for raw in src.splitlines():
        line = raw.strip()
        m = re.match(r"classDef\s+(new|changed|reused|removed)\b", line)
        if m and line != LEGEND[m.group(1)]:
            errors.append(f"{name}: legend line must be exactly '{LEGEND[m.group(1)]}', found '{line}'")
    for m in re.finditer(r":::(new|changed|reused|removed)\b", src):
        used.add(m.group(1))
    for m in re.finditer(r"^\s*class\s+\S+\s+(new|changed|reused|removed)\s*;?\s*$", src, re.M):
        used.add(m.group(1))
    for cls in sorted(used):
        if not re.search(rf"^\s*classDef\s+{cls}\b", src, re.M):
            errors.append(f"{name}: uses class '{cls}' without defining it ('{LEGEND[cls]}')")


def _check_module_numbers(plan, errors):
    b = _block(plan, "module_map")
    src = _mermaid_of(b)
    if not src:
        return
    in_diagram = {int(n) for n in re.findall(r"<b>(\d+)</b>", src)}
    rows = {c["n"] for c in _objs(b.get("changes")) if _is_int(c.get("n"))}
    for n in sorted(in_diagram - rows):
        errors.append(f"module_map: number {n} is in the diagram and has no row in changes")
    for n in sorted(rows - in_diagram):
        errors.append(f"module_map: changes row {n} does not appear in the diagram")


def _check_rules_requirements(plan, errors):
    src = _mermaid_of(_block(plan, "rules"))
    if not src:
        return
    reqs = {r["id"]: r for r in _objs(plan.get("requirements")) if isinstance(r.get("id"), str)}
    tokens = set(re.findall(r"\bR\d+\b", src))
    for t in sorted(tokens - set(reqs)):
        errors.append(f"rules: {t} is in the diagram and is not a requirement")
    for rid, r in sorted(reqs.items()):
        if rid not in tokens and r.get("outside_rules") is not True:
            errors.append(f"rules: requirement {rid} does not appear in the diagram (or it has outside_rules: true)")


def _check_state_codes(plan, errors):
    b = _block(plan, "states")
    src = _mermaid_of(b)
    if not src:
        return
    codes = set()
    for line in src.splitlines():
        if "-->" in line and ":" in line:
            codes.update(re.findall(r"\bt\d+\b", line.split(":", 1)[1]))
    have = {t["code"] for t in _objs(b.get("transitions")) if isinstance(t.get("code"), str)}
    for c in sorted(codes - have):
        errors.append(f"states: arrow {c} has no row in transitions")


def validate(plan, plan_dir, cfg):
    """Every problem found in a plan, as a list of one-line messages."""
    if not isinstance(plan, dict):
        return ["plan.json: must be an object"]
    errors = []
    _check_top(plan, errors)
    _check_findings(plan, errors)
    _check_business(plan, errors)
    _check_reuse(plan, errors)
    _check_quality(plan, errors)
    _check_requirements_tasks(plan, errors)
    _check_questions(plan, errors)
    _check_plan_check(plan, errors)
    _check_block_membership(plan, errors)
    _check_blocks(plan, errors, plan_dir, cfg)
    for name, src in _diagrams(plan):
        _check_legend(name, src, errors)
    _check_module_numbers(plan, errors)
    _check_rules_requirements(plan, errors)
    _check_state_codes(plan, errors)
    return errors


def embed(template, plan, cfg=None, strings=None):
    cfg = cfg or {}
    data = {"plan": plan, "strings": strings or {},
            "config": {"lang": cfg.get("lang"), "project": cfg.get("project"), "accent": cfg.get("accent"),
                       "sizes": cfg.get("sizes", []), "themes": cfg.get("themes")}}
    text = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    if template.count(MARKER) != 1:
        raise ValueError("template must have the plan data marker exactly once")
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
