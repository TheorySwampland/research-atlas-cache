# Status

**State:** open; exact algebraic reduction completed, source-weighted estimate not proved.

## Established in this attempt

1. For two FK cut-trace maps \(L_\alpha,L_\gamma\), the relation tensor factors exactly into common three-party bits and two sets of exclusive wires.
2. Its Euclidean spectral price is
   \[
   H_{\alpha\gamma}
   =\ell(r_\alpha+r_\gamma-\tfrac12c_{\alpha\gamma})
   \]
   for an equilateral placement.
3. The old second-moment factor \(2^{c_{\alpha\gamma}}\) is exactly an exponential of the corresponding price deficit.
4. A three-map non-distributive example has zero pairwise row-space intersections but a nonzero Fourier-shared three-party diagonal price. Higher-order cut dependencies are not determined by pairwise intersections.
5. The abstract four-region quotient \(C_4\) has a one-bit GHZ tensor of price \(2R\). A physical macroscopic cycle gives the same order-\(R\) restriction without changing the edge-party placement.
6. The full FK cycle-space tensor has a local parity-network representation of price at most \(|E(K)|=O(R^3)\). This only bounds the number of vertex-disjoint macroscopic cycles by \(O(R^2)\).

## Not established

- No source-weighted \(O(R)\) upper price bound for the source-relevant macroscopic cycle quotient.
- No uniform source-weighted bound on the price deficit or on \(D(K_r,K_b)\).
- No lower bound on affine compatibility under the original FK law.
- No critical-scale positive lower bound for the switching connection probability.
- No non-Gaussian subsequence yet.

## Next step

Seek a source-aware compression of the cycle-space tensor that removes local cycle degrees of freedom while retaining the original affine source paths and source normalizers. The first target is an \(O(R)\) price upper bound on a positive source-weighted set of FK records. If this cannot beat the \(O(R^3)\) local parity-network budget, the four-region quotient route does not close the problem.

## Decision rule

Continue only if the graph-price upper bound yields a scale-uniform bound on the macroscopic parity rank or on the relevant exponential price deficit. An identity, a reformulation of \(D\), or a bound growing like a positive power of \(R\) is not progress toward the non-Gaussianity target.
