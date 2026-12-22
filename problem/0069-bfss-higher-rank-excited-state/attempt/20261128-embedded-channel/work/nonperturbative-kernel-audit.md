# 原有限高度补列的反例

本节续于 [三占据旋转井](occupied-rotating-well.md)，固定主仓版本为 `5394bf6c33dceef59993e4a8b5145716daa3bcfa`。目的不是再把核心核公式改名，而是检验 batch 108 仍列为未知的一个**实际算子上界**：原完整 weak source 在已准备 Cartan 输入之正交补上的归一化 resolvent 响应能否变小。

**结论。** 不能。沿已经构造的物理旋转井准模能量，在原半径、原高度、原源和原 admitted isometry 上，完整补列的算子范数趋于一。因而此前保留为备选的全空间有限高度小响应关口也已被否决；问题不是继续提高 Cartan 准备空间上的比较精度。

这仍不判定嵌入本征态。复能量 resolvent 对超长寿命准模同样有接近一的归一化响应，不能据此宣布实际出射幅精确为零。

## 1. 原算子与实际源

写 \(H=H_3^{\mathrm{phys}}\)。沿用主仓 [admitted radiation response][response] (1)、(4)、(13) 与 [central weak admission][admission] (1)、(2)、(11)：
\[
\begin{gathered}
p=1+M,\qquad E\in[M/2,M],\\
\zeta_M=2^{-19500}\sqrt M\,p^{-5},\qquad
L_M=2^{4835}p,\qquad R_M=2^{800}p,\\
\kappa_M=2^{-14672}p^{-4},\qquad
\mathscr B_{M,E}=\zeta_M(H-E-i\zeta_M)^{-1},\\
A_M=\mathbf1_{\{\rho<L_M\}}
\mathbf1_{\{\rho<R_M\}\cup\{q<a_M\}},
\qquad a_M=2^{-388}\sqrt{\log(2p)/p}.
\end{gathered}
\tag{N.1}
\]

这里 \(A_M\) 是保留整个增长核心的物理乘法投影；它不是快真空投影。原本的 \(\mathcal C\)、\(\mathcal C_{\rm weak}\)、\(\mathcal C_0\) 保留实际 Dirichlet 窄窗、offset Gram 和非对易 weak 投影的原顺序。所有普通类型和内部谱均保留。

主仓已支付的两个完整响应差给出
\[
\begin{aligned}
\|\mathscr B_{M,E}(\mathcal C-A_M)\|
&\le\kappa_M/2048,\\
\|\mathscr B_{M,E}(\mathcal C-\mathcal C_{\rm weak})\|
&\le27\kappa_M/16384.
\end{aligned}
\tag{N.2}
\]
因此，不对这些源重新投影或交换因子，有
\[
\boxed{
\|\mathscr B_{M,E}(\mathcal C_{\rm weak}-A_M)\|
\le\epsilon_M,\qquad
\epsilon_M=35\kappa_M/16384.
}
\tag{N.3}
\]

原 admitted map \(U_{M,E}\) 是真实物理等距列，令
\[
P_U=U_{M,E}U_{M,E}^*,\qquad Q_U=1-P_U.
\tag{N.4}
\]
它的 compact correction 在慢半径
\[
3\ell_M/2<r<9\ell_M/2,\qquad
\ell_M=L_M/8,
\tag{N.5}
\]
和快半径小于 \(15/16\) 的管内，真空输入的支撑也在这一区域。精确 Gram 归一化只作用于系数空间，保持物理支撑。因此
\[
\operatorname{supp}\operatorname{Ran}U_{M,E}
\subset\{\rho>3L_M/16-1\}.
\tag{N.6}
\]
这里只用了 \(\rho\ge r-|Y|\)，无需假设坐标密度为一。

将完整响应按原输入空间分解时，batch 108 留下的正是
\[
\mathscr B_{M,E}\mathcal C_{\rm weak}Q_U.
\tag{N.7}
\]
以下直接对这条实际列建立下界。

## 2. 旋转井恰在原补输入内

[旋转井](occupied-rotating-well.md) (W.1)–(W.2) 给出：对每个指定整数 \(m\ge1\)，有真实物理单位矢量 \(\Psi_{k,m}\)，属于普通类型 \(\lambda_k=(k,k,0,0)\)，且
\[
\begin{gathered}
\varepsilon_k=j/k,\quad j=\sqrt6/27,
\quad L_k=\varepsilon_k^{-2/3},\\
E_k=L_k(1+O_m(\varepsilon_k)),\qquad
\delta_k:=\|(H-E_k)\Psi_{k,m}\|
\le C_m L_k\varepsilon_k^m,\\
\operatorname{supp}\Psi_{k,m}
\subset\{|\rho/L_k-2/9|<\eta\}.
\end{gathered}
\tag{N.8}
\]
先固定一个小的 \(\eta>0\)。准模的完整带简并、两个 circulation、Cartan Clifford、Gauss 约束和 Weyl 条件已经在输入证明中保留。

取原尺度参数
\[
M_k=E_k.
\tag{N.9}
\]
这满足原能带条件，且并不要求 \(M\) 为整数。对充分大的 \(k\)，(N.8) 的支撑包含于 \(\rho<E_k\)。结合 (N.1)、(N.6)，得到**精确等式**
\[
\boxed{
A_{M_k}\Psi_{k,m}=\Psi_{k,m},\qquad
U_{M_k,E_k}^*\Psi_{k,m}=0,
\qquad Q_U\Psi_{k,m}=\Psi_{k,m}.
}
\tag{N.10}
\]
第一式不需要对快模能量或 commutator ratio 再作估计，因为整个位于 \(\rho<R_M\) 的核心都在 \(A_M\) 内。第二式来自实际支撑分离，没有用近似角动量正交、快真空正交或未经支付的矩阵元小量。

特别是，不要求 \(\Psi\in\operatorname{Ran}\mathcal C_{\rm weak}\)，也不把 Dirichlet 准模当成完整场；输入始终是已经构造的原 \(H\) 物理准模。

## 3. 完整补列范数趋于一

若 \(H\) 自伴、\(\|\psi\|=1\)、\(\|(H-E)\psi\|\le\delta\)，谱测度与凸性给出
\[
\begin{aligned}
\|\zeta(H-E-i\zeta)^{-1}\psi\|^2
&=\int\frac{\zeta^2}{(\lambda-E)^2+\zeta^2}\,d\mu_\psi(\lambda)\\
&\ge\frac{\zeta^2}{\delta^2+\zeta^2}.
\end{aligned}
\tag{N.11}
\]
所用函数是 \(x\mapsto\zeta^2/(x+\zeta^2)\)，作用于非负变量 \((\lambda-E)^2\)。这只使用非实 resolvent 的谱定理，不调用待判本征能量上的 LAP。

把 (N.10) 代入实际源差 (N.3)，再用反三角不等式，便得
\[
\boxed{
\|\mathscr B_{M_k,E_k}\mathcal C_{\rm weak}Q_U\|
\ge
\frac{1}{\sqrt{1+(\delta_k/\zeta_{M_k})^2}}-
\frac{35}{16384}\kappa_{M_k}.
}
\tag{N.12}
\]
所有源、返回和相干项仍在左侧完整算子中。不是把若干传播概率相加得到此式。

由 (N.8)–(N.9)，
\[
\delta_k=O_m(E_k^{1-3m/2}),\qquad
\zeta_{M_k}\asymp E_k^{-9/2},\qquad
\frac{\delta_k}{\zeta_{M_k}}
=O_m(E_k^{(11-3m)/2}).
\tag{N.13}
\]
固定 \(m=6\) 已足够。因此
\[
\|\mathscr B_{M_k,E_k}\mathcal C_{\rm weak}Q_U\|
\ge1-O(E_k^{-7})-\frac{35}{16384}\kappa_{M_k}.
\tag{N.14}
\]
另一方面 (N.3) 和 \(\|\mathscr B_{M,E}A_M\|\le1\) 给上界 \(1+\epsilon_M\)。合起来：
\[
\boxed{
\lim_{k\to\infty}
\|\mathscr B_{M_k,E_k}\mathcal C_{\rm weak}
(1-U_{M_k,E_k}U_{M_k,E_k}^*)\|=1.
}
\tag{N.15}
\]

主仓 [weak source localization][localization] (8)、(17) 还给出
\[
\|\mathcal C_{\rm weak}-\mathcal C_0\|
\le\epsilon_{{\rm en},M},\qquad
\epsilon_{{\rm en},M}=2^{-23628}p^{-4}.
\tag{N.16}
\]
利用 \(\|\mathscr B\|\le1\)，(N.12) 的右侧再减去 \(\epsilon_{{\rm en},M_k}\) 就成为中央源 \(\mathcal C_0Q_U\) 的下界。其范数也趋于一。

因
\[
B_{\zeta}(E)=\zeta\operatorname{Im}(H-E-i\zeta)^{-1}
=\mathscr B^*\mathscr B,
\tag{N.17}
\]
相应完整正 Gram 的算子范数，正是完整响应范数的平方。因此，要求完整 weak/central 响应变小、或完整源正 Gram 小于 \(\kappa_M/2\) 的关口，不能在所有高能实现。

这不是已准备 Cartan 比较列 \(U-W_{\rm C}T\) 的估计误差。在准模输入上 \(U^*\Psi=0\)，所以 [response] (13) 中所有带右因子 \(U^*\) 的项都严格为零，剩下的就是 (N.7)。即使前面那些列全部得到所希望的上界，(N.15) 仍在。

## 4. 哪一条路线必须停止

本结论把 [原路线图](roadmap.md) 中尚列为“备选但未否决”的有限高度完整响应要求关闭为一个反例。它与增长核心 CAP 反例有共同的物理准模输入，但所否决的是**不同的原实际算子及其字面上的补列**，其中源归属和补输入归属已经在 (N.10) 支付。

仅调低一个固定幂的高度不能恢复这个小响应判据。具体而言，保持原源与原 \(U\)，若
\[
cE^{-q}\le\widehat\zeta(E)\le\zeta_E,
\]
则谱乘子 \(\eta^2/((\lambda-E)^2+\eta^2)\) 随 \(\eta>0\) 增大。故把原源差 (N.3) 中的高度降为 \(\widehat\zeta\)，其响应差仍不超过 \(\epsilon_E\)。先取 \(m>2(q+1)/3\)，(N.11)–(N.12) 便再次给出补响应范数趋于一。更大的高度也不能使响应范数下降，由同一单调性即可见。这里不排除使用比已构造准模残差更小的非多项式高度；其适用性需要新的完整宽度控制，不能从有限阶正常形或散射完备性得到。

固定 \(M,E\)，并固定原源及 \(U\)。此时 \(\mathcal C_{\rm weak}Q_U\) 是有限秩，故
\[
\lim_{\zeta\downarrow0}
\|\zeta(H-E-i\zeta)^{-1}\mathcal C_{\rm weak}Q_U\|
=\|\mathbf1_{\{E\}}(H)\mathcal C_{\rm weak}Q_U\|.
\tag{N.18}
\]
这是谱定理的强极限 \(i\mathbf1_{\{E\}}(H)\) 在有限秩右因子上的范数收敛。它解释了原有限高度要求为何比精确点谱排除强得多；(N.15) 没有决定 (N.18) 的右侧。这里的固定源仅用于说明次序，未把随 \(\zeta\) 改变的源混入极限。

## 5. 替代方向的实际几何检查

旋转井的全角动量主势是
\[
\mathcal U_j(G)=P(G)+\frac{j^2}{2}\operatorname{tr}G^{-1},
\qquad P=a+b+c,
\tag{N.19}
\]
其中 \(a,b,c\) 为三边，\(G=Q^TQ>0\) 使用正交 Jacobi 坐标。三角形面积 \(\mathcal A\) 满足 \(\mathcal A^2=3\det G/4\)：两个差向量的楔积平方为 \(3\det G\)，再乘面积的 \(1/4\)。

在三占据主能量允许集 \(p_j(G,\Xi)\le e\) 上，形状动能非负，因此
\[
P\le e,\qquad \operatorname{tr}G^{-1}\le2e/j^2,
\qquad\det G\ge j^4/e^2.
\tag{N.20}
\]
最后一步对 \(G^{-1}\) 的两个正本征值使用乘积不超过均值平方。由 Heron 恒等式，
\[
16\mathcal A^2=P(a+b-c)(a-b+c)(-a+b+c).
\]
其余两个三角形因子均不超过 \(P\le e\)，从而对每条边有
\[
\boxed{
a+b-c\ge \frac{12j^4}{e^5}>0.
}
\tag{N.21}
\]
这正是 triangle 带与该单根 pair 带的主能差，也是相应 double-short 带与 triangle 带的能差。它说明在非零固定 \(j\) 的旋转井问题中，通常使用的共线 \(T/P/D\) 交叉面不属于该主能量允许集；\(\det G\to0\) 时完整离心项发散。

这不排除其它高占据的交叉面，也不把其它带从完整 Hamiltonian 中删除。它只阻止把固定有限空间类型的共线传播定理直接套到 \(\lambda_k=(k,k,0,0)\)、\(k\asymp E^{3/2}\) 的阻碍序列上。

在实际井点 \(G_0\)，\(P=2/3\)、离心项为 \(1/3\)，而三占据井能量为一。真空带在那里只有离心势 \(1/3\)，同总能量的真空特征动量非零；三占据井的形状动量为零。因此需要处理的是不同带的相空间隧穿及完整矩阵传输，不是仅检验一个实共线 crossing 的非零顶点。

这不是唯一待检路径。[正规四量子交叉](rotating-well-escape-crest.md) 已明确构造 \(a+b=3c\) 的非共线禁阻交叉与有限作用量路径，随后进入允许的 \(P_{004}\) 分支；其整个快簇和补隙可精确确定。相应规范直接耦合的前两阶却相干消失，三阶及实际井场运输仍未求值。四量子分支底不被当成精确 SU(2) 原子阈值；后续还须保留完整子系统谱分解。

原始文献 [Martinez–Sordoni, 1806.07142][ms] 的 Theorem 3.4 在 Assumptions 4–6 中分别要求实际井态在指定最短通路的起点没有额外指数消失、交叉几何横截，以及实际耦合符号在复动量处椭圆。它研究两个标量带的简单共振；本题的完整简并井和无穷快补空间不自动满足这些条件。[Grigis–Martinez, 1205.7004][gm] 针对相空间隧穿建立正的首宽度系数，也保留特定几何和实际耦合椭圆假设。两者说明下一步必须计算复特征交点上的**完整井态耦合**；解析性、某个任意源辐射或一个局部非零矩阵元均不替代该计算。

由此保留的研究任务很具体：先在这个已证阻碍族中，计算实际解析带比较与完整简并传输的首个非零指数系数，检验它在实际井本征子空间上是否有共同零方向；没有支付该矩阵时，不再尝试全空间固定多项式高度的响应上界。这个任务尚未完成，且即使完成此族，仍须覆盖其它角动量尺度与激发二聚体阈值。

**结算。** 新结果是 (N.15) 对 batch 108 原完整补响应列的直接下界，以及 (N.21) 对当前阻碍族的实际几何限制。没有新 SU(3) 正点态、无点谱能窗或正点谱上界。没有数值验证，没有修改主仓或旧尝试。

[response]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-admitted-radiation-response.md
[admission]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-central-weak-admission.md
[localization]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-weak-source-localization.md
[ms]: https://arxiv.org/pdf/1806.07142
[gm]: https://arxiv.org/abs/1205.7004
