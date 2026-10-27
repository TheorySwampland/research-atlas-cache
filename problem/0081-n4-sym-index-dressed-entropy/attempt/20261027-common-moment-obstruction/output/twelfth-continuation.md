# Twelfth continuation: exact rank descent and entropy-invariant pole removal

Date: 2026-10-28. The original universal dressed coefficient-window entropy equality remains unresolved. This batch establishes an unconditional reduction for explicit parts of the **actual signed coefficient array**, rather than another numerical contour-pressure bound.

## Exact rank identity

Let $\mathscr P_N=\prod_{j=2}^N(1-x^j)\mathcal I_{SU(N)}$ be the complete scalar-normalized numerator. At each original transverse degree cutoff $K$, its rank dependence is a polynomial in $x^N$ of degree at most $K$. Consequently
\[
(1-x^k)^j\mid\Delta_k^j\mathscr P_N,
\qquad \Delta_k\mathscr P_N=\mathscr P_{N+k}-\mathscr P_N.
\]
For $N=qk+r$, its normal jet of depth $s$ at a primitive $k$th root is determined exactly by ranks no larger than $r+ks$. No source mode, string composition or SU factor is removed before this identity.

The fully assembled leading scalar pole is evaluated explicitly. In the coordinate $z=1-x/\zeta$, for $k\ge2$,
\[
[z^{-q}]\mathcal I_{SU(N)}(\zeta(1-z))
=\frac{\mathcal I_r^{\mathrm{ext}}(\zeta)}{q!k^{2q}},
\]
where rank zero is the explicit algebraic factor $(1-\zeta)\operatorname{PE}[-g](\zeta)$ and rank one is one. At $x=1$, the leading SU pole has order $N-1$ and coefficient $1/N!$ with no transverse charged content.

## Completed entropy reduction

Retaining the pure scalar integral exactly gives an analytic coefficient bound whose exponential cost is
\[
O\!\left(R\log[(R+2)(K+1)]+R^{2/3}(K+1)^{2/3}\right)
\]
for normalized rank at most $R$. Combined with the exact jet identity and the original scalar denominator, this proves:

For original scalar and transverse degrees $O(N^2)$, the top $s+1$ Laurent layers at a scalar root have zero $N^2$ entropy whenever their effective rank
\[
R=\max\{2,N\bmod k+ks\}=o(N).
\]
This includes any sublinear number of leading layers at a fixed root of unity. Roots and depths may vary with rank subject to the same uniform effective-rank condition.

More strongly, **removing an entire collection of these completed polar packets leaves both original local window rates $s_-$ and $s_+$ unchanged**. All possible scalar roots number only polynomially in rank. The error has subquadratic logarithm on each fixed intensive window, so the proof preserves all integer ranks, the added one, and the subsequent shrinking-window limit.

## Physical interpretation and remaining task

The leading scalar-pole cluster is genuinely nonzero as a complete formal series, but in the stated regime it cannot provide the positive dressed-entropy lower bound. The new result excludes that approximation and transfers the full entropy problem exactly to the residual array.

What remains includes principal layers with **macroscopic effective rank** (which can arise from the rank remainder as well as the normal depth) and the regular polynomial part of the scalar rational function. Their signed asymptotics and the scalar-Gaussian norm's required lower pressure and tangent conditions are not established. This is not a counterexample to the original entropy conjecture.

## Record

The [rank-descent proof](../work/cyclotomic-rank-descent.md), [zero-entropy and rate-invariance proof](../work/cyclotomic-shallow-entropy.md), and [source/decision record](../work/cyclotomic-source.md) contain the derivation and its limits. The sole nontrivial imported algebraic input is the pinned upstream complete finite-head trace; the new rank and asymptotic deductions are proved in these notes.

No numerical bound optimization, example calculation, old-certificate rerun, formal verification, or external independent-review claim accompanies this batch. Earlier proof and certificate files remain unchanged.
