Inherited documentation
=======================

Overriding methods inherit missing parts of a comment in JDK 25 search order.
Use ``{@inheritDoc}`` to request a specific part explicitly.

``Transformer`` defines the contract.

.. literalinclude:: ../../examples/standalone/src/demo/Transformer.java
   :language: java
   :start-at: /** Transforms a value using
   :end-at: T convert(T input)
   :dedent:

``Widget`` overrides ``convert`` and renames its parameter.

.. literalinclude:: ../../examples/standalone/src/demo/Widget.java
   :language: java
   :start-at: /** {@inheritDoc}
   :end-at: @Override public String convert
   :dedent:

Parameters match by position, so ``renamed`` inherits the description of
``input``. Both conditions for ``IllegalArgumentException`` appear under
**Throws**.

.. java:automethod:: demo.Widget#convert(java.lang.String)
   :no-index:

The inherited link still targets :java:method:`demo.Widget#convert(int)`.

A compiled dependency alone can't supply Javadoc. If the build warns about
missing ancestor documentation, add its sources to ``java_sourcepath``.
See :doc:`../build-integration`.
