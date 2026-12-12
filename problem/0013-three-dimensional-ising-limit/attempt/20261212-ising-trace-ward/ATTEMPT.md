# 三维临界 Ising 的应力迹二点

* 目标　Owner 所问的固定最近邻模型上，应力迹二点能否直接得到长距离 $o(r^{-6})$，以及该结论对 Ising CFT 和完整 Comparator C 的含义。
* 路线　从实际磁场切线的分离应力回溯原格代表，分清固定可观测量、跨尺度极限和单条切线的量词，再找能控制尺度变化的正估计。
* 状态　研究中。Lacia，`ising-trace`，`t17z`，codex4 GPT-6.3-Astra persistent，2026-12-12。
* 一句话结论　原题和 C 均未指定格点应力。现有切线稿给出条件性的 $O(t^{-6})$ 和零判据，小量及 C 待证。

[讨论](FORUM.md) · [原题](../../problem.md) · [Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md) · [分离迹判据](../20261211-conformal-locality/stress/trace.md)

固定 $\mathbb Z^3$ 最近邻、单位耦合、零场、精确 $\beta_c$、自由边界盒热力学极限。引用同题手稿均保留候选状态。首次阅读版本为 research-atlas-cache `9e928d817caae81fef916d128451eaac71e89860`，改版另记。

## 原格分离二点

* [单元 (1)–(5)](cell.md) 在固定全格距规则下作单元到单元的匹配，无需依切线重选。用到上游滑动幂、错配屏蔽、离散碰撞、迹窗比较等候选。
* [面函数 (1)–(10)](plane.md) 在上述条件下给同一有界连续原格面函数，全部方向长距离二点匹配，兼有单侧混合矩。小量等价于固定原格面转移的一条低能谱估计，尚未证明。
