# One agent config directory per company

## What
Each company or client gets its own agent configuration directory: its own rules file, memory, skills, permissions and credentials. The agent is started with that directory (for example through the environment variable that sets the agent's config directory, a shell alias or an editor profile), so nothing from one company is loaded in another's sessions. Before any write to the git host (push, pull request, comment), the agent checks which account it is acting as and stops if it is not the one this company expects.

## Why
A single shared directory mixes one client's memories, rules and credentials into another client's sessions. Rules written for one team's process leak into a project that works differently, and a memory about one codebase misleads work on another. A wrong git identity can push or comment as the developer's personal or other client account, which is hard to undo and may break a contract.

## Evidence
- The developer works with a personal account and a work account on the same git host. Checking the active login before every write, and pointing the CLI at a per company config folder, kept every write under the work account.
- A personal side project was moved to its own config directory and editor profile; its sessions stopped loading the work rules and its work stopped appearing in the client work log.
- Some editor integrations read only the default config location for their session list; a link from the default location to the company directory fixed it without merging the configs.

## How to adapt
- Pick the switching mechanism the developer's tools support: an environment variable in an editor profile, a terminal alias, a wrapper script.
- Name skills and rules files with a company prefix so a misplaced file is easy to spot.
- Keep the git host CLI config per company too (for example `GH_CONFIG_DIR` for the GitHub CLI) and record the expected login in the rules file.
- Credentials live in files outside every repository, readable only by the developer, one set per company.
- Check what an account switch shares: two directories logged in to the same agent account still share usage limits.

## When not to use
- A developer with a single employer and no side projects: one directory is enough, though the identity check is still cheap.
- Throwaway experiments with no credentials and no memory worth keeping.
