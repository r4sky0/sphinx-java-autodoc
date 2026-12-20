Write a task guide
==================

Keep the method contract in Javadoc. In your guide, show which method solves
the task and link to its parameters, return value and exceptions.

Start with a task and its result
--------------------------------

This example uses :doc:`Apache Commons Lang <showcase>`.

.. topic:: Example guide: Shorten a title

   Use :java:method:`abbreviate(String, int) <org.apache.commons.lang3.StringUtils#abbreviate(java.lang.String,int)>`
   on :java:type:`StringUtils <org.apache.commons.lang3.StringUtils>` to cut text
   from the end.

   .. code-block:: java

      String title = StringUtils.abbreviate("Now is the time for all good men", 15);
      System.out.println(title); // Now is the t...

   To keep a window around an offset instead, see
   :java:method:`abbreviate(String, int, int) <org.apache.commons.lang3.StringUtils#abbreviate(java.lang.String,int,int)>`.

Link readable names to exact targets
------------------------------------

.. code-block:: rst

   Use :java:method:`abbreviate(String, int) <org.apache.commons.lang3.StringUtils#abbreviate(java.lang.String,int)>`
   on :java:type:`StringUtils <org.apache.commons.lang3.StringUtils>`.

Readers see the label. Fully qualify the target and the erased parameter
types for overloads. See :doc:`usage` for other roles and
:ref:`external-javadoc` for JDK links.

Include a reference excerpt
---------------------------

To embed an excerpt, include the class in your extracted model.
An intersphinx inventory supplies links only.

.. code-block:: rst

   .. java:autoclass:: org.apache.commons.lang3.StringUtils
      :members: abbreviate(java.lang.String,int)
      :no-index:

``:no-index:`` avoids duplicating the generated page's target. Use a link
if you don't need the full class description.

Add the guide to the site
-------------------------

Save the page as ``docs/shorten.rst`` and list it before the reference:

.. code-block:: rst

   .. toctree::
      :maxdepth: 2

      shorten
      api/index

Next, :doc:`add dependencies and publish <build-integration>`.
