# Ideas

One idea per file, each with What, Why, Evidence, How to adapt and When not to use. `START.md` says which ones to read in each phase.

## Working style

- [Progress list in chat](progress-list.md): work of three or more steps is shown as a list of steps marked done, in progress or blocked, or not started, shown again when a step finishes or the plan changes.
- [Numbered questions with a recommendation](numbered-questions.md): one numbered batch per stage, each with the agent's recommendation; unanswered ones keep their numbers.
- [Autonomous mode](autonomous-mode.md): the agent decides each question by its recommendation, logs it, and the developer reviews the log at one checkpoint; permissions never included.
- [Check before asking](check-before-asking.md): a question the code, docs or app can answer is not asked; a gap the code shows becomes a proposal.
- [A question is not a request](question-is-not-a-request.md): "can we X?" asks whether X is safe; answer it and wait.
- [Approve every outward text](approve-outward-text.md): every text that leaves the machine is shown with its exact wording and sent only after the developer's ok, in their first person.
- [Proposals go out fully decided](decided-proposals.md): every choice made, ask only what only the reader knows, silence is not approval. The structure of a proposal is in [problem-first-proposals](problem-first-proposals.md).

## Task and feature flow

- [Business context, studied from the project](business-context.md): the agent studies the business from code, tests and docs, writes marked rules and the questions for the owners; plans and self reviews check against it.
- [Quality baseline and the quality pass of a plan](quality-baseline.md): the agent studies what the project already practices beyond features, and each plan says per category whether it applies, what it does as its neighbors do, and which hazards become requirements with a proof.
- [Ownership check before starting](ownership-check.md): confirm nobody else has the task before any branch or code.
- [Plan before code](plan-before-code.md): marked findings, the business rules touched, a reuse section, a quality section, numbered testable requirements with their origin, a task table with model tiers, a size and numbered questions, then wait for the ok.
- [Visual plans](visual-plans.md): the plan is a local page from a template plus `plan.json`; diagrams only when triggered, every skipped block with a reason, screens from the real components; the agent never approves it.
- [Delegate the coding, review every diff yourself](delegate-and-review.md): subagents write code at the cheapest model tier that fits; the main session reviews, reverts each fix to see its test go red, and owns every commit.
- [Gates judged by exit code](gates-by-exit-code.md): type check, lint, build and tests pass or fail by exit code under a timeout.
- [Draft pull request in two pushes](two-push-draft-pr.md): an early draft for the developer's review, the final push after the self review and the manual test.
- [Bounded self review](bounded-self-review.md): at most two full passes, diff only reviews after that, scope frozen once the plan is approved.
- [Reuse inventory and a component catalog](reuse-inventory-and-catalog.md): the agent studies the shared components, kits, duplicates and styles, builds a local development only catalog when the project has none, and every plan says per piece whether it reuses, adapts or creates.
- [Plan check at the end of a task](plan-check.md): a reviewer on the cheapest model compares the diff with the approved plan item by item and says what was done, what was not and what changed; the main session confirms it and every change reaches the developer.
- [Coverage and reuse check](coverage-and-reuse-check.md): each requirement has a test on every path; every new function or constant is searched for an existing one; behavior with no business rule or requirement behind it is an invented rule; each quality requirement has its proof and no new code falls below the baseline.
- [Scripted manual test, run headless](headless-manual-test.md): a written script run by a subagent in a headless browser before the final push.
- [Feature branch with a coordinating session](feature-branch.md): one PR per part into a feature branch, then one final PR; the coordinator never writes code.
- [Docs sync at the end of a feature](docs-sync.md): the docs and the glossary absorb what the feature changed.

## Learning loop

- [A self review catalog that learns](review-catalog-that-learns.md): every outside finding the catalog missed becomes a category with the real quote, the lesson and the test.
- [Retrospective at the end of each skill](retrospective.md): at most three suggestions with evidence, applied only when accepted and tried before kept.
- [Memory: one fact per file](memory-one-fact-per-file.md): typed facts, feedback carries the why, nothing that git or the tracker already records.

## Project management

- [A project manager skill (jarvis)](jarvis.md): tracks open questions and non code follow ups, notices answers and says what each one unblocks.
- [Record follow ups at once](record-follow-ups.md): a non code follow up becomes a task the moment it comes up.
- [Work log and daily text for the client](work-log-and-daily-text.md): one sentence per delivery, turned into the client's daily text; only when there is a client.
- [Problem first improvement proposals](problem-first-proposals.md): problem and cost of doing nothing, options with doing nothing and reuse, the choice, risks and effort.

## Safety

- [One agent config directory per company](config-dir-per-company.md): identity, memory, skills and credentials never mixed; the git account checked before every write.
- [An explicit list of what needs the developer's ok](explicit-ok-list.md): the actions that need an ok, and the few a skill may do on its own after its gates.
- [Production stays untouched unless asked](production-untouched.md): the agent guides; it acts in production only when asked for that action.
- [A runbook for every secret or outside config](runbook-for-secrets.md): whoever set it up will leave.
