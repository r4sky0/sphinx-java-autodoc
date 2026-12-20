What produces a warning
=======================

Warnings identify the affected declaration. These examples are illustrative
because ``-W`` would fail this build.

``:java:method:`demo.Widget#convert``` is ambiguous. Specify the parameter type.

.. code-block:: rst

   :java:method:`demo.Widget#convert(int)`
   :java:method:`demo.Widget#convert(java.lang.String)`

These roles link to :java:method:`demo.Widget#convert(int)` and
:java:method:`demo.Widget#convert(java.lang.String)`.

.. list-table::
   :header-rows: 1
   :widths: 35 45 20

   * - In your source or page
     - What the warning says
     - Category
   * - ``///`` Markdown comments
     - Markdown documentation comments are not supported
     - ``java.extract``
   * - An unknown block tag, such as ``@todo``
     - Unsupported block tag @todo
     - ``java.extract``
   * - External snippets, regions or markup
     - Unsupported snippet attributes or markup
     - ``java.extract``
   * - ``{@link}`` or ``@throws`` naming a symbol the compiler can't find
     - Unresolved Javadoc reference
     - ``java.extract``
   * - An override without its own text, such as ``toString``, whose ancestor has
       no source documentation
     - Cannot inherit
     - ``java.inherit``
   * - ``{@inheritDoc}`` without ancestor source
     - Cannot resolve inheritDoc
     - ``java.extract``
   * - An HTML element outside the supported subset, such as ``<img>``
     - Unsupported Javadoc HTML <img>
     - ``java.html``
   * - A ``:members:`` entry that doesn't exist
     - Java member ... was not found
     - ``java.member``
   * - The same declaration documented twice without ``:no-index:``
     - Duplicate Java documentation
     - ``java.duplicate``
   * - An overloaded method named without parameters
     - Ambiguous Java reference
     - ``java.ambiguous``

Unsupported content stays visible where possible, as in
``[unresolved inheritDoc]``. See :doc:`../troubleshooting` and
:doc:`../javadoc-support`.
