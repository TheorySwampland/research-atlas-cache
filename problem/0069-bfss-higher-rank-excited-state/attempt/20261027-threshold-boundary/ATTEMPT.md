# BFSS threshold and core continuation

**目标：** 判定[第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 研究完整物理能量与真正解离阈值之间的动力学比较；保留超自旋筛选、阈值通量、核心尾幅和完整残差接口。

**状态：** 最新编号批次为 batch 018，另附 2026-10-28 阈值定量刚性续篇。原问题仍未解决，没有新的高秩量子正能本征态或实际量子点谱排除区间。第十八批把 SU(3) 全配置经典极小化推广到任意完整角动量；新增续篇定量刻画两条等权射线上的近极小配置，并保留全部并发成果。

**一句话结论：** 对任意 \(a\ge b\ge c\ge d\ge0\)，完整 Gauss 约束下的 SU(3) 经典能量下确界恰为 \(F(b,c,d)\)，非零角动量下任何有限配置均不能达到；等权近阈值配置进一步被定量强制为一个大外部尺度、唯一内部 SU(2) 平衡尺度及趋于零的其余协方差方向。

## Threshold rigidity continuation: 2026-10-28

报告：[阈值定量刚性续篇](output/continuation-threshold-rigidity.md)。证明：[近极小配置的协方差与颜色刚性](work/su3-threshold-minimizer-rigidity.md)。来源：[source-threshold-rigidity.json](input/source-threshold-rigidity.json)。本续篇保留并发发布的第十七、十八批，不覆盖或重新归属其全局极小化结论。

在三个或四个相等非零角动量 \(J\) 下，令 \(m=3,4\)、\(k=m-1\)、\(q_*=[J^2/(2(k-1))]^{1/3}\)，能量超额为 \(\delta=H_B-e_mJ^{4/3}\)。对完整位置协方差本征值 \(q_1\ge\cdots\ge q_8\)，保留未合并的势能缺陷得到明确小超额范围内的

\[
q_1\ge\frac{J^2}{4\delta},\qquad
q_2,\ldots,q_m=q_*+O(\sqrt\delta),\qquad
q_{m+1},\ldots,q_8=O(\delta/q_*).
\]

证明给出全部常数与适用范围，不依赖未知局部 Hessian 常数。内部半径由一个全局 AM--GM 平方误差预算控制；被丢弃的协方差方向由实际非负乘积项控制。外部分离至少为 \(J/(2\sqrt\delta)\)，不再只是未定量的半径发散。

同时，主颜色方向必须接近与 \(\pm\operatorname{diag}(1,1,-2)/\sqrt6\) 共轭的重复本征值生成元，其余归一化颜色方向接近对应的嵌入 \(\mathfrak{su}(2)\) 中心化子。距离由完整交换子平方和显式控制。该结论针对归一化颜色架，**没有**将其乘以发散外部半径后误称为完整量子通道图范数估计。

新增全局加性半径差为

\[
H_B\ge e_mJ^{4/3}+\min\{\Delta_mJ^{4/3},J^2/(2|X|^2)\},
\quad \Delta_3=3\,25^{1/3}/4-e_3,\quad
\Delta_4=3\,2^{1/3}-e_4.
\]

其凸下包络给出更明确的量子一阶半径预算差。对实际普通等型量子态族，最高权密度矩阵归约同时保留能量和半径期望，不需要挑选一个半径预算可能失控的低能分量。与真正普通扇区本质谱的比较仍保留已列明的外部来源前提。

**边界：** 新进展是近阈值几何的定量刚性，不是有符号量子有效力、亚阈值本征态或全量子无束缚结论。第十八批已覆盖任意经典角动量比，不能再把改变不等角动量当作尚未排除的领先经典紧核心路线；下一步需要延展尺度上的真实量子次领先动力学。

## Source

只读源固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，第十八批核对 main 未变。该批接续第十七批 `ed6f1b4a82eb5197ed8438295f02ef31bcd2aee9`；定量刚性续篇另按最新远端 main 发布。只写本尝试，保留此前证明、报告和其它目录的并发修改。

第十八批依赖见 [source-batch-018.json](input/source-batch-018.json)。新的全局经典定理不依赖量子外部阈值定理或本征态矩估计。量子能量差使用明确的态族一阶半径预算；只有解释为真实亚阈值本征态的必要条件时，才额外使用源单元尖锐的全算子普通旋转扇区阈值渐近。

## Latest numbered result: batch 018

报告：[batch-018.md](output/batch-018.md)。证明：[任意角动量的全局经典极小化](work/su3-global-angular-minimum.md)、[一般角动量量子半径障碍](work/su3-general-angular-quantum-escape.md)。

令 \((a,b,c,d)\) 是整个空间角动量张量的四个非负斜奇异参数，而非仅四个 Cartan 分量。对所有颜色形状、位置秩、协方差各向异性与兼容动量，证明

\[
\boxed{\inf_{\mathrm{Gauss}=0,\;\operatorname{skew\,spec}L=(a,b,c,d)}H_B=F(b,c,d).}
\]

\(F\) 是完整 SU(2) 子系统的经典最小能量，亦为最低 \(2+1\) 解离下确界。非零角动量时，每个有限配置都严格高于这个数；显式分离序列逼近它，每个极小化序列的半径必须发散。零角动量时，零动量、对易位置配置达到零。

不等权问题不能直接照搬上一批的反向配对公式。新证明保留逆 Lyapunov 方程中重合乘子的整个块，用实—复协方差主序关系同时控制动能和 SU(3) 四次势下界，再约化到至多四个有效半径。所有角动量核方向和额外位置秩均已计入。

最后的尖锐步骤是调和半径 \(h=xy/(x+y)\)：对 \(x\ge y\ge z\ge w\ge0\)，\(z>0\)，

\[
W(x,y,z,w)\ge h(z+w)+zw,\qquad
\frac{a^2}{2x}+\frac{b^2}{2y}
=\frac{b^2}{2h}+\frac{a^2-b^2}{2x}.
\]

唯一可能消失的形状误差要求四个半径相等，但此时产生的子系统半径 \((y/2,y,y)\) 不可能极小化已排序的子角动量问题，从而得到严格不等式。这不是再增加一个旋转 ansatz 的失败记录，而是全配置结论。

当 \(a>b\)、\(c>0\) 时，还得到全局相空间下界

\[
\boxed{H_B\ge F(b,c,d)+\frac{a^2-b^2}{2|X|^2}.}
\]

它不是将非对易角动量生成元直接代入的量子算子不等式。

对完整物理量子最高权态族，若普通标签 \(\rho^{(j)}/k_j\to(a,b,c,d)\)、\(c>0\)，且 \(k_j^{-1/3}\langle|X|\rangle\le C+o(1)\)，则在 \(a>b\) 时有

\[
\boxed{\liminf_j q_3[\Psi_j]/k_j^{4/3}
\ge F(b,c,d)+\frac{a^2-b^2}{2C^2}.}
\]

当 \(a=b\) 时，有限半径区域的严格经典差仍给出严格正的量子领先能量差，但第十八批没有为全部并列权重给出新的闭式常数。完整 Yukawa 项通过已声明的一阶矩预算控制，半经典测度保留全角动量与 Gauss 约束。

在继承的尖锐全算子普通扇区阈值定理下，任意固定正阈值射线上的真实亚阈值本征态族若存在，都必须满足

\[
k_j^{-1/3}\langle|X|\rangle\longrightarrow\infty.
\]

这是从两条等权射线到整个 \(c>0\) 角动量区域的推广。一阶矩发散不等于全部概率质量逃逸；也未排除第二分离尺度上的量子束缚。普通旋转标签与超自旋标签没有混同。

## Research priority

SU(3) 低于解离阈值的领先经典紧核心搜索已被任意角动量全局定理覆盖，不再以更换不等角动量、颜色嵌入、协方差或位置秩重复推进。仍可能有效的方向是非紧尺度上的真正量子次领先能量、嵌入点谱、角动量比例趋向零阈值边界的不同尺度，或其它颜色秩的机制。固定角动量下的无界径向激发也不由本批定理决定。

经典下确界等于解离阈值不能决定量子束缚修正的符号。任何正面谱结论仍须完整物理动力学估计，不能把本批几何定理当作原命题的证明或反证。

## Earlier result: batch 017

[第十七批](output/batch-017.md)的[等角动量全局极小化](work/su3-global-equal-angular-minimum.md)和[等权量子半径障碍](work/su3-equal-angular-quantum-escape.md)保留。它们首次覆盖两条等权射线的全配置，并给出相应显式有限半径差；第十八批新增不等权约化，不重算这些旧例。

## Earlier result

[第十六批](output/batch-016.md)：[协方差恒等式](work/su3-quartic-core-geometry.md)、[实际四平面量子试探](work/su3-four-plane-quantum-trial.md)，其领先系数高于尖锐阈值。[第十五批](output/batch-015.md)：[显式颜色平均阈值](work/su2-color-averaged-threshold.md)，在源全算子比较前提下提供有限权重的 SU(3) 高超自旋阈值下界。

[第十四批](output/batch-014.md)及[变分缺口](work/variational-threshold-gap.md)明确非循环动力学上界任务。[第十三批](output/batch-013.md)：[形式域核心](work/superspin-filter-core.md)、[有限传播预滤波](work/finite-propagation-prefilter.md)。[第十一批](output/batch-011.md)、[第十二批](output/batch-012.md)的图核心与非循环性警示保持原样。

[第十批](output/batch-010.md)：[局部超自旋筛选](work/local-superspin-filter.md)、[完整能量 Gram](work/filtered-binding-form.md)。[第九批](output/batch-009.md)：[完整超荷匹配](work/complete-charge-matching.md)、[匹配束缚证书](work/multiplet-binding-certificate.md)。

[第八批](output/batch-008.md)：[空间双侧界](work/spatial-charge-enclosure.md)、[固定半径排除](work/finite-radius-charge-exclusion.md)。[第七批](output/batch-007.md)：[占据局域化](work/charge-occupation-localization.md)、[紧性残差](work/compact-charge-certificate.md)、完整 Yukawa 界。

[第六批](output/batch-006.md)：[点谱检测](work/complete-hermite-atom-detector.md)、[Hamiltonian 全残差](work/hermite-full-residual.md)，历史 Gaussian 列不是本征态。[第五批](output/batch-005.md)：[固定准备能量选择](work/frozen-preparation-energy-selection.md)，不覆盖被舍弃方向。

[第四批](output/batch-004.md)：[零平均辐射](work/zero-average-radiation.md)、[物理比较分解](work/physical-comparison-leakage.md)。[第三批](output/batch-003.md)：[阈值超自旋选择](work/threshold-superspin-selection.md)。[第二批](output/batch-002.md)：[谱计数](work/gauge-capture-asymptotic.md)、[超荷通量](work/threshold-charge-flux.md)、[核心残差](work/core-incidence-certificate.md)。

[首批](output/batch-001.md)：[临界通量](work/threshold-aperture.md)、[核心谱系数](work/core-incidence.md)、[规范捕获](work/symmetry-route.md)、[旧立方体辐射下界](work/radiation-response-floor.md)。核心尾幅、完整源补空间与允许通量块仍有独立动力学缺口。

## Evidence and maintenance

第十八批以少量标量松弛探索寻找结构，发布结论均由解析证明承担，不依赖浮点值。新增定量刚性续篇同样只作必要的经典探索及符号导数检查，没有新增量子算例、谱对角化、研究脚本、独立复核或机器证明。旧证明、报告、脚本与输出均未改写；第十七、十八批并发结果保持原文件。

通过 main 的预期 SHA 更新发布，不新增临时分支。原有[待清理记录](output/branch-cleanup-pending.json)与[租约脚本](script/cleanup-branch.sh)保持原样；没有执行远端分支删除，不宣称旧分支已清理。
