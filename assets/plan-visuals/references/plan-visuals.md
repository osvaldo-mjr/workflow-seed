# Visual plans

The plan of a task (and of a feature phase) is a page the developer opens in a browser: a fixed template plus a `plan.json` the agent writes. The agent never writes the page, its CSS or its JS. The run stops at the plan until the developer approves it, in every mode. Worked example: `../assets/example-plan/plan.json`.

The page opens with the decisions the developer must make, each with its options and an answer box that builds the chat answer for them. Then come what was found, the business rules touched, the reuse choices, the quality section, the diagrams whose trigger fired, and what will be built. After approval the same page shows each answer, and after the plan check it opens with the result.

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
| `strings` | The template texts file, `strings.<lang>.json`, with every key of `strings.en.json` (the render refuses a missing key) |
| `project`, `accent` | The name shown at the top of the page, and one hex color (`#2bd9e4`) for its accents |
| `plans_dir` | Where plan folders live, outside the repository |
| `sizes` | Screenshot sizes: `id`, `label`, `width`, `height` |
| `themes` | `{"mode": "none"}`, `{"mode": "local_storage", "key": "theme", "values": ["light", "dark"]}` or `{"mode": "query", "param": "theme", "values": [...]}` |
| `base_url`, `home_path` | The local app and a page that loads without sign in |
| `showcase` | Path of the development only showcase route, or `null` (then `layout` is always left out) |
| `sign_in` | `null`, or `path`, the three field selectors, `email`, `password_file` (a path; the password is never written anywhere else) and `password_pattern` |
| `path_display` | `posix`, or `wsl` to print the Windows path of a WSL file |
| `playwright_from` | `package.json` paths that have Playwright |

The node scripts need Playwright: from a `package.json` listed in `playwright_from`, from the current project, or from `PLAN_TOOLS_DIR`. The page draws most diagrams itself; it loads Mermaid from a CDN only for states, the database map and any diagram it could not read, so a plan with those needs the network.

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
| `feature_parts`, `path_to_production` | Feature plans only (`kind: "feature"`), and required there |

Every task block that does not go in is listed in `left_out` (`block`, `reason`). A block whose trigger fires is never skipped silently: if it cannot be shown (no app running, no showcase), the reason says so and the plan asks the developer whether to go on without it.

## Writing plan.json

Keys in English; values in the plan language of the config. Code identifiers, file paths and any text the app shows stay as they are. Text between backticks is shown as code. `render_plan.py` checks everything below and lists every problem at once.

- `key`, `kind` (`task` or `feature`), `title`, `chips` (the size and its time target), optional `status` and `parallel_note` (which tasks can run at the same time, and the reviews).
- `chat_summary`: the chat message, also shown at the top of the page, in short paragraphs: three lines of summary, the blocks in, the number of questions. The page path is what `render_plan.py` prints.
- `findings`: `mark` and `text`. 🟢 read in code (with `file:line`), 🟡 inferred (say from what), 🔴 only the developer knows (it also becomes a question). Only what the other sections do not hold.
- `business`: one item per business rule the task touches: `id` (as in the business folder), `mark` (as the folder marks it; ⚠ for a conflict between sources) and `text` (what the rule says and what the task does about it). An empty list when none is touched; `business_note` then says why in one line.
- `reuse`: the reuse section, from the reuse pass. `rows`: `piece`, `choice` (`adapt`, `create`, or `reuse` when choosing it needed a reason), `what`, `why`. Lines, each optional: `as_is` (reused as they are), `tokens`, `raw` (raw values and their reason), `not_drawn`, `could_not`, `updates` (inventory and catalog). A task with nothing to reuse: `{"none": "<reason>"}`.
- `quality`: the quality section, from the quality pass. `changes` (the W, D and V list and the approach), `categories` (all ten: `name`, `applies` true or false, `why`), `neighbors` (one string per "same as neighbors" line), `walked`, `left_out`. Its requirements go in `requirements`. A task where no trigger fired: `{"none": "<reason>"}`.
- `requirements`: `id` (`R1`, `R2`), `text` (one testable line) and, always, `origin`: a business rule id, a baseline id, "neighbor: `path:line`", "task", "question 3", or "developer's decision" (the last three in the plan language). What nobody asked for and no rule says is a question, not a requirement. A quality requirement adds `category`, `hazard` and `proof`. Every requirement is covered by a task.
- `tasks`: `id`, `what`, `files`, `reqs` ("R1, R3"), `test`, `depends` (may be empty), `model`.
- `questions`: `n` (continuing the session's numbering), `text`, `recommendation`. A choice between ways adds `options` (`"a. ..."`, `"b. ..."`); the recommendation then starts with its letter ("b, because ...") and `weak` may name the letter you would least choose. Without options the page offers the recommendation itself and "I want to talk first".
- Mermaid colors, exact: `classDef new fill:#b7ebc4,stroke:#2e7d32,color:#111`, `classDef changed fill:#ffe7a3,stroke:#b8860b,color:#111`, `classDef reused fill:#e3e3e3,stroke:#888,color:#111`, `classDef removed fill:#f7b4b4,stroke:#b33,color:#111`. A class used must be defined. Section titles carry no letters.

Per block:

- **module_map:** a flowchart with every node inside a `subgraph` by layer; the page draws it as rows of lanes, callers above what they call. One statement per line: `subgraph Core["Core"]`, `end`, a node `A["<b>2</b> name"]:::changed` (`[("name")]` for a table), an arrow `A --> B`, `A -- "label" --> B`, `A -->|label| B` or dashed `A -.-> B`, never chained. Each new, changed or removed node starts with its number in bold; `changes` has one row per number: `n`, `kind`, `before` (not for a new one), `after`, `affected` (other callers and whether a test covers them). A reused node has no number and is drawn only when it calls a numbered node or is called by one. Code moved without a behavior change counts as changed.
- **rules:** a flowchart from the user's action, with no `subgraph`; the page draws it as a decision tree. Arrows may chain on one line (`Q1 -- no --> E1`) and an end may carry a color class. Diamonds `{"..."}` are questions, rectangles actions, rounded boxes `(["R3: exact text"])` what the person sees or, with no screen, the error code or result a caller gets. Every end starts with its requirement id, and every requirement is an end; a requirement box may lead on to more questions, and two ends may carry the same id. A requirement that forbids something or has no visible end says `"outside_rules": true`. Approving this diagram approves the requirements.
- **sequence:** `participant` lines left to right in call order, arrows `A->>B: text` and `B-->>A: text`, `Note over A,B: text` (in either case); the database transaction is `rect rgb(255,243,205)` to `end`, with a note; an outside call is never inside it.
- **states:** `stateDiagram-v2`, `direction LR`, arrows labeled only with short codes (`t1`), never a self loop or a long label. `transitions` has a row for every code (`code`, `from_to`, `cause`), plus rows with `kind` `forbidden` and `no_arrow`, which need no code; an existing arrow whose cause changes has `kind` `changed`. New states use `class <State> new`.
- **database:** `map_mermaid` with the touched tables and their direct neighbors, arrows labeled with the relation in words and its cardinality; `tables` (`name`, `status` `new` or `changed`, `columns` with `name` and `kind`: every `new`, `changed` or `removed` column, unchanged ones in one `same` row); `steps` in plain words; `production` as rows of `q` and `a`, answering at least: do existing rows change, does it lock and for how long, before or after the deploy, how to undo; `sql` as written.
- **concurrency:** `scenario` and both `cases` (each actor winning the lock). The shared store may be any (a database, browser storage, a file); `columns` may name the three columns. Each case: `title`, a sequence diagram with `autonumber` and, when one actor waits for the other, the waiting one inside `rect rgb(235,235,235)` with a "waits" note, `rows` (`n` matching the arrow numbers, `left`, `db`, `right`), and `result` saying who wins and what the other sees.
- **layout:** see below.
- **feature_parts:** parts in `subgraph`s by wave, in the forms of the module map; parts in one wave depend only on earlier waves and touch different files (`note` names any overlap). Arrow labels are the contracts between parts. Classes `done` (green), `doing` (yellow), `todo` (grey), with the colors above. The page is a snapshot of the approval.
- **path_to_production:** steps top to bottom in the order they must happen, same three classes; a step that waits on someone else is `doing`.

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
4. `check_plan_page.mjs <plan_dir>/plan.html` opens the page at 1500 px and at a 390 px phone and must exit 0, with `mermaid_errors=0` and the page no wider than the window at either size (`page wide:` names what sticks out; usually a long word or path with no space). It also reports, without failing: `wide:` (a diagram wider than its sheet: redraw it top to bottom or with shorter names), `fallback:` (a diagram the page could not read: rewrite it in the forms above, unless it is the path to production, which has no lanes) and `behind:` (an arrow of the map behind a card: reorder the nodes).
5. Send `chat_summary`, with the page path, and wait for the approval.

## Answers, approval and the plan check

- The developer answers in chat, usually by pasting what the page built: "approved" (every recommendation taken), or one line per question changed ("3: a", "4: yes, but only for admins"), and maybe a doubt. A doubt or a changed answer that changes the plan is a revision: edit the plan, render and send again. The agent never approves a plan.
- When the plan is approved, add to each question its `answer` (what the developer decided, in words: "b, lock on the copy"; for a recommendation taken, the recommendation) and add `approval`: `answer` (their message) and `at` (the date). Render again: the page now shows the answers and says it is approved. The render refuses an approved plan with a question unanswered.
- After the plan check, add `check`: `items` (one per item checked: `id` of a requirement, a task, `Q<n>`, `C<n>` or `L<n>`; `status` `done`, `partial`, `not_done`, `changed` or `not_in_diff`; `evidence`, needed unless done), `not_in_plan` (one string per hunk no item explains) and `summary` (the counts). Render again and give the developer the page with the report. What they accept as changed is said in `evidence`.

## Revisions

Edit only the fields the developer changed and render again. Retake screenshots only for states whose view changed: `--only <state,...>`.
