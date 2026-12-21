# Blueprints

One file per piece `/start` may create, each with Purpose, Ideas applied, Interview answers that change it, Sections of the generated file, Size limit and Try it. Phase 4 decides from this table; open a blueprint when its piece is created, or when its condition is unclear.

| Blueprint | Creates | Created when |
|---|---|---|
| [claude-md](claude-md.md) | the personal `CLAUDE.md` | always |
| [business-context](business-context.md) | the business folder and `<prefix>-studying-business` | always, except a throwaway prototype |
| [memory](memory.md) | the memory rules and the first memories | always |
| [task-skill](task-skill.md) | `<prefix>-executing-task` | always |
| [self-review-skill](self-review-skill.md) | `<prefix>-running-self-review` | always |
| [updating-skills](updating-skills.md) | `<prefix>-updating-self-review` and the retrospective rules | always |
| [jarvis](jarvis.md) | `jarvis` and its records script | the developer asks questions of other people or has follow ups to track; a solo project may use a plain `follow-ups.md` instead |
| [agents-md](agents-md.md) | `AGENTS.md` in the project repository | the policy allows AI rules in the repository |
| [feature-skill](feature-skill.md) | `<prefix>-executing-feature` | phase 2 found work merged through long lived branches, or the developer says features span several PRs |
| [component-catalog](component-catalog.md) | a local, development only catalog of the shared components, and the draft of the text that offers it to the team | the project has an interface, the reuse study found no catalog of components, and the developer approves a write in the project |
| [manual-test-skill](manual-test-skill.md) | `<prefix>-running-manual-tests` | the project has a UI or an API that runs locally |
| [work-log](work-log.md) | the work log script and `<prefix>-writing-client-text` | the developer reports work to a client |
| [chat-skill](chat-skill.md) | `<prefix>-answering-chat` | the session may read or draft for the team chat and can reach it |
| [monitoring-skill](monitoring-skill.md) | `<prefix>-checking-monitoring` | the session may read the monitoring tool and can reach it |
