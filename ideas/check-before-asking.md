# Check before asking

## What
Before asking the developer or anyone else a question, check whether the code, the docs, the project's notes or the running app can answer it. If they answer it, report the answer instead of asking. If the code shows a gap (behavior that is missing), turn it into a proposal with a recommendation, not an open question.

## Why
Questions the code already answers waste a colleague's time and make the developer look unprepared. A question about a gap ("should we add X?") hands someone else the analysis the agent could have done; a proposal ("X is missing, here is what I suggest") gives them something to accept or change.

## Evidence
The agent drafted a question for the tech lead about whether an error hook existed; the developer asked why it was asking something the code could show, and the code did show the hook was missing. In another case a draft asked the product owner whether to add someone to an account, when the app's member list already showed that person there. Another time the agent asked a colleague about a service because its variable names appeared in the hosting settings; reading the code afterwards showed the work did not need that service at all.

## How to adapt
- List where answers live in your project: the main branch, the docs folder, a knowledge base, the app's admin screens, logs.
- When only a screen can answer and the agent cannot open it, ask the developer to check that screen first and draft from what they see.
- Before asking for access, a key or a setting, read the code that uses it and confirm the work needs it. A name in a list is not a reason to ask.
- Try first when trying is safe (a permission, a read only command) and ask only if refused.
- Keep proposals somewhere the developer can find them later (a folder or the tracker).

## When not to use
- The answer is a decision only that person can make (priorities, product choices, who should join): ask, with the facts you found.
- Finding the answer in code would take far longer than a quick question to someone waiting on you, and nothing is sent outside the team.
