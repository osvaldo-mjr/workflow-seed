# Blueprint: work log and daily text

## Purpose

A script that appends one sentence per delivery to a daily file, and a skill `<prefix>-writing-client-text` that turns a day's or a week's lines (the cadence the client expects) into the text the client reads (status update, invoice line, time log).

Created only when: the developer reports work to a client (interview topic Client reporting).

## Ideas applied

- [work-log-and-daily-text](../ideas/work-log-and-daily-text.md), [approve-outward-text](../ideas/approve-outward-text.md)

## Interview answers that change it

- Client reporting: the format the client expects and where it goes.
- Tracker: the task key prefix of each line.
- Languages: the language of the daily text.

## Sections of the generated file

`$CLAUDE_CONFIG_DIR/scripts/worklog.py`: appends `HH:MM <entry>` to `<work folder>/<YYYY-MM-DD>.md`, prints the file and entry number; refuses an empty entry. Standard library only.

The personal CLAUDE.md gets the rule: after finishing any task step, append one sentence saying what was delivered, starting with the task key, ending with the short commit hash when there is one.

`<prefix>-writing-client-text/SKILL.md`: read the files of the period, group by task, write the client text in plain words (no hashes, no internal names), show it for approval.

## Size limit

Script at most 80 lines; skill at most 50 lines.

## Try it

Append two test lines for today, generate the daily text, check it reads like a human update; then remove the test lines.
