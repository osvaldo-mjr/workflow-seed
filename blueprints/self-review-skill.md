# Blueprint: self review skill (`<prefix>-running-self-review`)

## Purpose

An adversarial review of the developer's own branch before the final push, so outside reviewers find nothing the session could have found. It has questions for every changed function, a catalog of defect categories that grows from real findings, a verification method and a fixed output.

## Ideas applied

- [bounded-self-review](../ideas/bounded-self-review.md), [coverage-and-reuse-check](../ideas/coverage-and-reuse-check.md)
- [plan-check](../ideas/plan-check.md): the pass starts from its list instead of rebuilding it
- [review-catalog-that-learns](../ideas/review-catalog-that-learns.md), [delegate-and-review](../ideas/delegate-and-review.md)

## Interview answers that change it

- Code review: which reviewers' findings seed and grow the catalog; the team's own review rules, if any, become the first categories.
- Deploy model: how severe a missed defect is, which sets the pass limit.

## Sections of the generated file

SKILL.md:

1. Scope: the base branch, the full diff, read each touched function whole with its callers.
2. The questions per changed function: what happens the second time, does every path apply the rule, boundary values, can each test fail for its own defect, is every comment true. Adapt the examples to this codebase.
3. Coverage, reuse and business rules, once per pass, starting from the plan check's list when the task skill ran one: the business folder's path, and that behavior with no rule id or requirement behind it is reported as an invented rule. Quality, in the same step: each quality requirement has the proof the plan named, each "does not apply" of the plan is checked against the diff, and no new entry point, list, write or visible piece does less than its neighbors and `quality.md` do. Reuse, in the same step: each piece the branch adds is looked up in `reuse.md` before the search, and a shared piece added or changed has its row and its catalog entry.
4. The catalog: `references/index.md` (one line per category) and category files; load only what applies.
5. Verification: run focused tests, mutate each guard and see red, restore.
6. Findings: each fixed, disproved with `file:line`, accepted with a reason, or a follow up; pass limit and push gate.
7. Output format: summary, counts, findings with `file:line` and a suggestion.

References: `index.md`, the category files (start with one, `local.md`), `pass-brief.md` (the prompt for a subagent pass), and a companion skill `<prefix>-updating-self-review` that adds categories from outside findings.

Seed the catalog from the repository's last 20 merged PRs (review comments and fix commits) when phase 2 found that history reachable; otherwise start with one category from the team's known risks and say the catalog grows from the first outside review.

## Size limit

SKILL.md under 120 lines; categories in references, any size, indexed.

## Try it

Run one pass on a recently merged PR (read only, no mutation of the main checkout). It reports findings with `file:line`, the coverage table, each business rule the diff enforces with its id, and each place where the diff falls below the quality baseline, with the row id.
