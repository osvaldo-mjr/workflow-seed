# Progress list in chat

## What
For work of three or more steps, show a list in chat: one short line per step, in the order the steps start, each with one of three marks. Done: the step finished and its own check passed. In progress: running (with a count when there is one, "3 of 10 done"), failed, incomplete or waiting for someone. Not started: also used for skipped, not applicable or to be redone. Any line that is not plain "in progress" or "not started" says which case it is and why.
Show the whole list when the work starts, and again when a step finishes, the plan changes or the developer asks how it is going.

## Why
Long agent runs bury the state of the work under tool output. The developer has to scroll and guess what is done, what failed and what is still ahead. A step marked done without its check passing hides a failure until much later.

## Evidence
The developer saw the list once, said it gave him a clear view of the work, and asked for it in every multi step workflow. It was then added to each skill with several steps as a one line "Progress list" naming that skill's steps, so the list looks the same every time. Short skills and skills that run inside another skill's step were left without one.

## How to adapt
- Pick three marks that render in your chat client (emoji, `[x]` `[~]` `[ ]`, or words).
- Write the lines in the language the developer chats in.
- Keep the list in chat only: not in files, the tracker, pull requests or a subagent's report.
- Name the steps in each skill once, so every run shows the same lines.
- A skill that coordinates long work over days may show the list only at hand over or when asked.

## When not to use
- Work of one or two steps: a sentence says more.
- A step that is itself a line in another skill's list; nesting two lists adds noise.
- Unattended runs where nobody reads the chat; write a final report instead.
