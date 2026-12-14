# 三维临界 Ising 的固定点抵消与全格距唯一性

* **目标**　证明 [Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。三维立方格、最近邻单位耦合、精确临界、零场、无限体积自由态固定。求一个正归一化使磁化场沿全部正格距依律和全部混合矩收敛到非零场，并使任意正归一化的任何非零弱子列极限只差一个正常数。无纯幂振幅要求。
* **路线**　接续[投影相对熵](../20261213-bridge-entropy/work/entropic.md)，保留应力点源与真实长度的差波，考察双向预解响应和固定点的精确抵消。
* **状态**　2026-12-14 开始，C 未解。纸面研究，前序结果按各自的假设调用，未做 Lean 核验。
* **一句话结论**　全部换向响应由单位预解差的一条有权能量曲线给出，反向短步有正下盖。零双迹回归须由同一枚差波在固定短长度带内支付一笔严格正的能量，尚缺排除此项的上界。

## 结果

1. [换向响应 (1)–(9)](work/response.md) 先在单条切线上得到精确式。反例的端点平衡测度可以有无穷质量。在该测度上，单曲线的两端同时决定两个正定核。普通槽比临界半次指数多一幂余量，质量槽却有严格正的半次首项。两核合起来的尺度差平方只在没有残差时取零。还留有无量纲的有号补偿。
2. [一阶矩 (1)–(5)](work/moment.md) 算出质量槽的下一项。若 [02 双迹表](../20261211-ising-c4-02-entropy/beam/table.md) 消失，这一项精确为零。以 $r$ 表真长度，$w=e^{-r}\zeta-A_1 C_1$，则 $y=\sqrt r e^{r/2}w$ 的质量能量和 $r>1$ 上的正费用只能由 $r<1$ 上的负项抵消。在 [零双迹回归 (Z+)](../20261213-bridge-entropy/work/return.md) 的概率上有共同的紧带下盖。

## 依赖与恢复点

* 题面见 [#13](../../problem.md)，起点见[前一轮入口](../20261213-bridge-entropy/ATTEMPT.md)。主线依赖 [03 余弦变分](../20261211-ising-c4-03-even-channel/ray/neumann.md)、[图传递](../20261211-conformal-locality/ray/transfer.md)、[全偶首项](../20261211-ising-c4-02-entropy/tile/even.md)、[端点平衡](../20261211-ising-c4-02-entropy/balance/return.md)与[单余弦比较](../20261211-conformal-locality/ray/single.md)。从切线集合回 C 仍需[原格消漂移](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)等候选上游。
* [旧稿 (7)](../20261213-bridge-entropy/work/entropic.md) 已限制长步乘法。新响应式中的有利方向不能直接换成所需的长步，见 (3)、(6)、(9)。下一步检验能否由同一条曲线的谱正性与真实支撑将一阶矩严格定号。双迹一般分支必须保留 $A_1$ 权。
* 另已核对[三盘差](../20261212-ising-11-scale-rigidity/cone/chord.md)、[相切盘条件](../20261211-ising-c4-07-radial-comparison/cone/ball.md)和[错开探针失读](../20261213-bridge-entropy/work/corner.md)。[远端截锥增量稿](https://github.com/ACACIA0047/research-atlas-cache/blob/eed7d28fa94814eac9f6610fff0a7ad37f345197/problem/0013-three-dimensional-ising-limit/attempt/20261213-bridge-entropy/work/rgplus.md)只读核对，见其 (1)、(4)、(5) 的移动切线与四分之一次幂条件。当前推导不把该上界当作已证输入。
