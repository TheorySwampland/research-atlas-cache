# 原始物理构造的当前交接

第三自然批次，2026-10-29 UTC。参考快照仍为 TheorySwampland/lin-pei-divisibility@edd7239f8a61783a03d6cfcba003655f43e8bae1；本批开始时工作分支 main 为 9b24c4c3987d0169b05fe0c430371b2c59965fd1，上批本尝试提交为 28e2d694ef393a8d343b4a2094dc8456c7c6bbe9。继续使用同一尝试，不另开目录。

## 第三批入口与下一实际计算

四份新证明共同收紧了原始矩阵路线：

- [skew-conductor.md](skew-conductor.md) 证明原始非完美 Gram 上 \(\operatorname{Tr}(YZ)\in2R\) 对所有实际整 skew 算子成立。实际 skew creator-kernel 的 cap 判据只剩 \(Y-\mathsf K(Y)\in2\mathfrak o\)，原二次模四条件随之成立。原 wedge saturation、half-trace dual 和仅做 skew pairing 会漏掉的商均已算出。
- [current-kernel.md](current-kernel.md) 给出实际整 current moment \(\mathfrak m(Y)(x)=-\operatorname{Tr}(Yx_0)/2\)、完整 \(\Phi Y=T\beta_1^{-1}\mathfrak m(Y)\) 以及 \(\mathfrak k=\ker\mathfrak m\)。合法 current 修正恰需 \(\mathfrak m(Y)\in u_n\beta_{h_1}(S_1)\)，其中 \(u_n=(d-12A_n)/3\) 是单位、\(h_1=B_1/4\)，原物理形式仍为 \(B_1\)。没有无条件使用 rational projector，也没有假定 exchange 保持 current 核。
- [exchange-trace.md](exchange-trace.md) 将完整 selected cap 化成一个指定的 quasiprimary 权四迹，保留原来的显式一半。\(\Xi_4\) 可直接由原 weight-two coevaluation 经整 modes 和 \(TL_1\) 写出，没有新 projection/current-dual clearing。
- [zero-mode-transport.md](zero-mode-transport.md) 证明单个实际 \(a_1\) 的 conformal 装饰只留 stress；两个实际零模 \(a_1b_1\) 留下 stress 加明确、有限递推计算的 \(Q(\omega,0;\eta)\)。该 translation 泛函没有被设为零。

下一步应处理两个明确的原始物理输入。其一是在实际 \(\mathfrak k\) 上求 \(Y-\mathsf K(Y)\) 的原 dual fractional landing 和模二类，保留 current mixing；不能只检验 primal wedge 或整 skew pairings。其二是为下述实际 \(\Xi_4\) 的临界迹证明所需 valuation／同余，或从实际双零模的 translation 泛函与完整 incoming 比较中得到新的合法物理 cochain。单个 primal 零模以及已经收缩的 scalar 通道都已被实际二链消除，不能再作为非零 selected character 的候选。

这些是尚待求解的输入，不是已经可用的假设。下述原始 \(W_n\) 源关系对任意真正 ordinary-sphere character 仍然有效；不能靠装饰的名字改变所需标记周期。

## 第二批原始 scalar 障碍必须保留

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

## 原始装饰接口及其新适用边界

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
因此应计算的具体原始对象是 \(T\) 与 \(L_{-r}\) 的 transport defect，而不是再从已归零的 scalar trace 反推 selected character。本批已对 \(J=a_1\) 和 \(J=a_1b_1\) 完成这一步。

单个实际 \(a_1\) 的 translation contact 有有限原始常数核 primitive；其 Virasoro transport 精确成为 \(2q_a+q_{L_1a}\) boundary 的整数倍，故没有新物理 character 值。双零模的准确原始递推则为
\[
e^{a_1b_1}_{\omega;r,m}
\equiv-(r-1)C_{r,m}[t_{ab}]q_\omega
+Q(\omega,0;R^{a,b}_{r,m}).
\]
创建顺序的周期还须从 \(R\) 减去已算出的 transport 泛函 \(\zeta\)，不能混用这两个次序。这里 \(C\)、\(R\)、\(\zeta\) 及双零模 current contact \(\nu\) 全部在 [zero-mode-transport.md](zero-mode-transport.md) 给出有限实际递推和对应二链。对真实 extension，剩余值是 \(R(t_1)\) 或 \((R-\zeta)(t_1)\)，\(t_1=L_{-1}e\)。只有实际 \(t_1=0\) 或 \(S_1=0\) 时进一步归零；一般情形尚未解决。把这些 primal 公式收缩到 inverse Gram 前，必须验证原 physical dual 的 conductor 与实际整 source 域。

这些公式没有替换原 \(W_n\)、homological degree 或 physical grade，也没有给额外 cycle 指定非零值。新的候选必须由实际 incoming 矩阵和原始 mode 算出这些项，验证全部 collision、norm、merge 与 unit coherence，并证明其物理求值确与原 secondary cap 对应。没有现成的这种比较。

即使取得非零实际 positive-mode map \(X_r(g)\)，它若定义普通 physically graded character，仍必服从新源关系并在原 \(W_n\) 上取零。若真实物理输入能够独立强迫所要求的非零比较，该比较与新二链将直接构成二进分支的矛盾证明；目前并无这样的独立构造，不能用目标值定义它。

## 完整 exchange：skew 二次检验已归约，线性与 selected 条件仍在

[full-exchange-cap-defect.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/full-exchange-cap-defect.md) 的实际 original-Gram contraction 保留为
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
对一般非 skew creator-kernel，仍须保留这两个条件。对实际 physically skew \(Y\)，完整源给出 \(\mathsf d_n(Y)=0\)，而本批的 trace-even 引理进一步证明二次条件随线性条件成立。因此该域上的准确剩余判据是
\[
\boxed{Y-\mathsf K(Y)\in2\mathfrak o(P).}
\]
若它成立，令 \(Z_Y=(Y-\mathsf K(Y))/2\in\mathfrak o(P)\)，则完整原始 cap 有实际整表达
\[
\delta_{22}\mathcal L(X,Y)
=4\left(\operatorname{Tr}(XZ_Y)-b_{\rm sk}(Y,Z_Y)\right).
\]
这一 cap 证书没有填平所有 incoming current／merge coherence。原 lower vacuum cap 仍不能修补 exchange 缺陷，current／transport 项也不能删除。primal quasiprimary wedge 上的零值不能扩大到需要 inverse Gram 才能分解的一般 skew decoration。

完整 selected trace 已有新的精确式。令
\[
\Xi_4=\sum_a\left[(e_a)_{-1}((2I-TL_1)e^a)
-L_{-2}((e_a)_1e^a)\right],\qquad
A_n=\sum_{m=1}^n\sigma_1(m)d_{n-m}.
\]
这里 \(\Xi_4\) 仅使用原 weight-two coevaluation 和整算子；任何已经确实清掉该 coevaluation 的既定 scalar 也清掉它，不需另加投影或 current dual 分母。该 scalar 不能无证据地等同于下节 holomorphic \(\alpha\)。完整 Ward 计算给出
\[
C_\Phi=\frac12Z_n(\Xi_4)
+\frac{nD(d_2-d_1)}{12}+d_1A_n-\frac{d_1D}{24}.
\]
因此仍需证明的 selected 原条件是
\[
\boxed{\frac12Z_n(\Xi_4)
+\frac{nD(d_2-d_1)}{12}+d_1A_n-\frac{d_1D}{24}
-\frac{nD^2}{4}\in4R.}
\]
没有把左侧乘二后降低要求；显式一半、全部 physical dual 和原 \(4R\) cap 阈值保留。\(\Xi_4\) 只被证明 quasiprimary；没有假设其临界迹由普通 character 或 weight-two vanishing 决定。

这些条件尚未普适证明。原 current-only 或 cap-zero homotopy 不能改变固定 degree-zero cap 的缺陷；若引入额外 actual contact，必须完整给出其源和 coherence。

## 固定的原始 alpha 行

[selected-single-factor-period.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/selected-single-factor-period.md) 的 holomorphic 行仍完整保留。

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

普适 \(\mathcal T_2=nD^2/12\) 积分性仍未解决。当前没有证明二进分支不存在，也没有证明完整 \(12\mid nD\)。本批可供其它单元直接使用的是非完美原 Gram 上 skew 二次检验冗余、准确 conductor、实际 current 核与指定的四阶 exchange 迹；这些结果不等于完整物理 cochain 或 Lin–Pei 证明。
