# Seventh-continuation source and failure record

Date: 2026-10-28. Initial target main: f84483b43449090d79777cc0af7d8883d6edf6d4. The source is read-only at fa83ee2114784bf15feb4deebdc192b9a7d71d37. Only this attempt may be modified; the problem statement and other attempts remain unchanged.

## Dependency

The existing work/projected-contour.md was read, including its entire finite-rank transfer. Its graph homotopy, U/SU normalization and exact Haar/Weyl inequality remain the analytic framework. The new step and larger phase box are rechecked directly. The new signed Hessian, resummed exponential remainder, weighted distance-two estimate and quartic smoothing constant are derived in work/signed-curvature-contour.md.

The prior full convex-dual square-completion identity is reused from work/fiber-dual-force.md. Thirteen candidates are selected from the existing degree-48 integer data and saved separately. Their positivity is re-certified; no solver status is inherited. All physical weights are recomputed on the enlarged box.

The unchanged script/interval_source.py has Git blob 7be943f4efc8f73c3e5f65f1ded611ee917719e3, verified before execution. Its exact dyadic primitives and center exponential enclosure are reused. For the extended source head, binary powers and the balanced numerator avoid interval wrapping and cancellation. The new verifier and data hashes are recorded in its output.

The earlier positive real-pressure witness is not needed for the new canonical bound and is not claimed to hold unchanged on the larger phase box. No coefficient-window transfer or global phase cover is inferred.

## Verification and failure

The signed-curvature verifier and the separate Gaussian-rational regression both completed with PASS. The latter checks 60 finite fixtures, including 30 real-first-moment fixtures; it is a regression, not a general proof or external independent review.

Bounded floating exploration compared a third-derivative Lagrange remainder with the exact exponential-series tail. The first overestimated larger steps; the resummed tail was more useful. These floating values enter no proof and are not claims of global optimality.

Two implementation failures were detected and corrected before the final run. Extending the old repeated-center complex recurrence to 1024 modes made interval rectangles too wide, so the extended head now uses direct binary powers. A fixed $10^{-12}$ absolute upper-square-root rounding floor made exponentially tiny source coefficients artificially large after the tilt; the final code instead uses rational endpoint squares, $10^{-40}$ square-root resolution and the proved complete geometric bound. Neither issue invalidates the old certificate at its original cutoff. The initial enlarged-box Hessian row bound of 30 failed (a row exceeded 34); the final independently verified bound is 36.

## External context check

A targeted primary-source check inspected the abstract and revision record of [Residue sums for superconformal indices, arXiv:2511.10732v4](https://arxiv.org/abs/2511.10732v4), revised 2026-03-23. It describes residue formulas primarily for SU(2), with a higher-rank discussion and an SU(3) Macdonald evaluation. No result from that paper is used as a proof input here; no exhaustive literature audit or resolution of the present universal large-rank window proposition is claimed from this abstract check.
