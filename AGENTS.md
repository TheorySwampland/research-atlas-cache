# Repository Guide

Scratch repository for trying problems.

## Architecture

* `problem/<directory>/`: one problem.
    * `problem.md`: problem statement, read-only.
    * `attempt/<yyyymmdd>-<approach>/`: one attempt, freely structured.
* `PROBLEM.toml`: registry of problems and their sources.
* `PROBLEM.out.md`: generated view of the registry.
* `script/problem.py`: maintenance of problem directories; see `--help`.
* `workflow/`: workflows, routed below.

## Workflow Routing

* Attempting a problem: [Attempt](workflow/attempt.md).
* Adding or refreshing problems: [Problem Maintenance](workflow/problem-maintenance.md).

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
