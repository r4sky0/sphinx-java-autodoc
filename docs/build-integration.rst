.. _add-dependencies-and-publish:

Build with Java dependencies
============================

If a Java file imports a class from another library, the compiler needs that
library on its classpath. Build your project first. The extension never invokes
Maven, Gradle or annotation processors and never downloads dependencies.

Choose where extraction runs
----------------------------

- **During the Sphinx build**, set ``java_sources`` and ``java_classpath``
  in ``docs/conf.py``. Choose this path if the machine running Sphinx has
  JDK 25, 26 or 27 and access to your sources.
- **Before Sphinx**, run ``sphinx-java-autodoc`` in the Java build.
  :ref:`Pass the XML to Sphinx <extract-before-sphinx>` if the documentation
  builder has no JDK.

Dependencies and generated sources
----------------------------------

For extraction during the Sphinx build, adapt these settings in
``docs/conf.py``. Keep only directories and files that exist in your project.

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

Rebuild Sphinx. If the compiler still reports missing symbols, check the
:doc:`path to the missing class <troubleshooting>`.

Maven
-----

To extract before Sphinx, use Maven's
`dependency plugin <https://maven.apache.org/plugins/maven-dependency-plugin/build-classpath-mojo.html>`_
to write the compile classpath. Run this in the module containing ``pom.xml``.

.. code-block:: shell

   mvn -DskipTests compile \
     org.apache.maven.plugins:maven-dependency-plugin:3.11.0:build-classpath \
     -Dmdep.includeScope=compile -Dmdep.outputFile=target/classpath.txt

Check ``target/classpath.txt`` for your JARs, then :ref:`extract the XML <extract-before-sphinx>`.

Gradle
------

For a Java project using Groovy, add this task to ``build.gradle``.

.. literalinclude:: ../examples/gradle/build.gradle
   :language: groovy
   :start-at: tasks.register('writeJavaAutodocClasspath')

Run ``gradle classes writeJavaAutodocClasspath`` in that project. Check
``build/java-autodoc-classpath.txt`` for your JARs.

.. _extract-before-sphinx:

Extract before Sphinx
---------------------

After creating a classpath file with Maven or Gradle, run the following
command from the directory containing ``src/main/java``. Use JDK 25, 26 or 27
on ``PATH`` or add ``--jdk /path/to/jdk-27``. This example targets Java 17.
Use ``target/classpath.txt`` for Maven or ``build/java-autodoc-classpath.txt``
for Gradle. Omit ``--classpath-file`` if you have no dependencies.

.. code-block:: console

   sphinx-java-autodoc src/main/java --release 17 --warnings-as-errors \
     --classpath-file target/classpath.txt --cache build/java-cache -o build/api.xml

If you document generated Java files, list their source directories after
``src/main/java``. Check that extraction succeeds before using ``build/api.xml``.
Failed compilation or strict checks leave the previous file intact.

In ``docs/conf.py``, replace ``java_sources`` with ``java_model``.
Keep your other extensions and settings.
Sphinx reads only the XML, so rerun extraction after source changes.

.. code-block:: python

   java_model = '../build/api.xml'
   java_generate = 'api'

Rebuild the site and open a type that uses the dependency. Check the
method signature and any inherited comments.

CLI paths resolve from the working directory. ``--classpath`` uses the platform
path separator. Repeat ``--sourcepath`` and ``--exclude-package`` as needed.
``--encoding`` matches ``java_encoding``.

.. dropdown:: Run the examples in the sphinx-java-autodoc repository

   From the repository root, run ``uv run --locked python tests/build_tools_check.py``
   to check both builds. See :doc:`compatibility` for tested versions.

.. _publish-the-site-from-ci:

Publish the site from CI
------------------------

Once your local build succeeds, :doc:`publish to GitHub Pages <publish>`
from a clean output directory.

Caching and parallel builds
---------------------------

Sphinx keeps the current model in ``<doctreedir>/java-cache``.
The CLI retains all entries in ``.java-autodoc-cache`` or ``--cache``.

Each build hashes source and dependency contents, options, the JDK and
extension version. Even with unchanged timestamps, a change triggers full
extraction and a reread of every Sphinx document.

Use ``sphinx-build -j auto`` for parallelism. Give separate Sphinx processes
their own generated-page directories.

.. _run-the-doclet-directly:

For the underlying JDK commands, see :ref:`direct-doclet`.
