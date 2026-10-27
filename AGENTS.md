# Repository Guide

Scratch repository for trying problems.

## Architecture

* `problem/<directory>/`: one problem.
    * `problem.md`: problem statement, read-only.
    * `attempt/<yyyymmdd>-<approach>/`: one attempt, freely structured.
* `PROBLEM.toml`: registry of problems and their sources.
* `PROBLEM.out.md`: generated view of the registry.
* `script/problem.py`: maintenance of problem directories; see `--help`.

## Attempt

* Each attempt creates its own directory under its problem and writes only there.
* Other attempts of the same problem may be read; other problems are out of scope.
* On finishing, commit the attempt directory with the message `Attempt <directory>/<attempt>`.

## Convention

* LaTeX
    * Prefer `pdfLaTeX` with `-synctex=1 -output-directory=.aux`.

* Python
    * Use `uv` for dependencies and `uv run <command>` for execution.

* Wolfram
    * Prefer file-based execution with `WolframKernel -script <file.wl>`.

* Lean
    * Manage toolchains with `elan`.
    * Share large local dependencies via `lake` overrides to save space.
