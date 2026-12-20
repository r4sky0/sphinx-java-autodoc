Feature gallery
===============

Compare Java source with the documentation Sphinx generates. Start with
:ref:`Transformer.convert <gallery-convert>` to see how two ``@throws``
tags describe the same exception.

.. toctree::
   :maxdepth: 1

   comments
   declarations
   inheritance
   directives
   links
   modern-java
   warnings
   Generated API pages <api/index>

How the examples work
---------------------

Most examples use the standalone test sources. :doc:`modern-java` uses a
separate upload client. These settings select the standalone sources and
the output directory.

.. literalinclude:: ../conf.py
   :language: python
   :start-at: java_sources =
   :end-at: java_generate =

``:no-index:`` keeps links pointing to generated pages.
See :ref:`source-links` for GitHub links and :doc:`../showcase` for a larger API.
