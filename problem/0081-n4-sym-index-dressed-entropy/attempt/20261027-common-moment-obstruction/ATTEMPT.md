# Attempt

- **目标：** 判定第 81 题原始带符号 SU(N) 超共形指数的局部系数窗口熵是否在整个指定区域等于 dressed 黑洞熵。
- **路线：** 以完整带符号系数为对象，利用有限费米子迹的精确秩结构分解标量极点；排除不能承载二次熵的已合并贡献，集中研究宏观有效秩主部及正则余项。
- **状态：** 第十二批解析推导完成。得到原模型的根单位降秩恒等式、完整最高极点系数，以及删除浅层主部后原始上下窗口熵严格不变的定理。目标熵等式仍未解决。
- **一句话结论：** 正规深度 s、根阶 k 的完整主部由有效秩 r+ks 控制；有效秩为 o(N) 的整批极点贡献只有次二次增长，可从原始系数数组中删除而不改变任何固定目标的窗口上下熵率。

## Entry

开始日期：2026-10-27。本批日期：2026-10-28。只写当前尝试目录；[problem.md](../../problem.md) 只读。源仓库 `ACACIA0047/n4-sym-superconformal-index` 只读，证明输入固定于 `fa83ee2114784bf15feb4deebdc192b9a7d71d37`。本批起始读取的目标 main 为 `4b924fac5da773c8acbb316e1d97616898276211`；上一批本尝试提交为 `5f065f1609d3eef276ce22e019feda6a4a176b57`。发布保留并行提交。

优先阅读 [第十二批报告](output/twelfth-continuation.md)、[精确根单位降秩](work/cyclotomic-rank-descent.md)、[浅层熵消除定理](work/cyclotomic-shallow-entropy.md) 与 [来源及研究决策](work/cyclotomic-source.md)。

## Current result

对完整标量归一化分子
\[
\mathscr P_N=\prod_{j=2}^N(1-x^j)\mathcal I_{SU(N)},
\]
上游有限头迹推出：每个横向截断 H≤K 上，秩依赖是 x^N 的次数至多 K 的多项式。因此
\[
(1-x^k)^j\mid\Delta_k^j\mathscr P_N.
\]
若 N=qk+r、0≤r<k，则在任意本原 k 次根单位处，深度 s 的完整正规 jet 恰由不超过 r+ks 的秩决定；这不是低阶源近似。原始 q=xuv/p、全源、完整带符号组装与一次 SU 修正全部保留。

最高极点的系数也已精确求出。对 k≥2，在 z=1-x/ζ 坐标中为
\[
[z^{-q}]\mathcal I_{SU(N)}(\zeta(1-z))
=\mathcal I_r^{\mathrm{ext}}(\zeta)/(q!k^{2q}).
\]
辅助秩零是明确的代数因子，秩一为一；在 x=1，最高 SU 极点阶数是 N−1，系数为 1/N!，不含横向带电项。

精确保留纯标量配分函数后，低有效秩数组的系数范数代价为
\[
O\bigl(R\log[(R+2)(K+1)]+R^{2/3}(K+1)^{2/3}\bigr).
\]
结合原始分母，证明二次电荷范围内，R=max(2,r+ks)=o(N) 的最高 s+1 层主部范数为 exp(o(N²))。固定根单位处任意 o(N) 个最奇异 Laurent 层均在此范围；变动根阶时必须保留 r=N mod k 的作用。

进一步，删除任意统一满足上述条件的整批根单位主部后，原题的两个局部窗口率 s₋、s₊ 都完全不变。该结论直接作用于原始 signed 系数，保持所有整数秩、窗口中的加一和先取秩极限再缩窗的次序，无需先假设熵极限存在。

## Scope

找到的最高标量极点是完整合并且形式上非零的贡献，但本批同时证明：在低有效秩范围内，它不能提供所缺的正二次熵下界。这一机制明确排除了仅用最奇异浅层留数完成 dressed 熵的路线，不是否定整个熵命题。

剩余部分包括宏观有效秩的主部（可来自宏观余秩或宏观正规深度）及标量有理式的正则多项式部分。本批没有估计它们的匹配熵，没有建立全四 fugacity 物理鞍点或高斯局域化范数的目标下界。

## Research record

推导为解析性的，没有新增数值优化、采样算例、旧证书复跑或独立复核任务。只对新增秩代数、两项根单位归一化因子、完整标量积分及极限顺序作内部推导检查；不声称形式化验证或外部独立复核。完整有限头迹及其源支持范围作为明确的上游已证输入，未归为本批新发现。

## History

[第十一批](output/eleventh-continuation.md) 的原电荷插值与 [范数下界证书](work/coefficient-detector-lower-bound.md) 保留，但仍需具有目标指数幅度的完整物理贡献。本批的非零标量顶层不足以充当那个输入。

[第九批](output/ninth-continuation.md) 的标量高斯充分判据、[精确滤波](work/scalar-gaussian-transform.md) 与几何暴露保留，实际下压力及方向上切线条件仍未证明。[第十批](output/tenth-continuation.md) 的无极点域轮廓压力和 [第八批](output/eighth-continuation.md) 的凸纤维结果仍按原适用域保留，未被改称为带符号下界。

[累计报告](output/report.md)、[第三批](output/signed-continuation.md)、[第四批](output/fourth-continuation.md)、[第五批](output/fifth-continuation.md)、[第六批](output/sixth-continuation.md) 与 [第七批](output/seventh-continuation.md) 的文件均未修改。

## Continuation

原始全区域熵等式仍未证明或反驳。下一项实质任务是控制 r+ks 与 N 同阶时的完整有限差分合并，以及正则多项式余项的原始系数。浅层主部已经可按定理整体移除，无需继续反复计算其例子或提高其数值界。任何下界仍须来自完整 signed 贡献，而不是总变差或单个未合并标签。
