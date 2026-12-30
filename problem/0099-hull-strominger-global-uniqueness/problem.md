# 99. Global uniqueness for the Chern Hull–Strominger system in a fixed corrected Aeppli class

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-99)

Stable problem ID: 99. Admitted 2026-10-23.

[Admission and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/broad-expansion-second-admission-audit-2026-10-23.md) · [Broad screening](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-broad-expansion-screening-2026-10-22.md) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md)

Formulated and audited 2026-10-23. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Current significance assessed 2026-10-23. Scope: a **candidate affirmative answer** to the global uniqueness question in [Wu, 2607.15804v1, Remark 1.3 and Section 6(1)](https://arxiv.org/html/2607.15804v1). The source explicitly leaves open both uniqueness and the possibility of additional solutions away from the Kähler point. It does not state the affirmative answer as an established conjecture. The problem below fixes the Chern connection, reference geometry, normalization and quotient; it concerns these effective differential equations, not an all-orders definition of heterotic string vacua.

## Fixed data and unknowns

Fix a datum \(D=(X,J,\Omega,\kappa,E,s,\omega_0,h_0)\), where:

- \(X\) is a connected compact complex threefold, \(\Omega\) a nowhere-vanishing holomorphic three-form, and \(\kappa\) a Kähler class. Neither simple connectedness nor irreducible \(\mathrm{SU}(3)\) holonomy is imposed.
- \(E\to X\) is a fixed holomorphic vector bundle of rank \(r\geq1\), slope-stable with respect to \(\kappa\), with a fixed nowhere-vanishing holomorphic determinant section \(s\). Require \(c_2(E)=c_2(T^{1,0}X)\) in integral cohomology.
- \(\omega_0\in\kappa\) is the Ricci-flat Kähler metric. The reference bundle metric \(h_0\) is Hermitian–Yang–Mills for \(\omega_0\), normalized by \(|s|_{\det h_0}=1\) pointwise. Classical Calabi–Yau and Donaldson–Uhlenbeck–Yau theory supplies these references.

The unknowns are a smooth positive real \((1,1)\)-form \(\omega\) and a smooth positive Hermitian metric \(h\) on this same holomorphic bundle, with \(|s|_{\det h}=1\) pointwise. The complex structure and holomorphic bundle structure do not vary. There is no boundary, singular locus or weak-solution completion.

Write \(R_\omega\) and \(F_h\) for the Chern curvatures of \(T^{1,0}X\) and \(E\). Products such as \(\operatorname{Tr}F_h^2\) mean the ordinary endomorphism trace of \(F_h\wedge F_h\). The coupling and trace convention are fixed by the equations

\[
d\bigl(\|\Omega\|_\omega\,\omega^2\bigr)=0,
\qquad F_h\wedge\omega^2=0,
\qquad F_h^{0,2}=0,
\]

\[
i\partial\bar\partial\omega
=\alpha'\bigl(\operatorname{Tr}R_\omega^2-
\operatorname{Tr}F_h^2\bigr),\qquad \alpha'>0.
\]

These are [Wu, equations (1)–(3)](https://arxiv.org/html/2607.15804v1#S1). The \((0,2)\) condition is automatic for the specified Chern connection. No independent tangent-bundle connection or additional equation \(R_\omega\wedge\omega^2=0\) is introduced.

## A completely fixed corrected class

Use the real Aeppli group

\[
H_A^{1,1}(X,\mathbb R)=
\frac{\ker(\partial\bar\partial)\cap\Omega^{1,1}_{\mathbb R}(X)}
{(\operatorname{im}\partial+\operatorname{im}\bar\partial)
\cap\Omega^{1,1}_{\mathbb R}(X)}.
\]

All adjoints and orthogonal complements in the following definition use the fixed metric \(\omega_0\). On \((2,2)\)-forms set

\[
\begin{aligned}
\mathrm{KS}_0={}&
\partial\bar\partial\bar\partial^\dagger\partial^\dagger
+\bar\partial^\dagger\partial^\dagger\partial\bar\partial
+\bar\partial^\dagger\partial\partial^\dagger\bar\partial\\
&+\partial^\dagger\bar\partial\bar\partial^\dagger\partial
+\bar\partial^\dagger\bar\partial+\partial^\dagger\partial.
\end{aligned}
\]

Let \(G_0\) be its Green operator: the inverse on \((\ker\mathrm{KS}_0)^\perp\), extended by zero on the kernel. For real exact \((2,2)\)-forms define

\[
B_0\eta=\operatorname{Re}\!\left[-i\bar\partial^\dagger
\partial^\dagger G_0\eta\right].
\]

This fixes the operator in [Appendix A, equations (79)–(86)](https://arxiv.org/html/2607.15804v1#A1), including its order, sign and kernel prescription. Chern–Weil theory and the Kähler \(\partial\bar\partial\)-lemma make all arguments below exact and place them in the required domain; on them \(i\partial\bar\partial B_0\eta=\eta\).

Define, using this single operator throughout,

\[
\begin{aligned}
C_{2,\omega}&=B_0(\operatorname{Tr}R_\omega^2-
\operatorname{Tr}R_{\omega_0}^2),\\
C_{2,h}&=B_0(\operatorname{Tr}F_h^2-
\operatorname{Tr}F_{h_0}^2),\\
\beta_0&=B_0(\operatorname{Tr}F_{h_0}^2-
\operatorname{Tr}R_{\omega_0}^2).
\end{aligned}
\]

In particular, \(\beta_0\) is generally nonzero: equality of second Chern classes does not imply equality of their curvature representatives. There is no free pluriclosed addition to \(\beta_0\). Require

\[
\mathcal A_{\alpha',D}(\omega,h)
:=[\omega-\alpha'C_{2,\omega}+\alpha'C_{2,h}
+\alpha'\beta_0]_A=[\omega_0]_A.
\]

This is the explicitly normalized version of equations (11)–(14). Its representative is pluriclosed on every solution. An algebraic check gives

\[
\begin{aligned}
\omega-\alpha'C_{2,\omega}+\alpha'C_{2,h}+\alpha'\beta_0
&=\omega-\alpha'B_0(\operatorname{Tr}R_\omega^2-
\operatorname{Tr}F_h^2)\\
&=\omega-B_0(i\partial\bar\partial\omega)
\quad\text{on solutions}.
\end{aligned}
\]

Thus the reference curvature terms cancel, but the fixed background operator remains. This dossier does **not** assert that changing the background Green operator leaves the normalization unchanged. Its operator and target class are part of \(D\). It also does not identify this ordinary corrected Aeppli coordinate with every affine Aeppli class on a holomorphic string algebroid without a comparison theorem.

## Equivalence and specified question

Let \(\mathcal G_D\) consist of pairs \((\phi,\Phi)\), where \(\phi:X\to X\) is a biholomorphism preserving \(\Omega\) and \(\omega_0\), and \(\Phi:E\to E\) is a holomorphic bundle isomorphism covering \(\phi\), preserving \(s\) and \(h_0\). It acts on \((\omega,h)\) by pullback. These requirements make the equations, \(B_0\), determinant normalization and target class invariant. Arbitrary diffeomorphisms changing the fixed complex data are not in this quotient.

Denote the set of smooth positive normalized solutions by \(\mathcal S_{\alpha'}(D)\). The question is whether

\[
\boxed{\quad
\forall D\ \exists\alpha_0(D)>0\ \forall\alpha'\in(0,\alpha_0(D)):
\qquad\#\bigl(\mathcal S_{\alpha'}(D)/\mathcal G_D\bigr)=1.
\quad}
\]

The threshold may depend on the full fixed datum; it must work simultaneously for **all** solutions at each coupling. No Hölder closeness, curvature bound, convergence as \(\alpha'\to0\), membership in the perturbative component, or existence of a connecting path is assumed. The word “global” refers to all solution branches for these fixed data, not to a varying moduli space or to arbitrary values of \(\alpha'\).

A counterexample to this sufficiently-small-coupling statement requires one fixed \(D\) for which uniqueness or existence fails at arbitrarily small positive couplings. Once the local existence theorem is used, it is enough to exhibit \(\alpha'_j\downarrow0\) with at least two inequivalent solutions for that same \(D\). A pair of solutions at one finite coupling, or numerical smallness obtained by changing the reference class along the sequence, does not alone negate the displayed quantifiers.

## Well-posedness audit

**Precision A.** Objects, equations, positivity, normalization, equivalence and the small-coupling quantifier are fixed. No physical ultraviolet completion is needed to recognize a proof or counterexample to this PDE proposition.

**Well-posedness verdict: Pass after clarification.** The corrections needed beyond the screening formulation were to fix the Green inverse and all adjoints, retain \(\beta_0\), state the dependence on the background operator, and distinguish a common small-coupling threshold from a neighborhood restriction on individual solutions.

The determinant condition removes the elementary invariance \(h\mapsto c h\). For a fixed holomorphic determinant trivialization, the trace of the HYM equation forces the determinant metric to be constant by the maximum principle, so this fixes a normalization rather than adding a new local field equation. Stability makes vertical holomorphic bundle automorphisms scalar; determinant-preserving ones act trivially on the metric. The corrected class also removes overall metric rescaling: its pairings with harmonic \((2,2)\)-forms are fixed, including the strictly positive quantity \(\int_X\omega\wedge\omega_0^2\). Such an integral bound is not a curvature or compactness estimate.

An independent adversarial review found no elementary counterexample from determinant rescaling, background automorphisms, the kernel of \(\mathrm{KS}_0\), or allowing \(b_1(X)>0\). This does not establish the affirmative answer.

## Open-status audit and existing baseline

**Open-status verdict: Supported open**, checked through 2026-10-23. The direct source is Wu's explicit uniqueness question. This precise affirmative formulation is source-motivated, with the extra normalization choices declared above; it is not attributed to the author as an asserted positive conjecture.

- **Local existence and uniqueness do not settle the question.** [Wu, Theorems 1.2 and 4.7–4.8](https://arxiv.org/html/2607.15804v1) supply the local construction used as the baseline. An implicit-function theorem controls its neighborhood, not additional branches outside it. The present assessment does not count local existence as a new contribution. [Collins–Picard–Yau, 2211.03784, Theorem 1.1](https://arxiv.org/abs/2211.03784) likewise establishes existence with a prescribed balanced class of a specified form, rather than this global uniqueness statement.
- **Conditional algebroid uniqueness is insufficient.** [Garcia-Fernandez–Rubio–Shahbazi–Tipler, 1803.01873v3, Proposition 4.11](https://arxiv.org/html/1803.01873v3) assumes a connecting smooth solution of the additional nonlinear path equation (4.13). Existence of that path is not supplied for arbitrary endpoints. Its algebroid class and connection setup also need comparison with ours. [Garcia-Fernandez–Rubio–Tipler, 2004.11399v4, Theorem 6.20](https://arxiv.org/html/2004.11399v4) is an infinitesimal result under Condition A and further hypotheses, not an unconditional global theorem.
- **The Futaki obstruction is not a counterexample here.** [Garcia-Fernandez–Gonzalez Molina, 2025, Theorems 1.2 and 6.12](https://doi.org/10.1515/crelle-2025-0008) obstruct existence in a prescribed balanced class when the tangent connection is independently required to be HYM. Our system fixes the tangent Chern connection of \(\omega\), does not impose that additional instanton equation, and fixes the corrected Aeppli class instead. The obstruction cannot be transferred without checking these changes. It warns against an unrestricted existence slogan, not against the local existence baseline in this dossier.

Targeted searches for later uniqueness proofs, nonuniqueness and counterexamples found no resolution of the displayed proposition. Results for special non-Kähler constructions or complex surfaces do not establish it for arbitrary data \(D\). Supported open records the available literature; it is not a theorem excluding every unpublished result.

## Current significance

**Pure theoretical physics: Tier 2, lower.** An affirmative resolution would exclude extra metric-and-gauge branches for a broad fixed class of heterotic compactification data, turning a locally constructed branch into a globally exhaustive one for the stated equations. That is structural information beyond existence and perturbative moduli counting. Its physical scope is limited: small \(\alpha'\) by itself does not bound \(\alpha'|R_\omega|\) on hypothetical remote branches, and this effective Chern system does not define all-orders string theory or include flux quantization and all discrete sectors. No full landscape classification or vacuum-uniqueness claim is credited.

**Mathematics: Tier 2, upper.** The added theorem would be a global rigidity result for a coupled nonlinear Hermitian-metric system over all specified Kähler Calabi–Yau threefolds and stable bundles. It would exclude degeneration or additional branches that local invertibility does not control. The scope remains small positive coupling with a Kähler reference and one fixed corrected class; neither arbitrary non-Kähler reference geometry nor a complete existence-and-stability correspondence follows.

**Ranges and confidence:** physics Tier 3 upper–Tier 2 lower, medium; mathematics Tier 2 lower–Tier 2 upper, medium. These ratings assess a complete affirmative resolution beyond the cited local baseline. A negative answer would establish additional solutions or a failure of the selected global normalization statement. Its physical significance would depend on whether the additional solutions have controlled curvature and a justified string interpretation; nonuniqueness of the truncated PDE alone would not show additional exact string vacua.

## Admission recommendation and relation to the atlas

Recommend admission as an A-grade **candidate formalization of the affirmative global-uniqueness answer**, preserving the open question and its possible negative answer. No existing active dossier covers this coupled metric-and-bundle uniqueness problem. The CY transition-web and deformation-finiteness targets vary underlying geometry; this problem fixes its complex geometry and holomorphic bundle and asks whether the corrected metric equations have an additional solution branch.

A useful first subproblem is compactness for all small-coupling solutions in the fixed class, strong enough to force a subsequence into the local existence neighborhood. This is a possible route, not an assumption built into the main proposition.
