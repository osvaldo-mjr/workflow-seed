# Reuse inventory and a component catalog

## What
Three pieces. First, beside the business and quality studies, the agent studies what the project already has to build an interface with and writes an inventory, `reuse.md`: whether a catalog exists and of which kind, every shared component with its variants, its states and how many files use it, the kit of each feature, the duplicates (two pieces for one job, never settled by the agent), the styles and their tokens, and the shared helpers. Second, when the project has no place where a component can be seen alone, the agent builds a catalog on the developer's machine: a development only page with the real components, their states, the screen sizes and the themes, hidden from version control, with a draft of the text the developer may send to offer it to the team. Third, every plan gets its reuse section from the inventory: each piece the task needs is reused as it is, adapted (the change goes into the existing piece) or created (naming the closest pieces and why none fits).

## Why
A search made for one task finds only what somebody thought to look for, so an agent that cannot name the existing dialog writes a second one. A list written by hand goes stale in a week and nobody trusts it. A catalog imports the real components, so it cannot drift from them, and it shows what a list cannot: whether the dialog fits a short phone. The agent still needs text to plan from, so the inventory stays, short, and is checked against the catalog. A developer who joins a project sees in one page what there is to build with, and the team is offered something already working instead of an idea.

## Evidence
- The study was tried on two running projects. In one it listed every file of the two shared component folders, matching a catalog the team had built by hand later, and found what no task search had: two parallel component sets with fourteen names in both, the main button used in about seventy files on one side and sixty on the other. In the other it recognized two existing benches and reported that they show whole screens, never a component alone.
- A sample of ten counts from the two inventories was checked by search: seven exact, three off by one to seven.
- The first version of the plan's reuse section listed 38 pieces for one task, most of them "reuse as it is". The version here keeps the table for what is adapted and created: on the same task, 12 rows and one line naming 14 pieces reused as they are, in half the length. Both versions proposed the same new file of pieces the task really delivered, and an equivalent second one. That run had no mockups at hand and marked five choices as guesses, which is why the text now sends the agent to the mockup. Three more runs had the mockups at hand, first as pictures and then as the source of each frame, and the choices followed the drawing: two pieces changed sides and the new files matched the names the task really created. Across those runs the line between adapt and create moved for the same piece. Both sides were defensible, and that is the decision the table puts in front of the developer.
- That task's pieces lived in a kit of its own feature, which the first study named in one sentence. The inventory was of little help there, hence the table per kit.
- The catalog text was tried on a throwaway copy of a project, at a commit before its team had a catalog. The agent reached the same shape the team later built: frames at the exact sizes, one entry per file, an open overlay only by address, the theme put back when the page is left. Nothing was run in that try, so that the page opens and looks right is not proved. The first real use is the test.
- The same try showed two limits of hiding the catalog from version control: a project whose routes must be declared in a tracked file cannot hide everything, and a build tool that skips ignored files may render the page differently.

## How to adapt
- Copy the three texts of `assets/reuse-study/` as they are: `study.md` into the business skill, `plan-pass.md` into the task skill, and follow `catalog.md` when building.
- Use the catalog the project has. Build one only with the developer's ok, and never one beside another.
- Start the catalog with the most used components and both sides of each duplicate. The missing list carries the rest.
- While the catalog is on one machine, check the shared folders after every update from the base branch: a component somebody added has no entry, one removed breaks its entry, a new variant is not shown. A change inside a component shows by itself.
- When a tracked file must change for the catalog to run, the developer chooses the way out. The agent never hides an edit of a tracked file.
- Offer it to the team with the duplicates the inventory found, by name. Sending is the developer's.

## When not to use
- A project with no interface: keep only the helpers part of the inventory, or nothing.
- A throwaway prototype.
- When the policy forbids writing in the project: the inventory alone, in the personal directory.
- A team with a catalog that works: the inventory points to it and nothing is built.
