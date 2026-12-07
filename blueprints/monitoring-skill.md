# Blueprint: monitoring skill (`<prefix>-checking-monitoring`)

## Purpose

Answers "did production log an error for X?" from the error tracking or monitoring tool, read only, and turns a real error into a candidate task.

Created only when: the interview names the tool and the session may read it (an MCP server or a read only token the developer owns).

## Ideas applied

- [production-untouched](../ideas/production-untouched.md), [record-follow-ups](../ideas/record-follow-ups.md)

## Interview answers that change it

- Monitoring: the tool and access.
- Tracker: where a candidate task goes.
- Policy: which data the session may read (no user data in chat output).

## Sections of the generated file

SKILL.md:

1. Access and limits: read only; never print user data, tokens or secrets from events.
2. Queries: errors by time window, by route or feature, by release; the exact commands or tool calls.
3. Reading an error: first seen, count, affected release, the code location, whether a recent change touches it.
4. Output: a short report; a candidate task with the error link when the developer picks one.

`references/coverage.md`: what the app reports and what it does not (so "no error logged" is read correctly).

## Size limit

SKILL.md under 60 lines.

## Try it

Query the last 24 hours of errors and report the top three with their code location. Nothing is changed in the tool.
