# A common energy test for random compact rewires

The [closed-collar Ward rewire](closed-collar-rewire-ward.md) has exponentially small affinity for each deterministic local permutation. Bounding a mixture by the sum of component affinities only works at small mixing entropy. For a thin common collar, a single microscopic observable separates the original law from **every mixture**, without counting permutations or bounding mixing entropy.

Work on the critical nearest-neighbor model, in lattice units, with collar radius of order \(R\). Consider any family of bounded-displacement permutations that translate the prescribed interior by one lattice step and fix the exterior, with both the removed and added bonds confined to the same smooth collar of lattice thickness \(w\), \(1\le w\le cR\). Enlarge the collar by a fixed lattice margin; let \(E_0\) be all original nearest-neighbor bonds in it and put
\[
 U=\sum_{\{x,y\}\in E_0}\sigma_x\sigma_y.
\]
The permutation maps the original graph to the rewired graph. Denote the associated Gibbs laws by \(\mu,\mu_\pi\), using a sufficiently large finite free box first and exhausting it at fixed \(R\).

## The sign and order of the common mean deficit

Since the two partition functions are identical, the relative entropy of \(\mu_\pi\) versus \(\mu\) is exactly
\[
 D(\mu_\pi\Vert\mu)
 =\beta_c\big(\mathbb E_\mu U-\mathbb E_{\mu_\pi} U\big)
 \quad\text{after free exhaustion.}
\]
In the finite box the identity holds with \(U\) replaced by the whole original bond energy: the rewired bond energy under \(\mu_\pi\) has exactly the original distribution. In the exhaustion limit, all original bonds outside the chosen collar are also rewired bonds, so their inverse images are original nearest-neighbor bonds. These have the same expectation in the translation- and lattice-rotation-invariant free state. Only finitely many terms at fixed \(R\) need this argument, as the permutation is the identity outside a bounded set. The finite-box likelihood ratio for fixed \(R\) is a bounded local function and passes to the limit, so the entropy identity also passes.

The old affinity estimate and Jensen now supply a uniform, signed mean deficit:
\[
 D(\mu_\pi\Vert\mu)\ \ge\ -2\log\operatorname{Aff}(\mu,\mu_\pi)
 \ \ge\ cR^2 .
\]
In particular no pairwise comparison of nearest-neighbor and diagonal spin expectations is needed.

## Uniform energy fluctuations for every permutation

Under either law the bond energy covariance is bounded by the two crossed products of two-point functions, by the zero-field ferromagnetic Lebowitz inequality. Under \(\mu_\pi\) first pull all four endpoints back to \(\mu\). Bounded displacement and the critical pointwise infrared bound \(G(x,y)\le C/(1+|x-y|)\) bound each bond covariance in modulus by \(C/(1+d)^2\), with \(d\) the distance of the bonds (near or shared endpoints are bounded directly). A smooth collar of radius \(R\) and thickness \(w\) has \(O(R^2 w)\) bonds and at most \(C\min(r^3,wr^2)\) bonds in a ball of radius \(r\ge1\). Summing in dyadic shells gives, under both laws,
\[
 \operatorname{Var}(U)\le C R^2 w^2\,\bigl(1+\log(R/w)\bigr).
\]
Let \(A\) be the event \(U\ge \mathbb E_\mu U-\tfrac12c_0R^2\), with \(c_0R^2\) the uniform mean deficit above. Chebyshev gives
\[
 \mu(A^c)\le C\frac{w^2}{R^2}(1+\log(R/w)),
 \qquad
 \sup_\pi\mu_\pi(A)\le C\frac{w^2}{R^2}(1+\log(R/w)).
\]
The second bound applies to every mixture by averaging probabilities, not by bounding the mixture's variance. Thus if \(w=o(R)\), total variation tends to one for **any** mixture. Its affinity tends to zero as well by Cauchy–Schwarz on \(A\) and \(A^c\). The argument applies separately to the two translation directions. It does not assume that one can build such permutations at arbitrarily small microscopic thickness; it rules out curing their raw-density separation by randomizing whenever they do exist in the same thin collar.

For a common collar of macroscopic thickness the same proof gives separation under the extra original-model condition \(B_R=\sum_{|z|\le CR}G(0,z)^2=o(R)\): the variance is then \(\le CR^3 B_R=o(R^4)\) by bounded displacement and \(2uv\le u^2+v^2\). This condition is not assumed at the genuine critical point. Neither version estimates the difference of the two signed rewire densities at \(1/a\) normalization or bounds the signed curvature of the native local bond insertion. It excludes raw density mixtures as a way to make the thin-collar rewire close in law; the exact Ward reference remains valid.
