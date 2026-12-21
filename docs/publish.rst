Publish to GitHub Pages
=======================

Start with a site that :doc:`builds locally <getting-started>`. This workflow
runs Sphinx with a JDK and publishes the HTML on each push to ``main``.
Check that the generated documentation can be shared with everyone who
has access to the site.

If your library uses dependencies or generated sources, add the
:doc:`build steps <build-integration>` at the comment in the workflow.
If you use ``java_model``, generate or download the XML before Sphinx runs.

In the repository settings, set **Pages → Source** to **GitHub Actions**.
Save this workflow as ``.github/workflows/docs.yml``.

.. code-block:: yaml

   name: Documentation
   on:
     push:
       branches: [main]

   permissions:
     contents: read

   jobs:
     build:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v7
           with:
             persist-credentials: false
         - uses: actions/setup-java@v6
           with:
             distribution: temurin
             java-version: "25"
         - uses: actions/setup-python@v7
           with:
             python-version: "3.12"
         - run: python -m pip install sphinx-java-autodoc
         # Prepare java_classpath inputs and generated sources here.
         - run: sphinx-build -W --keep-going -n docs docs/_build/html
         - uses: actions/upload-pages-artifact@v5
           with:
             path: docs/_build/html

     deploy:
       needs: build
       runs-on: ubuntu-latest
       permissions:
         pages: write
         id-token: write
       environment:
         name: github-pages
         url: ${{ steps.deployment.outputs.page_url }}
       steps:
         - id: deployment
           uses: actions/deploy-pages@v5

Clean builds prevent stale pages. This workflow passed ``actionlint``
but hasn't run in another repository.

After the **deploy** job succeeds, open its environment URL. Follow
**Java API** to a type and check that the latest Javadoc appears there.
