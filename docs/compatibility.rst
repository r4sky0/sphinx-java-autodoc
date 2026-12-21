Compatibility and limits
========================

Extraction requires **JDK 25, 26 or 27**. The extractor checks the major
version only. Any vendor or patch release qualifies.

The target can be older. With JDK 27 on ``PATH``, ``java_release = "17"``
checks Java 17 syntax and APIs while JDK 27 runs extraction.
:ref:`Extract before Sphinx <extract-before-sphinx>` to run Sphinx without a JDK.

Requirements and tested versions
--------------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 30 45

   * - Component
     - Requirement
     - Tested
   * - Extraction JDK
     - JDK 25, 26 or 27 from any vendor
     - Eclipse Temurin 25.0.3, 26.0.2.1 and 27.0.1.1
   * - Source/API release
     - A release the extraction JDK accepts via ``--release``
     - 17, 21 and 25 on all three JDKs. The standalone example also passed
       with release 26 on JDK 26 and release 27 on JDK 27.
   * - Python
     - 3.12+
     - 3.12, 3.13 and 3.14
   * - Sphinx
     - 8.2.x, 9.0.x and 9.1.x
     - 9.1.0 and 9.1.1 with Docutils 0.22.4. The test suite also passed
       on 8.2.3 and on 9.0.4 with Docutils 0.22.4.
   * - Operating system
     - Platform-neutral
     - Linux, macOS and Windows in GitHub Actions
   * - HTML themes
     - Native Sphinx nodes
     - Alabaster 1.0.0, Sphinx Classic, Furo 2025.12.19, Read the Docs 3.1.0 and
       Lumina 2.9.11 and 2.25.0 in Chromium at desktop (1440px) and mobile
       (390px) widths.
       Classic keeps a minimum width on mobile; Read the Docs overflows on phones
       for native Sphinx objects too, and Java pages stay within that.
   * - Other builders
     - Native Sphinx nodes
     - Text builder
   * - Parallel builds
     - Sphinx ``-j``
     - ``-j 2``, with an inventory identical to ``-j 1``

Not tested
----------

* Other JDK distributions and patch releases.
* Other Sphinx releases, Firefox, WebKit, PDF/LaTeX and EPUB.
* Large multi-module projects. :doc:`performance` covers one library.
* Remote site availability for ``java_external_javadoc`` links.

Known limits
------------

* Use traditional Javadoc and plain inline ``{@snippet}`` bodies.
  Markdown (``///``), unsupported tags and external or hybrid snippets,
  regions, IDs and markup trigger warnings. The :doc:`HTML subset <javadoc-support>`
  excludes images, presentational attributes, ``<th>`` styling outside
  headers and local assets. Headings become rubrics outside the page outline.
* Each type lists declared members only. Inherited methods stay on the
  ancestor's page unless overridden. Generated record and enum methods
  lack the standard doclet's generated descriptions.
* ``java:auto*`` directives require extracted declarations. There are no
  manual declaration directives.
* External links require Javadoc 9+ URLs. Javadoc 8 anchors are unsupported.
  Without compiler metadata, roles cannot verify external symbols.
* Multiple non-modular roots work. The extractor rejects ``module-info.java``
  and skips annotation processors and Lombok-like transformations.
* Every input change triggers full extraction. Cache hits still hash all
  dependencies. Sphinx keeps one model. The CLI never evicts cache entries.
* Publish from a clean directory to avoid stale HTML. Only one Sphinx
  process may own a generated-page directory, including its ``-j`` workers.

Evidence
--------

The `CI workflow <https://github.com/r4sky0/sphinx-java-autodoc/actions/workflows/ci.yml>`_
covers the OS and Python matrix, installed-wheel integration tests with
the JDK and Sphinx, strict builds and Chromium in five themes. Tests compare
anchors with standard Javadoc, check identical XML across checkout paths
and verify that static initializers and annotation processors never run.

Both consumer examples passed strict extraction and a parallel Sphinx build
with an empty ``PATH`` on macOS arm64 using Gradle 9.1.0, Temurin 25.0.3
and Python 3.12.13.

* 2026-12-20 with Commons Lang 3.22.0, Maven 3.9.14, Sphinx 9.1.1 and macOS 27.2.
* 2026-10-11 with Maven 3.10.0, Sphinx 9.1.0 and macOS 26.4.1.
