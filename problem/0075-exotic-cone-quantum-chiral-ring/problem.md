# 75. Abelian UV realization of the graded chiral branch of an exotic SE cone

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-75) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Full formulation and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-quantum-ring-2026-10-13.md) · [Admission record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/exotic-seven-sphere-phase-ring-circle-audit-2026-10-13.md)

Stable problem ID: 75. Formulated, audited and admitted 2026-10-13. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

Current significance assessed 2026-10-13. This is a finite-rank protected-algebra realization question with an independently specified UV class and an intrinsic branch prescription. No complete M2-brane dual is assumed.

## Specified question

Fix the graded algebra
\[
A_*=\mathbb C[u,v,x,y,z]/(uv+x^3+y^4+z^5),\qquad
R_*(u,v,x,y,z)=\frac1{47}(60,60,40,30,24).
\]
The relation has charge \(120/47\) and the residue holomorphic four-form has charge 2. The naturally oriented link is the exotic SE homotopy seven-sphere \(L(2,2,3,4,5)\), with Milnor signature 16 and \(\mu=13/14\). These geometric facts are existing baseline calculations, not conclusions of this problem.

Use exactly the class \(\mathfrak L_{\mathrm{ab}}\) in [formulation section 3](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-quantum-ring-2026-10-13.md#3-independently-defined-class-of-uv-presentations): finite three-dimensional \(\mathcal N=2\) abelian Yang–Mills–Chern–Simons presentations on spin spacetime, gauge group \(U(1)^r\) and integral electric/magnetic lattices, finitely many charged or neutral chirals, positive kinetic terms, specified parity-compatible CS matrix, and a gauge-invariant elementary polynomial superpotential of degree at most four with no linear term. Quadratic mass thresholds are specified input; background real masses and FI parameters vanish. Any critical tuning is part of the presentation. The conformal vacuum has zero expectation value for every positive-dimension gauge-invariant local operator, including monopoles; a nonzero quantum Coulomb-branch coordinate is not part of the chosen origin. Bare monopole superpotentials, extra discrete gauge groups and unspecified non-Lagrangian sectors are outside this chosen class.

For a unitary IR SCFT \(T\) at the supersymmetric origin, use the inherited \(\mathcal N=2\) algebra and its full scalar local quantum chiral ring \(\mathcal R(T)\), with all allowed dressed monopoles, exact relations, nilpotents and accidental or decoupled sectors included. Grade by the actual superconformal R generator, normalized so that a superpotential has charge 2.

Determine whether there exist \(L\in\mathfrak L_{\mathrm{ab}}\) and its unitary conformal limit \(T\) such that:

1. \(\mathcal R(T)\) is a finitely generated graded \(\mathbb C\)-algebra of Krull dimension four.
2. Exactly one minimal prime \(P\) has \(\dim(\mathcal R(T)/P)=4\), and \(P\) is homogeneous for the superconformal grading. Every other irreducible component has smaller dimension.
3. There is an exact unital graded algebra isomorphism
   \[
   \boxed{(\mathcal R(T)/P,R_{\mathrm{SC}})\cong(A_*,R_*).}
   \]

The component is selected by unique maximal dimension before comparison with the target. It is not an arbitrary removal of extra branches. No rescaling of the grading is permitted. A matching Hilbert series alone is insufficient.

A complete affirmative resolution supplies the UV data and quantum definition, proves the critical flow is unitary, fixes the actual IR R-symmetry including accidental mixing, and controls the full ring sufficiently to prove all three conditions. A complete negative resolution excludes all finite presentations in the class; bounded searches or failure of one ansatz do not suffice. Full-ring equality \(\mathcal R(T)\cong A_*\) is an optional stronger benchmark, not an additional atlas proposition.

**Precision A.** The target algebra, grading, theory class, charge lattices, origin, branch selection and equality are fixed. Existence of the unitary quantum theory and the stated conformal limit are conclusions. This uses the atlas's standard QFT definitions; it does not assume a conjectural geometric dual to define the input.

**Scope: candidate formalization; finite-rank canonical quantum chiral branch.** The class deliberately excludes many possible theories. Even a valid M2 theory could fail this branch prescription by having several four-dimensional components. A negative result would not exclude nonabelian or non-Lagrangian realizations or a holographic dual.

## Baseline and completed audits

[Liu–Sano–Tasin, Theorem 1.4](https://arxiv.org/abs/2203.08468) supplies SE existence because \(1<107/60<9/5\). The sphere graph and two exact signature computations independently certify the exotic link. The cone is outside the older sufficient-inequality domain of #73–74. Its smallest prescribed generator charge is \(24/47>1/2\), so the ring itself has no immediate scalar-unitarity obstruction. The equality of geometric and exact finite-rank superconformal gradings remains a target condition.

[Jafferis, sections 4.2 and 5.2](https://arxiv.org/abs/0911.4324v2) and [Martelli–Sparks](https://arxiv.org/abs/0909.2036) give nearby hypersurface gauge-theory constructions, not this exotic target. [Cremonesi–Mekareeya–Zaffaroni, section 6.2.4](https://arxiv.org/abs/1607.05728) exhibits extra branches/operators even in proposed \(V^{5,2}\) models. This motivates an intrinsic component statement instead of silently equating the full quantum ring with the geometric branch.

Two elementary ansatzes fail at the target grading: \(W=M(uv+x^3+y^4+z^5)\) forces the gauge-singlet multiplier to have \(R(M)=-26/47\); similarly \(W=q(x^3+y^4+z^5)\widetilde q\) forces the nonzero meson \(q\widetilde q\) to have that negative charge. Both are also outside the polynomial-degree restriction as written. Removing their extra branch from the geometric comparison cannot restore unitarity of the full theory. These are specific obstructions, not a no-go for the fixed UV class.

**Well-posedness verdict: PASS for the specified candidate formulation.** The [audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-quantum-ring-2026-10-13.md#7-well-posedness-audit) checks the independent UV input, all quantum sectors, canonical component and completion requirements.

**Open-status verdict: Status uncertain.** The [source audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-quantum-ring-2026-10-13.md#8-open-status-audit) located no construction or no-go settling this exact conjunction, but also no source recognizing it as a named open conjecture. General monopole/Hilbert-series technology does not solve the inverse existence question. Search absence is not a novelty or openness proof.

## Current significance

**Pure theoretical physics: Tier 3, upper.** An affirmative result gives an independent unitary field-theory realization of a specified protected algebra component associated with one exotic SE cone. The contribution is exact quantum and R-grading control in a concrete model. It does not provide a large-N family, full holographic dictionary, gravitational contact terms or a circle-quotient weak-coupling limit.

**Mathematics: Tier 3, upper.** An affirmative result identifies one explicit singularity coordinate ring with an intrinsically selected component of a quantum operator algebra. The cone's existence, SE geometry and smooth invariant are already known. No general construction theorem or reusable new method is assumed in this assessment.

**Plausible range and confidence.** Affirmative physics and mathematics: Tier 3 upper–Tier 2 lower, medium confidence. No † or ‡ applies. The statement is fixed, and the baseline does not depend on an atlas-designated announced proof.

**Negative answer.** Physics and mathematics: Tier 3 upper, ranges Tier 3 upper–Tier 2 lower, medium confidence. Uniform exclusion of arbitrary finite abelian presentations would constrain a natural model class, but would leave other field theories and component prescriptions available. A broader mechanism could justify reassessment once actually established.

**Cross-field contribution.** Relates an explicit exotic-link singularity and its geometric grading to the exact chiral algebra of a unitary three-dimensional quantum field theory.

## Relation to other targets and next step

This target is independent of the geometric detector [#73](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/73-exotic-seven-sphere-corrected-index-detection.md) and classical KK realization [#74](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/74-exotic-seven-sphere-kk-index-matching.md); their domains and propositions are unchanged. It does not require the locally free circle in [#76](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/76-exotic-seven-sphere-supersymmetric-circle.md): fixed-locus reductions with flavor sectors remain possible routes.

The next step is to check small presentations against the exact quantum ring and R-symmetry while continuing the prior-art search. Any candidate must account for all branches before invoking the canonical component condition. A successful finite-rank example would still not by itself identify the complete all-rank theory family needed by the [phase-reconstruction candidate](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-phase-reconstruction-2026-10-13.md).
