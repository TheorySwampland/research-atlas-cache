# 108. Higher-point reflection positivity from weak Euclidean CFT axioms

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-108)

Stable problem ID: 108. Admitted 2026-10-26.

Research and assessment date: **2026-10-26**, Asia/Shanghai.

**Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

[Admission and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/broad-expansion-third-admission-audit-2026-10-26.md) · [Initial screening, S02](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-broad-expansion-screening-2026-10-23.md#s02-higher-point-reflection-positivity-from-weak-bootstrap-axioms) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md)

Scope: a **candidate affirmative answer** to a published axiom-implication question, and a **subproblem** of full Euclidean-to-Lorentzian CFT reconstruction. The source identifies a missing implication; it does not assert a proof or establish that the affirmative answer must hold.

## Fixed proposition

For every integer \(d\geq3\), let \(\mathfrak C_d\) be the class of complete bosonic correlation-function systems satisfying **exactly Section 2.3 of Kravchuk–Qiao–Rychkov, [2104.02090v2](https://arxiv.org/html/2104.02090v2#S2.SS3)**. This is an all-point input, with its field space, adjoint, spectrum, descendant conventions, regularity, covariance and OPE data. It is not a selected finite crossing system.

Keep the source's pointwise absolute single-pair OPE condition, including its grouping of primary and descendant contributions in equations (2.35)–(2.38). Do not add simultaneous double-OPE convergence, resummed repeated-OPE convergence, full reflection positivity, or a local stress tensor. The adjective “unitary” in the source's name means its stated axioms, not an extra all-point Hilbert-space assumption.

Here is an explicit test of the conclusion. Set

\[
\Omega^-_n=\{(x_1,\ldots,x_n):0>x_1^0>\cdots>x_n^0\},
\qquad \theta(x^0,\mathbf x)=(-x^0,\mathbf x).
\]

A test word is a field tuple \(a=(\varphi_1,\ldots,\varphi_n)\), with components and descendants allowed, and \(f\in C_c^\infty(\Omega^-_n)\). Finite sums may mix different tuples and different lengths. Include the empty word with its vacuum normalization. For two test words define

\[
\begin{aligned}
B((b,g),(a,f))={}&\int_{\Omega^-_m}\!dy\int_{\Omega^-_n}\!dx\,
\overline{g(y)}f(x)\\
&\quad\times G\bigl(\chi_m^\dagger(\theta y_m),\ldots,
\chi_1^\dagger(\theta y_1),\varphi_1(x_1),\ldots,\varphi_n(x_n)\bigr).
\end{aligned}
\]

The adjoint and reflected tensor/derivative conventions are those of source Sections 2.2–2.3, equations (2.17)–(2.21); the displayed integral is equation (2.21) after changing its reflected integration variables. Thus no second, independently chosen index-reflection rule is applied to \(\dagger\).

**Conjecture.** For every \(\mathfrak C\in\mathfrak C_d\), every finite collection \(F_1,\ldots,F_r\) of test words and every \(c\in\mathbb C^r\),

\[
\boxed{\quad\sum_{i,j=1}^{r}\overline{c_i}c_j B(F_i,F_j)
\in\mathbb R_{\geq0}.\quad}
\]

No limit in insertion number is intended: the universal quantifier covers each finite collection. No reconstruction of coincident-point distributions, all-point Lorentzian continuation or OS linear-growth bound is included.

## Well-posedness audit

**Precision A.** **Pass after clarification.** The source version fixes the admissible mathematical systems; the displayed Gram test fixes what a proof or counterexample must establish. It is meaningful without first constructing a positive Hilbert space. In particular:

- Compact support strictly inside each ordered domain separates all same-side insertions, keeps them away from the reflection plane, and makes the mixed correlator integral finite by the input regularity. No short-distance extension or contact-term convention is required.
- Positivity is required for arbitrary mixed finite sums. Checking only one reflection-symmetric diagonal correlator, one field species, or a fixed insertion number would be weaker.
- The vector space used to test the form is formal. No positive-norm completion, multi-insertion state identification, or null-state decoupling is assumed in order to prove positivity. Such operations become consequences only once the form is positive.
- The admissible class includes the familiar free scalar examples. Its general theorem is therefore not merely a vacuous implication. Conversely, existence or classification of every interacting CFT is not an admission requirement.
- A counterexample must supply a complete admissible correlator hierarchy and a finite Gram test whose value is not real nonnegative. Arbitrary six-point functions appended to unrelated crossing data do not qualify.

The first new milestone is positivity on sums containing up to three insertions per word, hence correlators up to six points. This remains an internal milestone of the all-point problem, with no additional stable ID.

## Open-status audit

**Supported open, checked 2026-10-26.** [Appendix B of 2104.02090v2](https://arxiv.org/html/2104.02090v2#A2) identifies the higher-point implication as unresolved: repeated OPE truncations need not give conjugate approximants. Its stronger sufficient assumptions change the question. Section 3 supplies the low-point baseline. The current arXiv record remains at v2.

Two nearby developments do not settle the selected implication:

| Source | Established content and scope comparison |
| --- | --- |
| [Adamo–Moriwaki–Tanimoto, 2407.18222v2, Theorem 3.1](https://arxiv.org/html/2407.18222v2) | Proves conformal OS axioms for a class of unitary full vertex operator algebras in two dimensions, with additional energy, spectral-density and finiteness assumptions. Its input class is not \(\mathfrak C_d\). |
| [Antunes et al., 2312.11660v2](https://arxiv.org/html/2312.11660v2) | Develops semidefinite six-point bootstrap methods for collinear insertions. Its comb-channel positivity is not a proof of the literal weak-axiom implication for arbitrary finite smeared configurations. |

The literature search checked the source identifier, higher-point OS positivity, Euclidean CFT axioms, OPE convergence and subsequent reconstruction results through the assessment date. No matching proof or counterexample was located. This is supported literature status, not a proof that no unpublished resolution exists. OS reconstruction theorems that assume reflection positivity cannot establish the missing premise.

## Current significance

**Pure theoretical physics: Tier 2, lower.** Range: Tier 3 upper–Tier 2 upper; medium confidence. An affirmative result would show that the specified Euclidean data and OPE rules already enforce positive norms for arbitrary finite products, closing a substantial consistency gap in the bootstrap framework. It would remove a separate multipoint positivity assumption for this class. The rating does not count the construction of an interacting CFT, the sufficiency of finitely many numerical crossing equations, or complete Lorentzian reconstruction. Those require further results.

**Mathematics: Tier 2, lower.** Range: Tier 2 lower–upper; medium confidence. The direct result is a general positivity implication for analytic correlator hierarchies, connecting local conformal representation data with a positive form on all finite smeared products. It would justify a Hilbert-space quotient and completion for this test domain. Uniform growth estimates and operator-domain reconstruction remain separate. The bridge is an implication between precise axiomatic structures, not merely shared terminology.

A negative answer would show that the weak axiom package needs an additional condition. Its importance depends on how natural the counterexample is and which physically motivated condition repairs it. It would not by itself contradict the unitarity of a known CFT already constructed with a positive Hilbert space. No single counterexample rating is assigned before the mechanism is known.

## Relation to the atlas

The existing two-dimensional sewing and vertex-algebra reconstruction targets concern recovery of theories from other specified data; this problem concerns an implication among flat-space axioms in \(d\geq3\). It is also separate from the construction of the three-dimensional Ising CFT: a universal conditional theorem does not supply an interacting model satisfying its hypotheses. The present admission adds one main target and no separately counted subproblem.
