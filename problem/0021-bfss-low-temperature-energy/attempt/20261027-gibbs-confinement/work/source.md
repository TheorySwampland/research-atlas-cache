# Source and continuation record

## Repository boundary

The authorized destination is TheorySwampland/research-atlas-cache. Its AGENTS.md and workflow/problem-attempt.md require a separate attempt under the existing problem, preservation of problem.md, and a commit containing only the attempt directory. This attempt is:

problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/.

No source-repository file, cache problem statement, registry, sibling attempt, or other problem is changed. The repository-backed deliverable is kept in this attempt; temporary source reads are not included in the commit.

The cache problem was read at 6a9eb81c596a21765f20c2f2caa793f2cfb7bc7c; its content blob is f67f52adf89fc6bb7e464e39d2b8a8c7891b49df. It has the same specified Hamiltonian and proposition as the source unit's input. Publication must preserve the then-current remote head, including any intervening unrelated work.

## Source lock

All source paths below are read from:

- Repository: TheorySwampland/bfss-matrix-model.
- Snapshot: 104716666422a5bb310d009b335baf713fea58a5.
- Target: research/bfss-low-temperature-energy-2/.
- Latest target handoff: c45a2abd2b4a6be62133d1b745aed043fb39ada8.
- Latest target substantive heat result: 9481dbedea618b5c9251f1d092a342da3591eba0.

The source head's commit message about batch 108 refers to a different unit. It does not number this thermal continuation.

The target ENTRY.md, input/README.md, and actual statement input/21-bfss-low-temperature-energy.md were read in full. There is no target input/problem.md. The large output/status.md was read for the current theorem, completion audit and remaining direction, followed by the relevant detailed notes.

The accepted finite-rank threshold-bound-state and relative-SU(2) positive-eigenvalue manuscripts are not reaudited or used to infer a thermal density of states. This batch does not need their spectral conclusions.

The first batch was published as [df64c7a7de067fdbc229ef9a375953c70922e004](https://github.com/TheorySwampland/research-atlas-cache/commit/df64c7a7de067fdbc229ef9a375953c70922e004). The 2026-10-28 continuation keeps the same attempt directory and the same source snapshot. The source main ref was checked again at the start of the continuation and still pointed to the pinned snapshot.

## Mathematical dependency

The weighted eigenfunction theorem is proved from the physical positivity \(H_{N,0}\ge0\), scalar locality, the prescribed kinetic coefficient \(1/(2N)\), and the Friedrichs positive-mass realization. Its heat-ratio consequence requires only finite positive-mass heat traces.

Its extensive consequences additionally adopt the source's research-record theorem
\[
Z_{N,m}(\beta)\le
\exp(C_{\beta_0}N^2)m^{-9(N-1)},
\qquad \beta\ge\beta_0>0,\quad0<m\le1,
\]
and the invariant Gaussian lower bound. The direct statement, hypotheses and derivation in extensive-global-heat.md were read. The full upstream chain of heat coverings and orbit-entropy lemmas has not been separately recertified in this attempt. Accordingly, the main planar-scale result is a complete deduction **conditional on that recorded global heat input**, not a new independent proof of it.

| Input | Exact role |
| --- | --- |
| [Extensive global heat](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/extensive-global-heat.md), equations (2), (14)–(17) | Extensive upper trace, Gaussian lower trial, prior ordered boundedness |
| [Global angular heat](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/global-angular-heat.md), equation (8) | Prior inverse-mass radius for variational near-maximizers |
| [Old radial core reduction](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/radial-core-reduction.md), equations (1)–(4), (18b)–(24) | Existing fixed-mass actual tail, entropy–IMS wall reduction, relative entropy and energy transfer |
| [Adjacent rank charge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/adjacent-rank-charge.md), equations (9)–(11), (20)–(22) | Reused localization mechanism and remaining charged-rank limitation |
| [Radial Gibbs localization](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/radial-gibbs-localization.md) | Prior interval-mixture comparison; not confused with one finite-radius wall |
| [Radius moment Gibbs transfer](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/radius-moment-gibbs-transfer.md) | Prior polynomial response control; moving domains cannot be differentiated as fixed domains |
| [Adjacent rank Gram](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/adjacent-rank-gram.md), equations (20)–(25) | Existing extensive fermion kernel, extended here to a localized trial |
| [Planar variational route](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/planar-variational-route.md) | Existing total-occupation Galerkin pressure approximation |
| [Balanced supercharge split](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/balanced-supercharge-split.md), equations (1)–(3) | Original supercharge normalization for the new exact extreme-species compression |
| [Projected external supercharge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/projected-external-supercharge.md), equation (12) | One-particle Yukawa Hilbert–Schmidt normalization; the partial-color contraction and extreme-sector CAR bound are derived here |
| [Bosonic heat bound](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/bosonic-heat-bound.md), equations (2), (6), (9) | Prior trace-norm form estimate, exact Weyl normalization, and already-implied existential extensive bosonic gap |
| [Dilute block](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/dilute-block.md), equations (1)–(4) and its trial construction | Positive ordered pressure lower bound, used only for the actual low-temperature extreme-sector Gibbs probability |
| [Scalar mass Laplace](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/scalar-mass-laplace.md), equations (13)–(14) | Exact finite-rank mass response and Duhamel covariance; the actual measured-variance comparison is proved in the new note |
| [Singlet rank continuity](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/singlet-rank-continuity.md), equation (20) | Existing one-sided full-singlet relative-rank pressure modulus; not mistaken for full-sequence uniqueness |

Additional route assessment read the source's exact radial-angular variational reduction, quantum-array obstruction and rank-mass scaling record. No entry-exchangeability or independent-block factorization is assumed.

## Continuation dependency and result boundary

The exact empty/top compression identity, its global off-diagonal CAR estimate, and the balanced-spin positive-square decomposition are proved directly for the original Hamiltonian. The explicit bosonic gap note includes an elementary proof of every constant it uses. In particular those operator estimates do not depend on the source's long global heat-covering argument.

The all-temperature pressure-deletion theorem additionally uses the adopted extensive heat bound to control the inverse-temperature response of the compressed operator. Its Gaussian trial lower bound is evaluated directly. The resulting error is \(O_{m,I}(N^{-1})\), with the more precise bound allowing \(Nm_N\to\infty\). The pressure comparison does not require actual Gibbs probability to be small.

The actual low-temperature weight theorem adds the source's dilute-block lower bound
\[
\liminf_{m\downarrow0}\liminf_{N\to\infty}p_{N,m}(\beta)
\ge\frac{16}{531441}\beta^{-6}>0,\qquad\beta\ge2/9.
\]
Its statement and trial construction were read. That note records its own independent review, but this continuation does not separately recertify its complete upstream smooth-frequency and singlet-embedding chain. The actual-weight theorem is therefore explicitly conditional on this recorded lower bound and the recorded global heat upper bound. It preserves the fixed-\(\beta\), fixed-small-\(m\), then-\(N\) quantifiers. Neither source input is used to claim uniform diagonal-mass Gibbs suppression.

The actual-radius concentration theorem uses the exact scalar contact \([W,[H_s,W]]=2W\), a spectral Harris inequality proved within the note, and the source heat budget. The ordinary variance is distinguished from the BMV auxiliary variance. The almost-everywhere conclusion concerns fixed masses and permits rank-dependent centers; it does not select a planar limit.

The old bosonic heat theorem already implies an unspecified \(cN^2\) ground-energy bound. The new explicit gap note does not claim otherwise. Its additional content is the doubled trace-norm coefficient, a direct numerical constant, its application to the newly identified fourteen-real-fermion compression, and the resulting block spectral comparison. No exhaustive literature-priority claim is made.

## Attribution and unresolved issue

The Agmon-weight mechanism, entropy localization, Gibbs variational principle and convex derivative comparison are established methods. The contribution of the first batch is their stated quantitative composition for this Hamiltonian: an actual exponential spatial moment, the improved sufficient \(m^{-1}\) radius, and mass-uniform wall and energy errors on \(e^{-\eta N}\le m\le1\). No general priority claim about these methods is made.

The scalar-mass prescription is also consistent with the proposal in Simon Catterall and Toby Wiseman, [Extracting black hole physics from the lattice](https://arxiv.org/abs/0909.4947), JHEP 04 (2010) 077. That primary source was checked for the prescription's context; no numerical or holographic result from it is used as an analytic step here.

The original coefficient problem remains open within this work. The current exact reduction isolates the interior full-singlet problem; a bounded spatial region still has rank-dependent dimension, operator-norm spikes and extensive fermion entropy. Full-sequence pressure uniqueness and energy regularity have not followed from confinement. The localized kernel construction is a boundary on spatial localization alone, not a refutation of the thermal proposition. The continuation now controls that concrete top-species part of the kernel by its interaction, both in pressure and, with the additional stated hypotheses, in actual low-temperature Gibbs probability. It does not control the remaining whole restriction kernel.

## Validation boundary

The executable check contains exact-rational coefficient checks and solvable-oscillator comparisons, including a nonnegative operator whose pointwise potential has a negative part. It also checks the Gaussian scale in the localized kernel and the exponential mass-window accounting. Its 1095 cases all pass.

This validates normalizations against an independent solvable spectrum. It is not a simulation of the interacting BFSS Gibbs state, an independent verification of the source heat theorem, or evidence for the target numerical coefficient. The full arguments, domain passages, and source assumptions remain visible in the accompanying notes.

The continuation adds a second standard-library script with 55 model cases. Forty explicit finite-Fock calculations independently check the particle/hole channel identity and its block Hilbert–Schmidt bound; their channel residual is zero for the selected exactly representable coefficients, and all 600 principal-minor checks pass. Fifteen 80-digit oscillator calculations compare ordinary variance, Duhamel covariance, and the contact bound, and differentiate the exact oscillator partition function numerically in squared mass. The maximum second-derivative relative error is below \(5.1\times10^{-17}\).

Internal cross-checks by separately assigned agents covered the compressed form domains, CAR factors, gamma/Jacobi cancellation, block min–max comparison, the eight-species sequential compression, the weak resolvent formula, the ordered-liminf quantifiers, and the energy-weighted measurement bound. A wording correction clarified that the Gaussian trial in each removed sector has the current species full and the other species empty. These are internal mathematical checks, not external peer review or formal proof verification.
