---
name: technical-writing
description: Write, revise, or review user documentation for sphinx-java-autodoc, including the README, Sphinx guides, configuration and CLI references, troubleshooting pages, and Javadoc examples. Use for documentation changes and reviews, including those accompanying code changes.
---

# Write documentation for sphinx-java-autodoc

Start with the question a reader brought to the page. A Java maintainer
publishing a library may know Javadoc well and still need to know where
Sphinx looks for `conf.py`. Give them enough context to act.

## Choose the page and its purpose

Read the existing page and a nearby example. Follow their language, voice,
markup and navigation. Extend the page that already answers the question.
Keep a requested edit local unless it leaves another page misleading.

Use the reader's goal to choose a Diátaxis approach. These are writing
choices, not a requirement to reorganize the site.

- **Tutorial.** Get a first-time user to one visible result. Pick one
  working path, supply the starting files and show how to recognize success.
  Save alternatives until the first build works. See `docs/getting-started.rst`.
- **How-to.** Name the task in the heading. Start from the reader's current
  setup, show the smallest change and give a way to check it. Put a choice
  where it affects the next step. See `docs/guide.rst`.
- **Reference.** Make each entry useful on its own. Give the exact spelling,
  accepted values, default, effect and relevant constraints. For paths,
  identify the base directory. See `docs/usage.rst`.
- **Explanation.** Answer a specific “why” question. Show the consequence
  of a design choice through an example. Link to the procedure for readers
  ready to act. See `docs/design.rst`.

For troubleshooting, use the symptom or diagnostic as the heading. Give
the quickest distinguishing check, the fix and a way to confirm recovery.
See `docs/troubleshooting.rst`.

## Make the first example usable

- State prerequisites before the first command that needs them. Identify
  the working directory and the file to edit. Explain which values to replace.
- Prefer a small example from `examples/` that a reader can run. Keep names,
  paths and package declarations consistent across steps. Mark partial snippets.
- Show a meaningful result near the action. For a documentation build,
  name a page to open and a declaration or link to find there.
- Put warnings before the action that carries the risk. Explain what the
  reader could lose and how to avoid it.
- Keep optional setup and uncommon cases out of the main sequence. Link
  to the relevant section using words that describe the destination.

## Write for someone scanning the page

Use sentence case and concrete headings. Address the reader directly.
Start steps with verbs. Name the actor when the distinction matters,
especially when Java, the extension and Sphinx do different things.

Use familiar words around precise technical terms. Keep one name for each
concept. Preserve the spelling of identifiers, flags and diagnostic text.
Replace claims about ease or speed with what the reader can observe.

For example, “Configure the classpath appropriately” leaves the reader
guessing. Give them the action and the path rule instead.

> Add the missing JAR or class directory to `java_classpath` in `conf.py`.
> Resolve relative paths from the directory containing `conf.py`.

## Keep Sphinx and Javadoc in sync

- Keep API contracts in Javadoc. Use guides to show when and how to call
  the API. Link to parameter, return and exception details.
- Edit source files. Leave generated API pages and build output alone.
  Prefer `literalinclude` for excerpts maintained in a source fixture.
- Use Sphinx roles for internal links. Give overloaded methods readable
  labels and fully qualified targets with erased parameter types. For example,

  ```rst
  :java:method:`abbreviate(String, int) <org.apache.commons.lang3.StringUtils#abbreviate(java.lang.String,int)>`
  ```

- Preserve labels and anchors when moving text. Add new pages to the
  appropriate toctree and check incoming links. Keep directive options
  and nested content indented correctly.

## Verify the result

Check behavior against the implementation and tests. Verify defaults in
`src/sphinx_java_autodoc/__init__.py` and CLI options in
`src/sphinx_java_autodoc/__main__.py`. Use `docs/compatibility.rst` for
tested versions. A configured CI job alone cannot establish support.

Run changed examples from the documented starting point when safe.
Compare the actual output with the promised result. For Sphinx changes,
follow the repository's build prerequisites and run from the project root.

```sh
uv run --locked sphinx-build -W --keep-going -n docs docs/_build/html
```

Check the affected page and follow its links. Report any unverified steps
or conflicting evidence. In a review, lead with where the reader gets
stuck, why it matters and the smallest correction.

## Sources

Writing guidance adapted from [Cursor pstack](https://github.com/cursor/plugins/tree/main/pstack/skills/technical-writing),
[Riekelt’s technical writer](https://github.com/riekelt/technical-writer),
[Canonical Crayon](https://github.com/canonical/crayon) and
[Diátaxis](https://diataxis.fr/). This skill runs independently of them.
