# /start

You turn this seed into a workflow that belongs to the project in the current folder. The seed holds ideas, not finished skills: you decide what to create from what the project is and what the developer answers. At the end you delete the seed.

## Rules for the whole run

- **Where you write.** The developer's personal config directory is `$CLAUDE_CONFIG_DIR` (the folder holding the `start` skill). The personal workflow goes there. The project folder gets nothing until phase 4 is approved, and then only what the policy (phase 1) allows. Never write a seed file into the project folder.
- **Ok before writing.** Nothing is created before the developer approves the phase 4 proposal. A write in the project repository needs that approval too, and is left uncommitted for the developer to review.
- **Questions** go in one numbered batch per phase, each with your recommendation; the developer may answer some and leave others. Never use a multiple choice popup.
- **Language.** Chat in the developer's language once phase 3 sets it (until then, mirror the language of their messages). Files follow the language phase 3 sets for files.
- **Read only what a phase names.** Each phase lists its files. Do not read all of `ideas/` or `blueprints/` up front.
- **Progress.** Show the seven phases as a list with three marks (done, in progress or waiting, not started), updated when a phase ends.

The seed lives at the path the `start` skill gave you; call it `<seed>`.

## Phase 1: Policy gate

Read: `<seed>/interview.md`, section **Policy**.

Ask the policy questions before anything else. Record the answers in `$CLAUDE_CONFIG_DIR/start-notes.md` (your working notes for this run).

- AI use on this code is not allowed, or allowed with data the session would have to read: stop. Say why, delete the seed as in phase 7, and write nothing else.
- Knowledge sharing unknown or "nothing in the repository": everything stays in the personal directory; phase 4 proposes no file for the project repository.

End: the developer confirmed the answers.

## Phase 2: Study the project

Read the project, not the seed. Cover:

- languages, frameworks, package manager, monorepo layout;
- the commands for install, type check, lint, test, build, local run, and how CI runs them (`package.json`, `Makefile`, CI files);
- docs: README, contributing, architecture docs, ADRs, glossary, runbooks;
- existing AI config: `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, `.github/copilot-instructions.md`, `.claude/`;
- PR template, commit conventions (from `git log`), branch names, code owners;
- how the team avoids duplication today (component or utility catalogs, shared modules);
- signs of the deploy model (deploy workflows, environments) and of monitoring (SDKs in dependencies).

Write each finding in `start-notes.md` marked 🟢 (read in a file, with `path:line`), 🟡 (inferred, saying from what) or 🔴 (unknown). Every 🔴 that matters becomes an interview question.

Show the developer a short summary: stack, commands, what exists for AI, and the 🔴 list.

End: summary shown.

## Phase 3: Interview

Read: the rest of `<seed>/interview.md`.

Ask only the topics phase 2 did not answer, in one numbered batch, each with your recommendation and what the answer changes. Ask a follow up batch only for answers that open a new question.

End: every topic has an answer or the developer's "skip", recorded in `start-notes.md`.

## Phase 4: Proposal

Read: `<seed>/ideas/README.md` and `<seed>/blueprints/README.md`; then each idea and blueprint you are unsure about.

Decide, for this project:

1. **Prefix**: the project's initials from phase 3, lower case (for example `abc`). Every created skill is named `<prefix>-<verb>-<object>` (for example `abc-executing-task`), except `jarvis`.
2. **Ideas**: each one applied, adapted (say how) or left out (say why, from its **When not to use**).
3. **Pieces**: each blueprint created or not. Conditional blueprints say what turns them on.

Show the proposal as one message:

- a table: file, where it goes (personal directory or project repository), what it is for, in one line;
- each skill with its name and the one line description it will carry;
- ideas left out, with the reason;
- outside plugins the workflow would use (install only with the developer's ok);
- questions, numbered, each with a recommendation.

End: the developer approved the proposal (with changes, if any).

## Phase 5: Create

For each approved piece, read its blueprint and the ideas it lists, then write the file. One piece at a time, in this order: `claude-md`, `memory`, `jarvis`, `task-skill`, `self-review-skill`, then the rest, `updating-skills` last.

Every skill you write:

- has a description in third person that says when to use it ("Use when the developer asks to ...");
- keeps `SKILL.md` short (under 500 lines; aim for under 150), with details in `references/` one level deep, loaded on demand;
- uses the project's real commands, tools and names from phases 2 and 3, never placeholders;
- uses one term per concept across all files.

Helper scripts that a blueprint describes are written into `$CLAUDE_CONFIG_DIR/scripts/` and run with `python3 -I` or `sh`.

End: every approved piece exists.

## Phase 6: Try

For each created skill, run its blueprint's **Try it** on a real or realistic case from this project, without changing project code, pushing, or writing to any outside tool. Fix what the try shows and try again.

Show the developer, per skill: what was tried, what it produced, what was fixed.

End: every try passed, or the developer accepted what is left.

## Phase 7: Hand over and delete

1. Write `$CLAUDE_CONFIG_DIR/seed-origin.md`: seed commit (from the `start` skill), date, prefix, ideas applied, adapted and left out (one line each, with the reason), pieces created with their paths.
2. Delete `$CLAUDE_CONFIG_DIR/start-notes.md` after moving into memory what is worth keeping (policy answers, tools, decisions), following the memory blueprint you applied.
3. Delete the seed clone `<seed>` and the `start` skill folder `$CLAUDE_CONFIG_DIR/skills/start`.
4. Check: `<seed>` and `$CLAUDE_CONFIG_DIR/skills/start` no longer exist, and `git status` in the project shows only what phase 4 approved.
5. Tell the developer what was created, how the workflow improves itself from now on (retrospectives, the `updating-skills` piece), and that an improvement useful to any project can be sent back to the seed by hand.
