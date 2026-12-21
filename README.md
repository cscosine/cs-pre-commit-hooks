# cs-pre-commit-hooks

The [pre-commit](https://pre-commit.com) hooks of cscosine, for the CMake files of every project:

| Hook | What it does |
|---|---|
| `gersemi-cscmake` | Lays out the CMake files with [gersemi](https://github.com/BlankSpruce/gersemi) (pinned: 0.29.2) and the signatures of the [csCMake](https://github.com/cscosine/csCMake) commands, so the keyword arguments of the `cs_*` calls are laid out one keyword per line with its values |
| `cscmake-lint` | Checks the CMake rules of cscosine (below) |

Both run on `CMakeLists.txt`, `*.cmake` and the `*.cmake.in` templates (`@VAR@` placeholders count as lowercase names).

## Use

In the project's `.pre-commit-config.yaml` (the projects on
[cs-project-template](https://github.com/cscosine/cs-project-template) get it from the template):

```yaml
- repo: https://github.com/cscosine/cs-pre-commit-hooks
  rev: v1.0.0
  hooks:
    - id: gersemi-cscmake
    - id: cscmake-lint
```

gersemi reads the `.gersemirc` of the project, which loads the signatures with `extensions: [cscmake]`:

```yaml
line_length: 120
indent: 2
list_expansion: favour-inlining
extensions: [cscmake]
warn_about_unknown_commands: false
```

Without pre-commit: `pip install "cs-pre-commit-hooks @ git+https://github.com/cscosine/cs-pre-commit-hooks@v1.0.0"`,
then `gersemi -i <files>` and `cscmake-lint <files>`.

## The CMake rules (`cscmake-lint`)

| Code | Rule |
|---|---|
| `CS101` | a function or macro name is lowercase: `[0-9a-z_]+` |
| `CS102` | an argument of a function or macro is lowercase: `[a-z][a-z0-9_]*` |
| `CS103` | a local variable of a function (`set(<name> ...)` without `PARENT_SCOPE` / `CACHE`) is lowercase |
| `CS104` | a comment block right above every function and macro (what it does) |
| `CS105` | at most 5 named arguments (use keyword arguments, `cmake_parse_arguments`) |
| `CS106` | at most 50 commands in a function or macro |
| `CS107` | at most 12 branches (`if`, `elseif`, `else`, `foreach`, `while`) |
| `CS108` | lines of at most 120 characters |

A finding is silenced for one function or macro with `# cscmake-lint: disable=<code>[,<code>...]` as the first line of
its body, followed by the reason; for every file of a project, the hook's `args: [--disable, "CS101,CS108"]`.

## A new or changed `cs_*` command of csCMake

The signatures (`src/gersemi_cscmake.py`) describe the public commands of csCMake, which lives in its own repository.
When csCMake adds or changes a public `cs_*` command:

1. Here: its entry in `src/gersemi_cscmake.py` (`front_positional_arguments`, `options`, `one_value_keywords`,
   `multi_value_keywords`), a line in `CHANGELOG.md`, a minor release (`v1.<n+1>.0`).
2. csCMake: its dev dependency and its own hooks moved to that release, then the csCMake release with the command.
3. The projects: the `rev:` of this repository moved in the planned update rounds (the nightly `ECOSYSTEM.md` of
   cscosine/.github lists the repositories behind).

A project on an older release still builds: gersemi only lays out the calls of an unknown command on one line.

## Versions and releases

Semantic versioning: a change of the layout of existing code or a new lint rule that fails on existing code is a major
version; a new signature, a new hook or a fix is a minor or patch version. gersemi is pinned exactly, so its version
moves only in a release of this repository.

Releasing: the version in `pyproject.toml` and a section `## v<version> (<date>)` in `CHANGELOG.md` on `main`, then the
tag `v<version>` (`v<version>-rc<n>` for a pre-release). The `release` workflow runs the CI on the tag and publishes the
GitHub Release with the section of `CHANGELOG.md` as notes.

## Development

```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -e .[dev]
pytest                                                                 # the tests
pre-commit try-repo . --files tests/data/sample/CMakeLists.txt         # the hooks as a project runs them
pre-commit run --all-files                                             # the checks of this repository
```

This repository is not on cs-project-template: the template uses these hooks, so it cannot use the template (its
`.pre-commit-config.yaml` is written by hand, with the template's hook versions). The rules of every cscosine
repository: [CONTRIBUTING.md](https://github.com/cscosine/.github/blob/main/CONTRIBUTING.md) of cscosine/.github.

## License

MIT ([LICENSE](LICENSE)).
