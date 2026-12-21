# Quality baseline and the quality pass of a plan

## What
Two pieces. First, beside the business study, the agent studies what the project already practices beyond features and writes a baseline, `quality.md`: the gates (every check that runs on each change) and, in ten fixed categories (security and privacy, performance, reliability, accessibility, mobile and responsive, observability, compatibility, texts and languages, maintainability, legal and compliance), the practices it found. Each row says who enforces it (a gate, a convention with how wide it is and its exceptions, a written rule no machine checks, or nobody decided), with a mark and a source. A target nobody wrote (supported browsers, the smallest screen, how slow is too slow, how long data is kept) is never filled in: it becomes a question for the owner.

Second, every plan gets a quality section. It lists what the task changes (each write, each deciding read, each visible piece), says per category whether it applies and why, writes one line per category for what the task does as its neighbors do, and walks a fixed list of hazards over the changes (run twice, another writer of the same row, what already holds the old state, the smallest screen in its tallest state, every control that stays enabled while a request runs). Only a hazard real for this task becomes a requirement, with an origin and a proof that can fail. The self review then checks each proof, each "does not apply" against the diff, and that no new code does less than its neighbors.

## Why
What a task needs beyond its feature is rarely in the task text, so it is found late, by a reviewer or a user. An agent asked to "think about quality" either writes nothing checkable ("must be secure") or invents targets nobody agreed to. A baseline read from the project gives a floor that is already true there, and "same as the neighboring code" is a requirement an agent can meet without guessing. Writing "does not apply" with its reason turns an omission into a decision the developer can see and the review can test.

## Evidence
- The study was tried on two running projects. Each produced about 70 rows and 13 questions in under ten minutes. A sample of 21 rows marked as read was checked against the cited lines and all matched. No target was invented: every missing one became a question. Thin categories (accessibility, mobile) were reported as thin.
- Both studies found checks that were configured and did not act: lint rules over folders that no longer existed, and test files the runner's pattern did not match.
- A first version of the pass, tried on two delivered tasks up to the plan, wrote 43 and 28 quality requirements. Too many to read, most of them "same as the neighbor", and of the four defects an outside review found later it named none exactly (three were near, one was missed).
- The version here (changes stated first, neighbor lines without ids, a hazard list, a limit of about 8) was tried on three delivered tasks. Each plan section had 7 or 8 requirements in under 70 lines. On two tasks it had not seen, it raised as a requirement the defect found after delivery: a setting left behind when a page is left, and a main button out of sight on a short phone. On the task tried twice it also covered the path the first version had missed.
- The hazards "every other writer of the same row", "what already holds the old state" and "every control that stays enabled" were written from defects the first version missed, so they were not proved on those same defects.

## How to adapt
- Copy `assets/quality-study/study.md` into the business skill and `assets/quality-study/plan-pass.md` into the task skill as they are; they are the texts that were tried.
- Keep `quality.md` in the business folder: one folder read before a plan, one list of questions for the owners.
- Switch off a category the project cannot have, with the reason written in the baseline.
- Run the study as a second subagent, in parallel with the business study.
- A small task gets one line. The limit of about 8 requirements is not a number to reach.
- When the baseline is older than the code, a row whose sentence moved is still used with its new line, and a row with no source left is reported.

## When not to use
- A throwaway prototype.
- A project with no code yet: there is nothing to study, so the baseline starts from the owner's answers.
- A task with no code (a setting in an outside console).
