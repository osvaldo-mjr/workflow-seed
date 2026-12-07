# Blueprint: how the workflow improves itself

## Purpose

Makes the generated workflow keep getting better in this project after the seed is gone: a retrospective at the end of each skill, a skill that feeds outside review findings into the self review catalog, and the rules for changing any skill.

## Ideas applied

- [retrospective](../ideas/retrospective.md), [review-catalog-that-learns](../ideas/review-catalog-that-learns.md)
- [memory-one-fact-per-file](../ideas/memory-one-fact-per-file.md) (feedback memories feed the next change)

## Interview answers that change it

- Code review: which reviewers' findings are fed into the catalog.

## Sections of the generated file

1. In the personal CLAUDE.md, the **Retrospective** and **Writing config** sections (see `claude-md`).
2. `<prefix>-updating-self-review/SKILL.md`: given a PR, read every outside review finding, CI failure and manual test failure; for each, either point to the catalog category that should have caught it (and sharpen that category) or add a new local category with the real quote, the lesson and the test that would have caught it. Show the change; it is pre approved when the developer says so in CLAUDE.md.
3. A rule in every created skill's last step: run the retrospective.

Sending an improvement back to the seed stays a manual decision of the developer: only what helps any project.

## Size limit

The updating skill under 60 lines.

## Try it

Take one real review comment from a merged PR and run the updating skill on it: it adds or sharpens one category and shows the diff.
