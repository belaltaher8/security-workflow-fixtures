# security-workflow-fixtures

Intentional, nonexecuted Python fixtures for testing code-scanning directory
filters. This repository contains no real credentials.

**WARNING: Do not run, import, test, serve, or deploy the fixture code.**
The functions deliberately use an insecure temporary-file API. They exist only
as input to static analysis and have no callers or executable entry points.

CodeQL analyzes both directories on pushes to `main` and on manual workflow runs:

| Directory | Expected use | Expected CodeQL rule |
| --- | --- | --- |
| `fixtures/matching/` | Included by the example prefix filter | `py/insecure-temporary-file` |
| `fixtures/excluded/` | Excluded by the example prefix filter | `py/insecure-temporary-file` |

The workflow generates real CodeQL results rather than uploading synthetic
findings. Both directories must retain open alerts for directory-filter testing.
The [rule documentation](https://codeql.github.com/codeql-query-help/python/py-insecure-temporary-file/)
describes the intentional defect.

For an alert returned by the GitHub code-scanning API, an example prefix-filter
condition is:

```javascript
alert.most_recent_instance.location.path.startsWith("fixtures/matching/")
```

Validate Python syntax by parsing the files, never by executing or importing them.
