# 第二批续研：逆矩、真实补空间与正弦比例的稳定性

日期：2026-10-31（Asia/Shanghai）。本批接续 [第一批](progress.md)，工作仍位于同一尝试目录。

## 当前结论

本批新增四篇解析记录，推进了零质量基态的占据控制、SU(4) 源的局部电荷估计以及有限轨道的质量选择问题。**修订题目的严格正系数及全秩正弦律仍未证明。**

参考快照仍为 [dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81](https://github.com/TheorySwampland/adjoint-qcd2/tree/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81)。本批继续采用其中的修订真空参考、有序极限、current ground、局部共形源及 tangent framework；这些研究输入保留其原有待独立复核状态。本批证明的是下述新估计和新代数后果，没有重新认证整条参考证明链。

| 新记录 | 获得的结果 | 对最终目标的作用 |
| --- | --- | --- |
| [annular-response.md](../work/annular-response.md) | 实际正 current ground 的全部分数阶逆矩，指数小于一；指定 sign 家族的幂律低端尾界与多对数能差上界。 | 进一步约束可能贡献质量响应的占据区间，仍须证明正配对量。 |
| [endpoint-transport.md](../work/endpoint-transport.md) | 真正的普通 target factor、补空间紧群作用及均匀 Casimir 矩；只用电流的光滑电场平均估计。 | 补上物质抽取中的真实表示和局部二阶矩，留下精确的规范切口接口。 |
| [local-current-variance.md](../work/local-current-variance.md) | 以局部应力控制电流平方的算符型不等式，可转移到局部正常的穿孔源。 | 为混合 collar current 提供独立的局部估计，不要求源有更大电流网的整圆延拓。 |
| [joint-selection.md](../work/joint-selection.md) | 完整八相正 kernel 参数区间、尖锐的正弦比例稳定界及条件期望值伴随恒等式。 | 把物理选择问题化为明确的原子权重、振幅及规范延拓条件。 |

## 一、实际基态的分数阶逆矩

令 \(K\asymp gL\)，在参考的 SU(2) 零质量协变图中取

\[
D_h=1+G_h^2
=1+L_0-hJ_0^3+\frac{h^2}{2}-\frac1{16}.
\]

对于归一化的实际正 current ground \(X_L\)，新结果为

\[
\boxed{
\operatorname{Tr}(X_L^2D_h^{-\beta})
\leq e^{C_0\beta}(1-\beta)^{-C_1}K^{-2\beta},
\qquad 0\leq\beta<1.
}
\]

这里迹包含原有 holonomy 积分及所有未选中自由度。它使用精确基态方程；不能据此给每个只有 \(o(L)\) excess energy 的 tangent family 加上同样的逆矩结论。

证明的新步骤是对 \(D_h^{-\beta/2}X_L\) 使用精确 ground-state IMS 恒等式。所有与分块乘子对易的自由项、单侧反对易子项及共同标量相消。电流跃迁留下

\[
\frac{[f_\beta(d_v)-f_\beta(d_w)]^2}{(d_v-d_w)^2},
\qquad f_\beta(d)=d^{-\beta/2}.
\]

必须先保留这个差分再估计，才能消掉真实软协变频率处的 Coulomb 分母。对实际频率网格作加权 Schur 求和，得到相对于加权范数的能量上界

\[
h_L[D_h^{-\beta/2}X_L]
\leq \frac{Cg^2L}{1-\beta}\,
\operatorname{Tr}(X_L^2D_h^{-\beta}).
\]

第一批的 Hardy 对数强制估计给出相反方向的下界；把两者合并后，对 \(\beta\) 积分即得逆矩公式。其常数在 \(\beta\uparrow1\) 时的恶化被显式控制，而非逐个指数给出未说明的常数。

参考的实际 sign instrument 精确保留 \(D_h\) 的谱分布。固定宽度的 crossing removal 只减少未归一化逆矩，归一化损失有统一界。因此指定的 sharp branches \(A_L,B_L\) 也满足上述逆矩估计。在固定物理带宽 \(Q\) 内，它们的反号 pair measure 满足

\[
\limsup_{L\to\infty}\frac1K
\nu_{Q,L}\{u^2+v^2\leq\eta K^2\}
\leq C_{Q,\beta}\eta^\beta,\qquad 0<\beta<1.
\]

这把第一批对一般有界密度族的对数尾界，提升成实际基态所生成家族的幂律尾界。

对全部模式，另用正的 annihilator 能量和
\(\sum_{\lambda\geq1}\lambda F_\lambda^\dagger F_\lambda\leq CD_h\)，避免对发散的 creator 原始和作估计，得到

\[
\mathcal W_L(A_L,B_L)
\leq C_\epsilon K^{-1}\log^B(e+K).
\]

结合原有精确径向加电流 cross-form 恒等式，指定的中心偶、奇组合满足

\[
0\leq q[V_-]-q[V_+]
\leq C_\epsilon g\log^B(e+gL).
\]

这里 \(B<\infty\) 未优化。各自 excess energy 也有 \(O(g^2L/\sqrt{gL})\) 控制。这些是指定构造的定量加强；参考用另一种局部试态得到的最小奇扇区 \(O(g)\) 上界并未因此改善。

**仍缺什么：** 上述逆矩全部低于临界指数一；加权 Schur 和在一处变成临界调和和。极限配对测度仍可能为零。非零质量的具体目标仍是某一真实 tangent family、某一固定物理带宽及某一占据 annulus 上的正 conductance 下界。上界、紧性和逆矩不能代替这个下界。

## 二、真实补空间作用与均匀 Casimir 矩

在穿孔源上添加一份同长普通辅助费米子圆。取局部光滑旋转 \(U_\theta\)，在穿孔附近为恒等，在受保护长 core 上交换两份场。旋转支撑避开穿孔，故其普通局部偶 unitary 可以由局部正常性转移到源。

关键是保留完整第二输出，而非只取 target 一行：

\[
\psi_{\rm c}=c\psi_{\rm s}-s\psi_{\rm v},
\qquad
\psi_{\rm o}=s\psi_{\rm s}+c\psi_{\rm v}.
\]

普通输出代数恰为
\(U_\theta B(\mathcal F_{\rm v})U_\theta^*\)，是全圆的 type-I factor。源的真实紧群作用同时给出

\[
U_{\rm c}(g)=U_\theta(U_{\rm s}(g)\otimes I)U_\theta^*.
\]

它满足 SU(4) 的完整群法则，与整个 target factor 对易；其完整 isotypic instrument 保留 target 态。这一结论先构造群作用，再估计生成元，没有把任意光滑电流宣称为独立紧群的电荷。

真实生成元的拉回是

\[
Q_{\rm c}^A
=Q_{\rm s}^A(c^2)+Q_{\rm v}^A(s^2)-M^A(cs).
\]

对平移平均后的 cup 输出，current/stress intertwining 与 \(\langle K_{\rm s}\rangle=O((gL)^2)\) 给出局部对角电流的二阶矩控制。混合项 \(M(cs)\) 支撑完全避开穿孔，可由短圆抽取，或下一节的局部算符不等式估计。最终

\[
\boxed{
\langle Q_{\rm c}^2\rangle
=\sum_Rp_{L,R}C_2(R)
\leq C[1+(g\ell)^2].
}
\]

在固定物理宽度 \(\ell\asymp g^{-1}\) 下，这是与 \(L\) 无关的一阶 Casimir 矩；全部后裔和出现的表示均被保留。对任意指定 collar 内可能集中能量的非平移平均态，没有声称这个统一界自动成立。

另一个新估计使用正的低频 Coulomb/rotor 预算，以及 affine 占据和与正常序中心项，得到辅助源中光滑电场平均的完整上界

\[
\boxed{
\langle\overline E_\ell^2\rangle
\leq C[1+(g\ell)^{-2}].
}
\]

真实软模仍留在正的低频形式中。高频尾不需要源拥有 massive full-CAR 圆表示。

## 三、局部电流平方的形式不等式

对普通共形电流，取实光滑 \(f\)，其支撑严格位于非负 \(w=h^2\) 的正区域。定义

\[
A_w=\int\frac{|f|^2}{w},\qquad
B_w=\int w|f'|^2,\qquad
I(w)=4\int|h'|^2.
\]

以物理 cylinder 应力约定，

\[
\mathcal P_w=T(w)+\frac{c}{48\pi}I(w)\geq0.
\]

新局部估计为

\[
\boxed{
J(f)^2\leq CA_w\mathcal P_w+
C\sqrt{A_wB_w}\,I.
}
\]

全局起点是 Sugawara 对 annihilation modes 的正和界；同一 Hermitian color 的 creation commutator 只产生中心项。随后用 \(w+\epsilon>0\) 的普通圆微分同胚把全局正能量转成局部应力，再取正形式极限。证明不需要极限奇异微分同胚作为 unitary 存在。量子能量下界的约定与 [Fewster–Hollands 的原始论文](https://arxiv.org/html/math-ph/0412028v2#S4.SS1) 一致，具体坐标计算在新稿中给出。

两边算符都附属于同一局部偶代数，因此形式不等式可以经局部正常表示转移。对两份费米子的混合 current，其 Sugawara 应力就是两份应力之和，故固定宽度 collar 上

\[
\langle M(f_\ell)^2\rangle
\leq C[1+(g\ell)^2+(\ell/L)^2].
\]

这是局部二阶矩的算符级控制。它本身不消掉全局 rotor 系数，也不构造规范端点；它为已经定义好的真实生成元提供估计。

## 四、八相轨道的完整分类和稳定界

令 \(r=\sqrt2-1\)、\(q=r^2\)。每个正向八相轨道的四个扇区质量极小值，除去整体正振幅 \(A_0\)，恰为

\[
(-1,-b_1,-t,-b_3),\qquad
q\leq t\leq1,\qquad r\leq b_1,b_3\leq t/r.
\]

新稿给出实现参数区间每一点的显式正 kernel 矩阵，并证明必要性。此处正向是逐轨道条件；实际反向竞争分支另有振幅阈值，不能由全局参考排序默默排除。

若奇扇区极小值相同，且 \(t<r\)，则

\[
-\frac{t-q}{1-r}
\leq
\frac{\alpha_{4,2}}{\alpha_{4,1}}-\sqrt2
\leq
\frac{t-q}{r-t}.
\]

这是尖锐区间。若中性条件 Haar 原子为
\(p=c_0+\epsilon\)，其中 \(c_0=q/(1+q)\)，则

\[
t-q=\frac{(1+q)\epsilon}{1-c_0-\epsilon}.
\]

因此控制原子距离最小允许权重的缺口，就能定量控制正弦比例误差。对任意多个正向竞争轨道，只要其 \(t_j\leq t_*<r\)，极小值包络仍处于同一参数锥；相同误差界成立，不需要假定单一轨道供应所有扇区的极小值。

新稿还从局部共形 hypergroup 的真实 vacuum adjointness 和 current bimodularity 推得更强的条件期望值恒等式

\[
\mathscr E(x\phi_h(y))
=\mathscr E(\phi_{\bar h}(x)y).
\]

它对任意 Haar 不变态都给出伴随关系，而非只适用于真空。其来源为 [Bischoff–Del Vecchio–Giorgetti](https://arxiv.org/html/2204.14105v2#S4) 中的局部量子操作结构，证明步骤已在新稿展开。

若该恒等式能在包含真实 flux 和 phase selectors 的物理规范代数上实现，phase kernel 将满足详细平衡。在八相分类中，这恰好等价于

\[
t=b_1b_3.
\]

若电荷共轭还分别保持每个相关轨道，则 \(b_1=b_3=\sqrt t\)，单轨道比例为 \(1+\sqrt t\)。多个这种轨道的包络满足尖锐界

\[
\frac{1-r\sqrt{t_*}}{1-r}
\leq\frac{\alpha_{4,2}}{\alpha_{4,1}}
\leq1+\sqrt{t_*}.
\]

全局电荷共轭可能交换两个轨道，故不能自动当作逐轨道共轭不变。详细平衡也不强迫 \(t=q\)，不排除更大的轨道。新稿给出一个显式十二相正 kernel 逻辑模型，说明正性、伴随关系及对易镜像作用合在一起仍不足以证明八相穷尽；该模型没有被当作规范理论的物理真空。

## 五、现在可以准确指出的物理接口

物质补空间的 SU(4) 群作用已经构造，但它尚未自动成为原始规范理论中的两端源。形式上添加 Haar 变量 \(Z\) 可得真实对易作用

\[
J_A=Q_{\rm c}-L_Z,\qquad J_B=R_Z.
\]

问题在于：真实双锚换坐标后的桥变量与输入 holonomy 相关，不能用一份新独立 Haar 常函数的零动量替代它。也不能把同长辅助工作空间的长程 Wilson transport 说成短路径。

缺失的具体接口是源的 **cut-frame boundary Ward identity**：

\[
Q_{\rm s}(f)
=R_U\!\left(\operatorname{Ad}(U^{-1})f(L)-f(0)\right)
-\int E_{\rm s}(df),
\]

它必须对应真实 \(U\) multiplication 和实际电场闭形式，并适用于 tree frame 中端值不匹配的测试轮廓。双锚构造中的非零边界项正是消去显式 rotor 导数的项。周期电流的内部 Gauss 恒等式、零径向联络及离散中心 winding，尚未证明这个切口接口。

连续源中，上式应通过
\[
Q_{{\rm s},\epsilon}(f)
-R_{U,\epsilon}\!\left(\operatorname{Ad}(U^{-1})f(L)-f(0)\right)
\longrightarrow-E_{\rm s}(\partial f)
\]
这一组合的闭形式或图极限来建立；左边两项的单独原始范数可能发散，不能先分别取极限再相减。

一种继续路线是用固定短圆 ordinary physical state 作为第二输入，保留源的长电场 core，并把原穿孔留在补空间。但它仍需该边界恒等式、准确的双锚 conjugation、core electric intertwining 和闭形式比较。新取得的 Casimir 与光滑电场矩已提供分析输入；这些代数和定义域要求不能通过重新解释估计而省略。

第一批的可调 collar 方案仍是条件定理。特别是其 \(a/\ell\) 动能项不含表示 Casimir 的假设并非自动成立：高表示费米子编码可能支付 \(C_2/\ell\)。本批若能把均匀一阶 Casimir 矩转到真实端点，则可优先使用固定宽度的既有物理 absorption 估计，无需借助那个额外假设。

## 下一步

1. 证明上述 canonical cut-frame boundary Ward identity，并据此把双锚 map 和完整 reclosure 作用在当前源上。
2. 对实际 SU(2) 家族建立占据 annulus 的正 conductance 下界；当前所有分数阶逆矩仍只给上界。
3. 将两侧条件期望恒等式带入真实 charged gauge/flux lift，再控制质量特征的重数、原子缺口及竞争振幅；也可直接研究第一批的两个选择缺口是否相等。

本批只新增或更新本尝试内的解析记录和索引。核对了新推导的参数接口、局部文件引用与公式标记；没有进行格点对角化、DMRG 或数值张力拟合。
