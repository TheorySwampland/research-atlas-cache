# 81. Superconformal-index entropy across dressed black-hole phases

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-81) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Admission audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/n4-sym-atlas-admission-audit-2026-10-16.md)

Stable problem ID: 81. Formulated, audited and admitted 2026-10-16. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

## Specified question

Consider four-dimensional N=4 SYM with gauge group SU(N), N≥2, on the unit round S³, with no defects, twists of the spatial manifold, or extra decoupled U(1). Fix the supercharge with charge vector
\[
t=\tfrac12(1,1,1,-1,-1)
\]
in the ordered physical charges Z=(Q₁,Q₂,Q₃,J₁,J₂). Its BPS condition is E=Q₁+Q₂+Q₃+J₁+J₂. Let
\[
\Lambda=\mathbb Z^5\cup(\mathbb Z+\tfrac12)^5,\qquad
\Lambda_I=\Lambda/\mathbb Zt\cong\mathbb Z^4,
\]
with the explicit quotient coordinates
\[
\pi(Z)=(Q_1+J_2,Q_2+J_2,Q_3+J_2,J_1-J_2).
\]
Thus an index coefficient identifies a whole index line, not a fixed five-charge sector. This is an explicit basis for the lattice of [2501.17217v2, §2.4](https://arxiv.org/html/2501.17217v2#S2.SS4).

Define the **exact signed coefficient** c_N(a), a∈Z⁴, by the SU(N) superconformal index
\[
\mathcal I_N(x_1,x_2,x_3,y)
=\int_{SU(N)}dU\,
\exp\!\left[\sum_{m\ge1}\frac{f(x_1^m,x_2^m,x_3^m,y^m)}m
\big(\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1\big)\right]
=\sum_{a\in\mathbb Z^4}c_N(a)x_1^{a_1}x_2^{a_2}x_3^{a_3}y^{a_4},
\]
where Haar measure has total mass one,
\[
p=y,\quad q=x_1x_2x_3/y,\qquad
f=1-\frac{(1-x_1)(1-x_2)(1-x_3)}{(1-p)(1-q)}.
\]
Expand in the chamber |x_i|,|p|,|q|<1, or equivalently in the positive physical grading j=2(a₁+a₂+a₃)+3a₄. This fixes the series and its integer coefficients independently of any gravitational conjecture. It is equivalently the (-1)^F trace at fixed four index charges. Coupling independence removes any strong-coupling limit from this particular observable.

Fix the gravitational comparison **once and for all**, rather than enlarging it after observing the index. For b=(q₁,q₂,q₃,j₁,j₂), write
\[
A(b)=q_1q_2+q_1q_3+q_2q_3-\tfrac12(j_1+j_2),\quad
P(b)=q_1q_2q_3+\tfrac12j_1j_2.
\]
Let B be the regular black-hole sheet defined by b_i+b_j≥0 for every i≠j and
\[
P=(q_1+q_2+q_3+\tfrac12)A,\qquad
q_1+q_2+q_3+\tfrac12>0,\quad P>0,\quad A>0.
\]
Use its ordinary closure \(\overline B\), and set s_BH(b)=2π√A(b). These are the fixed algebraic sheet and entropy of [2501.17217v2, Eqs. (43)–(45)](https://arxiv.org/html/2501.17217v2#S2.SS12).

For α∈R⁴ define
\[
\widehat s_{\mathrm{dress}}(\alpha)
=\sup_{\substack{b\in\overline B,\ r\in\mathbb R_{\ge0}^{5}\\ \pi(b+r)=\alpha}}s_{BH}(b),
\qquad
\mathscr D=\operatorname{int}\pi(B+\mathbb R_{\ge0}^{5}).
\]
The domain is specified by these geometric sets, without selecting a dominant index saddle. It includes the ordinary black-hole and dressed phases, including interior phase interfaces. The outer zero-entropy boundary is outside the claim. The feasible set is bounded at fixed α: the pairwise charge inequalities bound the index-line parameter, and b≤b+r then bounds b. Hence the comparison supremum is finite. It equals the dressed five-charge entropy maximized along the index line.

For ε>0 put
\[
W_{N,\epsilon}(\alpha)=\{a\in\mathbb Z^4:\|a/N^2-\alpha\|_\infty<\epsilon\},\qquad
L_{N,\epsilon}(\alpha)=N^{-2}\log\!\left(1+\sum_{a\in W_{N,\epsilon}(\alpha)}|c_N(a)|\right).
\]
Determine whether, **for every α∈D**,
\[
\boxed{
\lim_{\epsilon\downarrow0}\liminf_{N\to\infty}L_{N,\epsilon}(\alpha)
=\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}L_{N,\epsilon}(\alpha)
=\widehat s_{\mathrm{dress}}(\alpha).}
\]
The limits first take N→∞ through all integers at fixed window, then shrink the window. The summand is the absolute value of each already-signed index coefficient. This is neither the absolute value of a signed window sum nor unsigned five-charge cohomology counting. Internal boson–fermion cancellation along every index line remains present. Since a fixed window contains only O(N⁸) lattice points, this definition has the same exponential rate as a local maximum of |c_N|. The 1 handles empty or vanishing windows without silently discarding N subsequences.

An affirmative solution must control the exact integral's coefficients throughout D, not merely find a saddle with the desired action. A negative solution can establish a different limiting rate, separated upper/lower rates, or failure of the specified equality at one fixed α. Finite-N discrepancies and isolated zero coefficients do not suffice.

**Scope: candidate formalization / subproblem of the source's index prediction.** The local envelope is a deliberate weakening of an unsmoothed coefficient-by-coefficient claim. It is not an assertion of the source's full unobstructed-saddle conjecture, an existence proof for dressed bulk geometries, or reconstruction of unsigned BPS dimensions. No assumption that #80 holds is included in the proposition.

## Audits and existing baseline

**Precision A.**

**Well-posedness: PASS for the specified candidate formulation.** The theory, global form, charge quotient, exact coefficient formula, reference sheet, domain, absolute-value prescription and order of limits are explicit and independent of the conclusion. No choice of saddle, averaging kernel, coupling sequence or zero-coefficient subsequence remains. A proof of a grand-canonical saddle contribution alone leaves the coefficient asymptotics and dominance obligations unresolved.

**Open status: Status uncertain for this exact window version.** [2501.17217v2, §§1.3, 4 and 6](https://arxiv.org/html/2501.17217v2#S1.SS3) proposes the unobstructed-saddle relation and asks for analytic verification of its dressed-phase predictions. Its finite-N evidence and existing ordinary-black-hole matches are part of the baseline. They are not a proof of the present universal microcanonical statement. The added window prescription is the atlas's formalization, not a theorem or verbatim conjecture attributed to those authors.

Two follow-ups matter. [Deddo–Pando Zayas–Zhou, 2502.01614v2](https://arxiv.org/abs/2502.01614v2) reports finite-rank U(N) evidence for deviations from ordinary black-hole entropy using direct and giant-graviton computations. [Cabo-Bizet, 2512.19946v2, §3.3 and conclusions](https://arxiv.org/html/2512.19946v2#S3.SS3) studies additional matrix-integral saddles and asymptotic index/degeneracy relations. It explicitly leaves the identification of the proposed dressed-saddle transition with the dressed gravitational phases beyond its scope; generic saddle actions and the bulk interpretation remain unfinished. Its selected asymptotic regimes do not establish the quantified finite-intensive-charge window formula above. This audit neither independently verifies nor relies on its broader unsigned-localization claim.

Primary-source searches through 2026-10-16 covered the exact source title, its arXiv ID, unobstructed-saddle wording and dressed-index follow-ups. No proof or counterexample of this exact proposition was located. This search result supports retaining Status uncertain, not a claim of exhaustive literature coverage. The source's broader conjecture is explicitly open; the atlas's particular regularization is newly specified.

## Current significance

**Pure theoretical physics: Tier 2, upper.** A complete affirmative answer would establish the full leading microcanonical entropy across dressed phases of a central AdS₅/CFT₄ example, including changes in dominance beyond ordinary black-hole matching. This supplies substantial information about cancellations and which gravitational phases the protected observable detects. The assessment counts this remaining extension, not the already-established ordinary-black-hole successes. It does not credit complete black-hole microstate counting, a general AdS/CFT proof, subleading entropy or new methods not forced by the proposition.

**Mathematics: Tier 2, lower.** Gives a controlled large-rank coefficient asymptotic for an explicitly fixed family of signed gauge-invariant generating functions, with a geometric variational answer across phase changes. Its mathematical content is sharper than identifying formal stationary points; no general theorem for unrelated gauge theories is presumed.

**Plausible ranges and confidence:** physics Tier 2 lower–Tier 2 upper, medium; mathematics Tier 3 upper–Tier 2 upper, medium. No †: the admitted statement is fixed. No ‡: no newly announced proof is adopted as a necessary conditional baseline.

A negative answer requires interpretation. A mere mismatch caused by this envelope's treatment of a narrow interface is a focused Tier 3 result; a controlled exponential failure throughout a dressed phase would merit Tier 2 because it would change the proposed cancellation or gravitational dominance mechanism. Neither outcome alone refutes AdS/CFT or decides #80.

## Relation to #80 and first milestones

The [unsigned five-charge statement #80](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/80-n4-sym-dressed-unsigned-entropy.md) and this signed four-charge statement are independent atlas targets. #80 needs additional cancellation control to imply this result; this result cannot recover the five-charge dimensions. Their shared dressing functional does not merge their completion criteria. The first milestone is a controlled microcanonical asymptotic in one genuinely dressed open phase, including all competing contributions and the specified coefficient envelope, followed by transitions and unequal-charge sectors.
