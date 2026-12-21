Feature gallery
===============

Compare Java source with the pages Sphinx generates. Pick a question to
see an example.

.. toctree::
   :maxdepth: 1

   How do Javadoc tags look? <comments>
   How are records displayed? <declarations>
   Which comments does an override inherit? <inheritance>
   How do I embed a method in a guide? <directives>
   How do I link to one overload? <links>
   How do JDK versions affect links? <modern-java>
   What triggers a warning? <warnings>
   Generated API pages <api/index>

How the examples work
---------------------

For example, compare the two ``@throws`` tags on
:ref:`Transformer.convert <gallery-convert>` with the single exception entry
in the result. Most examples use the standalone sources. The modern Java example
uses a separate upload client.

This site's ``conf.py`` selects the source and output directories.

.. literalinclude:: ../conf.py
   :language: python
   :start-at: java_sources =
   :end-at: java_generate =

``:no-index:`` keeps links pointing to generated pages.
See :ref:`source-links` for GitHub links and :doc:`../showcase` for a larger API.
