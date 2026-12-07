# Gates judged by exit code

## What
Type check, lint, build and tests pass or fail by their exit code, never by reading or grepping their output. Each gate runs under a timeout, with its output sent to a file and the code printed right after: `timeout 2400 <cmd> > out.txt 2>&1; echo "exit=$?"`. Exit 124 means a hang to diagnose, never a run to repeat unchanged. In a pipe, capture the code of the gate, not of the last command.

## Why
Output reading fails silently: a summary line scrolls away, a grep for "error" misses a format change, a piped `tail` returns 0 even when the build failed. Without a timeout, a hung watcher or open handle blocks the session for an hour and gets killed by hand, leaving no clear verdict.

## Evidence
A gate run piped through a filter reported success while the build had failed, because the exit code came from the filter. Hung test runs were retried as they were and hung again; with a timeout and exit 124 treated as its own outcome, the cause (a dev server writing the same build folder, a background process matching its own pattern) was found instead. A mutation test that printed "no tests found" looked like a pass until the rule required a failing test name before restoring.

## How to adapt
- List the project's real gates (for example `tsc --noEmit`, `eslint`, the build, the unit tests) and the single command CI runs, if any.
- Pick timeouts from observed durations, with margin: minutes for a test subset, longer for a full build.
- If the build writes to a folder a running dev server also uses, run the gate in a separate worktree, or stop the server first.
- Read the output file only after a non zero exit, to find the cause.
- For mutation checks, require a named failing test in the output before restoring; "no tests" or a compile error is a broken mutation.

## When not to use
- Tools that always exit 0 (some formatters or reporters): use their check mode, or parse a machine readable report instead.
- Interactive debugging sessions where you watch the output on purpose.
