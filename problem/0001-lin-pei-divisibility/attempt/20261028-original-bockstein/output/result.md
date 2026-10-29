# 原始 Bockstein 路线的第一批结果

本批推进的是原始未缩放算术量的 source 构造与 endpoint 提升。**目标物理 character 仍未构造，二进分支尚未证明，完整 Lin–Pei 与普适 \(\mathcal T_2\) 积分性仍未解决。** 新结果缩短了必须完成的提升，并给出了可直接拒绝错误候选的原始周期和状态方程。

## 二阶提升已有实际构造判据

对固定的真实 physically graded character \(\chi:H_1(C)\to K/R\)，令 \(t_1=L_{-1}e\)，取其原始权一格中的有理 lift \(u\)。参考态
\[
t_2^0=Tu/2\pmod{S_2}
\]
已满足 \(2t_2^0=Tt_1\)、\(L_1t_2^0=t_1\)。原始所有真空 mode 方程的残差为
\[
\mathcal R_2(a,m)
=T^{[2]}X_{m+1}(a)-\binom m2X_{m-1}(a)
+m a_{m-1}t_1-a_m t_2^0.
\]
直接迭代实际一阶 covariance 得到 \(2\mathcal R_2=0\)。于是二阶提升存在，当且仅当原始 mode 方程
\[
\boxed{a_mz=\mathcal R_2(a,m)\quad\text{对全部原始 }a,m,
\qquad z\in(S_2\otimes K/R)[2]\cong S_2/2S_2}
\]
可解；解给出 \(t_2=t_2^0+z\) 及完整 \(D_2\)。改变 \(u\) 只改变 residual 一个相同 mode map 的像，故其 cokernel class 规范确定。该判据保留全部状态行，没有假设任意有限截断已经充分。详见 [实际二阶构造](../work/endpoint-state.md)。

原始 Gram 必要条件可写成实际周期
\[
\Gamma_a=Q(a,1;\varphi_0)-Q(\omega,0;\lambda_a),
\qquad\lambda_a(v)=\tfrac12B(a,Tv).
\]
原 source 已有 \(2\Gamma_a=0\)，且 \(\Gamma_\omega=q_\omega\)。二阶提升要求 \(\chi(\Gamma_a)=0\)；这恰为 residual 的 mode-three 分量，原始偶 Gram 使所有允许修正 \(z\) 都不能改变它。其余权二 state residual 仍为
\[
\mathcal R_2(a,1)=-u_0a/2,\quad
\mathcal R_2(a,0)=T(u_0a)/2,\quad
\mathcal R_2(a,2)=0.
\]
因此通过 scalar Gram 检验并不等于已经构造 endpoint。

## Higher endpoint 的充分阶数显著降低

对同一真实 extension 的完整 Hasse trace 方程，整形式参数变换给出
\[
\binom{r+j-2}{j}E_{r+j}
=\binom{r+j-1}{j}(1-q)^jE_r.
\]
选 \(j=2^{v_2(r)}\)，右侧整数二项式为原 DVR 的单位。结合物理分次 \(E_r\in q^rM[[q]]\)，在有限窗口内逐个消去。因此对于 \(n\ge4\)，
\[
\boxed{J_*=2^{\lfloor\log_2(n-2)\rfloor}}
\]
阶以内的实际完整 endpoint action 已足以推出
\[
\chi(W_n)=0.
\]
新界完全不需要原来的 annihilator 指数 \(k\) 或阶乘估值；只缩短需要构造的 endpoint 阶数，没有乘大原始周期或改变固定清分母。对任一真实物理 character，一阶 source identity 还已给出 \(\theta\in q^4M[[q]]\)，所以 \(n\le5\) 的 selected value 本来就为零。详见 [有限窗口证明](../work/endpoint-window.md)。

若另外证明了整个 \(\chi\) 满足 \(2\chi=0\)，还有更强的 binary block 结果：至 \(J=2^s\) 的实际提升给出 \(\theta\in q^{6J-2}M[[q]]\)，故 \(n<6J\) 时 selected value 为零。这里只是额外前提下的加强，不能从目标 half-value 的阶为二推断该前提。

## 非零 character 必须出现于有限原始 packet

使用原始完整 coevaluation 构造
\[
\mathfrak e_{r,m}=\sum_iQ(v_i,r-1;\varphi_iL_{-r}).
\]
这些是原始 sphere 一周期，其真实 character 值为 \([q^m]E_r\)。由它们构造 Hasse trace-defect 周期 \(\mathfrak D_{r,j,m}\)，完整原始 \(H_1\) 内存在显式局部单位递推，给出
\[
W_n=A_nq_\omega+
R\text{-线性组合}\left\{
\Delta_{r,2^{v_2(r)},m}:2\le r\le m\le n-2,\ r\text{ 偶}\right\}.
\]
packet 至多有 \(\lfloor(n-2)^2/4\rfloor\) 个实际周期，不依赖尚无有效截止的全局 relation matrix。故任何真实 Bockstein 若计算出 \(\chi(q_\omega)=0\) 和非零 \(\chi(W_n)=n^2D^2/24\)，必须在其中至少一项上给出非整的 \(f\)-值。实际 endpoint lift 将通过完整 contact trace 证明消掉整个 packet。详见 [原始周期证明](../work/source-defect.md)。这些周期没有被人为宣布为新边界。

## Scalar 路线新增的拒绝证据

除既有 unit boundary 外，新算出的实际应力边界是
\[
d_2\left(\frac{z_1}{z_2}\omega\otimes v\otimes\varphi\otimes\mathbf1\right)
=[\omega;1;\varphi;v]-\varphi(v)q_\omega.
\]
取 \(v\in S_n\) 与其原始 literal dual，raw half-cap 给出 \(n^2/2\notin R\)。这条边界只含非负 stress modes，故仅修复 unit 或负模 creator 行仍然失败。

完整 source 的有限生成元均是 \(Q(g_i,j;\varphi)\)、\(j\ge0\)，而原始 \((g_i)_j\mathbf1=0\)。因此任何合法 scalar 修复若仍在这些正模 vacuum-defect 行上取零，所得 character 必为零。允许 secondary observation 非闭也没有自动避开障碍：\(\mathsf T=D\mathsf J-\mathsf Jd\) 将其值准确移到保留的 \(\mathsf J(C_1)\) 上的非整 curvature；已知 degree-one cap 不提供该 datum。完整证明及 ramified conductor 检验见 [原始 Bockstein 障碍](../work/source-bockstein.md)。

## 尚缺的实际输入

现在的可执行研究入口是：从完整 nonconformal exchange／额外点 source 构造实际 strong-generator 正模 vacuum defect \(X_r(g)\)，验证全部原始 normal-product、Hasse 和 syzygy，再由其计算 \(f\)、\(c_{\mathrm{phys}}=fd_2\) 与 selected value。已有 scalar cap 不固定这些状态映射。

完整 incoming 仍保留已算出的 \(C_\Phi=\operatorname{Tr}_{S_{2,K}}(\Phi\rho)\) 与 \(\delta(G)\equiv C_\Phi-3s\pmod{4R}\)。固定 \(\alpha\) 提供的是含全部 descendant 的 combined row，不是 \(\alpha W_n\) 单独的 boundary。下一轮不得省略这两处条件。详见 [构造交接](../work/construction-handoff.md)。
