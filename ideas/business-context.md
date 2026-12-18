# Business context, studied from the project

## What
Before any workflow file is written, the agent studies the business of the project from the inside: docs, schema and entity names, routes and screens, roles, tests, interface texts, integrations, recent commit titles, and tickets when it may read them. It writes a business folder: a short summary (who uses the product, main flows, costly flows, glossary) and one file per business area with numbered rules (`B1`, `B2`...). Every item is marked: read in code or in a test assertion with `path:line`, inferred (saying from what), or unknown. What two sources disagree on is recorded as a conflict with both sides, never settled by the agent. Unknowns and conflicts become a list of questions grouped by who can answer, ready to take to the owners. From then on the plan reads the business files before any code, each requirement names where it comes from (a business rule, the task text or a decision of the developer), and the self review flags behavior with no such origin as an invented rule.

## Why
A developer who joins a running project cannot answer most business questions, so an interview alone leaves the agent with nothing and it fills the gap with plausible rules. The project already holds most of the answers: a test title is a rule somebody cared about, a status enum is a lifecycle, a validation message is a promise to a user. Marks keep what was read apart from what was guessed, so a guess never gets built on as a fact. A written list of questions turns the first conversation with the owner into decisions instead of a tour.

## Evidence
- In a project whose team rules told every newcomer to start from a business doc and a glossary, questions and review findings kept tracing back to rules those files stated or missed.
- The study was tried on two running projects, one with a business doc and a glossary and one with almost no business docs. Both produced the folder in about ten minutes, and in the second most rules came from code and tests, not docs.
- A sample of twenty rules marked as read was checked against the cited lines: nineteen matched. The wrong one came from a test title whose assertion proved something narrower. Most rules in both runs had been taken from titles alone, so a title without its opened assertion is now marked inferred.
- Docs were the stale side of most conflicts, including a doc section that called itself "in code" and listed an input the code never reads. A doc only rule stays inferred for that reason.
- More than 170 shallow rules per project were too many to read on a first day, hence the limit of about 25 opened rules per area with the rest listed as not studied.

## How to adapt
- Copy `assets/business-study/study.md` into the business skill as it is; it is the text that was tried.
- Keep the folder in the personal config directory. Propose it for the repository only when the knowledge sharing policy allows it.
- Run the first study as a subagent that gets only the study file, the project path and the data limits: it costs about as much as a medium task and would crowd the main session.
- Breadth on the first day; depth per area when a task reaches it.
- When the project has a glossary, point to it instead of copying it.
- In autonomous mode an unknown business item is never decided by the agent's recommendation: it stays unknown and goes to the questions.

## When not to use
- A throwaway prototype, or a tool whose whole behavior fits its README.
- A project with nothing to read yet: the owner's answers are the only source, so there is nothing to study.
- When the policy forbids the agent from reading the docs or the schema: the study covers what is allowed and says the rest was not studied.
