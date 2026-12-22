# Fifth-continuation source and limitation record

Date: 2026-10-28.

The writable repository is `TheorySwampland/research-atlas-cache`; the source repository `TheorySwampland/n4-sym-superconformal-index` remains read-only. The target main read at the start was `b389d0bec685a06896595bb4606e23d461e94962`. This attempt alone is modified. `problem.md` and other attempts are untouched. Publication must use the then-current main with a non-forced expected-head update.

## Pinned input

The original physical source is frozen at `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. The exact finite-rank signed-contour inequality, including its SU scalar, pole-free homotopy, collision and Jacobian treatment, is in that source's `work/one-nome-adaptive-signed-cycle-58.md`, equations (16)--(26), blob `35acae0998212aad2dadde8218808390ef80d420`. Its needed finite-rank derivation was read again for this batch.

The previous attempt's `work/fiber-pressure-rigidity.md` is the structural predecessor. The present dual proof is given independently and only uses positivity of the higher-mode penalty, complete source summability and actual circle probability measures. The previous numerical outputs are not taken as substitutes for a new computation: `fiber_dual_certificate.py` recomputes source intervals through mode 257.

The unchanged dependency `script/interval_source.py` has Git blob `7be943f4efc8f73c3e5f65f1ded611ee917719e3`. Its local copy was checked byte-for-byte by Git blob hashing before execution, and the new verifier repeats that check. It uses 120-bit outward dyadic arithmetic and exact rational Taylor remainders. The source's four independent phase directions and dependent $q=x_1x_2x_3/p$ are retained.

## Primary mathematical context

General moment/nonnegative-polynomial duality is discussed by Jiawang Nie, *Linear Optimization with Cones of Moments and Nonnegative Polynomials*, arXiv:1305.2970, introduction and moment-cone formulation: https://arxiv.org/abs/1305.2970 . The trigonometric/Toeplitz relation is discussed by Zai Yang and Lihua Xie, *Frequency-Selective Vandermonde Decomposition of Toeplitz Matrices with Applications*, arXiv:1605.02431, introduction: https://arxiv.org/abs/1605.02431 . These primary texts were opened as background. The specific quadratic dual formula, all-mode square completion, high-energy force bound and physical numerical constants are derived and certified in this attempt, not attributed to those papers. The certificate does not invoke a black-box semidefinite solver theorem.

## Discovery and rejected shortcut

Bounded NumPy/SciPy quadratic optimization generated 23 degree-48 candidate duals at first-moment values 0.87 through 0.98, with a 1025-point angular constraint grid. A separate finite positive Jackson-mixture search generated the 93 retained integer weights. Solver statuses and floating values were not used as proofs: the stored integer candidates are re-certified independently. The discovery program is preserved separately.

Pointwise positivity on the discovery grid is insufficient. The final verifier repairs every polynomial with a rigorous second-derivative interpolation allowance before using its dual value. Likewise an atomic circle quadrature would have infinite negative Haar energy; the lower-bound witness is the explicit nonnegative degree-254 density, not its underlying atomic centers.

An attempted 512-mode run of the existing interval source routine encountered interval wrapping and a zero-containing denominator enclosure. This was an arithmetic enclosure failure, not a demonstrated physical pole. The final verifier uses its checked 257-mode range and proves all later source and force bounds analytically. No uncertain tail is silently removed.

## Scope

Only the same four-angle physical phase box is certified. The new real-pressure lower bound is not a signed-index lower bound. The finite-rank signed bound preserves the full source and SU factor but does not cross the gravitational canonical target or improve the all-phase coefficient benchmark. The original local coefficient-window proposition remains unresolved. No independent external review is claimed.
