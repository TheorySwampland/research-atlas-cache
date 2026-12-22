# 49. Generic Lipschitz inextendibility of near-Kerr Cauchy horizons

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-49) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Formulation record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/b-grade-formulation-2026-09-30.md) · [Research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-round4-research-2026-09-30.md)

Stable problem ID: 49. Formulation and status reviewed 2026-09-30. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-49).

## Release update of 2026-10-07

**Retain the specified A target.** [Theorem 1.2, §4.2 and Theorem 7.4](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Generic-Future-Inextendibility-with-Square-Integrable-Connection-Near-a-Fixed-Kerr-Spacetime-September-23-2026/paper.pdf) claim generic future inextendibility even for continuous metrics with locally square-integrable connection, but in a different polynomial-symbol initial-data topology. A residual set there need not restrict to a residual set among this dossier's Kerr-plus-Schwartz data. In particular, the proof's constraint correction explicitly retains noncompact r⁻¹/r⁻² tails, not necessarily absorbable by changing Kerr parameters. A constrained perturbation argument preserving the rapid-decay class, followed by genericity in its own topology, remains necessary. The local selected-end conclusion also requires its own scope bridge. The current significance assessment below evaluates the remaining contribution against the announced result; its conditional baseline and historical assessment are recorded in the [current-significance reassessment](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/current-significance-reassessment-2026-10-07.md).

[Full release review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/openai-mathematics-release-review-2026-10-07.md).

**Specified proposition.** Work with $\operatorname{Ric}(g)=0$ in four spacetime dimensions and zero cosmological constant. The conjecture concerns Baire-generic smooth, complete, two-ended Cauchy data with rapidly decreasing remainders relative to Kerr at both ends. It asserts local Lipschitz inextendibility at the future Cauchy horizon adjacent to one selected asymptotic end. The definitions below fix a particular version of the broader target; genericity in larger asymptotically flat data classes is not asserted.

## Initial data and topology

Fix any rotating subextremal Kerr reference, $M_0>0$ and $0<|\mathbf a_0|<M_0$. Choose a smooth complete two-ended spacelike Cauchy slice $\Sigma\simeq\mathbb R\times S^2$ of its maximal globally hyperbolic region, crossing both future event-horizon branches and agreeing with constant Boyer–Lindquist time slices sufficiently far along the two ends. Let $(h_0,K_0)$ be its induced data, with future unit normal. The slice and tensor fields are smooth across the bridge; the exterior Boyer–Lindquist radial coordinate is not used as a smooth coordinate there. Mark the two ends by $+$ and $-$, and select $+$ for the conclusion.

Fix Cartesian end charts, a smooth function $\rho\ge1$ equal to the Euclidean radius sufficiently far out, and smooth cutoff functions $\chi_\pm$ supported in the respective ends and equal to one near their infinities. The chosen end charts are centered rest frames. Let $b_\pm=(M_\pm,\mathbf a_\pm)$ vary independently in any open parameter neighborhoods of the reference end parameters within the rotating subextremal range. In each end chart let $(h^{\mathrm K}_{b_\pm},K^{\mathrm K}_{b_\pm})$ denote Kerr data on the corresponding constant-time end. Form global smooth reference tensors
$$
H_b=h_0+\sum_{\sigma=\pm}\chi_\sigma
(h^{\mathrm K}_{b_\sigma}-h^{\mathrm K}_{b_{0,\sigma}}),
\qquad
L_b=K_0+\sum_{\sigma=\pm}\chi_\sigma
(K^{\mathrm K}_{b_\sigma}-K^{\mathrm K}_{b_{0,\sigma}}).
$$
Each cutoff term is extended by zero beyond its end. The interpolating tensors need not solve the constraints; the actual data below must. Independent end parameters avoid silently imposing equality of both asymptotic charges. The fixed centered-rest-frame convention is a restriction of this candidate version, not an assumption that the evolved black hole cannot recoil.

Let $\mathcal S$ be the real vector space of smooth symmetric covariant two-tensors $s$ on $\Sigma$ with
$$
p_{k,N}(s)=\sum_{j=0}^{k}\sup_{x\in\Sigma}
\rho(x)^N |\nabla_0^j s(x)|_{h_0}<\infty
\quad (k,N\in\mathbb N_0),
$$
where $\nabla_0$ is the Levi-Civita connection of $h_0$. Equip $\mathcal S$ with these seminorms: this is the Schwartz, weighted-$C^\infty$ Fréchet topology. Define $\mathcal D$ to consist of triples $(b,s,t)$ in the parameter space times $\mathcal S^2$ for which
$$
h=H_b+s>\tfrac12h_0,\qquad K=L_b+t,
$$
and
$$
R(h)+(\operatorname{tr}_hK)^2-|K|_h^2=0,
\qquad \operatorname{div}_hK-d(\operatorname{tr}_hK)=0.
$$
The metric inequality is an inequality of quadratic forms and guarantees completeness. Give $\mathcal D$ the subspace topology from the finite-dimensional parameters and the two Fréchet factors. The constraint locus is closed within the open uniformly positive metric region, so it is a Baire space; every nonempty open subset used below is Baire. The reference data are an element $D_0$ of this space.

These are **marked data**, with no quotient topology imposed. The geometric conclusion is invariant under changes of spatial marking. Pullback identifies the correspondingly transformed auxiliary setups homeomorphically; an arbitrary diffeomorphism need not preserve the fixed inequality $h>\tfrac12 h_0$ within one chosen setup. No axial or reflection symmetry is imposed on $s,t$. The conjecture quantifies over every reference and auxiliary setup just described; those choices are fixed before the neighborhood and generic subset are selected.

## Genericity and local conclusion

**Conjecture.** There is an open neighborhood $U\subset\mathcal D$ of $D_0$ and relatively open dense sets $O_j\subset U$, $j\ge1$, such that every datum in
$$
\mathcal G=\bigcap_{j=1}^{\infty}O_j
$$
has the following property in its maximal globally hyperbolic development $(\mathcal M,g)$.

The selected end has a future black-hole interior domain $\mathcal M'$ reaching a nonempty continuous Cauchy-horizon segment adjacent to its future timelike infinity. Here $\mathcal M'$ and its horizon completion are the late-time interior domains of the Dafermos–Luk construction, taken inward from the selected future event-horizon branch, with the domain and coordinates specified in [Luk–Sbierski, Theorem 1.2(1)–(2) and §§4.2–4.3](https://arxiv.org/pdf/2604.04877v1). This identification is by the actual selected exterior and its event horizon, not by embedding an unrelated model domain. Existence of such a domain is part of the conclusion; no interior radiation hypothesis is assumed.

Use the boundary variable $u_{\mathrm{CH}}$ and horizon generator coordinate $u$ of that construction. For some sufficiently negative $u_*$ within its available range, there do not exist all of the following:

1. A smooth four-manifold $\widehat{\mathcal M}'$ with nondegenerate Lorentzian metric $\widehat g\in C^{0,1}_{\mathrm{loc}}$ and a smooth isometric embedding $\iota:\mathcal M'\to\widehat{\mathcal M}'$ with proper image.
2. An affinely parametrized, future-directed, future-inextendible timelike geodesic $\tau:(-t_0,0)\to\mathcal M'$, $t_0>0$, for which
$$
\lim_{s\uparrow0}u_{\mathrm{CH}}(\tau(s))=0,
\qquad
\lim_{s\uparrow0}u(\tau(s))\in(-\infty,u_*),
$$
and $\lim_{s\uparrow0}\iota(\tau(s))$ exists in $\widehat{\mathcal M}'$.

This is the extension criterion of [Luk–Sbierski, Theorem 1.2(3)](https://arxiv.org/pdf/2604.04877v1), restricted to a sufficiently late horizon segment. It quantifies over every proposed extension and approaching geodesic. No Einstein equation is required beyond the boundary. The boundary coordinates locate the selected geometric segment; the obstruction concerns extensions under arbitrary embeddings, not divergent coefficients in a preferred gauge.

**Precision A.** The initial-data space, all weights and derivatives, constraint equations, topology, residual genericity, chosen end, existence conclusion, and extension test are fixed. Neighborhood size and late-time cutoff are existential quantities to prove, not missing conventions. Since $U$ is Baire, $\mathcal G$ is dense and nonempty. Genericity is required within the whole specified constraint neighborhood, not within a subclass already satisfying an instability hypothesis.

**Scope: candidate formalization; conditional version; subproblem.** This replaces the previous B-grade formulation by a deliberately restricted rapid-decay version. It does not identify residual with open dense, claim genericity for arbitrary polynomial falloff, impose tail coefficients as input, or assert global inextendibility of the entire terminal boundary. Restricting initial asymptotics does not remove late radiation generated by propagation and backscattering.

## Baseline and significance

**Knowledge baseline, reviewed 2026-10-07.** The current ratings are conditional on the correctness of the relevant near-Kerr claims released by OpenAI on 6 October 2026. The marker **‡** identifies this provisional knowledge baseline; it does not certify the proofs and is distinct from **†**, which marks an incompletely specified proposition. On this baseline, [Theorem 1.2 of the square-integrable-connection paper](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Generic-Future-Inextendibility-with-Square-Integrable-Connection-Near-a-Fixed-Kerr-Spacetime-September-23-2026/paper.pdf) already bridges generic complete nonlinear vacuum Cauchy data to future inextendibility in its polynomial-symbol topology, excluding a larger class of ambient metrics than locally Lipschitz metrics. The remaining contribution is genericity within this dossier's Kerr-plus-Schwartz constraint space and the specified local selected-end horizon conclusion. The initial-data restriction is substantive, but does not restore the novelty of the first generic nonlinear inextendibility theorem.

**Earlier established results.**

[Hintz, 2606.28253v2, Theorem 13.1, Remarks 13.2–13.3 and §5.7](https://arxiv.org/pdf/2606.28253v2) provides the exterior stability framework for fixed subextremal parameters, including rapidly decaying remainders and changes of Cauchy slice. Its conclusion supplies upper decay control, not generic lower radiation bounds. Applying such exterior results end by end does not replace the complete constraint data by characteristic data. The compact-perturbation constructions discussed in Remark 5.24 provide a nonstationary baseline; the restriction is not intended to leave only the exact Kerr family.

[Dafermos–Luk](https://arxiv.org/abs/1710.01722) establish continuous extension in an interior-data class. [Gurriaran, 2603.17911v2, Theorem 4.5.1](https://arxiv.org/pdf/2603.17911v2) proves Lipschitz inextendibility near $i_+$ under prescribed Price-law asymptotics, with a nonvanishing nonaxisymmetric leading contribution. Luk–Sbierski's characteristic theorem cited above likewise assumes radiative upper and lower bounds. Neither establishes that a residual subset of the Cauchy-data space defined here supplies those hypotheses.

**Baseline refresh, 2026-10-08.** Fresh generic-Kerr and Schwartz-data searches located no theorem filling the exact topology and selected-end gaps. The current [Luk–Sbierski record](https://arxiv.org/abs/2604.04877) still describes characteristic data with radiative upper and lower bounds. [Gurriaran’s theorem](https://arxiv.org/abs/2603.17911) and [Hintz’s exterior stability](https://arxiv.org/abs/2606.28253) provide important ingredients, without supplying residuality in this constrained Schwartz class. The announced polynomial-symbol result remains the explicitly conditional baseline, with its existing proof-verification caveat.

**Pure theoretical physics: Tier 2, lower ‡.** Establishes robustness of generic failure of Lipschitz continuation when initial perturbations have no additional polynomial tails beyond the allowed Kerr parameter changes, and places the obstruction at the selected continuous Cauchy-horizon segment. The first generic nonlinear Cauchy-data bridge is already claimed in the broader polynomial-symbol setting and is not counted again. The remaining localized-data question has physical content without carrying the full significance of first establishing generic near-Kerr inextendibility.

**Mathematics: Tier 2, lower ‡.** Requires residual genericity on the specified nonlinear constraint space with every Schwartz decay weight, together with the exact local selected-end extension test. A residual set in the larger polynomial-symbol space need not restrict to a residual set here, and the announced noncompact constraint correction does not provide the necessary decay-preserving construction. This is a substantive domain extension. Whether existing machinery can be adapted or new structure is necessary remains unknown; neither possibility is counted as an additional result.

**Cross-field contribution and limits.** Tests how the relation between radiative initial data and invariant Lorentzian inextendibility behaves under a stricter asymptotic class and topology. The new paper's §§1.3 and 4.2 use a finite wave packet followed by a noncompact constraint correction; its result must not be described as merely assuming an instability-producing slow tail. The remaining issue is preserving the Kerr-plus-Schwartz class through the constrained perturbation and genericity argument. This target concerns a local horizon segment and excludes Lipschitz extensions; it does not prove full cosmic censorship, quantum singularity resolution, or inextendibility in every weak-solution class. Excluding Lipschitz extensions is weaker than excluding continuous extensions with locally square-integrable Christoffel symbols. [Van de Moortel, §2.3](https://arxiv.org/html/2501.13180v2#S2.SS3)

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 upper, low confidence. Mathematics: Tier 3 upper–Tier 2 upper, low confidence. These ranges evaluate the remaining contribution conditional on the identified announced baseline; they do not average over proof validity. The current assessment and reasons for retaining or changing it are recorded in the [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-49).

## Well-posedness and open-status check

**Verdict: PASS for the stated candidate; supported open as of 2026-09-30.** Independent checks addressed the Baire property, independent end parameters, complete constrained data, gauge marking, and the exact geodesic-endpoint extension test. Horizon existence is a conclusion, preventing a vacuous implication for data without the required boundary. The residual set is not defined by first assuming nonzero tail coefficients.

The remaining mathematical task is to prove the conclusion for a residual subset of $U$. One route would derive upper and lower radiation hypotheses strong enough for an existing interior theorem. An alternative proof need not use those precise hypotheses. In particular, the nonlinear leading coefficient discussed in Gurriaran's Remark 4.2.1 is expected to be generically nonzero but is not established there. A linear stationary tail cannot simply be imported as the nonlinear answer.

[Luk–Oh, 2404.02220v1](https://arxiv.org/abs/2404.02220v1) and [Gajic–Kehrberger, 2511.23242v1](https://arxiv.org/abs/2511.23242v1) demonstrate important dynamical and nonlinear tail phenomena, but do not supply this nonsymmetric vacuum Kerr Cauchy-data theorem. [Nützi, 2603.23484v1](https://arxiv.org/abs/2603.23484v1) constructs controlled Kerr asymptotics, including Schwartz remainders, from a small-data constraint problem near Minkowski; it is not a theorem on generic near-Kerr black-hole interiors.

The audit checked current **2603.17911v2**, **2604.04877v1**, and **2606.28253v2**, the quoted source definitions, and searches for generic Kerr Cauchy-data inextendibility and nonlinear tail results through **30 September 2026**. No proof or counterexample to this restricted candidate was located. Exact Kerr data are allowed exceptional points; continuous extendibility is compatible with the claimed absence of Lipschitz extensions. This check supports unresolved status and verifies the formulation, rather than certifying the cited proofs line by line.
