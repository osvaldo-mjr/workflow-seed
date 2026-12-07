# Work log and daily text for the client

## What
After each delivery (a merged change, a review, a setup, a resolved question), the agent appends one English sentence to today's work log through a small script. The sentence says what was delivered, starts with the ticket key when there is one and ends with the short commit hash when there is a commit. At the end of the day, a skill turns the log into a short text for the client: the date, one line with the main outcome, then one block per ticket with past tense outcome lines in the client's terms. The same text feeds the invoice or timesheet.

## Why
At the end of the day, reconstructing what was done from memory, git and chat takes time and misses work that left no commit (reviews, setups, questions resolved). A contractor who cannot show what a day delivered has a harder time justifying the invoice.

## Evidence
- With the log in place, the daily text is generated from it in one step, and it includes work that left no commit (reviews, setups, resolved questions) because each one got its own line when it was delivered.
- The script rejects multi line entries and dash punctuation, so the log stays uniform and the daily text needs no cleanup.
- The client text never names the agent, skills or tools; it describes what they produced ("a repeatable review checklist").
- Some days an issue was started and then stopped because someone else shipped the same fix; listing it neutrally, with why it stopped, kept the time visible without blame.

## How to adapt
- Where the daily text goes: a time tracking tool, an invoice line, an email, a chat channel.
- The ticket key format follows the tracker (`#123`, `PROJ-123`, a card name).
- Group by ticket for clients that think in tickets, by outcome for clients that do not.
- Leave out what only serves the developer's own setup (personal config, editor settings) and anything private.
- Personal side projects in the same machine never go in this log.

## When not to use
- There is no client to report to (an employee with no timesheet, a personal project).
- The team already gets a daily summary from the tracker or standups and nobody reads a second one.
