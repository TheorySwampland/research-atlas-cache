# Source and continuation record

## Scope

The writable destination is `TheorySwampland/research-atlas-cache`, problem `0070-bfss-finite-mass-point-spectrum`. The problem statement is read-only. The repository's `AGENTS.md` and `workflow/problem-attempt.md` require one new attempt directory and a commit containing only that directory; this attempt follows that boundary.

The source research unit is `research/bfss-finite-mass-point-spectrum` in `TheorySwampland/bfss-matrix-model`. Its remote `main` was read at commit [`104716666422a5bb310d009b335baf713fea58a5`](https://github.com/TheorySwampland/bfss-matrix-model/commit/104716666422a5bb310d009b335baf713fea58a5). Its latest own-unit substantive report was batch 100, published in commit `1acba155ca6e1425dda26f3d58eded9d7186b1b2`. All scientific source links in this attempt use the pinned snapshot.

The destination baseline was `6a9eb81c596a21765f20c2f2caa793f2cfb7bc7c`; the publication procedure reads the current destination head again and preserves other concurrent attempts. Neither the source repository nor any other problem directory is changed.

## Original target

For the canonical relative SU(N) operator with the fixed domain in [problem.md](../../problem.md), decide whether strictly increasing ranks admit exact positive point eigenvalues satisfying

$$
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

The exact negative answer requires eventual exclusion of point spectrum in every compact positive mass window. A quasimode, a local Dirichlet eigenvalue, an upper heat comparison, a zero-state theorem, or a failure of a particular construction does not decide this question.

## Intake

The complete source [ENTRY.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/ENTRY.md), [problem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/input/70-bfss-finite-mass-point-spectrum.md), and [input authority record](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/input/README.md) were read. The [status](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/STATUS.md), [batch 100](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/output/batch-100.md), and relevant proof dependencies were used to identify the active gap. The full archive of 100 batches was not independently recertified.

| Pinned source note | Input actually used |
| --- | --- |
| [Actual heat/source bridge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-actual-heat-source-bridge.md) | Native operator and fermion bound; scalar volume-to-gap estimate; full spectral-space local-gap observation; source and heat interface. |
| [Complete flag volume](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-flag-tube-volume.md) | Exact block/normal dimensions, profile count and fixed-flag tube cross-section. The new operator-norm cover replaces the old cap-dependent moving-flag step. |
| [Polynomial-radius source](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-polynomial-radius-source.md) | Actual scalar source preservation, retained compression, inner barrier and source/heat transfer with the updated geometric calibration. |
| [Polynomial-radius current](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-polynomial-radius-current.md) | Optional current consequence, with the complete original residual floor retained. |
| [Whole fiber-family source](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-fiber-family-source.md) | Baseline family, complete existing volume estimate, true source/spectrum/heat interface. |
| [Irreducible fiber inertia](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-irreducible-fiber-inertia.md) | Accepted degree-eight Haar-expander probability statement, only for exhibiting irreducible full-nine centers; not for proving their family cover, gap, or occupation bound. |
| [Optimized transverse barrier](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/optimized-transverse-radius-barrier.md) | Earlier inverse-Gram exclusion and a novelty check against spatial-rank-deficient families. |

The new cap-free cover and the two-variable elliptic observation argument are proved explicitly in this attempt. The family construction and its parameter entropy are also proved explicitly. The general source/heat/current consequences reuse the source interfaces at the hypotheses stated in the notes. No zero-energy uniqueness theorem or SU(2) positive-eigenvalue announcement is needed for the main new bound.

## Route decision

Three parallel explorations considered matrix-family entropy, complementary block geometry and a distinct spectral observer. An initial proposal to exclude all spatially rank-deficient tuples was rejected as redundant: the source inverse-Gram Hardy theorem already does this. Replacing only the old family's distance would also fail to provide a new full-rank family. This led to the nonlinear ninth matrix component and the explicit comparison with both earlier Gram and block criteria.

The block route's apparent need for an external flag metric-entropy theorem was resolved by the explicit shortest-coset path variation. A targeted separate check confirmed the horizontal-logarithm proof, its real dimension, and the moving-tuple transfer. The check also identified the extra radial factor needed for a Gaussian extension; no unqualified Gaussian claim is used in the main block theorem.

The elliptic observation bound was developed jointly from the local Kato estimate, a bounded-spectral-support lift and an exact beta-moment estimate. The exact cosh bound is retained inside the integral. This controls a full spectral projection, not an unweighted sum over eigenfunctions, and removes the boundary-margin loss without paying the Fock dimension.

The [faithful atom observer](work/atom-observation.md) is retained as an auxiliary reformulation and failure record. Its BFSS spectral-concentration condition has not been evaluated, so it is not counted as an exclusion theorem.

## Validation

The two scripts in `check/` use only the Python standard library and exact rational arithmetic for every proof comparison. They certify the displayed strict constants, all-rank block-volume quadratic, finite onset `N >= 400` for the nonlinear family, and rank-power identities. Their JSON output is recorded in `output/`. The exact analytic arguments in the proof notes remain necessary: a constant certificate is not a formalization of the BFSS operator or a numerical eigenvalue computation.

Scoped checks also cover local link targets, equation delimiters, final newlines and the final commit manifest. No validation of unrelated units or unrelated problem directories is performed.

## Frontier

The main question remains open in this attempt. The retained majority block, the unbounded exterior and general matrix configurations outside the explicitly paid family are still possible locations for an exact massive-window eigenstate. A next useful step needs an actual dynamical estimate on that complement, or exact spectral-atom information with the fixed-rank limit taken before the rank limit. Repeating the excluded spatial-rank family, improving a quasimode, or computing a finite-resolution return alone would not close the remaining gap.
