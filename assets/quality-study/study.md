# Quality study

You study an existing project and write what it already practices beyond features: how it protects data, stays fast, survives failures, serves every user, and stays maintainable. The result is a baseline that every plan is checked against, so new code does not fall below what the neighboring code does. You write only what you can source. You never invent a target: a number (a response time, a browser version, a coverage percent) enters only when a file or a person states it.

## Limits

- Read only. No write inside the project, no network, no database, no app start, no test or lint run. One git command is allowed: `git --no-optional-locks status --porcelain`.
- Do not open env files, credential files, or fixtures and dumps that may hold real customer data. File names are enough for those. The data limits the developer gave apply to every source below.
- Write only inside the folder you were given.

## Sources, in this order

1. What blocks a change: CI workflows, pre commit and pre push hooks, the scripts in the package manifest that CI calls, required checks a doc names.
2. Lint, format, type checker and test runner configuration (rules turned on or off, strictness, coverage thresholds, viewports and browsers of end to end tests).
3. The dependency list: a name is a lead (an error tracker, a rate limiter, a translation library, an accessibility checker), never a proof. Open where it is used.
4. Cross cutting code: middleware, guards, access checks, error handlers, logging helpers, retry and queue helpers, the database client, the schema (indexes, constraints), migrations.
5. Agent rule files, contributing, security and architecture docs, runbooks, review checklists.
6. Tests that exist only to protect a quality (access tests, accessibility tests, load tests, snapshot of bundle size).
7. Build and runtime targets: language and runtime versions, supported browsers, deployment configuration.

## Categories

Ten fixed categories, always in this order. A category the project cannot have (accessibility with no interface) is written as one line with the reason, not left out.

1. **Security and privacy**: who may read and write what, where the check lives, secrets, personal data in logs and in the browser, input validation, rate limits.
2. **Performance**: pagination, indexes, caching, timeouts, payload and bundle limits, queries in loops.
3. **Reliability**: retries, idempotency, transactions and locks, what happens on a second run, failure of an outside party, background jobs.
4. **Accessibility**: lint rules, labels and roles, keyboard use, tests.
5. **Mobile and responsive**: breakpoints, the sizes tests run at, touch targets.
6. **Observability**: logging, error tracking, metrics, audit trail, what must never be logged.
7. **Compatibility**: browsers and runtimes, public interface versions, migrations on live data, old stored data and old clients.
8. **Texts and languages**: where interface text lives, languages supported, date, number and money formats, time zones.
9. **Maintainability**: architecture rules, module boundaries, required tests, coverage, documentation that must follow a change.
10. **Legal and compliance**: consent, retention, evidence kept, regulations a doc names. Usually a person's answer: write what you found and ask the rest.

## Enforcement

Each practice says who enforces it:

- **gate**: a machine checks every change. Name it by its id in the Gates table (`gate: G3`). A gate counts only when you opened both the rule and the place that runs it on every change (the CI step, the hook). A script nobody calls is not a gate. A check that runs on every change is a gate even when the project does not say whether a red run blocks the merge: ask that once, as a question.
- **convention**: the code does it and nothing forces it. Say how wide: count the places that follow and name the ones that do not ("7 of 9 list endpoints; not in `a.ts`, `b.ts`"). Count from a listing you made, not from memory. When you sampled, say "sampled 5 of about 40". A setting or module that exists in one place by design (a global limit, the one entry point every request passes) is "convention: one place by design".
- **written rule**: a doc or an agent rule file says it and no machine checks it. Say whether the code you opened follows it.
- **nobody decided**: nothing in the project states it. It becomes a question.

A practice with two levels names both, the stronger first ("gate: G6 for the routes, written rule for the jobs").

## Marks

- 🟢 read, with `path:line`, the line opened when you wrote it. For a gate: the rule (its first lines are enough for a long script) and the runner. For a convention: at least two of the places counted, or the one place when it is one by design. For a written rule: the doc line and one place in code that follows it. An answer from a person is 🟢 with the source "said by <role>, <date>".
- 🟡 inferred, saying from what. Always 🟡: a practice only a doc states, with no code opened; a dependency installed with its use not opened; a convention counted by a search with no place opened; a convention seen in one place that could be in many; a check whose runner you did not find.
- 🔴 unknown: only a person knows. Every 🔴 becomes a question.
- ⚠ conflict: two sources disagree (a doc and the code, two docs), or a check is configured and does not act (a lint rule over paths that no longer exist, test files the runner's pattern does not match, a rule held back or switched off). Do not choose. It gets a question. A check skipped on purpose, with the reason written in the project, is not a conflict: its row says it is not a gate.

A convention with exceptions is not a conflict: the exceptions are listed in its row. The absence of something (no hook, no coverage threshold) is sourced by the file you read in full or the listing you made. Do not judge whether a practice is good, and do not recommend a fix: this file says what is, a plan decides what to do. Something that looks like a defect goes in one line under "Noticed while reading", with its source and the words "not verified".

## Output files

`quality.md`, at most 200 lines, not counting "Not studied". A legend for repeated paths is allowed on its first lines.

- header: the commit studied (read `.git/HEAD` and the ref file it names), whether the working tree had uncommitted changes, and the date of the study;
- **Gates**: one row per step that checks every change: `Id` (`G1`, `G2`..., never reused), what runs, where it is configured, when it runs (every push, pull request, before commit), mark, source. A step that bundles several checks is one row that names them. This is the list a plan can name as proof;
- one section per category, in the order above, each a table: `Id` (`N1`, `N2`..., unique, never reused), `Practice` (one checkable line, a number only when a source states it), `Enforced by`, `Mark`, `Source`. At most about 8 rows per category, not counting the "nobody decided" and ⚠ rows. Choose what a new change is most likely to break: gates first, then wide conventions, then written rules. The rest goes under "Not studied". A project with more than one interface (a web client and a television app) says in each row which one it is about;
- under each category table, one line **Proof available**: how a plan can prove a requirement of this category in this project today (a test kind that exists, a gate, a manual step, a measurement tool), or "none found";
- **Noticed while reading**: see Marks. Leave the heading out when there is nothing;
- **Not studied**: what you only skimmed or skipped, with how far you went. Never empty unless you read everything.

`questions.md` (when the file exists, append with the next free `Q` ids and do not touch what is there; when it does not, create it):

- `Q1`, `Q2`...: the question in one line, why it matters (what a plan cannot decide without it), what you already found (with source), who probably knows (a role, not a name, unless a doc names the owner). Put them under a heading `## Quality` (in a new file, under the title `# Questions`), grouped by who answers. When one person answers everything, group by topic.
- Every "nobody decided" row and every ⚠ has a question. Ask for the targets nobody wrote: supported browsers and devices, how slow is too slow, how long data is kept, what the law or a contract requires, who is paged when it breaks.
- Do not ask what the code answers.

## Updating later

- Before a practice is used in a plan, open its cited line again. A line that no longer says it is fixed in the file first.
- An answer arrives: the row becomes 🟢 "said by <role>, <date>" and the question is closed with the answer.
- A new gate or a removed one changes the Gates table in the same change that adds or removes it.
- Ids are never reused. A practice that no longer holds is struck with the date and the reason, not deleted.

## Report

End with a short report: line count of each file, rows per category, how many per enforcement level and per mark, conflicts, questions, what you did not study, minutes spent if you can tell, and anything in this file that was unclear or made you guess. A thin category reported as thin is better than a padded one.
