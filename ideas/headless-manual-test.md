# Scripted manual test, run headless

## What
Before the final push, write a manual test script and have a subagent run it in a headless browser against the local app. The script lists numbered steps, each with actions, the exact expected text and its dependencies, covering: the happy path, each edge case the tests cover (missing input, other variants, boundary values), every other surface that shows the same data (list, detail, email, export), and the regressions that must look unchanged. The script records the branch and commit it targets. The runner checks them first, screenshots every step and writes a result file. The main session reads the result and looks at the screenshots for layout problems even when every step passes.

## Why
Unit tests pass while the screen is wrong: a value shown on the detail page but not the list, a column pushed off screen, a guard enforced in one entry point only. Watching a browser by hand costs the developer time; skipping it ships those bugs.

## Evidence
Headless runs found defects no test caught, including a page that leaked a token in a request only a real browser made. Screenshots of passing runs showed layout regressions (columns hidden, horizontal scroll). The developer chose to never watch runs live, so the choice is no longer asked. Runs on the wrong commit were stopped by the branch and commit check instead of producing a false pass.

## How to adapt
- Use the project's browser automation (Playwright, Cypress, Selenium) loaded from the repository.
- Write layout expectations only after measuring the same page on the base branch with the same data.
- Keep credentials out of scripts, logs and screenshots; read them from a local file inside the runner.
- List forbidden actions (production, real emails, irreversible admin actions, outside providers); those steps go to the developer to do by hand, one at a time.
- After a code fix, rerun only the steps covering the changed code, or the whole script after a high risk change.
- For APIs without a UI, the same script shape works with HTTP calls.

## When not to use
- Changes with no runtime effect (docs, comments, test only refactors).
- Projects with no runnable local environment; use a staging run instead.
