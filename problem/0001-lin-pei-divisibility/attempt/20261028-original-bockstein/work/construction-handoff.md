# 原始物理构造的当前交接

第二自然批次，2026-10-29 UTC。参考快照仍为 ACACIA0047/lin-pei-divisibility@edd7239f8a61783a03d6cfcba003655f43e8bae1；开始续研时工作分支 main 为 c2b1edcb83cf0e047aa05ab21368e0fe36fa28cb。继续使用同一尝试，不另开目录。

## 最新结论必须先读

[source-relation.md](source-relation.md) 已直接在完整原始 sphere source 中构造有限二链，证明对每个实际 \(a\in S_2\)
\[
\Theta_{k,a}=\lambda_kq_a+d_2\mathcal L_{a,k},
\qquad q_a=Q(a,1;\varphi_0).
\]
它使用完整 collision、两个 endpoint sum、所有 Hasse 行、unit 和 literal coevaluation。current endpoint 的零值由完整原始 current trace 递推证明，未假设 integral Ext comparison 或 endpoint action。

特别地，
\[
\boxed{
W_n=\beta_nq_\omega+d_2\mathcal B_n^{\mathrm{sel}},\qquad
\beta_n=\frac D6\sum_{m=2}^{n}
\bigl(\sigma_1(m)-\mathrm d(m)\bigr)d_{n-m}.
}
\]
这里 \(d_j=\operatorname{rank}_R S_j\)，\(\mathrm d(m)\) 为正约数个数。原式在 dyadic 域 \(D/6\in R\) 中成立；没有对三进分支声称同一系数整。闭式及平方奇偶化简见 [vacuum-defect.md](vacuum-defect.md)。

因此，任意真实 \(f\) 若满足 \(fd_2=c_{\mathrm{phys}}\in C^2(R)\) 以及 \(f(q_\omega)\in R\)，便有
\[
f(W_n)=\beta_nf(q_\omega)
+c_{\mathrm{phys}}(\mathcal B_n^{\mathrm{sel}})\in R.
\]
这排除了在固定原 source 上同时取物理 stress 零值与非零 selected half-value 的 character。并未证明整个 \(H_1\) 或所有 physical characters 为零，也没有把原 secondary cap 设为零。

第一批 [endpoint-state.md](endpoint-state.md)、[endpoint-window.md](endpoint-window.md) 的条件性提升结果保留，但不再是这个 scalar period 消失的前提。原 [source-defect.md](source-defect.md) 的 conformal packet 全部约化到 \(Rq_\omega\)，不应继续把其 first-order bad-index 通道当作完整 source 中可能检测物理 \(W_n\) 的自由量。

## 当前实际改道

[decorated-period.md](decorated-period.md) 保留了完整 incoming 的原始矩阵装饰，并给出可直接使用的实际二链公式。给定实际 grade endomorphism \(J_m\)，额外项是
\[
\mathcal C_{a;r,k}(J)
=J_{k+r}a_{1-r}-a_{1-r}J_k
\]
的原始周期，以及
\[
Q(a,0;\kappa_{k,J_k}),\qquad
\kappa_{k,J_k}(x)=\operatorname{Tr}_{S_k}(J_kW_0(x)).
\]
对 \(a=\omega\)，后者又有实际 constant-kernel primitive：
\[
Q(\omega,0;\kappa_{k,J_k})
=\mathcal Q_{1,k-1}(J_kT-TJ_{k-1})-d_2\mathcal A_{k,J}.
\]
因此应计算的具体原始对象是 \(T\) 与 \(L_{-r}\) 的 transport defect，而不是再从已归零的 scalar trace 反推 selected character。

这些公式没有替换原 \(W_n\)、homological degree 或 physical grade，也没有给额外 cycle 指定非零值。新的候选必须由实际 incoming 矩阵和原始 mode 算出这些项，验证全部 collision、norm、merge 与 unit coherence，并证明其物理求值确与原 secondary cap 对应。没有现成的这种比较。

即使取得非零实际 positive-mode map \(X_r(g)\)，它若定义普通 physically graded character，仍必服从新源关系并在原 \(W_n\) 上取零。若真实物理输入能够独立强迫所要求的非零比较，该比较与新二链将直接构成二进分支的矛盾证明；目前并无这样的独立构造，不能用目标值定义它。

## 完整 exchange 的有限 cap 条件仍未解除

[full-exchange-cap-defect.md](https://github.com/ACACIA0047/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/full-exchange-cap-defect.md) 的实际 original-Gram contraction 保留为
\[
C_\Phi=\operatorname{Tr}_{S_{2,K}}(\Phi\rho),\qquad
\mathsf K(Y)=\sum_b\rho(e_b)Y\rho(e^b).
\]
\(e^b\) 是实际物理 dual，不能提升为 primal current，也不能在分解 decoration 时隐去它的 conductor。

原 selected creator
\[
G=(f_n+D)I_{\mathbf1\wedge P}-I_{\Lambda^2P},
\quad f_n=n(2n+1),\quad P=S_n
\]
有完整 cap defect
\[
\delta(G)=C_\Phi-s-2(f_n+D)\mathsf d_n(I)-2t_G,
\]
\[
s=B(\tau,\tau)=nD^2/12,\qquad
t_G=D(f_n+D)-\binom D2.
\]
本分支保留的 descendant 项在 \(8R\)，并有
\[
\boxed{\delta(G)\equiv C_\Phi-3s\pmod{4R}.}
\]
这是原 fractional cap lattice 中的同余，没有假设 \(C_\Phi\) 整。完整 creator-kernel 条件仍是
\[
\mathsf A_Y^{\mathrm{full}}
=Y-\mathsf K(Y)+\mathsf d_n(Y)I\in2\operatorname{End}_R(P),
\qquad
\operatorname{Tr}(Y\mathsf A_Y^{\mathrm{full}})\in4R.
\]
实际 physically skew \(Y\) 的 \(\mathsf d_n(Y)=0\) 仅说明其 lower vacuum cap 不能修补 exchange 缺陷；不能由此删除其 current 或 transport 项。primal quasiprimary wedge 上 current evaluation 的新零值也不能扩展到需要 inverse Gram 才能分解的一般 skew decoration。

这些条件尚未普适证明。原 current-only 或 cap-zero homotopy 不能改变固定 degree-zero cap 的缺陷；若引入额外 actual contact，必须完整给出其源和 coherence。

## 固定的原始 alpha 行

[selected-single-factor-period.md](https://github.com/ACACIA0047/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/selected-single-factor-period.md) 的 holomorphic 行仍完整保留。

在其额外实际 current-free 域，\(\alpha=2a\)、\(d_\circ W'=-aT\omega\)。完整关系是
\[
\begin{aligned}
\alpha W_n
&+\frac D6\sum_{s=0}^{n-3}\binom{n-s-1}{2}
\Theta_s(d_\circ W')\\
&=d_2\left[\frac D6a
\left(B_{\mathrm{tri}}+\binom n2B_\omega^{(2)}\right)\right],
\qquad d_2B_\omega^{(2)}=2q_\omega.
\end{aligned}
\]
这不是 \(\alpha W_n\) 单独的 primitive。第二批得到的是另一条由完整 collision 独立构造的原始未缩放关系；它既没有从旧行中取消 \(\alpha\)，也没有省略 descendant sum。离开 current-free 域仍必须使用完整原始 state row。

## 历史与证明边界

已读参考主 unit 的题面、完整入口、相关历史与交接；已读 unit-3 的完整入口、指定五稿及实际 residue、Gram、trace 和 incoming 原始证明。工作目录对应 problem/0001-lin-pei-divisibility；既有 [20261027-selected-source](../../20261027-selected-source/ATTEMPT.md) 接续参考 unit-2，始终只读。

第一批的 raw half-cap unit/stress 障碍、自然 scalar 零值、relative nullhomotopy 与 conductor gate 均保留在 [source-bockstein.md](source-bockstein.md)。第二批的主证明不依赖那些候选，也不依赖所求 character 已存在。它是完整原始源自身的限制。

普适 \(\mathcal T_2=nD^2/12\) 积分性仍未解决。当前没有证明二进分支不存在，也没有证明完整 \(12\mid nD\)。本批值得跨单元告知的是准确的 scalar-carrier 障碍及其实际 primitive；不能宣传为 Lin–Pei 已获证明。
