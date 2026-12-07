# Approve every outward text

## What
Any text that leaves the machine (a tracker comment, a pull request title or body, a review reply, a chat message) is shown to the developer first, with its destination and exact text in a quote block. It is sent unchanged, only after the developer's ok on that text. Approving a plan that mentions a comment does not approve the comment. The text is written in the developer's first person, reads like a colleague's update and never names the agent, its skills, tools or sessions.

## Why
Text sent under the developer's name is the developer's responsibility. Generated text tends to sound like a log: lists of commit hashes, bracketed asides, tool names. Readers find that confusing and it erodes trust. Once text is posted, it cannot be quietly unsent.

## Evidence
A plan was approved that included posting a review request and a tracker comment; the developer then said he wanted to see every comment before it was posted, and that rule became permanent. Skill names appeared in tracker comments and confused readers. A milestone comment listing eight commit hashes with notes was rejected as "too robotic"; the accepted version said in three plain sentences who approved, what the main fixes do for users and that checks were green. A new direct message with no greeting was called impolite.

## How to adapt
- List every outward channel in your setup: tracker, code host, team chat, email, client reports.
- Write in the developer's first person, decisions included ("I approved the plan"), never "on behalf of".
- Milestone comments: two or three sentences saying what happened, why it matters and what is next. Keep hashes and tables for places reviewers need them.
- A new direct message opens with a short greeting and the person's name.
- Keep a short tone checklist (no judging words, reason for each request, point first, ask at the end) and grade drafts against it before showing them.
- If the workflow lets some steps post on their own (for example a fixed review request after green checks), list those exceptions explicitly.

## When not to use
- Machine to machine text nobody reads as a message (a commit status, a bot trigger the developer pre approved as an exception).
- Solo projects with no audience, where the developer prefers speed.
