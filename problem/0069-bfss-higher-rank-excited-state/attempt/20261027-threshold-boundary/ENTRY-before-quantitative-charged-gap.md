# BFSS threshold and core continuation

**目标：** 判定[第 69 题](../../problem.md)：每个固定 N>=3 的未形变、去质心、规范单态 BFSS Hamiltonian 是否有无界正点谱。

**状态：** 最新编号批次仍为 batch 018；本次为“无谱窗压缩的完整力模型排斥”续篇，接续 `a45554581d009f8aefe8dfa4358499d362c9d39c`。原问题仍未解决，没有新的高秩正能本征态或原始父算子的谱排除区间。

**本次结论：** 在明确高角动量范围中，不用本征态方程、时间平均或能量窗投影，直接得到完整五阶力模型高于最低允许通道能量的排斥下界。全部子能级、跨能级相干项及其重复回流均保留；原始父算子的高阶余项和快补空间尚未纳入这一结论。

## Current continuation

报告：[无压缩力模型排斥](output/continuation-uncompressed-force-repulsion.md)。证明：[瞬时相干力强制估计](work/su2-coherent-force-coercivity.md)、[完整子谱模型的排斥下界](work/su3-uncompressed-force-repulsion.md)。来源：[固定版本记录](input/source-uncompressed-force-repulsion.json)。

对全部普通子标签 mu_2>=ell>14，保留完整 Clifford 纤维及允许的带荷颜色空间。将颜色平均的横向振子估计在加入 Yukawa 项前优化，再与独立径向/角向逆平方估计组合，得到任意归一化相干态的

\[
\langle U\rangle\langle T\rangle^2\ge3L_\ell^2D_\ell/32,
\qquad \langle T\rangle\le\langle h\rangle/\chi_\ell.
\]

其中 L_ell、D_ell、chi_ell 均为证明中给出的有限权重显式常数，不含未知本征态矩或谱隙。定义

\[
K_\ell=(3L_\ell^2D_\ell\chi_\ell^2/32)^{3/2},
\qquad \mathcal M=(|\nabla U|^2+V_F(\nabla U))/4.
\]

原始力多项式与完整 Yukawa 范数给出

\[
\langle\mathcal M\rangle\ge K_\ell/\langle h\rangle^3-24.
\]

这里 h 的期望不是本征值；不同子能量间的全部相干项均保留。进一步对 E^{-3} 取凸切线，得到作用于整个子 Hilbert 空间的线性形式不等式

\[
\boxed{\mathcal M+\frac{3K_\ell}{\Lambda^4}h
\ge\left(\frac{4K_\ell}{\Lambda^3}-24\right)I.}
\]

这一步不是仅证明一个低能窗内的正矩阵，而是以显式的子能量预算支付其完整补空间。因此在此范围内，不需要再假定模型演化留在准备窗内，也不需要控制微小子谱分母。

对完整五阶系数 Hamiltonian

\[
\mathsf H_a=T_C+h+a(C)\mathcal M,
\]

设 e_* 为最低允许子通道能量、Lambda>=e_*，并令 nu=3K_ell/Lambda^4、gamma=K_ell/Lambda^3-24。若 gamma>0、0<=nu a<=1，则

\[
\boxed{\mathsf H_a\ge T_C+e_*+\gamma a(C).}
\]

所有子能级和相互跃迁均包含在这个闭形式结论中，中心动能没有损失。该**模型**没有低于 e_* 的谱，也没有恰处于 e_* 的 L2 本征态；不排除高于阈值的嵌入点谱。

对普通父标签 rho，标量快基态通道强制 mu_2>=rho_3-2，可取 ell=rho_3-2。只有将 e_* 识别为真正父算子的本质谱底时，才另用源单元已列明的全算子外部定理。在固定正阈值角动量射线 rho/k->(a,b,c,d)、c>0 上，选 Lambda=E_0 k^(4/3) 高于通道底，则 gamma 为 k^2 阶、nu 为 k^(2/3) 阶。对于实际 a=(sqrt(3/2)R)^(-5) 和 R=k^(1/3)L，排斥项为 k^(1/3)L^(-5) 阶，用于支付子能量混合的比例仅为 O(k^(-1)L^(-5))。

**严格边界：** 此处是完整子谱的五阶残余模型，不是完整 H_3 的直接下界。源单元的六阶误差仍只具有其明确的有限源估计，尚未给出对所有高能系数字段成立、相对于 k^2 R^(-5) 的小形式界。物理快图、全部快补空间、投影/坐标边界流及其它形状区域仍须联合处理。e_* 是最低允许通道能量，不能替换为任意更高的指定子本征能量。

## Remaining task

在本次高角动量范围中，完整五阶力模型内部的子能级回流已经不再是符号判断的缺口；下一目标是实际父算子的余项与快图耦合相对于上述显式排斥量的统一控制。此前尖锐局部快间隙、实际混合 Yukawa 源的转移矩与尾界继续作为互补输入，不能在未支付投影边界和物理余项时宣称已经获得全局 Feshbach 逆。

领先经典 SU(3) 紧核心路线已由第十八批任意角动量定理覆盖，不重复改变颜色形状、位置秩或角动量比例来寻找相同领先机制。固定低角动量的高径向激发、其它非紧尺度及其它秩仍不由本次结论决定。

## Preserved history

此前入口逐字归档为[本次续篇前的入口](ENTRY-before-uncompressed-force-repulsion.md)，Git blob 为 `f8663cca5d31dd9a7003101a55bd845fefaa0e30`，其相对链接保持有效。该归档继续链接前两份历史入口，全部早期文件索引保留。

[尖锐能量平移与实际跃迁](output/continuation-sharp-shifted-gap.md)、[能量平移快模间隙](output/continuation-energy-shifted-fast-gap.md)、[内禀块局域化](output/continuation-intrinsic-block-localization.md)、[主颜色超额](output/continuation-dominant-color-excess.md)、[阈值定量刚性](output/continuation-threshold-rigidity.md)、[第十八批](output/batch-018.md)及所有更早证明、报告、脚本和来源记录均未改写。

## Source and maintenance

只读源固定于 `TheorySwampland/bfss-matrix-model@104716666422a5bb310d009b335baf713fea58a5`，本轮核对 main 未变。初始远端基线为 `7b6a3310fb9d36d07a3cd8be5a0e9bc171b434f1`；只写本尝试，按最新 main 的预期 SHA 快进发布并保留并发修改。

本次为解析研究，仅进行新推导必需的系数、凸性方向、全颜色空间和闭形式定义域检查。没有新增数值算例、谱对角化、研究脚本、独立复核、机器证明或不可用的子智能体执行记录。未新增临时分支；旧分支删除未执行，原有待清单与清理脚本保持原样。
