# Source map, new steps and targeted review

## Boundaries and pinned baseline

The destination repository's `AGENTS.md` and `workflow/problem-attempt.md` were read. The original problem remains read-only. This batch writes only `20261027-weighted-inertia-current/`; earlier attempts, other problems, the source repository and the forum are unchanged.

The source main branch was checked at the start of this batch and remained at
[104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/commit/104716666422a5bb310d009b335baf713fea58a5).
Only its `research/bfss-finite-mass-point-spectrum` unit was consulted. Its latest own-unit report is batch 100. The original question concerns exact canonical positive point eigenvalues at increasing ranks with a strictly positive finite limit of `2 N epsilon`; no quasimode, thermal, deformed or finite-box substitute is used.

The immediate published continuation is
[4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e](https://github.com/TheorySwampland/research-atlas-cache/commit/4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e),
which contains the previous global full-inertia form estimate and the exact compact-response observer. The earlier complete flag cover and ambient volume observer are pinned at
[0e191fbb6a7b186836e88be76dfe007ab6f5dd20](https://github.com/TheorySwampland/research-atlas-cache/commit/0e191fbb6a7b186836e88be76dfe007ab6f5dd20).
Those proofs were used at their stated scope; this batch does not repeat their complete derivations.

## Inherited operator interfaces

| Pinned input | Role and retained hypotheses |
| --- | --- |
| [Actual heat/source bridge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-actual-heat-source-bridge.md) | Exact native dilation, physical nonnegativity, and the complete Yukawa bound $\|\Phi\|\le4\sqrt2|y|$. |
| [Previous global inertia proof](https://github.com/TheorySwampland/research-atlas-cache/blob/4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-global-inertia-response/work/global-inertia.md) | Partial-coordinate Hilbert-valued Kato observer, full flag net, positive radial comparison operator, scalar form IMS and the original all-radius normalization. |
| [Previous exact-response theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-global-inertia-response/work/compact-response-current.md) | Dimension-free observation for $LT=vT\mu$, without assuming spectral range or Gram/right-action commutation. Used for the new intrinsic relation class. |
| [Hard-current energy](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md) | Exact physical curvature normalization; complete hard energy $\sqrt{\mathcal E_I}\le q\|\eta\|+r_N+C\sqrt{\mathcal B}$; original soft projection and all noncommuting charge corrections. |
| [Stopped family current](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-fiber-family-current.md) | Complete first-order residual, source floor $r_N=O(N^{-13/4})$, total-energy split, local Ward weights, all pattern measures and prior scalar curvature weights. |
| [Earlier ambient observer](https://github.com/TheorySwampland/research-atlas-cache/blob/0e191fbb6a7b186836e88be76dfe007ab6f5dd20/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-cap-free-source-geometry/work/volume-observation.md) | Whole actual low spectral-space observation from ordinary configuration volume, with calibrated cost $103/8$. It is not a heat-trace estimate or a physical Gaussian ansatz. |

The source status and selected earlier notes were also searched to identify already-established constraints. In particular, symmetry-sector continuum and the absence of a general signed-current bound remain part of the baseline. No new symmetry-based exclusion is inferred here.

## New mechanisms

### A square-root spectral cut

The previous source median/coarea cut used a radius-dependent matrix cap and converted small inertia into a fourth-root tube width. The new argument diagonalizes a full-inertia minimizer, retains every adjacent eigenvalue cut, and uses

$$
\sum_{j=1}^{N-1}j(N-j)(a_{j+1}-a_j)^2
\ge2\sum_i a_i^2
\quad\text{when }\sum_i a_i=0.
$$

The exact coefficient sum in its proof yields $f_{\mathrm{all}}^2\le Ng_N/4$. No cap or radius is required. Only the weighted-path inequality is stated with its sharp constant; no unsupported optimality assertion is made for the subsequent flag minimization.

### A quadratic radius weight and inverse moments

The new pointwise cut is combined with the previously established normal-coordinate observer. A variable spectral cutoff synchronizes the low observation and high-energy terms, producing the explicit tail exponent
$\beta_N=8(N-1)/(9N-8)$.

A logarithmic dyadic sine/cosine partition pays the original energy once, including the full IMS defect. Choosing the auxiliary energy proportional to $R^2$ absorbs the actual quadratic radius weight. This closes the step that was missing when the previous global theorem controlled only unweighted mass.

Layer-cake integration proves inverse fractional moments on the unchanged original form domain. Monotone truncation supplies the domain interpretation at zero inertia. The half-power is available at every $N\ge3$; the first reciprocal moment is not established.

### The actual undamped current

The identity $M_{n,\alpha}^2=V_{\mathrm{bos},n}I$ gives a pointwise curvature bound by the physical radius squared. The new weighted form estimate therefore controls the original multiplier itself on its bad-inertia region, including an inverse-half-inertia amplification.

The exact physical/native product $s_n^2\alpha_n=2n^{-2/3}$ gives the coefficient $512/13$, while the IMS remainder contributes $O(n^{-7/3})$. The complete hard-energy estimate and rank conservation then give the actual relative current bound. No radial damping, energy projection of a child, or upper onset-radius assumption is inserted.

Only a bounded scalar indicator is used to restrict the inherited leading current. Its removed part is absolutely convergent by the new form bound. The remaining part is defined by the original cutoff/form limit minus this removed part, avoiding an unproved full curvature moment. The coefficient and its original physical projections remain unchanged.

### An intrinsic quadratic matrix relation

The new volume theorem concerns the complete set where $N\sum_i y_i^2$ is nearly scalar. Its proof is independent of a prescribed generator parametrization.

Nine independent traceless Gaussian matrices are used solely to compute ordinary Lebesgue volume. The characteristic function is an exact Gaussian quadratic-form determinant on the original traceless real space. A logarithmic sum inequality is proved by a nonnegative variance identity; interlacing pays the tracefree compression; Fourier inversion and the exact real Hilbert--Schmidt Weyl measure give a bounded density. A matched radial Gaussian transfers its uniform small-ball estimate to the native ball with a polynomial cost.

The resulting fixed-width class is observed by the actual spectral and compact-response theorems. Its scalar defect has a proved Lipschitz constant $O(\sqrt N)$ in the bounded core, so the original source and local Ward interfaces remain valid. Explicit balanced involutions give full-nine irreducible exact centers; a surjective differential gives a regular $8d$-dimensional exact-relation stratum at ranks divisible by four.

## Focused independent checks

The main new proofs were cross-checked at their substantive interfaces, rather than by restarting the older source audit.

- **Spectral cut:** the double off-block counting and the exact sum $\sum_{a\le j<b}(b-a)=Nj(N-j)/2$ were checked independently. The final inequality includes microscopic splits and every zero color direction.
- **Annular transfer:** the partition has exactly $\sum\chi_k^2=1$, at most two active components, and derivative sum $\pi^2/[4(\log2)^2\rho^2]$. The radius factor, spectral split, and original physical IMS give the displayed factor eight without a position-moment premise.
- **Singular forms:** weighted layer cake gives $19/13$ for the half-power excess and $32/13$ for the full half-power bad weight. These distinct factors are retained. Only the unweighted normalization is used for the infinitesimal-form-bound corollary.
- **Physical current:** the bosonic normalization, dilation identity, noncommuting hard-energy budget, actual pattern sums and rank powers were checked against the pinned source. The finite-rank threshold is $m=\max\{3,\lceil\sqrt N\rceil\}$.
- **Fourier proof:** the logarithmic variance identity, the two-extremal-eigenvalue compression cost, the nine-field exponent, Fourier normalization and normalized-HS small-ball radius were independently checked. The Hermitian Weyl constant is fixed by the Gaussian/Hermite determinant normalization.
- **Native volume:** the matched Gaussian-to-ball factor is bounded directly from its gamma integral. The scalar target grid includes both endpoints, and the all-rank $N\ge400$ calibration is established by monotone polynomial bounds rather than sampled ranks.
- **Source/current extension:** the compact multiplier uses exactly $\|V_n\|\le\beta$. The hard projection is subtracted as $\Pi-P\Pi$ without commutation. The Ward cutoff is buffered inside the observed relation class, and no derivative is asserted for an arbitrary previous scalar weight.
- **Exact relation centers:** the balanced-involution construction, scalar commutant, linear independence, and adjoint differential are explicit. The regular-stratum comparison concerns the exact earlier four-unitary image; it does not assert that every relation center lies outside every older excluded neighborhood.

The two `check/` scripts certify exact algebra, scalar inequalities and rank exponents. They do not certify the analytic proofs as formal proofs and do not compute physical eigenvalues.

## Remaining boundaries

The weighted theorem removes the specified small-inertia contribution to the actual leading current at all radii for large children. The remaining current can still be carried by smaller children or the complementary nondegenerate region. No sign estimate or capacity bound for that complement follows.

The exponent $\beta_N<1$ does not yield the first reciprocal inertia moment or the squared mechanical connection. The first connection magnitude is controlled only at its stated radial weight and with its explicit baseline norm term.

The global inertia indicator is used in the curvature observable. Its charge commutator or Ward derivative is not controlled, and no globally energy-preserving cutoff onto its complement is claimed.

The matrix-radius deletion is a bounded-core statement at a very small fixed tolerance. Its source derivative constant depends on that tolerance; the asymptotic $o(h)$ statement is not a claim that the source cutoff cost is already small at the finite volume onset $N=400$.

The original exact positive point-spectrum accumulation question therefore remains unresolved. The new results provide additional actual-current and source restrictions, with the missing dynamics and endpoint regularity left explicit.
