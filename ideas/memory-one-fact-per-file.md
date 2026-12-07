# Memory: one fact per file, with a short index

## What
The agent's persistent memory holds one fact per file, each with a name, a one line description and a type (feedback, project, reference, user). A short index lists every file in one line each, so the agent can find what is relevant without reading everything. Feedback memories (corrections from the developer) carry the rule, the **why** (what happened, when) and **how to apply** it. Memory never copies what the repository, the git history or the task tracker already records.

## Why
A memory that mixes many facts in one file is either loaded whole (wasting context) or skipped (losing the fact). A rule without its reason gets applied too widely or dropped at the first edge case. A copy of what git or the tracker already says goes stale and then contradicts the source.

## Evidence
- Corrections that were saved with their reason ("the developer had only asked whether it could be done, and I started doing it") were applied correctly to new cases; the same correction without the reason was misapplied to a case it was not meant for.
- Some per task memory files grew into long running logs of every step, commit hash and question number. They became too long to read at the start of a session, and most of what they held was already in git and the pull request.
- A correction about message tone had to be repeated twice before it was saved as a feedback memory; after that it held.

## How to adapt
- Use whatever memory store the agent offers; the rule is about shape, not the tool.
- Name files by type and topic (`feedback-...`, `project-...`, `reference-...`) so the index sorts itself.
- Keep the index under a few hundred lines; each line says enough to decide whether to open the file.
- A per task file keeps the state needed to resume (what is decided, what is waiting, the next step), not the history. History belongs in the commits, the pull request and the work log.
- Link related memories by name instead of repeating their content.

## When not to use
- A short lived project of a few days: a single notes file is enough.
- Facts that are already in a file the agent always loads (the rules file): do not duplicate them in memory.
- Secrets, credentials or customer data: never in memory, whatever the format.
