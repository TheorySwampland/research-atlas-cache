# A common energy test for random compact rewires

The [closed-collar Ward rewire](closed-collar-rewire-ward.md) has exponentially small affinity for each deterministic local permutation. Bounding a mixture by the sum of component affinities only works at small mixing entropy. For a thin common collar, a single microscopic observable separates the original law from **every mixture**, without counting permutations or bounding mixing entropy.

Work on the critical nearest-neighbor model, in lattice units, with collar radius of order \(R\). Consider any family of permutations that translate the prescribed interior by one lattice step and fix the exterior, with the endpoints of all removed and added bonds confined to the same spherical collar of lattice thickness \(w\), \(1\le w\le cR\). Enlarge the collar by a fixed lattice margin; let \(E_0\) be all original nearest-neighbor bonds in it and put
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

Pull the tested edge set back by \(\pi^{-1}\) under \(\mu_\pi\); under \(\mu\) leave it unchanged. Every pulled-back endpoint lies in the collar enlarged by a fixed lattice margin: sufficiently deep interior points move by one step within the interior, and deep exterior points stay put. The pulled-back edges may be long, but their vertex degree is still at most six. Apply the zero-field ferromagnetic Lebowitz inequality to bound a covariance by the two crossed products of the original \(G\). Bound each product by half the sum of its squared factors. In the ensuing sum each endpoint index appears at most six times, so the variance under both laws is at most \(C\sum_{x,y\in\mathcal C}G(x,y)^2\), where \(\mathcal C\) is the enlarged collar. No displacement bound is used. The earlier area affinity estimate also remains valid: the cube rigidity and the packing in two bounded-degree graphs do not depend on edge lengths.

Use the critical pointwise infrared bound \(G(x,y)\le C/(1+|x-y|)\). A smooth collar of radius \(R\) and thickness \(w\) has \(O(R^2 w)\) bonds and at most \(C\min(r^3,wr^2)\) bonds in a ball of radius \(r\ge1\). Summing in dyadic shells gives, under both laws,
\[
 \operatorname{Var}(U)\le C R^2 w^2\,\bigl(1+\log(R/w)\bigr).
\]
Let \(A\) be the event \(U\ge \mathbb E_\mu U-\tfrac12c_0R^2\), with \(c_0R^2\) the uniform mean deficit above. Chebyshev gives
\[
 \mu(A^c)\le C\frac{w^2}{R^2}(1+\log(R/w)),
 \qquad
 \sup_\pi\mu_\pi(A)\le C\frac{w^2}{R^2}(1+\log(R/w)).
\]
The second bound applies to every mixture by averaging probabilities, not by bounding the mixture's variance. Thus if \(w=o(R)\), total variation tends to one for **any** mixture. Its affinity tends to zero as well by Cauchy–Schwarz on \(A\) and \(A^c\). The argument applies separately to the two translation directions. The bounded-displacement construction cannot realize this thin geometry, but there is an explicit long-return example.

## Which thin rewires actually exist

If the maximum lattice displacement is \(D\), then \(D(w+1)\ge cR\) for exact interior translation and exterior identity separated by this spherical collar. Across a central plane perpendicular to the translation, finitely supported bijectivity forces the two directed crossing counts to be equal. There are at least \(cR^2\) forward crossings in the rigid interior. Reverse origins must lie in the collar, in at most \(D\) axial layers adjoining the central plane. If \(D\le c_1R\), each such layer intersects the collar in at most \(CR(w+1)\) sites, by the difference of the squared cross-sectional radii and a one-site lattice margin. This proves the bound; it is automatic for \(D>c_1R\). Thus bounded \(D\) cannot work at \(w=o(R)\).

A feasible example at \(w=O(1)\) is to rotate the finite string of sites inside the ball on each line parallel to the translating coordinate: send each site to its next site on the line, return the last to the first, and fix all exterior sites. Both string endpoints are within one lattice step of the boundary. Deep interiors translate exactly, and by the same statements for the inverse all removed and added bonds have both endpoints within a fixed margin of the sphere. The added return edges need not have short length. The energy test excludes all mixtures of such exact thin rewires, without providing a bounded-range local stress direction.

For a common collar of macroscopic thickness the same proof gives separation under the extra original-model condition \(B_R=\sum_{|z|\le CR}G(0,z)^2=o(R)\): the variance is then \(\le CR^3 B_R=o(R^4)\) by the same endpoint multiplicity argument. This condition is not assumed at the genuine critical point. Neither version estimates the difference of the two signed rewire densities at \(1/a\) normalization or bounds the signed curvature of the native local bond insertion. It excludes raw density mixtures as a way to make the thin-collar rewire close in law; the exact Ward reference remains valid.
