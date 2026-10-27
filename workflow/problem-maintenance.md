# Problem Maintenance

设计者按 [Physics Atlas](https://github.com/yuriever/theoretical-physics-research-atlas) 维护题目目录。题目登记在 `PROBLEM.toml`，脚本为 `script/problem.py`，用法见 `--help`。

## Registration

每道题在 `PROBLEM.toml` 中登记一条，题面快照取自所记的 Atlas 提交。

* 目录名为四位补零的 ID 加 Atlas 文件名的 slug，规则复数改为单数，如 `0069-bfss-higher-rank-excited-state`。
* 标题取 Atlas 文件的一级标题，去掉编号。

## Refresh

Atlas 修改题面后，按需刷新对应题目。

* 在本地 Atlas 中用 `git log <commit>..origin/main -- research/problems` 找出改动的题目，更新其 `commit`。
* 已有尝试基于旧题面，在提交信息中注明。

## Update

改动 `PROBLEM.toml` 后，或有新尝试后，先运行 `sync` 再运行 `check`，提交 `PROBLEM.toml`、`PROBLEM.out.md` 与改动的题目目录。

* 研究者不改 `PROBLEM.out.md`，所以有新尝试后 `check` 会报告它过期，由设计者同步。
