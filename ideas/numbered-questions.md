# Numbered questions with a recommendation

## What
Ask questions in one numbered batch per stage of the work, not one at a time. Put the agent's recommendation right below each question. An unanswered question keeps its number and is not repeated; new questions continue the numbering after the last one asked. Once every question is answered, the next batch starts again at 1. An answer in prose without the number, a "no" or a "not now" closes the matching question; "wait for 3" keeps it open with what it waits on. Never use a multiple choice popup.

## Why
Questions scattered over many messages interrupt the developer again and again. A question with no recommendation makes the developer do the thinking the agent should have done. Restarting the numbering in each message makes "2: yes" ambiguous, and repeating open questions is noise, since the developer scrolls back to read their context anyway. A popup limits the answer to the options the agent imagined.

## Evidence
Twice a new batch reused the numbers of an earlier one, and the developer's short answers became ambiguous. Later, repeating open questions in every message was called noise. Questions the developer had already answered in prose ("we will not suggest that") were asked again under new numbers and felt stale. "No", "not now" and "I will call you when I want it" were also treated as still open, though they were answers.

## How to adapt
- Use the developer's chat language for the questions and recommendations.
- Decide what counts as a stage in your workflow: after the study, after the plan, before the push.
- If your chat client threads replies, numbering may matter less; keep the recommendation anyway.

## When not to use
- A single blocking question in the middle of a step: ask it plainly.
- Yes or no confirmations of an action the developer already asked for.
