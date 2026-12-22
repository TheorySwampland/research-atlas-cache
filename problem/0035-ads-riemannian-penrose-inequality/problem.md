# 35. Connected time-symmetric asymptotically hyperbolic Penrose inequality

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-35) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Stable problem ID: 35. Reviewed 2026-09-29. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-35).

## Release update of 2026-10-07

**Retain the specified A target.** [Theorems 1.1–1.2, Definition 2.1 and Lemma 7.2](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-nonmaximal-anti-de-Sitter-Penrose-Inequality-and-original-data-rigidity-October-5-2026/paper.pdf) claim AdS Penrose inequalities and specified rigidity under weighted Hölder decay g − b ∈ C^{2,α}_τ with τ > 3/2. The full DGS integral asymptotic class fixed below does not itself give those pointwise second-derivative estimates. The paper's approximation argument also starts in the stronger class; boundary-area and rigidity specialization require care. The [family 260 Lean scope](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/260.md) concerns CKS/Bondi end replacement, not these AdS inequalities. No full-scope resolution is established by this release comparison. The current significance assessment below evaluates the remaining contribution against the announced result; its conditional baseline and historical assessment are recorded in the [current-significance reassessment](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/current-significance-reassessment-2026-10-07.md).

[Full release review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/openai-mathematics-release-review-2026-10-07.md).

**Specified proposition.** Let \((M^3,g)\) be smooth, connected, orientable, and complete as a manifold with a compact nonempty connected boundary \(\Sigma\). Require a single asymptotically hyperbolic end in the full class of Dahl–Gicquaud–Sakovich §2.1: outside a compact set there is a chart onto the complement of a ball in \((\mathbb H^3,b)\), the metric is uniformly equivalent to \(b\), and the weighted metric-derivative and scalar-curvature integrability conditions (2a)–(2b) hold. Assume \(R_g\ge-6\) and that \(\Sigma\) is minimal and outermost: no closed embedded minimal surface lies in the exterior \(M\setminus\Sigma\). This fixes spherical topology at infinity; no genus assumption on \(\Sigma\) is added. Let \(H\) be the Chruściel–Herzlich mass functional in that section and \(H_\mu=H(V_{(\mu)})\) in its Lorentz-orthonormal basis. Assume \(H_0>\sqrt{\sum_{i=1}^3H_i^2}\) and set
\[
m=\frac1{16\pi}\sqrt{H_0^2-\sum_{i=1}^3H_i^2}.
\]
Prove
\[
m\ge\sqrt{\frac{|\Sigma|}{16\pi}}
\left(1+\frac{|\Sigma|}{4\pi}\right),
\]
with equality if and only if \((M,g)\), including \(\Sigma\), is isometric to the Schwarzschild–AdS exterior
\[
g_m=(1+r^2-2m/r)^{-1}dr^2+r^2d\Omega_2^2,
\qquad r\ge r_h,\quad 1+r_h^2-2m/r_h=0,
\]
with its smooth minimal-boundary completion. The AdS radius is one and the initial data are time symmetric, \(K=0\). [Dahl–Gicquaud–Sakovich, v2, Eq. (1), §§2.1 and 2.3](https://arxiv.org/html/1201.3321v2)

**Precision A.** The end chart, metric equivalence and integrability class, connected outermost minimal boundary, strict future-timelike mass condition, mass normalization, inequality, and rigidity model are specified. Outermost is not silently replaced by an outer-minimizing assumption. The normalization agrees with the parameter m in the displayed Schwarzschild–AdS metric, whose horizon is completed in proper-distance coordinates.

**Scope: original conjecture / conditional version / subproblem.** The Riemannian AdS Penrose conjecture restricted to three dimensions, one end, connected horizon, and future-timelike mass.

**Knowledge baseline, reviewed 2026-10-07.** The current ratings are conditional on the correctness of the relevant AdS Penrose claims released by OpenAI on 6 October 2026. The marker **‡** identifies this provisional knowledge baseline; it does not certify the proofs and is distinct from **†**, which marks an incompletely specified proposition. On that baseline, [Theorems 1.1–1.2 of the nonmaximal paper](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-nonmaximal-anti-de-Sitter-Penrose-Inequality-and-original-data-rigidity-October-5-2026/paper.pdf) already supply a sharp mass–area inequality in general nonsymmetric geometries with weighted Hölder ends, allow nonzero second fundamental form, and give original-data rigidity in a specified connected horizon class. Thus the baseline is substantially beyond the earlier graphical, symmetric, perturbative, and weaker-constant results. The remaining task is the exact full DGS integral end class, together with the boundary-area and rigidity bridges specified above; the paper's approximation theorem does not start from that full class. This identifies a genuine unresolved implication without treating its difficulty or significance as established by the mismatch alone.

**Baseline refresh, 2026-10-08.** The full-atlas reassessment retains this conditional baseline and the 7 October theorem-scope audit. The freshly reread [DGS §2.1, (2a)–(2b)](https://arxiv.org/html/1201.3321v2#S2.SS1) defines integral control, not the announced paper’s weighted Hölder hypothesis. Targeted follow-up searches and [Harvie’s current record](https://arxiv.org/abs/2404.08410) supplied no exact full-class extension. The current rating remains conditional on the pinned announced claims, not on independent verification of their proofs.

**Pure theoretical physics: Tier 3, upper ‡.** Completing this target would establish that the sharp classical AdS mass–horizon-area restriction and its equality model remain valid under the weaker, integral asymptotic assumptions. The general nonsymmetric sharp inequality is already claimed in the conditional baseline. No distinct central physical sector excluded by its stronger decay assumptions has been identified in this review, so that earlier advance is not counted again. The remaining result has value as a robustness theorem for the energy–entropy restriction.

**Mathematics: Tier 2, lower ‡.** Extends a sharp scalar-curvature/mass inequality to the full integral asymptotic class in which the dossier defines the mass, together with its boundary-area and equality-rigidity conclusion. The nonsymmetric sharp theorem is already claimed on the conditional baseline; the new content is its controlled domain extension. A bridge preserving scalar curvature, mass, horizon area and rigidity has not been established here, and no new technique is credited in advance.

**Cross-field contribution.** Tests how far the relation between asymptotic mass, minimal-surface geometry, and the classical AdS energy–entropy restriction survives with weaker control at infinity. The existence of a scope mismatch does not by itself identify new physics.

**Limits.** Does not prove cosmic censorship or cover general dynamical initial data. The new baseline already claims a nonmaximal theorem in its own stronger-decay class; completing this time-symmetric target does not inherit that larger scope. The remaining asymptotic and horizon bridges are not asserted to be routine. Scalar-potential violations under weaker energy conditions do not settle this \(R_g\ge-6\), fixed-mass proposition. [Folkestad, v5](https://arxiv.org/html/2209.00013v5)

**Plausible range and confidence.** Physics: Tier 3 lower–Tier 2 lower, low confidence. Mathematics: Tier 3 upper–Tier 2 upper, low confidence. These ranges evaluate the remaining contribution conditional on the identified announced baseline; they do not average over proof validity. The current assessment and reasons for retaining or changing it are recorded in the [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-35).

## Well-posedness and open-status check

**Assessment: PASS after clarification; Precision A; supported-open as checked on 2026-09-29.**

The source reference already fixed an asymptotic class, but the revised statement names the entire §2.1 definition, including the end chart and uniform metric equivalence as well as equations (2a)–(2b). Merely requiring a vague AdS falloff would not suffice to identify the mass. The explicit strict inequality on the four mass components also removes any ambiguity about whether “future timelike” permits a null vector. The factor \(1/(16\pi)\) agrees with the three-dimensional specialization of the source mass definition and the Schwarzschild–AdS metric parameter. [Dahl–Gicquaud–Sakovich v2, §2.1](https://arxiv.org/html/1201.3321v2)

Spherical infinity and a connected horizon are distinct assumptions: the former specifies the end, whereas the latter does not by itself state that the boundary is a sphere. No horizon-genus restriction has been inserted. “Outermost minimal” is explicitly interpreted in the exterior. It is not silently replaced by the different variational definition of outer-minimizing, nor does this audit assert an equivalence under unspecified regularity assumptions. Completeness includes the boundary, and equality means the full exterior with its smooth horizon completion. The apparent singularity of the displayed radial metric at the horizon is only a coordinate issue. Schwarzschild–AdS attains the formula directly, so writing “if and only if” makes the already intended rigidity normalization explicit.

Fresh searches covered 2025–2026 asymptotically hyperbolic Penrose inequalities, sharp constants, rigidity, and counterexamples. [Harvie v4, 2026-07-06, Eq. (1.12) and Corollary 1.3](https://arxiv.org/html/2404.08410v4), still presents the general sharp inequality as conjectural while proving a graphical case. [Allen–Bryden–Kazaras–Khuri v1, 2025-04-14](https://arxiv.org/abs/2504.10641v1), proves a Penrose-type estimate with a suboptimal constant, including an asymptotically hyperbolic corollary; that does not supply this sharp mass–area expression and equality characterization. [Static-vacuum work published 2026-08-01](https://link.springer.com/article/10.1007/s00220-026-05717-y) imposes another substantive restriction.

Known AdS scalar-potential violations under weaker energy hypotheses do not immediately contradict the time-symmetric \(R_g\ge-6\) target. [Folkestad v5](https://arxiv.org/html/2209.00013v5) distinguishes the roles of the energy conditions. At this 2026-09-29 audit, no unrestricted proof or counterexample for the exact geometric class was found; this is evidence-supported status, not a certification of exhaustive coverage. The release update and current significance assessment above incorporate the later announced progress while preserving this fixed proposition and its Precision A audit.
