# 标记桥与磁端点

**目标**　固定三维立方格点、最近邻单位耦合、精确临界、零场、无限体积自由态的 [Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。须沿全部正格距有非零场律与混合矩极限，并使任意正单位下的非零弱子列极限仅差一个正倍数。这里是[本端](../ATTEMPT.md)的独立子目录。

**状态**　候选数学推导。已手查本目录等式的系数、两种面标记的用途及强弱极限，所引上游未整链核验，无形式化结果。C 待证。按[结果池](../../../../../../research-discussion/zoo/ising/result.md)检索，上游用本端 [跳跃](../mirror/jump.md) 及 [联合入域](../mirror/domain.md)（至 d9a4bd23），07 端 [闭型](../../20261211-ising-c4-07-radial-comparison/shell/form.md) 和 [磁点入口](../../20261211-ising-c4-07-radial-comparison/shell/entrance.md)（e8b92bb7），[传递](../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)（55a268a6），另有各页列明的依赖。

## 可复用结论

* [能量迹 (1)–(4)](trace.md)　一次标记 $q=\pi M_1$ 虽与联合半群的基础测度 $\mu=\pi M_2$ 互奇异，却有齐次能量迹。任意面磁柱 $F$ 的磁梯度乘 $q$ 是联合能量对偶中的纯梯度，按联合半群传递 $t$ 正好得到物理预测 $P_t F$ 的梯度。其齐次对偶范数平方正是 $\operatorname{Var}_\pi F$。
* [任意时刻的桥 (1)–(4)](bridge.md)　两端指定在 $q$ 上，任意内部时刻指定在 $\mu$ 上，得到相容的标记 Markov 桥。按时长积分，任意两枚面磁柱的协方差化成两端偏导的配对。
* [一次跳跃 (1)–(7)](jump.md)　分离的两磁端隔开极薄层时，在归一桥下用一枚有界截断大跳即耗尽质量。对任意固定时刻表有同一均匀跳时的联合极限。给定完整内点记录和位置，任意有界端点标签的后验也有相同的联合极限。包括可能由任意细记录读出的信息。

## 未解

薄片极限比较同一条切线的不同切面。伸缩会同时改写两端。尚须比较伸缩后的磁矩，或排除 07 端[轨道稿 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)中有非零迹积分的不变测度。
