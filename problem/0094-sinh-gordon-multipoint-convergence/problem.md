# 94. Multipoint form-factor convergence for the sinh-Gordon field

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-94) · [Admission and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/broad-expansion-admission-audit-2026-10-22.md) · [Broad screening](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-broad-expansion-screening-2026-10-22.md) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md)

Stable problem ID: 94. Formulated, clarified and audited 2026-10-22. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Current significance assessed 2026-10-22. Scope: the elementary-field restriction of an explicit source conjecture. The target is an explicit bootstrap construction of local correlation functions, rather than existence of an unspecified theory with the same scattering function.

## Fixed data and order of operations

Use the bootstrap conventions of [Kozlowski–Simon, arXiv:2511.10800v1, Section 2.2](https://arxiv.org/html/2511.10800v1). For each coupling \(0<\mathfrak b<1/2\), set the particle mass \(m=1\) and choose \(g>0\) with

\[
g^2=\frac{16\pi\mathfrak b}{1-2\mathfrak b},
\qquad
S_{\mathfrak b}(\theta)=
\frac{\sinh\theta-i\sin(2\pi\mathfrak b)}
{\sinh\theta+i\sin(2\pi\mathfrak b)}.
\]

Freeze the elementary Hermitian field \(\Psi\) by the source's \(p_n^{(\Psi)}\) in equation (2.30), with its minimal form factor (2.25), transform (2.28), and form factors (2.32). This specifies the field, including its normalization; arbitrary solutions of the form-factor axioms are outside this row.

For \(k\ge2\), let \(\boldsymbol n=(n_{ba})_{1\le a<b\le k}\in\mathbb N_0^{\binom{k}{2}}\). Write

\[
I_{k,\mathfrak b}^{\boldsymbol n}[G]
:=\mathcal I^{(\boldsymbol n)}_{(\Psi,\ldots,\Psi)}[G]
\]

for equation (2.44), with the momentum transform (2.41), momentum convention (2.43), exchange factor (2.45), and ordered form-factor product (2.46)–(2.47). The individual terms are tempered distributions by Proposition 2.3. In particular, \(\boldsymbol n!=\prod_{a<b}n_{ba}!\), and an empty rapidity vector contributes its prescribed zero-particle form factor.

For each fixed \(\boldsymbol n\), first take the source's positive Cauchy boundary values \(\varepsilon_a\downarrow0\); only then sum over \(\boldsymbol n\). The source allows the successive boundary limits in any order; taking them in the fixed order \(\varepsilon_1,\ldots,\varepsilon_k\) is sufficient here. The crossing displacement is \(i\pi-i\varepsilon_a\), not \(i\pi+i\varepsilon_a\). Absolute convergence below concerns the resulting complex numbers after smearing and boundary limits, not absolute integrability of a singular unregularized integrand.

Set the vacuum normalization \(W_{0,\mathfrak b}=1\) and the one-point distribution \(W_{1,\mathfrak b}=0\). The latter agrees with the zero-particle value of the elementary-field formula; it is not an additional convergence question.

## Specified conjecture

For every \(0<\mathfrak b<1/2\), every integer \(k\ge2\), and every complex Schwartz test function \(G\in\mathcal S((\mathbb R^{1,1})^k)\),

\[
\boxed{
\sum_{\boldsymbol n\in\mathbb N_0^{\binom{k}{2}}}
\left|I_{k,\mathfrak b}^{\boldsymbol n}[G]\right|<\infty .
}
\]

Define \(W_{k,\mathfrak b}[G]\) by the corresponding sum without absolute values. The required result includes its continuity in the usual Schwartz topology, so that \(W_{k,\mathfrak b}\in\mathcal S'((\mathbb R^{1,1})^k)\). No uniformity as \(k\to\infty\) or as the coupling approaches either endpoint is required. All spacetime configurations are included through distributional smearing, rather than only mutually spacelike separated points.

This is a fixed restriction of Conjecture 2.5/equation (2.51) to one field. It neither quantifies over every admissible operator label nor assumes convergence in order to define its summands.

## Well-posedness audit

**Precision A.** The coupling family, physical scale, operator, summands, indices, boundary prescription, test functions and convergence statement are fixed. The open interval excludes singular endpoint normalizations while retaining the self-dual scattering parameter \(\mathfrak b=1/4\). The source's \(\mathfrak b\) must not be confused with a differently normalized coupling called \(b\) in constructive sinh-Gordon papers.

Continuity is not an unmentioned extra assumption. Enumerate the countable summands in any fixed order. They are continuous linear functionals, and the conjectured absolute convergence makes their finite partial sums pointwise bounded on the barrelled Schwartz space. Uniform boundedness therefore makes the limit continuous. Applying the same argument to finite sums with arbitrary unit-modulus coefficients also gives, for each fixed \((k,\mathfrak b)\), a common Schwartz-seminorm bound on the absolute sum. This observation does not prove convergence; it explains why demanding a distribution does not leave a separate unspecified topology.

The \(k=0,1\) conventions remove the empty-index edge case. The restriction is closed under Hermitian conjugation, permutations and taking lower-point factors: all labels remain \(\Psi\). Consequently, the conditional covariance, spectral-support, Hermiticity, locality, positivity and clustering arguments in the source's Section 3 specialize to this hierarchy, with no need to establish convergence for unrelated fields. With those results, scalar Wightman reconstruction applies to the resulting hierarchy. This is a scope check of the conditional argument, not an independent reproof of its analytical estimates.

A proof for two points, finitely many particle sectors, Euclidean configurations alone, or test functions supported away from coincidences does not resolve the displayed statement. Absolute convergence licenses changes in the order of the outer sum; it does not by itself license moving regulator limits through an infinite sum or identify pointwise Lorentzian kernels.

## Open-status audit and current baseline

**Open-status verdict: Supported open.** The source states Conjecture 2.5 explicitly. Searches through **2026-10-22**, including the elementary-field restriction and later author papers, located no proof or counterexample of this all-\(k\), all-Schwartz-function assertion. This bounded review supports openness; it is not an exhaustive absence theorem.

The following results have already supplied part of the broader program and are excluded from the remaining contribution:

- [Kozlowski, arXiv:2007.01740v3; Inventiones Mathematicae 233 (2023)](https://arxiv.org/abs/2007.01740) proves convergence for a class of spacelike two-point form-factor series. This supplies a genuine convergence theorem, but not arbitrary smeared multipoint Wightman functions.
- [Kozlowski–Simon, arXiv:2502.03894v1](https://arxiv.org/abs/2502.03894) supplies explicit, rigorous truncated multipoint expressions. Finite truncations do not settle removal of the particle-number cutoffs. The [March 2026 research seminar](https://indico.math.cnrs.fr/event/15655/) still states the convergence qualification.
- [Lechner, math-ph/0601022v3](https://arxiv.org/abs/math-ph/0601022) already constructs local theories with factorizing scattering matrices. The present question is about the specified point-field correlation hierarchy; no equality with that construction is assumed.
- [Abdelghani–Bauerschmidt–Bodineau–Dagallier, arXiv:2609.28091v2, Section 2.1](https://arxiv.org/html/2609.28091v2) establishes continuum infinite-volume sinh-Gordon measures in its \(0<b^2<1/2\) regime. Its exact mass–coupling relation remains Conjecture 2.4. The measure construction does not identify the specified bootstrap form factors or prove their multipoint summability.
- [Kozlowski–Simon, arXiv:2608.14365](https://arxiv.org/abs/2608.14365) gives form factors in the sine-Gordon model. Those formulas do not resolve the sinh-Gordon convergence question.

The elementary-field restriction has been checked separately rather than inferring that every restriction of an open general conjecture is open. Existing two-point results and truncated multipoint results fall short of precisely this restricted hierarchy.

## Current significance and limits

**Pure theoretical physics: Tier 2, lower.** A complete result supplies controlled explicit local correlators from integrable scattering data across a fixed coupling family. It closes a substantive bootstrap-to-local-field gap beyond the already available scattering description, truncated computations and two-point convergence. It receives no credit for discovering sinh-Gordon, first proving generic existence, constructing higher-dimensional QFT, or deriving a new mass–coupling formula.

**Mathematics: Tier 2, upper.** Establishes the convergence of a complete interacting point-field correlation hierarchy and its compatibility with a local Wightman theory. This goes beyond formal solutions of bootstrap equations and separate existence constructions. No general theorem for all integrable models, classification of local fields, or new analytical method is assumed in the assessment.

**Ranges and confidence:** physics Tier 3 upper–Tier 2 upper, medium; mathematics Tier 2 lower–Tier 1 lower, medium. The primary ratings concern the affirmative result. Divergence for a specific coupling, order and Schwartz test function would refute this summation claim; its physical significance would depend on whether it exposes a failure of the proposed local-field identification or only necessitates a weaker summation prescription. It would not by itself disprove existence of a sinh-Gordon theory.

The cross-field contribution is the explicit connection between factorized scattering, distributional correlation functions and axiomatic local QFT. Identification with a Euclidean constructive measure, a uniqueness theorem among all theories with the same S-matrix, scattering completeness, essential self-adjointness of every smeared field, and exponential or composite-field correlators remain separate tasks.

This is distinct from [#61](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/61-froissart-growth-elastic-unitarity.md), concerning high-energy elastic-unitarity constraints, and [#62](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/62-o4-exact-borel-reconstruction.md), concerning the Borel reconstruction of an O(4) finite-density observable. The [screening record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-broad-expansion-screening-2026-10-22.md) retains the separate mass–coupling candidate and its missing normalization choices.
