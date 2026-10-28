# Source and decision record for the scalar detector obstruction

Date: 2026-10-28. Fifteenth continuation of the existing attempt.

## Starting state and scope

The current remote main was read at 520d11a71d31f4ead628c40173cb1fea976e5cc1. It already contained the fourteenth continuation, beyond the last commit summarized in the conversation. That batch proposed a pole-free scalar detector but left its O(N^2) charge-shift width unresolved. This continuation addresses that specific analytic question. Only this attempt is modified.

The original problem remains the universal local-window entropy identity for the already-signed SU(N) coefficients, with all integer ranks taken before shrinking the window. A detector obstruction is not a counterexample to that identity.

## Imported input

The existing [Newton-rank assembly](newton-rank-assembly.md) supplies the exact finite sum, polynomiality of B_ell, and its transverse support. Its underlying finite-head trace remains pinned to the source repository at fa83ee2114784bf15feb4deebdc192b9a7d71d37, file research/n4-sym-index-dressed-entropy/work/scalar-dense-assembly-finite-head-transfer-61.md. These inputs are reused, not claimed as new.

The existing [shallow-layer estimate](cyclotomic-shallow-entropy.md), [unit-pole theorem](unit-scalar-pole-elimination.md), and [Newton entropy comparison](newton-macroscopic-entropy.md) supply the subquadratic coefficient estimates. The new argument explicitly bounds arbitrary-root projections of low Newton layers and their overlaps; it does not assume entropy-invariant projections commute harmlessly.

The exact two-scalar U(N) formula used to prove actual pole persistence is Yasuyuki Hatsuda, *Deformed Schur indices and Macdonald polynomials*, arXiv:2503.03952v1, equations (30)--(35): https://arxiv.org/html/2503.03952v1#S2.SS2 . The primary-source HTML was consulted in this continuation. The paper's formula is specialized to the original coefficient slice, and the SU factor is restored explicitly. The slice is used to prove nonzero formal coefficients, not to claim entropy in an interior charge region.

The q-factorial product and cyclotomic factorization are elementary algebra. Euler's q-sums were already attributed in the Newton note to DLMF 17.5.1 and 17.5.4, https://dlmf.nist.gov/17.5 . No new special-function identity is being attributed to this attempt.

## New deductions

[two-scalar-pole-persistence.md](two-scalar-pole-persistence.md) identifies the Newton kernels on the exact two-scalar slice, proves that every Laurent layer at every nontrivial scalar root is nonzero, and supplies an explicit secondary-root coefficient for those layers. The exceptional double-root case is covered by one symbolic all-rank derivative computation.

[optimal-scalar-detector-width.md](optimal-scalar-detector-width.md) identifies the exact minimal denominator after simultaneous low Newton, unit-pole and low-effective-rank polar removal. It proves that any nonzero finite Laurent-polynomial multiplier clearing that denominator must have scalar width at least (N-r-1)(N-r-2)/2, even if it also mixes the other physical charges. The bound is attained. The attaining multiplier has norm (N-r-1)! but retains a macroscopic scalar footprint at N^2 exponential accuracy.

The same note proves local-window and positive-part Gaussian-pressure invariance of the combined removal, with the overlap terms included. It gives the exact Gaussian recentering formula showing what a polynomial-detector lower bound would actually recover.

## Correction and research choice

The equality ||D_m||_1=2^(m-1) in the fourteenth report is replaced by <=. Its stated safe coefficient-transfer inequality survives unchanged. No other old proof or certificate is rerun or altered.

The search for a universal short-shift **exact multiplicative pole clearer** is now closed within the proved class: the obstruction follows from actual complete-source poles, not from a poor choice of numerator. Further lower-bound work should retain the macroscopic signed polar/regular assembly, or use a different local functional whose approximation and complementary contribution are controlled. Charge-specific detectors, differential operations, and approximate filters are not ruled out by this theorem, but no such construction is claimed here.

There was no numerical cap optimization, sampled-rank experiment, previous-certificate rerun, or separately commissioned independent review. The proof is an analytic research derivation; it is not presented as formally verified. No subagent work is claimed. The target signed lower pressure, directional tangent control, and full gravitational entropy identity remain unproved.
