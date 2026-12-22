# An all-radius logarithmic inertia gate with controlled Ward flux and source error

## Result

The inertia restriction can be implemented by a scalar charge-form operation, and its own actual Ward flux can be paid at every child rank and every radius. The transition must be much wider in the logarithm of the gap than the preceding indicator gate. The construction below is locally Lipschitz, including at inertia-eigenvalue crossings.

Let $N$ be the parent rank and $n\ge2$ a nontrivial child rank. Put

$$
a_N=N^{-4},\quad d_n=n^2-1,\quad h_n=d_n^{-1},\quad
s_n^2=d_nn^{-1/3},\quad
\sigma_n(y)=\sqrt{1+|y|^2},\quad
\beta_n=\frac{8(n-1)}{9n-8},
$$

$$
\lambda_{N,n}=
\frac{a_N^2n^2s_n^2h_n^2}{600\pi^2\sqrt2},
\qquad t_{N,n}=\lambda_{N,n}^{1/\beta_n},
\qquad K_{N,n}=2^{10}\pi a_N^{-1}n^{20/3}.
\tag{1}
$$

All these constants are explicit. Define outer and inner thresholds

$$
\Omega_{N,n}(y)
=t_{N,n}\,2^{-14}n^{-9/4}\sigma_n(y)^{-3},
$$

$$
\boxed{
\omega_{N,n}(y)
=\Omega_{N,n}(y)\exp[-K_{N,n}\sigma_n(y)^2].
}
\tag{2}
$$

There is a gauge- and spatial-rotation-invariant sine/cosine partition
$\chi_{N,n}^2+\zeta_{N,n}=1$, with $0\le\chi_{N,n},\zeta_{N,n}\le1$, such that

$$
\chi_{N,n}=0\quad\hbox{on }g_n\le\omega_{N,n},
\qquad
\chi_{N,n}=1\quad\hbox{on }g_n\ge\Omega_{N,n}.
\tag{3}
$$

On the unchanged actual hard coefficient $u_a=C_a\eta_\pi$, the bad curvature and the gate's own Ward flux satisfy

$$
\boxed{
\frac{|\mathcal J_{w\zeta}|}{q}=O_{A,B}(N^{-13/2}),
\qquad
\frac{\sum_{\pi,a}|R_{\zeta_a,\alpha}[u_a\Gamma_\alpha,u_a]|}{q}
=O_{A,B}(N^{-5/2}).
}
\tag{4}
$$

The sums include every nontrivial child, all patterns and continuous labels. Every prior scalar curvature weight $0\le w_a\le1$ is retained in the first estimate. The Ward estimate concerns $\zeta_a$ itself; no derivative of a prior weight is inferred.

There is also a genuine operation on the entire original coefficient. In each pattern set

$$
\Phi_{N,\pi}=\prod_{a:n_a\ge2}\chi_{N,n_a},
\qquad \eta'_\pi=\Phi_{N,\pi}\eta_\pi.
\tag{5}
$$

Then $\eta'$ has simultaneous inner-good support in every nontrivial child and

$$
\boxed{
\|\eta-\eta'\|^2=O_{A,B}(N^{-7}),\qquad
\|[T_\alpha,\Phi_N]\eta\|=O_{A,B}(N^{-7/2}),
}
\tag{6}
$$

$$
T_\alpha\eta'=q\eta'\Gamma_\alpha+e'_\alpha,\qquad
\|e'_\alpha\|\le r_N+O_{A,B}(N^{-7/2})
=O_{A,B}(N^{-13/4}).
\tag{7}
$$

Thus the existing source floor and its first-order residual scale are preserved. No upper position moment or second Hamiltonian-graph bound is needed.

The inherited leading current $q/3+o(q)$ is preserved on the **original** coefficient by the scalar split in (4). It is not asserted automatically for the new product coefficient. In particular $C_a\Phi_N\eta$ need not retain the support of $\Phi_N\eta$, since the compact hard projection need not commute with the scalar gate.

## Inputs, normalization and provenance

Use the source's canonical physical child operator and its native dilation,

$$
H_n=-\tfrac12\Delta_X+V_{{\rm bos},n}+F_n,\qquad
X=s_ny,\qquad
L_n=\alpha_nH_n=-h_n^2\Delta_y+2U_n+2\Phi_n^{\rm Y},
$$

$$
\alpha_n=\frac2{d_nn^{1/3}},\qquad
L_n\ge0,\qquad U_n\ge0,\qquad
\|\Phi_n^{\rm Y}(y)\|\le4\sqrt2|y|.
\tag{8}
$$

The superscript on the Yukawa multiplier distinguishes it from the product gate. The physical kinetic coefficient in native coordinates is

$$
\frac1{2s_n^2}=\frac{h_n^2}{\alpha_n}.
$$

The full inertia $g_n$ and its zeros are unchanged. The previous [all-rank tail and adaptive theorem](https://github.com/TheorySwampland/research-atlas-cache/tree/a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-adaptive-inertia-endpoint) give, with $\rho_n=\max\{1,|y|\}$,

$$
\rho_n^2\mathbf1_{\{g_n<t\Gamma_n\}}
\preceq t^{\beta_n}(8L_n+\widetilde\delta_n I),\qquad
\Gamma_n=2^{-14}n^{-9/4}\rho_n^{-3},
$$

$$
\widetilde\delta_n=2^{46-41n}+c_\chi d_n^{-2},
\qquad c_\chi=\frac{2\pi^2}{(\log2)^2}.
\tag{9}
$$

The published Hardy endpoint gives

$$
\int\frac{|u|^2}{\sigma_ng_n}
\le\kappa_nh_n^{-2}
\left(q_{L_n}[u]+c_0\|u\|^2\right),
\qquad c_0=8\sqrt2+\frac1{18}.
\tag{10}
$$

The companion [quantitative geometric theorem](quantitative-hardy.md) proves

$$
\boxed{\kappa_n\le2^{14}n^8,\qquad n\ge2.}
\tag{11}
$$

This is the only new geometric input used to make (1) entirely explicit. If only the earlier finite intrinsic constant is used, the same theorem holds with any $K\ge1$ satisfying

$$
K^2\ge48\pi^2 a^{-2}\kappa_nd_n^3n^{-2/3}.
\tag{12}
$$

The coefficient in (1) satisfies (12), since $48\cdot2^{14}<2^{20}$ and $d_n^3\le n^6$.

The actual current, hard projections and original source are those of [the pinned hard-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md). The Lipschitz Ward form is [the source's family-current form](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-fiber-family-current.md), equation (6). These source-repository references remain pinned at 104716666422a5bb310d009b335baf713fea58a5.

## The logarithmic partition and its derivative

For this section fix $n\ge2$ and $0<a\le1$, and use (1) with $a$ in place of $a_N$. Set

$$
z(y)=
\frac{\log(t\,2^{-14}n^{-9/4}\sigma^{-3}/g_n(y))}
{K\sigma^2},
\qquad
\vartheta(y)=\frac\pi2\min\{1,\max\{0,z(y)\}\},
$$

$$
\chi=\cos\vartheta,\qquad \zeta=\sin^2\vartheta.
\tag{13}
$$

At $g_n=0$ define $\vartheta=\pi/2$. This extension is locally Lipschitz: on every bounded set, the inner threshold is strictly positive, so the gate is constant in a neighborhood of the reducible locus. At eigenvalue crossings the formulas have their ordinary almost-everywhere Sobolev meaning.

To estimate derivatives, regard $\sqrt{g_n(y)}$ as the least singular value of

$$
\mathcal C_y:A\longmapsto
\bigl(i\sqrt n[A,y_i]\bigr)_{i=1}^9.
$$

Since $\|[A,B]\|_{\rm HS}\le2\|A\|_{\rm HS}\|B\|_{\rm HS}$,

$$
|\sqrt{g_n(y)}-\sqrt{g_n(y')}|
\le2\sqrt n\,|y-y'|,
\qquad
|\nabla\log g_n|\le4\sqrt{n/g_n}
\tag{14}
$$

almost everywhere on $g_n>0$.

On the transition $0<z<1$, differentiating (13) gives

$$
|\nabla z|
\le\frac{4\sqrt n}{K\sigma^2\sqrt{g_n}}
+\frac{3|y|}{K\sigma^4}
+\frac{2|y|}{\sigma^2}
\le\frac{4\sqrt n}{K\sigma^2\sqrt{g_n}}+\frac5\sigma.
$$

Thus, with $\mathcal B_{n,t}=\{g_n<t\,2^{-14}n^{-9/4}\sigma^{-3}\}$,

$$
\boxed{
|\nabla\vartheta|^2
\le
\left(\frac{8\pi^2n}{K^2\sigma^4g_n}
+\frac{25\pi^2}{2\sigma^2}\right)
\mathbf1_{\mathcal B_{n,t}}.
}
\tag{15}
$$

Also $|\nabla\chi|\le|\nabla\vartheta|$ and
$|\nabla\zeta|=|\sin(2\vartheta)\nabla\vartheta|
\le|\nabla\vartheta|$. Since $\sigma\ge\rho$, the support set in (15) is contained in the tail region of (9).

## Weighted kinetic control on the original form domain

Write

$$
\mathcal H_n[u]=q_{L_n}[u]+c_0\|u\|^2.
$$

The scalar localization used in the Hardy proof, with $v=\sigma^{-1/2}u$, gives

$$
q_{L_n}[v]\le q_{L_n}[u]+\frac{h_n^2}{2}\|u\|^2,
\qquad
h_n^2\|\nabla v\|^2\le\mathcal H_n[u].
$$

The second estimate uses $2U_n\ge0$ and
$8\sqrt2|y|/\sigma\le8\sqrt2$. Because
$|\nabla\sigma^{-1/2}|^2\le1/4$,

$$
\boxed{
h_n^2\int\sigma^{-1}|\nabla_yu|^2
\le3\mathcal H_n[u],\qquad
\int\sigma^{-1}|\nabla_Xu|^2
\le\frac3{s_n^2h_n^2}\mathcal H_n[u].
}
\tag{16}
$$

These are original physical form estimates, not a claim that unweighted kinetic and potential energies are separately finite.

The elementary bounds $\pi<4$, $\log2>1/2$, and $n\ge2$ give
$\widetilde\delta_n<16$ and $8<c_0<13$. Hence (9) also gives

$$
\int\rho^2\mathbf1_{\mathcal B_{n,t}}|u|^2
\le\lambda(8q_{L_n}[u]+\widetilde\delta_n\|u\|^2)
\le8\lambda\mathcal H_n[u].
\tag{17}
$$

Equations (10), (15)--(17) are the two complementary controls needed below: the inverse-gap derivative uses Hardy, while the radial derivative uses the small outer-region occupation.

## Actual Ward flux at all radii

Retain the physical odd multiplier

$$
B_\alpha=i[Q_\alpha,|X|^2/2],\qquad B_\alpha^2=|X|^2I/2.
$$

The original Ward form is

$$
R_{\zeta,\alpha}[u,v]
=\frac i2\int
\left[
(\nabla_Xu)^*\!\cdot\nabla_X\zeta\,B_\alpha v
-u^*B_\alpha\nabla_X\zeta\!\cdot\nabla_Xv
\right].
\tag{18}
$$

Right Clifford multiplication is unitary and commutes with the physical form. Weighted Cauchy therefore gives

$$
|R_{\zeta,\alpha}[u\Gamma_\alpha,u]|
\le
\left(\int\sigma^{-1}|\nabla_Xu|^2\right)^{1/2}
\left(\int\sigma\|B_\alpha\nabla_X\zeta\|^2|u|^2\right)^{1/2}.
\tag{19}
$$

The physical dilation cancels in the second factor:
$\|B_\alpha\nabla_X\zeta\|^2=|y|^2|\nabla_y\zeta|^2/2$.
Since $|y|^2\le\sigma^2$ and $\sigma\le\sqrt2\rho^2$, (10), (15) and (17) give

$$
\int\sigma\|B_\alpha\nabla_X\zeta\|^2|u|^2
\le
\left[
\frac{4\pi^2n\kappa_n}{K^2h_n^2}
+50\pi^2\sqrt2\,\lambda
\right]\mathcal H_n[u].
\tag{20}
$$

Consequently

$$
|R_{\zeta,\alpha}[u\Gamma_\alpha,u]|
\le
\left[
\frac{2\pi\sqrt{3n\kappa_n}}{K s_nh_n^2}
+\frac{\sqrt{150\pi^2\sqrt2\,\lambda}}{s_nh_n}
\right]\mathcal H_n[u].
$$

The definitions (1) and (12) make each displayed coefficient at most $an/2$. This proves

$$
\boxed{
|R_{\zeta,\alpha}[u\Gamma_\alpha,u]|
\le an\,\mathcal H_n[u].
}
\tag{21}
$$

The same bound holds for the good current mask $\chi^2=1-\zeta$, whose Ward form has the opposite sign.

This is an absolutely convergent, continuous form on the original physical form domain. The source's compactly supported locally Lipschitz formula extends by form-core approximation using (16) and (20). If a radial truncation is inserted first, its extra Ward term tends to zero: its weighted Cauchy factors are tails of the integrable quantities in (16) and (17). Thus (21) is a genuine all-radius flux estimate.

It does not by itself turn the unbounded primitive $\zeta B_\alpha$ into a bounded source test. In particular the bounded-radius estimate for $[H,CYC]$ in the source cannot be sent to infinite radius using only its radius-dependent operator norm. No such inference is used here.

## Physical charge and IMS debit

The scalar charge product rule has the exact physical normalization

$$
\|[Q_\alpha,f]u\|^2
=\frac1{2s_n^2}\int|\nabla_yf|^2|u|^2.
$$

From (15), (10) and (17),

$$
\frac1{2s_n^2}\int|\nabla\vartheta|^2|u|^2
\le
\left[
\frac{4\pi^2n\kappa_n}{s_n^2K^2h_n^2}
+\frac{50\pi^2\lambda}{s_n^2}
\right]\mathcal H_n[u]
$$

$$
\boxed{
\le\frac{a^2n^2h_n^2}{6}\mathcal H_n[u].
}
\tag{22}
$$

Indeed the two terms are at most
$a^2n^2h_n^2/12$ and
$a^2n^2h_n^2/(12\sqrt2)$.
This bounds the commutator for $\chi$ and the full sine/cosine IMS cost. It holds for every charge index, without differentiating the source.

The form-domain assertions follow by closure. The gate is locally Lipschitz, its commutator is bounded relative to the physical form by (22), and compact physical test vectors can be approximated in the charge graph. This is sufficient even though the global pointwise gradient of the mask is unbounded.

## Summation on the unchanged noncommuting hard coefficient

Keep

$$
u_a=C_a\eta_\pi,\qquad
\mathcal E=\sum_{\pi,a}\|Q_aC_a\eta_\pi\|^2,
$$

and the source's complete bound

$$
\sqrt{\mathcal E}\le q\|\eta\|+r_N+C\sqrt{\mathcal B},\qquad
\mathcal B\le N^{-2},\qquad r_N=O(N^{-13/4}).
\tag{23}
$$

It applies at every nontrivial rank with the original $\tau_a=N^{-3}$ and $R_{n_a}\ge1$. Thus $\mathcal E=O_{A,B}(N^{-1})$.

Since $n\alpha_n\le2$, summing (21) and using $\sum_an_a\le N$ proves

$$
\boxed{
\sum_{\pi,a}|R_{\zeta_a,\alpha}[u_a\Gamma_\alpha,u_a]|
\le a\left(2\mathcal E+c_0N\|\eta\|^2\right).
}
\tag{24}
$$

For curvature, $\zeta_a\le\mathbf1_{\mathcal B_{n_a,t}}$ and
$|M_a|\le s_{n_a}^2\rho_{n_a}^2$. The ordinary tail, rather than a differentiated mask, gives

$$
|\mathcal J_{w\zeta}|
\le
\sum_{\pi,a}\lambda_{N,n_a}
\left[
16n_a^{-2/3}q_{H_a}[C_a\eta_\pi]
+C_{\rm M}n_a^{-7/3}\|C_a\eta_\pi\|^2
\right],
$$

where $C_{\rm M}=1+4c_\chi/3$. Because $\lambda_{N,n}\le a^2$,

$$
\boxed{
|\mathcal J_{w\zeta}|
\le a^2\left(16\mathcal E+C_{\rm M}N\|\eta\|^2\right).
}
\tag{25}
$$

Putting $a=a_N$ proves (4), with every source term retained through (23). The split $w_a=w_a\zeta_a+w_a\chi_a^2$ therefore preserves the inherited $q/3+o(q)$ leading current, conditional on the canonical exact-witness stopped-source reduction. Its own added Ward flux is now controlled as well.

Every $C_a$ remains in its original location. No commutation of $P_a$ or $C_a$ with a gate, a physical Hamiltonian or a spectral projection occurs.

## An actual simultaneous scalar source operation

For the unprojected coefficient let

$$
E_0=\sum_{\pi,a}q_{H_a}[\eta_\pi]
\le\|T_\alpha\eta\|^2
\le(q\|\eta\|+r_N)^2.
$$

The full product $\Phi_N$ in (5) is a bounded physical scalar multiplier. Its Gram loss obeys

$$
0\le1-\Phi_{N,\pi}^2\le\sum_a\zeta_a.
$$

Using (9), $\lambda_{N,n}\le a^2$, $\alpha_n\le2/3$, $\widetilde\delta_n<16$, and at most $N/2$ nontrivial children yields

$$
\boxed{
\|\eta\|^2-\|\Phi_N\eta\|^2
\le a^2\left(6E_0+8N\|\eta\|^2\right).
}
\tag{26}
$$

The same upper bound controls $\|(1-\Phi_N)\eta\|^2$.

For the commutator, the distinct child kinetic symbols have the original graded Clifford orthogonality. The product rule and $0\le\chi_a\le1$ give

$$
\|[T_\alpha,\Phi_N]\eta\|^2
\le\sum_{\pi,a}\frac1{2s_{n_a}^2}
\int|\nabla\vartheta_a|^2|\eta_\pi|^2.
$$

For $n\ge2$, $d_n\ge3n/2$, and hence
$n^2h_n^2\le4/9$, $nh_n^2\le2/9$ and
$n^2h_n^2\alpha_n\le8/27$.
Equation (22), $c_0<13$, and rank conservation therefore give

$$
\boxed{
\|[T_\alpha,\Phi_N]\eta\|^2
\le a^2\left(\frac4{81}E_0+\frac{c_0}{27}N\|\eta\|^2\right)
\le a^2(E_0+N\|\eta\|^2).
}
\tag{27}
$$

This holds for each of the sixteen charges. The complete product sine/cosine partition has total IMS debit bounded by the same right side. The universal product identities behind this assertion are

$$
\sum_{\varepsilon}\prod_a f_{a,\varepsilon_a}^2
=\prod_a(\cos^2\vartheta_a+\sin^2\vartheta_a)=1,
$$

$$
\sum_{\varepsilon}
\left|\nabla_a\prod_b f_{b,\varepsilon_b}\right|^2
=
\left(|\nabla_a\cos\vartheta_a|^2+
|\nabla_a\sin\vartheta_a|^2\right)
\prod_{b\ne a}(\cos^2\vartheta_b+\sin^2\vartheta_b)
=|\nabla_a\vartheta_a|^2,
$$

where $f_{a,0}=\cos\vartheta_a$ and $f_{a,1}=\sin\vartheta_a$. These hold for any finite number of children. Summing over the disjoint child coordinate blocks and using physical nonnegativity of every cell except the retained all-good cell gives

$$
q_{H_{\rm tot}}[\Phi_N\eta]
\le q_{H_{\rm tot}}[\eta]+a^2(E_0+N\|\eta\|^2).
\tag{28}
$$

All sums are over the actual patterns and frame-label measures. The other cells of the partition need not be kept as new source rows.

Finally scalar multiplication commutes with the right Clifford action, so the original source equation gives exactly

$$
T_\alpha(\Phi_N\eta)
=q(\Phi_N\eta)\Gamma_\alpha+
\underbrace{\Phi_Ne_\alpha+[T_\alpha,\Phi_N]\eta}_{e'_\alpha}.
\tag{29}
$$

Equations (26)--(29) prove (6)--(7) with the unchanged source-floor order. No derivative of $e_\alpha$ is used. The new coefficient is an actual scalar modification of the original one, not a model state or a spectral quasimode substituted for an exact witness.

For a bounded source map $S$ with an operator total-energy budget $E I$ and $\|S\|\le A_0$, the same proof gives the operator Gram loss

$$
0\preceq S^*(I-\Phi_N^2)S
\preceq a^2(6E+8NA_0^2)I,
$$

and the squared commutator bound $a^2(E+NA_0^2)$. Thus every cross column is retained; no parameter-dimension factor occurs.

The simultaneous support conclusion concerns $\Phi_N\eta$ before compact projection. The vector $C_a\Phi_N\eta$ may regain mass on the inner bad region. The original-current estimate (24)--(25) instead concerns $C_a\eta$ and its own scalar gate. These two operations are not identified.

## What the logarithmic width accomplishes

A fixed-width cutoff of $g_n/(t\Gamma_n)$ has a derivative cost involving $n/g_n$. On its transition, the tail estimate alone loses a factor comparable to $t^{-1}$, against a probability gain $t^{\beta_n}$ with $\beta_n<1$. That estimate does not supply a small uniform form debit by shrinking $t$.

The logarithmic width in (13) divides the gap derivative by $K\sigma^2$. After the radius factor in the Ward primitive and weighted Cauchy, precisely the Hardy weight $(\sigma g_n)^{-1}$ remains. Its radial derivative is supported in the outer bad region and is paid by (17). The explicit cost is the much smaller inner threshold in (2). No optimality of this width or threshold is claimed.

At every fixed rank, the same construction with $a\downarrow0$ also proves charge-graph approximation away from the reducible locus. The gate tends pointwise to one wherever $g_n>0$, while (22) makes its charge commutator tend to zero. The reducible locus is Lebesgue-null, as also follows from finiteness of the scalar Hardy inequality on compact smooth tests. Dominated convergence applied to $u$ and $Q_\alpha u$ then gives $\chi^{(a)}u\to u$ in every physical charge graph. This statement follows from the proved bounds and does not require a positive spectral gap.

## Remaining boundary

The original leading good-inertia current has not been shown to vanish or to have a useful sign. The result supplies a controlled Ward flux for its added logarithmic gate and a source-preserving scalar operation with joint inner-good support. It does not automatically transfer the original $q/3$ pairing to that modified product coefficient.

The global Ward form is controlled, while an unbounded dilation primitive still requires its own domain or weighted-source justification. The gates are locally Lipschitz and use the first physical form only; no second-derivative estimate of the inertia mask is asserted.

All conclusions about a stopped massive-window source remain conditional on the original exact-witness reduction. They neither construct a positive point atom nor exclude the surviving good-inertia dynamics.
