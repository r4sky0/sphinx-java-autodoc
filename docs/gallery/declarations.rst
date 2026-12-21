Declarations and signatures
===========================

The compiler supplies signatures with links to local or external types.
Like standard Javadoc, they omit implicit modifiers such as ``public`` on
interface members, ``abstract`` on interfaces and ``final`` on records and
enums. They also omit ``synchronized`` and ``native``.

Generics, arrays and varargs
----------------------------

Both bounds on ``T`` and the wildcard in ``List<? extends T>`` remain visible.
``@param <T>`` documents the type parameter separately.

.. literalinclude:: ../../examples/standalone/src/demo/Widget.java
   :language: java
   :start-at: /** Builds a generic index.
   :end-at: List<? extends T> values
   :dedent:

.. java:automethod:: demo.Widget#buildIndex(java.util.List,java.util.Map)
   :no-index:

``combine`` takes a two-dimensional array and varargs. The signature shows
``String...``. The link target uses ``java.lang.String[]``.

.. literalinclude:: ../../examples/standalone/src/demo/Widget.java
   :language: java
   :start-at: /** Combines array
   :end-at: public String[] combine
   :dedent:

.. java:automethod:: demo.Widget#combine(int[][],java.lang.String[])
   :no-index:

Records
-------

``@param`` documents each record component. Look for ``x`` under **Record
components** and its accessor ``x()`` under **Methods**.

.. literalinclude:: ../../examples/standalone/src/demo/Point.java
   :language: java
   :start-at: /** A timestamped

.. java:autoclass:: demo.Point
   :members:
   :no-index:

Sealed types
------------

The signature preserves ``sealed`` and ``permits``.

.. literalinclude:: ../../examples/standalone/src/demo/Shape.java
   :language: java
   :start-at: /** Something

.. java:autoclass:: demo.Shape
   :members:
   :no-index:

Enums
-----

Enum constants appear as fields. Generated ``values()`` and
``valueOf(String)`` have no source links.

.. literalinclude:: ../../examples/standalone/src/demo/Mode.java
   :language: java
   :start-at: /** Execution mode.

.. java:autoclass:: demo.Mode
   :members:
   :no-index:

Annotation types
----------------

Elements show their default values, and meta-annotations their arguments.

.. literalinclude:: ../../examples/standalone/src/demo/Label.java
   :language: java
   :start-at: /** A source annotation.

.. java:autoclass:: demo.Label
   :members:
   :no-index:

Interfaces and default methods
------------------------------

``twice`` keeps its ``default`` modifier. Its notes link to the abstract
``convert`` method.

.. literalinclude:: ../../examples/standalone/src/demo/Transformer.java
   :language: java
   :start-at: default T twice
   :end-at: }
   :dedent:

.. java:autoclass:: demo.Transformer
   :members: twice
   :no-index:

Nested types
------------

:java:type:`demo.Widget.Nested` has its own page and links back to ``Widget.java``.

.. literalinclude:: ../../examples/standalone/src/demo/Widget.java
   :language: java
   :start-at: public static class Nested
   :end-at: public static final boolean FLAG
   :append: }
   :dedent:

.. java:autoclass:: demo.Widget.Nested
   :members:
   :no-index:
