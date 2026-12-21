# Blueprint: feature skill (`<prefix>-executing-feature`)

## Purpose

Coordinates a feature too large for one PR: plans its parts, hands each part to a task session, follows it, keeps the feature branch up to date, and hands over the final PR to the main branch. It never writes a part's code.

Created only when: the project ships work that spans several PRs (phase 2 finds long lived branches or multi PR features in history, or the developer says so).

## Ideas applied

- [feature-branch](../ideas/feature-branch.md), [docs-sync](../ideas/docs-sync.md)
- [plan-before-code](../ideas/plan-before-code.md) (at the phase level), [progress-list](../ideas/progress-list.md)
- [plan-check](../ideas/plan-check.md): each part runs it in its own task session; the final step runs it on the feature branch against the phase plan
- [visual-plans](../ideas/visual-plans.md) (when approved): the phase plan is a page with `kind: "feature"`, adding the parts in waves and the path to production; it uses the task skill's copy of the tools and reference
- [autonomous-mode](../ideas/autonomous-mode.md): the run stops at the phase plan until the developer approves it; then checkpoints before the feature branch is created and before each handover

## Interview answers that change it

- Deploy model: whether the final PR needs a staging test and who runs migrations.
- Code review: whether parts are reviewed one by one or only the final PR.
- Tracker: one item per part or one for the feature.

## Sections of the generated file

SKILL.md:

1. What it does and what it never does.
2. The feature state file (`state.md` in a work folder): parts with branch, PR, state; migrations; items to fix before the final PR; open questions.
3. Steps: plan the phase; hand over a part (a brief file the part session reads first); follow the part; after a part merges; bring the main branch in (then the check of the shared component folders, through the business skill); the final step (with the docs sync, and the plan check of the feature branch against the phase plan, using the task skill's `references/plan-check.md`: each part delivered, what moved between parts, what the phase plan left out).

The task skill gets a reference `feature-branch.md` with what changes for a part and for the final PR.

## Size limit

SKILL.md under 120 lines.

## Try it

Plan a past multi PR feature from history as if it had not started: parts, order, what keeps it off in production, and the docs sync list. No branch or tracker write.
