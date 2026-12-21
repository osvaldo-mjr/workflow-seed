# Blueprint: business context (the business folder and `<prefix>-studying-business`)

## Purpose

What the business of the project is, written from a study of the project itself: a summary, numbered rules per area with marks and sources, conflicts, and the questions for the owners. Beside it, the quality baseline (`quality.md`): the gates and what the project already practices in ten categories, each row with who enforces it. And the reuse inventory (`reuse.md`): the shared components, kits, duplicates, styles and helpers, and the catalog if there is one. The task skill reads it before every plan and the self review checks the branch against it, so no rule is invented. A small skill keeps it true: it deepens an area, records an answer, and checks cited lines.

## Ideas applied

- [business-context](../ideas/business-context.md), [quality-baseline](../ideas/quality-baseline.md), [reuse-inventory-and-catalog](../ideas/reuse-inventory-and-catalog.md), [check-before-asking](../ideas/check-before-asking.md)
- [numbered-questions](../ideas/numbered-questions.md), [approve-outward-text](../ideas/approve-outward-text.md) (a question sent to an owner is outward text)
- [autonomous-mode](../ideas/autonomous-mode.md): an unknown business item is never decided; checkpoint before any change to a rule's mark

## Interview answers that change it

- Policy: the data the study must not read; whether the folder may be proposed for the repository.
- People: who the questions go to (a role per group in `questions.md`).
- Tasks: with read access to the tracker, tickets are a source.
- Business (topic 13): corrections to the summary, the unknowns the developer answered, the costly flows.
- Quality (topic 14): corrections to the baseline, the categories switched off, the targets the developer knows.
- Reuse (topic 15): corrections to the inventory, the standard side of each duplicate, the folder for new shared pieces.
- Jarvis: when created, each question for an owner becomes a jarvis question record.

## Sections of the generated file

`$CLAUDE_CONFIG_DIR/business/`, written in phase 2 by the study and completed in phase 5:

- `README.md`, `<area>.md` files and `questions.md`, in the shapes `study.md` gives. Phase 5 applies the interview answers (each as "said by <role>, <date>"), adds what tickets show when the tracker may be read, and moves the questions the developer could not answer under the owner who can.
- `quality.md`, in the shape `quality-study.md` gives, with its questions under the heading "Quality" of the same `questions.md`. Phase 5 applies the answers of topic 14: a target becomes a row "said by <role>, <date>", and a category switched off becomes one line with the reason.
- `reuse.md`, in the shape `reuse-study.md` gives, with its questions under the heading "Reuse". Phase 5 applies the answers of topic 15: the standard side of a duplicate becomes "said by <role>, <date>".

`$CLAUDE_CONFIG_DIR/skills/<prefix>-studying-business/`:

- `references/study.md`: copied from `<seed>/assets/business-study/study.md` as it is, never rewritten.
- `references/quality-study.md`: copied from `<seed>/assets/quality-study/study.md` as it is, never rewritten.
- `references/reuse-study.md`: copied from `<seed>/assets/reuse-study/study.md` as it is, never rewritten.
- `SKILL.md`: its description says it keeps the business rules, the quality baseline and the reuse inventory; when to use it (deepen an area, an owner answered, a rule or a baseline row looks stale, a task reaches an area listed as not studied, a gate was added or removed, the base branch came in with changes in the shared component folders); the folder path and the data limits; the three requests as steps, each pointing to "Updating later" in the reference; that a full study runs as a subagent with only the reference, the project path and the limits; that it writes nothing in the project and sends nothing.

## Size limit

SKILL.md under 60 lines. The folder's limits are in `study.md`, `quality-study.md` and `reuse-study.md`.

## Try it

1. Draw five rules marked as read at random and open each cited line: every one says what the rule says. A miss lowers that rule to inferred and the try reports the count.
2. Give a fresh session only the business folder and ask "who uses this product and which flows cost most when they break?". The answer cites the files and repeats no unknown as a fact.
3. Draw five baseline rows marked as read and open each cited line, the same way. For one row enforced by a gate, open the step that runs it.
4. With the task skill: plan a realistic task that needs a rule the folder does not hold. The plan raises a numbered question for it and builds no requirement on a guess.
