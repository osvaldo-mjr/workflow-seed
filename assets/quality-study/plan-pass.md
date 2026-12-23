# Quality pass of a plan

Every plan has a section **Quality**, written after the functional requirements and the chosen approach, and before the tasks. It decides, category by category, whether the task must do something beyond its feature, and how that is proved. It uses the baseline in `quality.md`: new code does not fall below what the neighboring code does.

The section is short on purpose. Only a hazard specific to this task becomes a requirement. What the task gets by doing as its neighbors do is one line per category.

## Steps

1. Read `quality.md` (the Gates table and the ten categories) and the task. Read the code the task will touch and its neighbors (the callers, the sibling endpoints or screens, the tests next to them).
2. **State what changes**, before any category: each write the task adds or changes (`W1`, `W2`...: table and columns, file, outside call, a message or action sent to a server, browser storage, a cookie, state a client keeps between screens), each read that now decides something (`D1`...), and each visible piece (`V1`...: screen, dialog, button row). A store the task must not write is listed too. When the task leaves the approach open, name the one the plan chose. A choice that would change this section is a question, and the section is written on the recommended answer.
3. For each of the ten categories, in order, check its triggers against that list. One row per category:
   - **applies**: which trigger fired and on what (name the file, screen or table);
   - **does not apply**: the reason in one clause, specific to this task ("no screen changes", not "not relevant").
4. For each category that applies, write one line **Same as neighbors**: what the task does as the code next to it does, with the `N` ids, the gates that will check it and the neighbor `path:line` it copies. No `R` id. With no gate for it, say "no gate". A category may apply and have only this line, or only requirements.
5. Walk the hazards (below) over the list of step 2. Each hazard that is real for this task becomes a requirement `R<n>`, continuing the numbering of the functional ones. A hazard you checked and found covered is one clause under "Walked, nothing needed". Each requirement has:
   - one checkable sentence that names the code path. "Must be fast" or "must be secure" is refused: say what is true when it is done;
   - **origin**: an `N` or `G` id of the baseline, "neighbor: `path:line`" (code that does the right thing, or the code that creates the hazard), "task" (the task text asks for it), or "developer's decision". When the neighbors do the wrong thing and no row or task text says what is right, there is no origin. A requirement with no origin is 🔴: it becomes a question and is not built until answered;
   - **proof**: `test` (the kind and where it goes), `gate` (its `G` id), `manual step` (what a person does and sees), `measurement` (the tool and the number, only when a source states the number), or two of them. A test no gate runs counts as a manual step. A requirement that waits for a question still names its proof. An existing test that stays green is not a proof: a proof can fail for this defect. When nothing can prove it today, write "proof: none today" and the developer decides whether to build the proof or accept the gap.
6. At most about 8 quality requirements in a plan; fewer is normal, and the limit is not a number to reach. With more, keep the ones on money, access to data, lost work and what a person cannot undo, and list the rest in one line each under "Left out, by choice" for the developer to pull back.
7. A finding about what the product should do (the task text contradicts the code, a case the task did not think of) is not a quality requirement: it goes back to the functional requirements as a question, marked "functional" in the list. When a finding has both halves, the quality half is a requirement and the product half a question.
8. Before using a baseline row, open its cited source. When the sentence moved inside the same file, use the row and cite the new line. When one of several sources still holds, use that one. A row with no source left is not used, and is reported so the baseline gets fixed.
9. Never invent a target. A number comes from the baseline, the task or a person. With no number, the requirement is "same as `<neighbor>`", naming the closest one; when neighbors disagree, ask.
10. Questions: what only a person can decide (a target nobody wrote, a trade between two categories, a requirement with no origin) and what only an outside system's documentation answers. Each with your recommendation and the requirement that waits for it.
11. A task with no trigger fired gets one line: "Quality: none applies (reason)".
12. When the plan is a page, the section is written into the `quality` key of `plan.json` and its requirements into `requirements`, as the visual plans reference says, with the same content as the output below.

## Triggers

| Category | Applies when the task |
|---|---|
| Security and privacy | adds or changes an entry point (route, action, job, webhook); reads or writes data that belongs to a user or an organization; changes who may do something; handles a secret, a token or personal data; sends data out (email, log, browser, third party) |
| Performance | adds or changes a query over many rows, a list, a loop over stored rows, an outside call (in a request or a job), or a dependency in the browser bundle |
| Reliability | writes to stored data; calls an outside party; runs in a job, a queue or a webhook; decides from a value read earlier; can be clicked or delivered twice; changes access or state while other work is in flight |
| Accessibility | adds or changes a control, a form, a dialog, an error message or a focus move |
| Mobile and responsive | adds or changes anything visible |
| Observability | adds a failure path a person must learn about, a background step, or a decision someone will ask about later |
| Compatibility | changes stored data shape, a public or shared contract, a migration, an env var, or what old clients, open sessions and saved drafts send |
| Texts and languages | adds or changes text a person reads on a screen or in a message, a date, a number or money shown |
| Maintainability | adds a module, a public export, a table, or crosses a boundary the architecture rules name; changes behavior a doc describes |
| Legal and compliance | touches consent, evidence kept, retention, or what a customer was promised |

## Hazards to walk

For each write and each deciding read of step 2 (the task's own, and the existing ones on the same rows):

1. It runs twice (a double click, a retry, a redelivery).
2. Another actor changes the state between the read and the write. List **every other writer of the same column or row** (search for it) and say what happens when each runs just before and just after.
3. It fails halfway.
4. It gives a different result on two runs with the same input (a clock, a locale, a random value), where the result is compared, hashed, cached or photographed.
5. **What already holds the old state** and is used after the change: saved deliveries and emails waiting for a retry, queued messages, claims, caches, open sessions, links already sent, drafts in a browser. List each store the old state reaches (search for it) and say what each does after the change.
6. Which other path reaches the same data without the new rule.
7. Existing code on the path the task touches or newly reaches that is below the baseline (a call with no timeout where the neighbors have one): fix it in the task or ask.

For each visible piece of step 2:

8. The smallest screen the baseline or the developer names, in the tallest state the piece can reach (every field and error shown): the main action, cancel and close stay reachable. With no size named, ask and use the smallest size the project's own tests or tools use.
9. Keyboard only: reach it, use it, leave it, and where the focus goes after.
10. While a request runs: **every control that stays enabled** (confirm, cancel, close, a click outside, the back button) and what each does.
11. The request fails after the person moved on (closed the dialog, changed page): where the failure shows. Hazards 10 and 11 are skipped for a piece that sends nothing.

## Output in the plan

```markdown
## Quality

Changes: W1 `user` (role, organization cleared) in `remove-member.ts`; W2 `session` rows deleted; V1 confirmation dialog in `member-dialogs.tsx`. Approach: clear the membership, keep the user row.

| Category | Applies | Why |
|---|---|---|
| Security and privacy | yes | new server action changes access (W1) |
| Performance | no | no list, no query over many rows |
...

Same as neighbors:
- Security: admin check and organization in the `where` as `x.ts:117` (N10, N12; G6 runs the access tests).
- Accessibility: the dialog primitive of `y.tsx:994` (N26).

Requirements:
- R7 (Reliability, hazard 2, origin N18, proof: test, database test next to `x.test.ts`): ...
- R8 (Mobile, hazard 10, origin neighbor `y.tsx:1007`, proof: test, component test with a pending action): ...

Walked, nothing needed: W2 twice (delete is idempotent); V1 keyboard (primitive handles it, `y.tsx:994`).
Left out, by choice: none.
Questions: ...
```
