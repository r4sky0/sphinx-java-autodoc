Modern Java APIs
================

The ``UploadClient`` Javadoc links to Java 26's HTTP/3 constant and
Java 27's method for measuring a string's encoded size.

.. literalinclude:: ../../examples/modern/src/upload/UploadClient.java
   :language: java

.. only:: jdk27

   On the |upload-client| page, the first link uses the label **HTTP/3**.
   The second displays ``String.encodedLength(Charset)`` and links to the
   signature with the fully qualified ``java.nio.charset.Charset``.

What changes with the target release?
-------------------------------------

Keep JDK 27 on ``PATH``. Changing ``java_release`` changes which APIs the
compiler can resolve in comments, even with the same method signature.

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

Each unresolved reference triggers a warning and fails a ``-W`` build.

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

Add ``api/index`` to your :doc:`toctree <../getting-started>` and build.
The compiler resolves ``Charset`` from its import and supplies each link's
module, ``java.net.http`` for HTTP/3 and ``java.base`` for the string method.

Choose a Javadoc URL that covers your target release. It sets the link
destination. The compiler decides which references resolve.
