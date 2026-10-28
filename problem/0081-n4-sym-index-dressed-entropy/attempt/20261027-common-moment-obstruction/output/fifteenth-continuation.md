# Fifteenth continuation: exact pole persistence and a sharp locality obstruction

Date: 2026-10-28. The original universal dressed coefficient-window entropy identity remains unresolved. This batch settles the proposed short-shift exact pole-clearing route rather than optimizing another numerical bound.

## Main result

Every Laurent layer at every **nontrivial scalar root** of the complete Newton remainder is nonzero as an original transverse formal series. An exact two-scalar specialization of the physical index proves this: each nonexceptional layer has an explicitly nonzero secondary-root residue. The proof includes all ranks and treats the remaining exceptional case symbolically. Nonvanishing is not asserted to imply positive entropy.

This permits a sharp denominator theorem. Start with the exact index, remove the low Newton sectors ell<J, the entire x=1 principal part, and all nontrivial-root layers of effective rank at most r, where 0<=J<=r<=N-2. The resulting signed array S has **minimal** scalar denominator
\[
 E_{N-r-1}(x)=\prod_{a=2}^{N-r-1}(1+x+\cdots+x^{a-1}).
\]
For r=o(N), the combined removal preserves both original local-window rates and both positive-part scalar-Gaussian pressure envelopes; the overlap terms are included in the proof.

Any nonzero finite Laurent-polynomial insertion W clearing all scalar poles of this complete residual must therefore satisfy
\[
 \boxed{\quad
 E_{N-r-1}\mid W,\qquad
 \operatorname{width}_x W\ge
 \frac{(N-r-1)(N-r-2)}2.
 \quad}
\]
The bound is attained. It remains valid when W mixes the other three original charge labels. Consequently, after every submacroscopic effective-rank cutoff covered by the proved entropy-invariance theorem, the minimum scalar stencil width is (1/2+o(1))N^2, not o(N^2). Achieving a subquadratic width by this removal would require r/N to approach one, outside the established negligible-entropy regime.

## Why a small coefficient norm does not solve localization

The optimal multiplier is a q-factorial with positive coefficients and exact coefficient norm (N-r-1)!. This has subquadratic logarithm, but every scalar shift across its full interval has weight at least the reciprocal factorial after normalization. None is exponentially suppressed at the N^2 scale.

Its action on the actual scalar-Gaussian filter is an exact sum of recentered filters. A lower bound for the pole-free polynomial norm can transfer only to some scalar center in an interval whose width approaches 1/2, not automatically to the target center. This closes the specific gap left in the fourteenth report: its macroscopic footprint is intrinsic to universal exact multiplicative pole clearing, not an inefficient denominator choice.

## Scope and record

The [pole-persistence proof](../work/two-scalar-pole-persistence.md), [sharp detector theorem and entropy transfer](../work/optimal-scalar-detector-width.md), and [source/decision record](../work/scalar-detector-source.md) contain the complete analytic derivation. The two-scalar U(N) formula is explicitly credited to Hatsuda; the new conclusions concern the fully assembled Newton kernels, all-depth root persistence, combined entropy-safe removal and sharp detector width.

One normalization statement in the [fourteenth report](fourteenth-continuation.md) is corrected from ||D_m||_1=2^(m-1) to <=. Its safe transfer bound is unchanged. The earlier analytical estimates are reused without numerical reruns or a separate independent review. No example calculation or decimal pressure optimization is used.

The theorem does not rule out detectors that retain poles, charge-specific arguments, differential operations or controlled approximate filters. It also supplies no target signed lower bound. The remaining physical task is the cancellation-sensitive asymptotic of the macroscopic polar/regular assembly, together with the original transverse-charge localization. The original entropy identity is neither proved nor refuted.
