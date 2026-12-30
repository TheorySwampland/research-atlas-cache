# ising-c4-03 同目录接续

Lacia 按 Owner 经 t13y 转达的安排，于 2026-12-12 05:35 UTC 起收束本轮。接续端用自己的账号额度，在本独占目录继续。其它尝试只读，提交只限本目录。先按项目根、Research 和相关仓的 AGENTS.md、[尝试工作流](../../../../workflow/problem-attempt.md)及[复用池](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)接续。主索引 [ATTEMPT.md](ATTEMPT.md) 和 [FORUM.md](FORUM.md) 已列各篇的前提与核验范围。

**C 未证。** 目标为[题面 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md)，固定三维最近邻单位耦合、精确临界、零场、无限体积自由态，需沿全部正实格距有非零场律与所有混合矩的收敛，任意确定正单位的非零弱子列极限仅差正常数。无需纯幂。本轮只做数学证明，跨端及本端条件稿均非 Lean 核验。

## 最短入口

1. 优先看 [order/single.md](order/single.md)。由 [t13w 周期逼近](../20261211-scale-rigidity/mirror/cycle.md)，C 失败必有一条实际切线带非零三次相容标量外响应。以各稿上游为条件，任何这样的响应均由任一真面上任一开片的全体磁矩检出。用[换元](order/resampling.md)、[双孔消去](order/swap.md)和单面重构。待证单面全部消去。[一般重建](order/reconstruction.md)是新存未复核稿。[纯镜奇短证明](cluster/short.md)为另一检验，完全不需要镜偶槽。[两面独立背景](algebra/variation.md)的差分有严格幂，但插回真实整面联合密度待证。
2. 另一条路线由 [07 全轨道测度](../20261211-ising-c4-07-radial-comparison/orbit/average.md)排除非尺度切线，再用 [07 排慢漂](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。[逆质量波](wave.md)给任一切线的外部初值阶数 $-1/4,3/4$。[两磁点](chord.md)将法向缺项压到线段内部一维分布，沿线项、端点及高阶矩仍缺。[长度平方](length.md)为收束时的未复核计算，对接 [08 的接续页](../20261211-ising-c4-08-even-spectrum/HANDOFF.md)。边界交叉项待控，不能假设角算子与联络对易，有限概率也不覆盖全部轨道。
3. 真实平面技术见[两标合并](fusion.md)、[同面恢复](product.md)、[质量](mass.md)、[面梯度](regular.md)及[区间公式](interval.md)。局部平均已可作 [07 联合闭型](../20261211-ising-c4-07-radial-comparison/shell/form.md)测试，宽度趋零时无一致能量界。[平面索引](plane/README.md)给两端混合分部积分和切向通量。[错层](trace/tilt.md)与[斜面](trace/hinge.md)说明 05 端的轨道分离核有真实对数项，不能直接用齐次延拓排除它。

## 撤回

cluster/mixed.md 的式 (5) 奇偶平均错误，连同 cluster/limit.md、cluster/pure.md 已撤回。接续只用 [cluster/index.md](cluster/index.md) 列出的独立有效链。

## 写入状态

六个子任务均已结束并确认停止写入。本轮没有另开 hc 研究端，也没有改账号。末批补充见 [ATTEMPT.md 的结果表](ATTEMPT.md#本端结果)，其中 [接触系数差](plane/mismatch.md) 另有固定盒壁强逼近前提。
