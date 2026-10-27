# BFSS threshold and core continuation

**目标：** 判定 [第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 接续源单元第 108 批，研究通道通量、核心尾幅、完整物理残差及真正超自旋扇区中的变分认证。

**状态：** 已完成十三个自然研究批次，最新为 batch 013。原问题仍未解决；没有新的高秩正能本征态或实际排除区间。第十三批补上精确筛选后试探空间的形式域稠密性，并控制筛选的高能放大；尚无实际束缚不等式通过认证。

**一句话结论：** 局部超自旋筛选后的完整有限 Hermite 空间确实构成目标能量形式域的核心，不再只有非零重叠；紧时间预滤波为 \(H^8\) 放大提供统一的范数及能量误差预算，但不自动产生非零低能权重。

## Source

只读源固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，本批复查其 main 仍为第 108 批。以当前远端 `41309854d46e81cc28431d5ef527080c491b550c` 为发布基线，保留其中已有的第十一、十二批报告；旧入口仍标第十批，本次一并更新索引。只写本尝试；题面、其它题目/尝试及源仓库不修改。

来源记录：[首批](input/source.json)、[第二批](input/source-batch-002.json)、[第三批](input/source-batch-003.json)、[第四批](input/source-batch-004.json)、[第五批](input/source-batch-005.json)、[第六批](input/source-batch-006.json)、[第七批](input/source-batch-007.json)、[第八批](input/source-batch-008.json)、[第九批](input/source-batch-009.json)、[第十批](input/source-batch-010.json)、[第十三批](input/source-batch-013.json)。规范算子代数与动力学命题分开列明，未独立审计整条继承研究链。

## Latest result: batch 013

报告：[batch-013.md](output/batch-013.md)。证明：[筛选后的形式域核心](work/superspin-filter-core.md)与[有限传播预滤波](work/finite-propagation-prefilter.md)。

沿用第十批的精确局部算子 \(\mathcal Z=\mathbb H^8\mathcal E\)。固定局部对角 Spin(9) 标签和辅助手征后，完整有限 Hermite 种子经 \(\mathcal Z\) 映到实际正能超自旋重数空间。第十三批证明这些像的并集在目标能量形式范数中稠密，并推广到任意固定 Hamiltonian 图范数。

关键是原始超荷的传播速度为 \(1/\sqrt2\)。偶的紧时间光滑化保持完整局部对角标签，将紧支撑 L2 输入变成真正的光滑紧支撑物理场，由此证明各个固定超荷幂的共同核心。筛选的范数和能量形式误差分别由 \(Q^{16}\)、\(Q^{17}\) 控制，而非仅凭一次超荷正则性。没有把非局部匹配投影与空间或 Hermite 截断交换。

因此，完整筛选试探的广义 Rayleigh–Ritz 值单调逼近每个实际亚阈值本征能。在有效全算子扇区阈值之下，任何已经存在的正能态最终都能被某个有限试探空间检出。这不证明该态存在，也未给出实用的所需层数。

为控制 \(H^8\) 的高能放大，取已知平滑标量能窗 \(b\) 支持于 \((\delta,\Lambda)\)，以 \(f(q)=q^{-16}b(q^2)\) 的 Fourier 核构造紧时间近似 \(f_T\)。有限时间后的实际筛选满足

\[
\|\mathcal Zf_T(Q)-b(\mathbb H)\mathcal E\|\le r_{16}(T),\qquad
\|\mathbb H^{1/2}(\mathcal Zf_T(Q)-b(\mathbb H)\mathcal E)\|
\le r_{17}(T).
\]

\(r_j\) 是明确的标量 Fourier 尾导数 L1 范数，笔记给出其完整导数预算。种子支撑于 \(B_R\) 时，输出支撑于 \(B_{R+T/\sqrt2}\)，匹配与超自旋标签始终精确。该估计作用于完整物理 Hilbert 空间，不只作用于一个渐近通道。

若有限输出的归一化最小奇异值确有下界 \(g>0\)，范数及能量平方根总误差为 \(d_0,d_1\)，则实际能量商有界于

\[
\left(\sqrt\Lambda+\frac{\sqrt\Lambda d_0+d_1}{g}\right)^2.
\]

**边界：** 未计算实际传播子、非零归一化、阈值常数或通过严格束缚测试的试探。无低能物理谱时不能凭预滤波得到虚假的正裕量。新核心定理与误差界不使用尚未知的 \(C_M\)，但也不替代缺失的动力学估计。

## Earlier result: batch 011–012

[第十一批](output/batch-011.md)记录了有界预解式正则化仍有高能偏置、纯对称性不能推出束缚的限制。[第十二批](output/batch-012.md)明确指出，筛选后的能量变分收敛需真正的 \(D(H^{17/2})\) 图核心，不能由 Hilbert 稠密或仅 \(H^8\) 核心直接推出。两份既有报告均保持原样；第十三批补证这一图核心并给出有限传播误差预算，仍未提供非循环的实际束缚上界。

## Earlier result: batch 010

[第十批](output/batch-010.md)的[局部筛选](work/local-superspin-filter.md)用原始超荷的有限多项式精确消去中间 Clifford 分支，保留两个极端字符；辅助手征再选择一个真正超自旋重数空间拷贝。[筛选后的束缚形式](work/filtered-binding-form.md)给出完整归一化与能量 Gram。该批仅证明非零重叠、未证明形式稠密性；第十三批补上后者。

完整有限输出仍为：种子层数 \(m\)，筛选后至 \(m+32\)，能量形式的全部超荷输出至 \(m+34\)，若另求 Hamiltonian 算子残差则至 \(m+36\)。这些对象不能混同。原始筛选的高阶能量矩比值通常提高高能权重，不能被当成降能机制。

## Earlier result

[第九批](output/batch-009.md)的[完整超荷匹配](work/complete-charge-matching.md)有非匹配分支谱隙 \(15a^2/64\)；[有限束缚证书](work/multiplet-binding-certificate.md)另需有效全算子扇区阈值，尚无通过测试的试探。

[第八批](output/batch-008.md)：[空间双侧界](work/spatial-charge-enclosure.md)与[固定半径排除判据](work/finite-radius-charge-exclusion.md)，后者另需有效本征空间一阶矩。[第七批](output/batch-007.md)：[占据局域化](work/charge-occupation-localization.md)、[紧性证书](work/compact-charge-certificate.md)、完整 Yukawa 界及两层超荷输出。

[第六批](output/batch-006.md)：[完整点谱检测](work/complete-hermite-atom-detector.md)与[四层 Hamiltonian 残差](work/hermite-full-residual.md)。历史 Gaussian 列不是本征态证书，未扩展算例。[第五批](output/batch-005.md)：[固定准备的能量选择](work/frozen-preparation-energy-selection.md)不控制被舍弃方向。

[第四批](output/batch-004.md)：[零平均辐射](work/zero-average-radiation.md)与[物理比较分解](work/physical-comparison-leakage.md)。[第三批](output/batch-003.md)：[阈值超自旋选择](work/threshold-superspin-selection.md)。[第二批](output/batch-002.md)：[谱计数](work/gauge-capture-asymptotic.md)、[超荷通量](work/threshold-charge-flux.md)、[核心残差](work/core-incidence-certificate.md)。

[首批](output/batch-001.md)：[临界通量](work/threshold-aperture.md)、[核心谱系数](work/core-incidence.md)、[规范捕获](work/symmetry-route.md)、[旧立方体辐射下界](work/radiation-response-floor.md)。核心尾幅的实际非零裕量仍未计算。

## Verification

第十三批内部检查了实际传播速度、偶核的旋转协变、所有固定幂的核心构造、\(16/17\) 阶图范数区别、仅在证明中使用的严格正谱窗逆、Hermite 全输出、Fourier 约定、支撑增长和非零归一化预算。有限传播、幂次核心与 Rayleigh–Ritz 机制是已有理论；具体应用与证明边界已标明。

本批没有数值算例、物理仿真、新研究脚本、机器证明或独立审阅。旧研究文件、脚本及输出保持原样。新的解析证明未宣称由旧脚本验证。

## Branch maintenance

本尝试 8 个已合并临时分支仍在，删除未执行。本批复查仍无分支删除接口，容器也无 gh 且不能解析 github.com。保留[待清单](output/branch-cleanup-pending.json)及[租约清理脚本](script/cleanup-branch.sh)，不新增临时分支。

## Next step

1. 对实际超自旋试探获得非零归一化下界与完整能量上界，真正满足有效全算子扇区阈值；核心稠密性并不替代该不等式。
2. 为 SU(3) 可用扇区定量化阈值。预滤波需同时支付标量 Fourier 尾、完整波传播/图范数误差和高阶有限输出，不能只控制种子的 L2 误差。
3. 无正扇区阈值的秩仍需紧性或其它嵌入点谱机制；物理源补空间、核心尾幅和允许阈值通量块的动力学缺口继续保留。

第十三批关闭的是试探族形式不完备与未受控高能滤波误差，不是高秩正点谱原命题。
