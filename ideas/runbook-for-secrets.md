# A maintenance runbook for every secret or outside config

## What
Any setup that relies on a secret, a token or configuration outside the repository (an environment variable in the hosting provider, a CI token, a webhook secret, a setting in a third party dashboard) ships with a runbook in the repository docs. The runbook says what it does and why, where it lives, its exact scope, how to create, rotate and revoke it, how to verify it works, and what happens when it fails. It never contains the secret value. The runbook is part of the acceptance criteria of the task, not an optional extra.

## Why
The person who set it up will leave: a contractor ends the contract, an employee changes team. Outside config is invisible in the code, so the next maintainer finds out it exists only when it expires or breaks, and then has to reverse engineer it under pressure.

## Evidence
- The developer is a contractor and expects to hand over the project. A preview deploy token set up for one task was the trigger: its scope and rotation lived only in his memory, so the runbook became a deliverable on that task and a standing rule after it.
- A production migration runbook written the same way (steps, a check after each, what to do on mismatch) let the agent run the procedure on request and stop at the first check that did not match.

## How to adapt
- Put runbooks where the team looks: a `docs/operations` folder, the wiki, the infrastructure repository.
- Use the team's names for environments and secret stores (a cloud secret manager, CI secrets, the hosting provider's environment variables).
- Add the runbook as a checklist item on the ticket so the review can check it.
- When a shared credential needs someone's approval to use, the runbook names who approves, not the value.

## When not to use
- Secrets already managed by a platform team with its own documented process: link to it instead.
- A personal throwaway token for a one time local experiment that is revoked the same day.
