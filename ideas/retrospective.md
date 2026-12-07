# Retrospective at the end of each skill

## What
When a skill reaches its last step, or the developer says the session is over, the agent ends with at most three numbered suggestions to improve a skill, the personal rules file or a script. Each one has the evidence from this session (what actually happened), the exact change (file and wording) and a recommendation. Nothing is applied until the developer accepts that number. An accepted change is tried on a real or realistic run, with and without it, and kept only if it improves the result. If nothing went wrong, the retrospective is one line: "no suggestions".

## Why
Without a fixed moment to reflect, the same friction repeats in every session and the developer has to correct the agent by hand each time. Without the limits, the retrospective becomes a long wish list, or the agent rewrites its own instructions on a hunch and makes them longer without making them better.

## Evidence
- One retrospective proposed three changes. Each was tried in copies of the skill, five runs without the change and five with it. One was dropped because the runs without it already did the right thing; the defect seen in the session had been chance. The other two showed a clear gain and were kept.
- Another proposal was tested only against the baseline first; all five baseline runs were right, so the change was never written.
- Suggestions that named the exact file and sentence were accepted or declined in one reply; vague ones ("improve the review step") led to a second round of questions.

## How to adapt
- Name the files a suggestion may touch: the skills, the personal rules file, helper scripts. Team files in the repository go through the normal review process instead.
- Choose the size of the trial by the cost of the change: a wording fix can be tried once on a dry run; a change to a review or test step deserves several runs with and without it.
- Keep a backup of the previous version when a change is applied, and log what was applied and why.
- Solo developer or team: in a team, a suggestion about a shared process becomes a proposal to the team rather than a direct edit.

## When not to use
- Very short sessions (a one line answer, a lookup): there is no evidence to learn from.
- When the developer is in a hurry to close: record the suggestions as follow up tasks and stop.
- When the same suggestion was already declined and nothing new happened: do not raise it again.
