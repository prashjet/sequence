# Repository guidance

`sequence` is a Python 3.13+ teaching project for the University of Vienna course Open Source Software Development for Astronomy. Keep changes focused and examples easy for students to follow.

- `src/sequence/__init__.py` contains the public sequence generators. `src/sequence/analysis.py` contains plotting and sequence analysis helpers.
- `tests/` contains pytest examples and Hypothesis property tests. The test command also runs doctests in the package and tests.
- `docs/` contains the Sphinx documentation. The API reference uses autodoc to render public docstrings. Update affected docstrings and examples when public behavior changes.

## Development commands

Manage the project with `uv`. Run `uv sync --locked` from the repository root to install the project and development dependencies. Use `uv run` for every test, documentation build, formatting, linting, and type-checking invocation.

| Task | Command |
| --- | --- |
| Format | `uv run ruff format` |
| Lint | `uv run ruff check` |
| Type-check | `uv run ty check src` |
| Test, including doctests | `uv run pytest --doctest-modules src/sequence tests` |
| Build HTML docs | `uv run sphinx-build -b html docs docs/_build/html` |

## Pull requests

Before opening or updating any pull request, run `./scripts/pre_pr_check.sh` from the repository root. It runs all checks via `uv run` and can modify files through Ruff formatting and lint fixes. Ensure every check passes, then review and include any intended fixes before submitting the pull request.
