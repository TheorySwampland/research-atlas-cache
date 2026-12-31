# BFSS threshold and core continuation

**目标：** 判定[第 69 题](../../problem.md)：每个固定 N>=3 的未形变、去质心、规范单态 BFSS Hamiltonian 是否有无界正点谱。

**状态：** 最新编号批次仍为 batch 018；本次为“尖锐能量平移与实际 Yukawa 跃迁”续篇，接续 `8898a329c499c8f92636f2f8083da94c92b058f3`。原问题仍未解决，没有新的高秩正能本征态或全局点谱排除区间。

**本次结论：** 在已列明的全算子阈值定理前提下，整个局部快补空间可以相对于实际尖锐阈值取得正间隙，所需半径为 R_k=o(k^(4/3))，但尚无显式收敛速率。另一方面，实际混合 Yukawa 源有精确标量 Gram、显式向下能量矩及任意固定幂的跃迁尾界；其正确截断后的物理源像已能在自然高角动量尺度上取得相对于实际子本征能量的正间隙。这两种范围不能混同。

## Current continuation

报告：[尖锐能量平移与跃迁续篇](output/continuation-sharp-shifted-gap.md)。证明：[带荷子阈值与整个局部快补空间](work/su2-charged-threshold-bridge.md)、[实际混合 Yukawa 源的能量转移](work/su3-mixed-yukawa-energy-transfer.md)。来源：[固定版本记录](input/source-sharp-shifted-gap.json)。

对普通父标签 rho^(k)/k -> (a,b,c,d)、c>0，完整快占据 j 对子标签与颜色自旋给出

\[
\mu_i\ge\rho_{i+1}-j-2\quad(i=1,2,3),\qquad\tau\le j/2.
\]

新证明将尖锐 SU(2) 半经典下界推广到 tau=o(k) 的带荷子系统：缩放后的完整 Gauss Casimir 趋零，因此极限测度满足经典 Gauss 约束，而不是在有限 k 时擅自删去带荷子态。

对每个 E_k/k^(4/3)->F(b,c,d)，拼接全部低快占据与全部高快占据，得到存在

\[
k^{1/3}=o(R_k),\qquad R_k=o(k^{4/3}),\qquad
q_3[\Psi]\ge(E_k+\sqrt{3/2}R_k)\|\Psi\|^2.
\]

该式作用于此前明确的局部标量法向管及快基态正交形式。在继承的尖锐普通扇区全算子阈值定理下，E_k 可取实际本质谱阈值。半径公式中保留低占据带荷谱亏损 D_k；已证明其为 o(k^(4/3))，尚未求出有效收敛速率，不能将结果宣传成整个快补空间在 R=O(k^(1/3)) 上的尖锐间隙。

实际混合 Yukawa 顶点 V_Y 从标量快真空产生的源 S_C 满足

\[
S_C^*S_C=192I/\omega,\qquad J_C=\sqrt{\omega/192}S_C,
\qquad J_C^*J_C=I,\quad\mathcal N_fJ_C=2J_C,
\quad\omega=\sqrt{3/2}|C|.
\]

包括全部子系统与中心 Clifford 方向。若 h_2 psi=e psi，则完整带荷输出上的精确转移恒等式为

\[
J_C^*h_2^{amb}J_C=h_2^{amb}-V_{F,2}/24,\qquad
\|(h_2^{amb}-e)J_C\psi\|^2=\frac23\langle|B|^2\rangle_\psi.
\]

令 beta_mu=sqrt(3/8)(mu_2-16sqrt(2)+2)>0，原始本征方程给出显式矩界

\[
\langle1+|B|^2\rangle\le(1+e/\beta_\mu)^2+1/(8\beta_\mu).
\]

因此，向下能量跃迁的宽度为 O(e/mu_2+1)，不再以整个 e 为预算。完整加权图范数证明进一步给出：在 mu_2>=c_0 k、e<=E_0 k^(4/3) 的族上，对每个固定 N，低于 e-Delta 的源输出权重至多为 C_N(k^(1/3)/Delta)^(2N)。所有带荷本征态与可能的连续谱均保留；没有宣称 N 增长时的统一性或指数尾界。

对该源作实际子坐标截断和径向快坐标截断，后者的完整 Gram 仍能精确标量归一化，且快真空正交性不被破坏。经准确测度拉回原物理空间后，有

\[
q_3[\Psi]\ge(e+\sqrt{3/2}R_0)\|\Psi\|^2,
\qquad R_0\ge\max\{2^{20},4e/(2^{-12}\beta_\mu)\}.
\]

这里 e 是真实子本征能量。该半径在上述高角动量族中是 O(k^(1/3))，但结论只覆盖完整混合 Yukawa 源像，不覆盖所有快补空间向量。该差别与上一续篇的非尖锐标量基线障碍均已在证明中明确。

## Remaining task

局部快正交形式不是全 Hamiltonian 的约化子空间；源输出的跃迁尾很小，也不排除谱分母很小。当前结果没有给出全局 Feshbach 逆或完整束缚修正符号。

下一步应把其它原始耦合顶点及重复回流也纳入实际子能量预算，并控制校正快基态图、投影尾部和边界流，使局部正间隙能够参与完整全局谱论证。整个快补空间的 D_k 速率仍有独立定量任务，不能用一个源顶点的精确矩界直接替代。

领先经典 SU(3) 紧核心路线已由第十八批覆盖；不重复通过改变颜色形状、位置秩或不等角动量寻找相同领先束缚机制。

## Preserved history

此前入口逐字归档为[本次续篇前的入口](ENTRY-before-sharp-shifted-gap.md)，Git blob 为 `12da39a39e1117af9d242810513185cc82e8aeb1`，其相对链接保持有效。该归档还链接[更早的完整入口](ENTRY-before-energy-shifted-fast-gap.md)。

[能量平移快模间隙](output/continuation-energy-shifted-fast-gap.md)、[内禀块局域化](output/continuation-intrinsic-block-localization.md)、[主颜色超额](output/continuation-dominant-color-excess.md)、[阈值定量刚性](output/continuation-threshold-rigidity.md)、[第十八批](output/batch-018.md)及所有更早证明、报告、脚本和来源记录均保留原文件。

## Source and maintenance

只读源固定于 `TheorySwampland/bfss-matrix-model@104716666422a5bb310d009b335baf713fea58a5`，已核对 main。初始远端基线为 `386a3fb62ed8ad79b9be146f568d22519fbe0d0f`；只写本尝试，按最新 main 的预期 SHA 快进发布并保留并发修改。

本次为解析研究，仅作新推导必要的内部代数、全颜色空间、尺度和定义域检查。没有数值算例、玩具谱模型、新研究脚本、独立复核、机器证明或子智能体执行记录。未新增临时分支，旧分支删除未执行，原有待清单与清理脚本保持原样。
