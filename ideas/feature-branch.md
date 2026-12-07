# Feature branch with a coordinating session

## What
Work too large for one pull request goes through a feature branch. One coordinating session plans the phase (the parts in order, what each delivers and depends on, migrations, how the feature stays off in production, the final tests), creates the feature branch, and writes a brief for each part. Each part runs in its own session as a normal task with its own pull request into the feature branch. A final pull request takes the feature branch to the main branch. The coordinator keeps the context and the state file, follows the part sessions by reading them, and never writes a part's code.

## Why
One huge pull request is unreviewable and blocks everything until it is done. Splitting it into unrelated pull requests to main ships half a feature to production. A single session that plans and codes every part fills its context and loses the decisions made early.

## Evidence
A large feature was delivered in parts, each with its own review and manual test, while the coordinator kept decisions, contracts between parts and open items in files a new session could resume from. The coordinator caught risky moments by watching (a part's pull request opened against the wrong base, a migration aimed at a remote database) and warned in a few lines instead of interfering. Keeping the coordinator silent otherwise kept the part sessions from mixing instructions.

## How to adapt
- Bring main into the feature branch with a merge (never a rebase) before each new part, and again in the final step.
- Each part's pull request targets the feature branch; check its base after every push.
- The final step runs a full self review on the whole branch, tests the whole feature (locally, then on staging if there is one) and syncs the docs.
- Keep the feature behind a flag or off switch so the final merge changes nothing until turned on.
- Store briefs, notes and state in a folder outside the repository, written only by the coordinator.
- Record what a session claims as "reported" and what git or the host shows as "confirmed".

## When not to use
- Work that fits in one reviewable pull request.
- Teams that ship large work behind flags directly on main in small pull requests; that already solves the problem.
- When parts are truly independent: separate tasks are simpler.
