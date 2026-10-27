# BFSS threshold and core continuation

**目标：** 判定 [第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 从源单元第 108 批接续，研究实际通道通量、核心尾幅、物理谱响应，以及完整物理 Hermite/超荷框架中的点谱认证。

**状态：** 已完成八个自然研究批次，最新为 batch 008。原问题仍未解决；未建立任何新秩的正能本征值，也未认证实际点谱排除区间。规范算子代数、辅助截断定理与继承矩估计分别列明；新证明尚待独立审阅。

**一句话结论：** 第八批改用真实空间局域化，得到精确 IMS 恒等式和完整有限球高频下界，并将一个点谱排除判据改成固定半径、零惩罚的第 128 个局部残差能级测试；实际严格不等式与矩常数仍未求得。

## Source

只读源固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，第八批再次核对其 main，仍是第 108 批。

只修改本尝试，题面、其它题目/尝试与源仓库均不修改。来源记录：[首批](input/source.json)、[第二批](input/source-batch-002.json)、[第三批](input/source-batch-003.json)、[第四批](input/source-batch-004.json)、[第五批](input/source-batch-005.json)、[第六批](input/source-batch-006.json)、[第七批](input/source-batch-007.json)、[第八批](input/source-batch-008.json)。辅助解析论证不等于对继承研究链的独立验证。

## Latest result: batch 008

报告：[batch-008.md](output/batch-008.md)。证明：[空间超荷双侧界](work/spatial-charge-enclosure.md)与[固定半径排除判据](work/finite-radius-charge-exclusion.md)。

保留原始物理超荷 \(Q^2=H_N\) 及辅助残差形式

\[
\mathfrak f_{a,\tau}[u]=\|(Q-a)u\|^2+\tau\langle u,\mathcal O u\rangle,
\qquad \mathcal O=-\Delta+|X|^2+1.
\]

真实位置上的径向余弦/正弦分割满足精确局域化恒等式。以惩罚项控制过渡环带质量后，相对误差为

\[
x_R=\frac{\pi^2(1+2\tau)}{8\tau R^4}.
\]

若 \(\nu_{R,k}\) 是半径 \(2R\) 球内的完整物理 Dirichlet 超荷残差形式能级，则

\[
\frac{\min\{\nu_{R,k}(a,\tau),\tau(1+R^2)\}}{1+x_R}
\le\lambda_k(a,\tau)\le\nu_{R,k}(a,\tau),\qquad\tau>0.
\]

局部量 \(\nu_{R,k}\) 另有完整有限参考矩阵的显式双侧包围：保留一阶动量耦合，并把全部高频误差计入已给常数，固定球与惩罚下上下界收敛。该局部包围在 \(\tau=0\) 仍成立。矩阵是全超荷输出的形式 Gram，不是压缩超荷的平方。整个截断定理不依赖本征态矩估计，也没有把 Dirichlet 边界能级当作原模型本征值。

点谱应用则单独假定实际整个能量本征空间满足 \(\|\sqrt{1+|X|^2}u\|\le C_*\|u\|\)。当 \(1+R^2>C_*^2\) 时，真实正能原子必须满足

\[
\nu_{R,128}(\sqrt e,0)\le
\Theta_R(C_*):=\frac{\pi^2C_*^2}{8R^2(1+R^2-C_*^2)}.
\]

因此若能以完整有限矩阵严格证明相反不等式，就可在固定半径直接排除该原子，无需取小惩罚或小谱高度极限。第 128 个能级来自一个正能超多重态中固定超荷正号分支的重数；完整 Hamiltonian 重数仍为 256 的倍数。有限矩阵本身没有被假定具有这种简并。加上电荷能量的 Lipschitz 网格误差，可覆盖连续能量区间。

**边界：** SU(3) 完整能带应用仍需尚未数值化的继承 \(C_M\)。没有计算局部物理矩阵、得到严格排除裕量、证明原子持久性，或排除任何实际能量区间。空间半径的 \(\tau^{-1/4}\) 误差尺度并非完整算法的复杂度改善保证。

## Earlier result: batch 007

[第七批](output/batch-007.md)的[占据局域化](work/charge-occupation-localization.md)证明 \((1-P_{m+2})QP_m=0\)，并完整计入四个非对角占据跃迁；[紧性超荷证书](work/compact-charge-certificate.md)给出另一套显式 Hermite 双侧界。统一振子矩预算下持续趋零的完整超荷残差推出真正 BFSS 原子，但该序列尚未构造。

完整 Yukawa 界 \(\|V_F(X)\|\le4\sqrt{2N(N^2-1)}|X|\) 继续有效；SU(3) 振子预算为 \(K_M=2M+32\sqrt3 C_M+C_M^2\)，其中 \(C_M\) 未定量化。

## Earlier result: batch 006

[第六批](output/batch-006.md)的[完整点谱检测](work/complete-hermite-atom-detector.md)在继承一阶矩下给所有正能带本征态提供有限 Hermite 可见性 \(\Pi_eP_n\Pi_e\ge3\Pi_e/4\)。[全 Hamiltonian 残差](work/hermite-full-residual.md)仍需四层输出，固定非实谱点的矩形最小二乘收敛。

此前实际 SU(3) Gaussian/费米真空列得到的 234 只是单列压缩能量，完整残差并不小，不是本征态证书；历史计算保持原样，不扩展算例。

## Earlier result

[第五批](output/batch-005.md)在固定物理准备下控制所选好能量与大维输入的完整响应；未覆盖被舍弃方向。[完整证明](work/frozen-preparation-energy-selection.md)。

[第四批](output/batch-004.md)的[零平均辐射](work/zero-average-radiation.md)保留能壳曲率与全部 Weyl 交叉项；[物理比较分解](work/physical-comparison-leakage.md)保留通道内外两个正谱项。

[第三批](output/batch-003.md)给出固定实际阈值通量的[超自旋选择规则](work/threshold-superspin-selection.md)。禁止单极不等于全通道点谱排除。

[第二批](output/batch-002.md)的[四次势规范捕获](work/gauge-capture-asymptotic.md)在继承矩估计下给出 \(N_2^+(M)\le C(1+M)^{18}\)；[完整超荷通量](work/threshold-charge-flux.md)和[核心残差判据](work/core-incidence-certificate.md)保留。

[首批](output/batch-001.md)的[临界通量](work/threshold-aperture.md)、[核心精确谱系数](work/core-incidence.md)、[全秩规范捕获](work/symmetry-route.md)和[旧完整立方体辐射下界](work/radiation-response-floor.md)保留。核心尾幅实际非零裕量仍未计算。

## Verification

第八批为解析推导，内部检查了超荷符号的 1/2 因子、位置截断的精确交叉抵消、Lipschitz 截断与零迹形式域、环带质量的额外逆平方、完整一阶高频耦合、min--max 余维、参考谱简并以及 128/256 重数区别。没有独立审阅或机器证明，也没有新增数值算例与脚本。

此前各批的已发布脚本及输出均作为历史记录保留，未重算或改写。新的定理不宣称那些脚本已验证第八批的解析证明。

## Next step

1. 对实际完整物理局部形式矩阵建立严格解析下界，或给出带完整误差的有限矩阵包围；不能把未求值判据当作已排除的谱区间。
2. 为完整 SU(3) 能带排除定量化 \(C_M\)；或直接构造有统一紧性预算的持续小残差分支以证明真实正能原子。
3. 继续处理物理源补空间、核心尾幅及允许阈值通量块的动力学缺口，无必要时不增加算例。

第八批提供了独立于占据截断的显式空间/频率下界，并去掉一个条件性排除判据中的惩罚极限；原始高秩正点谱断言仍未决定。
