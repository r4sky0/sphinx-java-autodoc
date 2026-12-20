Javadoc comments
================

The extension renders Javadoc as native Sphinx content. It never interprets
comments as reStructuredText or inserts raw HTML.

.. _gallery-convert:

Parameters, returns and exceptions
----------------------------------

Both ``@throws`` conditions appear under the same exception.

.. literalinclude:: ../../examples/standalone/src/demo/Transformer.java
   :language: java
   :start-at: /** Transforms a value using
   :end-at: T convert(T input)
   :dedent:

.. java:automethod:: demo.Transformer#convert(java.lang.Object)
   :no-index:

HTML, inline tags and snippets
------------------------------

The table expands ``{@value #LABEL}`` to the value of :java:field:`demo.Widget#LABEL`.
The opening links select different ``convert`` overloads.

.. dropdown:: Show the full Widget Javadoc and class declaration

   .. literalinclude:: ../../examples/standalone/src/demo/Widget.java
      :language: java
      :start-at: /** A widget
      :end-at: public class Widget

.. java:autoclass:: demo.Widget
   :no-index:

API and implementation notes
----------------------------

``@apiNote``, ``@implSpec`` and ``@implNote`` use standard Javadoc headings.
The extension omits ``@author`` and ``@version``.

.. literalinclude:: ../../examples/standalone/src/demo/Transformer.java
   :language: java
   :start-at: /** Transforms a value twice.
   :end-at: return convert(convert(input));
   :append: }
   :dedent:

.. java:automethod:: demo.Transformer#twice(java.lang.Object)
   :no-index:

Deprecation
-----------

``@deprecated`` creates a Sphinx deprecation notice. The annotation stays
in the signature.

.. literalinclude:: ../../examples/standalone/src/demo/Widget.java
   :language: java
   :start-at: /** Old entry point.
   :end-at: public void old()
   :dedent:

.. java:automethod:: demo.Widget#old()
   :no-index:
