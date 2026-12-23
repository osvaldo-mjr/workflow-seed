# Blueprint: personal CLAUDE.md

## Purpose

The developer's own rules for every session in this company, loaded at startup from `$CLAUDE_CONFIG_DIR/CLAUDE.md`. It holds how to talk, what the environment is, what needs an ok, and how the workflow improves. Project rules for the whole team go in `agents-md`, not here.

## Ideas applied

- [autonomous-mode](../ideas/autonomous-mode.md) (the rule, once; skills only name their checkpoint)
- [numbered-questions](../ideas/numbered-questions.md), [progress-list](../ideas/progress-list.md), [question-is-not-a-request](../ideas/question-is-not-a-request.md)
- [approve-outward-text](../ideas/approve-outward-text.md), [explicit-ok-list](../ideas/explicit-ok-list.md), [production-untouched](../ideas/production-untouched.md)
- [config-dir-per-company](../ideas/config-dir-per-company.md), [record-follow-ups](../ideas/record-follow-ups.md), [retrospective](../ideas/retrospective.md)
- [work-log-and-daily-text](../ideas/work-log-and-daily-text.md) (only when there is a client to report to)

## Interview answers that change it

- Languages (chosen before phase 1, settled in topic 8): the language map of the Communication section.
- Git account: the identity check line.
- Deploy model: how the Safety section words the merge rule.
- Tracker and chat: what "outward" means in the ok list.
- Stand in: the Away section (absent when nobody may approve).
- Policy: an import of the repository's `AGENTS.md` by its absolute path, only when that file exists (this CLAUDE.md lives outside the repository).
- Jarvis: follow ups go through it when it is created, otherwise to a plain `follow-ups.md` in the config directory.

## Sections of the generated file

1. **Communication**: the language map, one short line per place as the developer confirmed it (chat; code names and comments; the project's docs; the agent's rules and skills, this file included; commits and pull requests; text the product shows; messages to other people; plans), and its three rules: the language of a message from the developer changes neither the language of a file nor the chat row; a one time request ("write this one in English") holds for that piece only; the map changes only when the developer says it is from now on, and then this section is edited, and files already written stay as they are unless the developer asks; numbered questions with a recommendation; the progress list for work of three steps or more; a question is not a request; autonomous mode (the question at skill start, the decision log path, what it never covers, plans included, the checkpoint review).
2. **Environment**: repository path, runtime versions, the commands for local run, tests and gates (from phase 2), the git hosting identity and how to check it before every write; the business folder's path, read before any plan, and that a rule with no source there is asked, never assumed; that `quality.md` in the same folder is the floor for new code, and a target (a time, a browser, a percent) with no source is asked, never invented; that `reuse.md` there lists what exists to build an interface with, read before any new component, and where the catalog opens when there is one.
3. **Safety**: what a merge does; the explicit ok list (push, PR, outward text, production, deleting); production untouched unless asked.
4. **Before every push**: the gates by exit code and the self review rule (names the self review skill).
5. **Follow ups**: recorded at once (through `jarvis`, or in `follow-ups.md` when jarvis was left out).
6. **Work log** (only with client reporting): the one line command after each delivery.
7. **Retrospective**: at the last step of a skill, at most three suggestions, applied only when accepted.
8. **Writing config**: short CLAUDE.md, third person skill descriptions, references one level deep, the prefix rule, every change tried before kept.

## Size limit

At most 80 lines. Anything longer moves into a skill.

## Try it

Start a fresh session with the new config directory and ask "what are you allowed to do without asking me?". The answer must match the ok list, and name the identity check.
