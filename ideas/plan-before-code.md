# Plan before code

## What
Before any code, show a plan in chat and wait for the developer's ok. The plan has, in order:
- **Findings**, each with `file:line` and a confidence mark: confirmed (read in the code; for a dependency, name the installed version), inferred (say from what) or unknown (it becomes a question).
- **Business**: the rules of the business folder the task touches, by id (`B12`), each with its cited line opened again; an area listed there as not studied is studied first. See [business-context](business-context.md).
- **Reuse**: starting from the inventory ([reuse-inventory-and-catalog](reuse-inventory-and-catalog.md)) and not from a search made for the task, each piece the task needs is reused as it is, adapted (the change goes into the existing piece) or created (naming the closest pieces and why none fits). Without an inventory: one line per piece the task needs, naming what already does it (`file:line`) and whether the task reuses it, or the search that found nothing. Any new file or function in the tasks says why the existing one does not fit.
- **Requirements** `R1`, `R2`...: one testable line per acceptance criterion and per decision, each naming where it comes from: a business rule, the task text or a decision of the developer. A requirement with no origin is unknown: it becomes a question and is not built. A rule the task adds or changes gets a task that updates the business folder.
- **Quality**: what changes (each write, each deciding read, each visible piece), one row per category saying whether it applies and why, one line per applying category for what the task does as its neighbors do, and the hazards specific to the task as requirements, each with its origin and a proof that can fail. See [quality-baseline](quality-baseline.md).
- **Tasks** as a table: number, what, files, requirements covered, test that proves them, dependency, model tier. Every requirement has a task whose test proves it. One line says what runs in parallel.
- **Size** (small, medium, high risk) with its target in active time.
- **Questions**, numbered, each with a recommendation. When the plan is approved, the developer's answer is written under each question, so the [plan check](plan-check.md) can compare the code with it (with visual plans, the page shows the answers from then on).

## Why
Code written before the plan is agreed gets rewritten when the developer corrects a premise. Unmarked findings mix guesses with facts, so a wrong guess gets built on. Without a reuse section, agents write a second version of a helper that already exists, and reviewers flag the duplicate later. Requirements that are not numbered cannot be traced to tests, so a path ships untested. A requirement with no named origin is where an agent's plausible guess becomes product behavior. Without a quality section, what a task needs beyond its feature (the second run, the short phone, the queued email) is found by a reviewer or a user.

## Evidence
Reviewers repeatedly flagged new code that reimplemented an existing path (a second copy of an existing formula, a second validation helper); the reuse section made the search visible before coding. Inferred facts marked as such turned into precise questions instead of silent assumptions, and a third party's dashboard setting the outcome depended on was asked about before building rather than discovered after. With a size and time target in the plan, overruns became visible during the task instead of at the end.

## How to adapt
- Use the chat language the developer prefers; keep `file:line` exact.
- Marks can be words or colored dots; what matters is three distinct states.
- Model tiers follow what your agent offers (see delegate-and-review.md); drop the column if you never delegate.
- Time targets come from the team's own history; start with rough ones and adjust after five tasks.
- A task that changes writes to shared rows also lists every concurrent writer and the lock order in the plan.
- A small task gets one quality line ("none applies" with the reason, or the one category that does).
- A task with no code (a setting in an outside console) replaces requirements and tasks with one step per screen and its exact values.

## When not to use
- A one line fix with an obvious test (typo, copy change, version bump): state it in one sentence and do it.
- Pure investigation where the deliverable is the findings themselves.
