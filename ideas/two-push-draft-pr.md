# Draft pull request in two pushes

## What
Push twice per pull request. The first push, once every planned task is coded, reviewed and passes the local gates, opens a **draft** pull request so the developer can review the code early; its body starts with a status line saying the self review and manual test are not done and more commits will follow. Nothing else is pushed until the **final push**, after the bounded self review and the manual test pass. Then the body is replaced with the finished one and outside reviewers (bots or people) are asked for review once CI is green. The pull request leaves draft only by the developer's hand.

## Why
A pull request opened only at the end hides the code from the developer for hours, so a wrong direction is found late. Pushing every fix triggers CI and paid review bots on half done work, and each review round costs money and attention. Marking a pull request ready from the agent takes away the developer's last look before others treat it as done.

## Evidence
Before the change, the developer saw code only at the end and asked for direction changes after the self review had already run. With the early draft, he reviewed while the review passes ran, and his findings joined the next fix batch. Asking the review bot only after the final push and green checks reduced each pull request to about one review round. Visual changes wait for the developer's own look before leaving draft, which caught layout issues the tests did not.

## How to adapt
- Whether the first push and the draft PR happen without asking is the developer's choice, written in the explicit ok list; the default is to ask, with the exact PR text shown.
- The first push still requires the local gates and a check that the diff holds no secret or personal data.
- With no review bot, the final push is when human reviewers are tagged.
- If CI is expensive, the first push may skip optional jobs where the CI system allows it.
- If the team does not use drafts, open the pull request with a "do not merge yet" label instead.
- In a deploy on merge setup, say in the body what behaves differently in deployed environments.
- Fix pushes after the final push follow the same gates, each with its own diff review.

## When not to use
- Tiny changes reviewed in one sitting: one push is enough.
- Teams where every push is reviewed in pairing or where pull requests are never seen before they are complete.
