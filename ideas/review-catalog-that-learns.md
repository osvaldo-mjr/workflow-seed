# A self review catalog that learns

## What
The agent reviews its own diff against a catalog of defect categories before asking anyone else to review. Every finding from an outside reviewer (a colleague or a review bot), every CI failure the branch caused and every manual test failure is checked against the catalog. If no category covers it, it becomes a new one: a question the review should have asked, the real quote of the finding, what happened in two or three sentences, the lesson, and the test that goes red without the fix. The update is done before the fix is pushed or a new review is requested.

## Why
A self review that never changes keeps missing the same class of bug, so outside reviewers keep finding it and every pull request needs another round. An outside finding means the self review has a gap; recording only the fix closes that one bug, not the gap.

## Evidence
- A review bot found a defect where a retry resumed stored work under a rule the change had just narrowed. Written as a category ("I gated who receives it: does anything already stored still carry the old value?"), later self reviews checked queued and stored work on their own.
- One finding showed that several self review passes had checked that a new alert was opened once, and never what closes it. The new category named the question that was missing.
- Updates that waited for an approval landed after the fix was already pushed, so the next round met the same gap. Making the update pre approved and a gate before the next push fixed the order.
- Categories phrased as questions in the first person ("my change makes code reachable that never ran: did I review it as new?") were applied more reliably than rules phrased as prohibitions.

## How to adapt
- Seed the catalog from the project's own review history: past review comments, reverted commits, incident notes. An empty catalog is fine; it grows.
- Keep a short index (one line per category) and the full entries in files grouped by theme, loaded on demand.
- If the team already owns a shared review checklist, keep your own additions in a separate file with their own numbering, so a new team version can be merged without losing them, and remove an addition once the team covers it.
- Record which pull requests were already processed, so the same findings are not added twice.
- Each entry keeps the verbatim quote: paraphrases lose the detail that made the bug real.

## When not to use
- A throwaway prototype or a repository with no outside review and no CI: there is nothing to learn from.
- A finding that is a style preference or a false positive: record it as a reviewer quirk, not a defect category.
- When the catalog grows past what a review pass can read: merge categories that are cases of the same question before adding more.
