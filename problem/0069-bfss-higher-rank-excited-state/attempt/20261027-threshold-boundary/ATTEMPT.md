# BFSS threshold and core continuation

**目标：** 判定 [第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 从源单元第 108 批接续，研究实际二体通道通量、SU(2) 核心尾幅、完整规范投影下的谱计数，以及原物理源的辐射响应。

**状态：** 已完成五个自然研究批次，最新为 batch 005。原问题仍未解决，未建立任何新秩的正能本征值。物理推论逐项标明继承假设；新推导作了定向检查，未独立审计全部继承证明。

**一句话结论：** 第五批固定实际物理准备后做能量平均，在指定小能窗超过一半的能量处，选出至少 \(2^{50}\) 维的输入子空间，直接证明完整物理比较与源响应界；它不覆盖原固定空间的全部方向或每个能量。

## Source

只读源固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，本批再次核对源 main，仍是第 108 批。

本尝试只修改本目录，题面、注册表、其它题目/尝试以及源仓库均不修改。来源记录：[首批](input/source.json)、[第二批](input/source-batch-002.json)、[第三批](input/source-batch-003.json)、[第四批](input/source-batch-004.json)、[第五批](input/source-batch-005.json)。

源单元允许采用的固定基线论文与后续研究笔记采用不同证据层级。以下 BFSS 推论仍依赖各笔记明确列出的实际物理估计，不能把新辅助计算当作对整条继承证明的独立验证。

## Latest result: batch 005

完整报告：[batch-005.md](output/batch-005.md)。证明：[固定准备的能量选择](work/frozen-preparation-energy-selection.md)。

第五批回到原完整立方体，在 \(E_*=3M/4\) 固定载波、紧支撑物理修正及完整 Gram。证明同一个物理准备在长度

\[
\Gamma=\frac{\sqrt s\sqrt M}{64L}
\]

的观察能窗中始终满足原源准入。对完整物理响应与自由响应的联合正矩阵做能量积分，得到：好能量集合占该窗的比例严格大于 \(57/112\)，每个好能量处至少保留原系数维数的一半，即至少 \(2^{50}\) 维，并有

\[
\|B_E(U_*-W_{\rm C}T_*)P_E\|^2\le\frac25\kappa_*.
\]

这已经是所选方向上的实际完整物理比较界，包含未知母态点谱与其它通道。原弱源、中心源的实际像分别归一化后，完整响应范数上界为

\[
\frac{83}{160}\sqrt{\kappa_*},\qquad
\frac{389}{640}\sqrt{\kappa_*},
\]

两者平方均小于目标 \(\kappa_*/2\)。还能在半宽 \(\zeta\sqrt{\kappa_*}/64\) 的更小区间中固定同一个系数子空间，保持严格比较裕量。

**边界：** 好能量及投影尚未数值定位；子空间按真实响应矩阵选择，未必构成完整超多重态或约化扇区。原先指定能量的完整零平均空间、被舍弃方向及物理源输入补空间仍未控制。不能由能量平均排除全部实际点谱。

笔记给出全算子非实预解式的残差认证方法，也展示直接平均随能量移动的准备为什么不成立。标准 Poisson 核积分本身不是新的普遍谱定理；新增工作是固定物理输入的均匀准入、定量能量/维数选择与完整源响应推论。

## Earlier result: batch 004

[第四批报告](output/batch-004.md)与[零平均辐射定理](work/zero-average-radiation.md)保留原边长，仅选纵向偶数正弦模，构造维数至少 \(2^{50}\) 的系数空间，满足

\[
\|B_zW_{\rm C}T_0\|^2<2^{-3200}\kappa_*p^{-1/2}.
\]

它保留真实能壳曲率、横向高频质量、负分支及 Weyl 交叉项。该固定空间上整体的物理比较界仍未证明，第五批没有把所选子空间结论冒充这一整体结论。

[物理比较分解](work/physical-comparison-leakage.md)给出通道内系数差与通道外物理谱响应的正交正项分解，保留全部点谱；其谱窗充分判据及完整超荷抽象反例继续有效。

## Earlier result

[第三批报告](output/batch-003.md)：固定实际阈值通量同时与全部超荷和 Spin(9) 交织，得到有限能量下的[超自旋选择规则](work/threshold-superspin-selection.md)。不允许的超自旋块单极消失，固定提取系数获得三阶空间权重。[\(b/55\) 纵向方案](work/longitudinal-admission-optimization.md)及[算术证书](output/aspect-ratio-certificate.json)继续保留。

[第二批报告](output/batch-002.md)：[四次势规范捕获](work/gauge-capture-asymptotic.md)在继承三阶矩估计下给出完整 SU(2) 正点谱计数 \(N_2^+(M)\le C(1+M)^{18}\)，对应 SU(3) 阈值避让宽度 \(cM^{-17}\) 与标量流裕量 \(cM^{-35}\)。[完整超荷通量](work/threshold-charge-flux.md)、[核心残差判据](work/core-incidence-certificate.md)及原 [\(b/32\) 波包修正](work/longitudinal-radiation-repair.md)均保留。

[首批报告](output/batch-001.md)：[实际临界通量](work/threshold-aperture.md)给出规范 \(r^{-7}\) 主项、\(R^{-1/2}\) 壳通量误差和临界对数系数；[核心精确谱系数](work/core-incidence.md)给出 \(L^{11}\lambda_d(L)=(11/2)\|\mathsf A\|^2+O_\delta(L^{-\delta})\)；[全秩规范捕获](work/symmetry-route.md)与[旧完整立方体辐射下界](work/radiation-response-floor.md)均继续保留。

## Verification

第五批 [check-energy-selection.py](script/check-energy-selection.py) 已用 `uv run --offline` 实际执行，结果见 [energy-selection-certificate.json](output/energy-selection-certificate.json)。检查包含固定载波电荷裕量、能窗位置、测度/维数预算、两种源归一化、稳定区间常数及八维合成对角模型的全残差证书。上传脚本与已执行本地脚本的 Git blob 一致。

~~~bash
UV_CACHE_DIR=/tmp/bfss-0069-uv-cache uv run --offline python script/check-energy-selection.py
~~~

此前 [零平均检查](script/check-zero-average.py)、[宽度检查](script/check-aspect-ratio.py)、[下界检查](script/check-radiation-floor.py)及[修正检查](script/check-radiation-repair.py)继续保留。所有脚本均为常数或代数检查，未计算实际 BFSS 好能量、系数投影、预解式或本征值；核心非零裕量也仍未计算。

## Next step

1. 用完整物理非实预解式残差定位并认证一个实际好能量与系数子空间；必须保留空间离散化及边界残差。
2. 将被能量/维数选择舍弃的方向及完整源输入补空间接回原问题。好集合有正测度，不能替代对可能承载点谱的方向的控制。
3. 为核心判据计算实际边界电荷 Gram、PDE 残差、紧源行及外部逆常数；对超自旋选择后仍允许的通量块寻找动力学消失、非零下界或实际匹配。

原高秩点谱目标需要这些真正的物理闭合条件。所选大维输入空间的完整响应控制是本批进展，但不是原命题的解决。
