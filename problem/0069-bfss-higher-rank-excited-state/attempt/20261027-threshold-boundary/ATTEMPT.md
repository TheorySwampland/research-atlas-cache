# BFSS threshold and core continuation

**目标：** 判定 [第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 接续源单元第 108 批，研究通道通量、核心尾幅、完整物理残差及真正超自旋扇区中的变分认证。

**状态：** 已完成十个自然研究批次，最新为 batch 010。原问题仍未解决；没有新的高秩正能本征态或实际排除区间。第十批构造精确保留超自旋的局部多项式试探映射，但尚未证明其能量低于有效的全算子扇区阈值。

**一句话结论：** 第十批不再仅以谱隙压住 Clifford 匹配误差，而用原始超荷的有限多项式将不需要的分支精确消去，得到真正超自旋试探空间及全输出能量 Gram；代价是高微分阶数和高能权重放大，实际束缚不等式仍未闭合。

## Source

只读源固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，本批再次核对其 main，仍是第 108 批。只写本尝试；题面、其它题目/尝试及源仓库不修改。

来源记录：[首批](input/source.json)、[第二批](input/source-batch-002.json)、[第三批](input/source-batch-003.json)、[第四批](input/source-batch-004.json)、[第五批](input/source-batch-005.json)、[第六批](input/source-batch-006.json)、[第七批](input/source-batch-007.json)、[第八批](input/source-batch-008.json)、[第九批](input/source-batch-009.json)、[第十批](input/source-batch-010.json)。规范算子代数与外部动力学命题分开列明，未独立审计整条继承研究链。

## Latest result: batch 010

报告：[batch-010.md](output/batch-010.md)。证明：[局部超自旋筛选](work/local-superspin-filter.md)与[筛选后的束缚形式](work/filtered-binding-form.md)。

在完整物理多重态映射空间上定义

\[
\mathcal A U=\frac1{16}\sum_{\alpha=1}^{16}Q_\alpha U\gamma_\alpha,
\qquad c_8=\prod_{j=0}^{7}(1-j^2/64).
\]

得到精确恒等式

\[
\boxed{\mathcal Z=c_8^{-1}\prod_{j=0}^{7}
(\mathcal A^2-j^2\mathbb H/64)=\mathbb H^8\mathcal E.}
\]

\(\mathcal E\) 只保留由 \(I\) 与辅助手征矩阵 \(\Gamma\) 表示的两个极端 Clifford 字符，并在物理零能空间上为零。所有中间分支被多项式精确消去。另一独立表达式是消去能量分母后的偶 Clifford 平均；没有在构造中应用 \(H^{-1/2}\) 或其它非局部投影。

\(\mathcal Z\) **不是**有界投影：它在保留分支上乘以 \(H^8\)。结论用于明确的全局 Schwartz 或光滑紧支撑物理试探，未把高阶算子的定义域混同于一次超荷形式域。

加上局部辅助条件 \(U\Gamma=\epsilon U\)，筛选后的空间恰为一个实际正能超自旋重数空间的拷贝。种子的局部对角 Spin(9) 标签成为每个物理输出列的真正超自旋标签。这里需要的是偶 Clifford 匹配，不是将只有 128 个非零辅助列的映射错误宣称为全部奇超荷的交织子。

若种子最高 Hermite 占据数为 \(m\)，筛选后的全部输出在 \(m+32\) 层以内，完整能量形式所需超荷输出在 \(m+34\) 层以内；若另外计算 Hamiltonian 算子残差，则需至 \(m+36\)。中间所有输出行必须保留，特别是每次 \(\mathcal A\) 作用会翻转辅助手征。

令 \(\Phi=\mathcal ZS_m\)，其精确有限矩阵为

\[
\mathsf G=\Phi^*\Phi,\qquad
\mathsf E=\frac1{16}\sum_\alpha(Q_\alpha\Phi)^*(Q_\alpha\Phi).
\]

在可靠的实际超自旋扇区本质谱阈值 \(T_\lambda>0\) 下，若某个 \(r\) 维系数空间真正满足

\[
\mathsf G\succeq gI>0,\qquad
\mathsf E\preceq q\mathsf G,\qquad q<T_\lambda,
\]

就有至少 \(256r\) 个物理正能本征向量，能量位于 \((0,q]\)，未必处于同一能量。此处不再需要第九批的匹配误差阈值或电荷中心优化，但矩阵及试探族也已改变，不能据此宣称不变计算的数值改进倍数。

**实际代价：** 若种子的保留分支对应 \(v\)，筛选后能量商为

\[
\frac{\langle v,h^{17}v\rangle}{\langle v,h^{16}v\rangle}
\ge\frac{\langle v,hv\rangle}{\|v\|^2}.
\]

筛选解决的是精确角动量标签，不是自动降低能量。分母可能很小甚至为零，因此保留严格归一化证书及逐因子误差预算。未证明筛选试探的形式范数稠密性，只有对每个实际正能本征多重态的非零可见性结论。

**边界：** 没有计算实际 \(\mathsf G,\mathsf E\)，没有通过任何上述严格束缚测试。SU(3)、\(\lambda_3>6\) 的全算子阈值仍继承源单元的定性结论及审阅状态，常数未定量化；通道模型阈值不能替代它。筛选代数对任意固定秩有效，并不意味着所有秩都有正扇区阈值。

## Earlier result: batch 009

[第九批](output/batch-009.md)的[完整超荷匹配](work/complete-charge-matching.md)给出局部残差
\(\frac1{16}\sum_\alpha\|Q_\alpha U-aU\gamma_\alpha\|^2\)
及不匹配分支谱隙 \(15a^2/64\)。[有限束缚证书](work/multiplet-binding-certificate.md)在有效全算子扇区阈值下给出严格残差测试。它仍有效，且比新多项式筛选所需输出阶数低；尚无通过该测试的试探空间。

## Earlier result

[第八批](output/batch-008.md)：[空间超荷双侧界](work/spatial-charge-enclosure.md)及[固定半径排除判据](work/finite-radius-charge-exclusion.md)，后者另需有效本征空间一阶矩。

[第七批](output/batch-007.md)：[占据局域化](work/charge-occupation-localization.md)与[紧性超荷证书](work/compact-charge-certificate.md)，含完整 Yukawa 界 \(4\sqrt{2N(N^2-1)}|X|\) 和两层全超荷输出。

[第六批](output/batch-006.md)：[完整点谱检测](work/complete-hermite-atom-detector.md)与[四层全 Hamiltonian 残差](work/hermite-full-residual.md)。历史 Gaussian 列不是本征态证书，未继续扩展算例。

[第五批](output/batch-005.md)：[固定准备的能量选择](work/frozen-preparation-energy-selection.md)控制所选好能量与输入，不控制被舍弃方向。

[第四批](output/batch-004.md)：[零平均辐射](work/zero-average-radiation.md)与[物理比较分解](work/physical-comparison-leakage.md)，保留真实能壳与通道内外谱项。

[第三批](output/batch-003.md)：[固定阈值超自旋选择](work/threshold-superspin-selection.md)。[第二批](output/batch-002.md)：[谱计数](work/gauge-capture-asymptotic.md)、[完整超荷通量](work/threshold-charge-flux.md)、[核心残差判据](work/core-incidence-certificate.md)。

[首批](output/batch-001.md)：[临界通量](work/threshold-aperture.md)、[核心谱系数](work/core-incidence.md)、[全秩规范捕获](work/symmetry-route.md)、[旧立方体辐射下界](work/radiation-response-floor.md)。核心尾幅的实际非零裕量仍未计算。

## Verification

第十批以多项式谱值和偶字符平均两种推导核对同一恒等式，并检查右 Clifford 因子顺序、两极端分支、零能贡献、辅助手征翻转、超自旋协变、明确的多项式域、32/34/36 层输出、非零归一化和能量矩比值。Clifford 平均是已有理论，未声称发明该通用方法。

本批没有数值算例、物理仿真、新检查脚本、机器证明或独立审阅。以前的研究文件、脚本及输出均保持原样。新的解析证明未宣称由旧脚本验证。

## Branch maintenance

第九批已核对本尝试 8 个临时分支对应 PR #1--#8 均已合并。**删除仍待执行。** 本批环境复查仍不能解析 github.com，亦无 gh 可执行程序；没有执行远端删除。保留[待清理清单](output/branch-cleanup-pending.json)及[带 SHA 租约的清理脚本](script/cleanup-branch.sh)，不新增临时分支。

## Next step

1. 在精确筛选后的物理超自旋试探族中，证明一个真正低于全算子扇区阈值的能量上界，并控制 \(H^8\) 带来的高能权重；不能把筛选恒等式本身当作束缚结论。
2. 为 SU(3) 可用扇区建立定量有效阈值与可处理的非零种子；没有正扇区阈值时，继续寻求统一紧性或其它嵌入点谱机制。
3. 保留物理源补空间、核心尾幅、阈值通量及能带矩常数的独立动力学缺口，无必要时不增加算例。

第十批解决的是精确局部超自旋试探的构造与完整有限输出接口；原始高秩正点谱断言尚未决定。
