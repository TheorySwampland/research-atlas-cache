# BFSS threshold and core continuation

**目标：** 判定[第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 将真实物理试探的完整能量与全算子扇区本质谱阈值比较，优先推进模型特有的动力学；保留超自旋筛选、通道通量、核心尾幅与全残差路线。

**状态：** 最新为 batch 016。原问题仍未解决，没有新的高秩正能本征态或实际点谱排除区间。本批构造了非零规范单态量子试探并求出领先能量，同时证明该紧核心族仍不能达到束缚阈值。

**一句话结论：** SU(3) 四次势的精确协方差恒等式给出所有各向同性秩四颜色形状的尖锐核心能量；显式最高权量子试探达到同一领先系数，但比真实解离阈值高出因子 \(2^{5/3}/3>1\)，因此须离开这一整类核心几何，而非继续微调颜色嵌入。

## Source

只读源固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，本批再次核对 main 未变。接续第十五批 `f2b037e6f26491be99ae112e5ee0ff2c10e00bcd`，初始远端基线为 `4b924fac5da773c8acbb316e1d97616898276211`。只写本尝试，保留其它目录及并发 main 的修改。

本批依赖见 [source-batch-016.json](input/source-batch-016.json)。新的矩阵恒等式、经典形状界及量子试探能量有完整推导；与真实量子本质谱的尖锐渐近比较继续以源单元的普通旋转扇区外部定理为明确前提，未独立复核整条继承链。

## Latest result: batch 016

报告：[batch-016.md](output/batch-016.md)。证明：[SU(3) 四次势与核心几何](work/su3-quartic-core-geometry.md)、[实际四平面量子试探](work/su3-four-plane-quantum-trial.md)。

对所有 traceless Hermitian 3 by 3 配置，令 \(s=\sum_I\operatorname{Tr}X_I^2\)、\(G_{IJ}=\operatorname{Tr}X_IX_J\)、\(S=\sum_IX_I^2\)，得到

\[
\boxed{V_B=\frac{s^2}{4}-\frac12\operatorname{Tr}G^2+
\frac32\operatorname{Tr}(S-sI_3/3)^2.}
\]

这不是选定子代数中的近似。它给出任意四个正交归一颜色矩阵的尖锐总交换子下界 4；两个正交 Cartan 平面的 clock/shift 构造达到等号，且其共同交换子只有标量。

完整角动量为 \((J,J,J,J)\) 时，对全部位置秩四、非零协方差本征值相等的经典配置，完整 Gauss 约束下的最小能量为

\[
E_{\mathrm{iso},4}=3\,2^{1/3}J^{4/3}.
\]

它与尖锐 \(2+1\) 解离阈值 \(9\,2^{-4/3}J^{4/3}\) 的比值为 \(2^{5/3}/3\)，约 1.0583。因而此领先差距不是第十五批阈值下界不够尖锐造成的。更一般地，若四个非零协方差本征值为 \(q_i\)，低于该经典阈值的秩四候选必须满足

\[
\frac{\sum_i(q_i-\sum_jq_j/4)^2}{(\sum_iq_i)^2}>\frac5{128}.
\]

这排除了整个近各向同性颜色形状邻域，而非仅排除一个算例。它不是全量子扇区的无本征态结论，也不覆盖位置秩至少五的配置。

两个 Cartan 平面的新族还可在所有角动量、四个半径和权重分配上精确求极小。对 \(a\ge b\ge c\ge d>0\)，

\[
E_{\mathrm{CC}}=\frac32[(a+b)(c+d)]^{2/3}
\ge\frac{2^{5/3}}3F(b,c,d).
\]

因此改变该族的角动量各向异性也不能补上束缚差距。

量子构造用 \(P(X)=\det[\operatorname{Tr}(Z_iZ_j)]\)、\(Z_i=X_{2i-1}+iX_{2i}\) 的幂，乘径向 Gaussian 与显式规范/旋转不变角向包络。它给出原始物理形式域中的非零规范单态，不预设亚阈值谱权重。证明完整保留角向包络的动能；完整 Yukawa 期望因位置奇偶性为零，而不是删除了费米耦合。对偶数 \(J\to\infty\)，

\[
q_3[\Psi_J]=3\,2^{1/3}J^{4/3}(1+o(1)).
\]

有限旋转轨道空间的每个非零**普通 Spin(9) 标签**分量均有同一能量，其标签为 \(J(1,1,1,1)+O(1)\)。这里没有把固定费米真空误称为旋转单态，也没有把普通标签误称为精确超自旋标签。结合源单元尖锐普通扇区阈值，整个指定试探族在足够大 J 下仍高于阈值。

**边界：** 这是真实试探能量的解析领先项和一个广泛几何障碍，不是新本征态。没有宣称所有秩四各向异性配置的全局最小值、所有更高位置秩的下界、有限 J 的数值谱裕量，或完整量子扇区无束缚。

## Research priority

不再重复各向同性秩四核心的颜色搜索，也不再调节两个 Cartan 族的角动量分配：本批已经给出相应尖锐比较。剩余动力学候选包括明显各向异性的协方差、更高位置秩的紧核心，或接近经典逃逸退化最小值时的真正量子束缚机制。它们尚未被证明成功。

第十五批可直接代入的有限权重阈值继续保留。任何正面结论仍需完整物理上界严格低于可靠的全算子阈值；不能由试探族稠密性、颜色恒等式或经典局部极小点直接推出。

## Earlier result: batch 015

[第十五批报告](output/batch-015.md)与[颜色平均阈值](work/su2-color-averaged-threshold.md)对完整 SU(2) 普通旋转类型给出全显式有限权重下界 \(e_2(\mu)\ge\mathcal T(t)\)（\(\mu_2\ge t>14\)）。它保留全部 Clifford 纤维、颜色球面的梯度预算、径向 Hardy 项及角向 Casimir 项。

在继承的完整 SU(3) 外部比较下，\(\inf\sigma_{ess}(h_{3,\lambda})\ge\mathcal T(\lambda_3-4)>0\) 对 \(\lambda_3>18\) 成立。此显式根式阈值没有未知子通道常数，但不尖锐。第十六批量子比较另用源单元的尖锐**普通旋转扇区**渐近阈值；两种标签与两种阈值没有混用。

## Earlier result

[第十四批](output/batch-014.md)及[变分缺口](work/variational-threshold-gap.md)明确动力学上界任务。[第十三批](output/batch-013.md)的[形式域核心](work/superspin-filter-core.md)和[有限传播预滤波](work/finite-propagation-prefilter.md)保留；[第十一批](output/batch-011.md)、[第十二批](output/batch-012.md)的非循环性警示保持原样。

[第十批](output/batch-010.md)：[局部超自旋筛选](work/local-superspin-filter.md)与[完整能量 Gram](work/filtered-binding-form.md)，仍需逐项保留 32/34/36 层输出区别。[第九批](output/batch-009.md)：[完整超荷匹配](work/complete-charge-matching.md)与[匹配残差束缚证书](work/multiplet-binding-certificate.md)。

[第八批](output/batch-008.md)：[空间双侧界](work/spatial-charge-enclosure.md)、[固定半径排除](work/finite-radius-charge-exclusion.md)。[第七批](output/batch-007.md)：[占据局域化](work/charge-occupation-localization.md)、[紧性残差](work/compact-charge-certificate.md)、完整 Yukawa 界。

[第六批](output/batch-006.md)：[点谱检测](work/complete-hermite-atom-detector.md)、[全 Hamiltonian 残差](work/hermite-full-residual.md)；历史单 Gaussian 列不是本征态。[第五批](output/batch-005.md)：[固定准备能量选择](work/frozen-preparation-energy-selection.md)，不覆盖所有被舍弃方向。

[第四批](output/batch-004.md)：[零平均辐射](work/zero-average-radiation.md)、[物理比较分解](work/physical-comparison-leakage.md)。[第三批](output/batch-003.md)：[阈值超自旋选择](work/threshold-superspin-selection.md)。[第二批](output/batch-002.md)：[谱计数](work/gauge-capture-asymptotic.md)、[超荷通量](work/threshold-charge-flux.md)、[核心残差](work/core-incidence-certificate.md)。

[首批](output/batch-001.md)：[临界通量](work/threshold-aperture.md)、[核心谱系数](work/core-incidence.md)、[规范捕获](work/symmetry-route.md)、[旧立方体辐射下界](work/radiation-response-floor.md)。实际核心尾幅非零裕量、全源补空间与允许通量块仍是独立动力学缺口。

## Evidence

本批以有限的经典变分探索寻找结构，随后给出解析恒等式、全形状比较和量子试探渐近证明；浮点搜索值不承担任何定理或谱结论。仅作必要的内部推导检查，没有独立复核、玩具谱算例、新的量子数值对角化或本征态证书。此前研究文件、脚本、输出和来源记录均不改写。

## Branch maintenance

此前八个临时分支的待清理记录与[租约脚本](script/cleanup-branch.sh)保留。本批容器仍不能解析 github.com，未执行远端删除，也不宣称已清理。采用 main 预期 SHA 租约发布，不新增临时分支。
