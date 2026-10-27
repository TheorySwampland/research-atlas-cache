# BFSS threshold and core continuation

**目标：** 判定[第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 接续源单元第 108 批，将实际超自旋试探能量与完整算子的扇区本质谱阈值比较；保留通道通量、核心尾幅和完整物理残差路线。

**状态：** 最新为 batch 015。已保留远端先前发布的 batch 014；旧入口仍标 batch 013，本次同步更新。原问题仍未解决，没有新的高秩正能本征态或实际点谱排除区间。

**一句话结论：** 第十五批把子通道的角动量强制估计写成全显式有限权重下界；在继承的全算子外部比较下，得到 \(\lambda_3>18\) 的 SU(3) 超自旋扇区可直接代入的正阈值，不再含未知子通道常数，但尚无试探能量低于它。

## Source

只读源固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，本批核对其 main 未变。恢复基线是 `2d2bfc3e3546dbc78fc9fd1231966ae08b6742a0`。只写本尝试；题面、其它题目/尝试和源仓库均不修改。

本批来源与依赖见 [source-batch-015.json](input/source-batch-015.json)。规范算子代数、有限维表示事实和继承的动力学结论分开列明。SU(3) 外部比较的研究证明继续作为明确前提，未在本批独立审计；新 SU(2) 下界不使用未知本征态矩常数。

## Latest result: batch 015

报告：[batch-015.md](output/batch-015.md)。完整证明：[颜色平均的显式阈值](work/su2-color-averaged-threshold.md)。

对完整 SU(2) 物理普通旋转类型 \(\mu\)，保留全部 Clifford 纤维。有限费米权重上界为 6，费米 Spin(9) Casimir 上界为 78，完整 Yukawa 范数上界为 \(8\sqrt3|X|\)。对所有颜色方向平均横向振子估计，得到

\[
q_2[\psi]\ge\left(\frac12-\frac23z^2\right)\|\nabla\psi\|^2
+\left(z[8+\max(0,\lceil\mu_2-6\rceil)]-8\sqrt3\right)
\int |X||\psi|^2.
\]

颜色球面的平均横向梯度至多消耗完整梯度的 \(2/3\)，平均轴长至少为 \(|X|/2\)。当 \(\mu_2>14\) 时可同时取得两个严格正系数，给出显式的完整子扇区强制估计。

结合径向 Hardy 项及独立角向 Casimir 项并优化 \(z\)，对任意 \(t>14\) 定义

\[
\begin{gathered}
c=8\sqrt3,\quad L_t=8+\max(0,\lceil t-6\rceil),\quad
z_t=\frac{c+\sqrt{c^2+6L_t^2}}{4L_t},\\
A_t=\frac12-\frac23z_t^2,\quad B_t=L_tz_t-c,\quad
D_t=\frac{625}{4}+\bigl(\sqrt{2t^2+12t}-\sqrt{78}\bigr)_+^2,\\
\mathcal T(t)=\left(\frac{27}{4}A_tD_tB_t^2\right)^{1/3}>0.
\end{gathered}
\]

则每个 \(\mu_2\ge t\) 的完整物理 SU(2) 扇区都满足 \(e_2(\mu)\ge\mathcal T(t)\)。这是有限权重的实际算子下界，不是待求值的有限矩阵判据或仅有阶数的渐近式。证明还给出指定能量以下所有允许子类型的显式 \(\mu_1\) 上界。

在源单元完整 SU(3) 外部阈值定理的前提下，两个独立 Clifford 权重移位给出

\[
\boxed{\inf\sigma_{\rm ess}(h_{3,\lambda})
\ge\mathcal T(\lambda_3-4)>0,\qquad\lambda_3>18.}
\]

新阈值由根式和一个取整直接给出，没有未知 \(C,c,C_0\) 或 \(C_M\)。它可用于此前真正超自旋试探的完整能量比较，但保留外部全算子比较的依赖，不能用通道模型等式替代该依赖。

**边界：** 没有构造满足严格亚阈值能量上界的实际试探；没有新的 SU(3) 本征态。此阈值不尖锐，试探不低于该下界不等于没有束缚。完整 SU(3) 能带矩常数 \(C_M\) 仍未求值，只是不再参与这条新阈值公式。

## Research priority

下一步集中于具有非零归一化的实际紧核心试探，以及它的完整能量上界。通用检测接口已经足够；不能把形式域稠密、精确超自旋筛选或新的阈值下界本身当作束缚证据。源单元已排除主 SU(2) 嵌入及特定四颜色族的领先半经典束缚，不重复运行这些旧族。

无正扇区阈值的秩仍需其它动力学机制。物理源补空间、核心尾幅、允许阈值通量及全能带矩估计保留为独立缺口，不由本批结果替代。

## Earlier result

[第十四批](output/batch-014.md)及[变分阈值缺口](work/variational-threshold-gap.md)明确要求非循环的实际束缚上界，区分 IMS 下界与变分上界。本批提供其中一个原先未定量的阈值输入，未完成另一侧上界。

[第十三批](output/batch-013.md)：[筛选后的形式域核心](work/superspin-filter-core.md)与[有限传播预滤波](work/finite-propagation-prefilter.md)。有限筛选试探形成真正能量形式域核心，并控制 \(H^8\) 高能放大；这不产生缺失的低能谱权重。[第十一批](output/batch-011.md)、[第十二批](output/batch-012.md)的非循环性与图核心警示保持原样。

[第十批](output/batch-010.md)：[局部超自旋筛选](work/local-superspin-filter.md)和[完整能量 Gram](work/filtered-binding-form.md)。有限输出为 \(m+32\) 的筛选像、\(m+34\) 的完整能量超荷输出，以及另求 Hamiltonian 残差时的 \(m+36\)。

[第九批](output/batch-009.md)：[完整超荷匹配](work/complete-charge-matching.md)、[匹配残差束缚证书](work/multiplet-binding-certificate.md)，尚无通过其严格测试的试探。

[第八批](output/batch-008.md)：[空间双侧界](work/spatial-charge-enclosure.md)和[固定半径排除判据](work/finite-radius-charge-exclusion.md)。[第七批](output/batch-007.md)：[占据局域化](work/charge-occupation-localization.md)、[紧性残差证书](work/compact-charge-certificate.md)及完整 Yukawa 界。

[第六批](output/batch-006.md)：[完整点谱检测](work/complete-hermite-atom-detector.md)、[全 Hamiltonian 残差](work/hermite-full-residual.md)；历史 Gaussian 列不是本征态。[第五批](output/batch-005.md)：[固定准备能量选择](work/frozen-preparation-energy-selection.md)，不覆盖所有被舍弃方向。

[第四批](output/batch-004.md)：[零平均辐射](work/zero-average-radiation.md)、[物理比较分解](work/physical-comparison-leakage.md)。[第三批](output/batch-003.md)：[阈值超自旋选择](work/threshold-superspin-selection.md)。[第二批](output/batch-002.md)：[谱计数](work/gauge-capture-asymptotic.md)、[超荷通量](work/threshold-charge-flux.md)、[核心残差](work/core-incidence-certificate.md)。

[首批](output/batch-001.md)：[临界通量](work/threshold-aperture.md)、[核心谱系数](work/core-incidence.md)、[规范捕获](work/symmetry-route.md)、[旧立方体辐射下界](work/radiation-response-floor.md)。核心尾幅实际非零裕量仍未计算。

## Verification

本批为解析推导，仅对新论证进行必要的内部检查：全部颜色方向的梯度预算、费米权重与 Casimir 规范化、径向/角向梯度的独立使用、标量优化、形式域闭包与两个标签移位。没有新增算例、数值谱计算、研究脚本、独立复核或机器证明。以前的研究文件、脚本、输出和来源记录不改写。

## Branch maintenance

先前八个临时分支的未完成清理记录见[待清单](output/branch-cleanup-pending.json)与[租约清理脚本](script/cleanup-branch.sh)。本批未执行远端分支删除，不宣称已清理；以 main 的预期 SHA 租约发布，不新增临时分支。
