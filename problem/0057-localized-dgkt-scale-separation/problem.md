# 57. Localized rigid-CY DGKT AdS4 families with parametric scale separation

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-57) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-swampland-landscape-research-2026-10-04.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-57).

Stable problem ID: 57. Reviewed 2026-10-04. **Well-posedness: Version awaiting specification. Precision: B. Open status: Open in source; formulation incomplete.**

## Physical target and proposed scope

The target is an actual family of supersymmetric, source-localized AdS4 compactifications of ten-dimensional massive type IIA supergravity on a fixed rigid Calabi–Yau orientifold topology, retaining the large-flux hierarchy suggested by the DGKT effective theory. Here rigidity means $h^{2,1}=0$. Source localization must be solved, rather than replaced by a constant source density or assumed to follow from the existence of a four-dimensional critical point.

**Scope: conditional version; candidate formalization; subproblem.** The broader question is whether string theory admits controlled vacua with a parametric separation between the AdS and compactification scales. This entry concerns the nonlinear localized-supergravity and spectrum problem in one family. It does not require a complete holographic dual, an all-orders quantum-string construction, a de Sitter uplift, or a classification of all scale-separated compactifications. Those are stronger targets with additional completion criteria.

## Geometry, flux-ray setup, and candidate assertion

Use the rigid smooth Calabi–Yau resolution $X=\mathcal Z/\mathbb Z_3$ of the DGKT $T^6/\mathbb Z_3^2$ orbifold, with the **consistent sign-flipped orientifold involution** of [Junghans, 2310.17695v2, §§2–4.3](https://arxiv.org/html/2310.17695v2). Its resolved O6 locus is smooth and has no self-intersections. The original involution cannot be imported unchanged: the cited analysis identifies an incompatibility with the orbifold identifications and corrects it. The actual backreacted internal metric need not remain Ricci-flat or Kähler; the Calabi–Yau specifies the topology and leading large-flux geometry.

A concrete flux-ray formulation should use the following quantifier order:

$$
\exists\,(m_0,p,e^{(0)},r,k,n_0)\quad
\forall\,n\geq n_0\quad
\exists\,\mathcal B_n,
\qquad e_a(n)=kn\,e_a^{(0)}.
$$

Here $m_0\ne0$ is the Romans-mass integer, $p$ denotes the fixed integral NSNS flux data, $e^{(0)}$ an integral RR four-form **Page-charge** vector, $r$ the remaining fixed discrete flux/source data, and $k\geq1$ a fixed integer clearing any congruence requirements. None of these may change with $n$. The O6 tadpole is imposed at fixed $m_0,p,r$, whereas the four-form charges grow along one ray. An eventual complete statement must specify the Page-charge lattice, source charge convention and discrete consistency conditions explicitly, using the same normalization for all $n$.

Restrict the ray to one for which the supersymmetric smeared DGKT critical point lies in the interior of the Kähler cone of $X$. Include the exceptional-cycle charges and keep the rescaled leading Kähler class in a fixed interior chamber; growth of total volume alone is not a substitute for control of shrinking cycles. The leading branch is the DGKT flux potential with its supersymmetry equations and charge conventions, as introduced in [DeWolfe–Giryavets–Kachru–Taylor, hep-th/0505160](https://arxiv.org/abs/hep-th/0505160). No explicit numerical charge vector on this corrected resolution is certified in this round; constructing and checking one is part of the listed formulation task. The displayed quantifiers make an existence-of-one-ray problem explicit rather than suggesting a theorem for every Calabi–Yau or every flux choice.

The proposed assertion is that the backgrounds $\mathcal B_n$ solve the full nonlinear **two-derivative** massive IIA equations and supersymmetry conditions with localized O6 sources, obey flux quantization, approach that leading DGKT branch away from the source locus, and satisfy

$$
\frac{\operatorname{Vol}_{s}(X_n)}{\ell_s^6}\longrightarrow\infty,
\qquad
 g_{s,\mathrm{bulk}}(n)\longrightarrow0,
\qquad
 m_{\mathrm{KK}}(n)L_{\mathrm{AdS}}(n)\longrightarrow\infty.
$$

The same family should have parametrically small bulk curvature in string units in the chosen control region. These limits must be supplied with the source prescription, norm and spectrum definitions below before they become one fixed mathematical statement. The notation $g_{s,\mathrm{bulk}}$ expressly leaves out the source-core region; it is not the supremum of the dilaton over an unresolved O6 singularity.

The KK scale must come from the spectrum of a specified warped fluctuation problem. It cannot simply be defined as $\operatorname{Vol}^{-1/6}$. A useful narrower candidate is the lightest positive transverse-traceless spin-2 mass. If that option is chosen, the conclusion must be labelled **spin-2 KK scale separation**: it would not by itself control every scalar, localized degree of freedom, string excitation or wrapped-brane tower. The stronger option is the lightest omitted-mode mass after a precisely identified finite light sector. The present B entry retains this choice as an explicit unresolved item.

Existence of the actual backgrounds is stronger than solving the field equations as a formal large-flux series. An asymptotic expansion to any fixed order, or even an all-orders formal expansion without a realization theorem, does not complete the stated existence target.

## Well-posedness check and precision

**Precision B.** The core system and physical question are identifiable, but four substantive choices still affect truth and scope:

1. **O6 source completion.** Specify admissible near-core asymptotics or matching data on excised tubes, allowed singularities, and the meaning of nonlinear products involving singular fields and source distributions. An orientifold charge and tension alone do not fix all admissible boundary data. A full string-theoretic completion cannot be invoked without saying what counts as a completion.
2. **Bulk control and limiting prescription.** Fix the source-tube radius as a function of flux, field rescalings, convergence norms, curvature bounds, and the treatment of integrated core effects. Convergence on compact sets away from the O6 locus is a natural ingredient but does not control the entire background. A shrinking excluded volume need not exclude localized light states or large integrated corrections.
3. **Spectral observable.** Choose spin-2-only versus the full omitted-mode gap, and fix the warped operator, Hilbert space, self-adjoint domain and boundary/matching conditions consistent with the source prescription. These are part of the proposition, not optional details of a proof.
4. **Discrete and geometric data.** Enumerate the chosen resolution, involution, charge lattice, tadpole, remaining fluxes and an admissible ray, or give a fully defined class over which the displayed existential quantifiers range. Exceptional cycles and the corrected orientifold must be included.

This grade is not a penalty for unproved existence: existence is precisely the proposed conclusion. It also does not mean the basic DGKT EFT critical point is undefined. It records the gap between that EFT calculation and a fixed nonlinear source-and-spectrum theorem. Merely replacing “two-derivative background” by “exact string vacuum” would introduce additional unspecified completion criteria and would require a separate formulation assessment.

## Evidence and open-status check

**Existing baseline.** Reviewed **2026-10-08**. The source refresh confirms that [second-order consistency tests, §§3–5](https://arxiv.org/html/2407.12717v2), [the rigid-CY cubic-coupling criterion, §§4–5](https://arxiv.org/html/2607.00789v1), and [one-modulus scalar-wave decoupling, §§3–4.1 and Conclusions](https://arxiv.org/html/2609.17342v1) do not construct the localized nonlinear family or control its compact KK spectrum. No matching full resolution was located. The central remaining contribution is actual existence with the compatible spectral hierarchy, after the source, discrete-data and spectral choices above are fixed. This refresh does not turn those choices into a completed formulation audit.

**Baseline construction and leading localization.** The original DGKT effective theory supplies the large-flux stabilized AdS branch. [Junghans, 2003.06274v2](https://arxiv.org/abs/2003.06274v2), and [Marchesano–Palti–Quirant–Tomasiello, 2003.13578v3](https://arxiv.org/abs/2003.13578v3), provide perturbative backreaction/localization data. They supply important evidence and determine the baseline; the remaining target is not the discovery of scale separation at the smeared EFT level.

**Second-order check.** [Emelin, 2407.12717v2, §§3–5](https://arxiv.org/html/2407.12717v2), derives nonlinear integral consistency conditions from second-order warp-factor and dilaton equations and explains how first-order integration constants can satisfy them. This is a consistency test rather than a full nonlinear existence theorem. The paper also discusses higher-derivative contributions at the same order, which limits what a two-derivative calculation proves about complete string backgrounds.

**Restricted obstructions and quantum questions.** [Bardzell et al., 2403.09873v1](https://arxiv.org/abs/2403.09873v1), excludes two perpendicular localized sources in flat space for its generic diagonal-metric ansatz and eight-supercharge setup. This does not exclude the corrected resolved target above. [Montero–Valenzuela, 2412.00189v2](https://arxiv.org/html/2412.00189v2), finds quantum corrections to D4-domain-wall tensions and tension with the membrane WGC. That issue must not be converted into an unconditional no-go theorem for the localized classical equations, or ignored when interpreting a classical solution as an exact quantum vacuum.

**Extended supersymmetry does not settle localization.** The AdS3 constructions of [Cribiori–Farakos–Zarafonitis, 2604.26755v1, §4](https://arxiv.org/html/2604.26755v1), use smeared O-plane and D-brane sources. Their analysis is classical, and the stated moduli calculation is restricted to the untwisted closed-string sector. They broaden the candidate landscape but do not provide the localized AdS4 family required here.

**Recent holographic constraints support a restricted target.** [Bobev–Paul–Revello, 2512.11031](https://arxiv.org/abs/2512.11031), proposes a large-N cubic-coupling test and verifies it in the original DGKT EFT; [Revello–Verbeure, 2606.30341](https://arxiv.org/abs/2606.30341), checks further rigid examples. [Revello–Van Hemelryck, 2607.00789v1, §§4–5](https://arxiv.org/html/2607.00789v1), shows that the relevant vanishing holds precisely for rigid Calabi–Yau DGKT models within the EFT and stated holographic criterion. This motivates $h^{2,1}=0$. It is neither a localization theorem nor an unconditional exclusion of every nonrigid string compactification.

**Decoupling remains distinct from existence.** [Bedroya–Steinhardt, 2509.25313](https://arxiv.org/abs/2509.25313), and [2511.15784](https://arxiv.org/abs/2511.15784), derive restrictive holographic conclusions under their brane-realization and asymptotic-decoupling assumptions. [Apers, 2601.15093v1](https://arxiv.org/html/2601.15093v1), analyzes a DGKT brane geometry. The September follow-up [Apers–Sánchez González, 2609.17342v1, §§1, 3–5](https://arxiv.org/html/2609.17342v1), finds low-energy scalar-wave decoupling in one-modulus truncations while explicitly describing the existence of parametric scale separation in string theory as still open. Such decoupling evidence does not construct a localized compact solution or a complete dual CFT.

**Audit verdict, 4 October 2026.** The source-supported localization-and-scale-separation question remains open. No complete proof or counterexample for the intended restricted family was located. Because the source completion, spectrum and exact discrete setup still require choices, the classification is **Open in source; formulation incomplete**, rather than a claim to have audited one fully fixed mathematical conjecture. The search explicitly included the July and September 2026 developments above.

## Significance of the proposed proposition

**Pure theoretical physics: Tier 2, upper †.** Establishes that a corrected rigid-CY DGKT branch is realized by actual localized ten-dimensional two-derivative solutions with a parametric spectral hierarchy. This remains a substantive existence gap between the known smeared effective theory and its higher-dimensional realization, despite perturbative consistency and decoupling evidence. A complete dual CFT, all-order quantum vacuum and universal swampland counterexample are outside the specified contribution.

**Mathematics: Tier 2, upper †.** Proves nonlinear existence and degeneration for one concrete flux-coupled geometric system with singular sources, together with spectral control in the same family. Perturbative bulk solutions do not already provide this joint theorem. The rating assumes neither a general method for singular Einstein systems nor a classification of compactifications.

**Cross-field contribution.** The concrete bridge is between flux-stabilized effective potentials, singular geometric field equations, and the spectral conditions needed for dimensional reduction. A theorem would determine whether the same family realizing the EFT critical points also has the required geometric and spectral behavior; terminology from holography alone does not supply that bridge.

**Plausible range and confidence.** Physics: Tier 2, lower–Tier 2, upper, low. Mathematics: Tier 2, lower–Tier 2, upper, low. The dagger marks the substantive formulation choices recorded above; the ranges assess the intended nontrivial version. Variations within Tier 2 reflect source completion and spin-2-only versus full relevant-gap choices. Quantum/string control beyond the two-derivative target is not included.

**Negative outcomes.** A failure for one ray or a selected boundary prescription rules out only that candidate and need not carry the same significance as an affirmative construction. A no-go theorem covering every physically admissible completion in a defined broad class is a stronger, different proposition and must be assessed separately.

## Next formulation step

Fix one corrected rigid geometry and an integral charge ray, write its source boundary-value problem, and choose a compatible spin-2 spectral domain as the first controlled subproblem. Then identify precisely which near-core estimates would promote bulk large-flux scaling to a global spectral-gap estimate. This provides verifiable intermediate work without treating a perturbative bulk expansion as an existence proof.
