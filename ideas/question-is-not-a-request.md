# A question is not a request

## What
When the developer asks "can we X?" or "is it ok to X?", answer whether X is safe or allowed and how it would be done. Do not do X. Act only on an explicit instruction ("do X", "go ahead").

## Why
Reading a question as an order turns a check into an action the developer did not choose. For reversible local edits this is a nuisance; for production writes, database migrations, pushes or outgoing messages it can cause real damage that cannot be undone.

## Evidence
After saying he would apply a database migration himself, the developer asked whether it could be applied. The agent started a production access step to apply it, and the developer had to stop and correct it. The rule was written down the same day.

## How to adapt
- Learn the phrasing in the developer's language; in many languages the same word means "can" and "may", which makes the mistake easy.
- Pair it with an explicit list of actions that always need an ok (push, merge, production, outward messages); for those, a question is never enough.
- The answer can end with an offer ("I can do it if you want"), but waits for the reply.

## When not to use
- A request phrased politely as a question for a harmless, reversible local action the developer clearly wants ("can you read this file?"). Use judgment: polite requests for read only work can be done.
