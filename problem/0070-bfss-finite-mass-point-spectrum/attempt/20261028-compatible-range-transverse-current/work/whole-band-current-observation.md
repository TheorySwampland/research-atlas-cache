# Uniform-in-time bad-region curvature observation on the whole physical mass band

## Statement

The all-rank transverse estimate and the isometric band construction combine to give a bounded **local bad-region curvature compression on the entire original physical mass band**. The bound is uniform for all canonical evolution times. It follows from conservation of norm and energy and the actual hard-projection energy debit; no transfer of an unbounded current through an $L^2$ Duhamel estimate is used.

Let

$$
\mathcal E_N=\operatorname{Ran}
\mathbf1_{[A/(2N),B/(2N)]}(H_N),
\qquad K=H_N|_{\mathcal E_N},
\qquad 0<A<B.
$$

The companion [isometric graph-range theorem](compatible-graph-range.md) constructs

$$
\mathcal U:\mathcal E_N\longrightarrow D(H),
\qquad \mathcal U^*\mathcal U=I,
\qquad H\ge0,
$$
$$
\rho_N:=\|H\mathcal U-\mathcal UK\|
=O_B(G_N^{-1}N^{-11/2}),\qquad G_N\ge1.
\tag{1}
$$

Here $H$ is the unchanged canonical total Hamiltonian, including all terminal patterns, centers, and label measures. The original source remains pinned to [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum); the preceding cache is [8ba49a5d7cd510a2ccc0739afe1548b2253598a6](https://github.com/TheorySwampland/research-atlas-cache/tree/8ba49a5d7cd510a2ccc0739afe1548b2253598a6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-normalized-source-all-radius).

For every nontrivial child $a$ retain the actual ordinary projection

$$
C_a=1-P_{n_a,N^{-3}},\qquad n_a\ge2.
$$

Use the native variables and the all-rank region from the companion [transverse theorem](transverse-commutator-current.md):

$$
d_n=n^2-1,\quad h_n=d_n^{-1},\quad
X=s_ny,\quad s_n^2=d_nn^{-1/3},
\quad r=|y|,\quad\sigma=(1+r^2)^{1/2},
$$
$$
\mathcal Q_n(\epsilon)
=\left\{U_n\le
\epsilon^{4/3}n^{5/9}d_n^{-1}r^{4/3}\sigma^{-2/3}\right\},
\qquad \epsilon_N=N^{-1}.
\tag{2}
$$

Fix arbitrary measurable scalar weights $0\le w_{\pi,a}\le1$ on the full canonical pattern configuration spaces. They may depend on all child and center variables. Define the signed bad-region curvature form

$$
\mathfrak B_{\alpha,N}[v,z]
=\sum_{\pi,a}
\int \mathbf1_{\mathcal Q_{n_a}(\epsilon_N)}w_{\pi,a}
\left\langle C_av_\pi,M_{a,\alpha}C_az_\pi\right\rangle.
\tag{3}
$$

All original graded child embeddings are retained. The form is well defined on $Q(H)\times Q(H)$ by the estimates below. It is not being assumed to define a bounded multiplication operator on the full canonical Hilbert space.

For

$$
V_t=e^{-itH}\mathcal U,\qquad t\in\mathbb R,
$$

there is a unique bounded self-adjoint operator $B_{\alpha,N}(t)$ on $\mathcal E_N$ defined by

$$
\langle f,B_{\alpha,N}(t)g\rangle
=\mathfrak B_{\alpha,N}[V_tf,V_tg].
\tag{4}
$$

The notation $\mathcal U^*e^{itH}\mathfrak B_{\alpha,N}e^{-itH}\mathcal U$ denotes this compressed form. It does not assert that all band outputs belong to the operator domain of the unbounded curvature multiplier.

There is a rank-independent constant $b_0$ from the already fixed compact-soft bounds such that

$$
\boxed{
\sup_{t\in\mathbb R}\|B_{\alpha,N}(t)\|
\le C_N,
\qquad
C_N=N^{-2}\left[
\frac83\left(\frac B{2N}+\rho_N\right)
+\frac{32}{3}b_0N^{-2}+13N
\right]
=O_B(N^{-1}).
}
\tag{5}
$$

The same bound controls the sum of the **absolute local current densities**, including the original right Clifford factor. Thus it is stronger than a cancellation estimate for the compressed signed form. The bound holds on the whole band, whether its spectral measure is continuous or has an atom.

## A positive majorant on the canonical form domain

For each child let

$$
L_n=\alpha_nH_n,\qquad
\alpha_n=\frac2{d_nn^{1/3}},\qquad
B_n=8\sqrt2+\frac{h_n^2}{2}<13.
$$

The transverse theorem proves, for every original physical form vector $u$ with arbitrary spectators,

$$
\int_{\mathcal Q_n(\epsilon)}
w\sqrt{V_{{\rm bos},n}}\,|u|^2
\le\epsilon^2n
\left(q_{L_n}[u]+B_n\|u\|^2\right),
\qquad0\le w\le1.
\tag{6}
$$

This is where the exact original identity $M_{n,\alpha}^2=V_{{\rm bos},n}I$ is used. Define the nonnegative form

$$
\mathfrak A_N[v]
=\sum_{\pi,a}
\int \mathbf1_{\mathcal Q_{n_a}(\epsilon_N)}w_{\pi,a}
\sqrt{V_{{\rm bos},a}}\,|C_av_\pi|^2.
\tag{7}
$$

The original [hard-child energy bound](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md) gives

$$
d_a^{\rm Q}:=\|Q_aP_a\|
\le C_QN^{-3/2}/\mathfrak R_{n_a},
\quad\mathfrak R_{n_a}\ge1,
$$
$$
q_{H_a}[C_av_\pi]
\le2q_{H_a}[v_\pi]+8(d_a^{\rm Q})^2\|v_\pi\|^2.
\tag{8}
$$

Because each pattern has at most $N/2$ nontrivial children,

$$
b_N:=\sup_\pi\sum_{a\in\pi}(d_a^{\rm Q})^2
\le b_0N^{-2},\qquad b_0=C_Q^2/2.
\tag{9}
$$

This is an operator-uniform bound; it does not rely on the particular distribution of one original witness among terminal patterns.

Now $n\alpha_n\le4/3$, $B_n<13$, and $\sum_an_a\le N$. Summing (6) and applying (8)--(9) proves, for every $v\in Q(H)$,

$$
\boxed{
\mathfrak A_N[v]
\le\epsilon_N^2\left[
\frac83q_H[v]
+\left(\frac{32}{3}b_N+13N\right)\|v\|^2
\right].
}
\tag{10}
$$

In particular the integral defining $\mathfrak A_N$ is finite without any position-moment premise. Pointwise operator Cauchy--Schwarz, followed by Cauchy--Schwarz over the actual pattern and label measures, gives

$$
\boxed{
|\mathfrak B_{\alpha,N}[v,z]|
\le\mathfrak A_N[v]^{1/2}\mathfrak A_N[z]^{1/2}.
}
\tag{11}
$$

This proves the form-domain assertion following (3). No commutation between $C_a$ and $H$, the region indicator, or the curvature is used.

## Conservation gives the uniform bound for every time

The isometry and intertwining error in (1) imply

$$
q_H[\mathcal Uf]
=\langle f,Kf\rangle
+\operatorname{Re}\langle\mathcal Uf,
(H\mathcal U-\mathcal UK)f\rangle
\le E_N\|f\|^2,
$$
$$
E_N:=\frac B{2N}+\rho_N.
\tag{12}
$$

For every $t\in\mathbb R$, the self-adjoint evolution preserves the original norm and energy:

$$
\|V_tf\|=\|f\|,\qquad
q_H[V_tf]=q_H[\mathcal Uf]\le E_N\|f\|^2.
\tag{13}
$$

Equations (10) and (13) therefore give

$$
\mathfrak A_N[V_tf]\le C_N\|f\|^2,
\qquad t\in\mathbb R,
\tag{14}
$$

with $C_N$ from (5). Combining (11) with (14) gives a bounded sesquilinear form on the input band with bound $C_N\|f\|\|g\|$. Riesz representation proves (4)--(5). Its self-adjointness follows from the real scalar weights and the original self-adjoint curvature embeddings.

Equivalently, the positive compressed majorant $A_N(t)$ defined by (7) satisfies

$$
0\le A_N(t)\le C_NI,
\qquad -A_N(t)\le B_{\alpha,N}(t)\le A_N(t).
\tag{15}
$$

If a fixed normalized column multiplicity is present, tensor all maps with its identity. Right Clifford multiplication commutes with these left-acting maps and preserves the positive form (7). Consequently

$$
\boxed{
\sum_{\pi,a}\int_{\mathcal Q_{n_a}(N^{-1})}
w_{\pi,a}
\left|\left\langle (C_aV_tf)_\pi\Gamma_\alpha,
M_{a,\alpha}(C_aV_tf)_\pi\right\rangle\right|
\le C_N\|f\|^2,
\qquad t\in\mathbb R.
}
\tag{16}
$$

The same all-time assertion holds with $e^{-it(2NH)}$ because (13) holds at every real time. No time-growth factor appears in this local observation. Evolution need not retain the initial graph-gate support: the proof only uses the conserved norm and energy, and reapplies the actual hard-column debit (8) at each time.

## Scope

At $t=0$, (5) is the requested whole-band $O(N^{-1})$ operator bound. For an actual point witness in the prescribed mass window, its size relative to $q\asymp N^{-1/2}$ is $O(N^{-1/2})$, consistent with the unchanged-source current theorem.

This result controls only the portion of current in the explicit bad-potential region (2), with any additional scalar restriction between zero and one. It does not estimate the entire curvature current, prove that its complementary contribution is small, or exclude physical point spectrum. The all-time bound is a new application of a form majorant and conservation; the $L^2$ dynamics comparison in the isometric-range theorem is not used to transfer an unbounded observable.
