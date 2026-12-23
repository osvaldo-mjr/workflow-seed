# Reuse section of a plan

Every plan has a section **Reuse**, written after the findings and before the requirements. It starts from the inventory in `reuse.md`, not from a search made for this task: a search finds only what somebody thought to look for.

The section is short on purpose. Its table holds what the task adapts and what it creates, because those are the decisions. What it reuses as it is closes in one line.

## Steps

1. Read `reuse.md`: the catalog, the components, the kit of the feature the task is in, the duplicates, the styles and the helpers. Compare its "commit studied" with the code in front of you: when they differ, a row is a lead and the file decides. When the kit of the feature has no rows yet, read its files and name by path the pieces the task adapts, creates or uses for the first time: their rows, and only theirs, are an update of this task. When the project has a catalog, open the entries (or their source) of the components the task is likely to touch.
2. List every piece the task needs: each visible piece (a screen, a dialog, a form, a row, a button, a message, an empty state, a loading state) and each piece of logic that is not specific to this task (a format, a validation, a hook). A piece already built that the task only keeps using, at the same place, is not listed. When the task has approved mockups, open them here, in their source (the markup and styles of each frame) when it exists and as pictures otherwise: a piece is chosen against the drawing, not against the words of the request. A choice made without the mockup at hand says "the mockup decides" in its row. A state the task needs and no mockup draws says "not drawn" in the row of its piece and goes to the line "Not drawn:" under the table, where each one is a question of the plan. Such a state is a different amount or size of content (fewer or more items than the drawing, the longest text, another language, nothing to show). Two drawn frames put together are drawn.
3. For each piece, go through the inventory first and search the code second (the name, its variants, the underlying library primitive, the key text). Then choose one:
   - **reuse**: an existing piece does it as it is. Name it by id (`U7`) and say which variant and state. A piece with no row yet is named by its path;
   - **adapt**: an existing piece nearly does it. Name it, say what it lacks, and say the change (a new variant, a new prop, a new state). The change goes into the existing piece, never into a copy of it. Say who else uses the piece and that their rendering does not change. As a rule of thumb, it is an adaptation when the markup of the piece stays and what is added is optional for its other users; when the task would replace most of its markup behind a flag, it is a new piece;
   - **create**: nothing existing fits. Name the two or three closest pieces and say why each does not fit, in one clause. Say where the new piece goes: the shared folder when another feature could use it, the feature's kit when only its own screens could, the screen's own folder when nothing else could, with the reason.
4. Open the file of each piece you reuse or adapt before writing the line: the variant you name must be in the code today. A row that no longer matches the code is corrected in `reuse.md` in this task, unless the inventory was studied on a newer commit than the branch: then say so in one line above the table, correct no existing row, and still add the rows of the pieces this task touches.
5. When the inventory lists two pieces for the job (a `D` row) and no answer says which is the standard, do not choose alone: use the one the neighboring screens use, say so, and point to the open question. A duplicate the pass finds itself is not settled either: it becomes a new `D` row and a question, listed with the updates.
6. Colors, spacing, type and breakpoints come from the tokens the inventory names, and from the kit's own tokens when the feature has them (name where they are defined). A raw value needs its reason, in one line under the table. Where the project has no token for a kind, say "no token for spacing: sizes as in `<neighbor>`".
7. Every adapted or created piece that lives in a shared folder or a kit gets, in the same task: its row in `reuse.md`, and its entry in the catalog with the states the task uses, when there is a catalog (a scene of the screen, when the catalog shows screens).
8. A piece the task wanted to reuse and could not (the data it needs is missing) is one line under the table, with the reason.
9. A task with no interface and no shared logic gets one line: "Reuse: nothing to reuse (reason)".
10. When the plan is a page, the section is written into the `reuse` key of `plan.json`, as the visual plans reference says, with the same content as the output below.

## Output in the plan

```markdown
## Reuse

| Piece | Choice | What | Why |
|---|---|---|---|
| Member row with a Remove link | adapt | U12 DataRow: new optional `action` slot | used in 9 files, the slot is optional so none changes |
| Removal reason picker | create | new `ReasonSelect` in the screen's folder | U15 Select has no grouped options; U16 Combobox searches, not wanted for 4 options; one screen uses it |

Reused as they are: U7 Dialog (`alert`), U3 Button (`destructive`, `outline`), H3 `formatDate`, U21 Toast.
Tokens: the shared color and type tokens; no token for spacing: sizes as in the members list.
Raw values: none.
Not drawn: the picker with more than 4 reasons (question 3).
Could not reuse: none.
Inventory and catalog updates in this task: U12 row and its catalog entry (the `action` slot); no row for `ReasonSelect` (not shared).
```

The table holds only "adapt" and "create" rows, and a "reuse" row only when choosing it needed a reason (one of two duplicates, a variant somebody might not expect).
