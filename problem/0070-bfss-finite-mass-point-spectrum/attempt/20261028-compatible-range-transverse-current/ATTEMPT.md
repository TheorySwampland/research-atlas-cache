# Compatible physical ranges, transverse current control, and a smaller spectral regularizer

**Goal.** Continue problem 0070: determine whether exact positive square-integrable eigenstates of the original relative SU(N) BFSS operator can have a finite strictly positive accumulation value of $2N\varepsilon_N$ along increasing ranks.

**Route.** Promote the original natural-window forest to an isometric map on the whole physical band; derive a transverse Hardy bound for the original quartic potential at every child rank; close the critical pair endpoint; sharpen the existing fixed-rank curvature column and retain the actual noncommuting hard projection in a bounded Ward normal form.

**Status.** Six linked statements are proved at their stated scope, with independent review of the principal arguments and explicit inherited analytic inputs. The original finite-mass positive point-spectrum question remains open.

**One-sentence conclusion.** The whole physical mass band now has an exact compatible graph range and a uniform-in-time bound on its low-potential current; the fixed-rank curvature regularizer improves from $e^2$ to $e^3\log(2/e)$, while the growing-rank current and weighted canonical source interfaces remain unresolved.

## 1. An isometry for the entire original physical mass band

The [compatible graph-range theorem](work/compatible-graph-range.md) uses the all-form forest theorem, rather than extrapolating an operator estimate from one putative eigenstate. Let

$$
\mathcal E_N=\operatorname{Ran}\mathbf1_{[A/(2N),B/(2N)]}(H_N),
\qquad K=H_N|_{\mathcal E_N},
\qquad Q_\alpha^{\rm b}=Q_{N,\alpha}|_{\mathcal E_N},
$$

where $0<A<B$ are fixed. Retain the preceding natural-window calibration

$$
G_N=1+2\sqrt N\max_{2\le n\le N}C_n+\mathfrak S_N+\mathfrak D_N,
\quad C_*(N)\ge G_NN^2,\quad R=C_*(N)N^{227/14},
$$
$$
\Lambda=2B/N,\qquad \zeta=G_N^{-1}N^{-6}.
$$

The constants $C_n,\mathfrak S_N,\mathfrak D_N$ are fixed before the external floor; no upper rank-growth bound for $G_N$ is assumed. With the original forest $F$, canonical total Hamiltonian $H$, and previously proved smooth graph-gate product $\Phi$, put

$$
Z=\Phi\mathbf1_{[0,\Lambda]}(H)F|_{\mathcal E_N},
\qquad
\mathcal U=Z(Z^*Z)^{-1/2},\qquad
\mathcal P=\mathcal U\mathcal U^*.
$$

For all sufficiently large $N$, $\mathcal U$ is an exact isometry. Its range lies in $D(H)$ and has simultaneous good-inertia support. $\mathcal P$ is the exact orthogonal projection onto that transformed physical range. The Gram inverse is taken only on the original input band; the ambient forest Gram is not inverted.

The quantitative conclusions are

$$
\max_\alpha\|T_\alpha\mathcal U-\mathcal UQ_\alpha^{\rm b}\|
+\max_\alpha\|[T_\alpha,\mathcal P]\|
=O_B(G_N^{-1}N^{-5}),
$$
$$
\|H\mathcal U-\mathcal UK\|+\|[H,\mathcal P]\|
=O_B(G_N^{-1}N^{-11/2}).
$$

In particular,

$$
\|e^{-it(2NH)}\mathcal U-\mathcal Ue^{-it(2NK)}\|
\le C_B|t|G_N^{-1}N^{-9/2}.
$$

This is valid on the whole physical band, which may have continuous spectrum. No exact positive eigenstate is needed for this theorem. If such a witness exists, its previous leading hard current also survives the polar normalization, with an additional relative error $o(N^{-4})$.

The pinned source already contains polar normalization for stopped fiberwise bands. The new contribution is the complete physical-root band, the canonical Hamiltonian graph, the joint gate support, and the quantitative comparison of dynamics. The proof preserves this distinction.

## 2. A reciprocal quartic-potential bound at every nontrivial rank

In native variables, let

$$
d=n^2-1,\quad h=d^{-1},\quad r=|y|,\quad \sigma=\sqrt{1+r^2},
$$
$$
L_n=-h^2\Delta+2U_n+2\Phi_n,\qquad
U_n=\frac d{2n}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
$$
$$
\mathcal H_n[u]=q_{L_n}[u]+B_n\|u\|^2,
\qquad B_n=8\sqrt2+h^2/2<13.
$$

The [transverse-current theorem](work/transverse-commutator-current.md) proves on the original physical form domain, for every $n\ge2$,

$$
\boxed{\int\frac{r^2}{\sigma U_n}|u|^2\le d\,\mathcal H_n[u].}
$$

The proof freezes one matrix and uses the off-block entries of all eight partners as the Hardy normal space. The spectral cut maximizes

$$
j(n-j)(\lambda_{j+1}-\lambda_j).
$$

Its exact variance cost is

$$
S_n=\frac2n\sum_{j=1}^{n-1}\frac1{j^2}
-\frac2{n^2}\sum_{j=1}^{n-1}\frac1j
<\frac{10}{3n}.
$$

This simultaneously pays the spectral gap and the transverse dimension. No spectral projection is differentiated. At rank two the joint normal dimension is already large enough for ordinary Hardy; the quartic theorem needs no logarithmic correction there.

Using the exact physical identity $M_{n,\alpha}^2=V_{{\rm bos},n}I$ gives an all-radius region

$$
\mathcal Q_n(\epsilon)=
\left\{U_n\le
\epsilon^{4/3}n^{5/9}d^{-1}r^{4/3}\sigma^{-2/3}\right\}
$$

with the absolute current bound

$$
\int_{\mathcal Q_n(\epsilon)}
|\langle u\Gamma_\alpha,wM_{n,\alpha}u\rangle|
\le\epsilon^2n\,\mathcal H_n[u],
\qquad 0\le w\le1.
$$

For the actual original hard columns, the unchanged energy debit yields

$$
\frac{J_{\rm bad}}q
\le C_{A,B}\epsilon_N^2
\left(N^{3/2}+N^{-1/2}+N^{-3/2}\right).
$$

Thus $\epsilon_N=N^{-1}$ gives relative $O(N^{-1/2})$ control, simultaneously for all $n_a\ge2$ and all radii. This is an absolute bound on the indicated portion of the current. It introduces no position-moment assumption and applies no new sharp cutoff to the source.

The region is invariant under color conjugation and spatial rotations. The result has different geometry from the preceding entropy-based commuting-pair tubes; it is not a claim that every older rotation-saturated pair family has acquired the same all-rank estimate.

## 3. Pair observations, including the critical rank-two endpoint

The same transverse mechanism gives, for a coordinate-pair graph $\mathcal E$ of maximum degree $\Delta$ and $n\ge3$,

$$
D_{ij}=\frac{\|[y_i,y_j]\|_{\rm HS}}
{(\|y_i\|_{\rm HS}^2+\|y_j\|_{\rm HS}^2)^{1/2}},
\qquad
a_n=S_n\left(\frac{n-1}{n-2}\right)^2,
$$
$$
\sum_{\{i,j\}\in\mathcal E}
\int\frac{|u|^2}{\sigma D_{ij}^2}
\le\Delta a_nd^2\,\mathcal H_n[u].
$$

This yields a weighted all-radius observation and a genuine Dirichlet lower bound for the corresponding thin pair region. The degree $\Delta$, rather than the edge count times an extra kinetic factor, is the correct gradient cost.

The [critical-pair theorem](work/critical-pair-observation.md) supplies the missing single-pair rank-two endpoint. Set

$$
F_{ij}=D_{ij}\log(4\sigma/D_{ij}),
$$

continuously equal to zero when $D_{ij}=0$. At $n=2$,

$$
\sum_{\{i,j\}\in\mathcal E}
\int\frac{|u|^2}{\sigma F_{ij}^2}
\le16\Delta d^2\,\mathcal H_2[u].
$$

It follows that the region $\min_{\mathcal E}F_{ij}\le\delta\sigma^{-3/2}$ has radius-squared weighted mass at most $16\Delta d^2\delta^2\mathcal H_2[u]$. The proof is a two-dimensional logarithmic Hardy estimate with an auxiliary cutoff; the original vector has no imposed Dirichlet boundary condition.

Both pair theorems refer to a fixed spatial frame. Rotation averaging is allowed by positivity and invariance; an uncountable union over rotations is a different operation and is not covered. The critical theorem is a geometric reciprocal-moment result, not a claim of first removing fixed rank-two currents: stronger fixed-rank dynamical removal already exists in the pinned source.

## 4. A uniform-in-time consequence on the whole input band

The [whole-band current observation](work/whole-band-current-observation.md) combines the isometry with the positive form bound from Section 2.

Let $\mathcal B_{\epsilon,\alpha}$ denote the signed curvature restricted to the indicated low-potential regions and evaluated on the actual hard columns, with all forest patterns and spectator factors retained. Its positive absolute-current majorant satisfies

$$
\mathfrak b_\epsilon[v]
\le\epsilon^2\left[
\frac83q_H[v]+\frac{32}3 b_N\|v\|^2+13N\|v\|^2
\right],
\qquad b_N=O(N^{-2}).
$$

For $V_t=e^{-itH}\mathcal U$, the norm and the total energy are preserved. Therefore, at $\epsilon_N=N^{-1}$,

$$
\boxed{\sup_{t\in\mathbb R}
\|V_t^*\mathcal B_{\epsilon_N,\alpha}V_t\|
\le C_BN^{-1}.}
$$

The compression is defined as a bounded form on the entire original band. The assertion includes arbitrary normalized Clifford columns, without a column-count factor.

This all-time statement uses energy conservation and a positive form majorant. It does not transfer an unbounded current through the small $L^2$ Duhamel error. The original leading current on the complementary region is not bounded by this estimate.

## 5. A smaller whole-kernel curvature regularizer at fixed rank

The [curvature-column theorem](work/cubic-logarithmic-curvature-column.md) starts from the actual bounded-current normal form already proved in the pinned source. For each fixed $n$ and every charge label, let $P_n(e)=\mathbf1_{[0,e]}(H_n)$. Then

$$
\boxed{
\|P_n(e)M_{n,\alpha}P_n(e)
(H_n+e^3\log(2/e))^{-1/2}P_n(e)\|
\le\widetilde\eta_n(e)\longrightarrow0.
}
$$

The complete zero eigenspace is included. Writing $P_{0,n}=\mathbf1_{\{0\}}(H_n)$ and $f=|X|^2/2$, its intrinsic modulus

$$
\kappa_n(e)=\|\mathbf1_{(0,e]}(H_n)fP_{0,n}\|\longrightarrow0
$$

gives the strict ground-input column

$$
\|P_n(e)M_{n,\alpha}P_{0,n}\|
\le \frac13e^{3/2}\kappa_n(e).
$$

The convergence uses bounded finite rank of $fP_{0,n}$ and the full zero-kernel Ward identity; it does not assume a chosen unique zero state. At rank two, the existing stronger pure-positive-input column permits the intrinsic regularizer

$$
\rho_2(e)=e^3(e+\kappa_2(e))=o(e^3).
$$

For a fixed child-rank cutoff $m$, the graded product square has count term $p e^3\log(2/e)$ in place of $p e^2$. At $e\asymp N^{-1}$ and $p\le N/2$, this improves its absolute order from $O(N^{-1})$ to $O(N^{-2}\log N)=o(N^{-1})$.

Individual child compressions are made before the graded square and the total-energy compression. The proof does not assume that a total-energy projection preserves the individual anticommutators.

The previous $e^2$ result already suffices for qualitative removal of all fixed bounded-rank children and permits a sufficiently slowly increasing cutoff by a diagonal choice. This batch improves the quantitative regularizer. It supplies no quantitative rate adequate for controlling all remaining growing-rank children. At the exact cubic endpoint, the current method still needs strict smallness of the reduced odd-primitive modulus
$e^{-1/2}\|P_+(e)J_{n,\alpha}P_+(e)\|$; the complete zero kernel is no longer the unpaid part.

## 6. The actual hard current and sixteen commuting charge flows

The [hard-current theorem](work/hard-current-dynamics.md) combines the original bounded normal form with the exact compact-soft identity. For the original ordinary hard projection $C=1-P$,

$$
CMC=i[Q,D^{\rm hard}]+R-\frac13L^{\rm soft},
\qquad
D^{\rm hard}=D+\frac13\{Q,J^{\rm soft}\}.
$$

The even primitive is bounded. The sign of its added term is positive, and the soft remainder has a negative sign. No commutation of the ordinary compact projection with its Hamiltonian is assumed.

For selected children of rank at most a fixed $m$, the low-window remainder square is controlled by energy alone; it has no identity/count term. On an actual low-window source, the bounded primitive can consequently be paired with the first-order residual without a radius moment.

There is also a source-free operator statement on the whole canonical low-energy space. With normalized right Clifford actions $\mathsf R_\alpha$, the sixteen self-adjoint generators

$$
\mathcal A_\alpha=T_\alpha\mathsf R_\alpha
$$

strongly commute: the two Clifford signs cancel. Their simultaneous cube Cesàro average of the actual hard-current observable satisfies

$$
\|\mathfrak C_{\mathcal T}(\mathcal O_{I,e})u\|
\le\vartheta_{\le m}(e)\|H_I^{1/2}u\|
+\frac{2D_*}{\mathcal T}\|u\|
+\frac C3\|\mathsf b_\tau^{1/2}u\|.
$$

At $e=2B/N$, $\tau=N^{-3}$, and $\mathcal T=N^2$, this gives
$\|\mathfrak C_{N^2}(\mathcal O_{I,2B/N})\|=o_m(N^{-1/2})$.
This is a charge-flow average. It is not a Hamiltonian-time average or a sign estimate for the growing-rank complementary current.

## Remaining interface

The two geometric restrictions and the whole-band range do not exclude a positive atom. A hypothetical exact massive-window witness still leaves a complementary hard current of order $q$. The available fixed-rank moduli have no usable uniform rate for all growing child ranks.

There is also a precise weighted source obstruction. In the original retained equation,
$(T+B)\eta=q\eta\Gamma+s$, the published weighted bounds only give

$$
\|\Omega e\|
\le R^{-3/2}S_N+L_{N,0}\|\eta\|,
\qquad e=s-B\eta.
$$

The second term has no displayed decay in the external floor. The new sharp canonical projection and band Gram inverse have no proved radial weighted bounds. The small unweighted residual and exact compatibility projection therefore do not pay a general unbounded linear Ward primitive.

The next useful step must control the surviving current with a growing-rank estimate, or establish the missing weighted canonical interface with the actual ordered maps. A new quasimode, a better finite-dimensional sample, or a continuum-band comparison would not answer the stated point-spectrum question.

## File and verification guide

| File | Contribution |
|---|---|
| [Compatible graph range](work/compatible-graph-range.md) | Full input-band isometry, bounded canonical commutators, dynamics, and weighted boundary |
| [Transverse current](work/transverse-commutator-current.md) | All-rank quartic inverse moment, actual current restriction, and ordinary pair theorem |
| [Critical pair](work/critical-pair-observation.md) | Rank-two logarithmic reciprocal moment on the original form domain |
| [Whole-band observation](work/whole-band-current-observation.md) | Form compression and a Hamiltonian-time-uniform bound |
| [Cubic logarithmic column](work/cubic-logarithmic-curvature-column.md) | Smaller fixed-rank regularizer, full zero kernel, and graded product square |
| [Hard-current dynamics](work/hard-current-dynamics.md) | Exact bounded hard normal form and full sixteen-charge average |
| [Source ledger](source.md) | Pinned inputs, prior results, independent review, and claim boundaries |

The three executable certificates check 39, 40, and 15 exact algebraic, coefficient, or exponent statements. The [separate symbolic audit](check/curvature-column-symbolic.md) records the spectral identities and separates their analytic premises. These checks do not certify the inherited analytic theorems or the original spectral question. No matrix example, numerical spectrum, or rank scan is used.

From this attempt directory, the recorded checks are reproducible with:

~~~bash
uv run --offline --no-project python check/compatible_graph_range_certificate.py --output output/compatible-graph-range-certificate.json
uv run --offline --no-project python check/transverse_current_certificate.py --output output/transverse-current-certificate.json
uv run --offline --no-project python check/critical_pair_certificate.py --output output/critical-pair-certificate.json
~~~

