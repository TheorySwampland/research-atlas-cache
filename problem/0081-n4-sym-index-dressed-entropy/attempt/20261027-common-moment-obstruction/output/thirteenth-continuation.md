# Thirteenth continuation: removing the whole unit pole and identifying macroscopic rank carriers

Date: 2026-10-28. This batch proves unconditional statements about the actual signed coefficient array. The universal dressed coefficient-window entropy identity remains unresolved.

## Main advance

The **entire principal part at the scalar pole x=1** has coefficient norm exp[O(N log N)] on every original scalar/transverse charge prefix of size O(N^2). This includes all N-1 possible polar layers, not only the shallow ones. Therefore it can be removed without changing either original local-window entropy rate.

This closes a specific gap left by batch twelve: at the deepest x=1 polar layers, that batch's effective rank is of order N and its submacroscopic-rank estimate did not apply. The new argument uses the positive pure-scalar reference measure, not positivity of the full index. An r-insertion coefficient of the exact scalar-normalized numerator vanishes to order at least r at x=1; after division it is uniformly bounded on [0,1]. Exact polynomial degree control and Markov's inequality then bound all needed normal derivatives at subquadratic logarithmic cost.

The [full proof](../work/unit-scalar-pole-elimination.md) retains the original SU denominator, its correct order N-1, every source mode, and the physical relation q=xuv/p. No new numerical bound is optimized.

## Finite complete-source rank assembly

The original index also admits the exact identity
\[
 \mathcal I_{SU(N)}=(1-x)\sum_{\ell=0}^{N}
                     \frac{B_\ell(x,u,v,p)}{(x;x)_{N-\ell}}.
\]
The rank-independent kernels are explicit signed combinations of ranks zero through ell. Each original transverse coefficient of B_ell is an **integer polynomial in x**, with all apparent scalar poles canceled; it vanishes below transverse cost ell. The [Newton-rank proof](../work/newton-rank-assembly.md) establishes the identity coefficientwise without an infinite-sector interchange or a saddle assumption.

Removing ell<J_N with J_N=o(N) is entropy-invariant for the entire scalar coefficient array, including regular and polar pieces. A small fixed-fraction version gives the original rates as the limit of the signed macroscopic-sector remainders when that fraction goes to zero. This does not make the individual macroscopic kernels positive or establish their noncancellation.

## Compatibility with the actual lower-bound target

Both removals preserve the positive part of the actual scalar-Gaussian norm pressure uniformly on compact positive-strength/strict-transverse-radius parameter sets. They can be combined, with the overlap explicitly controlled, as
\[
 \widehat R_{N,J}=(1-\operatorname{PP}_{x=1})
 \left(\mathcal I_{SU(N)}-
                \sum_{\ell<J}B_\ell/D_{N-\ell}\right).
\]
For J_N=o(N), this residual has exactly the same original upper and lower window rates and the same positive-part localized pressures. At the strictly positive target from batch nine, its lower-pressure and directional upper-tangent criterion can therefore be applied to this residual instead. The [entropy and norm proof](../work/newton-macroscopic-entropy.md) controls the full weighted coefficient tail, not merely a compact charge window.

The residual has no scalar pole at x=1. Its remaining scalar singularities are nontrivial roots of unity, together with a regular polynomial contribution; the entropy-carrying rank sectors must be macroscopic. This is a direct reduction of the signed problem, not a total-variation reformulation.

## Status and record

The original gravitational entropy is still neither proved nor refuted. The remaining macroscopic signed sum, its nontrivial phases, and the regular part have not been given a matching asymptotic or a target lower bound. No inference from one summand to the whole sum is made.

Proofs, the [source/decision record](../work/newton-unit-pole-source.md), and the updated attempt entry are included. Classical Newton/Euler interpolation and Markov inequalities are credited; the original complete finite-head trace remains the explicit upstream input. No numerical example, old-certificate rerun, formal verification or external independent-review claim accompanies this analytical batch.
