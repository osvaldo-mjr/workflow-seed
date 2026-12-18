# Blueprint: jarvis (project manager skill)

## Purpose

A skill named `jarvis` (no prefix) that keeps track of what is waiting on whom: every question the developer asked someone, and every non code follow up. It notices answers, says what each answer unblocks, and offers the next step. It writes nothing outward itself; it calls the chat or tracker skills, each with its own approval.

## Ideas applied

- [jarvis](../ideas/jarvis.md), [record-follow-ups](../ideas/record-follow-ups.md)
- [problem-first-proposals](../ideas/problem-first-proposals.md), [decided-proposals](../ideas/decided-proposals.md)
- [numbered-questions](../ideas/numbered-questions.md)
- [autonomous-mode](../ideas/autonomous-mode.md): checkpoint before any record change or message text

## Interview answers that change it

- People: who questions go to; who approves proposals.
- Business: each question for an owner in the business folder's `questions.md` becomes a question record, with the rule it unblocks; an answer goes back into the folder through the business skill.
- Chat: with a `chat-skill`, jarvis checks threads for answers; without it, the developer pastes answers.
- Tracker: proposals become tracker items when approved; records may later move into the tracker.
- Work log: with client reporting, closing the day calls the daily text.

## Sections of the generated file

`$CLAUDE_CONFIG_DIR/skills/jarvis/SKILL.md`:

1. What it does and does not do (one paragraph).
2. The records script and its commands, as a table: `list`, `show`, `new`, `set`, `find` for questions; the same with `--kind task` for follow ups. Records are read and changed only through the script.
3. Requests table: what the developer says and what jarvis does (what is waiting, was it answered, what next, an idea to propose, closing the day).
4. Steps for a bare call: list open items, check for answers, say what each answer unblocks, propose the next step.

`references/proposals.md`: the proposal format (problem and cost of doing nothing, what exists, options with doing nothing and reuse, proposal, risks, questions only they can answer, effort) and its steps.

`$CLAUDE_CONFIG_DIR/scripts/records.py` (written in phase 5): stores one JSON file per record under `$CLAUDE_CONFIG_DIR/jarvis/`; fields `id` (date plus slug), `kind` (question or task), `status` (draft, asked, answered, resolved; open, done), `to` or `owner`, `waiting`, `origin`, `link`, `unblocks`, `text`, `answer`, `next`, `created`, `updated`. Standard library only.

## Size limit

SKILL.md at most 80 lines; the script at most 250 lines.

## Try it

Create a question and a task with the script, mark the question answered, then call `jarvis`: it lists the task, reports the answer and says what it unblocks. Delete the two test records.
