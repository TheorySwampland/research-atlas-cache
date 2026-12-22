# Pole-free continuation: source and boundary record

Date: 2026-10-28. Tenth continuation of `20261027-common-moment-obstruction`. Initial target main for this batch: `b8533c13a918ae3f9b629ea688f44d1ff957421c`. The latest preceding attempt commit is `8daa84de40d637d62beb15981d5139efe9be80ae`. Only this attempt is written; the problem statement and source repository remain read-only. Publication is based on a newly read target head with an expected-head check, preserving concurrent work.

## Inherited input

The source repository is pinned at `fa83ee2114784bf15feb4deebdc192b9a7d71d37`.

| Input | Exact location | Use |
| --- | --- | --- |
| Original coefficient definition | `research/n4-sym-index-dressed-entropy/input/81-n4-sym-index-dressed-entropy.md` | Full balanced SU(N) index and all-integer-rank local-window target |
| Complete pair product and actual graph deformation | [upstream batch 58](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/one-nome-adaptive-signed-cycle-58.md), blob `35acae0998212aad2dadde8218808390ef80d420` | Full vector/chiral factor, SU scalar, larger pole-free annulus, and cutoff finite-rank upper bound |
| Smooth-kernel exact pressure | [analytic-collective-contour-pressure.md](analytic-collective-contour-pressure.md), blob `30674b9b9d80bf71be93ceabd75e16f9ce3fd1ca` | Eighth-batch result inside the logarithmic Fourier tube; explicit limitation at additional vector zeros |
| Smooth convex-fiber theorem | [analytic-fiber-reduction.md](analytic-fiber-reduction.md), blob `27bb7a58f92a55f8eb346e406a9aa99adbe6b075` | Boundary of what cannot be automatically transported across zero walls |
| Actual scalar-filtered norm | [scalar-gaussian-coefficient-bridge.md](scalar-gaussian-coefficient-bridge.md) and [scalar-gaussian-transform.md](scalar-gaussian-transform.md) | The signed norm whose lower pressure and transverse localization remain unproved |

The finite-product upper bound outside the logarithmic tube is not claimed as a new discovery: upstream batch 58 already gives it for its chosen full-force direction. This batch extends the admissible graph family and closes the matching, compact-uniform total-variation pressure theorem through moving vector zeros.

## Primary-function convention

Giovanni Felder and Alexander Varchenko, *The elliptic gamma function and SL(3,Z) semidirect Z^3*, [arXiv:math/9907061v2](https://arxiv.org/html/math/9907061v2), sections 2.2–2.3 and 3.1, supplies the standard infinite-product, theta-shift and reflection conventions. The primary HTML was checked. In multiplicative notation,

\[
\Gamma_e(z;p,q)=\prod_{a,b\ge0}\frac{1-p^{a+1}q^{b+1}/z}{1-p^a q^b z},
\qquad \Gamma_e(z)\Gamma_e(pq/z)=1.
\]

The balanced chiral zero/pole exclusion and finite vector extraction used here follow directly from these products. No generic simplicity assumption is made: coincident vector zeros and coincident translated factors are kept with their actual multiplicity. These standard special-function identities are not new results of this attempt.

## New analytical contribution

The companion [logarithmic-energy proof](vector-zero-log-energy.md) establishes a uniform translated pair-energy formula and uniform integrability along Poisson approximations of a fixed finite-energy measure. It supplies the exact displacement-independent lower control of each potentially crossed vector factor. This avoids differentiating a logarithm at its zero.

The [product-pressure proof](pole-free-collective-pressure.md) uses that control to establish all of the following for compact strict physical radii, the entire four-phase torus, and a compact finite-harmonic collective graph family with positive margin from chiral poles: smooth-trial density for the singular energy, continuity of the variational pressure, uniform convergence of decreasing cutoff pressures, and the matching uniform large-rank total-variation limit. The actual graph preserves the determinant and its Jacobian has only a linear-rank cost.

No actual Gaussian-localized signed-norm lower bound has been proved by this continuation. The new result removes a contour-domain obstruction, not the distinction between a signed integral and its total variation.

## Audit and non-inference

The proof explicitly checks the sign of the regularized logarithmic difference, uniformity in its angular translate, the dependence of the graph on the same empirical sample, the factor one-half in the unordered-pair energy, and the complete SU/Weyl normalization. It also preserves the order: first choose a logarithmic cutoff using compact-uniform convergence, then take all integer ranks. The new finite-rank bound uses the cutoff value `V_R`; no unproved O(N) error relative to the singular exact `V` is asserted.

Two tempting shortcuts are not used. A bounded Haar energy for an arbitrary sequence of measures does not by itself give the Fourier-tail domination needed by the smoothing lemma. Also, the earlier finite low-moment convexification and Herglotz density formula require an analytic kernel; the singular zero-crossing theorem does not supply that premise.

This batch is analytical. No sampled example, numerical optimization, fitted saddle, new decimal pressure cap or execution of an unchanged old certificate is part of it. The work has received an internal derivation check, not formal verification or external independent review. Crossing actual chiral poles, removing the compact margin, solving a contact stationarity equation, evaluating the pressure at gravity and proving the ninth-batch signed-norm hypotheses remain outside the result.
