# BFSS threshold and core continuation

**目标：** 判定 [第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 从源单元第 108 批接续，研究实际二体通道通量、SU(2) 核心尾幅、完整规范投影下的谱计数，以及原物理源的辐射响应。

**状态：** 已完成四个自然研究批次，最新为 batch 004。原问题仍未解决，未建立任何新秩的正能本征值。物理推论逐项标明继承假设；新推导作了定向检查，未独立审计全部继承证明。

**一句话结论：** 第四批不再只调整波包宽度，而以纵向零平均消除中心 Fourier 主项，显著压低所选准入空间的辐射响应；实际物理比较则精确拆为两个正的谱贡献，尚待真正动力学控制。

## Source

只读源固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，当前源 main 已再次核对，仍是第 108 批。

本尝试只修改本目录，题面、注册表、其它题目/尝试以及源仓库均不修改。来源记录：[首批](input/source.json)、[第二批](input/source-batch-002.json)、[第三批](input/source-batch-003.json)、[第四批](input/source-batch-004.json)。

源单元允许采用的固定基线论文与后续研究笔记采用不同证据层级。以下 BFSS 推论仍依赖各笔记明确列出的实际物理估计，不能把新辅助计算当作对整条继承证明的独立验证。

## Latest result: batch 004

完整报告：[batch-004.md](output/batch-004.md)。

[零平均辐射定理](work/zero-average-radiation.md) 回到原边长的立方体，只保留纵向偶数编号正弦模，其纵向平均值为零。所有横向模、正自由超荷纤维及六份 Weyl 重构均保留。所选系数空间维数至少为 \(2^{50}\)，并在原参数下满足

\[
\|B_zW_{\rm C}T_0\|^2<2^{-3200}\kappa_*p^{-1/2},\qquad p=1+M\ge2.
\]

推导保留真实能壳曲率、横向高频质量、纵向负分支与 Weyl 交叉项，只使用零延拓正弦函数实际具有的一阶正则性。极小常数来自原方案巨大半径和极窄谱高度，不是 BFSS 数值本征态结果。

精确 Gram 归一化后的物理准备仍满足原弱源准入。要达到所选准备空间的完整响应目标，一个充分但**尚未证明**的条件为

\[
\|B_zD_0\|\le\tfrac7{10}\sqrt{\kappa_*},\qquad D_0=U_0-W_{\rm C}T_0.
\]

[物理比较分解](work/physical-comparison-leakage.md) 给出

\[
(B_zD_0)^*B_zD_0=\Xi^*G_z^*G_z\Xi+Y^*B_z^*B_zY,
\]

其中 \(\Xi=W_{\rm C}^*U_0-T_0\)、\(Y=(1-W_{\rm C}W_{\rm C}^*)U_0\)。两项正交，不能相消；第二项完整保留其它通道、连续谱及实际母态点谱。笔记进一步给出具体谱窗 Gram 的充分判据，并用保留全部 16 个超荷的抽象模型说明：小电荷残差和小自由辐射本身不能控制这两个物理量。

## Earlier result

[第三批报告](output/batch-003.md)：固定实际阈值通量同时与全部超荷和 Spin(9) 交织，得到有限能量下的[超自旋选择规则](work/threshold-superspin-selection.md)。不允许的超自旋块的单极消失，固定提取系数获得三阶空间权重。另有 [\(b/55\) 纵向方案](work/longitudinal-admission-optimization.md)及[其算术证书](output/aspect-ratio-certificate.json)；该方案继续保留，但第四批的新系数空间具有更强的辐射抑制。

[第二批报告](output/batch-002.md)：[四次势规范捕获](work/gauge-capture-asymptotic.md)在继承三阶矩估计下给出完整 SU(2) 正点谱计数 \(N_2^+(M)\le C(1+M)^{18}\)，对应 SU(3) 阈值避让宽度 \(cM^{-17}\) 与标量流裕量 \(cM^{-35}\)。[完整超荷通量](work/threshold-charge-flux.md)和[核心残差判据](work/core-incidence-certificate.md)均保留。原 [\(b/32\) 波包修正](work/longitudinal-radiation-repair.md)仍是第四批所用统一谱积分的来源。

[首批报告](output/batch-001.md)：[实际临界通量](work/threshold-aperture.md)给出规范的 \(r^{-7}\) 主项、\(R^{-1/2}\) 壳通量误差和临界对数系数；[核心精确谱系数](work/core-incidence.md)给出 \(L^{11}\lambda_d(L)=(11/2)\|\mathsf A\|^2+O_\delta(L^{-\delta})\)；[全秩规范捕获](work/symmetry-route.md)的辅助引理继续有效；[旧完整立方体的辐射下界](work/radiation-response-floor.md)不被新子空间结论否定。

## Verification

第四批的 [check-zero-average.py](script/check-zero-average.py) 已实际执行，结果见 [zero-average-certificate.json](output/zero-average-certificate.json)。检查涵盖曲率不等式、Fourier 尾常数、能量增长幂、最终严格裕量及正交谱分解的有理数例子；第三批旧常数也已复算一致。

~~~bash
UV_CACHE_DIR=/tmp/bfss-0069-uv-cache uv run --offline python script/check-zero-average.py
~~~

此前的[下界检查](script/check-radiation-floor.py)与[修正检查](script/check-radiation-repair.py)继续保留。所有这些脚本都是常数或代数检查，不是 BFSS 数值对角化，也不证明尚未估计的物理比较。核心实际非零裕量仍未计算。

## Next step

1. 对第四批准备空间估计实际通道内误差谱 Gram 与通道外物理谱 Gram，或认证所给谱窗充分条件；并保留完整源输入补空间。
2. 为核心判据计算实际有限边界电荷 Gram、PDE 残差、紧源行与外部逆常数，检验真正的非零裕量。
3. 对超自旋选择后仍允许的阈值通量重数块寻找动力学消失恒等式、非零下界或实际核心匹配。

在本参数尺度下，继续改善名义自由辐射常数已不再是主要缺口。原高秩点谱目标需要解决上述实际物理问题，而不能由所选波包的辐射抑制直接推出。
