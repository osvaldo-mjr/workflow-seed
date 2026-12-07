# Blueprint: team rules file (AGENTS.md)

## Purpose

Rules about the code that help anyone (person or agent) who changes it: what reviewers check, repository conventions, the glossary. It lives in the project repository, so it exists only when the knowledge sharing policy allows it, and it goes to the team as a proposal.

Created only when: phase 1 says AI rules may be committed, and the repository has no equivalent file, or has one the team agrees to extend.

## Ideas applied

- [coverage-and-reuse-check](../ideas/coverage-and-reuse-check.md) (as review questions anyone can ask)
- [docs-sync](../ideas/docs-sync.md) (the glossary stays true)
- [check-before-asking](../ideas/check-before-asking.md) (point readers to the docs that answer common questions)

## Interview answers that change it

- Policy: created or not; proposed to whom.
- Code review: the review questions mirror what the team's reviewers actually flag.
- Deploy model: a line on what a merge does.

## Sections of the generated file

1. **Start here**: the two or three docs a newcomer reads first (from phase 2).
2. **Code review questions**: five or fewer questions, each with what to look for, taken from this codebase's real risks (concurrency, money units, permissions, whatever phase 2 found).
3. **Repository rules**: conventions phase 2 confirmed (🟢 only), each with the file that shows it.
4. **Deployment**: what a merge does and what a PR must say about it.

Personal habits (approvals, work log, jarvis) never go here.

## Size limit

At most 120 lines. It is loaded into every session of every teammate.

## Try it

Give a fresh session only this file and a recent merged diff; it must find at least one review question that applies and answer it from the code.
