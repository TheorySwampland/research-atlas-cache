# 34. Fixed-Gaussian scalar collapse in reflecting AdS₄

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-34) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Stable problem ID: 34. Reviewed 2026-09-29. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-34).

**Specified proposition.** Set the AdS radius to one and \(4\pi G=1\). Use the spherically symmetric real massless Einstein–scalar system with \(\Lambda=-3\), regular center, and normalizable reflecting boundary behavior in Bizoń–Rostworowski v5, Eqs. (1)–(8). In their coordinates,
\[
ds^2=\cos^{-2}x[-Ae^{-2\delta}dt^2+A^{-1}dx^2+\sin^2x\,d\Omega_2^2],
\qquad
\Pi=A^{-1}e^\delta\partial_t\phi.
\]
Here \(0\le x<\pi/2\); at infinity, with \(\rho=\pi/2-x\), impose the zero-source branch \(\phi=O(\rho^3)\) and the full metric/scalar asymptotics of their Eq. (8). Fix
\[
\phi(0,x)=0,\qquad
\Pi(0,x)=\frac{2\varepsilon}{\pi}
\exp\!\left[-\frac{4\tan^2x}{\pi^2\sigma^2}\right],
\qquad \sigma=\frac1{16}.
\]
Determine the initial metric from their constraints (5)–(6), with \(A(0,0)=1\) and \(\delta(0,0)=0\). Prove that for every \(\eta>0\), some \(0<\varepsilon<\eta\) has a maximal future development for this initial-boundary value problem containing a smooth closed spacelike two-sphere whose two future null expansions are strictly negative. The development is understood geometrically, up to diffeomorphism, and need not remain covered by the displayed polar coordinate chart. [Source-fixed equations and corrected Gaussian, v5](https://arxiv.org/html/1104.3702v5)

**Precision A.** The equations, regular-center constraints, Gaussian width and amplitude normalization, reflecting asymptotic branch, quantifiers, and invariant trapped-surface criterion are fixed. The Gaussian extends smoothly and flatly to the conformal boundary and is even at the center. Its scalar data tend to zero with ε, while the constraint solution tends to AdS. No choice of small-data norm is needed for this fixed family.

**Scope: candidate formalization / subproblem.** A specified existential scalar-collapse version of AdS instability.

**Existing baseline.** The source provides numerical evidence for collapse after many reflections, not a proof of collapse for a sequence of amplitudes tending to zero or of the strict trapped-surface criterion. Spherical Einstein–Klein–Gordon local evolution has a rigorous initial-boundary-value framework. Moschidis's nonlinear instability theorem uses Vlasov matter; 2026 work still distinguishes that theorem from scalar-collapse evidence. [Bizoń–Rostworowski, v5, 2011-09-02, Eqs. (1)–(9)](https://arxiv.org/html/1104.3702v5), [Holzegel–Smulevici, v2, 2011-10-31](https://arxiv.org/abs/1103.0712v2), [Moschidis, v1, 2018-12-11](https://arxiv.org/abs/1812.04268v1), [Ficek–Maliborski, 2026, §1.1](https://homepage.univie.ac.at/filip.ficek/papers/Maliborski_2026_GR24.pdf)

**Baseline refresh, 2026-10-08.** Fresh searches found no exact scalar-collapse theorem for this Gaussian family. The adjacent [Kehle–Moschidis 2026 result, abstract/main theorem](https://arxiv.org/abs/2604.12118) proves higher-Sobolev norm inflation for a quasilinear wave equation on a fixed Schwarzschild–AdS exterior; it does not establish an Einstein–scalar trapped surface. The [2026 Ficek–Maliborski discussion, §1.1](https://homepage.univie.ac.at/filip.ficek/papers/Maliborski_2026_GR24.pdf) continues to distinguish scalar evidence from rigorous Vlasov instability. Both belong to the current baseline without replacing the specified matter dynamics.

**Pure theoretical physics: Tier 2, upper.** Establishes genuine trapped-surface formation from arbitrarily weak smooth scalar pulses in the fixed reflecting-AdS family. Controlled scalar-wave collapse is a substantive dynamical result not supplied by the existing Vlasov theorem, perturbative resonance, or numerical horizon diagnostics. The rating concerns this matter-model result; generic collapse, a collapse-time law, equilibration, and vacuum AdS instability do not follow. The upper subdivision gives weight to the first controlled scalar small-data collapse theorem, while the lower subdivision remains within the sensitivity range.

**Mathematics: Tier 2, upper.** Supplies a nonlinear Einstein–scalar theorem connecting arbitrarily small data to an invariant trapped surface. This implication is not a consequence of norm inflation on a fixed background or the analogous Vlasov result. The mathematical contribution is the controlled dynamical outcome for the specified family, without anticipating new general methods.

**Cross-field contribution.** Turns a physical collapse prediction into a geometric PDE statement.

**Limits.** Does not establish generic collapse, collapse of all small data, a collapse-time scaling law, equilibration, or vacuum/nonspherical instability. Periodic solutions for other initial data do not contradict this existential claim.

**Plausible range and confidence.** Physics: Tier 2 lower–upper, medium confidence. Mathematics: Tier 2 lower–upper, medium confidence. The current assessment and reasons for retaining or changing it are recorded in the [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-34).

## Well-posedness and open-status check

**Assessment: PASS after clarification; Precision A; supported-open as checked on 2026-09-29.**

The proposed family is not a Gaussian in the compactified radius: it is the corrected tangent-radius profile in [Bizoń–Rostworowski v5, 2011-09-02, Eq. (9)](https://arxiv.org/html/1104.3702v5). Near infinity it decays like \(\exp(-c/\rho^2)\), so extension by zero is smooth with all derivatives vanishing. Near the center it is even. Thus the family does not fail the intended regularity or boundary compatibility merely because the coordinate interval has an endpoint. The metric is not freely set equal to AdS at nonzero amplitude: it must solve the radial constraints. The existing statement already required this. The regular constraint solution approaches AdS with corrections of order \(\varepsilon^2\).

The added zero-source description makes clear which reflecting boundary branch is used; the full source equations retain the metric falloffs. “Maximal development” refers to this initial-boundary problem, not the globally hyperbolic Cauchy problem without an AdS boundary. [Holzegel–Smulevici v2, 2011-10-31](https://arxiv.org/abs/1103.0712v2), establishes a local well-posedness framework for spherical Einstein–Klein–Gordon evolution. This does not prove the required global outcome.

A strictly trapped sphere is an invariant geometric conclusion. A numerical drop of \(A\) toward zero is a horizon diagnostic, not itself that conclusion, and the polar chart need not extend through the horizon. The quantifier asks only for collapsing amplitudes arbitrarily close to zero. It does not claim every small amplitude collapses, that collapse is generic, or that the collapse time obeys a universal power law.

Fresh searches for scalar AdS instability proofs, fixed-Gaussian collapse, and 2025–2026 counterevidence located no theorem or counterexample for this complete formulation. [Moschidis v1, 2018-12-11](https://arxiv.org/abs/1812.04268v1), proves nonlinear instability for Einstein–Vlasov matter, not the stated real scalar system. [Ficek–Maliborski, 2026, §1.1](https://homepage.univie.ac.at/filip.ficek/papers/Maliborski_2026_GR24.pdf), still separates this rigorous matter-model result from scalar numerical evidence. Periodic or stable scalar solutions in other families do not refute the existential fixed-family statement.

The remaining evidence gap is precisely the passage from finite numerical evolutions and perturbative energy transfer to genuine trapped-surface formation along an amplitude sequence tending to zero. Search results support open status, without certifying all unpublished work. The clarification does not enlarge the classical gravitational claim. The current physics and mathematics assessments are given in the 2026-10-08 paragraphs above.
