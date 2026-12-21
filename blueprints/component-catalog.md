# Blueprint: component catalog (a local, development only page)

## Purpose

A place in the project where every shared component can be seen and tried outside the product, at each size and theme: the developer opens it to choose a component, the agent reads its entries before a plan and takes its screenshots from it. `/start` builds it on the developer's machine, hidden from version control, and drafts the text with which the developer may offer it to the team. It never runs in production.

Created only when: the project has an interface, `reuse.md` found no catalog of the components kind, and the developer approves a write in the project. When a catalog exists, nothing is built: the inventory points to it.

## Ideas applied

- [reuse-inventory-and-catalog](../ideas/reuse-inventory-and-catalog.md)
- [problem-first-proposals](../ideas/problem-first-proposals.md), [decided-proposals](../ideas/decided-proposals.md), [approve-outward-text](../ideas/approve-outward-text.md): the text for the team is the developer's to send
- [visual-plans](../ideas/visual-plans.md) (when approved): the catalog is the showcase the plan page takes its screenshots from
- [production-untouched](../ideas/production-untouched.md), [gates-by-exit-code](../ideas/gates-by-exit-code.md)
- [autonomous-mode](../ideas/autonomous-mode.md): the choice to change a tracked file, and anything sent to the team, is never decided by the agent

## Interview answers that change it

- Reuse (topic 15): whether a catalog may be added locally, which component folder is the place for new ones, which side of each duplicate is the standard, whether the developer means to offer it to the team.
- Visual plans (topic 12): the screen sizes, how the app switches theme, the local URL and the sign in for screenshots.
- Policy: whether the session may write in the project at all.

## Sections of the generated file

Written in the project's working copy, following `<seed>/assets/reuse-study/catalog.md` as it is (read it first; it is the text that was tried):

- the catalog itself, in the project's own framework, hidden with the local exclude file;
- the first cut of entries from `reuse.md`, and the list of what is missing;
- `reuse.md` updated (the catalog, and the `In catalog` column);
- `plan-config.json` of the task skill naming it as the showcase, with visual plans;
- the draft of the text for the team, in the personal config directory, not sent.

## Size limit

None for the catalog. The text for the team under 40 lines.

## Try it

1. Open it in a browser: one entry at each screen size and the styles page, with a screenshot of each shown to the developer.
2. `git status` shows no new file, and the project's own checks pass with the catalog present.
3. Add a throwaway component to a shared folder: the missing list names it. Remove it.
4. Open an address with an unknown entry: "not found". Set the environment to production in a local build, when the project can do that safely: the catalog answers "not found".
