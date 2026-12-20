Example: Apache Commons Lang
============================

Explore overloads, tables and JDK links in
:java:type:`StringUtils <org.apache.commons.lang3.StringUtils>`.
The Lumina showcase searches Commons Lang. Choose **Back to Java autodoc**
to return.

Browse in
`Lumina <showcase/commons-lang/lumina/index.html>`__,
`Furo <showcase/commons-lang/furo/index.html>`__,
`Read the Docs <showcase/commons-lang/rtd/index.html>`__ or
`Alabaster <showcase/commons-lang/alabaster/index.html>`__.

The showcase uses about 260 unmodified source files from
`Apache Commons Lang <https://commons.apache.org/proper/commons-lang/>`_
|showcase-version| (Apache License 2.0). This site is unaffiliated with
the Apache Software Foundation.

The showcase extends the :doc:`basic setup <getting-started>` with
``java_external_javadoc`` for JDK links and ``sphinx.ext.linkcode`` for
:ref:`GitHub links <source-links>` at the pinned commit. See the
:doc:`feature gallery <gallery/index>` for individual features.

Some overrides lack inherited text because the build has no JDK sources.
References to private members or missing libraries can appear as plain text,
and some HTML formatting is lost. Sphinx reports these issues as warnings.
With ``-W``, warnings fail your build. See :doc:`troubleshooting`.
