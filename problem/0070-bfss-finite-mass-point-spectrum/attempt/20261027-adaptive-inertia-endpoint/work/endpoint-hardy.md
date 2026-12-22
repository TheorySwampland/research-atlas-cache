# The fixed-rank Hardy endpoint and an intrinsic squared-connection normalization

## Result and scope

The reciprocal full-inertia exponent reaches **$p=1$** on the original physical form domain. This is the critical exponent for a bound by one physical energy form: every $p>1$ fails by dilation toward the origin. The endpoint is obtained from the codimension of the complete reducible locus and a thin-set Hardy inequality, rather than by integrating the preceding low-spectral-space tail.

The geometric Hardy constant proved here is finite at each rank. It is not computed and no uniform or polynomial bound on its rank dependence is claimed. Consequently there are two distinct conclusions:

1. The published polynomially normalized inverse inertia has a finite $p=1$ form bound at every fixed rank, with an unquantified rank constant.
2. An intrinsic, possibly much smaller, threshold has a $p=1$ bound with the explicit small defect needed by original form sources. This threshold is defined by a scalar geometric Hardy constant, not by a positive physical spectral gap.

Set

$$
d_N=N^2-1,\qquad h_N=d_N^{-1},\qquad
L_N=-h_N^2\Delta+2U_N+2\Phi_N\ge0,
$$

$$
U_N\ge0,\qquad \|\Phi_N(y)\|\le4\sqrt2|y|,\qquad
\sigma(y)=\sqrt{1+|y|^2}.
$$

The full color inertia is the one already used in the preceding batch:

$$
g_N(y)=\inf_{\substack{A=A^*,\ \operatorname{Tr}A=0\\\|A\|_{\rm HS}=1}}
\sum_{i=1}^9\|[A,\sqrt N\,y_i]\|_{\rm HS}^2.
$$

Define the scalar geometric constant

$$
\kappa_N=
\sup_{0\ne v\in C_c^\infty(\mathbb R^{9d_N})}
\frac{\displaystyle\int g_N(y)^{-1}|v(y)|^2\,dy}
{\displaystyle\int|\nabla v(y)|^2\,dy}.
\tag{1}
$$

The value on the zero set of $g_N$ is understood through monotone truncation. The proof below establishes

$$
0<\kappa_N<\infty\qquad(N\ge2).
\tag{2}
$$

Every original physical form vector satisfies

$$
\boxed{
\int\frac{|u(y)|^2}{\sigma(y)g_N(y)}\,dy
\le\kappa_Nh_N^{-2}
\left[q_{L_N}[u]+\left(8\sqrt2+\frac{h_N^2}{2}\right)\|u\|^2\right].
}
\tag{3}
$$

In particular the left side is finite without an upper position moment. It controls the square of the mechanical-connection operator norm, with the displayed radial weight, since that norm squared is $g_N^{-1}$ on the irreducible set.

For an explicit source normalization define

$$
\lambda_N^{\rm H}=\frac{h_N^4}{\kappa_N},\qquad
\Gamma_N^{\rm H}(y)=\lambda_N^{\rm H}\sigma(y)^{-3}.
\tag{4}
$$

Then the full reciprocal moment, including both sides of the threshold, obeys

$$
\boxed{
\int\sigma(y)^2\frac{\Gamma_N^{\rm H}(y)}{g_N(y)}|u(y)|^2\,dy
\le h_N^2q_{L_N}[u]
+\left(8\sqrt2h_N^2+\frac{h_N^4}{2}\right)\|u\|^2.
}
\tag{5}
$$

The same inequality holds after replacing its weight by any smaller nonnegative multiplier, including the bad-region weight

$$
\mathbf1_{\{g_N<\Gamma_N^{\rm H}\}}
\frac{\Gamma_N^{\rm H}}{g_N}.
$$

To ensure that the new threshold is contained in the preceding polynomially normalized region, one may replace the coefficient in (4) by

$$
\widehat\lambda_N^{\rm H}
=\min\left\{\frac{h_N^4}{\kappa_N},\ 2^{-14}N^{-9/4}\right\},
\qquad \widehat\Gamma_N^{\rm H}
=\widehat\lambda_N^{\rm H}\sigma^{-3}.
\tag{6}
$$

Indeed $\sigma\ge\rho=\max\{1,|y|\}$, so this is no larger than the published threshold $2^{-14}N^{-9/4}\rho^{-3}$. Equation (5) remains valid. There is no claim that (4) or (6) improves that polynomial threshold.

## Provenance and imported analytic theorems

The source unit is pinned at [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum).
The baseline is the [weighted full-inertia proof](https://github.com/TheorySwampland/research-atlas-cache/blob/b6db53c6b9f9dbbb7621414f2dac079a1417160f/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-weighted-inertia-current/work/weighted-inertia.md) at cache commit b6db53c6b9f9dbbb7621414f2dac079a1417160f. Its radius-free binary spectral cut and original physical normalization are used below.

Two published mathematical theorems supply the endpoint Hardy step:

- Philipp Hieronymi and Chris Miller, [*Metric dimensions and tameness in expansions of the real field*, Theorem A and Section 3.1, version 2](https://arxiv.org/html/1510.00964v2): for a closed semialgebraic subset of Euclidean space, Assouad dimension equals its ordinary semialgebraic dimension. The statement is global, including unbounded sets; the real field is the relevant o-minimal structure.
- Juha Lehrback, [*Hardy inequalities and Assouad dimensions*, Theorem 1.1 and Corollary 6.6, version 3](https://arxiv.org/html/1402.6134v3): a closed set of Assouad codimension greater than $2$ in Euclidean space satisfies the thin-complement $2$-Hardy inequality. Corollary 6.6 permits bounded-support Lipschitz test functions without requiring them to vanish on that set.

All geometric reductions, the original-form globalization, source normalization and endpoint obstructions below are derived here. The imported results do not provide a rank-uniform value for the constant in (1).

## The complete reducible locus

Let

$$
\mathcal S_N=\{y:g_N(y)=0\},\qquad
\delta_N(y)=\operatorname{dist}(y,\mathcal S_N),\qquad D=9d_N.
$$

The locus is precisely the set of Hermitian tuples with a common nontrivial invariant subspace. If $g_N=0$, a nonzero traceless Hermitian $A$ commutes with every $y_i$; any nontrivial spectral projection of $A$ gives the invariant subspace. Conversely, a common invariant subspace has an orthogonal projection $P$ commuting with every Hermitian $y_i$, and $P-(\operatorname{rank}P)I/N$ is a nonzero traceless commuting matrix.

The inertia matrix is a positive semidefinite $d_N\times d_N$ matrix with quadratic polynomial entries in $y$. Thus

$$
\mathcal S_N=\{y:\det(N\Lambda_y|_{\rm traceless})=0\}
$$

is a closed real algebraic cone. The origin and all higher-commutant strata are included.

For a binary rank-$k$ projection, put $q_k=2k(N-k)$. The Grassmannian of such projections has real dimension $q_k$. For a fixed projection, the space of block-diagonal traceless Hermitian nine-tuples has dimension $D-9q_k$. Its associated vector bundle over the Grassmannian therefore has total dimension $D-8q_k$, and its polynomial incidence map covers every tuple reducible with that block size. Taking the finite union over $1\le k<N$ gives

$$
\dim\mathcal S_N\le D-8\min_kq_k
=D-16(N-1).
\tag{7}
$$

This includes relative block centers: each of the nine matrices has only its total trace removed. Dropping those centers would give an incorrect dimension.

By the semialgebraic dimension theorem,

$$
\dim_A\mathcal S_N\le D-16(N-1)<D-2.
\tag{8}
$$

Thus the complete reducible set is thin enough for the full-space Hardy theorem, even at the singular intersections of its block strata.

## Exact comparison with distance to reducibility

For a rank-$k$ projection $P$, let $e_P(y)$ be the native off-block norm. Orthogonal block projection of each $y_i$ preserves its total trace and gives the nearest tuple commuting with $P$. Consequently

$$
\delta_N(y)^2=\min_{1\le k<N}\ \min_{\operatorname{rank}P=k}e_P(y)^2.
\tag{9}
$$

Compactness of the projection spaces makes this minimum attained.

The radius-free cut from the preceding batch supplies a binary split $j$ of a normalized minimizer of $g_N$ such that

$$
\eta_A^2\le\frac N4g_N(y),\qquad
e_j(y)^2=\frac{2j(N-j)}{N^2}\eta_A^2.
$$

Since $j(N-j)\le\lfloor N^2/4\rfloor$,

$$
\delta_N(y)^2
\le c_Ng_N(y),\qquad
c_N=\frac{\lfloor N^2/4\rfloor}{2N}\le\frac N8.
\tag{10}
$$

For the converse, choose a minimizing rank-$k$ projection in (9) and test the inertia with

$$
A=\frac{P-(k/N)I}{\sqrt{k(N-k)/N}}.
$$

This $A$ is traceless and has Hilbert--Schmidt norm one. Its two eigenvalues differ by $\sqrt{N/[k(N-k)]}$, so

$$
g_N(y)\le\frac{N^2}{k(N-k)}e_P(y)^2
\le\frac{N^2}{N-1}\delta_N(y)^2.
\tag{11}
$$

Equations (10)--(11) are a global quadratic equivalence between the complete inertia gap and distance to the complete reducible cone. They need no matrix cap, no fixed block profile and no excluded commutant. In particular,

$$
\boxed{
\frac1{g_N(y)}\le\frac{c_N}{\delta_N(y)^2}
}
\quad\text{away from }\mathcal S_N.
\tag{12}
$$

At $N=2$ the two constants agree and $g_2=4\delta_2^2$; no optimality at higher rank is asserted.

## The ambient Hardy constant

Apply the thin-set theorem to Euclidean space minus $\mathcal S_N$. Equation (8) verifies its strict codimension hypothesis. There is a finite constant $H_N$ such that

$$
\int\frac{|v|^2}{\delta_N^2}
\le H_N\int|\nabla v|^2,
\qquad v\in C_c^\infty(\mathbb R^D).
\tag{13}
$$

The permission for $v$ not to vanish on $\mathcal S_N$ is essential here: the original physical form domain has no imposed boundary condition on the reducible locus. Corollary 6.6 supplies exactly this permission. The set has zero Lebesgue measure by (7), and the weighted integrals are defined by monotone truncation.

Combining (12)--(13) gives $\kappa_N\le c_NH_N<\infty$. It is strictly positive because irreducible tuples form a nonempty open set and a nonzero smooth scalar function can be supported in that set. For example, a diagonal matrix with distinct eigenvalues together with a Hermitian matrix whose adjacent off-diagonal entries are nonzero has only scalar common commutant; the remaining seven matrices can be zero.

Componentwise application of (13) proves the same inequality for vectors with any finite fermionic multiplicity and for Hilbert-valued auxiliary multiplicities, by summation and monotone convergence. Equivalently one may apply the scalar inequality to the pointwise norm and use the usual weak gradient inequality. This step makes no choice of a physical gauge sector.

The supremum (1) now defines an intrinsic finite positive constant. It is not a physical spectral infimum or a conjectural gap, and its definition does not assume the target statement about point spectrum.

## Returning to the original physical form

The ambient Hardy bound controls the kinetic form. Globally the kinetic form cannot simply be replaced by $L_N$ because the fermionic potential has an unbounded negative lower bound. The following radial multiplier pays that term exactly.

Put

$$
m=\sigma^{-1/2},\qquad n=\sqrt{1-\sigma^{-1}}.
$$

Both are bounded radial Lipschitz multipliers, $m^2+n^2=1$, and a direct derivative calculation gives

$$
|\nabla m|^2+|\nabla n|^2
=\frac{\sigma+1}{4\sigma^4}\le\frac12
\quad\text{almost everywhere}.
\tag{14}
$$

At the origin this is understood in the Lipschitz sense; the bound is uniform. Radial multiplication preserves the original gauge and rotation restrictions. The original physical IMS identity and nonnegativity of $q_{L_N}[nu]$ imply

$$
q_{L_N}[mu]\le q_{L_N}[u]+\frac{h_N^2}{2}\|u\|^2.
\tag{15}
$$

For a compactly supported physical core vector,

$$
\begin{aligned}
h_N^2\|\nabla(mu)\|^2
&\le q_{L_N}[mu]+8\sqrt2\int |y|m(y)^2|u(y)|^2\,dy\\
&\le q_{L_N}[u]+\left(8\sqrt2+\frac{h_N^2}{2}\right)\|u\|^2,
\end{aligned}
\tag{16}
$$

where $|y|/\sigma\le1$ was used. Apply the ambient Hardy inequality to $mu$ to obtain (3). Approximation in the original physical form norm, extraction of an almost-everywhere convergent subsequence, and Fatou's lemma extend it to every physical form vector. This proof does not require separate global finiteness of the kinetic form or a positive position moment before the argument.

In the notation $\rho=\max\{1,|y|\}$, one has $\rho\le\sigma\le\sqrt2\rho$. Thus (3) also implies

$$
\int\frac{|u|^2}{\rho g_N}
\le\sqrt2\,\kappa_Nh_N^{-2}
\left[q_{L_N}[u]+\left(8\sqrt2+\frac{h_N^2}{2}\right)\|u\|^2\right].
\tag{17}
$$

In particular the preceding weighted normalization $\Gamma_N^{\rm w}=2^{-14}N^{-9/4}\rho^{-3}$ has a full $p=1$ bound after multiplication by $\rho^2$. Its coefficient contains $\kappa_Nh_N^{-2}$; (17) alone does not recover the preceding rank-uniform small defect at that polynomial threshold.

### Every subcritical power

For each fixed $N$ and $0<p<1$, put

$$
V_N=(\sigma g_N)^{-1},\qquad
A_N=\kappa_Nh_N^{-2},\qquad
B_N=8\sqrt2+\frac{h_N^2}{2}.
$$

Holder's inequality and (3) give

$$
\int V_N^p|u|^2
\le\left(\int V_N|u|^2\right)^p\|u\|^{2(1-p)}
\le A_N^p\left(q_{L_N}[u]+B_N\|u\|^2\right)^p
\|u\|^{2(1-p)}.
\tag{17a}
$$

For every $\epsilon>0$, the scalar Young inequality therefore yields

$$
\boxed{
\int V_N^p|u|^2
\le\epsilon q_{L_N}[u]
+\left[\epsilon B_N+(1-p)
\left(\frac{pA_N}{\epsilon}\right)^{p/(1-p)}\right]\|u\|^2.
}
\tag{17b}
$$

Thus every subcritical reciprocal power with this radial weight is infinitesimally form-bounded at fixed rank. This extends the qualitative exponent range to all $p<1$, with the same unquantified rank dependence in $\kappa_N$. It does not assert an unweighted position moment: the weight here is exactly $V_N^p=\sigma^{-p}g_N^{-p}$.

## Intrinsic normalization and actual sources

Multiplying (3) by $h_N^4/\kappa_N$ gives (5). More generally, any coefficient $0<\lambda_N\le h_N^4/\kappa_N$ has that same bound. For an actual form-source map $S$ with

$$
\|S\|\le A_0,\qquad q_{L_N}[Sf]\le e_N\|f\|^2,
$$

one obtains the operator Gram estimate

$$
\boxed{
S^*\sigma^2\frac{\Gamma_N^{\rm H}}{g_N}S
\preceq
\left[h_N^2e_N+
\left(8\sqrt2h_N^2+\frac{h_N^4}{2}\right)A_0^2\right]I.
}
\tag{18}
$$

For a bounded source norm and $e_N=o(h_N)$, the right side is $O(h_N^2)=o(h_N)$. All inverse weights remain original multiplication observations; no derivative of their boundary or of the actual source is introduced.

The same statement applies to the square of the mechanical connection. If $C_yA=(i[A,\sqrt N\,y_i])_i$ and $K_y=(C_y^*C_y)^{-1}C_y^*$ on $g_N>0$, then $\|K_y\|^2=g_N^{-1}$. Equation (3) controls $\sigma^{-1}\|K_y\|^2$ as a scalar majorant, and (5) supplies its intrinsically normalized version. No positive eigenvalues were removed from the full inertia to define this inverse; the zero set has zero mass for all original form vectors.

The curvature transfer is also immediate. With the physical conventions

$$
s_n^2=d_nn^{-1/3},\qquad L_n=\alpha_nH_n,\qquad
\alpha_n=\frac2{d_nn^{1/3}},\qquad |M_{n,\alpha}|\le s_n^2\sigma^2,
$$

equation (5) gives the full multiplier inequality

$$
\boxed{
\frac{\Gamma_n^{\rm H}}{g_n}|M_{n,\alpha}|
\preceq
2n^{-2/3}h_n^2H_n
+s_n^2\left(8\sqrt2h_n^2+\frac{h_n^4}{2}\right)I.
}
\tag{19}
$$

For $n\ge2$, one has $d_n\ge(3/4)n^2$ and $h_n^2\le1/9$, so the second coefficient is at most

$$
\frac43\left(8\sqrt2+\frac1{18}\right)n^{-7/3}.
\tag{20}
$$

Thus the same $n^{-7/3}$ rank-conservation debit from the preceding actual-current argument is available, now for a first reciprocal inertia rather than a half power, at the intrinsic threshold. The useful polynomial threshold and the unknown geometric threshold must remain distinct.

## Why $p=1$ is the endpoint for an energy-form estimate

Fix a rank. Pair the $16$ real adjoint fermions into $8$ complex adjoint annihilator species. Their common Fock vacuum is $SU(N)$-invariant: color rotations mix only adjoint indices within each annihilator species, so they preserve the vacuum. Choose a nonnegative smooth scalar bump around an irreducible tuple in an annulus, with support inside the open irreducible set, and average it over the compact color group. Its product with that vacuum is a nonzero compactly supported original physical core vector $v$. Dilation preserves its gauge constraint and parity. Normalize its $L^2$ norm and set

$$
v_\varepsilon(y)=\varepsilon^{-D/2}v(y/\varepsilon).
$$

The exact homogeneities are

$$
g_N(\varepsilon y)=\varepsilon^2g_N(y),\quad
U_N(\varepsilon y)=\varepsilon^4U_N(y),\quad
\Phi_N(\varepsilon y)=\varepsilon\Phi_N(y).
$$

Consequently

$$
q_{L_N}[v_\varepsilon]
=h_N^2\varepsilon^{-2}\|\nabla v\|^2
+2\varepsilon^4\langle v,U_Nv\rangle
+2\varepsilon\langle v,\Phi_Nv\rangle
=O(\varepsilon^{-2}).
\tag{21}
$$

For any nonnegative weight a(y) bounded below by a positive number near the origin,

$$
\int a(y)g_N(y)^{-p}|v_\varepsilon(y)|^2\,dy
\ge c\varepsilon^{-2p}.
\tag{22}
$$

If $p>1$, (22) cannot be bounded by $Aq_{L_N}[v_\varepsilon]+B\|v_\varepsilon\|^2$ for any fixed finite $A,B$. This includes the $\sigma^{-1}$ weight, both published inverse-inertia normalizations, and the intrinsic normalization (4), because their radial factors stay positive near the origin. The claim concerns weights locally bounded below there; it does not forbid stronger radial weights that vanish at the origin, higher energy regularity, or narrower classes of states.

The same scaling rules out an all-form tail bound with exponent $\beta>1$ and finite coefficients, for any fixed threshold locally bounded below near the origin. Choose $t_\varepsilon$ proportional to $\varepsilon^2$ so that the whole support of $v_\varepsilon$ lies in $\{g_N<t_\varepsilon\Gamma\}$. Its observed mass stays bounded below while $t_\varepsilon^\beta$ times its form energy tends to zero when $\beta>1$.

At $p=1$ the ratio in (22) to the kinetic contribution in (21) remains positive. Thus a fixed positive reciprocal normalization is not infinitesimally form-bounded: shrinking the bad-region indicator alone cannot make its relative energy coefficient arbitrarily small. The calibration in (4) changes the normalization itself and therefore does not contradict this obstruction.

## Exact frontier

The previous exponent $\beta_N<8/9$ was a limitation of that particular low/high spectral observation argument. The ambient Hardy route reaches the critical reciprocal exponent on the entire original form domain. It supplies a sharp conceptual endpoint and an intrinsic source normalization with an explicit $o(h_N)$ defect.

What is still missing is a useful rank bound on $\kappa_N$, or a more local Hardy estimate preserving the preceding polynomial threshold with the same small rank defect. None of the imported dimension theorems supplies that bound automatically. The result does not prove massive-window point-spectrum exclusion, radial tightness, or an energy-preserving cutoff by the inertia mask.
