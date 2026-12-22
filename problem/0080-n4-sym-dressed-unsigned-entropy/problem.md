# 80. Dressed unsigned BPS entropy in N=4 SYM

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-80) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Admission audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/n4-sym-atlas-admission-audit-2026-10-16.md) · [Research and source corrections](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/n4-sym-q-cohomology-research-2026-10-16.md)

Stable problem ID: 80. Formulated, audited and admitted 2026-10-16. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

## Specified question

Fix four-dimensional N=4 SU(N) SYM, N≥2, on a unit S³ in radial quantization, with theta angle zero and g_YM²=λ/N for λ>0. There is no decoupled U(1), added defect or sum over gauge groups. Fix Q=Q⁴₋ and its radial adjoint. The exact BPS space is ker{Q,Q†}; count both statistics positively and retain descendants. It is not replaced by classical or formal perturbative cohomology.

Use the physical charge normalization Z=(R1,R2,R3,J1,J2) of [2501.17217v2, §2](https://arxiv.org/html/2501.17217v2). Its charge lattice is Λ=Z⁵ ∪ (Z+1/2)⁵; absent sectors have multiplicity zero. Let d_N,λ(Z) be the finite dimension of the exact harmonic BPS space of charge Z. Set

\[
D_{N,\lambda}(\zeta,\epsilon)=
\sum_{Z\in\Lambda:\;\|Z/N^2-\zeta\|_\infty<\epsilon}d_{N,\lambda}(Z),
\qquad \log0=-\infty.
\]

Define the gravitational comparison independently of that count. Let B be the physical component of the black-hole sheet in the source's Eqs. (43)–(44), including the Bose–Fermi cone condition in §2.3.2. Thus η=(q1,q2,q3,j1,j2) obeys

\[
\frac{j_1j_2}{2}+q_1q_2q_3
=\left(q_1+q_2+q_3+\frac12\right)
\left(q_1q_2+q_1q_3+q_2q_3-\frac{j_1+j_2}{2}\right),
\]

with each of q1+q2+q3+1/2, j1j2/2+q1q2q3, and q1q2+q1q3+q2q3−(j1+j2)/2 strictly positive, on the specified cone component. Define

\[
s_{\rm BH}(\eta)=2\pi\sqrt{q_1q_2+q_1q_3+q_2q_3-(j_1+j_2)/2},
\qquad s_{\rm dress}(\zeta)=
\sup_{\eta\in B,\;\eta_i\le\zeta_i\;(i=1,\ldots,5)}s_{\rm BH}(\eta).
\]

The domain U=⋃_{η∈B}(η+R⁵_{>0}) is the open extensive-entropy region. The known black-hole sheet is part of the definition: an omitted entropically dominant phase would refute, rather than redefine, this version.

Determine whether, for every ζ∈U and every δ>0, there exists ε0>0 such that for every 0<ε<ε0 there exists λ0>0 such that for every λ>λ0 there exists N0 with

\[
\boxed{\left|N^{-2}\log D_{N,\lambda}(\zeta,\epsilon)
-s_{\rm dress}(\zeta)\right|<\delta
\quad\text{for every integer }N>N_0.}
\]

These quantifiers define large N first, then large 't Hooft coupling, then a shrinking relative charge window. They do not impose existence of a separate intermediate limit at every λ, uniform convergence over all ζ, or constancy of finite-N unsigned multiplicities on the conformal manifold.

**Precision A.** Theory, exact observable, charge lattice, domain, entropy functional, window and order of limits are fixed. A proof establishes the displayed quantified convergence. A counterexample must violate it for a fixed ζ and tolerance; a discrepancy at finitely many N, a different coupling limit, or a signed-index mismatch does not suffice.

**Scope: candidate formalization of the Dressed Concentration Conjecture.** This is the chosen exact-spectrum, planar-then-strong-coupling version, rather than a claim that every possible interpretation of the source wording is equivalent.

## Well-posedness audit

**Verdict: PASS for the specified candidate formulation.** The audit checked the standard SYM family, radial BPS definition, charge normalization, finite windows, component selection and noncircular right-hand side. The source's open EER matches U. The unresolved spectral count is the conclusion, not a missing model choice. A is assigned at the atlas's standard QFT level; this entry does not add constructive existence of four-dimensional SYM as another conclusion.

The count is taken in the exact theory before limits. Q0-cohomology, a graded Euler characteristic and the exact Hilbert-space dimension are different objects. In particular, known quantum lifting prevents using classical counts as an automatic substitute. No boundary of U or subleading entropy correction is included.

## Open-status audit

**Verdict: Status uncertain; audit completed on 2026-10-16.** [2501.17217v2, Eq. (10), §§3 and 6](https://arxiv.org/html/2501.17217v2) explicitly proposes the physical entropy prediction. Its available comparisons do not establish the exact limiting statement selected here. The conservative status records the newly fixed quantifier version, not a failure to perform the audit.

The audit also checked [2512.19946v2](https://arxiv.org/html/2512.19946v2), revised March 14, 2026. It develops an unsigned BPS trace and asymptotic localization near singularities, while distinguishing the zero-coupling integral from the projection to physical interacting states. Its dressed-saddle analysis does not prove the all-charge dressed-phase prediction; relating dressed orbifold dominance to the 2501.17217 phase transition is left beyond that analysis. It is relevant progress, not a full-scope resolution of this exact-spectrum window statement.

[2606.27955v2](https://arxiv.org/html/2606.27955v2) and the pinned [fortuity-ai release](https://github.com/davidsd/fortuity-ai/tree/2c565aa9ff70d70ea7a63d8aca841d31a5f3c623) supply finite-rank quantum lifting and classical entropy diagnostics. They do not calculate D_N,λ in the ordered limit. No matching proof or counterexample was located in the checked sources and targeted follow-up search. This is a bounded literature audit; computations in those sources were not independently reproduced here.

## Current significance

**Pure theoretical physics: Tier 2, upper.** A complete affirmative result fixes the leading unsigned five-charge BPS entropy, including dressed phases, beyond protected index matching. It supplies information about where exact supersymmetric states occur throughout an open charge region. It is not the first black-hole entropy match and does not determine individual microstates, non-BPS dynamics or the information paradox.

**Mathematics: Tier 2, lower.** The result establishes controlled simultaneous-rank and charge asymptotics of a fixed exact supersymmetric spectrum and an independently defined variational entropy. It does not pre-credit a new finite-rank cohomology presentation or an unknown proof method.

Physics range: Tier 2 lower–Tier 1 lower; mathematics range: Tier 2 lower–Tier 2 upper; medium confidence in both primary ratings. The upper physics endpoint reflects the value assigned to control of the full unsigned entropy, not an implication that all microscopic questions are solved. A minimal failure in one region is provisionally physics Tier 2 lower and mathematics Tier 3 upper; broader mechanisms require a fresh assessment. No † or ‡ is used: the statement is fixed, and no unverified announced theorem is subtracted as a required rating baseline.

**Cross-field contribution:** connects exact Q-cohomology multiplicity asymptotics with a constrained gravitational entropy maximization.

## Relation to the index and other entries

[#81](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/81-n4-sym-index-dressed-entropy.md) separately tests absolute microcanonical index coefficients, summed in four-charge windows. This unsigned statement alone does not control their cancellations. Conversely index matching cannot recover the five-charge unsigned distribution. Deriving #81 from this entry also requires a compatible no-exponential-cancellation statement and sufficient Laplace/tail control; pointwise-in-ζ asymptotics alone are insufficient.

[#82](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/82-n4-sym-e2-degeneration.md) concerns formal perturbative survival. Its affirmative answer would not by itself establish this strong-coupling exact-spectrum limit. [#39](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/39-syk-r-charge-concentration.md) is an analogous concentration problem in a different theory and is not a duplicate.
