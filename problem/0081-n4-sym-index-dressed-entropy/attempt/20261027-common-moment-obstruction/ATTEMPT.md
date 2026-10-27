# Attempt

- **目标：** 判定第 81 题原始带符号 SU(N) 超共形指数的局部系数窗口熵是否在整个指定区域等于 dressed 黑洞熵。
- **路线：** 从完整 signed 系数出发，剔除不能承载二次熵的真实贡献；用整数多项式 Newton 秩核组织剩余的宏观秩合并，保留原标量高斯范数作为下界目标。
- **状态：** 第十三批解析推导完成。已排除 x=1 的整个极点主部，包括 O(N) 深层，并完成全源有限 Newton 秩分解及熵/范数不变性。目标熵等式仍未解决。
- **一句话结论：** 完整无相位标量极点只有 exp[O(N log N)] 的系数增长；它与任意 o(N) 个低 Newton 秩层均可整体删除，而不改变原始窗口上下熵及实际高斯范数的正压力。

## Entry

开始日期：2026-10-27。本批日期：2026-10-28。仅写当前尝试目录；[problem.md](../../problem.md) 只读。源仓库 `ACACIA0047/n4-sym-superconformal-index` 只读，解析输入固定于 `fa83ee2114784bf15feb4deebdc192b9a7d71d37`。本批从目标 main 的 `7e2dbfe7365168624ff4d9e84fc2d619643259ad` 接续，发布时保留并行工作。

优先阅读 [第十三批报告](output/thirteenth-continuation.md)、[完整单位根极点消除](work/unit-scalar-pole-elimination.md)、[Newton 秩分解](work/newton-rank-assembly.md)、[熵与局域化范数转移](work/newton-macroscopic-entropy.md) 及 [来源和研究决策](work/newton-unit-pole-source.md)。

## Current result

令 P_N=D_N I_SU(N)，D_N=prod_{j=2}^N(1-x^j)。本批不再只看浅层主部：对 x=1 的全部 N−1 个可能极点层，原始标量和横向电荷在 O(N²) 范围内的完整系数范数均为 exp[O(N log N)]。因此整个主部可以删除，原题 s_- 与 s_+ 完全不变。

关键是独立模式记账中的精确消失阶。包含 r 次源插入的归一化系数 T_{N,nu}(x) 是多项式，并满足
\[
 T_{N,\nu}(x)=(1-x)^r Q_{N,\nu}(x),\qquad
 \max_{0\le x\le1}|Q_{N,\nu}(x)|
 \le N^{2r}/\prod_m\nu_m!.
\]
这来自正的纯标量参考测度，不是假设完整物理指数为正。多项式次数和 Markov 导数不等式控制全部正规导数；原 SU 分母、所有源模式及 q=xuv/p 均保留。上一批在最深 x=1 层的有效秩为 O(N)，无法使用浅层定理；这个缺口已被新机制闭合。

另有完整、有限的 Newton 秩恒等式
\[
 \mathcal I_{SU(N)}=(1-x)\sum_{\ell=0}^{N}
                          B_\ell/(x;x)_{N-\ell}.
\]
每个 B_ell 是秩无关的、已带符号合并的核；在每个原始横向系数上，它是 x 的整数多项式，且 H<ell 时为零。定义中的所有标量分母都已精确抵消，不是仅在某个根单位附近的展开。删除 ell<J 层后，剩余标量分母至多为 D_{N-J}。

若 J_N=o(N)，完整低秩数组的系数范数为 exp[o(N²)]，包括其正则与极点部分。还可先保留 ell≥delta N 的宏观秩和，在规定的秩/窗口极限之后令 delta→0，精确恢复原始上下熵；不假设这些 signed 余项随 delta 单调。

## Direct connection to the lower-bound target

两个消除步骤可同时实施，且明确控制重叠项：
\[
 \widehat R_{N,J}=(1-\operatorname{PP}_{x=1})
 \left(\mathcal I_{SU(N)}-\sum_{\ell<J}B_\ell/D_{N-\ell}\right).
\]
J_N=o(N) 时，它与原指数具有相同的原始上下窗口率。对任意紧的正高斯强度、有限中心及严格横向化学势域，两者的 actual signed 高斯平方范数正压力也一致。这一结论控制完整电荷尾部，并非只比较有限窗口。

因此第九批在正目标压力下的范数下界与方向上切线判据可以改在该余项上证明。未声称可能为负的原始 Gaussian 压力在所有参数处都相等。

## Scope

本批直接作用于原始 signed 系数，不是总变差变分值。它排除了整个 x=1 极点作为正二次熵来源，而不仅是固定深度或低有效秩层。剩余标量奇性位于非平凡根单位，正则多项式部分仍须保留；熵贡献所需的 Newton 秩必须宏观化。

**这些剩余项的匹配渐近尚未建立。** B_ell 不是正项分解，不能从单个宏观核的范数推出它们合并后的下界。也没有把 x=1 的源插入消失阶自动推广到一般根单位。原始引力熵等式仍未证明或反驳。

## Research record

本批为解析推导，没有新增数值界优化、采样算例、旧证书复跑或独立复核任务。经典 Newton/Euler 插值、分拆恒等式与 Markov 不等式均明确归源；原有限头迹作为上游输入保留。新增推导内部检查限于归一化、插入次数与横向阶的区别、分母极点阶数、重叠扣除及 Gaussian 正压力限定。不声称形式化验证或外部独立复核。

## History

[第十二批](output/twelfth-continuation.md) 的一般根单位降秩与浅层消除保持原样；本批在 x=1 进一步移除了其有效秩限制。

[第十一批](output/eleventh-continuation.md) 的电荷插值和 signed 范数下界证书仍可用于真正具有目标指数幅度且余项受控的贡献，但物理输入尚缺。[第九批](output/ninth-continuation.md) 继续提供最终原始系数转移判据。[第十批](output/tenth-continuation.md) 的无极点轮廓压力与 [第八批](output/eighth-continuation.md) 的凸纤维定理仍按各自适用域保存，没有改称为 signed 下界。

[累计报告](output/report.md)、[第三批](output/signed-continuation.md)、[第四批](output/fourth-continuation.md)、[第五批](output/fifth-continuation.md)、[第六批](output/sixth-continuation.md) 与 [第七批](output/seventh-continuation.md) 的既有证明和程序不变。

## Continuation

重点转向宏观 Newton 核的完整带符号合并，以及非平凡标量根单位/正则部分如何产生目标范数下压力。x=1 的完整极点与 sublinear Newton 层已经可整体剔除，无需继续为它们增加算例或优化常数。任何下一步下界仍须来自实际 signed 余项，并保持原四电荷定位及全部整数秩。
