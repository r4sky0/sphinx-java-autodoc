Troubleshooting
===============

Missing pages often follow a compiler or extraction error. Fix that error first.

The build cannot find a supported JDK
-------------------------------------

Run ``java -version``, ``javac -version`` and ``javadoc --version`` in the build
environment. All three tools should come from the same full JDK 25, 26 or 27.
If any tool is missing or reports the wrong version, select the JDK explicitly.

* In ``conf.py``, set ``java_jdk = "/path/to/jdk-27"``.
* On the CLI, pass ``--jdk /path/to/jdk-27``.

Point to the directory containing ``bin/``. ``java_release`` only sets the target.

The compiler reports a missing package or symbol
------------------------------------------------

Generate sources first. Add the missing JAR or class directory to
``java_classpath`` relative to ``conf.py``. Avoid wildcards.
See :doc:`build-integration`.

A type, member or link is missing
---------------------------------

- Check ``java_sources`` and ``java_visibility``. Private, package-private
  and ``@hidden`` declarations never appear.
- Look for inherited methods on the declaring type unless overridden.
- Fully qualify role targets and include parameter types for overloads, as in
  ``org.apache.commons.lang3.StringUtils#abbreviate(java.lang.String,int)``.
  Separate ``:members:`` entries with semicolons. See :doc:`usage`.

An excerpt produces duplicate-documentation warnings
----------------------------------------------------

If the type has a generated page, add ``:no-index:`` to the guide's
``java:autoclass`` directive.

Comments are incomplete or produce warnings
-------------------------------------------

Check the named symbol against :doc:`javadoc-support`. Replace unsupported
tags, HTML, ``///`` comments or advanced snippets. For inherited Javadoc,
add dependency sources to ``java_sourcepath``.

Unsupported markup triggers ``java.html``. Missing declarations can trigger
``java.type`` or ``java.member``. See :doc:`gallery/warnings` for
examples. Suppressing warnings cannot restore missing content.
The CLI's ``--warnings-as-errors`` fails extraction on any diagnostic.

**Cannot inherit** (``java.inherit``) means neither the override nor an
available ancestor documents that part. This often affects ``toString``,
``equals`` and ``hashCode`` because ``java_sourcepath`` rejects the JDK's
modular sources. Document the missing part or suppress only these warnings.

.. code-block:: python

   suppress_warnings = ["java.inherit"]

Unresolved explicit ``{@inheritDoc}`` still triggers ``java.extract`` and
leaves ``[unresolved inheritDoc]`` in the output.

The extension refuses to overwrite a generated page
---------------------------------------------------

Move handwritten files and edits out of the generated directory.
Once you've saved your changes elsewhere, remove the conflicting file and
rebuild to regenerate the page.

A removed type still has an HTML page
-------------------------------------

Sphinx retains old HTML. Publish from a clean output directory.
