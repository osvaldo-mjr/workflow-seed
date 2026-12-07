# Problem first improvement proposals

## What
An improvement idea that needs someone else's approval is written as a proposal with these parts, in order: the problem and the cost of doing nothing; what exists today (checked in the code, with counts); two or three options, always including doing nothing and reusing what exists, each with its trade off; the chosen option and why; its risks (what would make it fail, at most three lines); the effort, with how it was estimated; and only the questions the reader alone can answer. The proposal is tracked as an open question until the decision maker answers.

## Why
An idea pitched as a solution invites "why do we need this?" and stalls. Without the cost of doing nothing, the reader cannot weigh it against other work. Without "do nothing" and "reuse" as options, the proposal looks like a wish to build something new. Without risks, the reader finds them later and trusts the next proposal less.

## Evidence
- Ideas raised as chat questions ("should we add X?") were answered by checking the code: it already showed the gap, so the question became a proposal with the evidence attached.
- A draft proposal with open choices and "do you approve?" lines had to be rewritten before sending: the reader should only correct a decision, not make it.
- Effort is stated with how it was calculated, compared with how long similar tasks took in the work log, and with what it does not include; extra time for surprises is its own line, so the reader can see what is padding.
- Several small proposals sent in one numbered message could be answered "1 yes, 2 no" in one reply.

## How to adapt
- Who decides: a product owner, a tech lead, the team in a design review. Know who owns which decision.
- Where proposals live: a folder of files, a docs space, a design document template, or the tracker.
- Keep each proposal to one page; link to code paths instead of pasting code.
- Combine with fully decided proposals: every choice made, suggestions invited by a date, silence is not approval.
- On approval, the proposal becomes the source of the ticket.

## When not to use
- Small fixes inside the agreed scope of a task: just do them.
- Bugs: report them as bugs with steps, not as proposals.
- Teams with an existing RFC or design document process: use that template and add only what it lacks (often the "do nothing" option and the risks).
