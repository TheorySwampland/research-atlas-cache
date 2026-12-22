# 实际系数的源图与完整回返

续于 cache 提交 `1a6563a0f2888785e121c577acd686a00dc4e713`。目标仍是 SU(3) 正点谱有上界；本节只支付上一节端部框架中的实际系数与回返预算，不改变原核心匹配数据。

**本次已证增量：** 原实际 Feshbach 系数的精确高能余部获得两幂额外衰减；由此，完整有限窗上的 post-five 有限源 jet 从原来的五阶预算改善为六阶。另从实际 charge 块得到旧物理混合列的一权形式增益。二者都是作用于既有实际空间的估计。

**尚未完成：** 新旧完整物理列的加权图运输、其精确 Gram 的 Hamiltonian 源，以及同一实际场的新正常形 current。以下不把准备列上的十阶回返估计当作这个结论。没有新本征态、无点谱能窗或 SU(3) 正点谱上界。

## 1. 固定场与输入

固定原诊断扇区
\[
\lambda=(9,9,9,0),\qquad C=+,\qquad (-1)^F=+.
\tag{1}
\]
保留原题设的无阈值正能区间；下面的局部预算也允许提高能量上限和完整 child 窗。这个扇区没有 \(111\) 真空渠道，但仍有全部允许的激发二聚体 \(21\) 渠道。

设 \(c\) 是满足原实际共同匹配方程的候选数据，\(\Psi_E(c)\) 是其同一个零辐射物理场。使用这个条件来做必要估计，不假定共同核中已经存在非零 \(c\)。原先证明的匹配等价性使这样的场属于实际物理本征域；因此可以对它使用 parent 动量图。任何内部截断、外部界面移动或坐标变换均不重新选择 \(c\)。

令 \(I_0\) 为主仓既有的等距物理列，\(P_0=I_0I_0^*\)、\(Q_0=1-P_0\)，并保留完整的
\[
\Pi_\Lambda=\mathbf1_{[0,\Lambda]}(H_2|_{\mu_2>2}),
\qquad \Lambda\ge E+4\delta,\quad \delta>0.
\tag{2}
\]
同一能级的整个简并空间均保留。这里的 \(\delta\) 是构造缓冲，不是两个 child 本征值之间的最小间距。高 child、fast 分量和所有相干项仍在 \(Q_0\) 的实际逆中。

在原 retained 坐标中，实际方程写为
\[
F_Eu=(K_0-E+W_E)u=s_0,
\qquad
K_0=H_\Lambda-\frac12\partial_r^2+\frac{D}{2r^2}.
\tag{3}
\]
\(s_0\) 包含实际内 collar 及其完整补空间消元后的源。可从原始 \(u=I_0^*\Psi_{\rm ext}\) 开始；若沿用后续已标准化坐标，则同时保留其已知的 retained unitary，不将其当成恒等算子。

采用 \(X_b=\{u:r^bu\in H^1_0\}\)、\(Y_b=(X_{-b})^*\)。普通 \(H^j_b\) 是加权 Sobolev 图，不是更高 Dirichlet 算子幂域。书写 \(\nabla_C\) 时还原酉等价的九维中心表示，仍记系数为 \(u\)；固定阶图转换只有完整角向窗口的多项式代价。主仓的实际输入为
\[
W_E:X_b\longrightarrow Y_{b+5/2},
\tag{4}
\]
及完整加权重建
\[
\Psi_{\rm ext}=I_0u-R_0(E)B_0u+R_0(E)Q_0s,
\qquad R_0(E)=(Q_0HQ_0-E)^{-1}.
\tag{5}
\]
这里 \(B_0u\) 是 complementary form-dual 源。式 (4)、(5) 来自 [global exterior Feshbach](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/global-exterior-feshbach.md) 的 (20)–(26)、(F2)，其增长能量预算由 [growing energy smooth elimination](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/growing-energy-smooth-elimination.md) 给出。

以下 \(C_{\rm pol}\) 表示在预先固定的权重、导数阶数下，对 \(E,1+\Lambda,1+\ell_{\max},\delta^{-1}\) 的固定多项式预算。它不依赖窗口维数或内部能级间距。内 collar 的实际源 seminorm 记为 \(\mathfrak S_{b,K}\)；它不被并入一个可以随外半径消失的常数。

## 2. 精确高能余部的插值改进

选既有平滑滤子
\[
P=\phi(K_0),\qquad
\mathsf E_E=\frac{1-P^2}{K_0-E},
\tag{6}
\]
其中 \(\phi=1\) 于能量窗的一个邻域。\(P\) 不是投影；\(\mathsf E_E\) 是有谱间隔的平滑函数演算，并非完整物理 resolvent 的实轴边界值。

定义实际余部 \(h=(1-P^2)u\)。由 (3) 精确得到
\[
\boxed{h=\mathsf E_Es_0-\mathsf E_EW_Eu.}
\tag{7}
\]
所以原实际增益和滤子界给出
\[
\|h\|_{H^1_{b+5/2}}
\le C_{\rm pol}
\bigl(\|u\|_{X_b}+\|s_0\|_{Y_{b+5/2}}\bigr).
\tag{8}
\]
这保留了整个 \(h\)，没有以平滑部分 \(P^2u\) 替换实际系数。

另一方面，[physical eigenstate momentum tail](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/physical-eigenstate-momentum-tail.md) 的 PM3 给实际 parent 的每个固定阶导数，每阶损失半个半径幂。经过实际 chart、半密度、fast section、有限 child 提取及 retained unitary 的链式法则，得到
\[
u,h\in H^K_{b-K/2},\qquad K<\infty.
\tag{9}
\]
此处只用提取的导数与 kernel 运输机制；[unfiltered ground extraction](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-unfiltered-ground-extraction.md) 的 UGE4–UGE6 给出了这一机制的逐项形式。这里将最终 ground 提取换成完整 \(\Pi_\Lambda\)：每个固定 child 词由 [growing child window word bound](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/growing-child-window-word-bound.md) 的 (2)–(3) 以算子范数支付，不经过单独本征基的求和，也不截掉词的输出。

PM 常数的能量依赖在这里可以从证明读取：在 \(X=X_0+R^{-1/2}y\) 的局部方程中，能量只以 \(E/R\) 出现。因此取 \(R\ge c(1+E)\) 后，固定阶局部 PM 常数一致有界；有限 child 和角向运输只增加固定多项式。不是将一个未经跟踪的 \(C_{K,E_{\max}}\) 擅自称作多项式。

在加厚 dyadic 环域上，对 (8)、(9) 作普通 Hilbert 值 Sobolev 插值。对 \(1\le j\le K\)，令
\[
\theta_j=\frac{j-1}{K-1}.
\]
所得权数为
\[
\boxed{
\sigma_j=(1-\theta_j)\frac52-\theta_j\frac K2
=3-\frac j2-\frac{3(j-1)}{K-1}.
}
\tag{10}
\]
环域平方和用 Hölder 合并，有限重叠不产生额外半径损失。内侧截断的有限项归入 \(\mathfrak S_{b,K}\)，无须高阶 Dirichlet 兼容条件。\(j=0\) 直接用 (8)，不将 (10) 外推到零阶。

给定有限源 jet 所需的最大中心阶 \(J\ge2\)，一次选定
\[
K\ge3J-2.
\tag{11}
\]
于是
\[
\boxed{
\sum_{j=0}^{J}\|r^{b+2-j/2}\nabla_C^j h\|
\le C_{\rm pol}
\bigl(\|u\|_{X_b}+\mathfrak S_{b,K}\bigr).
}
\tag{12}
\]
右侧的 parent 加权范数可用 (5) 的实际重建闭回；补空间逆的完整 high-child 和 fast 返回均包括在内。对 \(P^2u\)，同一个平滑滤子的普通固定阶 Sobolev 界给
\[
\|P^2u\|_{H^J_b}\le C_{\rm pol}\|u\|_{X_b}.
\tag{13}
\]

与仅使用 PM 的 \(r^{j/2}\) 代价相比，(12) 给精确余部统一增加两幂衰减。特别是 \(j\le4\) 的普通中心导数已经不损失原来的权重。此结论针对满足 (3) 的同一个实际系数，不是任意准备态的先验平滑假设。

## 3. 有限 post-five 源由五阶改善为六阶

将已完成的 through-five 主项完整保留，有限 retained 余项在左序中写为
\[
\mathcal R_{\rm jet}
=\sum_{n,j}r^{-n}A_{n,j}(e,Y,p_Y)p_C^j,
\qquad n\ge6.
\tag{14}
\]
这里只指有限源 jet，包括其已给出的有限系数 Taylor／交换子余项；尚未把所有新物理列、完整 Gram 和消元误差一并改名为 \(\mathcal R_{\rm jet}\)。

[joint remainder valuation](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-joint-remainder-valuation.md) 的 JRV3–JRV6 是投影前的实际词分级。其 scalar 家族满足 \(d+2(j_B+j_C)\le n+1\)，nonlinear 家族满足 \(d+2(j_B+j_C)\le n-2\)；完整 scalar 奇总动量主符号消失，左排序的残项仍保留且有更强 deficit。因此在完整有限点窗上，每项有
\[
n-\frac j2\ge5,
\qquad
\|A_{n,j}\Pi_\Lambda\|\le C_{n,j}(1+\Lambda)^{B_{n,j}}.
\tag{15}
\]
这个推广使用的是词分级和完整窗口词界，不使用 ground 的有限矩端点。静态 force／vacuum 词在这里也是固定多项式词，故无需额外 ground 尾假设。所有输出仍在完整 child 空间。

两类最差项正是
\[
r^{-6}p_C^2,\qquad r^{-7}p_C^4.
\tag{16}
\]
仅用 PM 时，二者都只能估为五阶。现在用 \(u=P^2u+h\)：低滤波部分由 (13) 至少获得六权增益；高余部由 (12)、(15) 至少获得七权增益。于是
\[
\boxed{
\|\mathcal R_{\rm jet}h\|_{L^2_{b+7}}
+\|\mathcal R_{\rm jet}P^2u\|_{L^2_{b+6}}
\le C_{\rm pol}
\bigl(\|u\|_{X_b}+\mathfrak S_{b,K}\bigr).
}
\tag{17}
\]
\(K,J\) 与词列表均在取 \(r\to\infty\) 前固定。系数上的中心导数增加逆半径，不会恶化这个计数。

**式 (17) 不是** 未支付的逐环相对质量估计
\(\|\mathcal R u_R\|\le CR^{-6}\|u_R\|\)。它是全加权实际图估计。它也没有把同阶完整源
\[
aQ_\Lambda\mathcal M\Pi_\Lambda,
\qquad a=m^{-5},\quad Q_\Lambda=1-\Pi_\Lambda,
\tag{18}
\]
并入六阶余项；(18) 在新列的完整缺陷中仍须保留。

## 4. 实际高动量尾需要严格大于平方根的 cap

原 positive-window 准备构造的内部中心 cap 可为 \(R^{1/2}\)。PM 图在这个端点没有任意阶小尾，故不能将其对准备态支付的“追加若干普通导数”直接用于实际 \(u\)。

对同一 bounded graph 的内部实现，可选
\[
K_{\rm child}=R^{1/4},\qquad
\Lambda_{\rm child}=\Lambda_C=R^{3/4}.
\tag{19}
\]
沿 [positive physical response graph](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-positive-physical-response-graph.md) 的实际递归，四个比率现在为
\[
\frac Km=R^{-3/4},\qquad
\frac\Lambda{m^2}=R^{-5/4},\qquad
\frac\Lambda{Km}=R^{-1/2},\qquad
\frac{K^3}{m\Lambda}=R^{-1}.
\tag{20}
\]
共同小量是 \(O(R^{-1/2})\)。固定递归／Gram 深度 256 的 crude Hamiltonian 图余项至多为 \(CR^4(R^{-1/2})^{256}=O(R^{-124})\)；固定 Taylor 深度 32 的 \(O(R^{-20})\) 预算也保持，因为 child 空间尺度未改。

实际中心尾每追加一个导数获得
\[
\Lambda_C^{-1}R^{1/2}=R^{-1/4}.
\tag{21}
\]
因此每个预先指定的固定源损失都可由有限的 PM 阶数支付。child cap、proper-kernel 尾和字面 cutoff commutator 使用完整窗口的固定词界。这个 cap 是内部算子实现，不截掉输入物理态。

式 (19)–(21) 只支付这一内部尺度修改；它们本身不证明新旧**完整**物理列近于恒等。第 8 节记录了那个额外问题。

## 5. 六阶实际源与旧系数 current 的权重相容

本节核查 (17) 的使用方式，不宣称 \(u\) 已满足新正常形方程。这里使用九维中心测度下的酉等价系数与源，仍记为 \(u,s\)；因此下文 dilation 的常数为 \(9/2\)。若改回径向 half-density 则为 \(1/2\)，估计不变。设某个已支付的源 \(s\) 满足
\[
\|r^{7/2}s\|\le M(E)(N+\mathfrak S),\qquad
N=\|u\|_{X_{-5/2}},\quad
W=\|r^{-5/2}u\|^2,
\tag{22}
\]
其中 \(M\) 有固定多项式预算。令
\[
A_\Lambda=D_C+\frac59aD_\Lambda,
\quad D_\Lambda=\Pi_\Lambda D_2\Pi_\Lambda,
\quad \ell_D=\|D_\Lambda\|,
\quad t=\|p_Cu\|.
\tag{23}
\]
\(\ell_D\) 由完整 child 词界支付。对实际零辐射候选，\(t\) 有限；也可先保留同一场的外截断及其字面源，再取极限。

中心导数项用未加权 kinetic 能量支付：
\[
|\langle C\cdot p_Cu,s\rangle|
\le\eta t^2+C_\eta M(E)^2R_0^{-5}(N^2+\mathfrak S^2).
\tag{24}
\]
但不能漏掉 \(D_C=-i(C\cdot\partial_C+9/2)\) 的零阶项。它给
\[
|\langle u,s\rangle|
\le C M(E)R_0^{-1}(N^2+\mathfrak S^2).
\tag{25}
\]
child 修正及加权能量项分别给
\[
|\langle aD_\Lambda u,s\rangle|
\le C M(E)\ell_D R_0^{-6}(N^2+\mathfrak S^2),
\quad
|\langle au,s\rangle|
\le C M(E)R_0^{-6}(N^2+\mathfrak S^2).
\tag{26}
\]
由
\[
N^2\le C\bigl(W+R_0^{-5}t^2\bigr)
\tag{27}
\]
并适当增大 \(R_0\)，得到
\[
\boxed{
2|\operatorname{Im}\langle A_\Lambda u,s\rangle|
+C|\operatorname{Re}\langle au,s\rangle|
\le\eta T_C[u]+\epsilon_E(R_0)W
+C_{E,\eta,R_0}\mathfrak S^2,
}
\tag{28}
\]
其中可取的 \(\epsilon_E\) 由固定多项式乘
\[
R_0^{-1},\quad R_0^{-5},\quad R_0^{-6}
\tag{29}
\]
之和控制，因此可用多项式 \(R_0(E)\) 变小。最慢项来自 dilation 的零阶部分，不是全部只有 \(R_0^{-5}\)。

式 (28) 说明本次源图确有正确的 bulk 权重，未将全加权图偷换成逐环质量。\(\mathfrak S\) 仍是实际内界面数据；不能因其紧支撑而将它设零。完整新物理缺陷尚未满足 (22)，故本节还不是父 Hamiltonian 的正 current 定理。

## 6. 旧实际混合列的一权形式增益

这一估计在原物理分解中完成，不需要先运输到新的 fast graph。charge 计算保留完整物理输出，只在 Hamiltonian 形式层面限制普通扇区；不赋予单个 charge 输出一个被错误保持的普通标签。用 [threshold local Schur comparison](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/threshold-local-schur-comparison.md) 的真实 charge 块
\[
Q_{\rm phys}=\begin{pmatrix}A&U\\B_{\rm ch}&C\end{pmatrix},
\qquad m(f)=q_L[f]^{1/2},\quad n(f)=\|f\|,
\quad L=T_C+H_2.
\tag{30}
\]
在 \(r\asymp R\) 的实际 product tube，源式 (6)–(7) 给
\[
\|Ug\|\le CR^{-3/2}q_H[g]^{1/2},
\quad
\|Af\|\le C(m(f)+R^{-5/2}n(f)),
\quad
\|B_{\rm ch}f\|\le C(R^{-3/2}m(f)+R^{-1}n(f)).
\tag{31}
\]
第一式已经用实际 fast gap 吸收原来的 \(R^{-1}\|g\|\)。直接展开 charge 内积，不经过 fast 消元，得到
\[
\boxed{
|q_H(Jf,g)|
\le C\bigl(R^{-3/2}m(f)+R^{-1}n(f)\bigr)q_H[g]^{1/2}.
}
\tag{32}
\]
它对完整 fast complementary form 域成立。保留半个 fast form，同时有
\[
q_H[Jh+g]\ge
(1-CR^{-3})q_L[h]+\tfrac12q_H[g]-CR^{-2}\|h\|^2.
\tag{33}
\]

对旧实际 \(z\in Q_0\mathcal D\)，必须使用定义 \(I_0\) 的同一个 conic cutoff \(\tau\)。写 \(I_0f=\tau Jk\)、\(k=G_0^{-1/2}f\in\operatorname{Ran}\Pi_\Lambda\)，并分解 \(\tau z=Jh+g\)。原投影的精确抽取恒等式给 \(h=J^*\tau z\)、\(\Pi_\Lambda h=0\)。charge Leibniz 公式精确为
\[
q_H(\tau Jk,z)-q_H(Jk,\tau z)
=\langle[Q,\tau]Jk,Qz\rangle
-\langle QJk,[Q,\tau]z\rangle.
\]
两项均由 cutoff 导数支撑上的完整 child／fast 尾支付；第二项使用完整 \(QJk\) 的尾。若使用归一化十六超荷直和，同一恒等式逐项成立。必要的较大 chart 延拓 cutoff 也落在这个源预算中。

因此 high-child 自由交叉项由完整 \(\Pi_\Lambda\) 与 \(L\) 对易而精确消失。其余 retained diagonal 交叉由 \(A-S\) 和 \(B_{\rm ch}^*B_{\rm ch}\) 的实际界至多为
\[
CR^{-2}\|h\|_{D(L^{1/2})}\|f\|_{D(L^{1/2})}.
\tag{34}
\]
有限窗的 cutoff／正 Gram 修正有任意预定阶的完整词尾。(33) 控制同一 \(\tau z\) 的 fast 和 high-child 图；实际 Leibniz 界再由 \(z\) 的物理图控制它们。其余物理 collar 区域用同一源列的快速尾处理。这里不将 \(h\) 另行截断后再假定其仍有精确谱排除。

这里不调用最小 charge 的满射性，也不需要 \(\ker C^*\) 消失。内 Dirichlet 边界只要求原实际 form 域；(32) 是未消元的形式估计，未使用需要 interior support 的两侧精细 Schur 抵消。用主仓相同的整体列与 conic cover 组装，conic IMS 的 \(O(R^{-2})\) 项保留在图比较中。

因此旧完整混合列满足
\[
\boxed{
B_0:X_b\longrightarrow\mathcal D^*_{Q_0,b+1},
\qquad
B_0^*R_0(E):L^2_b(Q_0)\longrightarrow Y_{b+1}.
}
\tag{35}
\]
\(\mathcal D_{Q_0}\) 是实际补空间的物理 form 图。有限窗使 retained 图与 \(X_b\) 等价，代价为固定多项式；原投影与径向权重精确对易，(35) 的加权版本因而来自同一列的局部估计和原实际加权逆。

**式 (35) 只宣称形式输出。** 没有证明或使用 \(B_0^*R_0:L^2\to L^2\)。它也不将原完整 Schur 相互作用直接升级到六权：其用途是在第 8 节对完整五阶 off-window 源再取得一权。

## 7. 弱 current 不必微分补空间逆

记录实际回返所需的较低门槛，避免无必要地追求十阶。固定任一**已证明谱隙**的真实分解
\[
H=\begin{pmatrix}K_{\rm nf}+V_6&B^*\\B&D\end{pmatrix},
\quad D-E\ge\delta,
\quad \Gamma=(D-E)^{-1/2}B.
\tag{36}
\]
形式源用正闭形式的 Riesz 映射定义。对同一场 \((f,g)\) 和完整源 \((s_P,s_Q)\)，精确消元为
\[
g=(D-E)^{-1}(s_Q-Bf),\qquad
(K_{\rm nf}-E)f=\widehat s-V_6f+\Gamma^*\Gamma f,
\tag{37}
\]
其中
\[
\langle v,\widehat s\rangle
=\langle v,s_P\rangle
-\langle\Gamma v,(D-E)^{-1/2}s_Q\rangle.
\tag{38}
\]
对称 current \(A\) 的回返贡献正好是
\[
2\operatorname{Im}\langle\Gamma Af,\Gamma f\rangle,
\qquad
\operatorname{Re}\langle\Gamma af,\Gamma f\rangle
\tag{39}
\]
分别用于 current 和加权能量。无需假设 \([D,A]\) 可控，或对补空间另作 dilation。

若同一实际域已经支付
\[
\|\Gamma f\|\le b_R\|f\|,
\quad \|\Gamma Af\|\le d_R\|p_Cf\|+e_R\|f\|,
\quad \|\Gamma af\|\le v_R\|f\|,
\tag{40}
\]
则完整内积的 Cauchy–Schwarz 和 Young 给
\[
|\text{回返 current}|\le
\eta T_C[f]+(C_\eta b_R^2d_R^2+2b_Re_R)\|f\|^2,
\quad
|\text{回返 weighted energy}|\le b_Rv_R\|f\|^2.
\tag{41}
\]
例如最早 offblock 为不含 \(p_C\) 的 \(R^{-3}S_3(e,Y,p_Y)\)，且实际三列预算是
\((b_R,d_R,e_R,v_R)=C_{\rm pol}(R^{-3},R^{-2},R^{-3},R^{-8})\)，则 current 余项为
\[
\eta T_C+C_{\rm pol,\eta}(R^{-10}+R^{-6})\|f\|^2.
\tag{42}
\]
六阶已足够小于第五阶正项。上述三列预算仍须在同一个实际 frame 和同一个 \(f\) 上证明；准备态的 \(H_C^J\) 双边源界不能替代 (40)。

有限窗的 \(i[H_\Lambda,D_\Lambda]\) 等于完整形式的压缩，但还须保留
\[
i[M_\Lambda,D_\Lambda]
=\Pi_\Lambda i[M,D_2]\Pi_\Lambda
-i\Pi_\Lambda M Q_\Lambda D_2\Pi_\Lambda
+i\Pi_\Lambda D_2Q_\Lambda M\Pi_\Lambda.
\tag{43}
\]
这两个跨窗项由完整词界支付，乘 \(a^2\) 后为高阶；不能以未压缩齐次式将它们删除。

## 8. 同一场的运输恒等式与当前障碍

设 \(V\) 是一个候选的新等距物理列，\(K_{\rm nf}=T_C+H_\Lambda+aM_\Lambda\)。仍使用**原**实际 \(Q_0\) 与 \(R_0(E)\)，定义
\[
S=I_0^*V,\quad G=Q_0V,\quad
\Delta=(H-E)V-V(K_{\rm nf}-E),
\tag{44}
\]
\[
A_E=S-B_0^*R_0(E)G,
\qquad D_E=I_0^*-B_0^*R_0(E)Q_0.
\tag{45}
\]
先在所有项有定义的共同光滑源核上消去旧补空间，得到精确形式恒等式
\[
\boxed{F_E S=A_E(K_{\rm nf}-E)+D_E\Delta.}
\tag{46}
\]
其加权图延拓仍须支付 \(V\) 的实际映射界，等距性单独不保证这些域性质。这个恒等式说明实际运输可以保留已有的加权逆，未必需要先为一个中心非局域的新投影重做指数 Combes–Thomas。

若以后证明 \(S,A_E\) 在所需图上可逆，则取 \(f=S^{-1}u\)，同一物理场的分解是
\[
\Psi=Vf+\bigl[Q_0\Psi-Gf\bigr].
\tag{47}
\]
方括号严格属于旧完整补空间；一般 \(f\ne V^*\Psi\)。由 (46)，实际方程才是
\[
(K_{\rm nf}-E)f=A_E^{-1}(s_0-D_E\Delta f).
\tag{48}
\]
不能直接以 \(Vu\) 取代 \(\Psi\)。

目前一个具体障碍来自 [normal chart transfer](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-normal-chart-transfer.md) 的 (3)–(5)：真实 gauge/chart 转换含依赖 fast 坐标的 slow-base 位移。即使位移很小，高中心频率的相位变化仍可为一阶。该来源的 (9) 明确是有限源 polar jet，不能据此声称 \(I_0^*V-I\) 在整个中心 \(H^j\) 上小。单独 cap fast graph 和正常形生成元也不能自动支付裸 chart 的这部分。

可执行的修补是将**完整列差**内部 cap：
\[
V_0=I_0+(V_1-I_0)\chi_C,
\qquad
\widehat V=V_0(V_0^*V_0)^{-1/2},
\tag{49}
\]
其中 \(\chi_C\) 使用 (19) 的 nested proper cap。高中心输入仍通过 \(I_0\) 保留，故 (49) 不是输入投影。但以下工作仍须逐项完成：

1. 对完整 chart、半密度、Clifford 旋转、fast graph 与正常形，证明有限族加权 kernel／伴随图界。仅有有限源 jet 或仅有 \(P_q-P_{\rm cov}\) 的 fiber 范数界还不够。
2. 利用 \(V_1^*V_1=1\) 及 nested cap 的输入、输出尾，控制 (49) 的精确 Gram **源**。其整体小范数不是六阶源估计；不能把 \(N-1\) 的一阶小量直接塞进余项。
3. 在同一 \(f\) 上保留 \(\Delta_5=a\,\mathcal J TQ_\Lambda M\Pi_\Lambda\)。式 (35) 已支付 \(B_0^*R_0Q_0\) 的一权算子增益；将它用于 \(\Delta_5f\)，仍待同一 \(f\) 的加权 \(L^2\) 源图。\(I_0^*\Delta_5\) 还需实际列差和 Gram 正交尾。完整结论才会是六阶 **form-dual** 源。
4. 形式源要与 \(A_\Lambda f\in H^1\) 配对。必须在实际运输后的低滤波部分用谱演算支付 \(p_C^2\)，在高余部用 (12) 的 \(\sigma_2\ge1\)，并保留内 collar。不能把第 5 节的 \(L^2\) 源估计直接用于仅有 \(H^{-1}\) 的完整源。

因此，当前严格进展停在 (12)、(17)、(28)、(35)。式 (46) 是完整保留补空间的运输代数，式 (49) 是针对新发现障碍的下一构造；它们还不是新 current 的闭合证明。

## 9. 对原目标的含义

此前“实际 raw 系数只有一阶图，因此有限正常形源不能作用到它”的笼统障碍，已被 (7)–(17) 的精确分解缩小：有限 post-five jet 的预算可支付，不必先证明整个 raw 系数拥有任意高阶无损 Sobolev 图。旧实际混合列的一权增益也说明，完整五阶激发二聚体源并不必然在 retained 方程留下未改善的第五阶项。

尚缺的是把这两项落实到**完整同一物理列**；本次没有把这一步隐藏在“换 frame”中。完成以后仍须回到原固定核心的实际共同核，以及含 \(111\) 的其余物理扇区、增长核心和高阈值上的一致控制。第 5 节的界面源不会因外部正性而自行消失。

本节未调用未证明的 resolvent 虚部边界值，也未用散射完备性替代核判定。全程为解析推导，没有数值计算。
