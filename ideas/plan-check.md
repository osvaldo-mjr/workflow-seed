# Plan check at the end of a task

## What
When the code of a task is finished and the local gates pass, a reviewer subagent on the cheapest model compares the whole diff with the approved plan, item by item, like a checklist: each requirement, each task, each answer the developer gave to a question, each thing the plan said must not change and each thing it left out on purpose. Every item gets one status: done, partial, not done, changed from the plan, or something a diff cannot show. It also lists the hunks no item explains. The reviewer gets only the plan, the diff and a fixed brief: not the conversation, so it does not inherit the belief that the work is complete. It judges nothing and fixes nothing.

The main session then opens the code behind every line that is not "done", because a cheap model errs. What is missing is done or goes to the developer as a decision. What changed is shown to the developer with its reason and recorded in the plan and in the pull request body ("Changed from the plan"). With visual plans the result is written into the plan and the page opens with it. Nothing is accepted in silence.

It belongs to no single skill: any skill that executes a plan runs it (a task, a part of a feature, and the final step of a feature against the phase plan).

## Why
The session that wrote the code believes the plan was followed. Over a long task, items drop quietly: a promised test, a small requirement, an answer the developer gave to a question. A design changes mid way for a good reason and nobody tells the developer, who approved something else. The self review is an expensive adversarial read that asks whether the code is right. Whether it is all there, and whether it is what was approved, is a mechanical question a cheap model answers in a few minutes, and answering it first keeps the expensive review from finding holes.

## Evidence
- The brief was tried on two delivered tasks from two projects, one with a plan of numbered requirements and tasks and one written as steps with no requirement ids. In each diff three faults were planted: an item removed, an item done another way (a screen text, a method name) and a hunk the plan did not ask for. The cheapest model found all six, and so did the mid tier, which only ran faster.
- On the real diff of one delivered task every item came back done. On the other, already merged, the check found two places where the code differed from what the plan said (a filter widened beyond the plan's sentence, a guard added where the plan said nothing changes) and tests the plan promised that were not in the diff. Both differences were confirmed by opening the hunks. Nobody had been told.
- The first version of the brief gave a row to every file, test and sub step: 29 to 54 rows for one task, too long to read. The version here has one row per requirement, task, answer, constraint and left out item, and shows only what is not done.
- The saved plan held the recommendations for its questions and not the developer's answers, so there was nothing to check the answers against. The plan now records each answer when it is approved.

## How to adapt
- Copy `assets/plan-check/brief.md` into the skill as it is; it is the text that was tried.
- Run it after the gates and before the first push, so the holes close before the self review and the developer sees the changes before the pull request opens. Run it again before the final push only when commits were added since.
- Use the cheapest model the agent offers. Move one tier up when the main session finds two wrong lines in one check.
- The self review starts from this list instead of rebuilding it, and keeps what only it does: a test on every path, a test that fails without its fix, invented rules, the quality baseline, reuse.
- In autonomous mode a change of scope or of what the product does is never accepted by the agent: it waits for the developer.
- A plan with no ids still works: the brief numbers the items itself.

## When not to use
- A task with no plan (a one line fix stated in one sentence).
- A task with no code: there is no diff to compare.
- Agents without subagents: the main session can follow the brief itself, knowing it checks its own work.
