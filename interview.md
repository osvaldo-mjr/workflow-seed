# Interview

Ask only what the project study did not answer. Each topic says what the answer changes and the default when the developer has no preference. Ask in one numbered batch, each question with your recommendation.

## Policy

Asked in `START.md` phase 1, before anything else. Not repeated here.

## People and decisions

1. Who decides product behavior, who reviews code, who owns infrastructure? Is the developer alone on this project or in a team?
   Changes: who `jarvis` tracks questions for; whether proposals go to someone (`problem-first-proposals`); the review flow in `task-skill`.

## Chat

2. Which team chat (Slack, Teams, Discord, Google Chat, none)? May the session read it, draft messages, or send after approval?
   Changes: `chat-skill` is created only with read or draft access; otherwise `jarvis` records questions by hand.
   Default: no chat integration; drafts are shown in the session for the developer to paste.

## Tasks

3. Where do tasks live (GitHub Issues, Jira, Linear, Trello, a mix)? How does a task start and end (who assigns, which states, what "done" means: merged, deployed, accepted)?
   Changes: the steps of `task-skill` that read the task, move it and comment on it; where `jarvis` stores records.
   Default: the tracker the repository already uses (issues enabled, links in commits).

## Code review

4. Who and what reviews pull requests (people, a review bot, CI checks)? Is there a PR template or a rule on draft PRs?
   Changes: `self-review-skill` learns from those reviewers; `task-skill` pushes and requests reviews accordingly (`two-push-draft-pr`).

## Monitoring

5. Which error tracking and monitoring (Sentry, Datadog, PostHog, New Relic, none)? May the session read it?
   Changes: `monitoring-skill` is created only with read access.

## Deploy

6. Does a merge to the main branch deploy to production? Which environments exist (staging, preview)? Who runs migrations in production?
   Changes: how strict the push gates are; the `production-untouched` rules; the manual test target.

## Git

7. Which git hosting account (its login name) does the developer use for this company? Is there a branch naming rule?
   Changes: the identity check before every write (`config-dir-per-company`); branch names in `task-skill`.

## Languages

8. Language for chat with the developer, and for files (code, comments, docs, commits, PRs, skills)?
    Changes: every generated file.
    Default: chat in the developer's language, files in the repository's language.

## Project initials

9. Two to four letters for the project (for example `abc`)?
    Changes: the prefix of every created skill except `jarvis`.
    Default: the initials of the repository name.

## Client reporting

10. Does the developer report work to a client (daily text, invoice, time log)?
    Changes: `work-log` is created only when yes.

## Away and stand in

11. When the developer is away, may anyone approve actions in their name? Which actions?
    Changes: an explicit list in `claude-md` (`explicit-ok-list`).
    Default: nobody; the session waits.

## Visual plans

12. Asked when the task skill will be created. In which language do you read plans? Which name and which one color should the page carry? Where may plan pages live (a folder outside the repository)? Which screen sizes matter? How does the app switch theme (local storage key, query parameter, none)? Its local URL, and how to sign in for screenshots (a test account and the path of a file with its password, never the password itself)? Is there, or may there be, a development only showcase route that renders the real components with fixture data? Where is Playwright (a package.json that has it)? How do you open local files (a plain path, or a Windows path for a WSL file)?
    Changes: `plan-config.json` and the strings file of the task skill; without a showcase the layout block is always left out with that reason.
    Default: plans in the chat language; the repository name and the example's color; desktop 1280, phone 390 and 375x667; layout left out until a showcase exists; Playwright installed only with the developer's ok.

## Business

13. Asked after showing the business summary of phase 2; the developer is not asked to describe the business. What in the summary is wrong? For each unknown: do you know the answer, or does it go to an owner (and which)? Which flows cost most when they break (money, legal exposure, a customer)?
    Changes: the marks and sources in the business folder (an answer is recorded as said by the developer's role, with the date); who each question in `questions.md` goes to; the order of rules in each area.
    Default: "I do not know" is a full answer: the item stays unknown and its question moves to the owner's list. The costly flows default to the ones the study found.

## Quality

14. Asked after showing the quality baseline of phase 2. What in it is wrong? Which of the ten categories weigh most in this product, and which does it not have (accessibility with no interface, legal for an internal tool)? Which targets do you already know (supported browsers and devices, the smallest screen, how slow is too slow, how long data is kept, what a contract or the law requires)? Does a red check block a merge?
    Changes: the rows and marks of `quality.md` (an answer is recorded as said by the developer's role, with the date); a category switched off is one line there with the reason, and the plan's quality section skips it; the categories that weigh most come first when a plan has more hazards than it keeps; who each quality question goes to.
    Default: "I do not know" is a full answer: the target stays "nobody decided", its question moves to the owner's list, and until it is answered a plan uses "same as the neighboring code". No category is switched off unless the project cannot have it.

## Reuse

15. Asked after showing the reuse inventory of phase 2, only when the project has an interface. What in it is wrong? For each duplicate: which one is the standard, or who decides? Which folder is the place for new shared components? When no catalog was found: may one be built on your machine, hidden from version control, and do you mean to offer it to the team later?
    Changes: the duplicate rows of `reuse.md` (an answer is recorded as said by the developer's role, with the date); whether the `component-catalog` piece is proposed; where a plan puts a created piece.
    Default: "I do not know" is a full answer: the duplicate stays open, its question moves to the owner's list, and until then a plan uses the piece the neighboring screens use. With no answer on the catalog, none is built and the plan page leaves its layout block out.
