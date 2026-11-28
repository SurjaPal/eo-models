# Development

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
pre-commit install
pytest --cov=eo_models --cov-report=term-missing --cov-report=xml
ruff check .
ruff format --check .
mypy src/eo_models
python scripts/generate_schemas.py
python scripts/validate_examples.py
python -m build
```

CI checks schema drift with `git diff --exit-code -- schemas`. Foundation tests are offline,
CPU-only and have no dependency on ML frameworks, another repository or unfinished contributions.
Use `hardware` markers for physical-device tests. The example has a separate environment and
its own tests. CI validates only affected contributions; foundation changes validate implemented
contributions that consume contracts. Lint checks do not import ML libraries. Mypy targets core;
contributions choose their own local typing settings and dependency versions.

To run a contribution exactly as CI does:
`python scripts/contributions.py --run examples/reference-model`.
Installation needs a package index (or a prepopulated wheelhouse), but tests and smoke execution
need no network. The runner creates/disposes a separate temporary environment. The ci.json
contract is described in contribution-guide.md and every template.

No release publishing is configured. Builds upload wheel/sdist artifacts only. Hosted CI is
configured for Python 3.11–3.14 on Linux AMD64 and Python 3.13 on Linux ARM64; local validation
must state its actual platform and must not claim hardware or hosted runs that did not occur.
