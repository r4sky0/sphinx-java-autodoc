Modern Java APIs
================

The ``UploadClient`` interface prefers HTTP/3 when sending text. Its Javadoc
links to the HTTP/3 constant added in Java 26 and a method added in Java 27
that calculates the encoded size of a string.

.. literalinclude:: ../../examples/modern/src/upload/UploadClient.java
   :language: java

.. only:: jdk27

   Follow the links in the generated API page for |upload-client|. The class
   description uses the custom label **HTTP/3**. The ``send`` method displays
   ``String.encodedLength(Charset)`` and links to the signature with the fully
   qualified parameter type ``java.nio.charset.Charset``.

What changes with the target release?
-------------------------------------

Keep JDK 27 on ``PATH`` and change only ``java_release``. The compiler uses
that release's API when it resolves references inside comments, even when
the method signature stays the same.

.. list-table::
   :header-rows: 1

   * - ``java_release``
     - ``HttpClient.Version#HTTP_3``
     - ``String#encodedLength(Charset)``
   * - ``"25"``
     - Unresolved
     - Unresolved
   * - ``"26"``
     - Resolves
     - Unresolved
   * - ``"27"``
     - Resolves
     - Resolves

Each unresolved reference produces a warning. A strict Sphinx build with
``-W`` fails on those warnings.

Try it in your project
----------------------

Save the source as ``src/upload/UploadClient.java`` next to your ``docs/``
directory. Add these settings to ``docs/conf.py``.

.. code-block:: python

   extensions = ["sphinx_java_autodoc"]
   java_sources = ["../src"]
   java_release = "27"
   java_generate = "api"
   java_external_javadoc = {
       "java": "https://docs.oracle.com/en/java/javase/27/docs/api/{module}/",
   }

Add ``api/index`` to your :doc:`toctree <../getting-started>` and build the
site. The compiler resolves ``Charset`` through the import and supplies the
module for each link. The extension uses ``java.net.http`` for the HTTP/3
constant and ``java.base`` for the string method.

Choose a Javadoc site that covers the APIs in your target release. The URL
controls where links point. The compiler decides which references resolve.
