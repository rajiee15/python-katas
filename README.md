# python-katas

Coding katas solved test-first in Python, set up the way a production Python project would be: packaging, linting, type checking, coverage and CI.

Each kata is built in stages: a failing test first, then the simplest code that passes, then a refactor. The commit history shows each step.

## Katas

| Kata | Code | Tests |
|---|---|---|
| _coming soon_ | | |

## Setup

Requires Python 3.11+ (developed on 3.12).

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pre-commit install
```

## Everyday commands

| Task | Command |
|---|---|
| Run tests | `pytest` |
| Tests with coverage | `pytest --cov` |
| Lint | `ruff check .` |
| Format | `ruff format .` |
| Type check | `mypy` |

## Quality gates

| Tool | Purpose |
|---|---|
| **pytest** + **pytest-cov** | Unit tests; build fails below 90% coverage |
| **ruff** | Linting and formatting |
| **mypy** (strict) | Static type checking |
| **pre-commit** | Runs ruff and file checks on every commit |

## CI/CD

The same pipeline is defined twice, to show both platforms:

- **GitHub Actions** (`.github/workflows/ci.yml`): lint and type check, then tests on Python 3.11 and 3.12. Runs on every push and pull request.
- **Jenkins** (`Jenkinsfile`): declarative pipeline with the same stages, JUnit test reporting, and a package build archived as an artefact on `main`.
