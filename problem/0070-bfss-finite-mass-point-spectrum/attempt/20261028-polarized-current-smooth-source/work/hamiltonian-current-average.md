# A bounded Hamiltonian Ward primitive on the polarized mass annulus

## Result

On the complete positive joint-polarization annulus of the companion [range theorem](polarized-band-range.md), the actual hard-current normal form has a **bounded Hamiltonian primitive**. Consequently its current admits a quantitative average under the original canonical Hamiltonian evolution. No charge-flow average is substituted for physical time in this statement.

The new step is the passage from the existing bounded charge primitive to a bounded Hamiltonian primitive on a positive annulus. Fixed bounded-rank current removal was already known in the pinned source and is not claimed as a new qualitative exclusion result.

All operators retain the canonical physical factors, all free centers, and all forest pattern and label measures. The joint projection does not retain the spatial support of a separate geometric gate.

## 1. The actual hard normal form

For a selected set $I$ of nontrivial children, the preceding [hard-current theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/a8280b26460ecfacf949439fa66c53cbcd6ff647/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-compatible-range-transverse-current/work/hard-current-dynamics.md) gives, with the actual ordinary compact projections $C_a=I-P_a$,

$$
\mathcal M_{I,\alpha}^{\rm hard}
=i[T_\alpha,\mathcal D_{I,\alpha}]
+\mathcal R_{I,\alpha}-\frac13\mathcal L_{I,\alpha}.
\tag{1}
$$

The $\mathcal D_{I,\alpha}$ are bounded even operators, and

$$
D_*=\max_\alpha\|\mathcal D_{I,\alpha}\|.
$$

They include the actual soft correction with its positive sign. The odd $\mathcal L_{I,\alpha}$ retain the compact-projection Hamiltonian error; their graded square is bounded by

$$
\|\mathcal L_{I,\alpha}u\|
\le C\|\mathsf b_\tau^{1/2}u\|,
\qquad
\mathsf b_\tau|_\pi=\sum_{a\in I\cap\pi}
\frac{\tau_a}{(R_{n_a}^{\rm ext})^2}.
\tag{2}
$$

There is no assumption that $C_a$ commutes with $H_a$ or with a later energy projection.

On $\Pi_e=\mathbf1_{[0,e]}(H)$, the remainder obeys, for children of rank at most a fixed $m$,

$$
\|\Pi_e\mathcal R_{I,\alpha}\Pi_e u\|
\le\vartheta_{\le m}(e)\|H_I^{1/2}\Pi_eu\|,
\qquad
H_I=\sum_{a\in I}H_{n_a},
\quad
\vartheta_{\le m}(e)\longrightarrow0.
\tag{3}
$$

This bound is obtained by compressing on the individual child factors, squaring the genuinely graded sum, and only then applying $\Pi_e$. It is not based on anticommutation of already total-energy-compressed summands.

For a fixed $m$, $D_*\le d_mp_*$, where $p_*$ is the largest selected-child count and $d_m$ is finite, uniformly in the selected compact-soft width at the fixed intrinsic child radii. No useful growth bound for $d_m$ or $\vartheta_{\le m}$ as $m\to\infty$ is imported.

## 2. Compression to the complete common-polarization annulus

Let $0<a<b<\infty$ and set

$$
E=\mathbf1_{[a,b]}(H)\mathscr P,\qquad
\mathcal C_J=\operatorname{Ran}E.
\tag{4}
$$

The joint projection $\mathscr P$ is the one in the range theorem. It commutes with $H$, each $H_a$, and the pattern multiplier $\mathsf b_\tau$. For the child energies, this follows because each $H_a$ commutes strongly with every original canonical total charge and its spectral calculus. No such commutation is required of the hard projection $C_a$.

On $\mathcal C_J$ define the bounded self-adjoint current

$$
\mathcal O_{I,J}
=\frac1{16}\sum_{\alpha=1}^{16}
E\mathcal M_{I,\alpha}^{\rm hard}\mathsf R_\alpha E.
\tag{5}
$$

The signed form definition and the fixed-parent-rank graph envelope give its bounded compression. The notation is not a claim about the raw curvature multiplication domain. The left curvature commutes with the right action, so each compressed summand is self-adjoint.

Let

$$
S=\sqrt H|_{\mathcal C_J},\qquad
\overline D=\frac1{16}\sum_\alpha E\mathcal D_{I,\alpha}E,
$$
$$
\overline R=\frac1{16}\sum_\alpha
E\mathcal R_{I,\alpha}\mathsf R_\alpha E,\qquad
\overline L=\frac1{16}\sum_\alpha
E\mathcal L_{I,\alpha}\mathsf R_\alpha E.
\tag{6}
$$

Since $\mathcal D_{I,\alpha}$ is a left-acting operator,

$$
i[T_\alpha,\mathcal D_{I,\alpha}]\mathsf R_\alpha
=i[T_\alpha\mathsf R_\alpha,\mathcal D_{I,\alpha}].
$$

The projection $E$ commutes with $\mathcal A_\alpha=T_\alpha\mathsf R_\alpha$, and every $\mathcal A_\alpha$ restricted to its range equals $S$. Compressing (1) therefore proves

$$
\boxed{
\mathcal O_{I,J}=i[S,\overline D]+\overline R-\frac13\overline L,
\qquad
\|\overline D\|\le D_*.
}
\tag{7}
$$

No commutation of $E$ with an individual $\mathsf R_\alpha$ was used. In particular, (7) is not valid by silently moving that right action through the joint projection.

The remainder estimates survive this compression:

$$
\|\overline R u\|
\le\vartheta_{\le m}(b)\|H_I^{1/2}u\|,
\qquad
\|\overline L u\|\le C\|\mathsf b_\tau^{1/2}u\|,
\qquad u\in\mathcal C_J.
\tag{8}
$$

Indeed $E$ is contractive, right Clifford multiplication preserves $H_I$ and $\mathsf b_\tau$, and the normalized sum of sixteen uniform estimates costs no extra sixteen.

## 3. Solving the bounded Sylvester equation

Since $\sqrt aI\le S\le\sqrt bI$ on $\mathcal C_J$, the integral

$$
\boxed{
\mathcal K_{I,J}
=\int_0^\infty e^{-sS}\overline D e^{-sS}\,ds
}
\tag{9}
$$

converges in operator norm. It is bounded and self-adjoint, and

$$
\boxed{
\|\mathcal K_{I,J}\|\le\frac{D_*}{2\sqrt a},
\qquad
S\mathcal K_{I,J}+\mathcal K_{I,J}S=\overline D.
}
\tag{10}
$$

The second identity is the integrated derivative of the two semigroups. All factors are bounded on the annulus; no assertion about preservation of an unbounded coordinate domain is involved.

Multiplying the Sylvester identity on the left and right by $S$ gives

$$
[S^2,\mathcal K_{I,J}]
=S(S\mathcal K_{I,J}+\mathcal K_{I,J}S)
-(S\mathcal K_{I,J}+\mathcal K_{I,J}S)S
=[S,\overline D].
$$

Since $S^2=H|_{\mathcal C_J}$, (7) becomes the exact bounded identity

$$
\boxed{
\mathcal O_{I,J}
=i[H|_{\mathcal C_J},\mathcal K_{I,J}]
+\overline R-\frac13\overline L.
}
\tag{11}
$$

This is the promised Hamiltonian Ward primitive. The lower positive annular endpoint is essential to the bound (10). No uniform bounded inverse at the zero-energy threshold is claimed.

## 4. The physical Hamiltonian-time average

For $\mathcal T>0$, let

$$
\mathfrak M_{\mathcal T}(\mathcal O)
=\frac1{\mathcal T}\int_0^{\mathcal T}
e^{itH}\mathcal O e^{-itH}\,dt
\quad\text{on }\mathcal C_J.
\tag{12}
$$

This is the original canonical Hamiltonian evolution restricted to its reducing subspace. The integral is norm-continuous because $H$ is bounded on the annulus. Integrating (11) gives the endpoint identity for the commutator. Equations (8) remain valid at every time because the evolution preserves the selected child energies and $\mathsf b_\tau$. Hence

$$
\boxed{
\|\mathfrak M_{\mathcal T}(\mathcal O_{I,J})u\|
\le
\vartheta_{\le m}(b)\|H_I^{1/2}u\|
+\frac{D_*}{\sqrt a\,\mathcal T}\|u\|
+\frac C3\|\mathsf b_\tau^{1/2}u\|.
}
\tag{13}
$$

For the mass-scaled evolution $e^{it(2NH)}$, the corresponding average
$\mathfrak M_{\mathcal T}^{(2N)}$ obeys

$$
\boxed{
\|\mathfrak M_{\mathcal T}^{(2N)}(\mathcal O_{I,J})u\|
\le
\vartheta_{\le m}(b)\|H_I^{1/2}u\|
+\frac{D_*}{2N\sqrt a\,\mathcal T}\|u\|
+\frac C3\|\mathsf b_\tau^{1/2}u\|.
}
\tag{14}
$$

The factor $2N$ belongs to the time generator. It is not inserted into the energy remainder.

Take the actual annulus

$$
a=A/(8N),\qquad b=2B/N,\qquad
\tau_a=N^{-3},\qquad p_*\le N/2,
\quad R_{n_a}^{\rm ext}\ge1.
$$

Then $D_*\le d_mN/2$ and $\|\mathsf b_\tau\|^{1/2}\le N^{-1}/\sqrt2$. Therefore

$$
\boxed{
\|\mathfrak M_{\mathcal T}^{(2N)}(\mathcal O_{I,J_N})\|
\le C_{A,B}\left[
\vartheta_{\le m}(2B/N)N^{-1/2}
+d_m\frac{\sqrt N}{\mathcal T}
+N^{-1}
\right].
}
\tag{15}
$$

For fixed $m$, any $\mathcal T_N/N\to\infty$ makes the right side $o(N^{-1/2})$. In particular the symbolic schedule $\mathcal T_N=N^{3/2}$ yields a boundary term $O_m(N^{-1})$. This is an operator statement on the entire polarized annular column space, without an original point-state or source assumption on its vectors.

## 5. An all-rank calibrated-energy version

The mechanism does not require a fixed rank cutoff if the actual calibration weights are retained. The original remainder form satisfies, for each $\delta>0$,

$$
|R_{n,\alpha}[u,v]|
\le(\delta\|u\|+c_n(\delta)\|H_n^{1/2}u\|)
\|H_n^{1/2}v\|,
\tag{16}
$$

and its adjoint orientation. On the individual child window $[0,b]$, this gives

$$
(P_n(b)R_{n,\alpha}P_n(b))^2
\le(\delta+c_n(\delta)\sqrt b)^2 H_n.
$$

Square the graded sum before total compression and use the triangle inequality in the direct sum of child-energy spaces. With

$$
W_{\delta,I}=\sum_{a\in I}c_{n_a}(\delta)^2H_{n_a},
$$

the replacement for (8) is

$$
\|\overline R u\|
\le\delta\|H_I^{1/2}u\|
+\sqrt b\,\|W_{\delta,I}^{1/2}u\|.
\tag{17}
$$

All these child-energy operators commute with $E$ and with the Hamiltonian evolution. Thus the **same** genuine time average satisfies

$$
\boxed{
\|\mathfrak M_{\mathcal T}^{(2N)}(\mathcal O_{I,J})u\|
\le
\delta\|H_I^{1/2}u\|
+\sqrt b\,\|W_{\delta,I}^{1/2}u\|
+\frac{D_*}{2N\sqrt a\,\mathcal T}\|u\|
+\frac C3\|\mathsf b_\tau^{1/2}u\|.
}
\tag{18}
$$

There is no identity/count debit in $W_{\delta,I}$. A child in its exact zero-energy space contributes zero, regardless of the size of $c_n(\delta)$ or the number of such children. The companion [calibrated-energy theorem](energy-only-rank-current.md) derives the resulting necessary energy-tail observation for an actual massive-window witness. The weights remain intrinsic fixed-rank constants; (18) does not bound their growth.

## 6. Relation to an actual near-stationary source

The range theorem constructs $\xi=E\eta$ from the actual sixteen-charge source with

$$
\|\xi\|=1-o(1),\qquad
T_\alpha\xi=\sqrt H\,\xi\Gamma_\alpha,\qquad
\|(H-q^2)\xi\|\le(2q_++q)r_\eta.
\tag{19}
$$

It pays the entire hard-current transfer from $\eta$ to $\xi$ using the existing signed form envelope. Thus the input needed for (11)--(18) can be reached without a position moment and without changing the physical eigenstate premise.

For a unit column $\widehat\xi=\xi/\|\xi\|$, the commutator part of (11) is also bounded directly by

$$
|\langle\widehat\xi,
i[H,\mathcal K_{I,J}]\widehat\xi\rangle|
\le\frac{D_*}{\sqrt a}
\|(H-q^2)\widehat\xi\|.
\tag{20}
$$

For the mass annulus, this has the same order $C_{A,B}D_*r_\eta$ as the original bounded-charge Ward estimate. This agreement checks the conversion of the time generator; no new unbounded-primitive pairing is hidden in (20).

The source can therefore be studied by true Hamiltonian dynamics on its polarized range. The estimate still has the selected-rank or calibrated-energy remainder. It does not control the entire growing-rank complementary current, prove a limiting rank-uniform modulus, or turn the nearly stationary canonical column into an exact eigenvector. The original positive point-spectrum problem remains open.

