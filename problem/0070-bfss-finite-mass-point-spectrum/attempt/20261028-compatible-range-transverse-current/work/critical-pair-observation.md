# The critical logarithmic pair observation at rank two

## Result

The transverse reciprocal-pair estimate has a critical endpoint at rank two. A single off-block partner then has two real normal directions, so the ordinary inverse-square Hardy inequality is unavailable. A logarithmic reciprocal moment nevertheless holds on the original physical form domain. It completes the pair observation at every nontrivial child rank without changing the source vector or assuming a position moment.

Use the original native normalization

$$
d=n^2-1,\qquad h=d^{-1},\qquad r=|y|,\qquad
\sigma=(1+r^2)^{1/2},\qquad
L_n=-h^2\Delta+2U_n+2\Phi_n\ge0,
$$
$$
\|\Phi_n(y)\|\le4\sqrt2r,\qquad
c_n=8\sqrt2+h^2/2,\qquad
\mathcal H_n[u]=q_{L_n}[u]+c_n\|u\|^2.
\tag{1}
$$

For a fixed pair of distinct spatial coordinates define

$$
D_{ij}(y)=
\frac{\|[y_i,y_j]\|_{\mathrm{HS}}}
{\bigl(\|y_i\|_{\mathrm{HS}}^2+\|y_j\|_{\mathrm{HS}}^2\bigr)^{1/2}},
\qquad
F_{ij}(y)=D_{ij}(y)\log\frac{4\sigma}{D_{ij}(y)}.
\tag{2}
$$

Set $D_{ij}=F_{ij}=0$ where the pair is zero, and extend $F_{ij}$ continuously by zero wherever $D_{ij}=0$. The elementary commutator bound gives $0\le D_{ij}\le r\le\sigma$, so the logarithm in (2) is positive. Let $\mathcal E$ be any graph of coordinate pairs among the nine spatial directions, with maximum degree $\Delta$.

At rank $n=2$, hence $d=3$, the following form estimate holds:

$$
\boxed{
\sum_{\{i,j\}\in\mathcal E}
\int\frac{|u|^2}{\sigma F_{ij}^2}
\le16\Delta d^2\,\mathcal H_2[u],
\qquad u\in Q(L_2).
}
\tag{3}
$$

For an empty graph the left side is zero, and the minimum over its empty edge set is defined to be $+\infty$. Singular weights are defined by monotone truncation; their values on the null commuting locus do not affect the integral. Hilbert-valued spectators and the original normalized column convention are included.

In particular, for $0<\delta\le1$, let

$$
\mathcal B_{\mathcal E}(\delta)
=\left\{y:\ \min_{\{i,j\}\in\mathcal E}
F_{ij}(y)\le\delta\sigma^{-3/2}\right\}.
$$

Then

$$
\boxed{
\int\sigma^2\mathbf1_{\mathcal B_{\mathcal E}(\delta)}|u|^2
\le16\Delta d^2\delta^2\,\mathcal H_2[u].
}
\tag{4}
$$

Thus every fixed pair, any matching, and all 36 coordinate pairs have an all-radius observation, with respective degree costs 1, 1, and 8. This is not a union over all spatial rotations.

The companion [transverse theorem](transverse-commutator-current.md) proves the stronger ordinary reciprocal moment for $n\ge3$:

$$
\sum_{\{i,j\}\in\mathcal E}
\int\frac{|u|^2}{\sigma D_{ij}^2}
\le \Delta a_nd^2\,\mathcal H_n[u],
\qquad
a_n=S_n\left(\frac{n-1}{n-2}\right)^2,
$$
$$
S_n=\frac2n\sum_{j=1}^{n-1}\frac1{j^2}
-\frac2{n^2}\sum_{j=1}^{n-1}\frac1j.
\tag{5}
$$

Because $\log(4\sigma/D_{ij})\ge\log4>1$, (5) also implies (3)--(4) with $16$ replaced by $a_n$ at those ranks. The logarithm is needed here to treat the rank-two single-pair endpoint; it is not inserted into the stronger $n\ge3$ conclusion.

## The weighted kinetic input

The normalization in (1) is pinned to [the original unit](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). The preceding [all-radius observation](https://github.com/TheorySwampland/research-atlas-cache/blob/8ba49a5d7cd510a2ccc0739afe1548b2253598a6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-normalized-source-all-radius/work/all-radius-commuting-pairs.md) uses the same physical form, potential bound, and source convention.

For completeness, set $m=\sigma^{-1/2}$ and $\widetilde m=(1-\sigma^{-1})^{1/2}$. Their squared gradient sum is

$$
|\nabla m|^2+|\nabla\widetilde m|^2
=\frac{\sigma+1}{4\sigma^4}\le\frac12.
$$

The physical scalar IMS identity and nonnegativity of the complementary physical form imply

$$
q_{L_n}[mu]\le q_{L_n}[u]+\frac{h^2}{2}\|u\|^2.
$$

Drop the nonnegative quartic term and use $r m^2=r/\sigma\le1$. This proves

$$
\boxed{
h^2\|\nabla(\sigma^{-1/2}u)\|^2
\le\mathcal H_n[u].
}
\tag{6}
$$

Consequently $v=mu$ belongs to the ordinary Euclidean $H^1$ space even though $u$ need not have finite unweighted kinetic energy or a finite radius moment. The transverse Euclidean arguments below hold before imposing the gauge constraint; their final energy interpretation uses (6) on the original physical form domain.

## A two-dimensional logarithmic lemma with no boundary condition on the input

Freeze a number $a\ge1$, write $t=|z|$ for $z\in\mathbb R^2$, and put $\sigma=(a^2+t^2)^{1/2}$. For any Hilbert-valued $v\in H^1(\mathbb R^2)$,

$$
\boxed{
\int\frac{|v(z)|^2}{t^2\log^2(4\sigma/t)}\,dz
\le8\int|\nabla_zv|^2\,dz
+C_*\int a^{-2}|v|^2\,dz,
\quad
C_*=32+\frac4{\log^24}<36.
}
\tag{7}
$$

To prove it, choose a radial Lipschitz cutoff $\eta$, equal to one for $t\le a/2$, zero for $t\ge a$, with $|\nabla\eta|\le2/a$. The ordinary critical logarithmic Hardy inequality on the disk of radius $4a$ is

$$
\int\frac{|w|^2}{t^2\log^2(4a/t)}
\le4\int|\nabla_z w|^2,
\qquad w\in H_0^1(B_2(4a)).
\tag{8}
$$

It follows directly by integration by parts against
$z/[t^2\log(4a/t)]$, whose divergence is
$[t^2\log^2(4a/t)]^{-1}$, and Cauchy--Schwarz. One first works on compactly supported smooth functions away from the origin. Logarithmic cutoffs at the origin give the full $H_0^1$ statement; alternatively the inner boundary contribution tends to zero in the same radial integration. The proof applies to a Hilbert-valued function through its scalar norm and the weak gradient inequality.

Apply (8) to $w=\eta v$. Since $\sigma\ge a$, the desired reciprocal weight is no larger on $t<a/2$. The squared triangle inequality gives

$$
\int_{t<a/2}\frac{|v|^2}{t^2\log^2(4\sigma/t)}
\le8\int|\nabla_zv|^2
+32a^{-2}\int_{a/2<t<a}|v|^2.
\tag{9}
$$

On the complement, $t^{-2}\le4a^{-2}$ and
$\log(4\sigma/t)\ge\log4$. Adding that part proves (7). No Dirichlet boundary condition was imposed on the original $v$; only its auxiliary cutoff has compact support.

## Applying the lemma to a frozen physical matrix pair

At rank two, every nonzero traceless Hermitian anchor $A$ has eigenvalues $\lambda,-\lambda$. Decompose its partner $B$ orthogonally as
$B=B_\parallel+B_\perp$, relative to the two spectral blocks of $A$. The off-block part has two real coordinates, and

$$
t_A:=\|B_\perp\|_{\mathrm{HS}},\qquad
\|[A,B]\|_{\mathrm{HS}}
=\sqrt2\,\|A\|_{\mathrm{HS}}\,t_A.
\tag{10}
$$

Freeze $A$, $B_\parallel$, and the other seven matrices. Then

$$
\sigma^2=a^2+t_A^2,\qquad
a^2=1+\|A\|^2+\|B_\parallel\|^2
+\sum_{\ell\ne i,j}\|y_\ell\|^2\ge1.
$$

Use (7) on $v=\sigma^{-1/2}u$ in those two normal coordinates and integrate the frozen variables. It gives

$$
\int\frac{|u|^2}
{\sigma t_A^2\log^2(4\sigma/t_A)}
\le8\|\nabla_{B,\perp}v\|^2+C_*\|u\|^2.
\tag{11}
$$

Here $a^{-2}\sigma^{-1}\le1$ was used. An orthogonal normal coordinate change is made at each fixed anchor, so no derivative of its spectral projection is taken. A measurable choice suffices. The anchor-zero slice is null and can be omitted in the Fubini argument.

On the measurable region $\|A\|\ge\|B\|$, (10) and (2) give

$$
t_A\le D_{ij}\le\sqrt2\,t_A.
\tag{12}
$$

For $0<t\le\sigma$, the function
$t\log(4\sigma/t)$ is increasing, since its derivative is
$\log(4\sigma/t)-1\ge\log4-1>0$. Also $D_{ij}\le\sigma$. Hence the reciprocal weight in (3) is at most the one in (11) on this anchor region.

On the complementary anchor region, freeze $B$ and use its off-block $A$ coordinates. Bounding each restricted integral by its full nonnegative integral and adding gives the pair estimate

$$
\int\frac{|u|^2}{\sigma F_{ij}^2}
\le8\bigl(\|\nabla_{y_i}v\|^2+\|\nabla_{y_j}v\|^2\bigr)
+2C_*\|u\|^2.
\tag{13}
$$

Only different partner-gradient directions have been added; the derivative coefficient is not doubled again.

For a graph $\mathcal E$, each spatial gradient occurs at most $\Delta$ times, and $|\mathcal E|\le9\Delta/2$. Therefore

$$
\sum_{\{i,j\}\in\mathcal E}
\int\frac{|u|^2}{\sigma F_{ij}^2}
\le8\Delta\|\nabla v\|^2+9\Delta C_*\|u\|^2.
\tag{14}
$$

At rank two, $d^2=9$ and $c_2>8$. Thus

$$
9C_*<324<8d^2c_2.
$$

Use (6) and $\mathcal H_2[u]\ge c_2\|u\|^2$ to absorb the second term in another $8\Delta d^2\mathcal H_2[u]$. This proves (3).

The proof first holds on the original compact physical core. Inequality (6), form approximation, and monotone truncation of the nonnegative reciprocal multiplier extend it to $Q(L_2)$. In particular, its left side is finite as a conclusion, not as an assumption.

## All-radius observation and the actual source

On $F_{ij}\le\delta\sigma^{-3/2}$, one has

$$
\sigma^2\le\frac{\delta^2}{\sigma F_{ij}^2}.
$$

The union indicator is bounded by the sum over pairs, so (3) immediately proves (4).

There is a fully explicit sufficient normalized-commutator condition. Put

$$
L_\delta=\log\frac{8\sigma^{5/2}}{\delta}.
$$

Then

$$
\boxed{
D_{ij}\le\frac{\delta}{2\sigma^{3/2}L_\delta}
\quad\Longrightarrow\quad
F_{ij}\le\delta\sigma^{-3/2}.
}
\tag{15}
$$

Indeed, at the displayed right endpoint,
$\log(4\sigma/D)=L_\delta+\log L_\delta\le2L_\delta$, because $L_\delta\ge1$. Monotonicity gives the assertion for smaller $D$. The threshold decays like $\sigma^{-3/2}$ with an additional logarithmic factor, not as a fixed angular tube.

For a rank-two actual hard column $u_a=C_a\eta$, physical coordinates are $X=s_2y$ and $|M_{2,\alpha}|\le|X|^2$. Therefore every measurable scalar weight $0\le w_a\le1$ satisfies

$$
\int_{\mathcal B_{\mathcal E}(\delta)}
\left|\left\langle u_a\Gamma_\alpha,
w_aM_{2,\alpha}u_a\right\rangle\right|
\le16\Delta s_2^2d^2\delta^2\,\mathcal H_2[u_a].
\tag{16}
$$

For the original canonical forest, the unchanged hard-energy budget and at most $N/2$ nontrivial children give, after summing rank-two leaves,

$$
\frac{|\text{deleted rank-two pair current}|}{q}
\le C_{A,B,\Delta}\delta_N^2N^{3/2}.
\tag{17}
$$

Thus $\delta_N=o(N^{-3/4})$ is sufficient. This uses absolute integrability of the removed current. It does not apply a sharp multiplier to $\eta$, assign a new residual to it, or assert a Ward flux estimate for that multiplier.

The pinned source already has stronger dynamical removal results for complete fixed small-rank currents; see its [rank-two energy-column theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/rank-two-curvature-energy-column.md) and [fixed-rank regularized-square theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/rank-four-regularized-square.md). Equation (17) is not advertised as the first removal of rank-two leaves. Its new content is the original-form critical reciprocal-pair estimate and its geometric, all-radius scope; the companion [hard-current note](hard-current-dynamics.md) keeps the existing dynamical results distinct.

## Rotation and domain boundary

The estimate is uniform in a fixed orthonormal spatial frame. Averaging the rotated multiplier or its bad-region indicator over normalized Haar measure on $SO(9)$ preserves the same bound, by nonnegativity, physical rotational invariance, and Tonelli's theorem. This yields a rotationally invariant averaged observable without restricting the state to any Spin(9) type.

An average must not be replaced by a pointwise union over rotations. In particular, whenever the tuple map from $\mathbb R^9$ to the traceless Hermitian matrix space has a nontrivial kernel, a spatial rotation can make one component zero. The rotation-saturated family having a commuting pair then contains that configuration. For $n=2,3$, the target dimension $n^2-1<9$ forces this kernel for every tuple. Thus the low-rank fixed-frame observation could not imply exclusion of the corresponding saturated family.

The scalar defects in (2) are invariant under color conjugation and continuous. Neither this fact nor the Fubini proof provides a smooth source multiplier with a paid commutator. The logarithmic endpoint controls the stated reciprocal moment and current restriction. Further derivative or operator-graph conclusions require a separate argument.
