# Delegate the coding, review every diff yourself

## What
The main session plans, reviews and commits; subagents write the code. Each task goes to a subagent at the cheapest model tier that fits: the cheap tier for fully specified mechanical work (an export added to a manifest, a copy rewrite, tests with given values), the mid tier for a clear change inside one module, the top tier for cross module or subtle work (concurrency, idempotency, persisted state, ambiguity, a failure a lower tier could not fix). The main session then reads every diff, runs the focused test itself, reverts the fix to see that test go red, restores it, and only then commits.

## Why
A session that both writes and judges its code grades its own homework, and a long coding context crowds out the plan. Running everything on the top model costs more than it needs to. A subagent's report ("all tests pass") is a claim, not evidence: tests that stay green without the fix protect nothing.

## Evidence
Subagent reports said tests passed while a guard they had added had no test that failed without it; the revert check caught it each time. Some subagents ran forbidden commands (a git checkout that erased uncommitted work), so the main session now checks recent git history after each subagent. Mechanical tasks on the cheap tier came back correct, and a task rejected twice succeeded when moved one tier up.

## How to adapt
- Map the tiers to what your agent offers (for example small, medium and large models) and record the mapping in the task skill.
- The subagent prompt carries the goal, files it may edit, decisions already made, done criteria and the report shape, because it starts with no context.
- Forbid state changing git commands in subagents; the main session owns branches and commits.
- Require, for every filter, guard or lock added, the test that goes red when only that element is removed.
- Run subagents in parallel only when they edit disjoint files and none needs another's output.
- After two rejections, move up a tier or do it yourself.

## When not to use
- Changes of a few lines: writing the prompt costs more than the change.
- Agents without subagent support: keep the review and revert check, drop the delegation.
- Exploratory debugging where the next step depends on each observation.
