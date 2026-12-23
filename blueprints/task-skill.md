# Blueprint: task skill (`<prefix>-executing-task`)

## Purpose

One task from the tracker, from reading it to merged: plan, delegated coding, review, gates, draft PR, self review, manual test, final push. The skill the developer uses most.

## Ideas applied

- [business-context](../ideas/business-context.md): the plan reads the business folder first and every requirement names its origin
- [quality-baseline](../ideas/quality-baseline.md): the plan's quality section follows `references/quality-pass.md`
- [ownership-check](../ideas/ownership-check.md), [plan-before-code](../ideas/plan-before-code.md), [visual-plans](../ideas/visual-plans.md) (when approved: the plan of step 4 is the page)
- [delegate-and-review](../ideas/delegate-and-review.md), [gates-by-exit-code](../ideas/gates-by-exit-code.md)
- [reuse-inventory-and-catalog](../ideas/reuse-inventory-and-catalog.md): the plan's reuse section follows `references/reuse-pass.md`
- [plan-check](../ideas/plan-check.md): after the gates, the diff is checked against the approved plan by a reviewer on the cheapest model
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
3. Steps, numbered: read and check ownership; check identity and clean tree; branch; plan (read `business/README.md` and the touched area, open the cited lines of the rules used, call the business skill for an area not studied; the reuse section, following `references/reuse-pass.md` with `business/reuse.md`; then the quality section, following `references/quality-pass.md` with `business/quality.md`; shape in `references/plan-example.md`); record the developer's answers in the approved plan; delegate; review each task; gates; plan check (a subagent on the cheapest model with only the plan, the diff against the base and `references/plan-check.md`; the main session opens the code behind every line that is not done; a missing item is done or asked; a change is shown to the developer and recorded in the plan and in the PR body under "Changed from the plan"); self review, starting from the plan check's list; commit; first push and draft PR; manual test; plan check again only when commits were added since; final push; reviews; after the merge.
4. Commit message format (from the repository's history).
5. Stop and report: the conditions that end the run early.

Copy `<seed>/assets/plan-check/brief.md` into the skill as `references/plan-check.md`, and `<seed>/assets/reuse-study/plan-pass.md` as `references/reuse-pass.md`, as they are. The steps say that whenever the base branch comes into the task branch, the business skill checks the shared component folders ("After the base branch comes in" in its reuse reference). Copy `<seed>/assets/quality-study/plan-pass.md` into the skill as `references/quality-pass.md`, as it is: it is the text that was tried. In its trigger table, strike the categories the interview switched off.

With visual plans, copy `<seed>/assets/plan-visuals/` (`scripts/`, `assets/`, `references/`) into the skill folder as it is, write `assets/plan-config.json` from `plan-config.example.json` and the interview answers, and write `assets/strings.<lang>.json` translated from `strings.en.json` when the plan language is not English (keys, `{0}` placeholders and value types unchanged; `yes_words` and `dark_participants` are regular expressions matched without case: keep the English alternatives and add the plan language's). Step 4 of SKILL.md gets a few lines: the plan is a page, how to run it in `references/plan-visuals.md`, the run stops at the plan until approved, and the approval is written into `plan.json` (each answer and the approval) and rendered again. The plan check step gets one line: its result is written into `plan.json` and rendered again, and the developer gets the page. Never paste the reference into SKILL.md.

References: `plan-example.md` (one realistic plan in the exact shape; with visual plans none is written, because the copied `assets/example-plan/plan.json` is the example), `subagent-prompt.md` (the coding brief with constraints), `tracker.md` (ids, states, comment rules), and `pr-body.md` (the PR template sections and what each must prove).

## Size limit

SKILL.md under 150 lines; each reference under 120.

## Try it

Pick a small real open task. Run the skill up to the plan only (no branch, no code, no tracker write). The plan has marked findings, the business rules touched by id, a reuse section (a table of what is adapted and created, one line for what is reused as it is), a quality section (the changes, the ten categories, what it does as its neighbors do, at most about 8 hazards as requirements each with a proof), numbered requirements each with its origin, a task table with a test per requirement, and numbered questions. With visual plans: `python3 -I scripts/test_render_plan.py` and `node scripts/test_showcase_shots.mjs` pass, the plan renders with exit 0, and `check_plan_page.mjs` exits 0 with `mermaid_errors=0` (it needs Playwright and the network; without them, report the check as not run).
