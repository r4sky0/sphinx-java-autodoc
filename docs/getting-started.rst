Generate your API pages
=======================

Build a local site with one page per Java type. Run commands from the
project root, shown here as ``my-library/``.

.. code-block:: text

   my-library/
     src/main/java/
     docs/
       conf.py
       index.rst

Keep any ``package-info.java`` files with your sources. Use
:doc:`traditional Javadoc comments <javadoc-support>`.
``module-info.java`` and Lombok-like transformations are unsupported.

.. rst-class:: lumina-steps

Install the extension
---------------------

Install Python 3.12+ and a full JDK 25, 26 or 27. Check that ``java -version``,
``javac -version`` and ``javadoc --version`` agree. The extension installs Sphinx.

.. tab-set::

   .. tab-item:: uv
      :sync: uv

      .. code-block:: shell

         uv add sphinx-java-autodoc

   .. tab-item:: pip
      :sync: pip

      Activate your virtual environment first.

      .. code-block:: shell

         python -m pip install sphinx-java-autodoc

Point Sphinx at your sources
----------------------------

In ``docs/conf.py``, add ``sphinx_java_autodoc`` to ``extensions`` and
configure your sources.

.. code-block:: python

   project = "My Java library"
   extensions = ["sphinx_java_autodoc"]
   java_sources = ["../src/main/java"]
   java_release = "17"
   java_generate = "api"
   java_visibility = "public"

- ``java_sources`` resolves relative to ``conf.py``.
- ``java_release`` selects Java 17 syntax and APIs here. Set your target
  release or omit it for the JDK default.
- ``java_generate`` writes the index, package pages and type pages to ``docs/api/``.
- Use ``java_visibility = "protected"`` to include protected members too.

To select a JDK without changing ``PATH``, set ``java_jdk = "/path/to/jdk-27"``
to the directory containing ``bin/``. For dependencies, see :doc:`build-integration`.

Add the API to your navigation
------------------------------

Create ``docs/index.rst``, or add ``api/index`` to its existing toctree:

.. code-block:: rst

   My Java library
   ===============

   .. toctree::
      :maxdepth: 2

      api/index

Build the site
--------------

.. tab-set::

   .. tab-item:: uv
      :sync: uv

      .. code-block:: shell

         uv run sphinx-build -W --keep-going -n docs docs/_build/html

   .. tab-item:: pip
      :sync: pip

      .. code-block:: shell

         sphinx-build -W --keep-going -n docs docs/_build/html

``-W`` treats warnings as errors. ``-n`` checks references. Open
``docs/_build/html/index.html`` and follow **Java API** to a type.
For build errors, see :doc:`troubleshooting`.

Edit the Javadoc to change the reference. Keep guides outside ``docs/api/``.
The extension refuses to overwrite edited or unowned files there.

Next, :doc:`write a task guide <guide>`.
