# Repository Contract Tests

Run the Python repository contract suite with:

~~~bash
python3 -m unittest discover -s tests/repository -p 'test_*.py' -v
~~~

Run App-owned Dart workflow/source contracts through the GitHub-hosted JE Validation Only workflow. The repository tests cover the protected production release workflow separately from the non-publishing Debug APK workflow and validate the task-slot repair contract.
