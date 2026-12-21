.. _publish-your-java-library-with-sphinx:

Generate Java API docs with Sphinx
==================================

``sphinx-java-autodoc`` turns Java source and Javadoc comments into searchable
API pages. Link to individual methods from your guides and publish both
together.

:doc:`Build your first site <getting-started>` ·
:doc:`Explore Commons Lang <showcase>`

From Java to Sphinx
-------------------

Sphinx turns the ``@return`` tag in :java:type:`demo.Mode` into a **Returns**
field. Edit the comment in Java and rebuild to update the page.

.. literalinclude:: ../examples/standalone/src/demo/Mode.java
   :language: java
   :start-at: /** Returns whether
   :end-at: public boolean isFast
   :dedent:

.. java:automethod:: demo.Mode#isFast()
   :no-index:

Build your own site
-------------------

1. :doc:`Generate a page for Mode <getting-started>` with Python 3.12+ and JDK 25, 26 or 27.
2. :doc:`Link to isFast() from a guide <guide>`.
3. :doc:`Add your library's dependencies <build-integration>` and :doc:`publish the site <publish>`.

You can target Java 17 or 21 with a newer JDK. See :doc:`compatibility` for
tested versions and :doc:`alternatives` to compare tools.

.. toctree::
   :caption: Get started
   :hidden:
   :maxdepth: 1

   getting-started
   guide

.. toctree::
   :caption: Build and publish
   :hidden:
   :maxdepth: 1

   build-integration
   publish

Further reading
---------------

.. toctree::
   :caption: Reference
   :maxdepth: 1

   Settings, directives and roles <usage>
   javadoc-support
   compatibility
   troubleshooting

.. toctree::
   :caption: Examples
   :maxdepth: 1

   showcase
   gallery/index
   alternatives

.. toctree::
   :caption: Project
   :maxdepth: 1

   design
   performance
