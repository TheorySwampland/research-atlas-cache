# Source and scope ledger

## Destination and pin

This continuation is confined to

`problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-coherent-bundle-source/`.

The cache main read at the start was `7b6a3310fb9d36d07a3cd8be5a0e9bc171b434f1`. The original source main was read again and remains `104716666422a5bb310d009b335baf713fea58a5`. The original unit ENTRY.md was read in full. The source repository, original problem, and previous attempts are read only. No other problem's research files or forum material were used.

The immediate same-problem predecessor is [2a2b66ce7cb546243921581aa9c440d8234724f6, parity-fast-slow-coercivity](https://github.com/TheorySwampland/research-atlas-cache/tree/2a2b66ce7cb546243921581aa9c440d8234724f6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-parity-fast-slow-coercivity). The actual physical source map is still the earlier [386a3fb62ed8ad79b9be146f568d22519fbe0d0f, shrinking-tube-charge-source](https://github.com/TheorySwampland/research-atlas-cache/tree/386a3fb62ed8ad79b9be146f568d22519fbe0d0f/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-shrinking-tube-charge-source).

Publication adds only this new directory, using the current main tree and a non-forced conditional ref update so that concurrent work is preserved.

## Original target

The target is the exact positive point spectrum of the canonical relative SU(N) Hamiltonian, with all Spin(9) types and both fermion parities. One must either construct increasing ranks and exact positive square-integrable eigenvalues with a finite strictly positive limit of 2N epsilon, or exclude every positive compact mass window at sufficiently large rank.

The current results do neither. They improve the actual source reduction for existing exterior norm and do not manufacture that norm, an exact spectral atom, or a common-rank Hilbert-space identification.

## Original analytic input

All original-repository links below use the same pinned commit.

* [Ordered block fast line](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/block-fast-line.md): the exact noncommuting frozen symbol; unique selected even ground line; Gaussian bosonic factor times a constant fermion vacuum; smooth block-gauge-equivariant line; selected gap g/(3+4 beta^2). The selected condition is retained. A common kernel for all spinors is not assumed.
* [Block line projection](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/block-line-projection.md): the actual slice density, slow Clifford factor, exact missing-momentum order and full spin-density correction. The new derivatives are taken in this fixed flat slice, not in a substituted orthogonal slice.
* [Smooth spectral-cut frame](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/spectral-cut-frame.md): the unchanged scalar frame and its continuous cut labels. No label derivative is introduced in the effective charge.

The predecessor's [parity coercivity](https://github.com/TheorySwampland/research-atlas-cache/blob/2a2b66ce7cb546243921581aa9c440d8234724f6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-parity-fast-slow-coercivity/work/parity-coercivity.md) supplies the frozen fermion trace-norm bound, complete ground momentum/position moments, and the unprojected quadratic-form inequality with remainder C N^16/s^2. The new argument uses those interfaces as research inputs; it does not independently re-certify them.

The predecessor's [coherent observation](https://github.com/TheorySwampland/research-atlas-cache/blob/2a2b66ce7cb546243921581aa9c440d8234724f6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-parity-fast-slow-coercivity/work/coherent-fast-observation.md) supplies the true averaged fast form, actual line Gram matrix, and the positive s-weighted complementary and mismatch norms. Its discontinuous top projector is not differentiated or inserted into a new source equation.

The [binary physical source](https://github.com/TheorySwampland/research-atlas-cache/blob/386a3fb62ed8ad79b9be146f568d22519fbe0d0f/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-shrinking-tube-charge-source/work/binary-charge-source.md) supplies the same all-sixteen-charge map A_{R,L}, component domains, rank-explicit residual and capture of existing exterior norm. The new map is explicitly f(Delta/theta) P_* A_{R,L}, not a renamed old map.

## New proof mechanism

The frozen line derivative is estimated by differentiating E_v chi=0 and applying the reduced inverse of that gapped frozen oscillator charge. This is not an interacting child's threshold inverse. The derivative of the eliminated momentum stays in its original noncommuting order.

Two distinct uses of the same Clifford covariance fact avoid rank losses. For normalized Clifford generators, the expectation matrix G is positive and satisfies G+G^T=I, hence G<=I. On the actual product ground state this removes the fast-fermion count from the differentiated oscillator column. On a line insertion it removes the slow-coordinate count from the normal derivative. The latter improves both the charge commutator and positive geometric energy: their displayed bounds are C N^7/s and C N^14/s^2, rather than bounds with one additional power of N in the charge norm.

The sixteen-line mismatch is a Hilbert--Schmidt variance. Its derivative therefore has the factor sqrt(Delta). The coherence gate f(Delta/theta) costs theta^(-1/2), with no ambient-coordinate factor in its scalar Clifford symbol.

One fixed selected line is retained for all sixteen equations. Its failure to annihilate the other fast charges is controlled through the true pairwise overlaps and the unprojected fast energy. The exact source has four terms: inherited source, noncommon fast-kernel term, normal derivative coupling, and coherence-gate derivative. None is omitted.

The rank schedule R=N^8 ell_N, theta=1/N, L=16 log N uses the inherited energy budget as C_B(N^(-1)+ell_N^(-2)). It does not replace that budget by O(N^(-1)) before projection. This distinction is what permits the smaller sufficient scale for the changed coefficient.

## Effective connection and domain

The target is the line bundle with its induced Berry connection. The common compressed charges are defined on smooth supported line sections and on the actual graph images covered by the proof. No global phase choice, vanishing Berry curvature, scalar geometric potential, or unmodified child supersymmetry algebra is asserted.

The full slow form decomposes into the compressed-charge form plus a nonnegative normal-derivative term. The latter is bounded explicitly by C N^14/s^2 and included in the final energy estimate.

The slow background support and its ordered gap survive the fast projection. The shrinking fast-coordinate support generally does not. We do not assert that the projected coefficient belongs to the domains of all other original fast charges: only the fast charges applied to the unprojected coefficient are used in the forcing estimate.

The original right Clifford matrices remain unchanged. An admissible spinor basis is fixed on each root axis, independent of the background; its constant orthogonal rotation is undone before stating the original sixteen equations. Thus there is one left source map, not sixteen unrelated coefficient maps.

## External methodological context

A bounded primary-source search was used for context on band projection and induced dynamics. The abstract of Panati, Spohn and Teufel, [Space-Adiabatic Perturbation Theory, math-ph/0201055](https://arxiv.org/abs/math-ph/0201055), describes an isolated-band setting and almost-invariant dynamics. The abstract of Spohn and Teufel, [Adiabatic Decoupling and Time-Dependent Born-Oppenheimer Theory, math-ph/0104024](https://arxiv.org/abs/math-ph/0104024), distinguishes band decoupling from within-band evolution and retains Berry contributions.

Neither theorem is applied here: its global symbol and dynamical hypotheses have not been verified for the present growing-rank BFSS construction. The proofs in this attempt use the stated actual slice, covariance contractions, and product rules directly. No claim of an almost-invariant subspace under a self-adjoint effective Hamiltonian is inferred from methodological similarity.

## Research decision and remaining gap

The discontinuous coherent top projection was not the most economical next object to differentiate. The combination of a smooth variance gate and one already smooth actual line supplies a common source with fully paid derivatives, while retaining the measurable coherent information that had already been proved.

The resulting reduction is a substantive closure of the moving-projection first-order and slow-form interface. It does not solve core versus exterior mass, prove sufficient normalized capture on a hypothetical point sequence, or determine the spectral type of the effective interacting dynamics. Normalizing by an arbitrarily small exterior norm can still spoil the source estimate and is explicitly prohibited in the conclusions.

This batch is forward analytical research. No independent audit was commissioned, and no numerical example, rank scan, or routine executable arithmetic certificate was run. Publication checks concern paths, contents, and the conditional main update only; they are not mathematical certification.
