# Repository Guide

Scratch repository for trying problems from the [Physics Atlas](https://github.com/yuriever/theoretical-physics-research-atlas).

## Architecture

* `problem/<directory>/`: one directory per problem.
    * `problem.md`: verbatim snapshot of the problem statement; read-only.
    * `attempt/<yyyymmdd>-<description>/`: one directory per attempt; its inner structure is free.
* `PROBLEM.toml`: registry mapping each directory to its problem and source commit.
* `PROBLEM.md`: view generated from `PROBLEM.toml`; do not edit by hand.
* `script/problem.py`: maintenance script; see `uv run script/problem.py --help`.

## Attempt

* Start from `problem/<directory>/problem.md`.
* Create `attempt/<yyyymmdd>-<description>/` under the problem directory, with the current date and a description of the approach in two to four lowercase hyphenated words, and write only there.
* Other attempts of the same problem may be read but not modified; do not read or write other problem directories.
* Do not modify `AGENTS.md`, `PROBLEM.toml`, `PROBLEM.md`, `script/` or any `problem.md`.
* On finishing, commit only the changes inside the attempt directory, with the message `Attempt <directory>/<attempt>`.

## Maintenance

* To add or refresh problems, edit `PROBLEM.toml`, then run `uv run script/problem.py sync` and `uv run script/problem.py check`.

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
