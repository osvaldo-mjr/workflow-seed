# /start

You turn this seed into a workflow that belongs to the project in the current folder. The seed holds ideas, not finished skills: you decide what to create from what the project is and what the developer answers. At the end you delete the seed.

## Rules for the whole run

- **Where you write.** The developer's personal config directory is `$CLAUDE_CONFIG_DIR` (the folder holding the `start` skill). The personal workflow goes there. The project folder gets nothing until phase 4 is approved, and then only what the policy (phase 1) allows. Never write a seed file into the project folder.
- **Ok before writing.** Nothing is created before the developer approves the phase 4 proposal, except this run's working files in `$CLAUDE_CONFIG_DIR` (`start-notes.md`, `start-decisions.md`, and the `business/` folder the three phase 2 studies write, deleted in phase 7 if the proposal leaves it out). A write in the project repository needs that approval too, and is left uncommitted for the developer to review.
- **Questions** go in one numbered batch per phase, each with your recommendation; the developer may answer some and leave others. Never use a multiple choice popup.
- **Language.** The run opens with the language choice below, before phase 1. From then on the chat follows its chat row whatever language a later message comes in, and every file you generate is written in the language its place has in the map (the generated CLAUDE.md, the skills and this run's working files are in the row of the agent's rules and skills).
- **Read only what a phase names.** Each phase lists its files. Do not read all of `ideas/` or `blueprints/` up front.
- **Autonomous mode** ([idea](ideas/autonomous-mode.md)): asked once, at the end of phase 1. In it, every question of phases 2 to 6 is decided by your recommendation and written to `$CLAUDE_CONFIG_DIR/start-decisions.md` (number, question, decision, reason, mark, what depends on it) instead of being asked, the phase 4 proposal included. The checkpoint is the start of phase 7: show the whole log, unknown marks first; the developer answers only the numbers to change, or "ok". Redo and try again only what depended on a changed decision, then run phase 7. A plan with code (the task and feature skills' plans, after this run) is never decided in autonomous mode; the phase 4 proposal of this run is not such a plan. In this mode the phase 4 proposal is approved by a logged decision, so phase 5 writes the personal directory before the developer sees it; all of it stays reversible until phase 7. An unknown business item (phase 2) is never decided either: it stays unknown and goes to the questions for the owners. Every permission is never decided: a write in the project repository, an install and anything outward are held, listed at the checkpoint and done only after the developer approves them there; the run goes on meanwhile. Status messages (the phase 2 summary, the phase 6 results, the progress list) are still shown and wait for nothing. A phase end that needs the developer ("approved", "answered", "accepted what is left") is met by a logged decision, and what is left goes to the checkpoint. A changed decision that turns a piece on runs phases 5 and 6 for it, logs its new questions, and ends in a second, shorter checkpoint.
- **Progress.** Show the seven phases as a list with three marks (done, in progress or waiting, not started), updated when a phase ends.

The seed lives at the path the `start` skill gave you; call it `<seed>`.

## Before phase 1: languages

The developer chooses every language. You recommend and never decide one, in autonomous mode too. Read nothing in the project for this.

1. Your first message of the run is one question and nothing else: in which language do we talk? Write it in English and, when the developer already wrote to you in another language, in that language too.
2. In the language they answered, show the language map as a table for them to fill: one row per place, with your recommendation and a column for their choice. The chat row is already filled with their answer. Say how to answer: a choice per row in their own words, the table sent back filled, or "ok" to take every recommendation. A choice may be a language or "as the project does today". "Ok" takes every recommendation as written, "as the project does today" included; only the product text row has a question for a recommendation, so it is always answered in words. When the developer chooses differently for the two halves of a row (commits in one language, pull requests in another; names and comments), the row is recorded as two.

| Place | Recommendation |
|---|---|
| Chat with the developer | their answer to the first question |
| Code: names and comments | English |
| The project's docs (README, `docs/`) | as the project does today; in a project with no docs yet, the code row |
| The agent's rules and skills (the generated CLAUDE.md, the skills, this run's working files) | the code row |
| Commits and pull requests | as the project does today; in a project with no history yet, the code row |
| Text the product shows its users | the language of the product's users (ask which, and which one is written first when there is more than one) |
| Messages to other people (tracker, team chat) | the chat row |
| Plans | the chat row |

3. A row with no choice stays open: show the open rows again and ask. When every row has a choice, give the map back once as it will be recorded, and write it to `start-notes.md`.
4. Phase 2 resolves each row chosen "as the project does today" with what it sees, and compares the other rows with the project. Phase 3 opens with what that found (interview topic 8).

## Phase 1: Policy gate

Read nothing in the project yet. Ask one question alone:

1. Does the company allow an AI coding agent on this code, and with which data (source only, test data, production data, customer data)?

- **Not allowed:** stop, without asking question 2. Write `$CLAUDE_CONFIG_DIR/seed-origin.md` with the seed commit, the date and "stopped at phase 1: AI use not allowed", delete the seed clone, the `start` skill folder and `skills/` if it is then empty, and tell the developer to close this session. Nothing else is written.
- **Unknown:** pause. Keep the seed, write nothing, and tell the developer to run `/start` again once they know.
- **Allowed with limits:** record which data the session must not read (for example fixtures with real customer data), asking until the limit is clear for history, docs and other folders: interpreting the policy is never decided in autonomous mode; phase 2 (its business, quality and reuse studies included) skips those files and every created skill repeats the limit.

Then ask:

2. Is there a policy on sharing internal knowledge? May AI rules be committed to the repository, and does the team approve them?

Unknown or "nothing in the repository": everything stays in the personal directory, and phase 4 proposes no file for the project.

Record the answers in `$CLAUDE_CONFIG_DIR/start-notes.md` (your working notes for this run).

Then ask: answer each question of this run yourself, or autonomous mode (see the rules above)?

End: the developer confirmed the answers.

## Phase 2: Study the project

Read the project, not the seed (the one seed file this phase names is the study file below). Cover:

- languages, frameworks, package manager, monorepo layout;
- the human language of each place the project writes for people: names in code, comments, docs, commit and PR messages (from `git log`), the text the product shows its users, tracker text when visible;
- the commands for install, type check, lint, test, build, local run, and how CI runs them (`package.json`, `Makefile`, CI files);
- docs: README, contributing, architecture docs, ADRs, glossary, runbooks;
- existing AI config: `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, `.github/copilot-instructions.md`, `.claude/`;
- PR template, commit conventions (from `git log`), branch names, code owners;
- how the team avoids duplication today (component or utility catalogs, shared modules);
- signs of the deploy model (deploy workflows, environments) and of monitoring (SDKs in dependencies);
- work that spans several PRs: PRs merged into a long lived branch that later merged into the main branch (a branch name alone is not evidence);
- review history: whether merged PRs with review comments are reachable (a shallow clone or no network means the self review catalog starts empty).

Existing AI config is not replaced silently. List each rule that would conflict with a seed idea (a different tracker, "never push without an explicit request", another skill set); each conflict becomes a question in phase 4.

Write each finding in `start-notes.md` marked 🟢 (read in a file, with `path:line`), 🟡 (inferred, saying from what) or 🔴 (unknown). Every 🔴 that matters becomes an interview question.

Then the business study ([idea](ideas/business-context.md)). Dispatch one subagent with only: `<seed>/assets/business-study/study.md` to read first and follow, the project path, the data limits of phase 1, and `$CLAUDE_CONFIG_DIR/business/` as its folder. It writes the summary, the area files with marked rules and conflicts, and the questions. When it returns, draw five rules marked 🟢 at random, open each cited line, and lower to 🟡 any that does not say what the rule says. Without subagents, follow the study file yourself.

In parallel, the quality study ([idea](ideas/quality-baseline.md)). Dispatch a second subagent with only: `<seed>/assets/quality-study/study.md` to read first and follow, the project path, the same data limits, and the same folder. It writes `quality.md` (the gates and what the project already practices in ten categories, each row with who enforces it, a mark and a source) and its questions. Both studies append to `questions.md`: when they ran in parallel, check that no `Q` id is used twice and renumber the quality ones if so. When it returns, draw five rows marked 🟢 at random, open each cited line, and lower to 🟡 any that does not say what the row says.

Also in parallel, when the project has an interface, the reuse study ([idea](ideas/reuse-inventory-and-catalog.md)). Dispatch a third subagent with only: `<seed>/assets/reuse-study/study.md` to read first and follow, the project path, the same data limits, and the same folder. It writes `reuse.md` (whether a catalog exists and of which kind, the shared components with their variants and use counts, the kits, the duplicates, the styles and the helpers) and its questions, under the same rule for `Q` ids. When it returns, check five use counts with a search of your own.

Show the developer a short summary: stack, commands, what exists for AI, and the 🔴 list. Then the business: what the product is, who uses it, the main and the costly flows, the conflicts, what was not studied, how many questions wait for whom, and the folder path. Then the quality baseline: the gates, the thin categories, the conflicts, and the targets nobody decided. Then the reuse inventory: the catalog found or its absence, how many shared components, the duplicates by name, and the first cut a catalog would show.

End: summary shown.

## Phase 3: Interview

Read: `<seed>/interview.md`.

Start with topic 8 (Languages), alone, when phase 2 left something in the language map to settle, and wait for the answer. Then ask only the topics phase 2 did not answer, in one numbered batch, each with your recommendation and what the answer changes. Ask a follow up batch only for answers that open a new question.

End: every topic has an answer or the developer's "skip", recorded in `start-notes.md`.

## Phase 4: Proposal

Read: `<seed>/ideas/README.md` and `<seed>/blueprints/README.md` (its table says when each piece is created). Open an idea file only to adapt it or to leave it out (its **When not to use** gives the reason).

Decide, for this project:

1. **Prefix**: the project's initials from phase 3, lower case (for example `abc`). Every created skill is named `<prefix>-<name>` with the name its blueprint gives (for example `abc-executing-task`), except `jarvis`.
2. **Ideas**: each one applied, adapted (say how) or left out (say why, from its **When not to use**).
3. **Pieces**: each blueprint created or not. Conditional blueprints say what turns them on.

Show the proposal as one message:

- a table: file, where it goes (personal directory or project repository), what it is for, in one line;
- each skill with its name and the one line description it will carry;
- ideas left out, with the reason;
- outside plugins the workflow would use (install only with the developer's ok);
- each conflict with existing AI config from phase 2, with your recommendation (keep the existing rule, adapt the new skill to it, or retire the old file, which only the developer does);
- questions, numbered, each with a recommendation.

End: the developer approved the proposal (with changes, if any).

## Phase 5: Create

For each approved piece, read its blueprint and the ideas it lists, then write the file. One piece at a time, in this order: `claude-md`, `business-context` (it completes the phase 2 folder, `quality.md` and `reuse.md` included, with the interview answers, and with tickets when the tracker may be read), `memory` (it moves the notes worth keeping out of `start-notes.md`), `jarvis` when approved, `task-skill`, `self-review-skill`, `component-catalog` when approved (after the task skill, whose plan config it fills; it is a write in the project, hidden from version control, and it ends only when the page was opened in a browser), then the rest, `updating-skills` last.

Auto memory for this project lives in `$CLAUDE_CONFIG_DIR/projects/<project path with every character other than a letter or digit replaced by ->/memory/`, with `MEMORY.md` as its index.

Every skill you write:

- has a description in third person that says when to use it ("Use when the developer asks to ...");
- keeps `SKILL.md` short (under 500 lines; aim for under 150), with details in `references/` one level deep, loaded on demand;
- uses the project's real commands, tools and names from phases 2 and 3, never placeholders;
- uses one term per concept across all files.

Helper scripts that a blueprint describes are written into `$CLAUDE_CONFIG_DIR/scripts/` and run with `python3 -I` or `sh`. Ready made tools in `<seed>/assets/` (`plan-visuals/`, `business-study/`, `quality-study/`, `reuse-study/`, `plan-check/`) are copied as they are into the skill that uses them, with only their config files filled in; never rewrite them.

End: every approved piece exists.

## Phase 6: Try

For each created piece, run its blueprint's **Try it** on a real or realistic case from this project, without changing project code, pushing, or writing to any outside tool. A try that asks for a fresh session runs as a subagent that gets only the files the try names. A try the project cannot support (no review history, an app that does not run locally) is reported as not run, with the reason. Fix what the tries show and try again.

Show the developer, per skill: what was tried, what it produced, what was fixed.

End: every try passed, or the developer accepted what is left.

## Phase 7: Hand over and delete

In autonomous mode, first the checkpoint review (rules above); nothing below runs before the developer answers it.

1. Write `$CLAUDE_CONFIG_DIR/seed-origin.md`: seed commit (from the `start` skill; "unknown" if it has none), date, prefix, ideas applied, adapted and left out (one line each, with the reason), pieces created with their paths.
2. Delete `$CLAUDE_CONFIG_DIR/start-notes.md` and `start-decisions.md` (after copying the decisions the developer changed into `seed-origin.md`) (phase 5 already moved what is worth keeping into memory).
3. Delete the seed clone `<seed>` and the `start` skill folder `$CLAUDE_CONFIG_DIR/skills/start`.
4. Check: `<seed>` and `$CLAUDE_CONFIG_DIR/skills/start` no longer exist, and `git status` in the project shows only what phase 4 approved.
5. Tell the developer what was created, how the workflow improves itself from now on (retrospectives, the `updating-skills` piece), that the project opens from now on with `wseed` in its folder (or with `CLAUDE_CONFIG_DIR` set to this directory), and that an improvement useful to any project can be sent back to the seed by hand.
