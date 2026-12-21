# Blueprint: manual test skill (`<prefix>-running-manual-tests`)

## Purpose

Runs a written manual test script for a task in a headless browser (or against the API), with screenshots and a result file, before the final push.

Created only when: the project has a UI or a public API to exercise, and phase 2 found how to run it locally.

## Ideas applied

- [headless-manual-test](../ideas/headless-manual-test.md), [production-untouched](../ideas/production-untouched.md)
- [quality-baseline](../ideas/quality-baseline.md): every quality requirement whose proof is a manual step gets its step
- [visual-plans](../ideas/visual-plans.md) (when approved): each approved layout state gets a step that reaches it in the real app and checks, by role and exact text, that every tagged component is present, visible and in the approved order; then one image pair per screen (the smallest phone size, tallest state) is compared for layout, not data

## Interview answers that change it

- Deploy model: which environment the script may use (local only by default; staging only with the developer's ok).
- Monitoring: whether the script checks that events or errors were reported.

## Sections of the generated file

SKILL.md:

1. Input: the task key and the script path the task skill wrote.
2. Setup: start the app with the command from phase 2, test data, sign in.
3. Run each step, take a screenshot, compare with the expected text exactly.
4. Paths it never takes (production, real emails, real payments, outside providers outside a sandbox): those go to the developer.
5. Result file and the reply format.

`references/script-format.md`: header (branch, commit), setup, steps with expected text, regressions, the paths left to the developer. A quality requirement proved by a manual step is a step of its own that names the requirement: the screen size and the tallest state, the keys pressed, what is clicked while a request runs, and what must stay in view.

## Size limit

SKILL.md under 80 lines.

## Try it

Write a three step script for an existing page and run it. Screenshots exist, each step passes or fails with the exact text seen.
