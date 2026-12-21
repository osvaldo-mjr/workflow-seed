# Building the component catalog

A catalog is a place in the project where every shared component can be seen and tried outside the product, at each size and theme, with sample data. The developer opens it to choose a component. The agent reads its entries before a plan and takes its screenshots from it. It never runs in production.

Build it only when `reuse.md` says no catalog of the components kind exists, and only after the developer approved it. When the project already has one (a component workshop, a showcase route), use that one: add what is missing to it, in its own way. When it has one of the screens kind (a bench of whole screens), add a components page to it, in its own way. A page for one feature is not a catalog to extend: copy its shape.

## Rules

1. **Local first.** Write it inside the developer's working copy and hide every file you add from version control with the local exclude file (`.git/info/exclude`), which changes no file of the repository. Change no existing file. When a file of the repository must change for the catalog to run or to look right (a route list or access rule that must name it, a registry, a stylesheet that must name its folder), stop and show the developer the ways out with the cost of each, and let them choose. The usual ones: put the catalog under something already listed (an odd address, and that entry's access rule); make the one edit and keep it out of every commit (it shows in `git status` on every branch); or propose the catalog to the team now, on a branch. Never choose alone, and never hide an edit of a tracked file. Hiding files from version control can also change how they are built (a style tool that skips ignored files): check the first entry in a browser before writing the rest.
2. **In the project's own way.** The same framework, router, styling and file layout as the product. A project with two component sets and two stylesheets gets one section per set, each loading its own stylesheet, and full page links between them. Copy the shape of the nearest development only page when one exists. Add no dependency.
3. **The real components.** Entries import the components and never copy them. Sample data is visibly fake, and none of it comes from a real record.
4. **Development only.** It answers "not found" outside development, by the same mechanism the project already uses for a development only page; with none, by a check of the environment at the top of the page. Say in the report how you proved it.
5. **One entry per component**, in one folder, one file each, registered in one list the agent can read: the component's inventory id, its name, its path, and its states. An entry is one inventory row, so a file that exports several components is one entry that shows each. The address uses the id. A state is one render: each variant, each size (each axis alone, not every combination), disabled, invalid, empty, loading, long text, and closed and open for an overlay. An open overlay covers the page, so it renders only when asked for by address.
6. **Addressable.** One entry, and one state of one entry, can be opened alone by address, so a screenshot takes exactly that. An unknown entry or state answers "not found".
7. **Sizes and themes.** A way to see the page at each screen size the project named (in a frame of that exact size, since components answer to the viewport) and in each theme, without changing the theme the developer chose for the product: set the theme on the catalog's own document, never through the product's stored preference, and put back what was there when the page is left.
8. **A styles page**: the colors, the type scale, the spacing, the radius and the breakpoints, read from the tokens, not typed again. Where the project defines none for a kind, read the framework's own defaults and say so on the page.
9. **A list of what is missing**: the page, or a test, compares the registry with a listing of the shared folders and kits and names every component with no entry, with a short list of the files in those folders that are not components. Start with the "First cut" of `reuse.md` and leave the rest on that list. While the catalog is local, a test checks only that the registry is sound (each entry's file exists, ids are unique); "nothing missing" becomes a failing check when the team accepts the catalog.
10. **It passes the project's own checks** (types, lint, tests, the build) on the developer's machine, since they run on the working copy. A check that fails only because the catalog exists (a test that wants every route declared) is reported with the smallest way round it, not silenced.

## Keeping it true while it is local

The catalog renders the real components, so a change inside one shows by itself. Three things do not, and other people cause them while the catalog is still only on one machine: a new shared component (no entry), one removed or renamed (its entry breaks), and a new variant or state (not shown). After every update from the base branch, follow "After the base branch comes in" in the reuse study: the diff of the shared folders, then the missing list, then the type check of the entries. Once the team accepts the catalog, the missing list becomes a check that runs for everybody and this step is no longer one person's.

## When it is done

- It was opened in a browser: a screenshot of one entry at each screen size, and one of the styles page, are shown to the developer. A catalog nobody opened is not done, whatever the code looks like. `git status` shows no new file.
- A short note inside the catalog says how to open it and how its addresses are built.
- `reuse.md` has the catalog under **Catalog** and "yes" in `In catalog` for each entry.
- The plan page config names it as the showcase, when the project uses plan pages.
- A text for the team is drafted (see below) and given to the developer. Sending it is the developer's.

## The text for the team

Problem first, in the developer's own voice, short:

- what happened without it: the duplicates the inventory found, by name and count. A fact you do not have (an incident, a date) is left as a marked gap for the developer to fill or cut, never written as if it happened;
- what the catalog is: a development only page with the real components, their states, sizes and themes; nothing reaches production;
- what enters the repository if accepted, in its final place and not the local one (the folder, the count of files, one line in the route list if any) and what it costs to keep (one entry when a shared component is added, and the check that names a missing one);
- what it gives: reuse checked before code, a screen seen at phone size before it is built, screenshots for plans and reviews;
- the ask: a look at the local page or a branch, and yes or no by a date.
