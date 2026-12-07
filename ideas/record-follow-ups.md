# Record follow ups at once

## What
When a session raises a follow up that is not code (an idea, an access request, a setup step, a doc to write, a decision the developer owes), the agent records it immediately as a task in the tracking store, without asking first, and says so in one line. Before switching topic because something urgent arrived, it records the open topic first. Work that changes the repository becomes a ticket through the normal task flow, not a follow up.

## Why
Side items come up in the middle of other work and are lost when the session ends or the topic changes. Asking "should I record this?" interrupts the developer for something that costs nothing to record and nothing to delete later.

## Evidence
- Several follow ups agreed in chat during a coding session (a question to a vendor, a doc to update, an access to request) were found days later only by rereading old transcripts. After the rule, they appeared in the next status check on their own.
- An urgent request interrupted a half finished discussion; recording the open discussion as a task first meant it was picked up the next day instead of forgotten.

## How to adapt
- Use whatever store the project manager skill or the tracker offers; one command line per task is enough.
- Each task records an owner, who it waits on (if anyone), where it came from and, if any, the link to the conversation.
- Decide where a docs only change goes: some teams want a ticket, others a lightweight card.
- While the developer is still weighing an idea in conversation, record nothing; record it once it is called a decision or a follow up.

## When not to use
- Items the session will finish within the next few minutes.
- Teams where every follow up must go to the shared tracker with a human triage step: draft it there for approval instead of writing it directly.
- Anything containing secrets or customer data: record a pointer, never the content.
