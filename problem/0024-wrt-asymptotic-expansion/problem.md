# 24. SU(2) WRT asymptotics for closed three-manifolds (half-integer version)

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-24) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-24).

Stable problem ID: 24. Reviewed 2026-09-29. **Well-posedness: Pass after clarification. Precision: A. Open status: Status uncertain.**

**Specified proposition.** For every connected closed oriented three-manifold \(M\), take the \(\mathrm{SU}(2)\) WRT invariant \(\Sha(M,\mathbf e(\hbar))\), Chern–Simons normalization, root lift, framing correction, and level convention of Wheeler's published Conjecture 1.2 (§1.1), where \(\mathbf e(x)=e^{2\pi ix}\). There exist a finite set \(S\subset\operatorname{Hom}(\pi_1M,\mathrm{SU}(2))/\mathrm{SU}(2)\), exponents \(d_\rho\in\frac12\mathbb Z\), and coefficients \(a_j^\rho\in\mathbb C\), independent of the level, such that for every real \(L\),
\[
\Sha(M,\mathbf e(\hbar))-
\sum_{\rho\in S} e^{-\mathrm{CS}(\rho)/(2\pi i\hbar)}
\sum_{\substack{j\ge0\\d_\rho+j/2<L}}
 a_j^\rho\hbar^{d_\rho+j/2}
=O_{M,L}(\hbar^L)
\]
as \(\hbar=1/n\to0^+\) along all sufficiently large integers \(n\). This selects the stronger half-integer, no-logarithm version of the asymptotic expansion conjecture; it neither assumes smooth flat moduli nor prescribes geometric formulas for the coefficients. For a finite disjoint union, define its invariant multiplicatively from its connected components; the corresponding expansion follows by multiplying the component expansions and adding their Chern–Simons phases.

**Precision A.** The invariant and phase conventions are pinned to a published formulation, the level sequence is fixed, and the finite phase set, half-integer exponents, level-independent coefficients, and remainder estimate are explicitly quantified. Singular flat connections are allowed. Half-integer powers and absence of logarithms are substantive conjectural claims, not missing definitions; uncertainty about their current status does not reduce precision.

**Scope: original conjecture, stronger half-integer version.** The original conjecture with fixed normalization.

**Existing baseline (reviewed 2026-10-08).** [Wheeler, published 8 January 2025, Conjecture 1.2 and §3](https://www.imath.kiev.ua/~sigma/2025/004/sigma25-004.pdf) states the exact half-integer version. [Andersen et al., Conjecture 1.1, Theorem 1.1 and the following discussion](https://arxiv.org/html/2510.10678v1#S1) proves the compact SU(2)-phase expansion for Seifert integral homology spheres, while its universal conjecture permits broader Puiseux powers. It explicitly separates expansion existence from growth-rate and geometric leading-coefficient conjectures. [Murakami, Corollary 11.7 and Conjecture 11.9, p. 58](https://arxiv.org/pdf/2508.21710#page=58) gives rational phase expansions for negative-definite plumbings but leaves phase identification conjectural.

[Mnev–Wernli, published 28 August 2026, Theorem 5.17 and §5.5.1/Conjecture 5.21](https://link.springer.com/article/10.1007/s00220-026-05727-w) constructs a perturbative volume class on smooth irreducible flat-connection strata. Its agreement with WRT asymptotic contributions remains explicitly conjectural; it does not control the complete WRT sequence or all singular/reducible strata. Thus the universal exact-invariant phase/power statement remains a substantive gap. No exact resolution or forbidden nonzero term for the closed uncoloured invariant was found in the targeted searches. The stronger half-integer version retains its existing status caveat.

**Pure theoretical physics: Tier 2, upper.** A proof would organize the exact SU(2) WRT invariant for every closed oriented three-manifold into finitely many actual classical phases, with half-integer powers and no logarithms to every asymptotic order. This supplies a universal quantum/classical restriction beyond both the known manifold families and the construction of formal perturbative invariants on smooth strata. It does not identify the coefficients with Feynman graphs or torsion, show that every classical component contributes, or establish a complete Chern–Simons path integral.

**Mathematics: Tier 1, lower.** The result would establish a universal asymptotic bridge between quantum topological invariants and compact flat-connection phase support, including manifolds with singular moduli. The substantive content is the allowed phases and power structure with every-order remainder estimates. Geometric formulas for the coefficients, prescribed growth exponents, and resurgence remain separate problems; their significance is not included.

**Cross-field contribution.** Directly connects quantum topology with oscillatory asymptotics governed by classical moduli spaces.

**Limits.** Distinct from the exponential knot-volume limit in [#3](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/03-colored-jones-volume-conjecture.md); their root sequences must not be conflated. Existence of the expansion does not automatically provide physical identifications of its coefficients.

**Plausible range and confidence.** Physics: Tier 2 lower–Tier 2 upper, medium. Mathematics: Tier 2 upper–Tier 1 lower, medium. These concern the contribution of a complete affirmative resolution; uncertainty about the stronger version's truth is recorded separately in open status.

## Well-posedness and open-status check

**Audit date: 2026-09-29. Verdict: clarified; precision A retained; exact-version status uncertain.**

The original statement is mathematically definite. [Andersen, Conjecture 1.1, p. 2](https://arxiv.org/pdf/1104.5576#page=2), and Wheeler's published January 2025 Conjecture 1.2 explicitly specify half-integer leading exponents and half-integer corrections. Thus those restrictions are not an editorial invention. The clarification retains them and makes the full Poincaré meaning explicit: a single choice of finite phase set and coefficients works to every absolute order along all sufficiently large integer levels. The source fixes normalization and framing conventions; switching to another level shift or root lift without translating the formula is not permitted.

Connectedness is explicit so the fundamental-group representation space has its usual meaning. The finite-disjoint-union extension is declared multiplicatively, rather than attributed to an unstated source convention. Finite products preserve the half-integer exponent class, absence of logarithms, finite phase set, and every-order estimates.

The finite set contains actual flat SU(2) connections, although their moduli space may be singular or positive-dimensional. Multiple representatives with the same Chern–Simons value may be combined. No regularity hypothesis or coefficient-level torsion formula has been added. In particular, allowing arbitrary rational exponents or logarithms would change the proposition, rather than repair a definitional omission.

Formulations genuinely vary. [Hansen's 2005 Conjectures 1.1 and 1.3](https://arxiv.org/pdf/math/0510549) already distinguish a rational-exponent expansion from additional growth-rate restrictions. The October 2025 Andersen–Han–Li–Mistegård–Sauzin–Sun formulation likewise allows \(W_S(\tau)\in\bigcup_{m\ge1}\mathbb C((\tau^{1/m}))\), with SU(2) phases and no logarithms. It explicitly calls the universal statement open and proves the Seifert integral homology sphere case. This is an available broader alternative, not a correction established by a counterexample.

The main baseline repair concerns Murakami's August 2025 preprint. Its Corollary 11.7 provides a finite rational phase set for negative-definite plumbing trees. Conjecture 11.9 still asks to identify that set with complex Chern–Simons values. This does not establish the required compact SU(2) phase support for all such manifolds. The existing generic reference to “results” must not be read as a completed proof on that entire class.

Fresh searches targeted 2025–2026 resolutions and actual non-half-integer or logarithmic counterexamples. [Andersen–Petersen's Theorem 3.4](https://arxiv.org/pdf/1803.09510#page=20) permits rational/logarithmic terms for mapping tori with special coloured links, but does not demonstrate a forbidden nonzero term for the closed uncoloured invariant. Local singular stationary-phase models also do not suffice: equal-phase contributions may cancel in the total invariant. No verified counterexample was located. Nevertheless, the freshest general formulation checked does not affirm the half-integer restriction, so its exact-version status is conservatively marked uncertain; the broader Puiseux conjecture is supported-open.

The current contribution assessment of the unchanged universal target is in the [8 October 2026 review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-24). Label the scope “original conjecture, stronger half-integer version.” Do not count complex-phase expansions, coloured-link theorems, or one manifold's resurgence package as solving this proposition.
