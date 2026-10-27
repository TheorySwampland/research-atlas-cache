# Source and continuation record

## Repository boundary

The authorized destination is ACACIA0047/research-cache. Its AGENTS.md and workflow/problem-attempt.md require a separate attempt under the existing problem, preservation of problem.md, and a commit containing only the attempt directory. This attempt is:

problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/.

No source-repository file, cache problem statement, registry, sibling attempt, or other problem is changed. The repository-backed deliverable is kept in this attempt; temporary source reads are not included in the commit.

The cache problem was read at 6a9eb81c596a21765f20c2f2caa793f2cfb7bc7c; its content blob is f67f52adf89fc6bb7e464e39d2b8a8c7891b49df. It has the same specified Hamiltonian and proposition as the source unit's input. Publication must preserve the then-current remote head, including any intervening unrelated work.

## Source lock

All source paths below are read from:

- Repository: ACACIA0047/bfss-matrix-model.
- Snapshot: 104716666422a5bb310d009b335baf713fea58a5.
- Target: research/bfss-low-temperature-energy-2/.
- Latest target handoff: c45a2abd2b4a6be62133d1b745aed043fb39ada8.
- Latest target substantive heat result: 9481dbedea618b5c9251f1d092a342da3591eba0.

The source head's commit message about batch 108 refers to a different unit. It does not number this thermal continuation.

The target ENTRY.md, input/README.md, and actual statement input/21-bfss-low-temperature-energy.md were read in full. There is no target input/problem.md. The large output/status.md was read for the current theorem, completion audit and remaining direction, followed by the relevant detailed notes.

The accepted finite-rank threshold-bound-state and relative-SU(2) positive-eigenvalue manuscripts are not reaudited or used to infer a thermal density of states. This batch does not need their spectral conclusions.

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
| [Extensive global heat](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/extensive-global-heat.md), equations (2), (14)–(17) | Extensive upper trace, Gaussian lower trial, prior ordered boundedness |
| [Global angular heat](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/global-angular-heat.md), equation (8) | Prior inverse-mass radius for variational near-maximizers |
| [Old radial core reduction](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/radial-core-reduction.md), equations (1)–(4), (18b)–(24) | Existing fixed-mass actual tail, entropy–IMS wall reduction, relative entropy and energy transfer |
| [Adjacent rank charge](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/adjacent-rank-charge.md), equations (9)–(11), (20)–(22) | Reused localization mechanism and remaining charged-rank limitation |
| [Radial Gibbs localization](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/radial-gibbs-localization.md) | Prior interval-mixture comparison; not confused with one finite-radius wall |
| [Radius moment Gibbs transfer](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/radius-moment-gibbs-transfer.md) | Prior polynomial response control; moving domains cannot be differentiated as fixed domains |
| [Adjacent rank Gram](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/adjacent-rank-gram.md), equations (20)–(25) | Existing extensive fermion kernel, extended here to a localized trial |
| [Planar variational route](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/planar-variational-route.md) | Existing total-occupation Galerkin pressure approximation |

Additional route assessment read the source's exact radial-angular variational reduction, quantum-array obstruction and rank-mass scaling record. No entry-exchangeability or independent-block factorization is assumed.

## Attribution and unresolved issue

The Agmon-weight mechanism, entropy localization, Gibbs variational principle and convex derivative comparison are established methods. The contribution of this attempt is their stated quantitative composition for this Hamiltonian: an actual exponential spatial moment, the improved sufficient \(m^{-1}\) radius, and mass-uniform wall and energy errors on \(e^{-\eta N}\le m\le1\). No general priority claim about these methods is made.

The scalar-mass prescription is also consistent with the proposal in Simon Catterall and Toby Wiseman, [Extracting black hole physics from the lattice](https://arxiv.org/abs/0909.4947), JHEP 04 (2010) 077. That primary source was checked for the prescription's context; no numerical or holographic result from it is used as an analytic step here.

The original coefficient problem remains open within this work. The current exact reduction isolates the interior full-singlet problem; a bounded spatial region still has rank-dependent dimension, operator-norm spikes and extensive fermion entropy. Full-sequence pressure uniqueness and energy regularity have not followed from confinement. The localized kernel construction is a boundary on one possible proof method, not a refutation of the thermal proposition.

## Validation boundary

The executable check contains exact-rational coefficient checks and solvable-oscillator comparisons, including a nonnegative operator whose pointwise potential has a negative part. It also checks the Gaussian scale in the localized kernel and the exponential mass-window accounting. Its 1095 cases all pass.

This validates normalizations against an independent solvable spectrum. It is not a simulation of the interacting BFSS Gibbs state, an independent verification of the source heat theorem, or evidence for the target numerical coefficient. The full arguments, domain passages, and source assumptions remain visible in the accompanying notes.
