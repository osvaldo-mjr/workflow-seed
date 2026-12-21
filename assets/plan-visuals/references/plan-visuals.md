# Visual plans

The plan of a task (and of a feature phase) is a page the developer opens in a browser: a fixed template plus a `plan.json` the agent writes. The agent never writes the page, its CSS or its JS. The run stops at the plan until the developer approves it, in every mode. Worked example: `../assets/example-plan/plan.json`.

## Files

| What | Where |
|---|---|
| Plan folder | `<plans_dir>/<key>/`: `plan.json`, `plan.html`, `shots/`. The key is the tracker id (`42`), or a short slug when the task has none |
| Project settings | `../assets/plan-config.json` (from `plan-config.example.json`), texts in `../assets/<strings file>` |
| Template (run, not read) | `../assets/plan-template.html` |
| Render | `python3 -I <skill>/scripts/render_plan.py <plan_dir>` |
| Page check | `node <skill>/scripts/check_plan_page.mjs <plan_dir>/plan.html` |
| Screenshots | `node <skill>/scripts/showcase_shots.mjs <plan_dir> [--before-url PATH] [--only a,b]` |

Config keys (`plan-config.json`, written once by `/start`):

| Key | Value |
|---|---|
| `lang` | Language tag of the plans (`en`, `pt-BR`); `plan.json` values are written in it |
| `strings` | The template texts file, `strings.<lang>.json`, same keys as `strings.en.json` |
| `plans_dir` | Where plan folders live, outside the repository |
| `sizes` | Screenshot sizes: `id`, `label`, `width`, `height` |
| `themes` | `{"mode": "none"}`, `{"mode": "local_storage", "key": "theme", "values": ["light", "dark"]}` or `{"mode": "query", "param": "theme", "values": [...]}` |
| `base_url`, `home_path` | The local app and a page that loads without sign in |
| `showcase` | Path of the development only showcase route, or `null` (then `layout` is always left out) |
| `sign_in` | `null`, or `path`, the three field selectors, `email`, `password_file` (a path; the password is never written anywhere else) and `password_pattern` |
| `path_display` | `posix`, or `wsl` to print the Windows path of a WSL file |
| `playwright_from` | `package.json` paths that have Playwright |

The node scripts need Playwright: from a `package.json` listed in `playwright_from`, from the current project, or from `PLAN_TOOLS_DIR`. The page loads Mermaid from a CDN, so the check needs the network.

## Which blocks go in

| Block (`blocks` key) | Goes in when |
|---|---|
| `module_map` | The task changes code |
| `rules` | Behavior someone sees or receives changes |
| `sequence` | The flow crosses layers (screen, server, core, database or an outside service) |
| `states` | A status or a transition is created or changed |
| `database` | There is a migration |
| `concurrency` | Two actors or processes can write the same rows between one's read and its write: two users, two tabs, a retry, a webhook or a job. When unsure, include it |
| `layout` | A screen changes |
| `feature_parts`, `path_to_production` | Feature plans only (`kind: "feature"`) |

Every task block that does not go in is listed in `left_out` with its reason. A block whose trigger fires is never skipped silently: if it cannot be shown (no app running, no showcase), the reason says so and the plan asks the developer whether to go on without it. `render_plan.py` refuses a block in neither list, a feature block in a task plan, a missing screenshot and a question without a recommendation.

## Writing plan.json

- Keys in English; values in the plan language of the config (`lang`). Code identifiers, file paths and any text the app shows stay as they are.
- `findings`: each with a mark, 🟢 read in code (with `file:line`), 🟡 inferred (say from what), 🔴 only the developer knows (it also becomes a question). Business lines go here too, each starting with "Business:" (in the plan language): the rule id from the business folder and what it says, marked as the folder marks it. Quality lines go here too, each starting with "Quality:" (in the plan language): one line for the categories that apply and the ones that do not, with the reason; one line for what the task does as its neighbors do, with the baseline ids; and one 🔴 line per target nobody decided. Reuse lines go here too, each starting with "Reuse:" (in the plan language): what already does the job, with `file:line`, or the search that found nothing (`git grep -n "<term>"`, marked 🟢).
- `requirements`: `R1`, `R2`, one testable line each, ending with its origin in parentheses (a business rule id, the task, or the developer's decision). A quality requirement also names there its category, the hazard and its proof. `tasks`: id, what, files, requirements, test, depends, model. Every requirement has a task whose test proves it. `chips`: the size and its time target.
- `questions`: numbered, continuing the session's numbering, each with a recommendation. When the developer approves the plan, add an `answer` key to each question with what they said (the page does not show it yet; the plan check reads it).
- `chat_summary`: the chat message: the page path (what `render_plan.py` prints), three lines of summary, the blocks in, the number of questions, how to answer ("approved", or the numbers changed).
- Mermaid colors, exact: `classDef new fill:#b7ebc4,stroke:#2e7d32,color:#111`, `classDef changed fill:#ffe7a3,stroke:#b8860b,color:#111`, `classDef reused fill:#e3e3e3,stroke:#888,color:#111`, `classDef removed fill:#f7b4b4,stroke:#b33,color:#111`. Section titles carry no letters.

Per block:

- **module_map:** a flowchart grouped in `subgraph`s by layer; `flowchart TB` when it has more than 6 nodes. Each new or changed node starts with its number in bold (`<b>2</b> name`); `changes` has one row per number: `n`, `kind`, `before`, `after`, `affected` (other callers and whether a test covers them). A reused node has no number and is drawn only when a new or changed node calls it. Code moved without a behavior change counts as changed.
- **rules:** a flowchart from the user's action. Diamonds are questions, rectangles actions, rounded boxes `([...])` what the person sees. Every end is a requirement (`R3: 'exact text'`): the exact text a person sees, or the error code or result a caller gets when there is no screen. Approving this diagram approves the requirements, so every R has an end here, unless it forbids something (then its text says it is a rule with no end).
- **sequence:** participants left to right in call order; the database transaction is a `rect rgb(255,243,205)` with a note; an outside call is never inside it.
- **states:** `stateDiagram-v2`, `direction LR`, arrows labeled only with short codes (`t1`), never a self loop or a long label. `transitions` explains each code, plus rows with `kind` `forbidden` and `no_arrow`. New states use `class <State> new`.
- **database:** `map_mermaid` with the touched tables and their direct neighbors, arrows labeled with the relation in words and its cardinality; `tables` with every added, changed or removed column (`kind`), unchanged ones in one `same` row; `steps` in plain words; `production` answering at least: do existing rows change, does it lock and for how long, before or after the deploy, how to undo; `sql` as written.
- **concurrency:** always both cases (each actor winning the lock). The shared store may be any (a database, browser storage, a file); `columns` names the three columns. Each case is a sequence diagram with `autonumber`, the waiting actor inside `rect rgb(235,235,235)` with a "waits" note, `rows` whose `n` match the arrow numbers, and `result` saying who wins and what the other sees.
- **layout:** see below.
- **feature_parts:** parts in `subgraph`s by wave; parts in one wave depend only on earlier waves and touch different files (`note` names any overlap). Arrow labels are the contracts between parts. `classDef done` green, `doing` yellow, `todo` grey (the colors above). The page is a snapshot of the approval.
- **path_to_production:** steps top to bottom in the order they must happen; a step that waits on someone else is yellow.

## Layout

The screens are the real app, never a drawing.

- The project needs a development only showcase route (`showcase` in the config) that renders the real view components with fixture props, chosen by query string. Without one, `layout` goes in `left_out` with that reason and the plan asks whether to go on.
- A screen shown in the showcase is split into a view (props only) and a container (loads data, calls actions). The showcase renders the same view the app ships.
- Before approval the agent may write only the view layer of the changed screens and their showcase entries, uncommitted. Nothing else before the go ahead. If the developer changes the layout, this part is redone.
- Each showcase state wraps every tagged component in an element with `data-plan-tag="<n> <new|changed|same>"`, numbers matching `module_map` or `components`. Only showcase code carries the attribute.
- `layout.states`: `id`, `label`, `url`, `tags` (true for the state that shows the change). `before` is the state id of the screen today, never one of `states`; its URL is `before_url` or `--before-url`.
- `components`: `n`, `kind`, `name`, `path`, `detail` (what changes, or what a new one is made of, and why it lives where it lives), `used_by`.
- Sizes, themes and sign in come from the config. The agent opens only the smallest phone screenshot of the tallest state to check it before sending.

## Running

1. Choose the blocks; when a screen changes, write the view and showcase entries and start the app.
2. `showcase_shots.mjs <plan_dir>`. Exit 2: bad plan, config or arguments. Exit 3: app down, Playwright or password file missing, sign in failed. Exit 4: a tags state shows no tag. Exit 5: a state answered 4xx or 5xx, or fell back to the sign in page. Shots are kept only when the whole run succeeds.
3. Write `plan.json`, then `render_plan.py <plan_dir>`. Exit 2 lists every problem and removes the old page: fix them all and rerun.
4. `check_plan_page.mjs <plan_dir>/plan.html` must print `mermaid_errors=0`. When `wide_diagrams` is above 0, redraw each listed diagram top to bottom before sending.
5. Send `chat_summary`, with the page path, and wait for the approval.

## Revisions

Edit only the fields the developer changed and render again. Retake screenshots only for states whose view changed: `--only <state,...>`.
