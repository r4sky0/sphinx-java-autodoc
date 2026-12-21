# sphinx-java-autodoc

[![CI](https://github.com/r4sky0/sphinx-java-autodoc/actions/workflows/ci.yml/badge.svg)](https://github.com/r4sky0/sphinx-java-autodoc/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/sphinx-java-autodoc)](https://pypi.org/project/sphinx-java-autodoc/)
[Documentation](https://r4sky0.github.io/sphinx-java-autodoc/)

Publish your Java library's guides and API reference in one searchable Sphinx
site. `sphinx-java-autodoc` reads your Java sources and Javadoc comments with the
JDK compiler APIs and renders them as native Sphinx content:

- Generated pages for classes, interfaces, enums, records, annotation types and
  nested types.
- Signatures, overloads, Javadoc links and inherited method documentation.
- Class excerpts in handwritten guides, and cross-project links through intersphinx.
- Content-based caching: pages refresh when sources change.

Extraction never runs application classes or annotation processors, and never
downloads Java dependencies. See the
[Apache Commons Lang example](https://r4sky0.github.io/sphinx-java-autodoc/showcase/commons-lang/lumina/)
for the output.

## Requirements

Use Python 3.12+ and Sphinx 8.2.x, 9.0.x or 9.1.x. Run extraction with
**JDK 25, 26 or 27** from any vendor. Set `java_release` to your library's
target release, such as Java 17 or 21. See
[compatibility and limits](https://r4sky0.github.io/sphinx-java-autodoc/compatibility.html).

## Quick start

For a new site, follow the [first-build tutorial](https://r4sky0.github.io/sphinx-java-autodoc/getting-started.html).
If your Sphinx site already uses uv, run this beside `pyproject.toml`.

```sh
uv add sphinx-java-autodoc
```

Add the extension to your existing `extensions` list in `docs/conf.py`.
This example targets Java 17 and links JDK types to the Java 17 reference.

```python
extensions.append("sphinx_java_autodoc")
java_sources = ["../src/main/java"]
java_release = "17"
java_generate = "api"
java_visibility = "public"
java_external_javadoc = {
    "java": "https://docs.oracle.com/en/java/javase/17/docs/api/{module}/",
}
```

Add `api/index` to the toctree in `docs/index.rst`, then build:

```sh
uv run sphinx-build -W --keep-going -n docs docs/_build/html
```

Open `docs/_build/html/index.html` and follow **Java API** to a type.
See [writing guides](https://r4sky0.github.io/sphinx-java-autodoc/guide.html),
[dependencies](https://r4sky0.github.io/sphinx-java-autodoc/build-integration.html),
[publishing](https://r4sky0.github.io/sphinx-java-autodoc/publish.html) and the
[configuration reference](https://r4sky0.github.io/sphinx-java-autodoc/usage.html).

## Development

See [CONTRIBUTING.md](CONTRIBUTING.md). [MIT licensed](LICENSE).
