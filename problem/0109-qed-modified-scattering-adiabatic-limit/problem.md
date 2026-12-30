# 109. All-order modified scattering forms in massive-electron QED

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-109)

Stable problem ID: 109. Admitted 2026-10-26.

Research and assessment date: **2026-10-26**, Asia/Shanghai.

**Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

[Admission audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/broad-expansion-third-admission-audit-2026-10-26.md) · [Initial screening, S03](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-broad-expansion-screening-2026-10-23.md) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md)

## Fixed proposition

Scope: the **scattering subproblem of an original conjecture**, specifically the QED scattering clauses of [Duch, 1906.00940v3, Conjecture 5.12](https://arxiv.org/html/1906.00940v3#S5.SS5). The interacting-field clauses are excluded. The model is four-dimensional Minkowski QED with electron mass \(m>0\) and massless photons, in the source's Feynman-gauge BRST formulation. The coupling is a formal variable.

The following source definitions are normative, with v3 fixed throughout:

| Object | Exact definition |
| --- | --- |
| Allowed renormalization scheme \(T\) | Section 2.2, axioms A.1–A.10, with the stated fermionic conventions |
| Switching and cutoff independence | Section 2.4, equation (2.23) and its definition of the adiabatic limit |
| Free space, pairing and BRST quotient | Section 3.2 |
| Test-state domain \(\mathcal D_2\) | Section 5.4, equations (5.53)–(5.55), including the QED particle species and statistics |
| Profiles \(\eta\) and sector data \(\widehat\varrho\) | Definitions 5.1 and 5.5–5.6 |
| Modified cutoff scattering series \(S^T_{\rm mod}\) | Definitions 5.4, 5.6–5.7, especially (5.66) |
| Profile intertwiners \(V_{\rm out/in}\) | Definition 5.9 |

In particular, the sector input comprises two compactly supported finite signed measures on the positive mass hyperboloid, with \(\varrho_0(H_m)=0\), \(\varrho_1(H_m)=1\), and \(\widehat\varrho=\varrho_0+Q\varrho_1\); \(Q\) is the electric-charge operator. A profile is real Schwartz with integral one. A switching function is real Schwartz with \(g(0)=1\), and \(g_\epsilon(x)=g(\epsilon x)\).

**Conjecture.** For each \(m>0\) and each admissible sector input, there exists one complete scheme \(T\) such that, for all profiles \(\eta\), all switching functions \(g\), every integer \(n\geq0\), and every \(\Psi,\Psi'\in\mathcal D_2\), the finite limit

\[
 B^{[n]}_{\eta}(\Psi,\Psi')
 =\lim_{\epsilon\downarrow0}
 (\Psi\mid [e^n]S^T_{\rm mod}(\eta,g_\epsilon)\Psi')
\]

exists and is independent of \(g\). The resulting formal sesquilinear forms obey the scattering identity (5.94) and the BRST descent assertion (5.95), restricted to \(S_{\rm mod}\).

For explicit interpretation, the profile identity is

\[
S_{\rm mod}(\eta')
=V_{\rm out}(\eta',\eta)S_{\rm mod}(\eta)V_{\rm in}(\eta,\eta'),
\]

as an identity of formal forms, where the factors act by pullback on test vectors. BRST descent means that the form on BRST-closed test states depends only on their physical equivalence classes in the specified quotient. The source's form-commutation clause is also retained. These are requirements of the conjecture, not extra assumptions used to prove convergence.

The existential scheme is fixed **before** choosing the profile, cutoff shape, order or states. It is one compatible sequence of time-ordered products through all orders. Its coefficients may depend on the fixed theory and sector input; they cannot be adjusted anew for each cutoff or matrix element. No scheme common to every sector is asserted.

## Well-posedness audit

**Precision A.** **Pass after clarification.** The source defines the microscopic series before the limit, so an infrared-finite answer is not inserted into its definition. The algebraic and analytic success criteria can be checked without selecting an additional dynamics, dressing prescription or asymptotic equivalence.

The quantifier order closes an important loophole: proving that each finite list of tests can be repaired by a different normalization is not the same as producing a single scheme that works for all tests. Conversely, showing divergence in one poorly normalized scheme is not a counterexample. A disproof must identify one admissible sector for which **every** allowed scheme fails at least one required clause. Normalization proposals in the source's comments (5.102)–(5.106) may supply a proof strategy, but are not added here as a separate uniqueness conjecture or a stronger, arbitrarily fixed prescription.

The limit is taken coefficient by coefficient after forming the modified series. It is not a sum over perturbative orders. Nor is it a Hilbert-space strong or weak operator limit: the proposition asks for the displayed test-pair values and their formal identities. No additional continuity topology on \(\mathcal D_2\) is imposed. The domain excludes neighborhoods of pairwise coincident massive momenta, as required by its exact definition. Replacing it by arbitrary Fock vectors would change the assertion.

Profile covariance differs from cutoff independence. Two profiles label different realizations related by the specified intertwiners; their raw forms need not be equal. The cutoff function, by contrast, must disappear from the limit at fixed profile and sector. Physical states retain the source's charged-sector interpretation, so the use of an auxiliary Fock space does not impose a Wigner electron mass-shell interpretation.

BRST descent is separately required. Existence of scalar limits does not justify moving an unbounded charge through them. The source's Comment (8) identifies derivative-switching estimates needed to control the BRST remainder; the audit does not treat those estimates as already proved in all orders.

An affirmative result therefore does not establish summability in \(e\), a nonperturbative unitary scattering operator, asymptotic completeness, or the full interacting-field part of Conjecture 5.12. Equality with a particular prescription for inclusive cross sections also remains a distinct comparison.

## Open-status audit

**Supported open, checked 2026-10-26.** The pinned source states this scattering assertion as a conjecture. The [Duch–Dybalski review, 2307.06114v1, Sections 4.3 and 5](https://arxiv.org/html/2307.06114v1) distinguishes the controlled first two perturbative orders from the all-order task and explicitly leaves the latter for future work. The arXiv records checked at audit still list v3 of the original paper and v1 of the review. This is source support for the actual scattering clause, not merely for the broad infrared problem.

The nearest apparent resolutions have different conclusions:

- [Duch, 1801.10147v2](https://arxiv.org/abs/1801.10147) establishes weak adiabatic limits for Wightman and Green functions, including QED. Vacuum-correlator limits do not supply all the charged scattering-form limits above.
- [Prabhu–Satishchandran, 2402.18637v2](https://arxiv.org/html/2402.18637v2) constructs an algebraic infrared-finite scattering framework from asymptotic algebras and their evolution, with generalized completeness conditions. That does not establish this specific Epstein–Glaser cutoff-removal theorem or identify its all-order coefficients with the algebraic amplitudes.
- [Wawrzycki's Hida-operator interacting-field result](https://doi.org/10.4213/tmf10176) addresses a different field/domain formulation. Its stated interacting-field theorem does not assert convergence of these Dollard-modified scattering forms on \(\mathcal D_2\). No equivalence theorem providing the missing implication was located.
- The restrictions on Faddeev–Kulish constructions in [Prabhu–Satishchandran–Wald, 2203.14334](https://arxiv.org/abs/2203.14334) concern, in particular, massless charged matter and gravity. Those obstructions do not directly refute the specified massive-electron QED version.

Searches covered the source identifier/title, author and Dollard/modified-scattering terms, all-order QED adiabatic limits, and recent infrared-finite scattering claims. No matching all-order proof or counterexample was located. The audit compares statement scope; it does not independently verify the complete proofs of the cited alternatives. Supported open is a literature assessment through the stated date, not a guarantee against unpublished work.

## Current significance

**Pure theoretical physics: Tier 2, lower.** Range: Tier 2 lower–upper; medium confidence. The remaining advance is a controlled perturbative scattering construction in a central gauge theory with long-range interactions, including a coherent charged-sector and gauge-invariance prescription. It would establish that this concrete replacement for free asymptotic scattering works beyond the low-order baseline. The rating does not credit first discovery of soft factorization, the practical success of inclusive cross sections, or an all-purpose solution of the infrared problem. Those facts and neighboring algebraic frameworks already belong to the baseline.

**Mathematics: Tier 2, upper.** Range: Tier 2 lower–upper; medium confidence. The result would give an all-order existence theorem for a fixed family of renormalized scattering forms and compatible gauge quotients, linking distributional renormalization with long-range scattering. Its mathematical contribution is construction of the specified object beyond existing finite-order and vacuum-correlator results. It is not a construction of nonperturbative four-dimensional QED or a complete scattering theory on Hilbert space.

The screening assessments are retained after audit. A negative answer should be assessed by the obstructed clause and mechanism: failure of this exact scheme class or modifier need not invalidate other dressed-scattering constructions, QED, or infrared-safe observables.

## Relation to existing targets

This target fixes an actual perturbative gauge-theory construction and its infrared limit. It differs from [#61's high-energy S-matrix axioms](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/61-froissart-growth-elastic-unitarity.md) and from bootstrap amplitude classification. No additional stable subproblem is assigned to the source's interacting-field clause or the inclusive-cross-section comparison in this admission.
