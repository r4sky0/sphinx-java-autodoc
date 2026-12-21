Links
=====

Roles in your pages
-------------------

To link to one overload, include its parameter types. For instance, use
``java.lang.String`` to select the text overload of ``convert``. Put a short
label before the target in angle brackets. See :ref:`java-roles` for
constructors and generic parameters.

.. list-table::
   :header-rows: 1

   * - You write
     - You get
   * - ``:java:type:`demo.Widget```
     - :java:type:`demo.Widget`
   * - ``:java:type:`demo.Widget.Nested```
     - :java:type:`demo.Widget.Nested`
   * - ``:java:method:`demo.Widget#convert(int)```
     - :java:method:`demo.Widget#convert(int)`
   * - ``:java:method:`text overload <demo.Widget#convert(java.lang.String)>```
     - :java:method:`text overload <demo.Widget#convert(java.lang.String)>`
   * - ``:java:method:`demo.Widget#<init>(java.lang.String)```
     - :java:method:`demo.Widget#<init>(java.lang.String)`
   * - ``:java:field:`demo.Widget#LABEL```
     - :java:field:`demo.Widget#LABEL`
   * - ``:java:package:`demo```
     - :java:package:`demo`
   * - ``:java:obj:`demo.Mode#FAST```
     - :java:obj:`demo.Mode#FAST`

Links in comments
-----------------

The compiler resolves links in the context of the declaring class and its
imports. These two links in ``Widget.java`` select different overloads.

.. literalinclude:: ../../examples/standalone/src/demo/Widget.java
   :language: text
   :start-at: * <p>Call
   :lines: 1
   :dedent:

In :java:type:`demo.Widget`, ``{@link}`` shows the method name in monospace.
``{@linkplain}`` shows the label "the text overload" in plain text.

External Javadoc
----------------

``java_external_javadoc`` links external types such as ``java.time.Instant``
in :java:type:`demo.Point`. Member links use standard Javadoc anchors.

Other Sphinx sites
------------------

``sphinx.ext.intersphinx`` reads ``objects.inv`` to link across projects.
For example, :java:type:`org.apache.commons.lang3.StringUtils` opens the
Commons Lang showcase.

Source links
------------

This site's ``[source]`` links open GitHub. For Java declarations,
``sphinx.ext.linkcode`` passes these ``info`` fields to ``linkcode_resolve``.

``fullname``
   Canonical ID, such as ``demo.Widget#convert(int)``.
``source``
   Root-relative file, such as ``demo/Widget.java``. Nested types and members
   use the top-level type's file.
``line``
   First line, including annotations. Empty for generated members
   such as ``Mode.values()``.

See :ref:`source-links` for the configuration.
