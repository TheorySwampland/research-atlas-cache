# BFSS threshold and core continuation

**目标：** 判定[第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 研究完整物理能量与真正解离阈值之间的动力学比较；保留超自旋筛选、阈值通量、核心尾幅和完整残差接口。

**状态：** 最新编号批次为 batch 018，其后依次有阈值定量刚性、主颜色超额和本次内禀块局域化续篇。原问题仍未解决，没有新的高秩量子正能本征态或实际量子点谱排除区间。所有旧证明、报告和来源记录保持原样。

**本次结论：** 构造不必分辨内部 SU(2) 双重本征值的光滑块投影，显式控制其一、二阶导数；将近阈值跨块位置误差改进到 \(O(\delta/q_1)\) 的平方范数，并在原始完整物理算子上给出自然宽度 \(R^{-1/2}\) 的快模管外能量下界和局域化代价。尚未完成扣除激发子能量后的有效动力学比较。

## Intrinsic block localization: 2026-10-28

报告：[内禀块局域化续篇](output/continuation-intrinsic-block-localization.md)。证明：[光滑内禀块投影](work/su3-intrinsic-block-projector.md)、[完整物理量子管](work/su3-intrinsic-quantum-tube.md)。来源：[source-intrinsic-block-localization.json](input/source-intrinsic-block-localization.json)。接续提交 `3849a09b2b61bb6bf30c028093dedc8b27f6e213`，不覆盖并发结果。

令 \(R^2=q_1\) 为完整颜色协方差的最大本征值，\(B\) 为其归一化颜色矩阵。\(B\) 只有符号不确定。在明确的主导、近 SU(2)+1 锥域上，取 \(B\) 中与内部二重簇分离的单本征值 \(\beta\)，定义

\[
P(X)=\frac{B^2+\beta B+(\beta^2-1/2)I_3}{3\beta^2-1/2}.
\]

该秩一投影不依赖符号，规范协变、普通空间旋转不变；内部双重本征值完全重合也不使其奇异。完整环境坐标导数满足

\[
\|DP[u]\|_{HS}\le4\|u\|/R,\qquad
\|D^2P[u,v]\|_{HS}\le128\|u\|\|v\|/R^2.
\]

由它构造的颜色几何连接与曲率分别为 \(O(R^{-1})\)、\(O(R^{-2})\)，并给出包含全部 128 个 Majorana 的 Clifford 提升及原始动能形式中的显式代价。这里没有把颜色连接当成已计算的相互作用快基态 Berry 连接，也没有宣称全局平坦架。

这次保留每个位置行中的全部块内自由度，令

\[
X_I^{\rm bd}=PX_IP+(1-P)X_I(1-P),\qquad d^2=\|X-X^{\rm bd}\|^2.
\]

原始正势能缺陷给出 \(V_B-\Phi\ge9R^2d^2/32\)。对以前明确小超额范围中的全部等角动量近阈值配置，因而有

\[
\boxed{d^2\le\frac{32\delta}{9q_1}\le\frac{128\delta^2}{9J^2}.}
\]

这是实际跨块位移，不是归一化颜色架误差。比上一续篇 \(40\delta/q_*\) 更强的原因是保留了慢的内部形状变化，并非证明内部核心本身以同样更快速率趋于固定元组。

在量子层面，保留原来的全部动能和完整 Yukawa 矩阵，得到点态下界

\[
V_BI+V_F\ge\left(\Phi+\frac9{32}R^2d^2-8\sqrt{15}R\right)I.
\]

对宽度为 \(K/\sqrt R\) 的管构造规范及普通旋转不变标量截断，其完整 IMS 代价不超过 \(400R/K^2+4/R^2\)。管外实际物理形式满足

\[
q_3[\chi_+\psi]\ge\tfrac12\|\nabla(\chi_+\psi)\|^2+c_K\int R|\chi_+\psi|^2,
\quad c_K=9K^2/32-8\sqrt{15}>0\quad(K\ge16).
\]

另给出进入几何锥域的显式形状分割，代价不超过 \(2^{23}/R^2\)。于是对仅支撑在 \(R_0\le R\le2R_0\) 的任意归一化物理态，若完整能量至多 \(E\)，则

\[
\int_{\Omega_{\rm in}\cap\{d\ge2K/\sqrt R\}}|\psi|^2
\le\frac{E/R_0+800/K^2+(2^{23}+4)/R_0^3}{c_K}.
\]

\(\Omega_{\rm in}\) 在证明中显式定义；没有免费假定量子态已局域在有利形状，也没有删去某些快模或费米方向。全程保留环境 Lebesgue 测度，不用未知坐标 Jacobian。

**边界：** 这仍是绝对能量估计，未扣除激发 SU(2) 子能量。当 \(E\gg R_0\) 时，固定 \(K\) 的概率界未必小。位置管外不是快基态谱投影的正交补，不能把它冒充 Feshbach 所需补空间逆。标量截断保持普通 Spin(9) 标签，但未宣称保持非局部超自旋投影。其它形状区域、管内虚快模回馈和有符号的次领先相互作用仍待控制。

## Earlier continuation

[主颜色超额续篇](output/continuation-dominant-color-excess.md)及[正缺陷证明](work/su3-dominant-color-defect.md)对 \(q_1\ge r=\sum_{i>1}q_i\) 得到原始四次势的精确非负分解

\[
V_B-\Phi(q)=\frac{q_1-r}{2}\sum_{i>1}q_i\|[B_1,B_i]\|^2
+\frac32\left\|\sum_{i>1}q_i(B_i^2+B_1^2-2I_3/3)\right\|^2.
\]

它将主颜色耦合由总能量控制改为阈值超额控制，得到全部原位置行到一个简化 SU(2)+1 元组的平方误差 \(40\delta/q_*\)，并控制实际位置处的辅助最小动量 surplus。新投影续篇继承这一恒等式，不重写原结论，也不把辅助动量冒充符合 Gauss 约束的试探。

[阈值定量刚性续篇](output/continuation-threshold-rigidity.md)及[协方差刚性证明](work/su3-threshold-minimizer-rigidity.md)给出 \(q_1\ge J^2/(4\delta)\)、内部协方差趋于 \(q_*\) 以及其它方向收缩的全显式估计；另有加性经典半径差及量子一阶矩的凸下包络结论。其普通等型态最高权密度矩阵归约同时保持能量与半径。上述文件均完整保留。

## Latest numbered result: batch 018

[第十八批报告](output/batch-018.md)、[任意角动量全局极小化](work/su3-global-angular-minimum.md)、[一般角动量量子半径障碍](work/su3-general-angular-quantum-escape.md)不修改。对任意完整角动量斜奇异参数 \(a\ge b\ge c\ge d\ge0\)，完整 Gauss 约束下的 SU(3) 经典下确界为 \(F(b,c,d)\)，非零角动量时任何有限配置均不能达到。该全配置定理包括全部颜色形状、位置秩、协方差各向异性和兼容动量。

当 \(a>b,c>0\) 时还有相空间下界 \(H_B\ge F(b,c,d)+(a^2-b^2)/(2|X|^2)\)。在明确的一阶缩放半径预算下，完整量子态族有相应正的领先能量差。只有将它解释为实际亚阈值本征态的必要条件时，才额外调用源单元尖锐的全算子普通旋转扇区阈值渐近；一阶矩发散不是全部概率逃逸，也不是量子无束缚定理。

## Source and research priority

只读源仍固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，本轮核对 main 未变。新投影及管外量子估计只使用规范算子形式、完整 Yukawa 界和已经列明的矩阵缺陷，不依赖未知本征态矩常数、正能束缚态存在或量子外部阈值定理。

任意角动量的 SU(3) 领先经典紧核心路线已由第十八批覆盖。下一优先项是存活管内、相对于激发子能量的完整慢快比较：保留真实内部谱、虚快模、物理度量和归一化通道，确定有效修正的符号。当前绝对能量管外下界不能代替这个任务。其它角动量尺度、嵌入点谱与其它颜色秩仍可探索；固定标签的无界径向激发也未被排除。

## Earlier result index

[第十七批](output/batch-017.md)：等角动量全局极小值和量子半径预算。[第十六批](output/batch-016.md)：[协方差恒等式](work/su3-quartic-core-geometry.md)、[四平面量子试探](work/su3-four-plane-quantum-trial.md)，领先能量高于尖锐阈值。[第十五批](output/batch-015.md)：[显式有限权重阈值](work/su2-color-averaged-threshold.md)，其 SU(3) 转移保留源全算子比较前提。

[第十四批](output/batch-014.md)及[变分缺口](work/variational-threshold-gap.md)明确非循环动力学任务。[第十三批](output/batch-013.md)：[形式域核心](work/superspin-filter-core.md)、[有限传播预滤波](work/finite-propagation-prefilter.md)。[第十一批](output/batch-011.md)、[第十二批](output/batch-012.md)的图核心与非循环性边界保留。

[第十批](output/batch-010.md)：[局部超自旋筛选](work/local-superspin-filter.md)、[完整能量 Gram](work/filtered-binding-form.md)。[第九批](output/batch-009.md)：[完整超荷匹配](work/complete-charge-matching.md)、[匹配束缚证书](work/multiplet-binding-certificate.md)。

[第八批](output/batch-008.md)：[空间双侧界](work/spatial-charge-enclosure.md)、[固定半径排除](work/finite-radius-charge-exclusion.md)。[第七批](output/batch-007.md)：[占据局域化及完整 Yukawa 界](work/charge-occupation-localization.md)、[紧性残差](work/compact-charge-certificate.md)。

[第六批](output/batch-006.md)：[点谱检测](work/complete-hermite-atom-detector.md)、[Hamiltonian 全残差](work/hermite-full-residual.md)，历史 Gaussian 列不是本征态。[第五批](output/batch-005.md)：[能量选择](work/frozen-preparation-energy-selection.md)，不覆盖被舍弃方向。

[第四批](output/batch-004.md)：[零平均辐射](work/zero-average-radiation.md)、[物理比较分解](work/physical-comparison-leakage.md)。[第三批](output/batch-003.md)：[阈值超自旋选择](work/threshold-superspin-selection.md)。[第二批](output/batch-002.md)：[谱计数](work/gauge-capture-asymptotic.md)、[超荷通量](work/threshold-charge-flux.md)、[核心残差](work/core-incidence-certificate.md)。

[首批](output/batch-001.md)：[临界通量](work/threshold-aperture.md)、[核心谱系数](work/core-incidence.md)、[规范捕获](work/symmetry-route.md)、[旧立方体辐射下界](work/radiation-response-floor.md)。实际核心尾幅、完整源补空间与允许通量块仍为独立缺口。

## Evidence and maintenance

本次为解析研究，仅作新推导必需的内部代数、导数分配、域和标签检查；没有数值算例、谱对角化、新研究脚本、独立复核或机器证明。标准孤立谱投影与 IMS 理论的背景引用列在证明中，模型特有常数有直接推导。旧证明、报告、脚本和来源记录均不改写。

通过 main 的预期 SHA 快进更新发布，不新增临时分支。原有[待清理记录](output/branch-cleanup-pending.json)与[租约脚本](script/cleanup-branch.sh)保持原样；本次没有执行远端分支删除，不宣称旧分支已清理。
