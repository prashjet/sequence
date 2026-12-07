# sequence

A Python package for numerical sequences.

This is an example repository for the course
[Open Source Software Development for Astronomy](https://github.com/prashjet/oss4astro-course)
at the University of Vienna.

## Installation and use

From a clone, in your own Python environment:

```sh
pip install .
python -c "from sequence import even; print(even(10))"
```

## Development

`sequence` requires python version 3.13 or higher.

Install [uv](https://docs.astral.sh/uv/getting-started/installation/),
then, from your clone, run:

```sh
uv sync --locked
```

This installs the package in editable mode, along with its runtime
and development dependencies. Changes to files in `src/sequence/`
take effect without reinstalling.

### Pre-PR checks

Before opening or updating a pull request, run the following script
from the root of the repository:

`./scripts/pre_pr_check.sh`

This script 1. formats the code, 2. runs the linter and applies automatic fixes, 3. runs the type checker, 4. runs the test suite, including doctests, and 5. builds the documentation.

Before submitting your pull request, ensure that all checks pass, and review and commit any changes made by the script.

GitHub Actions runs formatting, linting, type checks, tests, and the Sphinx build on pull requests to `main`.
