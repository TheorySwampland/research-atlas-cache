# Exact cubic curvature, forced radial Ward, and smooth equivariant sources

**Goal.** Continue problem 0070 for the original relative SU(N) BFSS Hamiltonians: decide whether exact positive square-integrable eigenvalues can have a strictly positive finite accumulation value of $2N\varepsilon_N$ along increasing ranks.

**Route.** Construct a second bounded charge primitive to reach the exact cubic curvature endpoint; use smooth spectral support to construct the actual Hamiltonian source and its total-radial Ward pairing; build a common-radius quartic gate that pays cross-child and free-center derivatives; and average the actual normalized Clifford actions before a full-space Gram completion.

**Status.** Forward derivations for the stated original maps and domains are recorded below. This batch prioritizes exploration and does not commission an independent proof audit or add routine numerical certificates. The original point-spectrum question remains open.

**One-sentence conclusion.** The fixed-rank curvature column now reaches the exact $e^3$ regularizer, while the actual smooth source admits a forced total-radial Hamiltonian Ward identity compatible with a common-radius quartic cut; a separate finite charge average combines exact Clifford covariance, positive spectral support and radial weighted Gram control.

## 1. The exact cubic endpoint

The [second-primitive theorem](work/exact-cubic-curvature-column.md) removes the logarithm from the earlier $e^3\log(2/e)$ regularizer. For each fixed physical rank $n\ge2$, write

$$
P_n(e)=\mathbf1_{[0,e]}(H_n),\qquad
B_{n,\alpha}(e)=P_n(e)M_{n,\alpha}P_n(e).
$$

Then, including the whole zero kernel and all sixteen charge labels,

$$
\boxed{
\|B_{n,\alpha}(e)(H_n+e^3)^{-1/2}P_n(e)\|
\le\eta_n^{(3)}(e),\qquad
\eta_n^{(3)}(e)\longrightarrow0.
}
$$

Equivalently,

$$
B_{n,\alpha}(e)^2\le
\eta_n^{(3)}(e)^2(H_n+e^3)
\quad\text{on the complete low interval}.
$$

The substantive new mechanism is an even primitive for the old odd recursive primitive. With $f_n=r_n^2/2$ and the complete zero/positive projections,

$$
G_n^0=-\frac13(P_{+,n}f_nP_{0,n}+P_{0,n}f_nP_{+,n}),
$$
$$
G_n=G_n^0+P_{+,n}F_n^*G_sF_nP_{+,n},
\qquad
J_{n,\alpha}=i[Q_{n,\alpha},G_n]+Z_{n,\alpha}.
$$

The actual reduced inverse and whole-kernel moments give

$$
|\langle u,G_nu\rangle|
\le C_n\|H_n^{1/2}u\|\,\|u\|,
$$
$$
|Z_{n,\alpha}[u,u]|
\le\epsilon\|H_n^{1/2}u\|\,\|u\|
+C_{n,\epsilon}\|H_n^{1/2}u\|^2.
$$

Thus $e^{-1/2}\|P_n^+(e)J_{n,\alpha}P_n^+(e)\|\to0$, precisely the estimate that the cubic calculation needed.

The connection step uses an operator-norm closure of the original finite-column lemma. It approximates only child-kernel columns and retains all spectator variables. It does not assume the unavailable endpoint position moment of $f_nP_{0,n}$, and it does not prove or require the stronger high-energy proper-child charge row suggested in the preceding attempt.

For each $\delta>0$ the resulting column has the explicit form

$$
\eta_n^{(3)}(e)\le\delta+k_n^{(3)}(\delta)e^{1/4}.
$$

The same reduced inverse gives the stronger whole-kernel transition
$\|P_n(e)M_{n,\alpha}P_{0,n}\|=O_{n,\nu}(e^{3/2+\nu})$ for every $\nu<3/4$. At rank two this combines with the existing positive-input theorem to permit every regularizer $e^\beta$ with $3\le\beta<9/2$. In particular the exact $e^4$ column is $O(e^\gamma)$ for every $0<\gamma<1/4$. These are analytic all-state estimates; no rank-two example is calculated.

The original weak physical virial identity applies to every positive point eigenvector, without a position-moment hypothesis. It gives a concrete consequence for the new calibration: any actual finite-mass sequence $2N_j e_j\to\mu^2>0$ must satisfy, for each fixed $0<\delta<1/3$,

$$
\boxed{
\liminf_j\frac{k_{N_j}^{(3)}(\delta)}{N_j^{1/4}}
\ge\left(\frac2{\mu^2}\right)^{1/4}(1/3-\delta).
}
$$

The proof also states the corresponding explicit fixed-rank positive-point gap in terms of $k_n^{(3)}(\delta)$. The qualitative fixed-rank gap was known; the new statement is its calibration through the exact cubic endpoint. An upper growth bound on this calibration is still missing.

## 2. The actual Hamiltonian source closes the radial Ward interface

The [forced radial Ward theorem](work/forced-radial-hamiltonian-ward.md) uses the preceding unaveraged smooth full-root coefficient

$$
J=k(H_1)F_\star a(H_0)N.
$$

The map $F_\star$ is exactly the pinned full-root analysis, including its actual auxiliary refinement. It is not the older unrefined forest.

The existing charge residual and its returned version have orders one and two:

$$
e_{J,\alpha}=T_\alpha J-JQ_\alpha\in\mathcal R_1,
\qquad J^*e_{J,\alpha}\in\mathcal R_2.
$$

The compact output energy support and the actual physical input buffers now pay

$$
h_J=H_1J-JH_0=T_\alpha e_{J,\alpha}+e_{J,\alpha}Q_\alpha
\in\mathcal R_1,
$$
$$
J^*h_J=Q_\alpha(J^*e_{J,\alpha})
+(J^*e_{J,\alpha})Q_\alpha
+e_{J,\alpha}^*e_{J,\alpha}\in\mathcal R_2.
$$

No derivative of the unfiltered forest source is assumed. The previously established mixed intertwiner of the complete radial Clifford primitive gives a weighted-dual bound for $\langle Y_\alpha J\Psi\Gamma_\alpha,h_J\Psi\rangle$.

The proof then regularizes the actual primitive by its bounded resolvents and obtains an exact forced Hamiltonian Ward identity. For a point input and its actual canonical coefficient $u$, write

$$
(T_\alpha-q\Gamma_\alpha^R)u=e_\alpha,\qquad
(H_1-q^2)u=h.
$$

With the inner-product convention in the proof,

$$
\boxed{
3j_{M,\alpha}(u)
=q\|u\|^2+\operatorname{Re}\langle u\Gamma_\alpha,e_\alpha\rangle
-2\operatorname{Im}\langle Yu\Gamma_\alpha,h\rangle_{\rm dual}.
}
$$

This is a full Hamiltonian Ward statement for the specified graph source, not only a first-order residual pairing. Its per-frame radial error has an explicit $C/R$ bound. Constants are retained as constants of that actual frame and filters; no uniform large-rank rate, or uniform floor limit, is inferred merely from the notation $\mathcal R_s$.

The actual compact-soft identity transfers the result to the hard current with its true Hamiltonian residual and soft-width debit. The noncommuting compact projection stays in its original order.

## 3. A quartic gate that pays the complete radius

The [common-radius quartic theorem](work/common-radius-quartic-source-gate.md) uses

$$
\rho^2=1+|Z|^2+\sum_a|X_a|^2,\qquad
\sum_an_a\le N,
$$

including every retained free center and interacting child. Its two original-domain budgets are

$$
\mathcal G_N[u]=q_H[u]+(4\sqrt2N^{3/2}+1)\|u\|^2,
$$
$$
\mathcal D_N[u]^2
=24\|Hu\|^2+96q_H[u]+768N^4\|u\|^2.
$$

For every $0<\epsilon\le1$, one globally smooth scalar gate satisfies

$$
\boxed{
\begin{aligned}
\|\rho[H,\Phi_\epsilon]u\|
&\le\frac{\epsilon}{6}\mathcal D_N[u],\\
\|\rho^{3/2}[T_\alpha,\Phi_\epsilon]u\|
&\le\frac{\epsilon}{16}\mathcal G_N[u]^{1/2},\\
\|\rho^2(1-\Phi_\epsilon)u\|
&\le2^{-15}\epsilon^2N^{-2}\mathcal D_N[u].
\end{aligned}}
$$

The charge assertion holds on the original form domain; the two graph assertions hold on the original operator domain. No position moment is assumed.

For the original native quartic quantities $p_a=U_{n_a}(y_a)/|y_a|^2$, set

$$
\eta_a=\epsilon\sqrt{n_a/N},\qquad
\delta_a=2^{-16}\eta_a^2/N^2,\qquad
K_a=2^{12}n_a/\eta_a.
$$

The gate is one if every $p_a\ge\delta_a\rho^{-3}$ and zero if any

$$
p_a\le\delta_a\rho^{-3}\exp(-K_a\rho^2).
$$

The proof pays mixed spectator derivatives through the full physical graph estimate for $\Delta(\rho^{-1}u)$. A dimension-independent finite-product Hessian bound prevents a child-count loss even though all factors share the same radius.

This closes the missing compatibility with the complete linear primitive. The full Ward flux is bounded by

$$
|R_{\Phi_\epsilon^2,B}[u,v]|
\le\frac{\epsilon}{8}
\mathcal G_N[u]^{1/2}\mathcal G_N[v]^{1/2}
$$

for the total, child or free-center linear primitive in its stated norm class. For an actual Hamiltonian source, the operation is exactly

$$
u'=\Phi_\epsilon u,\qquad
h'=\Phi_\epsilon h+[H,\Phi_\epsilon]u.
$$

Its total-radial source pairing changes by at most

$$
2^{-14}\epsilon^2N^{-2}\mathcal D_N[u]\|h\|
+\frac{\epsilon}{6\sqrt2}\|u\|\mathcal D_N[u].
$$

Consequently the map in Section 2 can acquire the displayed quartic support while retaining its paid full Hamiltonian Ward identity. No subsequent band polar normalization is inserted.

There is also a direct absolute total-curvature estimate, using the original identity $M_{{\rm tot},\alpha}^2=V$:

$$
\int(1-\Phi_\epsilon^2)
|\langle u\Gamma_\alpha,M_{{\rm tot},\alpha}u\rangle|
\le
\frac{2^{-14}}{\sqrt2}\epsilon^2N^{-2}
\mathcal D_N[u]^{3/2}\|u\|^{1/2}.
$$

On a normalized low-energy graph band this is $O_B(\epsilon^2N)$. It is not automatically an estimate for a nonlocal hard compression with a changed operator order.

## 4. Exact Clifford covariance and radial weighted completion together

The separate [equivariant smooth-range theorem](work/equivariant-smooth-range.md) starts from $X_0=kF a$ and averages the original normalized charge actions:

$$
X=2^{-16}\sum_{A\subset\{1,\ldots,16\}}
S_{1,A}X_0S_{0,A}^*,
\qquad S_{i,\alpha}=Q_{i,\alpha}H_i^{-1/2}
\quad\text{on positive energy}.
$$

Every normalized charge factor is energy-buffered away from zero. It is therefore handled by the actual smooth charge calculus. The finite average gives exact covariance

$$
S_{1,\alpha}X=XS_{0,\alpha}.
$$

A positive operator variance identity shows that the averaging contributes a quadratic capture error. If $r$ is the actual charge-error budget and the lower input/output charge endpoints are $u_0,u_1>0$, then

$$
0\le a^2-X^*X
\le\left(
\|a(I-F^*F)a\|+\|\ell Fa\|^2
+\frac{136r^2}{(u_0+u_1)^2}
\right)I.
$$

Complete the Gram on the full physical space:

$$
A=I-a^2+X^*X,\quad N=A^{-1/2},\quad
J=XN,\quad V=(1-a^2)^{1/2}N.
$$

Under the explicit positive Gram budget,

$$
J^*J+V^*V=I,\qquad
(S_{1,\alpha}\oplus S_{0,\alpha})(J,V)^t
=(J,V)^tS_{0,\alpha}.
$$

Thus this construction combines exact normalized Clifford covariance, compact positive canonical spectral support and radial weighted mapping. For the actual stronger full-root module, a returned sign-defect argument also preserves the order-two returned charge and Hamiltonian residuals. The complete normal residual remains order one.

On the natural mass window, the norm construction retains charge error $O(G_N^{-1}N^{-5})$ and Hamiltonian error $O(G_N^{-1}N^{-11/2})$. Its auxiliary completion remains a physical space, and is not identified with a free canonical factor.

This averaged map is distinct from the unaveraged map in Sections 2--3. Buffered normalized charges introduce additional angular first-order terms in a commutator with $Y_\alpha$. A bounded total-$Y$ mixed intertwiner for the averaged map is not proved here. Nor does spectral averaging preserve the quartic spatial support.

## Remaining task and research decisions

The exact cubic endpoint improves a fixed-rank interface. Its constants, the whole-kernel inverse bounds and the coherent connection constants still have uncontrolled dependence on rank. The preceding necessary calibrated-energy tail is therefore not contradicted.

The radial Ward and common-radius quartic theorems now share one actual source and one paid operator order. Their retained spatial region remains noncompact and its quartic threshold decays with the full radius. No positivity or smallness of the complementary signed interacting current follows merely from that support condition.

The smooth Clifford average closes a different compatibility issue. Its exact properties must not be combined with the total-$Y$ or spatial properties of another map without proving the missing mixed commutator.

This batch keeps the failed stronger high-energy-row route as an explicit unnecessary condition, replaces it by the sufficient second-primitive mechanism, and records the remaining operator-order and rank-uniformity obstacles. It contains no computed matrix example, rank scan or numerical spectrum. The proofs themselves contain the required exact algebra and coefficient derivations; no routine executable certificate or independent review batch was added.

## Files

| File | Content |
|---|---|
| [Exact cubic curvature column](work/exact-cubic-curvature-column.md) | Second even primitive, connection closure, exact $e^3$ endpoint and rank-two stronger floors |
| [Forced radial Hamiltonian Ward](work/forced-radial-hamiltonian-ward.md) | Actual Hamiltonian source, bounded-resolvent primitive limit and hard-current transfer |
| [Common-radius quartic gate](work/common-radius-quartic-source-gate.md) | Full graph damping, mixed transverse moments, weighted source/flux preservation |
| [Equivariant smooth range](work/equivariant-smooth-range.md) | Finite Clifford average, positive Gram variance, weighted completion and returned defects |
| [Source and scope ledger](source.md) | Pinned inputs, actual map distinctions, derivation status and remaining boundaries |

