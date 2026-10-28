# BFSS threshold and core continuation

**目标：** 判定[第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 研究完整物理能量与真正解离阈值之间的动力学比较；保留超自旋筛选、阈值通量、核心尾幅和完整残差接口。

**状态：** 最新编号批次为 batch 018，其后有阈值定量刚性续篇和本次主颜色超额续篇。原问题仍未解决，没有新的高秩量子正能本征态或实际量子点谱排除区间。本次保留全部并发成果，将归一化颜色刚性推进到完整位置配置的绝对误差控制。

**一句话结论：** 主颜色四次势缺陷有精确的非负分解，主颜色耦合可由“超出尖锐解离阈值的能量”而非总能量支付；因此即使外部半径发散，近阈值配置到同一个 SU(2)+1 块结构的完整位置平方误差仍不超过 \(40\delta/q_*\)。这还不是量子通道图范数或束缚符号结论。

## Dominant-color excess continuation: 2026-10-28

报告：[主颜色超额续篇](output/continuation-dominant-color-excess.md)。证明：[正势能缺陷与绝对块结构逼近](work/su3-dominant-color-defect.md)。来源：[source-dominant-color-excess.json](input/source-dominant-color-excess.json)。远端并发发布的第十七、十八批及此前阈值刚性续篇均保留原文件，不覆盖其结论或重新归属。

将完整位置协方差对角化，写为 \(X_i=\sqrt{q_i}B_i\)、\(q_1\ge\cdots\ge q_8\ge0\)，并令 \(r=\sum_{i>1}q_i\)、\(C_i=B_i^2-I_3/3\)。对 \(q_1\ge r\)，原始 SU(3) 四次势满足精确恒等式

\[
\boxed{V_B-\Phi(q)=\frac{q_1-r}{2}\sum_{i>1}q_i\|[B_1,B_i]\|^2+
\frac32\left\|\sum_{i>1}q_i(C_i+C_1)\right\|^2.}
\]

\(\Phi\) 是此前保留颜色协方差缺陷得到的标量下界。右侧两个项均非负；等式包括完整原势，不是冻结振子、快模压缩或 Born--Oppenheimer 近似。

对于三或四个相等非零角动量 \(J\)，设 \(m=3,4\)、\(k=m-1\)、\(q_*=[J^2/(2(k-1))]^{1/3}\)，\(\delta=H_B-e_mJ^{4/3}\)。在已给出的显式小超额范围内，上式与完整非负误差预算给出

\[
\frac{q_1}{2}\sum_{i>1}q_i\|[B_1,B_i]\|^2\le2\delta,
\qquad
\left\|\sum_{i>1}q_i(C_i+C_1)\right\|^2\le\frac23\delta.
\]

此前归一化颜色的界由整个 \(H_B\) 支付，乘以发散的 \(\sqrt{q_1}\) 后不保证趋零。本次以 \(\delta\) 支付这一耦合，构造同一个重复本征值 U(1) 方向与其嵌入 su(2) 内部块，得到

\[
\boxed{\|X-\widetilde X\|_{HS}^2\le40\delta/q_*.}
\]

这是全部九个原始位置行的**绝对范数**，不是只比较归一化颜色架；被省略的其它协方差行也有显式误差。近似块元组本身未被宣称保留任意近似动量下的原角动量或 Gauss 约束。

原始完整动量还满足 \(\|P-P_{\min}\|^2\le2\delta\)，其中 \(P_{\min}\) 是在实际 \(X\) 处满足精确角动量方程的最小范数解。这个辅助解未被假定满足 Gauss 约束，也没有据此构造虚假的物理试探。

结合外部下界 \(\sqrt{q_1}\ge J/(2\sqrt\delta)\)，能量超额 \(O(J^\gamma)\)、\(\gamma<4/3\) 强制外部分离至少为 \(J^{1-\gamma/2}\) 阶，同时完整块法向误差至多为 \(J^{\gamma/2-1/3}\) 阶；相对于内部 \(J^{1/3}\) 尺度趋零。这里只陈述经典预算的严格含义，不预设量子能量修正的符号或阶数。

**边界：** 尚未控制随配置变化的颜色架导数、物理密度、Berry 连接、全部快模回馈或量子通道图范数。没有新本征态或全量子无束缚结论。下一动力学任务是把这项正势能预算与完整量子动能及费米项放在同一估计中。

## Threshold rigidity continuation: 2026-10-28

报告：[阈值定量刚性续篇](output/continuation-threshold-rigidity.md)。证明：[近极小配置的协方差与颜色刚性](work/su3-threshold-minimizer-rigidity.md)。来源：[source-threshold-rigidity.json](input/source-threshold-rigidity.json)。原报告及证明完整保留。

该续篇对等权射线给出显式小超额范围内的

\[
q_1\ge\frac{J^2}{4\delta},\qquad
q_2,\ldots,q_m=q_*+O(\sqrt\delta),\qquad
q_{m+1},\ldots,q_8=O(\delta/q_*),
\]

以及归一化颜色架接近重复本征值 U(1) 和内部 su(2) 中心化子的界。内部半径由全局 AM--GM 平方误差预算控制，而非未知局部 Hessian 常数。本次新正缺陷恒等式使用这些显式协方差范围，并加强原颜色估计；不重写其正确结论。

其加性半径差

\[
H_B\ge e_mJ^{4/3}+\min\{\Delta_mJ^{4/3},J^2/(2|X|^2)\},
\quad\Delta_3=3\,25^{1/3}/4-e_3,\quad\Delta_4=3\,2^{1/3}-e_4
\]

及量子凸下包络结论仍保留。普通等型态的最高权密度矩阵归约同时保持能量和半径，和真正普通扇区本质谱的比较保留已列明的外部来源前提。

## Latest numbered result: batch 018

报告：[batch-018.md](output/batch-018.md)。证明：[任意角动量的全局经典极小化](work/su3-global-angular-minimum.md)、[一般角动量量子半径障碍](work/su3-general-angular-quantum-escape.md)。来源：[source-batch-018.json](input/source-batch-018.json)。这些并发发布的文件不作修改。

对任意完整空间角动量斜奇异参数 \(a\ge b\ge c\ge d\ge0\)，完整 Gauss 约束下

\[
\boxed{\inf H_B=F(b,c,d).}
\]

该结论覆盖全部颜色形状、位置秩、协方差各向异性与兼容动量。\(F\) 是完整 SU(2) 子系统的经典最小能量，也为最低 \(2+1\) 解离下确界。非零角动量时任何有限配置均严格高于该数，显式分离序列逼近它；零角动量时对易位置、零动量可达到零。

不等权证明保留逆 Lyapunov 方程中重合乘子的整个块，以实—复协方差主序同时控制动能和势下界，再用调和半径 \(h=xy/(x+y)\) 关闭全局比较。不能直接把等权反向配对公式冒充不等权公式。

对 \(a>b\)、\(c>0\)，还给出

\[
H_B\ge F(b,c,d)+\frac{a^2-b^2}{2|X|^2}.
\]

这是相空间不等式，不是把非对易角动量生成元直接代入的量子算子不等式。在明确的一阶缩放半径预算 \(C\) 下，完整量子最高权态族有相应领先差至少 \((a^2-b^2)/(2C^2)\)；并列权重则由有限半径严格经典差给出正的领先差。完整 Yukawa 项与全部角动量及 Gauss 约束均保留。

在源单元尖锐的**全算子普通旋转扇区**阈值渐近前提下，任意固定 \(c>0\) 射线上的亚阈值本征态族若存在，其 \(k^{-1/3}\langle|X|\rangle\) 必须发散。一阶矩发散不等于全部概率质量逃逸，不排除第二尺度上的量子束缚，也不等同于超自旋阈值结论。

## Source and research priority

只读源仍固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，源 main 已核对。本次以当前远端状态协调并发，只写本尝试。新正缺陷与绝对位置估计不需要量子外部定理、本征态矩常数或任何束缚态存在假设。

任意角动量的 SU(3) 领先经典紧核心路线已经由第十八批全局定理覆盖，不能再通过改变不等权比例、颜色嵌入或位置秩重复搜索同一领先束缚机制。剩余方向是非紧尺度上的真正量子次领先能量、其它嵌入点谱机制、角动量趋向零阈值边界的不同尺度或其它颜色秩。固定标签下无界径向激发也未被排除。

本次将完整块法向位置误差闭合，并未闭合量子动力学。后续须支付全部颜色架/度量导数、慢快动能耦合、费米项与补空间回馈，不能把一圈冻结行列式或经典刚性当成已知量子束缚符号。

## Earlier result

[第十七批](output/batch-017.md)：[等权全局极小值](work/su3-global-equal-angular-minimum.md)、[等权量子半径障碍](work/su3-equal-angular-quantum-escape.md)。[第十六批](output/batch-016.md)：[协方差恒等式](work/su3-quartic-core-geometry.md)、[四平面量子试探](work/su3-four-plane-quantum-trial.md)，其领先能量高于尖锐阈值。[第十五批](output/batch-015.md)：[显式有限权重阈值](work/su2-color-averaged-threshold.md)，在源全算子比较前提下用于高超自旋扇区。

[第十四批](output/batch-014.md)及[变分缺口](work/variational-threshold-gap.md)明确非循环动力学任务。[第十三批](output/batch-013.md)：[形式域核心](work/superspin-filter-core.md)、[有限传播预滤波](work/finite-propagation-prefilter.md)。[第十一批](output/batch-011.md)、[第十二批](output/batch-012.md)的图核心与非循环性边界保持原样。

[第十批](output/batch-010.md)：[局部超自旋筛选](work/local-superspin-filter.md)、[完整能量 Gram](work/filtered-binding-form.md)。[第九批](output/batch-009.md)：[完整超荷匹配](work/complete-charge-matching.md)、[匹配束缚证书](work/multiplet-binding-certificate.md)。

[第八批](output/batch-008.md)：[空间双侧界](work/spatial-charge-enclosure.md)、[固定半径排除](work/finite-radius-charge-exclusion.md)。[第七批](output/batch-007.md)：[占据局域化](work/charge-occupation-localization.md)、[紧性残差](work/compact-charge-certificate.md)、完整 Yukawa 界。

[第六批](output/batch-006.md)：[点谱检测](work/complete-hermite-atom-detector.md)、[Hamiltonian 全残差](work/hermite-full-residual.md)，历史 Gaussian 列不是本征态。[第五批](output/batch-005.md)：[能量选择](work/frozen-preparation-energy-selection.md)，不覆盖被舍弃方向。

[第四批](output/batch-004.md)：[零平均辐射](work/zero-average-radiation.md)、[物理比较分解](work/physical-comparison-leakage.md)。[第三批](output/batch-003.md)：[阈值超自旋选择](work/threshold-superspin-selection.md)。[第二批](output/batch-002.md)：[谱计数](work/gauge-capture-asymptotic.md)、[超荷通量](work/threshold-charge-flux.md)、[核心残差](work/core-incidence-certificate.md)。

[首批](output/batch-001.md)：[临界通量](work/threshold-aperture.md)、[核心谱系数](work/core-incidence.md)、[规范捕获](work/symmetry-route.md)、[旧立方体辐射下界](work/radiation-response-floor.md)。核心尾幅、完整源补空间与允许通量块继续作为独立缺口保留。

## Evidence and maintenance

本次为原始矩阵恒等式与显式误差预算推导，仅作新证明必需的内部检查。没有新增物理或玩具谱算例、量子对角化、研究脚本、独立复核或机器证明。原有证明、报告、脚本及来源记录均不修改。先前未发布的探索草稿未覆盖并发文件。

通过 main 的预期 SHA 快进更新发布，不新增临时分支。原有[待清理记录](output/branch-cleanup-pending.json)与[租约脚本](script/cleanup-branch.sh)保持原样；没有执行远端分支删除，不宣称旧分支已清理。
