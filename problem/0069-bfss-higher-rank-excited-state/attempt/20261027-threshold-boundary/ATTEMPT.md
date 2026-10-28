# BFSS threshold and core continuation

**目标：** 判定[第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 优先研究真实物理能量与全算子解离阈值之间的动力学比较；保留超自旋筛选、阈值通量、核心尾幅和完整残差接口。

**状态：** 最新为 batch 017。原问题仍未解决，没有新的高秩正能本征态或实际点谱排除区间。本批解决了 SU(3) 两条等角动量射线上的全局经典极小化，并得到完整量子态族的定量半径预算障碍。

**一句话结论：** 对三等权或四等权完整角动量，所有 SU(3) 颜色形状、位置秩、协方差各向异性与动量的经典能量下确界恰等于解离阈值，任何有限配置均严格高于它；在自然尺度上有统一一阶半径矩的量子态族，也有严格正的领先能量差。

## Source

只读源固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，本批核对 main 未变。接续第十六批 `6cfa0ab867da65aca786271f3dd3244c0ec7cf67`；初始远端基线为 `57ace64969e6f33862352ec3d7a16ea15819d31a`。只写本尝试，保留此前报告与其它目录、并发 main 的修改。

本批依赖见 [source-batch-017.json](input/source-batch-017.json)。全局经典定理不依赖量子外部阈值或本征态矩估计。量子半径预算障碍使用明确的族假设和标准半经典紧性；只有将结论解释为实际亚阈值本征态的必要条件时，才调用源单元尖锐普通旋转扇区阈值定理。

## Latest result: batch 017

报告：[batch-017.md](output/batch-017.md)。证明：[全局等角动量极小化](work/su3-global-equal-angular-minimum.md)、[量子半径预算障碍](work/su3-equal-angular-quantum-escape.md)。

在原始规范化下，对完整角动量及 Gauss 约束，有

\[
\boxed{\begin{aligned}
\inf H_B\big|_{(J,J,J,0)}&=3\,2^{-2/3}J^{4/3},\\
\inf H_B\big|_{(J,J,J,J)}&=9\,2^{-4/3}J^{4/3}.
\end{aligned}}
\]

每个有限相空间配置都严格高于相应下确界；显式 SU(2)+1 分离序列逼近它。新的证明覆盖所有颜色方向、所有协方差各向异性、位置秩直到八，以及所有兼容动量，不再局限于秩四或某个旋转 ansatz。

关键步骤是完整角动量下的逆 Lyapunov 动能极小化、Cayley--Hamilton 协方差下界在本征值合并下的单调性，以及三/四个有效半径的全局标量不等式。它们把上一批留下的“强各向异性或更高位置秩是否可以绕过障碍”在这两条射线上一并解决。

令 \(e_3=3\,2^{-2/3}\)、\(e_4=9\,2^{-4/3}\)。在每个有界自然尺度区域 \(|X|\le RJ^{1/3}\)，经典能量还有显式正差

\[
H_B\ge e_m\min\{\beta_m,(1+1/(8R^2))^{2/3}\}J^{4/3},
\qquad \beta_3=(27/16)^{1/3},\quad\beta_4=(32/27)^{1/3}.
\]

进一步，对完整物理量子最高权态，若普通 Spin(9) 标签趋向对应等权射线，且

\[
k^{-1/3}\langle |X|\rangle\le C\quad(C\ge1),
\]

则完整能量满足

\[
\liminf\frac{q_3[\Psi_k]}{k^{4/3}}
\ge e_m+\frac{e_m}{2}\left[\left(1+\frac1{32C^2}\right)^{2/3}-1\right]>e_m.
\]

完整 Yukawa 项通过实际一阶矩估计为次领先项，没有被删除；半经典测度保留整个角动量张量，而非仅四个 Cartan 期望或 Casimir。

在继承的尖锐全算子普通扇区阈值渐近下，这意味着：若这两条射线上确有亚阈值本征态族，其 \(k^{-1/3}\langle |X|\rangle\) 必须趋于无穷。这里证明的是一阶半径矩发散，**不是**全部概率质量逃逸，也不是量子无本征态定理。

**边界：** 没有覆盖任意不等角动量、其它颜色秩、固定角动量下的径向高激发，或次领先量子束缚。新的正差只针对具有明确统一自然尺度半径预算的态族。没有构造新的本征态，也没有用一个经典定理替代量子谱证明。

## Research priority

这两条等角动量射线上的紧核心领先项搜索不再通过改变颜色嵌入、增加位置方向或增强协方差各向异性来推进：这些自由度已被全局定理覆盖。后续应聚焦不等角动量射线，或具有第二分离尺度的真正量子机制，并完整控制快模、角动量、度量及物理余项。阈值领先项相等不能决定次领先束缚的符号。

第十五批有限权重阈值和此前检测接口继续有效；完整物理源补空间、核心尾幅与允许阈值通量仍是独立动力学缺口。

## Earlier result: batch 016

[第十六批](output/batch-016.md)的[协方差恒等式](work/su3-quartic-core-geometry.md)与[实际四平面量子试探](work/su3-four-plane-quantum-trial.md)保持原样。它得到所有各向同性秩四颜色形状的尖锐核心系数 \(3\,2^{1/3}\)，并构造量子族达到该系数；其试探/解离阈值比为 \(2^{5/3}/3>1\)。第十七批不是重算这个族，而是推进到两条射线上的全配置经典极小化与新的完整量子必要条件。

## Earlier result

[第十五批](output/batch-015.md)的[颜色平均阈值](work/su2-color-averaged-threshold.md)给出全显式 SU(2) 子扇区下界，并在源外部定理下转为 SU(3) 高超自旋的正本质谱下界。

[第十四批](output/batch-014.md)及[变分缺口](work/variational-threshold-gap.md)明确非循环动力学上界任务。[第十三批](output/batch-013.md)的[形式域核心](work/superspin-filter-core.md)和[有限传播预滤波](work/finite-propagation-prefilter.md)保留；[第十一批](output/batch-011.md)、[第十二批](output/batch-012.md)的图核心与非循环性警示不改写。

[第十批](output/batch-010.md)：[局部超自旋筛选](work/local-superspin-filter.md)、[完整能量 Gram](work/filtered-binding-form.md)，保留 32/34/36 层完整输出区别。[第九批](output/batch-009.md)：[完整超荷匹配](work/complete-charge-matching.md)、[匹配束缚证书](work/multiplet-binding-certificate.md)。

[第八批](output/batch-008.md)：[空间双侧界](work/spatial-charge-enclosure.md)、[固定半径排除](work/finite-radius-charge-exclusion.md)。[第七批](output/batch-007.md)：[占据局域化](work/charge-occupation-localization.md)、[紧性残差](work/compact-charge-certificate.md)、完整 Yukawa 界。

[第六批](output/batch-006.md)：[点谱检测](work/complete-hermite-atom-detector.md)、[Hamiltonian 全残差](work/hermite-full-residual.md)；历史 Gaussian 列不是本征态。[第五批](output/batch-005.md)：[固定准备能量选择](work/frozen-preparation-energy-selection.md)，不覆盖被舍弃方向。

[第四批](output/batch-004.md)：[零平均辐射](work/zero-average-radiation.md)、[物理比较分解](work/physical-comparison-leakage.md)。[第三批](output/batch-003.md)：[阈值超自旋选择](work/threshold-superspin-selection.md)。[第二批](output/batch-002.md)：[谱计数](work/gauge-capture-asymptotic.md)、[超荷通量](work/threshold-charge-flux.md)、[核心残差](work/core-incidence-certificate.md)。

[首批](output/batch-001.md)：[临界通量](work/threshold-aperture.md)、[核心谱系数](work/core-incidence.md)、[规范捕获](work/symmetry-route.md)、[旧立方体辐射下界](work/radiation-response-floor.md)。原始高秩正点谱问题尚未解决。

## Evidence

本批为解析探索，没有数值算例、搜索、量子对角化、新研究脚本、独立复核或机器证明。仅对新推导作必要的内部检查：全角动量方向极小化、零协方差本征值、所有被省略的位置行、合并不等式、标量端点符号、完整角动量测度支撑及一阶矩发散的正确含义。旧证明、报告、脚本与输出不改写。

## Branch maintenance

旧临时分支删除未执行，既有[待清单](output/branch-cleanup-pending.json)与[租约脚本](script/cleanup-branch.sh)保留。当前连接仍无分支删除动作，容器仍无 gh 或可用的 github.com 名称解析。以 main 预期 SHA 发布本批，不新增临时分支，不宣称已完成旧分支清理。
