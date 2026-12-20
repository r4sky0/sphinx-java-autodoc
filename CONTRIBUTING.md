# Development

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and put
`java`, `javac` and `javadoc` from JDK 25 on `PATH` for the default development
setup. For extractor changes, also run the test suite with JDK 26 and 27.

```sh
uv sync --locked
uv run --locked pre-commit install
uv run --locked pre-commit run --all-files
uv run --locked pytest -q
uv run --locked --group showcase python showcase/build.py
uv run --locked sphinx-build -W --keep-going -n docs docs/_build/html
uv build
uv run --locked twine check --strict dist/*
```

To include the upload client's generated API page, use JDK 27 and add
`-t jdk27` to the Sphinx command. CI uses this option for the published site.

Build the showcase before the docs, because the docs link into it.
`showcase/build.py` fetches the pinned Apache Commons Lang commit, builds it in
Furo, Read the Docs, Alabaster and Lumina under `build/showcase/commons-lang/html/<theme>/`,
and fails when a warning category exceeds the baseline in
`showcase/commons-lang/showcase.json`. Record lower counts with `--update-baseline`;
an increase needs a deliberate baseline update in the same change.

The pre-commit hooks also run in CI. They cover Ruff, google-java-format for the
doclet, `javac -Xlint:all -Werror`, actionlint, zizmor, typos, RST checks and
`uv.lock` freshness. Commit messages need conventional prefixes (`feat:`, `fix:`,
`docs:`), and direct commits to `main` are rejected. Hooks with `--fix` rewrite
files; review and stage their changes.

Update dependencies with `uv lock --upgrade` and commit `uv.lock` together with
`pyproject.toml`. Dependabot opens weekly updates after a seven-day cooldown.

## Reviewing external contributions

Keep external changes on forks until reviewed. Before approving a workflow run,
check the latest diff for changes to workflows, local actions, dependencies,
build scripts and Sphinx configuration. Run unfamiliar code in an isolated
environment without credentials. Fork builds do not get Pages previews.

## Browser checks

```sh
uv sync --locked --extra test --group showcase
uv run --locked --extra test --group showcase playwright install chromium
for theme in alabaster classic furo sphinx_rtd_theme lumina; do
  output=$theme; [ "$theme" = alabaster ] && output=html
  uv run --locked --extra test --group showcase sphinx-build -W --keep-going -n \
    -D "html_theme=$theme" examples/standalone/docs "examples/standalone/docs/_build/$output"
done
uv run --locked --extra test --group showcase python tests/visual_check.py
```

The checks render `examples/standalone/docs` at desktop and mobile widths in each
theme, including the search page, and fail on page errors or when API pages are
wider than the theme's own layout (measured on `reference.rst`).

## Other checks

- `uv run --locked python tests/build_tools_check.py` runs the Maven and Gradle
  consumer builds. It needs both tools on `PATH`, or `--maven`/`--gradle` paths.
- `uv run --locked python tests/benchmark.py /prepared/source/root` times a real
  project; see `docs/performance.rst`.

The required `All checks` status covers all of the above except the benchmark.
Passing CI does not widen `docs/compatibility.rst`; update that page only when a
new environment has actually passed.

# Releases

[Release Please](https://github.com/googleapis/release-please) opens a release PR
from the conventional commits on `main`. The PR bumps the version in
`pyproject.toml`, `src/sphinx_java_autodoc/extractor.py` and `uv.lock`, and updates
`CHANGELOG.md`.

Use the squash commit title to choose the release. The largest change since
the last tag determines the version.

| Change | Version |
| --- | --- |
| Breaking change (`!` or a `BREAKING CHANGE` footer) | Major, or minor before 1.0 |
| `feat` | Minor |
| `fix`, `perf`, `revert`, `deps` | Patch |

Release notes group these changes by type. Routine docs, build, CI, chores,
refactoring, style and test commits stay out of the notes and do not trigger
a release on their own. Mark breaking changes explicitly even in these commits.

A `Release-As: 0.3.0` commit footer sets the version explicitly.

Review the version and changelog, then merge the release PR once `All checks`
passes. Release Please tags the merge commit and starts Release. It verifies
the tag, reruns CI and publishes the tested distributions to PyPI with
attestations and to GitHub automatically. No separate deployment approval
is required.

If publication fails, choose **Re-run failed jobs** on the original Release
run or use `gh run rerun RUN_ID --failed`. This reuses the successful build
while its artifact is available. Uploads skip files with matching SHA-256
hashes and stop on conflicting files. Investigate any mismatch before
releasing a corrected version.

PyPI accepts uploads through a
[trusted publisher](https://docs.pypi.org/trusted-publishers/adding-a-publisher/),
so no API token is stored:

| Field | Value |
| --- | --- |
| PyPI project name | `sphinx-java-autodoc` |
| GitHub owner | `r4sky0` |
| Repository | `sphinx-java-autodoc` |
| Workflow filename | `release.yml` |
| Environment | `pypi` |

GitHub Pages publishes the docs from each successful `main` build. Same-repository
PRs get a preview at `pr-preview/pr-<number>/` after CI passes.
