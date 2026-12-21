How it works
============

When two methods share a name, the JDK compiler can tell which overload a
Javadoc link refers to. A doclet, a plugin for the JDK's ``javadoc`` tool,
records that target alongside its display text in an XML file.

Sphinx can run the doclet or :ref:`read the XML <extract-before-sphinx>` from
a Java build. The extension turns declarations into searchable Sphinx
objects and comments into paragraphs, lists and links. Source comments
never run as reStructuredText or raw HTML.

Extraction never loads application classes or runs annotation processors.
Changes to sources, dependencies, options, the extension version or the JDK invalidate the
:doc:`extraction cache <build-integration>`.

.. _direct-doclet:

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
