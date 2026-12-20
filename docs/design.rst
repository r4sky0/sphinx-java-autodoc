How it works
============

The JDK doclet writes declarations, overloads and Javadoc links to versioned
XML. Sphinx can run the doclet or read an existing model. The extension
creates native Sphinx objects, references and inventory entries without
parsing comments as reStructuredText or emitting raw HTML.

Extraction never loads application classes or runs annotation processors.
Changes to sources, dependencies, options, the extension version or the JDK invalidate the
:doc:`extraction cache <build-integration>`.

Design records
--------------

* `Architecture decision and alternatives considered
  <https://github.com/r4sky0/sphinx-java-autodoc/blob/main/docs/adr/0001-jdk-doclet-xml-sphinx-domain.md>`_
* `XML model schema
  <https://github.com/r4sky0/sphinx-java-autodoc/blob/main/docs/schema.md>`_

Contribute
----------

The `contributor guide
<https://github.com/r4sky0/sphinx-java-autodoc/blob/main/CONTRIBUTING.md>`_ covers
local setup, checks, browser validation and releases.
