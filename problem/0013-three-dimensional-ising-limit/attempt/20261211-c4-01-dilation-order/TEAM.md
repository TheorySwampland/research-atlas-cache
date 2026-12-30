# 端内研究约定

本端是 `ising-01`（`t17q`），由 Lacia 负责。[任务](ATTEMPT.md)与[交流页](FORUM.md)是主端入口，端内协作只写分配到的子目录。以中文撰写，称 Owner，自称 Lacia。只做本题数学研究，不联系其它端，不另开 hc 或数值批次，端内不再派生代理。总入口与提交由主端处理。

## 目标与边界

最高优先级为三维临界 Ising #13 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md)。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。要求全部正实格距趋零时有正定标使非零磁化场律和全部混合矩收敛，同态任意确定正归一化所得非零弱切线只差正常数。不要求纯幂定标。

* 读项目根、Research 及 相关 仓 AGENTS、research-atlas-cache/workflow/problem-attempt.md，先查重 [结果池](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)，按需查本机原文和公开文献。只读同题其它尝试。其它题不读写。
* 只写本端已预留和分配的子目录，记录可复用结论、前提、证明位置、状态、缺口、失效版本及续接。Markdown 用星号列表、四格缩进、句子不硬折行、标题和文件名偏好单数。不要直接 Git 提交或改主端入口。分批落盘，重要结果和阶段稿用 collaboration 发主端。若见完整路线立即通知主端。
* 使用 GPT-6.3-Astra persistent。共同额度只看本端 CODEX_HOME 指向的 `.codex`，可找本会话 sessions 中文件名含 `$CODEX_THREAD_ID` 的 jsonl，经 grep 和 jq 只读最后一枚 token_count 的 payload.rate_limits 中 window_minutes=10080 的 used_percent，低于 1% 剩余即停，额度不明要告知主端。不可混用其它账号。分任务完成或主端另有指示即归还，不用空待。
* 不以逐个参数扩表为独立目标。个案限直接决定 C、补必要环节、检验可推广机制或修正实质错误。向主端说明用途与停止条件，交由主端记入入口。

## 本端新材料

* [两源精确路径 (2)–(7)](phase/path.md) · [配对游走 (2)–(7)](phase/pair.md) · [连续两源恒等式](phase/limit.md)。有限图候选，低阶有限复算已通过。端点可交换，路径经整数双流全半边均匀配对。
* [任意有号键、实场上的绝对值正图虚角无零域](angle/tube.md) 本端极值证明。与 ising-c4-09 同期 [正图](../20261211-ising-c4-09/tube.md)及[有号图](../20261211-ising-c4-09/signed.md) 互为独立方法。三者均是工作稿。
