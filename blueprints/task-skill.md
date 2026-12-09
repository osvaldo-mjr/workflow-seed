# Blueprint: task skill (`<prefix>-executing-task`)

## Purpose

One task from the tracker, from reading it to merged: plan, delegated coding, review, gates, draft PR, self review, manual test, final push. The skill the developer uses most.

## Ideas applied

- [ownership-check](../ideas/ownership-check.md), [plan-before-code](../ideas/plan-before-code.md)
- [delegate-and-review](../ideas/delegate-and-review.md), [gates-by-exit-code](../ideas/gates-by-exit-code.md)
- [two-push-draft-pr](../ideas/two-push-draft-pr.md), [bounded-self-review](../ideas/bounded-self-review.md)
- [headless-manual-test](../ideas/headless-manual-test.md) (when the project has a UI or an API to exercise)
- [progress-list](../ideas/progress-list.md), [approve-outward-text](../ideas/approve-outward-text.md), [record-follow-ups](../ideas/record-follow-ups.md)
- [autonomous-mode](../ideas/autonomous-mode.md): checkpoint before the first push; the plan approval is the first logged decision

## Interview answers that change it

- Tracker: how the task is read, which states it moves through, what each comment says, what closes it.
- Code review: who is asked to review and when; what a review round looks like.
- Deploy model: what "after the merge" checks (deploy status) and who runs migrations.
- Git: branch naming; identity check before every write.
- Work log: a log line after each delivered step, only with client reporting.

## Sections of the generated file

SKILL.md:

1. One paragraph: one task, one branch, one PR; what the skill does on its own and what stays the developer's.
2. Input and task key (tracker item formats).
3. Steps, numbered: read and check ownership; check identity and clean tree; branch; plan (shape in `references/plan-example.md`); delegate; review each task; gates; self review; commit; first push and draft PR; manual test; final push; reviews; after the merge.
4. Commit message format (from the repository's history).
5. Stop and report: the conditions that end the run early.

References: `plan-example.md` (one realistic plan in the exact shape), `subagent-prompt.md` (the coding brief with constraints), `tracker.md` (ids, states, comment rules), and `pr-body.md` (the PR template sections and what each must prove).

## Size limit

SKILL.md under 150 lines; each reference under 120.

## Try it

Pick a small real open task. Run the skill up to the plan only (no branch, no code, no tracker write). The plan has marked findings, a reuse section, numbered requirements, a task table with a test per requirement, and numbered questions.
