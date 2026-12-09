# Addition CI

A small Python project with one function, `addition(a, b)`, tested by 5 unit tests.
GitHub Actions runs the tests automatically on every push or pull request to `main`/`master`,
and it can also be started by hand from the Actions tab (Run workflow).

Run the tests locally:

```
python -m unittest discover -s tests -v
```
