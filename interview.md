# Interview

Ask only what the project study did not answer. Each topic says what the answer changes and the default when the developer has no preference. Ask in one numbered batch, each question with your recommendation.

## Policy

Asked first, in phase 1, before anything is written.

1. **AI use.** Does the company allow an AI coding agent on this code? With which data (source only, test data, production data, customer data)?
   Changes: stop the run when not allowed; which reads skills may do (no production reads unless allowed).
2. **Knowledge sharing.** Is there a policy on sharing internal knowledge? May AI rules be committed to the repository (an `AGENTS.md`, a glossary), and does the team need to approve them?
   Changes: whether `agents-md` is proposed at all, and whether it goes as a proposal to the team.
   Default: nothing in the repository until the developer confirms.

## People and decisions

3. Who decides product behavior, who reviews code, who owns infrastructure? Is the developer alone on this project or in a team?
   Changes: who `jarvis` tracks questions for; whether proposals go to someone (`problem-first-proposals`); the review flow in `task-skill`.

## Chat

4. Which team chat (Slack, Teams, Discord, Google Chat, none)? May the session read it, draft messages, or send after approval?
   Changes: `chat-skill` is created only with read or draft access; otherwise `jarvis` records questions by hand.
   Default: no chat integration; drafts are shown in the session for the developer to paste.

## Tasks

5. Where do tasks live (GitHub Issues, Jira, Linear, Trello, a mix)? How does a task start and end (who assigns, which states, what "done" means: merged, deployed, accepted)?
   Changes: the steps of `task-skill` that read the task, move it and comment on it; where `jarvis` stores records.
   Default: the tracker the repository already uses (issues enabled, links in commits).

## Code review

6. Who and what reviews pull requests (people, a review bot, CI checks)? Is there a PR template or a rule on draft PRs?
   Changes: `self-review-skill` learns from those reviewers; `task-skill` pushes and requests reviews accordingly (`two-push-draft-pr`).

## Monitoring

7. Which error tracking and monitoring (Sentry, Datadog, PostHog, New Relic, none)? May the session read it?
   Changes: `monitoring-skill` is created only with read access.

## Deploy

8. Does a merge to the main branch deploy to production? Which environments exist (staging, preview)? Who runs migrations in production?
   Changes: how strict the push gates are; the `production-untouched` rules; the manual test target.

## Git

9. Which git hosting account does the developer use for this company? Is there a branch naming rule?
   Changes: the identity check before every write (`config-dir-per-company`); branch names in `task-skill`.

## Languages

10. Language for chat with the developer, and for files (code, comments, docs, commits, PRs, skills)?
    Changes: every generated file.
    Default: chat in the developer's language, files in the repository's language.

## Project initials

11. Two to four letters for the project (for example `abc`)?
    Changes: the prefix of every created skill except `jarvis`.
    Default: the initials of the repository name.

## Client reporting

12. Does the developer report work to a client (daily text, invoice, time log)?
    Changes: `work-log` is created only when yes.

## Away and stand in

13. When the developer is away, may anyone approve actions in their name? Which actions?
    Changes: an explicit list in `claude-md` (`explicit-ok-list`).
    Default: nobody; the session waits.
