# Phi4 Coaction #8

* 目标是在 Brown 的完整实现范畴中，判定原始 $\phi^4$ 规范振幅的有理线性张成 $V$ 是否满足 $\Delta_L V\subseteq\mathcal O(C_{0,0})\otimes V$。
* 路线从两个标架共同保留的最小子商入手，研究全圈限制、纯商的轨道和实现轨道所需的图关系。
* 状态为在研。本端为 `atlas-8`，Lacia，启动时间 2026-12-11 18:39 PST（2026-12-12 02:39 UTC）。
* 当前结果为全圈 $W_7\mathcal{FP}_{0,0}^{\mathfrak m}=\mathbb Q\oplus\mathbb Q\zeta^{\mathfrak m}(3)$、所有奇单 zeta 的规范图代表、单值动机多重 zeta 至通常权二十的物理表示、六圈以内全图和十四圈以内三外点族的完整闭性。另已在八圈模图的标架周期中检测到 K3 轨道。一般图仍未解决。所有新证明均待独立复核。

## 入口

[题面](../../problem.md) · [版本与历史](source.md)

1. [基多面体与相对实现](toric.md)给出串并联保持和全部 de Rham 类的收敛代表。
2. [面复形](face.md)在置换多面体上计算正单纯形配对并保留法向微分。
3. [全圈权四界](weight-four.md)通过对称积分消去二次对数余链的配对。另有边界抵消检查。
4. [小图的混合 Tate 上界](small.md)连同[全圈权七与四面体](weight-seven.md)给出 Brown §9.5 提出的低权等式。
5. [齐次解判据](variation.md)与[端点系数](coefficient.md)给出变分周期环中的唯一性工具。
6. [参数链图](chain.md)及[zigzag 定理](zigzag.md)给出任意圈奇单 zeta 及其乘积的规范图代表。
7. [电导换元](completion.md)直接交换删点，给出带权版和矩恒等式。
8. [三外点族](three-point.md)和[单值字递推](single-valued.md)给出任意圈的一批图的动机值。
9. [秩证书](rank.md)证明该族到十四圈及其乘积闭性、全图到五圈闭性。
10. [代数径向原函数](radial.md)、[字与端点](word-boundary.md)和[两条六圈公式](moment.md)给出权八两图的规范值及有理证书。
11. [六圈分类及闭性](six.md)合并图同构穷尽与完整余作用，给出 $V_{\le6}$ 的闭性及含非单值方向的稳定子代数。
12. [对数形式与纯成分](logarithmic.md)、[四次曲面](quartic.md)和[八圈模图](modular.md)证明 $P_{8,37}$ 的正单纯形配对在权二十四上生成二秩 $T(Y)(-11)$。

采用有限有理线性组合。只用有证据的规范提升，完整保留 Tate 特征及非 Tate 纯因子。所有圈数均可用于表示一个共轭元。
