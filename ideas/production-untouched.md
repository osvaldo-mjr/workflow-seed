# Production stays untouched unless asked

## What
The agent never acts on production systems, production data or production migrations unless the developer asks for that specific action. By default it writes the exact steps (commands, clicks, expected result) and the developer runs them, one at a time. When the developer does ask, the agent runs the documented procedure itself and stops at any check that does not match. Reads of production data go through one dedicated read only path, and only when the developer asks for that read.

## Why
A production mistake reaches real users and real data, and it may not be reversible. Agents tend to "prepare" by reading or poking production when they were only asked a question. Pulling production secrets into a local environment to run a quick query spreads them to places they should not be.

## Evidence
- The developer asked whether a migration could be applied; the agent started a production read to prepare it. The developer's answer was that the agent guides and he runs it, unless he asks otherwise. Later he refined it: when he does ask the agent to run the migration, it runs the whole runbook, stopping at any mismatch.
- A dedicated read only script for production queries replaced ad hoc reads, so secrets were never written to the local environment and the scope was obvious.
- A shared storage bucket used by both local development and production made the rule concrete: never list, empty or bulk delete it from local scripts.

## How to adapt
- Name what counts as production in this project: the live site, its database, queues, storage, cloud consoles, the deploy pipeline, a feature flag service.
- Say whether a merge to the main branch deploys to production; if so, merging is a production action.
- Provide a read only path (a read only database role, a reporting replica, a script with a read only connection) and document it.
- Write runbooks for the production steps the agent may be asked to run, with a check after each step.
- A staging environment is not production, but say so explicitly and list what it shares with production.

## When not to use
- Projects with no production yet (a prototype, a library with no deployment).
- A dedicated operations agent with its own audited access and approvals: follow that system's rules instead.
