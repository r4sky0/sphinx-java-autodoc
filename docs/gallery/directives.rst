Directives in your own pages
============================

These reStructuredText directives embed Java documentation in your guides.
Use ``:no-index:`` for declarations with generated pages.
See :ref:`java-directives` for the options.

A single member
---------------

Specify ``int`` to select the integer overload of ``convert``.

.. code-block:: rst

   .. java:automethod:: demo.Widget#convert(int)
      :no-index:

.. java:automethod:: demo.Widget#convert(int)
   :no-index:

Use ``java:autofield`` for constants.

.. code-block:: rst

   .. java:autofield:: demo.Widget#LABEL
      :no-index:

.. java:autofield:: demo.Widget#LABEL
   :no-index:

A type with selected members
----------------------------

Separate ``:members:`` entries with semicolons. A bare name selects
every overload.

.. code-block:: rst

   .. java:autoclass:: demo.Widget
      :members: convert(int); LABEL; count
      :visibility: public
      :no-index:

``:visibility: public`` includes ``LABEL`` and ``convert(int)`` but excludes
the protected ``count`` field.

.. dropdown:: Show Widget with its selected public members

   .. java:autoclass:: demo.Widget
      :members: convert(int); LABEL; count
      :visibility: public
      :no-index:

.. _all-members-but-some:

Exclude generated methods
-------------------------

An empty ``:members:`` selects all members. Exclude ``values`` and ``valueOf``
to show only declarations from ``Mode.java``.

.. code-block:: rst

   .. java:autoclass:: demo.Mode
      :members:
      :exclude-members: values; valueOf
      :no-index:

.. java:autoclass:: demo.Mode
   :members:
   :exclude-members: values; valueOf
   :no-index:

A summary table
---------------

``java:autosummary`` pairs each link with the first sentence of its Javadoc.

.. code-block:: rst

   .. java:autosummary::

      demo
      demo.Widget
      demo.Shape
      demo.Widget#convert(int)

.. java:autosummary::

   demo
   demo.Widget
   demo.Shape
   demo.Widget#convert(int)

Package documentation
---------------------

``java:autopackage`` renders the comment in ``package-info.java``.

.. literalinclude:: ../../examples/standalone/src/demo/package-info.java
   :language: java

.. code-block:: rst

   .. java:autopackage:: demo

See the :java:package:`demo` page. Use this directive once per package,
including generated pages.
