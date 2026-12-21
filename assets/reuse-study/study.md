# Reuse study

You study an existing project and write what it already has to build an interface with: its shared components, its styles, and the shared helpers behind them. The result is an inventory every plan starts from, so a task reuses or adapts what exists before it creates anything. You write only what you can source. You do not judge the code, and you do not choose between two pieces that do the same job.

## Limits

- Read only. No write inside the project, no network, no database, no app start, no build, no test run. One git command is allowed: `git --no-optional-locks status --porcelain`.
- Do not open env files, credential files, or fixtures and dumps that may hold real customer data. The data limits the developer gave apply to every source below.
- Write only inside the folder you were given.

## Steps, in this order

1. **Is there a catalog already?** A place where the components can be seen outside the product: a component workshop (its config folder, `*.stories.*` files), a development only route or page that renders components with sample data, a bench or gallery app, a design system package or site, a style guide doc. Search the dependency list, the scripts, the routes and the docs. Write what you found, where, how it is started, what it shows, and whether anything forces a new component to be added to it (a test, a type check). Say which kind it is: **components** (each component alone, in its states), **screens** (whole screens in states, where a component is seen only inside one), or **partial** (a page for one feature or a few components). A count of entries or scenes may be an estimate from reading the lists, said as one. Finding none is a result too: say what you searched. Agent rule files and skill files count as docs.
2. **Find where shared components live.** The folders the project treats as shared (a `ui`, `components`, `shared`, `widgets` or design system folder), told apart from components that belong to one screen. When the project has more than one interface (a web client and a television app), or one app with two component sets and two stylesheets, do each in turn as its own table and say which a row is about. Then find the **kits**: a folder of pieces shared by the screens of one feature (a game's own controls, a wizard's steps), which is neither shared by all nor owned by one screen. A component outside any shared folder that two or more screens import is shared too.
3. **List the shared components**, one row per file (see Output), naming every component the file exports. Make the list from a listing of the folders, not from memory, and say the count: "48 files listed, 46 rows, 2 are helpers". A file in a shared folder that is not a component (a hook, a pure helper, a stylesheet) goes to Helpers or Styles, and a shared piece that is not a component (a class name builder for the button) still gets a row. For each: open the file and read its props, its variants and sizes (a variant map, a union type, an enum), and the states it handles (disabled, loading, invalid, empty, open). Count the files that use it with a search for its import (or for its name, where an import names a file and not a symbol), tests and catalog entries not counted. Say when a re-export file hides users from the count. When there are too many to open, read the exports, the props and the variant map by search and mark the row "read by search".
4. **Find duplicates**: two shared components, or a shared one and a screen's own, that do the same job (two dialogs, two currency formatters, a second button with its own styles). Look for the same name in two folders, the same underlying library primitive wrapped twice, and screen folders that define their own button, input, modal, table, badge or spinner. Each is a conflict row with a question; pairs that hang on one decision (the same fourteen names in two sets) share one row group and one question. A pair the code itself says is deliberate is listed as "deliberate, per `path:line`" with no question.
5. **Styles**: where colors, type, spacing, radius, shadows and breakpoints are defined (a theme file, CSS variables, a tokens file), the themes that exist and how one is switched, and how wide the use of raw values is against the tokens (counts from searches, each said with what was searched; leave out areas the project's own rules exempt, and say so). A kind with no token of the project's own (the framework's defaults) is written as that.
6. **Shared helpers behind the interface**, briefly: hooks, formatters (money, dates, names), validators and form helpers that more than one file uses or that live in a shared folder. One row each, at most about 20 per interface, chosen by how many places use them. A helper written again inside several pages (the same date format defined four times) is a duplicate.
7. **Screens that repeat a shape**: when several screens are built the same way by hand (a list page with filters, a form in steps, a detail page with tabs), name the shape and the screens. At most about 5.

## Marks

- 🟢 read, with `path:line` or the path of a file read. A count is 🟢 when it comes from a search you ran and the row says so.
- 🟡 inferred, saying from what: a component listed and not opened ("listed, not opened"), one read by search and not opened whole ("read by search"), a use counted by a name other things share.
- 🔴 unknown: only a person knows (which of two is the standard, whether a folder is still in use). Every 🔴 becomes a question.
- ⚠ conflict: two pieces for one job, or a doc that names a standard the code does not follow. It gets a question. Do not choose.

## Output files

`reuse.md`, at most 250 lines, not counting "Not studied". A legend for repeated paths is allowed on its first lines.

- header: the commit studied (read `.git/HEAD` and the ref file it names; with no git, say so), whether the working tree had uncommitted changes, the date;
- **Catalog**: what step 1 found and its kind, or "none found" with what was searched;
- **Components**, a table per interface: `Id` (`U1`, `U2`..., unique, never reused), `Component`, `Path`, `Variants and states` (the names as the code spells them), `Used in` (a count of files), `In catalog` ("yes" when it has an entry of its own, "in a screen" when it is only seen inside a screen the catalog shows, "no", or "no catalog"), `Mark`. Every shared component file gets a row. With more than about 80 in one interface, give full rows to the 80 most used and list the rest by name and path under "Not studied";
- **Kits**, a table per kit: the feature, the folder, and one row per file with its exports and how many screens of the feature use it. Ids continue the `U` numbers. A kit with more than about 25 files gets rows for the most used and the rest by name;
- **Duplicates**: conflict rows with ids of their own (`D1`, `D2`...): the pieces by `U` or `H` id where they have one, with their paths and use counts, what differs between them, mark ⚠, the `Q` id. Shared files that nothing imports are listed here in one row, marked 🔴, with one question;
- **Styles**: one row per kind (colors, type, spacing, radius and shadows, breakpoints, themes, shared stylesheets): where it is defined, how it is used, mark, source;
- **Helpers**: `Id` (`H1`...), what it does, path, used in, mark;
- **Repeated shapes**: the shape, the screens, what they share today;
- **First cut for a catalog**: when step 1 found none, or one that covers only part, the components to show first: the most used, plus each side of every duplicate, with the states worth showing for each. At most about 25 lines; a line may hold a pair. A catalog of the screens kind is "covers only part": the first cut is the shared components nobody can see alone;
- **Not studied**: what you only listed or skipped, with how far you went. Never empty unless you read everything.

`questions.md` (when the file exists, append with the next free `Q` ids and do not touch what is there; when it does not, create it with the title `# Questions`): under a heading `## Reuse`. Every ⚠ and 🔴 has one, and one question may serve several rows. Each: the question in one line, why it matters, what you found (with source), who probably knows (a role). Ask which of two duplicates is the standard, whether a folder is still the place for new components, and whether a catalog may be added. Do not ask what the code answers.

## Updating later

- A task that adds, changes or removes a shared component updates its row in the same task (and its catalog entry, when there is a catalog).
- **After the base branch comes in** (a merge, a pull, a rebase), list what changed in the shared folders between the old and the new base (`git diff --name-status <old>..<new> -- <shared folders>`). Nothing listed: nothing to do. Otherwise, for each file: added by somebody else, it gets a row and goes on the catalog's missing list; removed or renamed, its row is struck or moved and its catalog entry is fixed before it breaks the page; changed, open it and compare its variants and states with its row and its entry. A change inside a component needs nothing: the catalog renders the real one.
- Before a row is used in a plan, open its file again: a variant list that no longer matches is fixed in the file first.
- An answer arrives: the `D` row becomes "standard: `U7`, said by <role>, <date>" and the question is closed.
- When a catalog exists and lists its entries in one place, the `In catalog` column is checked against that list, not by hand.
- Ids are never reused. A component removed is struck with the date, not deleted.

## Report

End with a short report: line count of each file, rows per section, how many components listed against how many given a full row, duplicates, questions, what you did not study, and anything in this file that was unclear or made you guess.
