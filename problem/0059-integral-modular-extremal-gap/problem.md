# 59. Sharp asymptotic primary gap for discrete integral modular spectra

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-59) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-modular-spectra-research-2026-10-05.md)

Stable problem ID: 59. Reviewed 2026-10-05. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-59).

**Specified proposition.** Determine the sharp asymptotic primary-gap slope in the following genus-one spectral class. Throughout, $c_L=c_R=c>1$; the total central charge is $2c$. Set $a=(c-1)/12$. Let $\mathcal U_c$ be the class in Definition 2.1 of [Chang–Liu–Ma, 2609.39930v1](https://arxiv.org/html/2609.39930v1#S2.SS2):
$$
Z(\tau,\bar\tau)=|\chi_0(\tau)|^2+
\sum_\alpha d_\alpha\,\chi_{h_\alpha}(\tau)
\overline{\chi_{\bar h_\alpha}(\tau)},
$$
where $\chi_h$ are the central-charge-$c$ Virasoro characters, and the following conditions hold:

- The vacuum module has multiplicity one.
- Every nonvacuum primary satisfies $h_\alpha,\bar h_\alpha\ge a/2$, $h_\alpha-\bar h_\alpha\in\mathbb Z$ and $d_\alpha\in\mathbb Z_{>0}$.
- The nonvacuum spectrum is nonempty, with finitely many primaries below every finite dimension, counted with multiplicity, and $\sum_\alpha d_\alpha e^{-t(h_\alpha+\bar h_\alpha)}<\infty$ for every $t>0$.
- $Z$ is invariant under both modular generators $S$ and $T$ on the upper half-plane, with $\bar\tau=\tau^*$.

No parity symmetry or OPE data are required. Define
$$
\Delta_1(Z)=\min_\alpha(h_\alpha+\bar h_\alpha),\qquad
G_{\mathbb Z}(c)=\sup_{Z\in\mathcal U_c}\Delta_1(Z),\qquad
\gamma_{\mathbb Z}=\limsup_{c\to\infty}\frac{G_{\mathbb Z}(c)}{c}.
$$
Use $G_{\mathbb Z}(c)=0$ when $\mathcal U_c$ is empty. The problem is to **determine $\gamma_{\mathbb Z}$**, with a matching universal upper bound and sequence of admissible spectra. More explicitly, a proposed answer $\gamma_*$ must satisfy both
$$
\forall\epsilon>0\ \exists C>1\ \forall c\ge C\ \forall Z\in\mathcal U_c:
\quad \Delta_1(Z)/c\le\gamma_*+\epsilon,
$$
and
$$
\forall\epsilon>0\ \forall C>1\ \exists c\ge C\ \exists Z\in\mathcal U_c:
\quad \Delta_1(Z)/c\ge\gamma_*-\epsilon.
$$
Finite-$c$ attainment of the supremum and existence of an ordinary large-$c$ limit are not part of the target.

**Precision A.** The admissible functions, support, exact multiplicities, observable and limiting prescription are fixed. Local finiteness makes the gap a minimum, while the optimization uses a supremum. The existence and numerical value of an optimizer are not assumed. This is a determination problem, not a conjecture assigning an unsupported value to the constant.

**Scope: candidate formalization / subproblem.** The question concerns the boundary of the discrete integral uncensored torus class. It is broader than optimizing the sufficient gap range of one recursive construction, but narrower than determining the maximal gap among complete CFTs. Existence of a compatible operator algebra or higher-genus sewing is a separate requirement, addressed in [#58](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-58).

**Existing baseline, reviewed 2026-10-08.** The source Theorem 2.2 supplies $\Delta_1=(1+\kappa)a$ for a nonzero sufficient interval of fixed $\kappa>0$, at every sufficiently large real $c$. Thus $\gamma_{\mathbb Z}>1/12$ is already part of the baseline. The construction does not determine the globally optimal slope. [2609.39930v1, Theorem 2.2 and §7](https://arxiv.org/html/2609.39930v1#S7) Recent [Benjamin–Fitzpatrick–Li–Thaler, 2604.01275v3, §§7–8](https://arxiv.org/html/2604.01275v3#S7) gives low-central-charge truncated numerical evidence about integrality, not matching sharp asymptotic bounds in this class.

An established analytic upper benchmark is
$$
\frac1{12}<\gamma_{\mathbb Z}\le s_V,\qquad s_V\simeq\frac1{8.503},
$$
where $s_V$ is the asymptotic Virasoro functional-bound constant derived in [Hartman–Mazáč–Rastelli, 1905.01319v2, §7.3](https://arxiv.org/html/1905.01319v2#S7.SS3). Their spinless bound applies after discarding constraints from $\mathcal U_c$. The decimal is approximate; it is not an exact rational answer. Both papers use $c$ for each chirality. Expressed per total central charge, these slopes are divided by two. The approximately $1/9.08$ slope discussed in the same source comes from numerical extrapolation of a relaxed bootstrap problem, not a matching integral construction or an established value of $\gamma_{\mathbb Z}$.

**Pure theoretical physics: Tier 2, lower.** The known integral construction already removes a genus-one obstruction at the 1/12 slope. What remains is the sharp quantitative limit on the onset of primary excitations allowed by this torus class. A matching answer would substantially delimit the power of these bootstrap constraints, but it would neither determine the maximal gap among actual CFTs nor construct a pure-gravity theory. The lower Tier 2 assessment reflects that remaining scope; a solution cannot recover a 1/12 upper slope while accepting the baseline construction.

**Mathematics: Tier 2, upper.** The sharp answer requires matching exclusion and existence in the full class of positive integral, locally finite Virasoro expansions of nonholomorphic modular functions. That remains a substantial extremal theorem after one admissible construction is known. No sphere-packing classification or unrelated bound improvement follows automatically.

**Cross-field contribution.** The extremal constant translates exact arithmetic state counting and modular analysis into a quantitative limit on genus-one spectral constraints relevant to AdS3/CFT2. This is a direct bridge at the level of spectra, with the full-CFT completion step kept explicit.

**Plausible range and confidence.** Physics: Tier 2 lower–upper, medium confidence. Mathematics: Tier 2 lower–upper, medium confidence. These assessments concern a matching sharp determination, rather than a small improvement of a one-sided bound.

## Internal subquestion: the asymptotic effect of integrality

Let $\mathcal U_c^{\mathbb R}$ have the same requirements, except $d_\alpha$ may be any positive real number. Retain finitely many distinct weight pairs below every finite dimension and the same weighted thermal summability; merge coincident weight pairs. Thus discreteness is unchanged. Define $G_{\mathbb R}(c)$ and $\gamma_{\mathbb R}$ by the same prescriptions.

Is $\gamma_{\mathbb Z}=\gamma_{\mathbb R}$, or is the inequality strict? This is a separate precise question within the dossier, not a second atlas entry. Equality concerns only leading slopes; it would not imply equality of finite-$c$ bounds or convert every real-weighted spectrum into an integral one. Allowing continuous spectral measures would be another relaxation.

Integrality improves some finite-$c$ bounds and excludes relaxed extremal candidates, but the cited analysis does not determine its large-$c$ effect in this uncensored class. [Fitzpatrick–Li, 2308.08725v1, §§5–6](https://arxiv.org/html/2308.08725v1) Neither answer is assumed in the main determination problem.

## Well-posedness and open-status check

**Verdict: precision A; supported open through 2026-10-05.** The adopted version distinguishes four potentially different tasks: optimizing one construction, optimizing all of $\mathcal U_c$, optimizing a positive-real relaxation, and optimizing full CFTs. Only the second defines this row. It also fixes the central-charge normalization and uses a limsup without assuming unproved regularity in $c$.

The primary dimension gap is not the twist gap $\inf_\alpha 2\min(h_\alpha,\bar h_\alpha)$. The universal twist bound and accumulation at $(c-1)/24$ are already proved by [Pal–Qiao–Rychkov, 2212.04893v3, Theorem 3.1](https://arxiv.org/html/2212.04893v3#S3). Such accumulating primaries may have divergent spin and dimension, so that theorem does not close the optimization problem above.

The source check read the target paper's exact class, gap theorem and open-range discussion, then the analytic Virasoro-bound and integrality papers. Targeted searches on 2026-10-05 included “modular bootstrap asymptotic gap”, “large central charge gap 9.08”, and “Virasoro gap 8.503 2025/2026”. No reviewed theorem supplies matching sharp upper and lower bounds in $\mathcal U_c$. The upper number is retained as an established benchmark, without claiming that this search excludes every later improvement. “Supported open” records that source assessment, not an exhaustive certificate that no solution exists elsewhere.

The review does not independently verify the source construction or its formal proofs. Existing atlas [#31](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/31-all-genus-voa-reconstruction.md) is a uniqueness problem for formal all-genus VOA invariants, while [#43](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/43-modular-tensor-category-voa-realization.md) concerns strongly rational VOA realization; neither already includes this nonchiral extremal spectral problem.
