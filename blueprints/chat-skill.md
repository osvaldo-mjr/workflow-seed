# Blueprint: chat skill (`<prefix>-answering-chat`)

## Purpose

Helps the developer read and answer the team chat: finds new messages that need them, drafts replies in their voice, and sends only after approval of the exact text.

Created only when: the interview says the session may read the chat or draft for it, and there is a way to reach it (an MCP server, an API token the developer owns, or a browser profile).

## Ideas applied

- [approve-outward-text](../ideas/approve-outward-text.md), [jarvis](../ideas/jarvis.md), [record-follow-ups](../ideas/record-follow-ups.md)
- [autonomous-mode](../ideas/autonomous-mode.md): checkpoint at the first draft shown for approval; sending stays a permission

## Interview answers that change it

- Chat: the tool and the access level (read, draft, send after approval).
- People: who the developer answers to; how to mention them.
- Languages: the language of drafts.

## Sections of the generated file

SKILL.md:

1. Access: how the session reaches the chat; what it may never do (send without approval, react, delete).
2. Inbox: list messages that mention the developer or wait on them.
3. Draft: greeting in direct messages, first person, colleague tone, no tool or agent names; show the exact text.
4. Send after approval; record the link in `jarvis` when it asks something.
5. A message that asks for work becomes a candidate task for the tracker.

## Size limit

SKILL.md under 80 lines.

## Try it

Read the last day of one channel (read only) and draft one reply to a message that needs the developer. Nothing is sent.
