# BFSS threshold and core continuation

**目标：** 判定[第 69 题](../../problem.md)：每个固定 N>=3 的未形变、去质心、规范单态 BFSS Hamiltonian 是否有无界正点谱。

**状态：** 最新编号批次仍为 batch 018；本次为“带荷阈值与快模间隙的定量化”续篇，接续 `597cef09ec054bf2f4c512d5fc1894035082e8be`。原问题仍未解决，没有新的高秩正能本征态或全局点谱排除区间。

**本次结论：** 把此前只有定性收敛的带荷子阈值推进到有限尺度误差界，并量化实际物理最高权试探的上界。整个局部快补空间相对于尖锐阈值的充分分离半径可取 O(k^(5/6)sqrt(log(k)))，不再含未知谱亏损 D_k。完整父算子的相对高阶余项仍未闭合。

## Current continuation

报告：[定量带荷间隙续篇](output/continuation-quantitative-charged-gap.md)。证明：[有限 Gauss 缺陷与带荷子阈值](work/su2-quantitative-charged-threshold.md)、[定量尖锐阈值与完整快模间隙](work/su3-quantitative-sharp-fast-gap.md)。来源：[固定版本记录](input/source-quantitative-charged-gap.json)。

新的经典不等式保留实际 Gauss 误差，而不先令其为零：对 SU(2) 完整角动量参数 l_1>=l_2>=l_3、l_2>0，

\[
H_B\ge\left(1-\frac{|\mathcal G|^2}{4(l_2^2+l_3^2)}\right)_+^{2/3}F(l_1,l_2,l_3).
\]

证明利用完整角动量尾不等式，误差只除以第二协方差本征值，没有除以可能为零的第三个本征值。结合正的 Gaussian 相空间概率、完整角动量方差和颜色 Casimir，在 mu_2>=ck、mu_1<=Mk、e_2(mu,tau)<=E_0 k^(4/3) 上得到

\[
e_2(\mu,\tau)\ge k^{4/3}F(\mu_1/k,\mu_2/k,\mu_3/k)
-Ck^{5/6}-C_G\tau(\tau+1)k^{-2/3}.
\]

下界常数在证明中显式给出。能量上限本身也显式限制 mu_1/k，因此可用于整个允许子标签集合。所有带荷子态和完整 Clifford 纤维均保留。

另一方面，对已有精确最高权调和多项式构造收缩的规范/旋转不变形状包络，完整支付归一化与动能。它在重合形状和第三权重为零时仍给出统一上界。对父标签 rho_3>=ck、rho_1<=Ak，最低允许普通通道能量满足

\[
\tau_\rho=k^{4/3}F(\rho_2/k,\rho_3/k,\rho_4/k)
+O_{c,A}(k^{5/6}\sqrt{\log(k+2)}).
\]

下侧可去掉对数。将 tau_rho 识别为实际父算子的本质谱底，仍以源单元已列明的完整外部阈值定理为前提；并未由模型直接推断。

对每个快占据 j，完整物理约束给出 mu_i>=rho_(i+1)-j-2、tau<=j/2。新的定量下界与高占据处的环境子 Hamiltonian 非负性合成作用于**全部占据级**的

\[
h_2^{amb}\ge k^{4/3}f_\rho-C_0k^{5/6}-Vk^{1/3}\mathcal N_f.
\]

代入已证明的原始物理局部形式比较，得到

\[
q_3[\Psi]\ge(\tau_\rho+\sqrt{3/2}R_0)\|\Psi\|^2,
\qquad R_0\ge\max\{2^{20},C_*k^{5/6}\sqrt{\log(k+2)}\}.
\]

适用域仍是明确的标量法向管、实际平测度拉回和逐纤维快真空正交条件。常数由新下界及实际试探的有限预算定义，不含未知子谱收敛模。该尺度仍大于自然的 k^(1/3)，没有把此前单个 Yukawa 源像的自然尺度间隙推广成整个补空间的自然尺度定理。

## Remaining task

本次关闭了尖锐局部快间隙中的定量收敛率缺口，并未关闭全局谱问题。局部受约束形式不是完整 Hamiltonian 的约化子空间；仍须将实际快图、高阶余项、投影及坐标边界流、其它形状区域合入同一全算子估计。

上一续篇已证明：在明确高角动量范围内，保留完整子谱和全部跨能级相干项的五阶力模型有 k^2 R^(-5) 阶排斥。下一动力学任务依然是让原始父算子的余项与慢快耦合相对于此正量受控，不能仅凭新的局部间隙宣称获得全局 Feshbach 逆。

领先经典 SU(3) 紧核心路线由第十八批任意角动量定理覆盖，不重复改变颜色形状、位置秩或不等角动量来搜索同一领先机制。其它角动量尺度、固定低角动量的高径向激发以及其它颜色秩仍不由本次结论决定。

## Preserved history

此前入口逐字归档为[本次定量化前的入口](ENTRY-before-quantitative-charged-gap.md)，Git blob 为 `9194e9990adc3a885620fb87cfb2a56fc94df556`。该归档继续连接全部早期入口，原有相对链接与文件索引保持有效。

[无谱窗压缩的力模型排斥](output/continuation-uncompressed-force-repulsion.md)、[尖锐能量平移与实际跃迁](output/continuation-sharp-shifted-gap.md)、[能量平移快模间隙](output/continuation-energy-shifted-fast-gap.md)、[内禀块局域化](output/continuation-intrinsic-block-localization.md)、[主颜色超额](output/continuation-dominant-color-excess.md)、[阈值定量刚性](output/continuation-threshold-rigidity.md)及全部编号批次的原文件均保留。

## Source and maintenance

只读源固定于 `TheorySwampland/bfss-matrix-model@104716666422a5bb310d009b335baf713fea58a5`，本轮核对 main 未变。初始远端基线为 `d4674b2931b240ca0ecfbf37a0fdf85578e954a9`。仅写本尝试，按最新 main 预期 SHA 快进发布，保留所有并发修改。

本次为解析探索，只作新推导必需的代数、定义域、尺度和归一化检查；没有数值算例、谱对角化、研究脚本、独立复核、机器证明或不可用的子智能体执行记录。未新增临时分支；旧分支删除未执行，原有待清单和清理脚本保持原样。
