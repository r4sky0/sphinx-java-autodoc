.. _generate-your-api-pages:

Build your first API pages
==========================

Build a local site for a Java enum and check that its Javadoc appears on
the generated page. This example needs no Maven or Gradle project.

Start in an empty directory called ``my-library``. Run all commands there.
Use Python 3.12 or later and a full JDK 25, 26 or 27. Check that
``java -version``, ``javac -version`` and ``javadoc --version`` report the same
JDK. If they differ, :doc:`select a JDK explicitly <troubleshooting>`.

Install the extension
---------------------

Create a virtual environment to keep the documentation tools local to this
project. The extension installs Sphinx.

.. tab-set::

   .. tab-item:: macOS and Linux

      .. code-block:: shell

         python3 -m venv .venv
         source .venv/bin/activate
         python -m pip install sphinx-java-autodoc

   .. tab-item:: Windows PowerShell

      .. code-block:: powershell

         py -m venv .venv
         .\.venv\Scripts\Activate.ps1
         python -m pip install sphinx-java-autodoc

Add a Java source file
----------------------

Create the directories and files below. The package name ``demo`` matches
the directory containing ``Mode.java``.

.. code-block:: text

   my-library/
     src/main/java/demo/Mode.java
     docs/
       conf.py
       index.rst

Save this enum in ``src/main/java/demo/Mode.java``.

.. literalinclude:: ../examples/standalone/src/demo/Mode.java
   :language: java

Point Sphinx at your sources
----------------------------

Save the following settings in ``docs/conf.py``.

.. code-block:: python

   project = "My Java library"
   extensions = ["sphinx_java_autodoc"]
   java_sources = ["../src/main/java"]
   java_generate = "api"
   java_external_javadoc = {
       "java": "https://docs.oracle.com/en/java/javase/25/docs/api/{module}/",
   }

Sphinx resolves ``java_sources`` from the directory containing ``conf.py``.
The extension writes the API index, packages and types to ``docs/api/``.
Keep handwritten pages outside that directory.

The compiler adds a method called ``valueOf(String)`` to every enum.
``java_external_javadoc`` lets Sphinx link ``String`` to the JDK reference.
Use a Javadoc URL that covers your target release.

Add the API to your navigation
------------------------------

Save this home page in ``docs/index.rst``. The ``toctree`` directive tells
Sphinx which pages to include in the navigation. The first build creates
``api/index.rst`` for you.

.. code-block:: rst

   My Java library
   ===============

   .. toctree::
      :maxdepth: 2

      api/index

Build the site
--------------

.. code-block:: shell

   sphinx-build -W --keep-going -n docs docs/_build/html

Open ``docs/_build/html/index.html`` and follow **Java API** → **demo** →
**Mode**. Under **Methods**, select **isFast()**. Its **Returns** field
should say “true for fast mode”.

The command checks references (``-n``) and treats warnings as errors (``-W``).
If the build fails, look up the first diagnostic in :doc:`troubleshooting`.

Next, :doc:`link to this method from a guide <guide>`.

Use your own library
--------------------

For an existing site, append ``"sphinx_java_autodoc"`` to ``extensions`` and
add ``api/index`` to the existing toctree. Set ``java_sources`` to your source
roots, including any ``package-info.java`` files.

- Set ``java_release = "17"`` for a Java 17 target. By default the extractor
  uses the selected JDK's release.
- Set ``java_visibility = "public"`` to omit protected declarations.
- :doc:`Prepare dependencies and generated sources <build-integration>` before
  building. Check :doc:`compatibility` for limits on modules and annotation
  processing.

If you already use uv with a ``pyproject.toml``, install the extension with
``uv add sphinx-java-autodoc`` and prefix the build command with ``uv run``.
