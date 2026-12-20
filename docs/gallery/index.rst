Feature gallery
===============

Compare Java source with the documentation Sphinx generates from it. Most
examples use the small API in ``examples/standalone/src``. The
:doc:`modern-java` example uses a separate upload client so you can try
different Java releases without changing the other examples.

For a large real-world API, see the :doc:`Commons Lang showcase <../showcase>`.

To build the standalone examples, use these settings in ``conf.py``.

.. code-block:: python

   extensions = ["sphinx_java_autodoc", "sphinx.ext.linkcode"]
   java_sources = ["../examples/standalone/src"]
   java_generate = "gallery/api"
   java_external_javadoc = {
       "java": "https://docs.oracle.com/en/java/javase/25/docs/api/{module}/",
   }

   def linkcode_resolve(domain, info):
       if domain == "java" and info["line"]:
           return (
               "https://github.com/r4sky0/sphinx-java-autodoc/blob/main/"
               f"examples/standalone/src/{info['source']}#L{info['line']}"
           )

The generated pages are the canonical location of every declaration. The excerpts
on the gallery pages use ``:no-index:``, so they don't register a second target.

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
