# Visual plans

## What
Every plan with code reaches the developer as a local HTML page instead of chat text. The page opens with the decisions the developer must make, each with its options, the recommended one marked, and an answer box that writes the chat answer for them. Then it shows the whole change before any code: what was found (marked confirmed, inferred or unknown), the business rules touched, what is reused, adapted and created, the quality section category by category, a module map in four colors (new, changed, reused, removed) with a numbered "what changes" table, and only the diagrams whose trigger fires: rules (every end a requirement), sequence, states, database (map, columns, steps, production impact, SQL), concurrency (both actors winning), layout (screenshots of the real components), and for a feature the parts in waves and the path to production. Every block not drawn is listed with its reason, so leaving one out is a decision. Requirements, each with its origin, and tasks close the page. The developer answers in chat: "approved", or the numbers they change. The agent never approves a plan, not even in autonomous mode. The page is kept up to date: after the approval it shows each answer, and after the [plan check](plan-check.md) it opens with what was done, what is missing and what changed.

The page is cheap to make: a fixed template plus a small `plan.json` the agent writes; a render script validates the data and refuses a plan with gaps (a block neither drawn nor left out, a missing screenshot, a question without a recommendation, a requirement no task covers or that is not an end of the rules diagram, an approved plan with a question unanswered). The page draws the module map, the rules, the sequence and the concurrency cases itself, from the same Mermaid text, in a form made for reading (lanes with callers above what they call, a decision tree, a timeline). Every diagram carries a "how to read" line and an Enlarge button, the page works on a phone, and a headless check opens it at desktop and phone width and reports broken or too wide diagrams before it is sent.

## Why
A plan in chat text hides the shape of the change: which modules are new, which callers are touched, what the person will see. The developer approves words and discovers the design in the diff. Problems that a picture shows in a second (a screen that does not fit a phone, two writers racing for the same row, a status with no way out) surface in review, in testing or in production instead. A page approved block by block also gives the agent a precise contract: it builds what was drawn, and the manual test checks the screens against the approved screenshots.

## Evidence
- On a feature delivered in many parts, the staging test found layout problems only after the parts had merged (a dialog off screen on short phones, a crowded layout). Screenshots of the real components at phone size, approved up front, would have shown them before any code.
- Writing the whole page by hand for each plan was estimated at 6 to 9 thousand output tokens and looked different every time. A template plus data brought a plan with every block to about 4 thousand, and a revision to a few hundred.
- Two rules came from the first real plans: diagrams squeezed to the page width became unreadable (hence natural size, Enlarge, top to bottom past six nodes, and the wide diagram check), and a screenshot run that hit an error page or a lost session produced convincing but wrong images (hence the refusal and nothing kept from a failed run).

## How to adapt
- Copy the template, scripts and reference from `assets/plan-visuals/` into the task skill and fill `plan-config.json`: the project name and one accent color, plan language and its strings file, screenshot sizes, how the app switches theme (local storage key, query parameter, or none), local URL, how to sign in for screenshots (account and the path of a password file, never the password), and how to show the page path.
- Layout needs a development only showcase route that renders the real view components with fixture data; screens shown there are split into a view (props only) and a container. If the project has none and may not get one, leave the layout block out with that reason.
- Keep the support material in reference files loaded on demand, never in the skill's main file.
- The node scripts need Playwright; installing it is a permission when the project does not have it.

## When not to use
- A task with no code (an environment setting, data entry): a short plan in chat is enough.
- Projects where the developer reads plans only on a phone or through a chat that cannot open local files: publish the page somewhere the policy allows, or keep the chat plan.
- When the company forbids sending code details anywhere: the page stays local, never published to an outside service.
