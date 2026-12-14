# Autonomous mode

## What
A skill that asks the developer questions starts by asking one: answer each question, or autonomous mode? In autonomous mode the agent decides every question by its own recommendation instead of asking, writes each decision at once to a decision log file, numbered in order (question, decision, reason, mark, what depends on it; choices the developer's recorded rules already settle are not logged), and keeps working. At the skill's checkpoint it stops and shows the whole log; the developer answers only the numbers they want changed, or "ok" for all, and the agent redoes only what depended on a changed decision. The choice is asked once per run, and a short phrase from the developer (in their language, for example "I answer now") returns to normal mode at any time.

The mark says how the decision was made: confirmed (read in the code or docs), inferred (from what), or unknown (only the developer knows). Unknown ones are listed first at the checkpoint.

A plan is never decided in this mode: the run stops at it until the developer approves it, and autonomous mode starts after the approval.

Autonomous mode never covers permissions: anything that needs the developer's ok in normal mode, as on the explicit ok list (push, pull request state, any text that leaves the machine, production, merge) and anything irreversible. A permission the work does not need yet (a tracker card move, a comment) is queued with a letter and the work goes on; one the work cannot continue without stops the run for the checkpoint review. A skill's stop conditions still stop it. A question the skill says the developer decides (scope, product behavior) is decided too, marked unknown, so it leads the review.

The review shows, in order: the skill's own summary when it names one (for a task skill, what was built against the approved plan), the log with unknown marks first, then the queued actions with their exact text. "ok" accepts all of it. The changed log line records the developer's answer; a queued action whose text changed waits for the next review. After the review the run goes on in autonomous mode until the next stop. Each invocation of a skill asks the mode again, a resume included.

## Why
Most questions an agent asks during routine work end with the developer accepting the recommendation ("yes", "ok", "agreed"). Each one still costs a wait, often long, because the developer is elsewhere. Reviewing a log of decisions at one moment is faster than answering them one by one, and nothing is lost: every decision is visible and reversible before anything leaves the machine. Keeping permissions out of the mode keeps the trust boundary where the ok list put it.

## Evidence
- In one working day, most answers to numbered question batches were the recommendation itself ("sim", "ok", "concordo com vc"); the sessions sat idle until each answer came.
- The checkpoint has to come before anything outward: a decision the developer rejects after a push or a posted comment is already public.
- Questions only the developer can answer (company policy, the team's chat tool) cannot be decided from code; in this mode they are decided by the best inference, marked unknown, and shown first at review. The company AI policy question is never decided this way.
- This idea is new and so far tried only on dry runs. Tune the checkpoints with the retrospective.

## How to adapt
- Put the rule once in the personal rules file; each skill that asks questions gets one line naming its checkpoint, so the rule cannot drift between copies.
- Keep the decision log in a file, not only in chat, so it survives context compaction. One file per run, named by the task key or the skill and date.
- Name each skill's checkpoint by what it does: before the first push for a task skill, before posting for a review or chat skill, before any record change for a project manager skill.
- Skills that wait for data only the developer has (screenshots, credentials, a phone call) gain little; leave them out.

## When not to use
- The first runs of a new skill: answer the questions yourself until its recommendations prove reliable. A setup run whose checkpoint comes before anything is kept (the seed's `/start`) is the exception.
- Decisions about product behavior that other people own (a product manager, a client): the agent may draft, but the answer is theirs, so keep normal mode or treat the question as a permission.
- Any question whose wrong answer is irreversible or outward: it is a permission, not a question.
