# Workflow seed

Ideas for working with an AI coding agent (Claude Code) that proved themselves in daily use, written so a session can turn them into a workflow that fits a new project.

This is not a skill pack. Nothing here is installed as is. When you run `/start` in a new project, the session first asks which language to talk in and shows a table of the places the project writes in (code, docs, the agent's rules, commits, product text, messages, plans) with a recommendation for each, and you choose every one. Then it:

1. asks about the company's AI usage and knowledge sharing policy, and stops if AI use is not allowed;
2. studies the project (stack, commands, docs, conventions, history) its business (who uses it, main flows, domain rules) its quality baseline (the gates and what the code already practices in security, performance, reliability, accessibility and six more categories) and what it has to build an interface with (shared components, duplicates, styles, and whether a catalog exists), each item marked as read, inferred or unknown, with the questions to take to the owners;
3. interviews you about what the code cannot tell (chat tool, task tracker, monitoring, code review, deploy model, the project's initials);
4. proposes the files it will create and where, and waits for your ok;
5. creates your CLAUDE.md, the business folder (with the quality baseline and the reuse inventory) the agent reads before every plan, a local component catalog when the project has none and you approve it, memory organization, a project manager skill (`jarvis`) and the skills that fit (task, feature, self review, manual test and others), named with the project's initials;
6. tries each one on a real task of the project;
7. deletes everything it downloaded and leaves a small `seed-origin.md` saying which ideas it applied.

From then on the workflow is the project's own and improves through its own retrospectives. Improvements that would help any project can come back here by hand.

## Use

First answer one question for yourself: does the company allow an AI coding agent on this code? If not, stop here. Opening a session in the project already lets the agent read it.

```sh
mkdir -p ~/.claude-<company>
curl -fsSL https://raw.githubusercontent.com/osvaldo-mjr/workflow-seed/main/bootstrap.sh -o /tmp/seed-bootstrap.sh
sh /tmp/seed-bootstrap.sh ~/.claude-<company>
```

Then open Claude Code in the project with `CLAUDE_CONFIG_DIR=~/.claude-<company>` and run `/start`.

A separate config directory per company keeps identity, memory, skills and credentials apart. Your personal workflow lives there; only rules that help the whole team are proposed for the project repository, and only when the company's policy allows it.

## Layout

| Path | What it holds |
|---|---|
| `START.md` | The `/start` phases, and which file to read in each one |
| `interview.md` | Questions for what the code cannot answer, and what each answer changes |
| `ideas/` | One idea per file: what, why, evidence, how to adapt, when not to use |
| `blueprints/` | One file per piece `/start` may create |
| `assets/` | Ready made tools `/start` copies into a skill and configures (`plan-visuals/`: plan page template, scripts and their tests; `business-study/`: the study text; `quality-study/`: the quality study text and the quality pass of a plan; `reuse-study/`: the reuse study text, the reuse section of a plan and how to build a catalog; `plan-check/`: the brief of the plan check) |
| `bootstrap.sh`, `start-skill/` | The temporary installer and the `start` skill it writes |

## License

MIT.
