Performance
===========

Building HTML took most of the time for Commons Lang 3.21.0.
Each row reports one run on 2026-10-12.

.. list-table:: Seconds per run
   :header-rows: 1
   :widths: 40 25 35

   * - Run
     - Extraction or cache lookup
     - Sphinx HTML build
   * - Empty caches
     - 3.483
     - 26.129
   * - Unchanged sources
     - 0.450
     - 2.898
   * - One package comment changed
     - 3.659
     - 28.892

One comment change triggers full extraction and rebuilds every page using
the model, even with unchanged timestamps. Peak memory reached 388 MiB for
Python and 702 MiB for the largest child process.

Extraction recorded 106 diagnostics. The full build emitted 3,022 warning
lines. See :doc:`javadoc-support` for the supported syntax.

Reproduce
---------

The Apache Commons Lang 3.21.0
`source JAR from Maven Central <https://repo.maven.apache.org/maven2/org/apache/commons/commons-lang3/3.21.0/commons-lang3-3.21.0-sources.jar>`_
(SHA-256 ``e0467ff7412bbedf5f120e78de484cddc0afcf995b8ef3e7cd132ef4bd101d01``)
contained 264 Java files, 287 types and 4,337 members. The XML model was
11 MB. The benchmark ran on macOS 26.4.1 arm64 with Temurin 25.0.3,
Python 3.12.13 and Sphinx 9.1.0.

Unpack the source JAR, then run::

   uv run --locked python tests/benchmark.py /path/to/commons-lang-sources/org

The benchmark copies sources to a temporary directory and prints timings
as JSON. Pass ``--classpath`` for dependencies. Windows omits memory figures.
