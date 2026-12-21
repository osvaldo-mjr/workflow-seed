# Docs sync at the end of a feature

## What
At the end of a feature (or any task that changes behavior), list what changed in behavior, rules and terms. Check each item against the project docs and glossary on the branch. Each doc or term not yet updated becomes a task in the same pull request; when nothing needs to change, the pull request says why.

## Why
Docs and glossaries drift one feature at a time. The next agent or new teammate reads a rule that is no longer true and builds on it, or uses a term the code no longer means. Doc updates left for later rarely happen.

## Evidence
Reviewers flagged doc sentences made false by the change itself (a description saying no value is shown, after the change started showing one). When each part of a large feature updated only its own docs, the final step still found terms and rules nobody had updated, because no single part saw the whole change. Making the sync a planned task of the final step closed that gap.

## How to adapt
- Name where docs live: README, a docs folder, an architecture or decision record folder, a glossary, the agent rules file.
- When the project has a glossary, use its terms in the list and add any new term the feature introduces.
- A small task does the same check in its self review ("is every comment and doc sentence true after the merge?").
- The business folder is part of the sync: a rule the task changed is updated there in the same task, with its new line, and so is a row of `quality.md` when the task adds, removes or changes a gate or a practice, and a row of `reuse.md` (with its catalog entry) when it adds, changes or removes a shared piece. It lives in the personal directory, so the pull request does not carry it.
- When the team keeps docs outside the repository (a wiki), list the pages to update in the pull request body instead.

## When not to use
- Pure refactors or fixes that restore documented behavior.
- Projects with no docs beyond the code; then the check is only comments and the pull request description.
