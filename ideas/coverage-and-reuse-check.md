# Coverage and reuse check in the self review

## What
Once per self review pass, on the whole branch:
- Map each approved requirement (`R1`, `R2` from the plan, or the task's acceptance criteria numbered in order) to a test on every path that applies it: each caller, server and client, each save path. A path with no test is a bug. A requirement only a real session can show maps to a manual test step.
- Start from the list of the [plan check](plan-check.md): what it found missing, changed or not in the plan is already settled before this pass, so the pass does not rebuild that list. Without a plan check, flag each hunk that adds behavior no requirement asks for and the plan does not list; updated call sites and tests that pin existing behavior are not scope.
- With a business folder ([business-context](business-context.md)): each hunk that enforces a business rule points to a rule id or to an approved requirement; one with neither is an invented rule. A hunk that contradicts a rule is a finding. New names and interface texts use the glossary's terms. A rule the branch adds or changes is already updated in the folder.
- With a quality baseline ([quality-baseline](quality-baseline.md)): each quality requirement of the plan has the proof it named, and the proof fails when the guard is removed; each category the plan marked "does not apply" is checked against the diff (a plan that said "no screen changes" with a changed component is a finding); and each new entry point, list, write and visible piece is compared with its neighbors and the baseline rows, so new code that does less than they do (no access check, no page limit, no timeout, a control with no label) is a finding.
- For every function, component, hook, constant, query and test helper the branch adds, look in the reuse inventory ([reuse-inventory-and-catalog](reuse-inventory-and-catalog.md)) and search the repository for one with the same purpose (name variants, the key literal, the formula). List each search and its result, so an empty search is visible. A new piece with the purpose of an inventory row is a finding. So is a shared piece the branch adds or changes with no row updated and, when there is a catalog, no entry.

## Why
A requirement tested on one path ships broken on the other (the browser validates, the server does not). Unrequested behavior grows review surface and slips past the developer's approval. Duplicates drift apart: two formulas for the same number soon disagree on screen.

## Evidence
Outside reviewers found, more than once, a rule enforced in the lower layer but skipped by the upper layer's early return, and a second helper that recomputed what an existing one already did. Mapping requirements to paths caught the first kind before push; listing each reuse search, including the empty ones, caught the second, because a reviewer could see which names were never searched.

## How to adapt
- Use the plan's requirement numbers when the workflow has a plan; otherwise number the task's criteria.
- Search with the project's tools (ripgrep, IDE symbol search, a component catalog, a shared utilities folder).
- Treat a same purpose match as a finding with both `file:line`, fixed by reusing the existing one or explaining why it does not fit.
- Unrequested behavior is a suggestion for the developer to keep or drop, never silently kept.

## When not to use
- Prototypes meant to be thrown away.
- Branches that only delete code or only change text.
