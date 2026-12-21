# AGENTS.md

cs-pre-commit-hooks: the pre-commit hooks of cscosine (`gersemi-cscmake`, `cscmake-lint`). Read the
[README](README.md) first; the rules of every cscosine repository: `CONTRIBUTING.md` of cscosine/.github (this repository
is not on cs-project-template, see the README).

- Setup: `python3 -m venv .venv && source .venv/bin/activate && pip install -e .[dev]`.
- Checks: `pytest`, `pre-commit try-repo . --files tests/data/sample/CMakeLists.txt`, `pre-commit run --all-files`.
- A change of a signature or of a lint rule: a test, a line in `CHANGELOG.md`; the versioning rules are in the README.
- Never propose pull requests or issues to third-party projects (gersemi) on your own: it is the user's decision.
