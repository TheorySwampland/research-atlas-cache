# 41. Uniform square-root genus bound for the Weil–Petersson diameter

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-41) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-five-additions-2026-09-29.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-41).

Stable problem ID: 41. Reviewed 2026-09-29. **Well-posedness: Pass. Precision: A. Open status: Supported open.**

**Specified proposition.** For each integer $g\geq2$, let $\mathcal T_g$ be the Teichmüller space of marked closed connected oriented Riemann surfaces of genus $g$, and let $\Gamma_g$ be the orientation-preserving mapping class group. Set $\mathcal M_g=\mathcal T_g/\Gamma_g$. Equip each surface $X$ with its curvature-$-1$ hyperbolic metric and area form $dA_X$. Fix the unnormalized Weil–Petersson metric by

$$
\langle\mu,\nu\rangle_{\mathrm{WP},X}
=\operatorname{Re}\int_X\mu\overline\nu\,dA_X
$$

on harmonic Beltrami differentials representing real tangent vectors. Let $d_{\mathrm{WP},\mathcal T_g}$ be its Riemannian distance and use the quotient distance

$$
d_{\mathrm{WP}}([X],[Y])
=\inf_{\gamma\in\Gamma_g}
 d_{\mathrm{WP},\mathcal T_g}(X,\gamma Y).
$$

Prove that there is a finite constant $C>0$, independent of $g$, such that

$$
\operatorname{diam}_{\mathrm{WP}}(\mathcal M_g)
:=\sup_{[X],[Y]\in\mathcal M_g}d_{\mathrm{WP}}([X],[Y])
\leq C\sqrt{g-1}
\qquad\text{for every }g\geq2.
$$

The metric convention agrees, up to an irrelevant genus-independent constant, with the standard WP convention used in [Cavendish–Parlier, §2.1](https://arxiv.org/pdf/1004.3029v2). The target is the genus-growth assertion in [Fenati–Montero–Valenzuela, Eq. (4.21)](https://arxiv.org/html/2608.28333v1#S4.E21), without an additional prescribed numerical value of $C$.

**Precision A.** The quantified objects, metric normalization, quotient, and uniformity requirement are fixed. This is the diameter of the entire moduli space, not the intrinsic diameter of an $\varepsilon$-thick part, the inradius, or the diameter of an individual hyperbolic surface. The WP metric is incomplete; passing to its metric completion does not change the diameter because the original space is dense. Thus the customary compactified-moduli formulation gives the same target. A genus-dependent rescaling of the metric would change the statement and is excluded.

**Scope: original conjecture / subproblem.** This is a precise version of the proposed WP growth bound and a geometric subproblem of the refined distance conjecture in the unpunctured large-$N$ class-$\mathcal S$ setting. It is not the full quantum-gravity distance conjecture. All genera are included, but punctures, finite-$N$ metric corrections, and other conformal manifolds are outside this entry.

**Existing baseline (reviewed 2026-10-08).** [Cavendish–Parlier, Theorem 1.2, Corollary 4.2 and Proposition 5.1](https://arxiv.org/pdf/1004.3029v2) gives positive genus-independent constants $c,C_0$ with

$$
c\sqrt g\ \leq\operatorname{diam}_{\mathrm{WP}}(\mathcal M_g)
\ \leq C_0\sqrt g\log g
$$

asymptotically. Fixed-genus finiteness and the square-root lower scale are therefore already established. [Abadie, §1.3 and Proposition 8.3](https://arxiv.org/html/2609.31278v1#S1.SS3), posted 25 September 2026, retains a logarithm in a width estimate for a hexagon model in augmented Teichmüller space; it does not prove the moduli-quotient diameter target. [Fenati–Montero–Valenzuela, §4.2 and Eqs. (4.19)–(4.22)](https://arxiv.org/html/2608.28333v1#S4.SS2) leaves the square-root growth prediction unproved. The remaining contribution is removal of the logarithmic gap. Targeted searches through 8 October 2026 found no exact resolution.

**Pure theoretical physics: Tier 3, upper.** Under the stated large-$N$ class-$\mathcal S$ metric correspondence and Einstein-regime assumptions, the bound would prevent the geometric diameter in bulk Planck units from growing without bound with genus: the WP diameter is normalized by $1/\sqrt{g-1}$. This remains a focused, quantitative field-range test beyond the existing logarithmic upper bound. The metric bridge and regime are supplied by [Fenati–Montero–Valenzuela, Eqs. (4.8), (4.19)–(4.22)](https://arxiv.org/html/2608.28333v1#S4.SS2).

The result would not establish the full refined distance conjecture, finite-$N$ metric control, a specified small constant, or detailed light-tower dynamics. Its physics band reflects that actual scope, while its mathematical contribution is assessed independently.

**Mathematics: Tier 2, upper.** Together with the proved lower bound, the theorem would determine the optimal genus-growth order $\operatorname{diam}_{\mathrm{WP}}(\mathcal M_g)=\Theta(\sqrt g)$ of a basic global metric invariant of curve moduli. Removing the logarithmic uncertainty uniformly in genus remains substantial new geometric information. The assessment does not count fixed-genus finiteness or the lower scale again, nor presume an exact asymptotic constant, convergence of the normalized diameter, classification of the metric spaces, or new proof techniques.

**Cross-field contribution.** The entry transfers a field-range prediction to a definite geometric invariant whose baseline bounds are already mathematical theorems. The metric correspondence supplies the physics connection; the upper-bound theorem itself remains a statement about Riemann-surface moduli.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 lower, medium. Mathematics: Tier 2 lower–Tier 2 upper, medium. These assess the remaining logarithmic-gap improvement under the stated metric bridge, not research feasibility.

## Well-posedness and open-status check

**Verdict: PASS; precision A; supported-open as checked on 2026-09-29.** The August 2026 source explicitly leaves Eq. (4.21) unproved. A targeted search for subsequent proofs or refutations located no resolution of the fixed proposition. This supports an open-status judgment within the sources checked; it is not a proof of nonexistence of other literature.

The especially recent apparent match is Marie Abadie's 25 September 2026 preprint. Its §1.3 and Proposition 8.3 bound the width of a hexagon-graph model in augmented Teichmüller space by $\sqrt{g+n}\log(g+n)$. Width there means distance to the model's image, not the diameter of the moduli quotient. The paper explicitly compares this order with the Cavendish–Parlier bound; it does not remove the logarithm or prove the target inequality. [Abadie, §1.3 and Proposition 8.3](https://arxiv.org/html/2609.31278v1#S1.SS3)

A complete affirmative resolution must bound all pairs of moduli points with one constant uniform in genus. A refutation must instead show that $\operatorname{diam}_{\mathrm{WP}}(\mathcal M_g)/\sqrt{g-1}$ is unbounded along some sequence $g\to\infty$; exceeding a proposed coefficient at one genus does not refute the existential statement. Results about thick-part path metrics, random surfaces, or a surface's own hyperbolic diameter require additional arguments before they can settle this problem.
