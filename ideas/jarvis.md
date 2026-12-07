# A project manager skill (jarvis)

## What
A dedicated skill keeps the work that is not code: every open question asked to someone (a manager, a teammate, a vendor) and every non code follow up (an idea, an access request, a doc to write, a decision the developer owes). It records each one through a small script, never by editing the storage by hand. When called, it lists what is open, checks whether the asked questions got an answer, says what each answer unblocks and offers the next step. It writes nothing outward itself: messages and tickets go through the skills that own them, each with the developer's approval.

## Why
Questions asked in chat get answered days later in a thread nobody rereads, and the work they were blocking stays blocked. Follow ups raised in the middle of a coding session are forgotten when the session ends. The developer ends up holding the whole list in his head.

## Evidence
- Questions to the product owner, teammates and vendors were spread across chat threads and tasks; with one record per question, a single call showed what was still waiting, on whom and for how many business days.
- A question that the code could answer was about to be sent to a teammate; checking the code first turned it into an improvement proposal instead.
- Keeping storage behind a script meant the record format could change (and was planned to move into the task tracker) without touching any skill.
- Showing everything open at once was overwhelming; a short menu by category (answered, to close, waiting, drafts, tasks), then one item per message, made it quick to work through.

## How to adapt
- Storage: start with local files behind the script; move it to the task tracker (Jira, Linear, GitHub Issues, a board) later by changing only the script.
- Record fields: who was asked, where it came from, what it unblocks, the link to the thread, status (draft, asked, answered, resolved); tasks have an owner, who they wait on, and open or done.
- Answer detection depends on chat access: with read access to the team chat, it reads the thread; without it, the developer pastes the answer.
- A question waiting more than a few business days gets a follow up offered, drafted through the chat skill.
- Before writing a question, check whether the code or the docs answer it.
- Work in the repository becomes a ticket through the task flow, not a jarvis task.
- Name it whatever the developer likes; a short memorable name helps it get called.

## When not to use
- A solo project with no one to ask: a plain todo list is enough.
- A team that already tracks every question in the task tracker with owners and due dates: point the agent at that instead of duplicating it.
- Never as a channel to send messages on its own: if it starts posting, it loses the approval step that makes it safe.
