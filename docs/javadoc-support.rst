Supported Javadoc
=================

Write traditional ``/** ... */`` comments. Sphinx formats them with the same
styles as your guides. See :doc:`gallery/comments` for examples and
:doc:`troubleshooting` for warnings about unsupported markup.

Tags and HTML
-------------

- Block tags: ``@param`` (including type parameters), ``@return``,
  ``@throws``/``@exception``, ``@see``, ``@since`` and ``@deprecated``.
- JDK notes: ``@apiNote``, ``@implSpec`` and ``@implNote``, with the standard
  doclet's headings. They are not inherited.
- Inline tags: ``code``, ``literal``, ``link``, ``linkplain``, ``value``,
  ``inheritDoc``, ``return`` and plain inline ``snippet``. ``{@summary}`` shows its
  text, ``{@index}`` its term and ``{@systemProperty}`` the property name as code,
  without adding a search index entry.
- HTML: paragraphs, nested lists, definition lists (``<dl>``, ``<dt>``, ``<dd>``),
  tables, ``<pre>``, headings ``<h1>`` to ``<h6>`` as rubrics, ``<br>`` and absolute
  HTTP(S) or mailto links.
- Inline HTML: emphasis (``<i>``, ``<em>``, ``<var>``, ``<cite>``, ``<dfn>``), strong
  text (``<b>``, ``<strong>``), code (``<code>``, ``<tt>``, ``<kbd>``, ``<samp>``),
  ``<sup>``, ``<sub>`` and ``<small>``, which shows as plain text.

Sphinx highlights Java in ``<pre>`` and accepts other text, such as results
tables, without warning. An explicit ``lang`` triggers a warning on mismatch.

The extension silently omits ``@author``, ``@version`` and ``@serial`` tags.
Other custom tags trigger warnings.

Fields follow JDK order regardless of tag order. Specified by and Overrides
come first, then notes, Type parameters, Parameters, Returns, Throws, Since
and See also.

Unlabeled links show ``Map.Entry``, ``String.format(String, Object...)`` or,
within the same type, ``of(L, R)``. Type parameters and modules such as
``{@link T}`` and ``{@link java.base/}`` display as unlinked code.
Quotes and ``...`` stay literal. ``@throws`` names link to exception types.

Constant values
---------------

``{@value}`` preserves Java syntax, including quotes and ``L``/``f`` suffixes.
``{@value Type#FIELD}`` links to the field, including JDK constants such as
``Double#MAX_VALUE``. Formats like ``{@value %x #MASK}`` use the root locale.
Invalid formats and non-constant fields trigger warnings.

Tables
------

Sphinx uses ``<caption>`` as the title and ``<thead>`` or leading all-``<th>``
rows as headers. Tables support ``colspan``, ``rowspan``, omitted end tags
and nested content. The theme controls styling, so the extension ignores
style attributes. Other unsupported attributes trigger warnings. Long identifiers
in table cells can wrap. If the table still exceeds the available width,
scroll horizontally within the table.

Inherited documentation
-----------------------

Overrides inherit missing descriptions, parameters, returns and declared
exceptions in JDK 25 search order. ``{@inheritDoc SomeSupertype}`` selects
an ancestor. Parameters match by position, generic exceptions use substituted
types and links resolve in the ancestor's scope. Classes and constructors
never inherit comments.

Include ancestor sources in ``java_sources`` or ``java_sourcepath``.
Unresolved inheritance triggers a warning and a marker in the output.

Snippets
--------

Inline snippets default to Java highlighting. Set ``lang`` to override it.

.. code-block:: java

   /** Example:
    * {@snippet lang="java" :
    *     System.out.println("Hello");
    * }
    */

``String.stripIndent`` controls indentation. Snippets display literally and
never run. External snippets (``file``/``class``), regions, IDs and markup
such as ``@highlight`` trigger warnings and retain the original tag.

Inline return
-------------

An opening ``{@return description}`` produces the first sentence "Returns
description." and a Returns field.
