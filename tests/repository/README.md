# Repository Contract Tests

Run the Python repository contract suite with:

~~~bash
python3 -m unittest discover -s tests/repository -p 'test_*.py' -v
~~~

Run App-owned Dart workflow/source contracts through the GitHub-hosted JE Validation Only workflow. The repository tests separately protect the production release workflow and validate the non-publishing Debug APK task gate, exact WRITE_SCOPE diff accounting and retry contract.
