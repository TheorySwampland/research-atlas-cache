# Attempt

在题目目录 `problem/<directory>/` 中尝试一道题，题面为其中的 `problem.md`。

启动会话时给出：

> Attempt the problem in `problem/<directory>/` following `AGENTS.md`.

## Directory

每次尝试在 `attempt/` 下新开一个目录，名称为 `<yyyymmdd>-<approach>`：日期为开始当天，`<approach>` 用几个连字符相连的英文单词概括路线。

* 入口为 `ATTEMPT.md`，其余结构按尝试的需要组织，例如 `work/` 与 `output/`。
* `ATTEMPT.md` 开头写明目标、路线、状态与一句话结论，并随进展更新；回看时据此判断尝试的价值，不必通读。

## Boundary

同一道题可能有多次尝试并行，各尝试只动自己的目录，以免互相覆盖。

* 只写本尝试的目录，`problem.md` 只读。
* 可以读同一题的其它尝试，不读写其它题目。
* 结束时只提交本尝试的目录，提交信息为 `Attempt <directory>/<attempt>`。
