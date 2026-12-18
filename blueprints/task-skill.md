# Blueprint: task skill (`<prefix>-executing-task`)

## Purpose

One task from the tracker, from reading it to merged: plan, delegated coding, review, gates, draft PR, self review, manual test, final push. The skill the developer uses most.

## Ideas applied

- [business-context](../ideas/business-context.md): the plan reads the business folder first and every requirement names its origin
- [ownership-check](../ideas/ownership-check.md), [plan-before-code](../ideas/plan-before-code.md), [visual-plans](../ideas/visual-plans.md) (when approved: the plan of step 4 is the page)
- [delegate-and-review](../ideas/delegate-and-review.md), [gates-by-exit-code](../ideas/gates-by-exit-code.md)
- [two-push-draft-pr](../ideas/two-push-draft-pr.md), [bounded-self-review](../ideas/bounded-self-review.md)
- [headless-manual-test](../ideas/headless-manual-test.md) (when the project has a UI or an API to exercise)
- [progress-list](../ideas/progress-list.md), [approve-outward-text](../ideas/approve-outward-text.md), [record-follow-ups](../ideas/record-follow-ups.md)
- [autonomous-mode](../ideas/autonomous-mode.md): the run stops at the plan until the developer approves it, and autonomous mode starts after; checkpoint before the first push

## Interview answers that change it

- Tracker: how the task is read, which states it moves through, what each comment says, what closes it.
- Code review: who is asked to review and when; what a review round looks like.
- Deploy model: what "after the merge" checks (deploy status) and who runs migrations.
- Git: branch naming; identity check before every write.
- Work log: a log line after each delivered step, only with client reporting.
- Visual plans: the plan language and its strings file, the plans folder, screenshot sizes, theme switching, local URL, sign in for screenshots, the showcase route or its absence, where Playwright is, how the page path is shown (interview topic 12).

## Sections of the generated file

SKILL.md:

1. One paragraph: one task, one branch, one PR; what the skill does on its own and what stays the developer's.
2. Input and task key (tracker item formats).
3. Steps, numbered: read and check ownership; check identity and clean tree; branch; plan (read `business/README.md` and the touched area, open the cited lines of the rules used, call the business skill for an area not studied; shape in `references/plan-example.md`); delegate; review each task; gates; self review; commit; first push and draft PR; manual test; final push; reviews; after the merge.
4. Commit message format (from the repository's history).
5. Stop and report: the conditions that end the run early.

With visual plans, copy `<seed>/assets/plan-visuals/` (`scripts/`, `assets/`, `references/`) into the skill folder as it is, write `assets/plan-config.json` from `plan-config.example.json` and the interview answers, and write `assets/strings.<lang>.json` translated from `strings.en.json` when the plan language is not English (keys unchanged). Step 4 of SKILL.md gets a few lines: the plan is a page, how to run it in `references/plan-visuals.md`, the run stops at the plan until approved. Never paste the reference into SKILL.md.

References: `plan-example.md` (one realistic plan in the exact shape; with visual plans none is written, because the copied `assets/example-plan/plan.json` is the example), `subagent-prompt.md` (the coding brief with constraints), `tracker.md` (ids, states, comment rules), and `pr-body.md` (the PR template sections and what each must prove).

## Size limit

SKILL.md under 150 lines; each reference under 120.

## Try it

Pick a small real open task. Run the skill up to the plan only (no branch, no code, no tracker write). The plan has marked findings, the business rules touched by id, a reuse section, numbered requirements each with its origin, a task table with a test per requirement, and numbered questions. With visual plans: `python3 -I scripts/test_render_plan.py` and `node scripts/test_showcase_shots.mjs` pass, the plan renders with exit 0, and `check_plan_page.mjs` prints `mermaid_errors=0` (it needs Playwright and the network; without them, report the check as not run).
