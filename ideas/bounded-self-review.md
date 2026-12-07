# Bounded self review

## What
Before the final push, run an adversarial review of the whole branch against its base, not only the last commit: read each changed function whole, with its callers and what it calls, and ask fixed questions (what happens the second time, do all paths apply the rule, boundary values, can each test fail for its own defect, is every comment true). At most two full passes: pass 2 runs only if pass 1 found a bug, a suggestion or a code or test nit. Every later commit gets a review of its diff only. Bugs are always fixed; other findings go into one batched commit of tests and text, or into an accepted risks section. Scope is frozen once the plan is approved: redesigns and pre existing bugs the branch does not touch become follow ups.

## Why
An unbounded "until zero findings" loop never converges: each pass finds smaller things, each fix invites a new pass, and the task grows mid flight. Reviewing only the diff misses callers and other paths that reviewers (human or bot) will read anyway.

## Evidence
Before the limit, one task took more than twenty passes and another took about a day of wall time for four hours of active work, with dozens of questions to the developer and a redesign in the middle. Later passes found almost no real bug of the pull request. After the limit and the scope freeze, tasks closed within their time targets and outside review rounds stayed near one.

## How to adapt
- Seed the questions from the team's review rules, then grow a catalog of defect categories from every finding outside reviewers make.
- A finding ends in one of four states: fixed, disproved with `file:line`, accepted risk with its reason, or follow up. "Acceptable" with no record is not an end.
- Verify every finding against the line before changing code: reviewers are sometimes wrong.
- Fixes stay proportional: a nit gets text or a test, never a new guard or lock.
- A second bug found in the same fix stops the loop and goes to the developer.
- Large branches split a pass across reviewers with fixed file lists, each in its own worktree.
- Run the last pass in parallel with the manual test.

## When not to use
- Small, low risk changes: one pass is enough.
- Changes where the base itself is moving fast and the review would be stale before it ends; rebase or merge first.
