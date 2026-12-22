# 增长核心的响应与退化旋转解

续于 cache `9e7875b36ec15fe050f4003d8a39dce2a9269605`。原目标是判定 SU(3) 是否有无界正点谱。本节检验 [所选框架](escape-framework.md) 中尚未完成的增长核心关口；所有旧匹配候选及开放振幅保持不变。

**本次实质结果：** 原诊断扇区的真实二聚体传播包给出增长核心吸收逆的新下界 \(R_h/h\)，最小线性物理接口已要求 \(h^{-2}\) 的损失。对全标签框架有关的 principal SU(3) 旋转解，完整固定角动量下的七个形状零模在二阶松弛后四阶能量全部抵消；另构造精确等能旋转族及严格六阶降能路径。它们排除把原冻结路径的正四阶项视作完整局部能量极小值。

**停止线：** 没有得到核心吸收逆的上界，没有证明该经典旋转解的动力学不稳定，也没有构造或排除新的 BFSS 本征态。下文先核对同一候选的实际接口，再用两个明确的测试校准框架；测试向量没有被当作满足原匹配的候选。

## 1. 实际 current 的核心测试

沿 [实际正常形运输](actual-frame-transfer.md) 的记号，
\[
F_ES=\mathcal C_E(K_{\rm nf}-E)+\mathcal D_E\Delta_0,
\qquad
\mathcal D_E=I_0^*-B_0^*R_0Q_0.
\tag{1}
\]
对原同一个零出射候选 \(\Psi_E(c)\)，使用物理内截断 \(\zeta\)。其字面源为 \(s=[H_3,\zeta]\Psi_E(c)\)，旧消元源为 \(s_0=\mathcal D_Es\)。因此六权源中来自该 collar 的 current 配对精确为
\[
\boxed{
\langle\mathscr A f,\mathcal C_E^{-1}s_0\rangle
=\langle v_E,[H_3,\zeta]\Psi_E(c)\rangle,
\qquad
v_E=\mathcal D_E^*\mathcal C_E^{-*}\mathscr A f.
}
\tag{2}
\]
首槽反线性。这里 \(\mathcal C_E^{-*}\) 在实际测试图上使用，而 \(\mathcal D_E^*=I_0-R_0B_0\) 是完整旧补空间返回。前次已支付的形式域使 (2) 合法；没有要求 \(\mathcal C_E^{-1}\) 为 \(L^2\) 算子。

在物理笛卡尔表示中，势与 \(\zeta\) 对易。紧 collar 上的分部积分给
\[
2\operatorname{Im}\langle v_E,[H_3,\zeta]\Psi\rangle
=\operatorname{Im}\int\nabla\zeta\cdot
\bigl[(\nabla v_E)^*\Psi-v_E^*\nabla\Psi\bigr].
\tag{3}
\]
这说明要作核心／外部抵消，必须延拓 **这个同一测试** 的边界迹。直接给核心放入裸 \(D_3\Psi\) 会接错 current。

具体地，给内外测试取同一迹 \(t\)，并以含 \(1/2\) 系数的物理 conormal 定义边界算子。完整 Green 形式给
\[
\begin{aligned}
&q_{\rm int}(v_i,\Psi_i)-E\langle v_i,\Psi_i\rangle
+q_{\rm ext}(v_e,\Psi_e)-E\langle v_e,\Psi_e\rangle\\
&\qquad=\langle t,\nu_i\Psi_i+\nu_e\Psi_e\rangle.
\end{aligned}
\tag{4}
\]
实际匹配使右侧为零；Dirichlet 极点和高边界模均包含在完整 conormal 中。这仅给两侧加权响应的精确抵消，尚未给核心项定号。主仓 [完整有限匹配](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/finite-core-radiation-matrix.md) 和 [core Fano reduction](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/core-fano-reduction.md) 的完整返回不能在这里压掉。

### 一个精确的核心响应检查

令 \(W_R\) 为径向平滑实乘子，\(0\le W_R\le1\)，在 \(|X|\le R\) 为零，在一个更大球外为一，\(\sigma>0\)。实际吸收逆
\[
\mathcal R_{R,\sigma}=(H_3-E-i\sigma W_R)^{-1}
\tag{5}
\]
在每个有限 \(R,E\) 存在：它是 \(H_3-E-i\sigma\) 的相对紧扰动，Fredholm 指数为零；核向量由虚部恒等式在 \(W_R>0\) 的开集消失，再由实际椭圆 Cauchy 唯一性消失。相对紧性来自紧球上的局部椭圆正则性和 Rellich；同样适用于物理不变子空间。

若原共同核真有归一化本征场 \(\Psi\)，固定实值、物理对称性不变的紧核心乘子 \(0\le\chi_c\le1\)，并记
\[
m_c=\|\chi_c\Psi\|^2>0,\qquad w_R=\langle\Psi,W_R\Psi\rangle.
\]
对紧源 \(g=\chi_c^2\Psi\)，使用
\( (H_3-E+i\sigma W_R)\Psi=i\sigma W_R\Psi\) 及
\(\operatorname{Im}\mathcal R_{R,\sigma}
=\sigma\mathcal R_{R,\sigma}^*W_R\mathcal R_{R,\sigma}\)，Cauchy–Schwarz 给
\[
\boxed{
\|\chi_c\mathcal R_{R,\sigma}\chi_c\|
\ge\frac{m_c}{\sigma w_R}.
}
\tag{6}
\]
已建立的同一候选指数矩若为 \(\|e^{\gamma|X|}\Psi\|^2\le C_\Psi\)，则右侧至少为 \(m_c e^{2\gamma R}/(\sigma C_\Psi)\)。这是该实际核心响应的条件下界；它解释了为何把界面推远不能自动把核心注入设成零。它不提供所缺的上界，也不作为新的谱排除结果。

## 2. 原固定扇区的传播距离下界

固定原 \((9,9,9,0),C+,\mathrm{even}\) 扇区中一个真实允许的正 SU(2) 二聚体能量 \(e_0\)，及一个允许的相对角耦合 \(\ell_0\)。完整简并块和中心 Clifford 耦合均保留；选其中一个单位向量只用于下面的吸收逆下界。

取实 \(\chi\in C_c^\infty((1/16,1/8))\)，\(\|\chi\|_{L^2}=1\)。在径向 half-density 中置
\[
f_{E,R}(r)=R^{-1/2}\chi(r/R)e^{ikr}\Phi_{e_0,\ell_0},
\qquad k=\sqrt{2(E-e_0)},\quad E\ge2e_0.
\tag{7}
\]
径向参考算子是
\[
K_0=e_0-\frac12\partial_r^2
+\frac{(\ell_0+3)(\ell_0+4)}{2r^2}.
\]
因而直接有
\[
\|(K_0-E)f_{E,R}\|
\le C\left(\frac{\sqrt E}{R}+\frac1{R^2}\right).
\tag{8}
\]

将该系数送入实际 annular fast graph、完整正常形变换及 proper child cutoff 的等距列
\[
\mathcal V_R=J_R\mathcal U_R^*T_RP_{e_0}N_R.
\tag{9}
\]
这里仅需固定 child 块的准备源构造，不调用以 \(E\) 为参数的补空间逆，也不要求该固定 child 窗位于 \(E\) 以上。依据为主仓 [positive physical response graph](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-positive-physical-response-graph.md)、[joint remainder valuation](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-joint-remainder-valuation.md)，以及本 attempt 的 [实际源图](actual-source-graph.md)。

完整五阶输出 \(a\mathcal M P_{e_0}\) 的范数为 \(O(R^{-5})\)，其中离开 \(e_0\) 子空间的分量不再压回。post-five 源词的实际分级为
\[
r^{-n}A_{n,j}p_C^j,\qquad n-j/2\ge5.
\tag{10}
\]
在 \(R\ge cE\) 时，\(k\le C_cR^{1/2}\)，固定 child 的全部有限词预算都与 \(E,R\) 无关，因此每一项在 (7) 上至多 \(CR^{-5}\)。特别是 \(r^{-6}p_C^2\)、\(r^{-7}p_C^4\) 也保留在此计数中；不能代入一个粗 \(R^{-6}\|f\|_{H^J}\) 后宣称高能一致。

采用 \(|B|\lesssim R^{1/4}\)、中心动量 cap \(R^{3/4}\)。一个有固定成本 \(R^A\) 的第 \(M\) 阶 cap 尾至多为
\[
C R^A R^{-3M/4}\|f\|_{H_C^{M+d}}
\le C R^{A+d/2-M/4}.
\tag{11}
\]
一次固定选择足够大的 \(M\) 即支付全部有限 Hamiltonian 源尾。这里没有随能量增加导数阶。

### 实际紧支撑

每个非平凡 graph 核夹同一个双边紧中心 buffer \(b_R\)，其支撑在 \([R/32,R/4]\)，并夹相容的 child buffer。若 \(K=X_R^*X_R\)，则
\[
1_{\rm out}K=K1_{\rm out}=0,
\qquad (1+K)^{-1/2}-1=K g(K).
\tag{12}
\]
因此已有 exact Gram 的非恒等部分也具有同样的双侧支撑。正常形生成元在更外层紧 buffer 外为零，其有限流保持该紧区域。主仓 [global column](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-global-ground-column.md) GGC9–GGC13 的真实法向 cutoff 保持 \(|Y_f|<1\)。

于是 \(u_{E,R}=\mathcal V_Rf_{E,R}\) 精确归一化、属于完整物理算子域，并满足
\[
|C|\le R/4,\quad |B|\le C_0R^{1/4},\quad |Y_f|<1,
\qquad |X|^2=|C|^2+|B|^2+|Y_f|^2<R^2/2.
\]
并非只声称吸收区里的尾很小。结合 (8)–(12)，得到
\[
\boxed{
\operatorname{supp}u_{E,R}\subset B_{R/\sqrt2},\qquad
\|(H_3-E)u_{E,R}\|\le C\frac{\sqrt E}{R}.
}
\tag{13}
\]
所有完整 child 输出、fast graph、Gram 与物理对称性均在构造内。

### 对所选 CAP 目标的必要损失

使用原精确缩放
\[
h=E^{-3/4},\quad X=E^{1/4}x,\quad
E^{-1}H_3\simeq P_h,\quad R_h=E^{-1/4}R(E).
\]
若 \(W_h=0\) 于 \(|x|\le R_h\)，(13) 给
\[
W_h\widetilde u_h=0,\qquad
\|(P_h-1)\widetilde u_h\|\le C h/R_h.
\]
所以吸收逆若存在，必满足
\[
\boxed{
\|(P_h-1-iW_h)^{-1}\|\ge c R_h/h
=c\sqrt E\,R(E).
}
\tag{14}
\]
对于 \(R(E)=A E^\beta\)、\(\beta\ge1\)，任何 \(Ch^{-N}\) 型上界必须容许
\[
\boxed{N\ge(4\beta+2)/3.}
\tag{15}
\]
最小线性接口已要求 \(N\ge2\)。这作用于原固定扇区的所有充分大能量，增强了 [旧紧核心准模](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/high-energy-core-resolvent-floor.md) 的 \(h^{-4/3}\) 序列下界。它仍容许某个固定多项式损失，不能据此宣布 CAP 框架失败。

外层尺度也须保留。精确另取 \(X=Ez\)、\(\varepsilon=E^{-3/2}=h^2\)，则
\[
E^{-1}H_3=-\frac{\varepsilon^2}{2}\Delta_z
+\varepsilon^{-2}V_4(z)+V_F(z).
\tag{16}
\]
regular Cartan 管中的快变量宽度为 \(z_f=O(\varepsilon)\)，固定占据快谱为阶一；慢参数为 \(h^2\)。因此固定缩放紧核心的流分析，不能覆盖增长核心的完整 occupied 层。

## 3. 完整固定角动量下的旋转能量

下面只研究高能玻色主符号的真实约束，不把经典路径当成 BFSS 量子本征态。主仓 [rotating orbit stability](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/rotating-orbit-stability.md) 给出 principal SU(3) 等半径旋转解及七个非规范形状零模；它只计算了冻结直线路径的正四阶项，并明确留下其他方向的松弛。

令 \(T_i\) 为 spin-one Hermitian 生成元，\([T_i,T_j]=i\epsilon_{ijk}T_k\)、\(\operatorname{Tr}T_iT_j=2\delta_{ij}\)。取 \(J=2\sqrt2\)。对任意独立的三个 traceless Hermitian 矩阵 \(Q_i\)，置
\[
M_{ij}=\operatorname{Tr}Q_iQ_j,\qquad
B_i=J\sum_j(M^{-1})_{ij}Q_j.
\tag{17}
\]
取初值 \(X_{2i-1}=Q_i,X_{2i}=0,P_{2i-1}=0,P_{2i}=B_i\)，其余为空。Gauss 约束逐项成立，且完整空间角动量精确为
\[
\mu_{2i-1,2j}=J\delta_{ij},\qquad
\mu_{2i-1,2j-1}=\mu_{2i,2j}=0,
\tag{18}
\]
所有其他分量为零。该路径的实际能量为
\[
\mathcal E(Q)=4\operatorname{tr}M^{-1}
+\frac12\sum_{i<j}\|[Q_i,Q_j]\|_{\rm HS}^2,
\qquad \mathcal E(T)=9.
\tag{19}
\]
这里 \(\operatorname{tr}\) 作用于三个空间指标，\(\operatorname{Tr}\) 作用于颜色矩阵。

### 一个三阶矩阵恒等式

traceless \(3\times3\) 矩阵的 Cayley–Hamilton 恒等式极化给
\[
2\operatorname{Tr}(A^2B^2)+\operatorname{Tr}(ABAB)
=\frac12\operatorname{Tr}(A^2)\operatorname{Tr}(B^2)
+(\operatorname{Tr}AB)^2.
\tag{20}
\]
令 \(\mathcal S=\sum_iQ_i^2\)。对所有 \(i,j\) 求和得到精确势能公式
\[
\boxed{
U(Q)=\frac32\operatorname{Tr}\mathcal S^2
-\frac14(\operatorname{tr}M)^2
-\frac12\operatorname{tr}M^2.
}
\tag{21}
\]
它适用于完整三个颜色矩阵，而非只适用于旋转 ansatz 的线性化。

## 4. 七个零模的四阶项全部可松弛

用完全对称无迹三阶张量表示七维 spin-three 零模：\((A_i)_{jk}=a_{ijk}\)。令
\[
G_{ij}=\operatorname{Tr}A_iA_j,\qquad g=\operatorname{tr}G,
\qquad Q_i=T_i+\epsilon A_i+\epsilon^2b_{ij}T_j,
\tag{22}
\]
其中 \(b\) 为任意实对称矩阵，正是可用于二阶松弛的稳定径向方向。

完全对称性给 \(\sum_iA_i^2=G\)、\(\sum_i\{T_i,A_i\}=0\)。记 \(b_0=b-\operatorname{tr}(b)I/3\)、\(G_0=G-gI/3\)。由 (17)、(21) 直接展开，完整四阶能量是
\[
\boxed{
\mathcal E(Q)-9
=\epsilon^4\left[
\frac32\operatorname{tr}(G_0-2b_0)^2
+\frac14\bigl(g+4\operatorname{tr}b\bigr)^2
\right]+O(\epsilon^6).
}
\tag{23}
\]
奇次项由 \(Q(\epsilon)^T=-Q(-\epsilon)\) 与能量不变性消失。

为核对 (23)，令 \(M=2I+K\)、\(\mathcal S=2I+Z\)，则 \(\operatorname{Tr}Z=\operatorname{tr}K\)。式 (19)、(21) 的二阶 Taylor 部分恰为
\(\frac32\operatorname{Tr}Z_0^2+\frac14(\operatorname{tr}K)^2\)。而
\[
K=\epsilon^2(G+4b)+O(\epsilon^4),\qquad
Z=\epsilon^2(G+2\operatorname{tr}b\,I-2b)+O(\epsilon^3),
\]
故得到 (23)。等价地，冻结项 \(\frac12\operatorname{tr}G^2+U(A)\) 中
\(U(A)=\operatorname{tr}G^2-g^2/4\)，也可由 (20) 和 \(\sum A_i^2=G\) 验证。

选择
\[
\boxed{b_*=\frac12G-\frac g4I}
\tag{24}
\]
后，(23) 的两个正平方同时为零。因此主仓冻结路径的正四阶量在 **全部七个零模方向** 上都被真实固定角动量松弛消除。不能用该冻结量作为完整恢复势。

## 5. 精确平坦族与六阶下降

记 \(E_{jk}\) 为矩阵单位，\(S_{jk}=E_{jk}+E_{kj}\)、\(K_{jk}=E_{jk}-E_{kj}\)，取
\[
T_1=-iK_{23},\qquad T_2=iK_{13},\qquad T_3=-iK_{12}.
\]

### 一个全阶平坦的实际旋转族

让 \(Q_1,Q_2,Q_3\) 分别支撑在有向 edge \(23,31,12\)，每条 edge 的复系数 \(q_i\) 满足 \(|q_i|=1\)，反向取共轭。精确有
\[
\operatorname{Tr}Q_iQ_j=2\delta_{ij},\qquad
Q_jQ_iQ_j=0\ (i\ne j),\qquad
\sum_{j\ne i}[Q_j,[Q_j,Q_i]]=2Q_i.
\tag{25}
\]
所以 \(X_{2i-1}=Q_i\cos(\sqrt2t)\)、\(X_{2i}=Q_i\sin(\sqrt2t)\) 是精确经典旋转解，保持 (18) 的完整角动量、Gauss 和能量九。

两个 edge 相位可由对角 gauge 移去，但 \(q_1q_2q_3=\operatorname{Tr}Q_1Q_2Q_3\) 留下物理 loop phase。特别取
\[
Q_i=\sqrt{1-\epsilon^2}\,T_i+\epsilon S_i,
\quad (S_1,S_2,S_3)=(S_{23},S_{31},S_{12}),
\tag{26}
\]
便得到 principal 点附近的全阶等能族。三阶对称颜色不变量的范数从 principal 点的零变为非零，故它不是纯 gauge 或空间旋转切向。其二阶径向修正正是 (24) 的一个例子。

### 一条精确六阶降能路径

取 \(D_0=\operatorname{diag}(-1,-1,2)\)，实参数 \(b\) 满足 \(x=b^2\in(0,1/8)\)。定义 \(s,t>0\) 和实数 \(a\)：
\[
t^2=1+x,\qquad
s^2=\frac{1-2x+\sqrt{1-8x}}2,
\qquad a=\frac{tb}{s},
\tag{27}
\]
并置
\[
Q_1=sT_1-aS_{13},\qquad
Q_2=sT_2-aS_{23},\qquad
Q_3=tT_3+bD_0.
\tag{28}
\]
当 \(b\to0\) 时，其一阶方向为允许的轴对称 spin-three 零模。这里 \(a\) 与 \(b\) 同号；正数条件只用于 \(s,t\)。代数关系
\(s^2+a^2=1-2x\)、\(s^2a^2=x(1+x)\)、\(sa=tb\) 给
\[
\mathcal S=\sum_iQ_i^2=2I,
\qquad
M=\operatorname{diag}(2-4x,2-4x,2+8x).
\tag{29}
\]
所有约束继续由 (17)–(18) 精确满足。式 (21) 给 \(U=3-48x^2\)，故
\[
\begin{aligned}
\mathcal E(b)
&=3-48x^2+\frac4{1-2x}+\frac2{1+4x},\\
\boxed{\mathcal E(b)-9}
&\boxed{=-\frac{96x^3(1-4x)}{(1-2x)(1+4x)}<0.}
\end{aligned}
\tag{30}
\]
特别地 \(\mathcal E(b)-9=-96b^6+O(b^8)\)。因此 principal 等半径旋转解并非完整固定角动量能量的局部极小值。这一结论来自精确路径，未用数值线性化。

降能路径不自动推出陀螺 Hamiltonian 的 Lyapunov 不稳定，也不自动给量子逃逸率。完整动量耦合、费米子次主项及量子传播仍须处理，故本节没有据此声称多项式 CAP 上界。

## 6. 对原路线的具体调整

第一，增长核心上界必须承担 (14) 的真实传播距离。即使固定缩放紧核没有稳定陷获，也不能将其 \(h^{-1}\) 或 \(h^{-4/3}\) 预算直接用到 \(R_h\gtrsim h^{-1}\) 的整个核心。

第二，旋转解的冻结正四阶项不能支持一个退化能量极小值量子化方案：(23)–(30) 已给出相反的完整约束检查。与此同时，经典降能也没有证明全阶准模不存在，CAP 充分路线仍然保留。

第三，这两项测试的扇区范围不同。传播包属于原固定 \(\lambda_9\)；旋转轨道的缩放空间角动量 \(\mu\ne0\)，只直接约束全标签高能分析。在固定普通类型，\(J^{\rm tot}=L+S\)，费米 \(S\) 有界，故
\[
\sum_{I<J}\|hL_{IJ}u_h\|^2\le C_\lambda h^2.
\tag{31}
\]
固定紧集上的半经典测度必须位于零空间角动量映射。不能把非零 \(\mu\) 的旋转族拿来反驳原固定扇区的 CAP；零 \(\mu\) 陷获仍需分析。

当前最直接的下一关，是把 [共同正 scalar current](joint-current.md) 的动能与 Hardy 余量接到 (2) 的同一实际 weak test，并取得完整图／源返回的加权控制。核心的上界必须使用同一个增长接口，保留 occupied 层和全部角标签。原实际共同核、SU(3) 正点谱上界及 #69 均仍未判定。

本次只作解析推导；旧尝试与 BFSS 主仓只读，没有运行数值验证或删除任何开放渠道。
