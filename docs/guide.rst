.. _write-a-task-guide:

Link a guide to a method
========================

Use the site you built in :doc:`getting-started`. Add a guide that shows
when to use :java:method:`Mode.isFast() <demo.Mode#isFast()>`. Keep the
return value in Javadoc so readers can follow the link for details.

.. _start-with-a-task-and-its-result:

Write the guide
---------------

Create ``docs/modes.rst`` with the following content.

.. code-block:: rst

   Choose a processing mode
   ========================

   Use :java:field:`FAST <demo.Mode#FAST>` for quick processing or
   :java:field:`CAREFUL <demo.Mode#CAREFUL>` for careful processing.

   To check the selected mode, call :java:method:`Mode.isFast() <demo.Mode#isFast()>`.

.. _link-readable-names-to-exact-targets:

The ``java:method`` role creates a link. Readers see ``Mode.isFast()``.
The target inside angle brackets names the package, type and method.
Use ``#`` between a type and its member.

Add the guide to the site
-------------------------

In ``docs/index.rst``, add ``modes`` before ``api/index`` in the existing
toctree. Keep both entries indented at the same level.

.. code-block:: rst

   .. toctree::
      :maxdepth: 2

      modes
      api/index

From ``my-library/``, rebuild with the virtual environment active.

.. code-block:: shell

   sphinx-build -W --keep-going -n docs docs/_build/html

Open ``docs/_build/html/index.html``, select **Choose a processing mode**
and follow **Mode.isFast()**. The browser should jump to the method on
the **Mode** page.

Include a reference excerpt
---------------------------

To show the method and its Javadoc directly in the guide, append this
directive to ``docs/modes.rst`` and rebuild.

.. code-block:: rst

   .. java:automethod:: demo.Mode#isFast()
      :no-index:

The generated page already defines the link target. ``:no-index:`` keeps
the excerpt from registering a duplicate. Excerpts need the declaration in
your extracted sources or XML. An intersphinx inventory supplies links only.

See :doc:`links to overloaded methods <gallery/links>` and
:doc:`other ways to embed API documentation <gallery/directives>`.
