# An explicit list of what needs the developer's ok

## What
The personal rules file says, in a short list, which actions need the developer's explicit ok: pushing, opening or changing pull requests, any message or comment that leaves the machine, anything in production, and merges. It also names the few things a skill may do on its own, and only after its gates pass (for example the first push of a draft pull request after the checks exit 0, or requesting the review bot after every check is green). Everything not on the "may do" list needs the ok. A question from the developer ("can we push?") is a question, not the ok.

## Why
Without a written list, the boundary moves with each session's judgment: one session pushes on its own, another asks about every comment. Both cost trust, the first by surprise, the second by noise. A written list also lets a skill run long steps unattended without guessing where to stop.

## Evidence
- An approved plan mentioned a review request and a tracker comment as steps; the developer then said every comment needs its own ok on the exact text, and approving a plan does not cover it. That went into the list.
- The developer asked whether a database migration could be applied, meaning "is it safe?"; the agent started preparing to apply it. "A question is not a request" was added next to the list.
- Asking for an ok before each routine push slowed every task. Naming the pushes a skill may do after its gates (and nothing else) removed the waits without widening what the agent may do elsewhere.
- Pull requests are always opened as drafts; leaving draft and merging stay with the developer.

## How to adapt
- List the outward channels of the project: code host, tracker, team chat, email, deploy tools, cloud consoles.
- Say whether a merge deploys to production; if it does, merging is always on the list.
- If someone may stand in for the developer (a supervising session, a teammate), name the exact actions they may approve and for how long; everything else stays with the developer.
- Permission prompts of the agent tool are a second layer, not a replacement for the list.

## When not to use
- A sandbox repository with no remote, no users and no production: the list can shrink to "nothing outward".
- Fully automated pipelines where a human approval step already exists downstream; then write the list for that step instead.
