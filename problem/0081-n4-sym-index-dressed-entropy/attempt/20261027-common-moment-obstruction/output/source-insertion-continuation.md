# Extensive regular-source order is necessary for quadratic entropy

Date: 2026-10-28. Analytic source-insertion continuation, developed independently from batch thirteen while numbered continuations fourteen and fifteen were published concurrently. Those reports and their proof files are preserved. The original dressed coefficient-window entropy equality remains unresolved.

## Main result

Keep the pure scalar gas exactly and mark each occurrence of the complete regular source g_m=(1-x^m)h_m in the exponential by one auxiliary factor w. The insertion count r is not Adams degree, physical charge or a new fugacity; w is not Adams-substituted.

For any R_N=o(N^2), the complete sum of insertion orders r<R_N has exp[o(N^2)] absolute coefficient norm on every original quadratic scalar/transverse charge prefix. It can therefore be removed without changing either original all-integer-rank local-window entropy rate. The same removal preserves the positive part of the actual scalar-Gaussian coefficient-norm pressure, uniformly on compact positive-strength/strict-transverse parameter sets. The full charge tail is controlled.

The key majorant retains r! rather than estimating each source order by an unstructured power of N. After transverse-weight optimization, its logarithmic cost on quadratic charge is
\[
 O(N)+O\bigl(r\log(N^2/r)+r\bigr)
\]
for r=o(N^2). Removing a small fixed fraction epsilon of N^2 orders instead has normalized cost O(epsilon log(e/epsilon)), which vanishes as epsilon tends to zero. This is a vanishing-rate theorem, not a new numerical entropy cap.

## Joint rank and source reduction

The factorial bound remains valid inside arbitrary selections of Newton-rank layers, including macroscopic ell. Exact scalar polynomial degree makes Newton inversion cost only O(N log N) additionally at quadratic charge. Complete x=1 principal-part projection has the same added logarithmic cost; its overlap is explicitly retained.

With B_{ell,r} the marked Newton kernels, define
\[
 \mathcal R_{N,J,R}=(1-\operatorname{PP}_{x=1})(1-x)
 \sum_{\ell=J}^{N}\frac{\sum_{r\ge R}B_{\ell,r}}{(x;x)_{N-\ell}}.
\]
For J_N=o(N) and R_N=o(N^2), this residual has the original two local rates and the same positive-part localized pressure envelopes. Equivalently, retain ell>=delta N and r>=epsilon N^2, take the prescribed rank/window limits, and then send both fractions to zero. The rate error vanishes in either order; no monotonicity of signed remainders is assumed.

Thus both low Newton rank and subextensive regular-source count are excluded as sole carriers of positive quadratic entropy. At bounded quadratic transverse charge, every retained extensive order must contain extensively many insertions from a fixed finite set of Adams indices. This is a support constraint, not permission to discard the other source modes.

## Exact retained trace and remaining gap

The established Hall--Littlewood finite-rank formula identifies B_ell(w) with the full singlet exponential times the diagonal trace of the physical power-sum substitution operator on partitions of length ell. At transverse cutoff O(N^2) the symmetric-function space has exp[O(N)] dimension. This is an exact finite signed trace, not a positive decomposition. A large entry, rank layer or insertion coefficient is not a lower bound for the full physical sum.

The concurrent [fourteenth](fourteenth-continuation.md) and [fifteenth](fifteenth-continuation.md) continuations concern exact pole-clearing detectors and their macroscopic scalar width. They remain intact. Source-order subtraction is not such a multiplier and does not contradict that obstruction. Neither a short detector nor a minimal-denominator theorem for the newly source-truncated residual is asserted here.

The doubly macroscopic signed trace has not been evaluated at the gravitational entropy. Nontrivial scalar phases and the regular polynomial part remain. The actual localized-norm lower pressure and independent transverse tangent data are still missing, so the original equality is neither proved nor refuted.

## Record

[Source-order proof](../work/source-insertion-entropy.md) gives the marked index, factorial majorant, window invariance and full Gaussian-tail estimate. [Joint reduction](../work/joint-rank-source-reduction.md) controls arbitrary rank selections, projection overlap, and the finite trace identification. [The source and decision record](../work/source-insertion-source.md) distinguishes imported formulas, new deductions and concurrent work.

No numerical optimization, sampled example, old-certificate rerun, formal verification or external independent review is claimed. Only analytic derivations and their precise scope are recorded. Earlier proof and certificate files are unchanged.
