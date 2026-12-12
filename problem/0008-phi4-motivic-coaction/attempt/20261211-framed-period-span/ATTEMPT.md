# Phi4 Coaction #8

* 目标是在 Brown 的完整实现范畴中，判定原始 $\phi^4$ 规范振幅的有理线性张成 $V$ 是否满足 $\Delta_L V\subseteq\mathcal O(C_{0,0})\otimes V$。
* 路线从两个标架共同保留的最小子商入手，研究全圈限制、纯商的轨道和实现轨道所需的图关系。
* 状态为在研。本端为 `atlas-8`，Lacia，启动时间 2026-12-11 18:39 PST（2026-12-12 02:39 UTC）。
* 当前结论包括全圈 $W_7\mathcal{FP}_{0,0}^{\mathfrak m}=\mathbb Q\oplus\mathbb Q\zeta^{\mathfrak m}(3)$ 及任意圈 zigzag 的规范提升，从而所有奇单 zeta 生成的稳定子代数都在 $V$ 内。两项均为本次证明稿，待独立复核。一般闭性仍待证。

## 入口

[题面](../../problem.md) · [版本与历史](source.md)

1. [基多面体与相对实现](toric.md)给出串并联保持和全部 de Rham 类的收敛代表。
2. [面复形](face.md)在置换多面体上计算正单纯形配对并保留法向微分。
3. [全圈权四界](weight-four.md)通过对称积分消去二次对数余链的配对。另有边界抵消检查。
4. [小图的混合 Tate 上界](small.md)连同[全圈权七与四面体](weight-seven.md)给出 Brown §9.5 提出的低权等式。
5. [齐次解判据](variation.md)与[端点系数](coefficient.md)给出变分周期环中的唯一性工具。
6. [参数链图](chain.md)及[zigzag 定理](zigzag.md)给出任意圈奇单 zeta 及其乘积的规范图代表。

采用有限有理线性组合。只用有证据的规范提升，完整保留 Tate 特征及非 Tate 纯因子。所有圈数均可用于表示一个共轭元。
