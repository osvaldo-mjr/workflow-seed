# Blueprint: memory organization

## Purpose

How the auto memory of this config directory is kept: what goes in, how files are named, and how the index stays short. Written as a section of the personal CLAUDE.md, plus the first memories from this run.

## Ideas applied

- [memory-one-fact-per-file](../ideas/memory-one-fact-per-file.md)
- [config-dir-per-company](../ideas/config-dir-per-company.md)

## Interview answers that change it

- Tracker: task memories are named after the task key (`issue-<n>-<slug>`, `ticket-<key>-<slug>`).
- Languages: memories are written in the file language.

## Sections of the generated file

In the personal CLAUDE.md, a short **Memory** paragraph:

- types: user, feedback (with **Why** and **How to apply**), project (absolute dates), reference (pointers, never secrets);
- one fact per file; the index line is a link and a short hook;
- do not save what the repository, git or the tracker already records.

First memories written in phase 5, right after `claude-md`, from `start-notes.md`:

- `reference-tools.md`: tracker, chat, monitoring, review tools and how the session reaches each one (no credentials);
- `project-policy.md`: the policy answers with the date;
- `reference-commands.md`: the commands phase 2 confirmed.

## Size limit

The paragraph at most 12 lines; each memory file at most 30 lines.

## Try it

In a fresh session, ask "which tracker do we use and may you read the monitoring tool?". The answer must come from memory, citing the file.
