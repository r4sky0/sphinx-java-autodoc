Add dependencies and publish
============================

Prepare the compiler's inputs before extraction. The extension never invokes
Maven, Gradle or annotation processors and never downloads dependencies.

Choose where extraction runs
----------------------------

- **During the Sphinx build**, set ``java_sources`` and ``java_classpath``
  in ``conf.py``. The builder needs JDK 25, 26 or 27.
- **Before Sphinx**, run ``sphinx-java-autodoc`` in the Java build.
  Pass the XML via ``java_model`` to run Sphinx without a JDK.

Dependencies and generated sources
----------------------------------

.. code-block:: python

   java_sources = [
       "../core/src/main/java",
       "../client/src/main/java",
       "../client/target/generated-sources/annotations",
   ]
   java_classpath = ["../lib/dependency.jar", "../other-module/target/classes"]
   java_sourcepath = ["../dependency-sources"]
   java_generate = "api"

- Combine non-modular source roots in ``java_sources``. Exclude tests unless
  they form part of your API. The extractor rejects ``module-info.java``.
- List JARs and class directories explicitly in ``java_classpath``.
  Wildcards don't expand. Compiler errors identify missing symbols.
- Add dependency sources to ``java_sourcepath`` to inherit Javadoc without
  generating pages. Changes to these sources invalidate the cache.
- Generate sources first. The extractor skips Lombok-like AST transformations.

Extract before Sphinx
---------------------

Run from the project root with a supported JDK on ``PATH`` or add
``--jdk /path/to/jdk-27``. This example targets Java 17.

.. code-block:: console

   sphinx-java-autodoc src/main/java --release 17 --warnings-as-errors \
     --classpath-file build/classpath.txt --cache build/java-cache -o build/api.xml

In ``docs/conf.py``, replace ``java_sources`` with ``java_model``.
Rerun extraction after source changes. Sphinx reads only the XML, and failed
compilation or strict checks leave the previous file intact.

.. code-block:: python

   extensions = ['sphinx_java_autodoc']
   java_model = '../build/api.xml'
   java_generate = 'api'

CLI paths resolve from the working directory. ``--classpath`` uses the platform
path separator. Repeat ``--sourcepath`` and ``--exclude-package`` as needed.
``--encoding`` matches ``java_encoding``.

Maven
-----

Use Maven's
`dependency plugin <https://maven.apache.org/plugins/maven-dependency-plugin/build-classpath-mojo.html>`_
to write the compile classpath. Run this example from the repository root.

.. code-block:: console

   mvn -f examples/maven/pom.xml -DskipTests compile \
     org.apache.maven.plugins:maven-dependency-plugin:3.11.0:build-classpath \
     -Dmdep.includeScope=compile -Dmdep.outputFile=target/classpath.txt
   sphinx-java-autodoc examples/standalone/src examples/build-consumer/src \
     examples/maven/target/generated-sources/java-autodoc \
     --classpath-file examples/maven/target/classpath.txt \
     -o build/maven-api.xml --cache build/java-cache --warnings-as-errors

For your project, use ``src/main/java`` and your generated-source directories.

Gradle
------

Write ``sourceSets.main.compileClasspath.asPath`` to a UTF-8 file.
See ``writeJavaAutodocClasspath`` in ``examples/gradle/build.gradle``.

.. code-block:: console

   gradle -p examples/gradle classes writeJavaAutodocClasspath
   sphinx-java-autodoc examples/standalone/src examples/build-consumer/src \
     examples/gradle/build/generated/sources/java-autodoc \
     --classpath-file examples/gradle/build/java-autodoc-classpath.txt \
     -o build/gradle-api.xml --cache build/java-cache --warnings-as-errors

Run ``uv run --locked python tests/build_tools_check.py`` to check both
fixtures. See :doc:`compatibility` for tested versions.

Publish the site from CI
------------------------

Set **Pages → Source** to **GitHub Actions**. Save this workflow as
``.github/workflows/docs.yml`` to publish on pushes to ``main``.

.. code-block:: yaml

   name: Documentation
   on:
     push:
       branches: [main]

   permissions:
     contents: read

   jobs:
     build:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v7
           with:
             persist-credentials: false
         - uses: actions/setup-java@v6
           with:
             distribution: temurin
             java-version: "25"
         - uses: actions/setup-python@v7
           with:
             python-version: "3.12"
         - run: python -m pip install sphinx-java-autodoc
         # Prepare java_classpath inputs and generated sources here.
         - run: sphinx-build -W --keep-going -n docs docs/_build/html
         - uses: actions/upload-pages-artifact@v5
           with:
             path: docs/_build/html

     deploy:
       needs: build
       runs-on: ubuntu-latest
       permissions:
         pages: write
         id-token: write
       environment:
         name: github-pages
         url: ${{ steps.deployment.outputs.page_url }}
       steps:
         - id: deployment
           uses: actions/deploy-pages@v5

Clean builds prevent stale pages. This workflow passed ``actionlint``
but hasn't run in another repository.

Caching and parallel builds
---------------------------

Sphinx keeps the current model in ``<doctreedir>/java-cache``.
The CLI retains all entries in ``.java-autodoc-cache`` or ``--cache``.

Each build hashes source and dependency contents, options, the JDK and
extension version. Even with unchanged timestamps, a change triggers full
extraction and a reread of every Sphinx document.

Use ``sphinx-build -j`` for parallelism. Give separate Sphinx processes
their own generated-page directories.

Run the doclet directly
-----------------------

Running the doclet directly bypasses Python's cache and safeguards.
``--sphinx-exclude`` accepts comma-separated package names.

.. code-block:: console

   python -c "from sphinx_java_autodoc.extractor import DOCLET; print(DOCLET)"
   javac -proc:none -encoding UTF-8 -d build/doclet /printed/path/SphinxDoclet.java
   javadoc -quiet -encoding UTF-8 -protected \
     -doclet sphinxjava.SphinxDoclet -docletpath build/doclet \
     --sphinx-output build/api.xml -sourcepath src/main/java \
     -classpath lib/dependency.jar com.example
