from importlib.metadata import version as distribution_version
import json
import os
from pathlib import Path

project = "Java autodoc"
repository = "https://github.com/r4sky0/sphinx-java-autodoc"
version = release = distribution_version("sphinx-java-autodoc")
extensions = [
    "sphinx_java_autodoc",
    "sphinx.ext.intersphinx",
    "sphinx.ext.linkcode",
    "sphinx_design",
]

# The feature gallery documents the fixture API that the tests and browser checks use.
java_sources = ["../examples/standalone/src"]
java_generate = "gallery/api"
jdk = 27 if tags.has("jdk27") else 25  # noqa: F821
if jdk == 27:
    java_sources.append("../examples/modern/src")


def linkcode_resolve(domain, info):
    # shortcut: links follow main, so a pull request preview may point at older lines;
    # pass the built commit in if previews need exact lines.
    if domain == "java" and info["line"]:
        fixture = "modern" if info["source"].startswith("upload/") else "standalone"
        return (
            f"{repository}/blob/main/"
            f"examples/{fixture}/src/{info['source']}#L{info['line']}"
        )
    return None


# The Java API shown here is the Commons Lang showcase, published next to these docs
# at showcase/commons-lang/<theme>/; guides link to the Lumina version. Its inventory
# comes from an explicit showcase build.
SHOWCASE_INVENTORY = (
    Path(__file__).parents[1] / "build/showcase/commons-lang/html/lumina/objects.inv"
)
if not SHOWCASE_INVENTORY.is_file():
    raise RuntimeError(
        f"Missing {SHOWCASE_INVENTORY}; build the showcase first with "
        "`uv run --locked --group showcase python showcase/build.py`."
    )
intersphinx_mapping = {
    "commons-lang": ("showcase/commons-lang/lumina/", str(SHOWCASE_INVENTORY)),
}
java_external_javadoc = {
    "java": f"https://docs.oracle.com/en/java/javase/{jdk}/docs/api/{{module}}/",
}
html_theme = os.environ.get("JAVA_AUTODOC_THEME", "lumina")
html_baseurl = "https://r4sky0.github.io/sphinx-java-autodoc/"
html_short_title = project
exclude_patterns = ["_build", "*.md"]
nitpicky = True
html_static_path = ["_static"]
html_css_files = ["reading.css"]
html_js_files = ["reading.js"]


def hide_generated_edit_link(app, pagename, templatename, context, doctree):
    if pagename.startswith(f"{java_generate}/"):
        context["theme_source_repository"] = ""


def setup(app):
    # Respect Sphinx's -D html_theme override for alternate builds.
    if app.config.html_theme == "lumina":
        app.config.html_theme_options = {
            "accent_color": "#2563eb",
            "logo_icon": "file-code",
            "show_version": True,
            "version_url": f"{repository}/releases",
            "code_style": "lumina",
            "code_wrap_toggle": True,
            "wide_layout": "toggle",
            "source_repository": repository,
            "social_links": [{"icon": "github", "url": repository}],
        }
        app.connect("html-page-context", hide_generated_edit_link)


# Use the version pinned by the showcase build.
showcase = json.loads(
    (Path(__file__).parents[1] / "showcase/commons-lang/showcase.json").read_text()
)
rst_epilog = "\n".join(
    [
        ".. |upload-client| replace:: "
        + (":java:type:`upload.UploadClient`" if jdk == 27 else "``UploadClient``"),
        f".. |showcase-version| replace:: {showcase['version']}",
    ]
)
