# Problem Maintenance

设计者维护题目目录，使其跟随 [Physics Atlas](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang)。题目登记在 `PROBLEM.toml`，题面快照与视图由 `script/problem.py` 生成，用法见 `--help`。

快照把原文的相对链接换成 Atlas 同一提交的地址，把 `PROBLEM.toml` 中 `moved` 所列的旧仓库地址换成新地址，其余逐字一致。别处记录了哈希的快照在登记中标为 `verbatim`，保留原文。

改动登记后，或有新尝试后，运行 `sync`，`check` 通过后提交；研究者不改 `PROBLEM.out.md`，所以新尝试的计数由设计者同步。

## Register

新题在 `PROBLEM.toml` 中登记一条。

* 目录名为四位补零的 ID 加 Atlas 的 slug，其中的复数改为单数；专名和不可数名词不改。

## Refresh

Atlas 改动题面后，判断是否更新对应题目的 `commit`。

* 刷新后已有尝试与新题面不再对应，所以只在题意有变化时刷新，并在提交信息中注明。
