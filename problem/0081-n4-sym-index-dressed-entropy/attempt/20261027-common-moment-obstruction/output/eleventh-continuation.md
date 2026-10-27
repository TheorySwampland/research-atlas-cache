# Eleventh continuation: separating signed coefficient packets

Date: 2026-10-28. The original universal dressed coefficient-window entropy assertion remains unresolved. This batch turns to the signed lower-bound problem rather than refining a total-variation upper cap.

## Analytic result

A finite set of distinct original four-charge characters can be separated by explicit polynomial combinations of neighboring coefficients. If the complete local coefficient expansion has such packets, an adequately controlled remainder, and a nonzero packet of the target exponential size, then their rank-dependent relative phases cannot cancel that rate out of the prescribed local window. No strict single-saddle dominance or Diophantine assumption on an oscillatory phase is required.

The extraction is exact algebra at finite rank. For distinct multiplier vectors zeta_j, a polynomial Q_r of total degree at most J-1 satisfies Q_r(zeta_j)=delta_rj. Its coefficient norm has an explicit product bound in the node separations. Therefore
\[
 \max_{|k|_1\le J-1}|c_N(a_N+k)|
 \ge |A_{r,N}|/\|Q_r\|_1-\max_k|R_N(k)|.
\]
Uniformly separated finite clusters need only an error o(max_j |A_j|). Growing or colliding clusters need the stronger stated error-versus-inverse-interpolation condition. A finite Hermite version treats actual polynomial charge jets; it does not create such jets when an entire cluster cancels.

For a conjugate pair with a nonreal multiplier in any original coordinate, two neighboring charge values already prevent the central cosine from destroying the window rate. The central coefficient itself may vanish on infinitely many ranks. The theorem retains all integer ranks because the neighboring value selected by the window may depend on N.

## Exact connection to the missing norm lower bound

The detector is precisely a Laurent insertion into the original four-variable Cauchy integral:
\[
 \mathfrak D_{N,a}[Q]=[X^a]Q(X^{-1})\mathcal I_N(X)
 =\sum_kq_kc_N(a+k),\qquad q=x_1x_2x_3/p.
\]
It preserves the original SU normalization and all internal coefficient cancellations. A finite weighted Cauchy--Schwarz inequality gives an unconditional lower certificate for the scalar-Gaussian norm:
\[
 Z_{N,\tau}(u,\lambda)\ge
 \frac{|\mathfrak D_{N,a}[Q]|^2}
 {\sum_k|q_k|^2\exp\{2\lambda\cdot(a+k)_\perp+
                  2\tau(a_1+k_1-N^2u)^2/N^2\}}.
\]
Subquadratic shifts and subexponential detector norms have no N²-scale cost. At the supported dressed ray, an actual inserted coefficient lower rate pi*sqrt(15)/2 would give the required mixed-norm lower rate pi*sqrt(15)/10 for every fixed positive Gaussian strength. The ninth continuation's directional upper conditions would still be required for equality.

## What is not proved

No complete physical saddle expansion, contributing saddle amplitude, or inserted-integral lower rate at the target is established in this batch. The theorem is a mechanism for extracting such an amplitude once the complete signed expansion and its remainder are controlled.

The separation label is the original four-variable fugacity, not an arbitrary Bethe-solution label or a logarithm lift. Contributions sharing the same physical fugacity must first be assembled with their signs. Their cancellation, original-cycle incidence, and the uncomputed complementary contribution are not eliminated by this result. Gauge total variation cannot provide the missing lower input.

## Record

- [Charge-stencil theorem](../work/charge-stencil-noncancellation.md): exact multivariate detector, quantitative remainder condition, all-rank window transfer, conjugate interference and finite confluence.
- [Original-index and norm connection](../work/coefficient-detector-lower-bound.md): exact Laurent insertion, weighted lower bound, and the explicitly conditional saddle application.
- [Source and decision record](../work/charge-stencil-source.md): inherited inputs, standard interpolation provenance, and remaining physical obligations.

No numerical bound, sampled example, previous-certificate rerun, or external independent review is claimed. The derivation is analytic and awaits any separately commissioned review. The next physical target is a nonzero fully assembled same-fugacity cluster with an insertion-uniform remainder, rather than another decimal improvement of a local total-variation bound.
