Configuration reference
=======================

For a first build, see :doc:`getting-started`.

Sphinx configuration
--------------------

Set paths relative to ``conf.py``. Only ``java_generate`` uses the Sphinx
source directory as its base.

.. list-table::
   :header-rows: 1
   :widths: 25 20 55

   * - Setting
     - Default
     - Purpose
   * - ``java_sources``
     - ``[]``
     - Java files or source roots; directories are scanned recursively.
   * - ``java_sourcepath``
     - ``[]``
     - Source directories used only for lookup and inherited comments; no pages.
   * - ``java_classpath``
     - ``[]``
     - Dependency JARs or class directories. No wildcards.
   * - ``java_encoding``
     - ``"UTF-8"``
     - Source file encoding, as Javadoc's ``-encoding`` accepts it.
   * - ``java_exclude_packages``
     - ``[]``
     - Packages, with their subpackages, left out of the pages like Javadoc's
       ``-exclude``. They still compile; an entry matching no package warns.
   * - ``java_jdk``
     - ``""``
     - Home directory of JDK 25, 26 or 27, such as ``/opt/jdk-27``.
       Leave empty to find ``java``, ``javac`` and ``javadoc`` on ``PATH``.
   * - ``java_release``
     - ``""``
     - Java language and API release passed to ``javadoc --release``, such as
       ``"17"`` or ``17``. Leave empty to use the selected JDK's default.
       See :doc:`gallery/modern-java` for an example.
   * - ``java_generate``
     - ``""``
     - Directory for generated pages, such as ``"api"``. Empty generates no pages.
   * - ``java_visibility``
     - ``"protected"``
     - ``"public"``, or ``"protected"`` for public plus protected declarations.
   * - ``java_model``
     - ``""``
     - Pre-extracted XML model; excludes ``java_sources``.
   * - ``java_external_javadoc``
     - ``{}``
     - Package prefixes mapped to external Javadoc roots; see below.
   * - ``java_maximum_signature_line_length``
     - ``None``
     - Signatures longer than this put each parameter on its own line. Unset uses
       Sphinx's ``maximum_signature_line_length``.

Empty or missing source roots and missing classpath entries are errors.
For intersphinx links alone, omit ``java_sources`` and ``java_model``.
No JDK is required.

Directives
----------

.. code-block:: rst

   .. java:autoclass:: com.example.Widget
      :members: find(java.lang.String,int); LABEL
      :exclude-members: old
      :visibility: public
      :no-index:

- Omit ``:members:`` for the declaration and description alone.
  Leave it empty for all declared members.
- Separate members with semicolons. A name selects every overload.
  A signature selects one. ``:exclude-members:`` removes matches.
- Use ``:no-index:`` for excerpts to skip anchors and inventory entries.
- Unknown members and duplicate documentation trigger warnings.

.. code-block:: rst

   .. java:automethod:: com.example.Widget#find(java.lang.String, int)
   .. java:autofield:: com.example.Widget#LABEL
   .. java:autopackage:: com.example

   .. java:autosummary::

      com.example
      com.example.Widget
      com.example.Widget#find(java.lang.String,int)

``java:autopackage`` renders the ``package-info.java`` comment.
Declare each package once, including generated pages. Duplicates trigger
``java.duplicate``. On the next build Sphinx rereads all pages so links
follow the remaining declaration.

``java:autosummary`` links each entry and shows its first sentence.
Unknown entries trigger ``java.summary``. Members show declared parameters.
Methods and fields have a separate column for modifiers and type, such as
``static <L, R> Pair<L, R>``. Generated pages use these directives.

What gets documented
--------------------

- Private, package-private and ``@hidden`` declarations never appear.
  ``public`` also excludes public types nested in protected types.
  These rules apply to ``java:automethod``, ``java:autofield`` and
  ``java:autosummary`` entries too.
- Each type lists its declared members. Overrides can inherit comments.
  Other inherited methods stay on the ancestor's page.
- Overrides identify their origin, for example "Specified by: ``convert`` in
  interface ``Transformer``" or "Overrides: ``hashCode`` in class ``Object``".
- Nested types get separate pages.
- References preserve Unicode spelling. If normalization would change a
  package or type name, generated filenames escape non-ASCII characters
  to keep distinct declarations on separate pages.
- Signatures show only ``@Documented`` annotations, omitting ``@Override``
  and ``@SuppressWarnings``.

Roles
-----

.. code-block:: rst

   :java:type:`com.example.Widget`
   :java:type:`com.example.Widget.Nested`
   :java:method:`com.example.Widget#find(java.lang.String,int)`
   :java:method:`com.example.Widget#<init>()`
   :java:field:`com.example.Widget#LABEL`
   :java:package:`com.example`

``java:obj`` accepts any kind. Fully qualify targets and use ``<init>`` for
constructors. Overloads require erased, fully qualified parameter types.
Omitting the parameters of an overloaded method triggers a warning.
If a field and method share a name, select one with ``java:field`` or
``java:method``.

Roles, ``java:auto*`` arguments, ``java:autosummary`` entries, ``:members:``
and ``:exclude-members:`` ignore spaces and accept ``...`` or ``[]`` for
varargs. For example, ``find(java.lang.String, int)`` works.
The compiler resolves references inside Java comments.

.. _source-links:

Source links
------------

Enable `sphinx.ext.linkcode <https://www.sphinx-doc.org/en/master/usage/extensions/linkcode.html>`_
for ``[source]`` links. For the ``java`` domain, ``info`` contains ``fullname``
(canonical ID), ``source`` (root-relative path such as ``com/example/Widget.java``)
and ``line`` (first line of the declaration).

.. code-block:: python

   extensions = ['sphinx_java_autodoc', 'sphinx.ext.linkcode']

   def linkcode_resolve(domain, info):
       if domain != 'java' or not info['line']:
           return None
       return (
           'https://github.com/example/project/blob/main/src/main/java/'
           f"{info['source']}#L{info['line']}"
       )

Packages and generated members such as ``values()`` have an empty ``line``.
With multiple roots, check which contains ``source`` in ``linkcode_resolve``.

.. _external-javadoc:

External Javadoc and intersphinx
--------------------------------

Map package prefixes to Javadoc roots. The longest prefix wins.

.. code-block:: python

   java_external_javadoc = {
       'java': 'https://docs.oracle.com/en/java/javase/25/docs/api/{module}/',
       'vendor.api': 'https://vendor.example/docs/api/',
   }

``{module}`` expands to the referenced module, such as ``java.base``.
The extension builds Javadoc 9+ URLs without contacting the remote site.
Javadoc 8 anchors are unsupported. The ``java:package`` role links to
``package-summary.html``.

Roles use module and location data from comment links, documented exceptions
and signatures. For symbols absent from the model, map a package prefix
within one module and omit ``{module}``. The first capitalized name starts
the type. Under ``vendor.api``, ``vendor.api.util.Thing.Inner`` maps to
``vendor/api/util/Thing.Inner.html``.

.. code-block:: python

   java_external_javadoc = {
       'java.lang': 'https://docs.oracle.com/en/java/javase/25/docs/api/java.base/',
   }

Handwritten external member links require Javadoc fragments with ``...`` for
varargs and declared type variables. The extension cannot validate them.

Every documented object appears in ``objects.inv``. Other Sphinx sites can
use the same Java roles through intersphinx without sources or a JDK.

.. code-block:: python

   extensions = ['sphinx_java_autodoc', 'sphinx.ext.intersphinx']
   intersphinx_mapping = {
       'library': ('https://docs.example/library/', None),
   }

See :doc:`javadoc-support` for comment syntax.
