# Weighted full inertia and the actual global curvature current

- **Goal:** Continue the exact finite-mass positive point-spectrum question for the prescribed canonical relative SU(N) BFSS operator in the read-only [problem](../../problem.md).
- **Route:** Strengthen the global inertia observer to radius-weighted inverse moments, insert it into the complete actual hard current, and derive an intrinsic matrix-relation exclusion directly from configuration volume.
- **Status:** Completed research batch, 2026-10-27; the original existence question remains unresolved.
- **Conclusion:** A global weighted form bound now removes an undamped bad-inertia part of the actual large-child current without a radial-moment premise; a separate Fourier theorem excludes the whole near-central matrix-radius relation class in the bounded core.

## Baseline and normalization

The source unit is unchanged at commit `104716666422a5bb310d009b335baf713fea58a5` of `TheorySwampland/bfss-matrix-model`, latest own-unit report batch 100. The immediate published continuation is [global inertia and compact response](../20261027-global-inertia-response/ATTEMPT.md), commit `4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e`. Its original-operator normalization, normal-coordinate observer and exact-response theorem are retained.

Write

$$
d=N^2-1,\quad h=d^{-1},\quad D=9d,\quad
s_N=\sqrt d\,N^{-1/6},\qquad \rho(y)=\max\{1,|y|\}.
$$

Under the actual unitary dilation,

$$
L_N=\frac{2}{dN^{1/3}}\mathcal D_Nh_N\mathcal D_N^{-1}
=-h^2\Delta+2U+2\Phi\ge0,
\quad U\ge0,\quad\|\Phi(y)\|\le4\sqrt2|y|.
$$

The full normalized inertia gap is

$$
g_N(y)=\inf_{\substack{A=A^*,\ \operatorname{Tr}A=0\\\|A\|_{\mathrm{HS}}=1}}
N\sum_{i=1}^9\|[A,y_i]\|_{\mathrm{HS}}^2.
$$

This infimum includes every traceless color direction and every commutant zero direction. All spin sectors, both parities and the original self-adjoint realization remain present.

## 1. A stronger cut and weighted inverse inertia

The [weighted-inertia proof](work/weighted-inertia.md) first establishes the radius-free pointwise estimate

$$
\boxed{f_{\mathrm{all}}(y)^2\le\frac N4g_N(y),}
$$

where $f_{\mathrm{all}}$ is the normalized distance to every nontrivial gauge-saturated block profile. The proof diagonalizes a minimizing color matrix, uses all of its adjacent eigenvalue cuts, and proves the needed weighted path inequality explicitly. No matrix cap enters.

Set

$$
\Gamma_N^{\mathrm w}(y)=2^{-14}N^{-9/4}\rho(y)^{-3},
\qquad \beta_N=\frac{8(N-1)}{9N-8},
$$
$$
\delta_N^{\mathrm w}=2^{-20N}+
\frac{2\pi^2}{(\log2)^2d^2}.
$$

For every original physical form vector, every $N\ge3$, and $0<t\le1$,

$$
\boxed{
\|\rho\,\mathbf1_{\{g_N<t\Gamma_N^{\mathrm w}\}}u\|^2
\le t^{\beta_N}\bigl(8q_{L_N}[u]+
\delta_N^{\mathrm w}\|u\|^2\bigr).
}
$$

The left side contains a quadratic radius weight, even when $\rho u$ itself need not be square-integrable. A logarithmic cosine/sine annular partition pays the original form energy once. The auxiliary spectral threshold $R^2t^{-\beta_N}$ makes the normal-coordinate observation and the high-energy remainder have the same power of $t$.

Layer cake gives, for every $0<p<\beta_N$,

$$
\int\rho^2\left[\left(\frac{\Gamma_N^{\mathrm w}}{g_N}\right)^p-1\right]_+|u|^2
\le\frac{p}{\beta_N-p}
\bigl(8q_{L_N}[u]+\delta_N^{\mathrm w}\|u\|^2\bigr).
$$

Since $16/19\le\beta_N<8/9$, the half-power is admissible at every stated rank, with coefficient at most $19/13$. The singular multiplier is defined by monotone truncation, so no artificial positive inertia cutoff is hidden in this assertion.

The same proof also gives the stronger unweighted scale

$$
\Gamma_N^0=2^{-10}N^{-9/4}\rho^{-3/2},\qquad
\delta_N^0=2^{-20N}+\frac{\pi^2}{7d^2},
$$

with right side $t^{\beta_N}(4q_{L_N}[u]+\delta_N^0\|u\|^2)$. The unweighted inverse fractional moments are infinitesimally form-bounded, with explicit truncation costs. The first inverse moment $p=1$ is not proved.

The preceding batch controlled the unweighted set at threshold $2^{-26}N^{-7/2}\rho^{-5}$. The new weighted threshold is larger by $2^{12}N^{5/4}\rho^2$, and additionally controls the radius factor needed by curvature. This is an actual strengthening of the earlier all-radius restriction.

## 2. The undamped original hard current

The [global-current proof](work/global-current.md) applies the weighted theorem to the exact curvature multiplier. For a child of rank $n$, put

$$
Z_n=\mathbf1_{\{g_n<\Gamma_n^{\mathrm w}\}}
\left(\frac{\Gamma_n^{\mathrm w}}{g_n}\right)^{1/2}.
$$

The source identity $M_{n,\alpha}^2=V_{\mathrm{bos},n}I$, the elementary bound $V_{\mathrm{bos},n}\le|X|^4$, and the exact dilation give

$$
\boxed{
Z_n|M_{n,\alpha}|
\preceq \frac{512}{13}n^{-2/3}H_n+Cn^{-7/3}I
}
$$

on the original physical form domain. There is no radial damping in this curvature bound. Its positive majorant makes the bad-current pairing absolutely integrable, including its singular amplification.

For the actual noncommuting hard coefficient, retain the complete source

$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,
\qquad q^2\in[A/(2N),B/(2N)],
\qquad \|e_\alpha\|\le r_N.
$$

The existing source floor, soft widths $\tau_a=N^{-3}$, and actual hard-energy budget imply

$$
\boxed{
\frac{|\mathcal J_{\mathrm{bad},\,n\ge m}|}{q}
\le C_{A,B}\left[
N^{-1/2}m^{-2/3}+N^{3/2}m^{-10/3}\right].
}
$$

This holds for every prior scalar curvature weight in $[0,1]$, all spectator spaces, and even with amplification by $Z_n$. Any $m\gg N^{9/20}$ suffices. In particular,

$$
m_N=\max\{3,\lceil\sqrt N\rceil\}
\quad\Longrightarrow\quad
|\mathcal J_{\mathrm{bad}}|/q=O_{A,B}(N^{-1/6}).
$$

Using the bounded indicator part of $Z_n$, the original leading current can therefore be restricted to

$$
g_n(y)\ge2^{-14}n^{-9/4}\rho_n(y)^{-3}
\quad\text{for every selected }n\ge m_N,
$$

while its pairing remains $q/3+o(q)$. All radii are included. The remaining component is defined through the inherited cutoff/form limit minus the absolutely convergent bad component; no full unweighted curvature moment is assumed.

The same proof supplies weighted singular Gram bounds for the actual compact soft projection and arbitrary original form-source maps. It controls the first mechanical-connection magnitude at an explicit radial weight, but does not give its square or a derivative bound for the inertia mask.

## 3. An intrinsic matrix-radius relation

The [matrix-radius proof](work/matrix-radius-relation.md) treats all nine arbitrary traceless Hermitian matrices. Define

$$
Q_N(y)=N\sum_i y_i^2-|y|^2I,
\qquad F_N(y)=\|Q_N(y)\|_{2,N},
\quad\|B\|_{2,N}^2=N^{-1}\operatorname{Tr}(B^*B).
$$

For the entire relation class

$$
\mathcal C_N(R,\delta)=
\{|y|\le R,\ F_N(y)\le\delta R^2\},
$$

the new finite-rank volume theorem is

$$
\boxed{
\frac{|\mathcal C_N(R,\delta)|}{|B_{9d}(R)|}
\le\min\left\{1,\frac{24N^2}{\delta}(37\delta)^{N^2}\right\},
\qquad N\ge36.
}
$$

The proof computes the characteristic function of a sum of nine traceless Gaussian matrix squares. A sharp scalar logarithmic inequality, a paid tracefree compression, and the exact Hermitian Weyl measure give a uniform small-ball estimate about any Hermitian target. Matching the Gaussian variance to the native ball costs only $O(N)$. This Gaussian is solely a volume-computation device; no physical state is approximated by it.

At the explicit fixed tolerance $\delta_0=2^{-26}$, the volume rate exceeds $14$ for every $N\ge400$. Therefore

$$
\boxed{
\|\mathbf1_{\mathcal C_N(2,\delta_0)}\Pi_{[0,1]}(L_N)\|^2
\le4e^{-9d/8}.
}
$$

There are exact central-radius tuples with full spatial rank nine and scalar commutant at arbitrarily large ranks. The exact relation also has a regular $8d$-dimensional stratum. The excluded class is specified intrinsically; it does not impose a generator count, polynomial word length or a chosen block decomposition.

An invariant scalar cutoff deletes an inner portion of this relation neighborhood while preserving any bounded original $o(h)$ form source. Its explicit derivative cost is $O_{\delta_0}(N^{-3})=o(h)$. The volume and observation onset $N\ge400$ and this asymptotic source statement are distinct.

The exact compact-response theorem transfers this estimate to the actual noncommuting hard current. With the original complete source and

$$
m_N=\max\{400,\lceil2\sqrt{\log N}\rceil\},
$$

the entire relation-class curvature current and its inner smooth Ward flux have relative bound

$$
O_{A,B,\delta_0}\!\left(N^{-3}(1+\log N)^{1/3}\right)
+O_{A,B,\delta_0}(N^{-10/3}).
$$

This logarithmic child threshold concerns the bounded intrinsic-relation class. The preceding $\sqrt N$ threshold concerns the separate all-radius bad-inertia restriction. Their radial domains and thresholds are kept distinct when combining the scalar current masks.

## Validation and remaining target

The [source and review record](source.md) distinguishes every inherited interface from new derivations. Run from this attempt:

```sh
uv run --no-project check/weighted_inertia_certificate.py > output/weighted-inertia-certificate.json
uv run --no-project check/matrix_radius_certificate.py --output output/matrix-radius-certificate.json
```

Both certificates passed: 25 exact algebra checks for weighted inertia/current and 29 exact scalar/finite-onset checks for the matrix-radius theorem. The recorded outputs are [weighted-inertia-certificate.json](output/weighted-inertia-certificate.json) and [matrix-radius-certificate.json](output/matrix-radius-certificate.json). The all-rank assertions use polynomial identities, monotonicity and explicit rational inequalities; no finite sample of ranks is substituted for them. These checks certify algebra, constants and powers, not numerical eigenvalues or complete formal proofs.

The original finite-mass positive point-spectrum problem remains **unresolved**. The actual leading current is now restricted by a full-color inertia condition at every radius for sufficiently large children. Smaller children and the surviving good-inertia current remain. The bounded core is also restricted away from the new matrix-radius relation class, whose complement is still large. The inverse-inertia exponent stops below one, and no Ward estimate for a differentiated global inertia mask has been proved. These are the remaining dynamical and regularity gaps.
