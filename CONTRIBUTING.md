# Contributing

Use Python 3.11 or later. The source suite uses the standard library:

```sh
PYTHONPATH=src python3 -m unittest discover -s tests
PYTHONPATH="$PWD/src" python3 scripts/compare.py
```

Keep reports deterministic and closed to arbitrary input labels. Submit tiny,
synthetic examples for bugs; don't attach private manifests, prompts, logs,
or credentials. State how a change treats incomplete data and add a focused
case for any changed calculation or supported input.

Changes should keep the CLI offline and avoid drawing conclusions about
causality, significance, or price from observed counts.
