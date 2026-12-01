# Status

**State:** open; exploratory reduction completed, target estimate not proved.

## Established in this attempt

1. For two FK cut-trace maps \(L_\alpha,L_\gamma\), the relation tensor factors exactly into common three-party bits and two sets of exclusive wires.
2. Its Euclidean spectral price is
   \[
   H_{\alpha\gamma}
   =\ell(r_\alpha+r_\gamma-\tfrac12c_{\alpha\gamma})
   \]
   for an equilateral placement.
3. The old second-moment factor \(2^{c_{\alpha\gamma}}\) is exactly an exponential of the corresponding price deficit.
4. A three-map non-distributive example has zero pairwise row-space intersections but a nonzero Fourier-shared three-party diagonal price. Thus higher-order cut dependencies are not determined by pairwise intersections.

## Not established

- No uniform source-weighted bound on the price deficit or on \(D(K_r,K_b)\).
- No lower bound on affine compatibility under the original FK law.
- No critical-scale positive lower bound for the switching connection probability.
- No non-Gaussian subsequence yet.

## Next step

For four macroscopic regions, write the exact four-interface trace maps and their linear relation. Compute the associated relation tensor and seek an upper bound on its Euclidean price from the embedded FK graph that is strong enough to control the source-weighted higher-moment denominator. Retain the original affine offsets and source normalizers.

## Decision rule

Continue only if the graph-price upper bound is genuinely smaller than the trivial local tensor-network budget and yields a scale-uniform bound on the relevant rank/price deficit. An identity, a reformulation of \(D\), or a bound growing like a positive power of \(R\) is not progress toward the non-Gaussianity target.
