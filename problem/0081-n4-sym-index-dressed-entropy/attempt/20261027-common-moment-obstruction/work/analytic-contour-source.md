# Analytic continuation: source and boundary record

Date: 2026-10-28. Eighth batch of the existing attempt.

## Scope

The task is the universal local-window equality for the exact signed SU(N) coefficients, as fixed in [problem.md](../../../problem.md). The summands are absolute values of already-signed coefficients, the rank limit runs through all integers, and the charge window shrinks only afterward. A numerical upper bound on a local canonical phase box does not establish that proposition.

Owner's current instruction is to prioritize an analytic solution rather than pursue numerical bounds. Accordingly this batch studies the exact finite-displacement energy and its analytic optimization structure. No old numerical input enters the new theorems.

The target was first read at `849c61edd004718203a1bf4169d22a1facb213b1`. The source main was checked again and remains `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. Only the existing attempt directory is written. Publication is based on a fresh target head with an expected-head check.

## Inherited input

The following source files are pinned to the unchanged source commit:

- [Original input](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/input/81-n4-sym-index-dressed-entropy.md): the exact index, charge quotient, convergence chamber and target window.
- [Envelope](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/envelope.md), blob `46d3b0005af9b56fedb252a7eadf427e3627b47d`: exact support, positive grading and coefficient majorant. It already gives the exposed-point criterion and quadratic localization; those are not new results of this batch.
- [Canonical norm](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/toeplitz-norm.md), blob `51f3b2cb9c3178938b7887754135bc007c12561e`: norm equivalence and its limitation at unexposed dressed plateaux. No converse reconstruction of those plateaux is assumed.
- [Strict-modulus canonical implication](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/strict-modulus-canonical-equivalence-57.md): distinguishes consequences of the universal window assertion from a proof of it.
- [Actual adaptive cycle](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/one-nome-adaptive-signed-cycle-58.md), blob `35acae0998212aad2dadde8218808390ef80d420`: full SU normalization, exact pair factor, collective homology and the distinction between the Fourier tube and the larger pole-free domain.
- [Common-moment hierarchy](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-common-moment-hierarchy-65.md), blob `e3548b054747e2d26956b43d6cb1734a10ccbbba`: the truncated trigonometric moment cone. Its numerical hierarchy is not used in the present proof.

Within this attempt, [projected-contour.md](projected-contour.md) supplies the previously introduced first-harmonic graph. [equilibrium-density.md](equilibrium-density.md) supplies a useful generating-function pattern for the undeformed real energy. The new note re-derives the potential and loop equation for the exact deformed kernel; it does not apply that old density formula unchanged to a different extremizer.

## New analytic content

The new result is the exact smooth-kernel decomposition of the finite-displacement collective graph; its full-phase, finite-rank transfer with the empirical graph parameter smoothed correctly; a matching uniform total-variation pressure limit; a finite-rank convexification of the analytic pair perturbation; a unique fiber optimizer and attained differentiable convex dual; and the correct self-consistent density equation for that optimizer.

The framework retains every physical source mode. A finite number of moments is used only to isolate nonconvexity, not to replace the index by a finite-mode model. The profile still contains an infinite-dimensional convex minimization and is not claimed to have been evaluated.

## Proof boundary and discarded inference

A small-step extension of the old energy-minus-force theorem would still leave a Taylor remainder as part of the leading variational estimate. This batch instead keeps the exact kernel; the old force constant is not optimized.

The larger pole-free elliptic-product domain cannot simply be substituted for the Fourier tube: vector zeros can create additional logarithmic singularities on a deformed pair domain. The real-analytic perturbation and finite-codimension convexification proof needs a separate treatment there.

The pressure limit proved here is for total variation after a specified homologous graph deformation. It is not a lower bound for the signed index, a proof that a formal saddle contributes, or a new local coefficient lower rate. Full phase coverage of a structural theorem must not be reported as full phase coverage of an evaluated gravitational inequality.

There is no new arithmetic PASS claim, no source truncation experiment and no independent peer-review claim in this analytic batch. Earlier proof and certificate files remain unchanged.
