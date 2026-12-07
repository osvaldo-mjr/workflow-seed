# Ownership check before starting

## What
Before any branch or code, confirm that nobody else has the task. Check four things: no open pull request mentions it (search title and body for its number or key words), no comment on the task says someone else is on it, the assignee is you, and the tracker state does not show another owner (another person's "doing" column, an on hold state, a linked pull request). Any hit stops the work and goes to the developer with who has it.

## Why
Two people (or a person and an agent) silently doing the same task waste a whole session, produce two competing pull requests and confuse the tracker, because each side moves the task card as if it were theirs.

## Evidence
An agent started a task while a teammate was already fixing it. The teammate had commented "in progress by <name>", which the agent read as an assignment label rather than as "this person is working on it now". The teammate's pull request with the same fix appeared within the hour, and the task description, which the agent had read only as a truncated preview, already said a pull request was open. The agent had also moved the teammate's card back to its own column. Since the check became a required first step with a literal reading of such comments, the duplicate has not recurred.

## How to adapt
- Search where pull requests live (GitHub, GitLab, Bitbucket) by the task number in title and body, and by the main title words when the task has no number.
- Read the full task description and comments through the tracker's API (Jira, Linear, GitHub Issues, Asana), not a list preview.
- Read "in progress by X", "I'll take this" and similar comments literally: X has it.
- Your own draft pull request for the same task from your own branch is a resume, not a conflict: continue on that branch.
- Solo developer: keep the open pull request search; it still catches your own forgotten branch.
- If assignment is informal on the team, replace the assignee check with a question to whoever hands out work.

## When not to use
- Throwaway spikes or local experiments that will never become a pull request.
- A task the developer hands over in the same message saying it is unclaimed and was just created.
