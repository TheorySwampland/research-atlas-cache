# Source and scope ledger

## Destination and version

This attempt is confined to

`problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-parity-fast-slow-coercivity/`.

At the start, the cache main was the preceding same-problem commit `386a3fb62ed8ad79b9be146f568d22519fbe0d0f`. The original source main was checked and remains `104716666422a5bb310d009b335baf713fea58a5`. Only the same original research unit and preceding attempts for problem 0070 are used. Older attempts and the original source repository are read only. Publication writes only this new directory and preserves the current main tree, including concurrent work.

The problem remains the existence of strictly increasing ranks N_j>=3 and exact positive square-integrable eigenvalues epsilon_j of the specified relative SU(N) BFSS realization such that 2N_j epsilon_j tends to a finite strictly positive value. No preferred rotation sector, parity, boundary condition, or mass deformation has been added.

## Input ledger

All original-source links below are pinned to the same commit.

1. [Ordered frozen fast charge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/block-fast-line.md): the exact missing-momentum order, selected-spinor oscillator inverse, unique definite-parity ground line, and gap g/(3+4 beta^2). The new proof explicitly retains the missing momentum in the inverse-symbol inequality before using it on the ground line. It does not assume one common frozen zero line for all charges.
2. [Exact block-line projection](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/block-line-projection.md): the flat slice, true decomposition Q=E+D+R, spin-density cancellation, and the one-spin-component Clifford-Casimir identity in equation (19). The complete remainder R is retained through the preceding first-order estimate.
3. [Ordered root partition](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/root-partition.md): the axis support ||X_e||>=r/4, ordered gap, actual binary geometry, inclusion of relative centers, and the older sufficient R>>N^(23/2) separated-energy scale.
4. [Smooth spectral-cut frame](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/spectral-cut-frame.md): the actual continuous-label Parseval frame, smoothness through internal collisions, and its square-summed derivative budget. It is already part of the predecessor's source map and is not changed.
5. [Moving block energy](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/moving-block.md): the older physical comparison and flat canonical interpretation. Its large-radius smallness estimate is not an assumption of the new coercivity. Its component-domain and core-exhaustion use in the predecessor remains part of the domain interface.
6. [Binary charge source at 386a3fb62ed8ad79b9be146f568d22519fbe0d0f](https://github.com/TheorySwampland/research-atlas-cache/blob/386a3fb62ed8ad79b9be146f568d22519fbe0d0f/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-shrinking-tube-charge-source/work/binary-charge-source.md): the exact map A_{R,L}, all-sixteen first-order defect, capture of existing exterior norm, and the actual fast/slow component domains. Its shrinking gate and operator order are unchanged.

The preceding global quartic and derivative observation enters only through that binary-source theorem. The new frozen coercivity itself needs neither a low spectral input nor a radius moment, and uses no intrinsic threshold inverse or fixed-rank primitive calibration.

## New mechanism and its technical boundary

The exact anticommutator of E with D contains no slow derivative: only slow derivatives of the coefficients of E survive. Every surviving term is odd in fast fermion parity. This makes P G P=0 on a selected definite-parity frozen line. The projection is used only inside a fixed-b fiber pairing; it is never commuted with D.

A contracted Clifford-Casimir column bounds the derivative of the noncommuting missing momentum. The proof realizes contraction of only the fast Clifford coefficient by an orthogonal dilation and a unital completely positive conditional expectation, then applies Kadison's inequality. It does not assume that the contracted Clifford variables obey the original CAR.

The oscillator multiplier is estimated by the trace norm of its phase commutator, using the actual Hilbert--Schmidt adjoint Casimir. The sixteen-charge scalar average has no momentum-curvature cross term. An individual selected oscillator generally does, so the larger selected ground-line moment estimate is explicitly retained. Combining these two different estimates with the frozen gap yields the N^16/s^2 remainder rather than an unabsorbed inverse-square-root radius error.

On the real physical source, the resulting slow-energy coefficient remains one. The application is made before a moving projection. It gives separated energy and line norm concentration at R>>N^(17/2), not an effective Hamiltonian on the projected line.

The sixteen-ground-line average B(b) supplies an additional nonnegative mismatch barrier. Its trace and purity are taken on the fast fiber only; arbitrary slow multiplicities are spectators. The coherent top line need not be Gaussian and need not annihilate all charges. Its norm capture is an observation estimate; no derivative estimate for it is asserted.

## External context

A focused primary-literature search located A. Konechny, [On Asymptotic Hamiltonian for SU(N) Matrix Theory, hep-th/9805046](https://arxiv.org/abs/hep-th/9805046). Its abstract and introductory discussion concern a leading large-separation generalized Born--Oppenheimer calculation in flat-direction variables. That asymptotic result is contextual only. No effective free Hamiltonian, uniform growing-rank error, or spectral conclusion is imported from it. The present finite-rank form estimates are derived from the displayed exact slice and Clifford identities.

## Status and remaining target

The new statements are forward research derivations, with their inherited analytic and domain interfaces stated explicitly. No separate independent audit, numerical example, rank scan, or executable arithmetic certificate was commissioned. Publication checks concern the commit and file destination, not mathematical certification. No delegation or independent team review is claimed for this continuation.

The unresolved issue is no longer mere cancellation of the retained binary E+D sum at the stated scale. It is whether a hypothetical massive point state carries usable exterior mass, and whether its concentrated moving fast component admits a controlled slow equation with the actual connection and source. Bounds on the unprojected slow form do not justify replacing it by the slow form after P_coh. The exact finite-mass point-spectrum target remains open.
