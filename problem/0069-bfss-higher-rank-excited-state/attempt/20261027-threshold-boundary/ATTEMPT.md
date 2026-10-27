# BFSS threshold and core continuation

**目标：** 判定 [第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 从源单元第 108 批接续，研究实际通道通量、核心尾幅、物理谱响应，以及完整 Hermite 框架中的点谱认证。

**状态：** 已完成六个自然研究批次，最新为 batch 006。原问题仍未解决；未建立任何新秩的正能本征值，也未认证实际点谱排除区间。物理推论逐项保留继承假设，未独立审计全部继承证明。

**一句话结论：** 第六批把被舍弃方向接回点谱问题：在继承矩估计下构造对全部正能本征态都有统一可见性下界的有限物理框架，并把全预解式残差精确落到四层额外 Hermite 输出；已核算一个实际 SU(3) 物理列，但残差仍大。

## Source

只读源固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，本批再次核对其 main，仍是第 108 批。

只修改本尝试，题面、其它题目/尝试与源仓库均不修改。来源记录：[首批](input/source.json)、[第二批](input/source-batch-002.json)、[第三批](input/source-batch-003.json)、[第四批](input/source-batch-004.json)、[第五批](input/source-batch-005.json)、[第六批](input/source-batch-006.json)。固定基线与后续研究笔记使用不同证据层级；新辅助计算不等于对整条继承证明的独立验证。

## Latest result: batch 006

报告：[batch-006.md](output/batch-006.md)。

[完整点谱检测](work/complete-hermite-atom-detector.md)使用继承的 SU(3) 一阶矩常数 \(C_M\)，得到谐振子预算 \(K_M=2M+5376C_M+C_M^2\)。保留全部物理 Hermite 层至 \(2n+75\ge4K_M\)，则对每个 \(0<e\le M\)，

\[
\Pi_eP_n\Pi_e\ge\tfrac34\Pi_e.
\]

因此有限框架的原子 Gram 不会遗漏任何该能带本征态，其非零谱统一在 \([3/4,1]\)。完整归一化响应随谱高度趋零恢复该 Gram，给出单高度排除/重数上界，以及只保留原子谱的二次响应能量积分。有限高度上的大响应本身仍不证明本征值。**矩常数尚未数值化，实际检测矩阵尚未计算。**

[全残差表示](work/hermite-full-residual.md)直接由完整 BFSS 多项式算子证明

\[
(1-P_{m+4})H_NP_m=0.
\]

试探列的全残差可由多保留四层输出的矩形矩阵精确计算，不留下未估计的空间截断边界项。固定非实谱点的全残差最小二乘随层数增长收敛；未给出实际计算复杂度或随高度趋零的统一速率。

本批还在原模型中精确核算了规范单态 \(\Omega\)：72 维玻色 Gaussian 乘完整费米 Fock 真空。结果为

\[
\langle H_3\rangle_\Omega=234,\qquad
\|H_3\Omega\|^2=60579,\qquad
\|(H_3-234)\Omega\|^2=5823.
\]

四阶输出确有非零分量。这里的 234 只是单列压缩能量，**不是**全 BFSS 本征值；全残差核验明确显示它尚不能提供谱认证。

## Earlier result

[第五批](output/batch-005.md)在 \(E_*=3M/4\) 固定完整立方体物理准备及 Gram，证明同一输入在指定观察能窗中保持准入。超过 \(57/112\) 的能量处可选出至少 \(2^{50}\) 维输入，使完整物理比较平方不超过 \(2\kappa_*/5\)，归一化弱源与中心源也满足半裕量目标。好能量与投影尚未数值定位；该定理不控制被舍弃方向。[完整证明](work/frozen-preparation-energy-selection.md)。

[第四批](output/batch-004.md)以[纵向零平均](work/zero-average-radiation.md)在原几何下给出至少 \(2^{50}\) 维空间的辐射平方界 \(2^{-3200}\kappa_*p^{-1/2}\)，保留能壳曲率、真 Fourier 尾和 Weyl 交叉项；其整体物理比较仍未证明。[物理比较分解](work/physical-comparison-leakage.md)保留通道内与通道外两个正谱项。

[第三批](output/batch-003.md)给出固定实际阈值通量的[超自旋选择规则](work/threshold-superspin-selection.md)，并保留 [\(b/55\) 纵向方案](work/longitudinal-admission-optimization.md)。不允许的超自旋块单极消失，不等于全通道或全能量的点谱排除。

[第二批](output/batch-002.md)的[四次势规范捕获](work/gauge-capture-asymptotic.md)在继承矩估计下给出 \(N_2^+(M)\le C(1+M)^{18}\)；[完整超荷通量](work/threshold-charge-flux.md)、[核心残差判据](work/core-incidence-certificate.md)及 [\(b/32\) 修正](work/longitudinal-radiation-repair.md)均保留。

[首批](output/batch-001.md)的[临界通量](work/threshold-aperture.md)、[核心精确谱系数](work/core-incidence.md)、[全秩规范捕获](work/symmetry-route.md)和[旧完整立方体辐射下界](work/radiation-response-floor.md)继续保留。核心尾幅的实际非零裕量尚未计算。

## Verification

第六批 [check-hermite-detector.py](script/check-hermite-detector.py) 已用 `uv run --offline` 与 SymPy 1.14.0 实际执行，[结果](output/hermite-detector-certificate.json)记录实际 SU(3) 列、色代数、全部空间 gamma 关系与另行标注的合成谱代数例子。远端脚本 blob 与已执行本地脚本一致，输出也按本地 blob 核对。

~~~bash
UV_CACHE_DIR=/tmp/bfss-0069-uv-cache uv run --offline python script/check-hermite-detector.py
~~~

此前的[能量选择检查](script/check-energy-selection.py)、[零平均检查](script/check-zero-average.py)、[宽度检查](script/check-aspect-ratio.py)、[下界检查](script/check-radiation-floor.py)与[修正检查](script/check-radiation-repair.py)保留。第六批新增的物理列计算不是本征态计算，合成有限矩阵也不是 BFSS 离散化。

## Next step

1. 将源单元的实际 SU(3) 一阶矩常数 \(C_M\) 定量化，才能给出可认证的完整检测截断层数。
2. 构造可处理的规范/旋转适配 Hermite 块，严格保留四层输出，计算全预解式残差和实际检测矩阵；不得把方形压缩能级当作全空间本征值。
3. 对实际响应建立点谱排除上界或有严格连续谱余量的原子持久性下界；早先的源输入补空间、核心尾幅与允许阈值通量块仍需动力学控制。

新的检测框架避免只挑选低响应方向而遗漏全部原子，但尚未决定原子是否存在。原始高秩正点谱命题仍未解决。
