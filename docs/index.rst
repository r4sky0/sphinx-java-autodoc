Publish your Java library with Sphinx
=====================================

``sphinx-java-autodoc`` generates an API reference from Java source and Javadoc.
Publish it alongside your guides in one searchable Sphinx site.

From Java to Sphinx
-------------------

See how the ``@return`` tag in :java:type:`demo.Mode` becomes a Returns field.

.. literalinclude:: ../examples/standalone/src/demo/Mode.java
   :language: java
   :start-at: /** Returns whether
   :end-at: public boolean isFast
   :dedent:

.. java:automethod:: demo.Mode#isFast()
   :no-index:

Explore the :doc:`feature gallery <gallery/index>`, :doc:`compare tools
<alternatives>` or browse the :doc:`Apache Commons Lang showcase <showcase>`.

Build your own site
-------------------

1. :doc:`getting-started` from your sources.
2. :doc:`guide` that links into the reference.
3. :doc:`build-integration` from CI.

Use JDK 25, 26 or 27 for extraction, even for Java 17 or 21 targets.
The extractor never downloads dependencies or runs application code or
annotation processors. See :doc:`compatibility`.

.. toctree::
   :caption: Evaluate
   :hidden:
   :maxdepth: 1

   showcase
   gallery/index
   alternatives

.. toctree::
   :caption: Adopt
   :hidden:
   :maxdepth: 1

   getting-started
   guide
   build-integration

Further reading
---------------

.. toctree::
   :caption: Reference
   :maxdepth: 1

   usage
   javadoc-support
   compatibility
   troubleshooting

.. toctree::
   :caption: Project
   :maxdepth: 1

   performance
   design
