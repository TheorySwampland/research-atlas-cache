# BFSS threshold and core continuation

**目标：** 判定 [第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 从源单元第 108 批接续，研究实际通道通量、核心尾幅、物理谱响应，以及完整物理 Hermite/超荷框架中的点谱认证。

**状态：** 已完成七个自然研究批次，最新为 batch 007。原问题仍未解决；未建立任何新秩的正能本征值，也未认证实际点谱排除区间。物理推论逐项区分规范算子代数与继承矩估计；新证明尚待独立审阅。

**一句话结论：** 第七批以原始一次超荷建立两层输出的全残差和显式高占据层误差，得到紧性惩罚残差谱的双侧有限矩阵界；有界振子矩的持续小残差才推出真实原子，有限惩罚能级本身不算本征值。

## Source

只读源固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，本批再次核对其 main，仍是第 108 批。

只修改本尝试，题面、其它题目/尝试与源仓库均不修改。来源记录：[首批](input/source.json)、[第二批](input/source-batch-002.json)、[第三批](input/source-batch-003.json)、[第四批](input/source-batch-004.json)、[第五批](input/source-batch-005.json)、[第六批](input/source-batch-006.json)、[第七批](input/source-batch-007.json)。新辅助论证不等于对整条继承研究证明的独立验证。

## Latest result: batch 007

报告：[batch-007.md](output/batch-007.md)。证明：[超荷占据局域化](work/charge-occupation-localization.md)与[紧性超荷证书](work/compact-charge-certificate.md)。

对完整物理超荷 \(Q^2=H_N\)，精确恒等式为

\[
(1-P_{m+2})QP_m=0.
\]

这将超荷残差落到两层额外输出；原 Hamiltonian 的四层输出要求并未改变。以 \(\mathcal O=-\Delta+|X|^2+1\) 控制紧性，给辅助残差形式

\[
\mathfrak f_{a,\tau}[u]=\|(Q-a)u\|^2+\tau\langle u,\mathcal O u\rangle
\]

建立显式双侧界。设 \(D=9(N^2-1)\)、\(A_N=512\pi^2(D+1)^2\)，则

\[
\frac{\min\{\lambda_{2n,k}(a,\tau),\tau(2n+D+3)\}}
{\left(1+\sqrt{A_N/[\tau(2n+D-3)]}\right)^2}
\le\lambda_k(a,\tau)\le\lambda_{2n,k}(a,\tau).
\]

其中有限矩阵保留完整规范单态和 Clifford 纤维，截断外的全部高占据层由显式误差支付。此界不依赖尚未知的本征态矩常数；每个固定正 \(\tau\) 上上下界收敛。

同时证明：若存在 \(\tau_j\downarrow0\)、\(a_j\to a>0\) 和统一有限 \(K\)，使真实有限试探子空间满足 \(\lambda_{m_j,r}(a_j,\tau_j)\le K\tau_j\)，则紧性给出至少 \(r\) 个真实超荷本征向量，进而得到原始 BFSS 能量 \(a^2\)。**本批没有构造该序列。** 有限个小残差、有限惩罚本征值或单个压缩能量均不能替代它。

完整 Yukawa 算子另有基底无关界

\[
\|V_F(X)\|\le4\sqrt{2N(N^2-1)}\,|X|.
\]

SU(3) 的系数由此前粗界 2688 改为 \(16\sqrt3\)，因而继承矩估计下的振子预算改进为 \(K_M=2M+32\sqrt3 C_M+C_M^2\)。\(C_M\) 仍未定量化；完整能带排除与重数稳定结论必须继续保留这一前提。

**边界：** 新双侧界尚未在实际 BFSS 矩阵上验证为某个严格谱不等式；没有得到实际排除区间、非零核心尾幅或新的高秩本征态。紧性惩罚只是残差认证工具，不是通过改动 Hamiltonian 解决原题。

## Earlier result: batch 006

[第六批报告](output/batch-006.md)。[完整点谱检测](work/complete-hermite-atom-detector.md)使用继承的 SU(3) 一阶矩，给全部正能带本征态提供 \(\Pi_eP_n\Pi_e\ge3\Pi_e/4\) 的统一可见性。单高度排除、重数上界与原子二次响应积分均保留。其旧振子预算仍有效，第七批给出更小的 Yukawa 系数。

[全 Hamiltonian 残差](work/hermite-full-residual.md)满足 \((1-P_{m+4})H_NP_m=0\)，固定非实谱点的矩形最小二乘收敛。此前实际 SU(3) Gaussian/费米真空列给出 \(\langle H\rangle=234\)、\(\|H\Omega\|^2=60579\)、\(\|(H-234)\Omega\|^2=5823\)，并明确不是本征态证书；该历史计算不再扩展示例。

## Earlier result

[第五批](output/batch-005.md)在固定载波与完整准备下，得到正测度好能量集合及至少 \(2^{50}\) 维所选输入的完整物理比较界。好能量与投影未数值定位；被舍弃方向未受此定理控制。[完整证明](work/frozen-preparation-energy-selection.md)。

[第四批](output/batch-004.md)的[零平均辐射](work/zero-average-radiation.md)保留真实能壳曲率、Fourier 尾和 Weyl 交叉项；[物理比较分解](work/physical-comparison-leakage.md)保留通道内与通道外两个正谱项。

[第三批](output/batch-003.md)给出固定实际阈值通量的[超自旋选择规则](work/threshold-superspin-selection.md)，以及 [\(b/55\) 方案](work/longitudinal-admission-optimization.md)。禁止单极不等于全通道或全能量点谱排除。

[第二批](output/batch-002.md)的[四次势规范捕获](work/gauge-capture-asymptotic.md)在继承矩估计下给出 \(N_2^+(M)\le C(1+M)^{18}\)；[完整超荷通量](work/threshold-charge-flux.md)、[核心残差判据](work/core-incidence-certificate.md)及 [\(b/32\) 修正](work/longitudinal-radiation-repair.md)保留。

[首批](output/batch-001.md)的[临界通量](work/threshold-aperture.md)、[核心精确谱系数](work/core-incidence.md)、[全秩规范捕获](work/symmetry-route.md)和[旧完整立方体辐射下界](work/radiation-response-floor.md)保留。核心尾幅实际非零裕量未计算。

## Verification

第七批为纯解析推导，检查了 Majorana 二次型规范化、伴随 Casimir、超荷的两层带宽、全部四个非对角占据跃迁、完整形式域、非对易截断不等式、双侧 min--max 下界及极限紧性。未新增数值算例或检查脚本；这些论证尚未获独立审阅。

此前[第六批脚本](script/check-hermite-detector.py)及[结果](output/hermite-detector-certificate.json)、[能量选择检查](script/check-energy-selection.py)、[零平均检查](script/check-zero-average.py)、[宽度检查](script/check-aspect-ratio.py)、[下界检查](script/check-radiation-floor.py)与[修正检查](script/check-radiation-repair.py)作为已发布历史记录保留，未改写或重算。

## Next step

1. 对实际完整物理有限矩阵或惩罚谱支建立有用的解析上/下界，而不把新的未求值公式当成谱结论。
2. 为完整能带排除定量化 \(C_M\)；或直接构造有统一振子矩预算的持续小超荷残差序列，证明真实正能原子。
3. 继续保留原物理源补空间、核心尾幅及允许阈值通量块的动力学缺口。没有必要时不增加算例。

第七批解决的是高占据截断的显式双侧控制和紧性判据，尚未决定原始高秩正点谱断言。
