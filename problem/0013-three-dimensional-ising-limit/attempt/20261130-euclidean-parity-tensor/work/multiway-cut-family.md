# Multiway cut families: target estimate and failure tests

## 1. Proposed use of the Euclidean geometry

For a finite source record, place the input party and all candidate-cut parties in one Hilbert spectral space. The Hilbert-space theorem allows a common isometry-invariant price system; a regular simplex placement gives every pair of cut parties the same nondegenerate triangle geometry with the input.

The two-cut identity (2.2) then assigns a common geometric quantity to each pair:
\[
H_{\alpha\gamma}
=\ell\left(r_\alpha+r_\gamma-\frac12c_{\alpha\gamma}\right).
\]
The second-moment denominator can be rewritten exactly as
\[
D(K_r,K_b)=
\sum_{\alpha,\gamma}\nu_\alpha\nu_\gamma I_{\alpha\gamma}
2^{\,2(r_\alpha+r_\gamma)-2H_{\alpha\gamma}/\ell}.
\tag{1.1}
\]
This suggests a route different from counting geometric exits or estimating one collision point: control the exponential price deficit for the *whole source-weighted family* of cut maps.

For three or more cuts, \(T_{\mathcal A}\) contains higher-order linear dependencies not determined by the pairwise values \(c_{\alpha\gamma}\). The example in (2.4) shows that these dependencies have a nonzero Euclidean price even when all pairwise intersections vanish. A higher-moment version of the cut certificate should therefore be formulated using the full relation tensor, not only pairwise row-space intersections.

## 2. The missing Ising estimate

A sufficient next lemma would be a source-scale-uniform bound
\[
\boxed{
\sup_{R\in\mathcal R}
\mathbb E_{\widehat{\mathbb P}_R}
\left[
\sum_{\alpha,\gamma}
\nu_\alpha\nu_\gamma I_{\alpha\gamma}
2^{\,2(r_\alpha+r_\gamma)-2H_{\alpha\gamma}/\ell}
\right]\le C<\infty,
}
\tag{2.1}
\]
where:

- \(\widehat{\mathbb P}_R\) is exactly the original four-source FK law, including its \(G(a,c)G(b,d)\) bias and the original normalizers;
- the source profiles, positive near/far ratio, and cut prior are fixed;
- the cuts remain a positive macroscopic distance from the four source supports;
- \(\mathcal R\) is an unbounded sequence of exact-critical scales;
- no conditioning on a successful match and no deletion of source mass is permitted.

By the existing second-moment identity, (2.1) would give a constant lower bound on the probability of at least one compatible cut pair. The original switching identity would then give \(\limsup B_R>0\).

Equation (2.1) is not a new estimate: by (2.2) it is exactly the old denominator \(D\). The research content must be an independent geometric or combinatorial upper bound on the price deficit, or a multiway replacement that controls the relevant higher moments.

## 3. A concrete intermediate target

For a family \(\mathcal A\) of candidate cuts, derive an upper bound on the Euclidean price of its relation tensor from the actual embedded FK graph, while retaining all external source labels. Combine that upper bound with the restriction lower bounds (2.3) and the group-relation witnesses (2.4). The desired output is a bound on the number of independent parity channels that can be shared by several geometrically separated cuts.

The first test case should be four cuts forming the interfaces of a partition into four macroscopic regions. The cycle-space boundary identity gives a linear relation among the four interface traces (each physical interface is counted twice). The resulting even-parity relation tensor is Fourier-equivalent to a four-party diagonal tensor. Its price is
\[
W(\operatorname{conv}\{x_1,x_2,x_3,x_4\})\,m
\]
for an \(m\)-bit common quotient. Determine whether the FK source graph gives a competing upper bound on this same price that is uniform in \(R\).

A useful result must preserve the actual affine offsets as well as the linear trace maps. The price is insensitive to offsets, so any final argument must separately prove a source-weighted compatibility estimate or retain the compatibility indicator throughout.

## 4. Failure tests that must be passed

1. **Weak-coupling test.** A nonzero algebraic relation tensor can retain the same price while a physical connection probability tends to zero. Therefore no price statement alone may be reported as a probability lower bound.
2. **Comb-support test.** Opposite cubic-comb FK supports can have identical vertex sets and overlapping macroscopic convex hulls while odd meeting/direct adjacency is only \(O_f(N^{-2})\). Do not infer a parity match from FK overlap or mean-width overlap.
3. **Source-weight test.** Any restriction to a favorable submeasure must pay its original source-normalizer fraction. Do not replace the original law by a conditioned law.
4. **Thickness test.** The existing native thick-window calculation has a paid first moment only of order \(R^{-1}\) and an off-layer comparison-diagram cost of order \(\log R\) on the bounded-height branch. Do not repackage that estimate as a constant intersection bound.
5. **Gaussian-mixture test.** A nonzero conditional/posterior tensor discrepancy is not by itself a nonzero marginal Binder deficit. The argument must return to the original four-source switching identity or the original Binder quantity.

## 5. Current assessment

The Euclidean tensor theory supplies a new exact invariant for the linear part of the cut-routing problem and a way to expose higher-order dependencies among cuts. It has not yet supplied the missing FK average, a bound on the affine compatibility probability, or a positive Binder floor.

The next productive calculation is to derive the four-interface relation tensor and its exact rank/price decomposition for a finite partitioned graph, then seek an FK-graph upper bound on the same price. If the best upper bound is of order \(R^2\) or \(R^3\) while the mean-width lower bound is only order \(R\), this route does not close the required constant-probability estimate and should be stopped or redesigned rather than dressed up as progress.

## Read-only inputs

- https://github.com/ACACIA0047/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/shared-parity-routing.md
- https://github.com/ACACIA0047/ising-model-cache/blob/main/research/critical-3d-ising-non-gaussian-tangent/work/native-thick-overlap.md
- https://github.com/ACACIA0047/ising-model-cache/blob/main/research/critical-3d-ising-spde/work/radial-replica-tensor.md
- https://github.com/ACACIA0047/ising-model-cache/blob/main/research/critical-3d-ising-ope-scale/work/shared-mass-cancellation.md
