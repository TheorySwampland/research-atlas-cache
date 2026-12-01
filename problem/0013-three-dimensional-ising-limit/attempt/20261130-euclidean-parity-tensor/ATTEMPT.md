# Attempt: Euclidean parity tensors

**Target.** Prove the non-Gaussian component of #13 for the zero-field nearest-neighbor critical Ising model on \(\mathbb Z^3\). This attempt does not claim the full scaling-limit, OS, or conformal clauses.

**Route.** Encode source-compatible FK cut traces as linear maps on the combined cycle space of the two independent source graphs. Turn a family of cut maps into a multi-party relation tensor. Apply the Euclidean spectral-price theorem to measure the geometric cost of shared parity information, and use that cost to seek a scale-uniform bound on the second-moment denominator in the existing affine cut-routing certificate.

**Status.** Exploratory. The two-cut price formula and a genuinely multiway example are established exactly. No source-weighted critical-scale estimate has yet been proved.

**Conclusion.** The new theory gives an exact geometric encoding of the overlap rank that appears in the cut-routing second moment. Its multiway tensor prices also detect linear dependencies invisible to pairwise intersections. The missing step is an Ising-specific, source-weighted bound on the resulting price deficit; the spectral theorem alone does not supply it.

## Boundary

- Read the problem statement; do not modify it.
- This attempt targets only non-Gaussianity within #13.
- The ising-model-cache repository and all previous research units are read-only inputs.
- Do not infer physical connection from overlapping FK supports or convex hulls.
- Retain the original source weights, affine offsets, exact critical coupling, and fixed positive near/far ratio whenever returning to the Ising measure.
