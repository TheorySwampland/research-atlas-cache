# 83. First-obstruction charge-conjugation selection in N=4 SYM

[Subproblem register](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/subproblems.md#problem-83) · [Parent #90](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/90-n4-sym-exact-finite-coupling-parity.md) · [Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-83) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research and source audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/n4-sym-q-cohomology-research-2026-10-16.md)

Stable problem ID: 83. Formulated, audited and admitted 2026-10-16. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Supported open.**

**Parent problem: [#90](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/90-n4-sym-exact-finite-coupling-parity.md).**

Current significance reassessed 2026-10-18; the 2026-10-16 ratings are retained for the unchanged first-obstruction proposition. This is now an independently numbered active research subproblem under #90, following the [admission and reassessment](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/n4-sym-exact-parity-admission-2026-10-18.md). The parent relationship is organizational, not an implication between the two propositions. The original source's unqualified full-quantum wording remains B; #90 is its separately specified A-grade strengthened completion candidate.

## Fixed objects

For every integer \(N\ge2\), use the \(SU(N)\) matrix complex \(C_N^{\mathrm{BMN}}\), its cohomology \(B_N\), and actual stable-image graviton subspace \(G_N\) in [#84's classical contract](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/84-n4-sym-classical-bmn-onset.md#fixed-classical-bmn-contract). In particular, retain non-Coulomb gravitons and all finite-rank identities.

Use the [common full perturbative contract](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/n4-sym-q-cohomology-research-2026-10-16.md#common-perturbative-contract-for-s2s4) for \(Q(h)=Q_0+hQ_1+\cdots\), with \(Q=Q^4_-\). Its full classical local-operator complex \(C_N\) includes gaugini and both derivative directions, with the specified equations of motion and no quotient by total derivatives. The first correction is the full gauge-invariant operator of [2512.07771v3, §3.1 and Appendix B](https://arxiv.org/html/2512.07771v3), transported to the stated letter normalization. An overall nonzero rescaling of the deformation parameter does not affect its kernel. Set

\[
E_1(N)=H(C_N,Q_0),\qquad d_1[O]=[Q_1O].
\]

Nilpotency of the full supercharge makes \(d_1\) a differential on \(E_1\); raw \(Q_1\) need not square to zero on operators. BMN cohomology embeds as the level-zero classical subspace. With

\[
d_{\mathrm{BMN}}=\sum_iR_i+(J_1+J_2)/2-Y\ge0,
\]

\(Q_0\) preserves this level and \(Q_1\) raises it by one. Thus there are no incoming \(d_1\) boundaries into BMN level zero. Its outgoing target must nevertheless be the full \(E_1(N)\), not a derivative-free truncation.

Let \(c=(R_1,R_2,R_3,J_1,J_2)\) be any physical BMN weight occurring in this algebra, using the letter charges of [2610.20340v1, Table 1](https://arxiv.org/html/2610.20340v1). At such a weight \(J_1=J_2\) and

\[
j(c)=2\sum_iR_i+3(J_1+J_2),\qquad
6Y(c)=j(c)+4\sum_iR_i.
\]

Thus \(Y(c)\) is a fixed integer on each nonempty BMN weight space. The differential is homogeneous but shifts individual physical weights; only its commuting charge combinations are fixed differential blocks. Write

\[
K_{N,c}=\ker\bigl(d_1:(B_N)_c\longrightarrow E_1(N)\bigr),
\qquad G_{N,c}=(G_N)_c.
\]

Charge conjugation \(C\) acts as \(X\mapsto-X^T\) on adjoint letters, including the gauge connection in covariant derivatives. It induces an involution commuting with supersymmetry. On trace words transposition reverses order with the Grassmann signs. It preserves \(K\) and \(G\), making the quotient eigenspaces below well-defined.

## Specified question

Determine whether

\[
\boxed{
\left(K_{N,c}/(K_{N,c}\cap G_{N,c})\right)^{C=(-1)^{Y(c)}}=0
\qquad\text{for all }N\ge2\text{ and every BMN weight }c.
}
\]

Equivalently, every same-parity class that survives the first obstruction is a graviton class. The intersection avoids assuming in advance that every classical graviton is protected. This is a one-way restriction: opposite parity is not asserted to imply protection.

An affirmative proof controls every rank and BMN input weight. A counterexample supplies a same-parity \(Q_0\)-class outside \(G_N\), proves \(Q_1O\) is \(Q_0\)-exact in the full target, and certifies nontriviality modulo the actual graviton image. Exact algebra over characteristic zero or an analytic proof is required; an unqualified finite-prime rank computation is insufficient.

**Scope: source-supported subproblem / candidate formalization; stronger first-order test than eventual quantum selection.** The broader goal is symmetry control of quantum BPS nongravitons. A class could pass this first test and disappear at a later obstruction. Therefore a counterexample here need not refute the source's eventual quantum selection rule.

## Existing baseline and audits

[2610.20340v1, §2.4](https://arxiv.org/html/2610.20340v1) proposes eventual opposite C-parity for quantum fortuitous states. Its same-parity \(SU(3)\) singlet at \(j=36\) is reported to lift at first order. These observations motivate, but do not prove, the stronger universal statement above.

The [fortuity-ai parity discussion, snapshot 2c565aa](https://github.com/davidsd/fortuity-ai/blob/2c565aa9ff70d70ea7a63d8aca841d31a5f3c623/summary/fortuity-summary.tex#L642-L666) supplies a graviton parity lemma and finite-sector tests. Neither establishes universal same-parity elimination. In particular, parity constraints on possible partners do not establish that a permitted pairing actually occurs. Its exploratory results were inspected, not independently recomputed.

**Precision A.** The input spaces, full target, induced differential, graviton image, involution, weights and quantifiers are fixed.

**Well-posedness verdict: PASS for the specified candidate formulation.** This version uses \(Y\) only as a classical input grading. It does not assume that letter number is an exact quantum symmetry.

**Open-status verdict: Supported open.** The October 15 paper [Non-Coulomb Q-Cohomology and Quantum Lifting, 2610.22332v1, §7](https://arxiv.org/html/2610.22332v1#S7) explicitly leaves open whether every graviton-parity fortuitous class lifts at the first quantum order, or some survive and need higher-order analysis. Our BMN-origin restriction fixes a subproblem of that stated question. No resolution of this subproblem was located through October 16. This new source changes the initial research record's provisional Uncertain status; it does not assert that the affirmative answer is accepted or likely.

The same paper, §6, establishes that induced \(d_1\) annihilates monotone classes and that nonzero images are non-Coulomb. In particular BMN monotones survive the first correction. Those results are the existing baseline, not part of the new advance credited here. We retain \(K\cap G\) in the definition, which does not need that theorem as an assumption. These source–target restrictions do not force every permitted fortuitous pairing to occur.

**Full-quantum follow-up, 2026-10-18.** The [exact finite-coupling audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/83-finite-coupling-parity-audit-2026-10-18.md) fixes an independent quantum graviton construction, actual comparison frames and the complete C1–C4 conjunction. That strengthened candidate is now admitted separately as [#90](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/90-n4-sym-exact-finite-coupling-parity.md), with precision A, a formulation pass and Status uncertain. Its equivalence to the source's verbal parent remains unproved. This first-obstruction statement keeps its own Supported open verdict and significance assessment.

## Relation to parent #90

This is a research subproblem and sufficient first-order test for BMN-origin formal parity selection, not a logical subproposition of [#90](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/90-n4-sym-exact-finite-coupling-parity.md). An affirmative result eliminates the forbidden BMN classes already at the first obstruction. It does not provide the parent's exact comparison frames, finite-coupling coverage, graviton bridge or non-BMN selection.

Conversely, the exact parent allows a same-parity BMN class to survive the first obstruction and disappear later. A counterexample here therefore need not refute #90, and #90 does not imply this first-order assertion. The [admission record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/n4-sym-exact-parity-admission-2026-10-18.md#meaning-of-the-parent-relationship) retains this distinction.

## Current significance

**Pure theoretical physics: Tier 2, lower.** An affirmative answer would impose a uniform symmetry-based restriction on first-order quantum survivors, reducing the sectors needed for their search. It determines neither their full count nor their eventual survival. This is the advance beyond isolated lifting calculations.

**Mathematics: Tier 3, upper.** It establishes a uniform relation between an involution, a deformation obstruction kernel and a stable-image cohomology quotient. The fixed result does not supply the complete deformed cohomology or a new general computational method.

**Ranges and confidence:** physics Tier 3 upper–Tier 2 lower; mathematics Tier 3 upper–Tier 2 lower; medium confidence in both. No † or ‡ applies: the admitted proposition is fixed; no atlas-designated announced-proof condition is imposed, and exploratory computations are not promoted to proofs. A minimal counterexample is provisionally Tier 3 upper in both domains. A general later-lifting mechanism would be assessed for its additional scope.

**Cross-field contribution:** uses charge conjugation to constrain a finite-rank operator-cohomology deformation. Neither this question nor universal higher-obstruction vanishing implies the other; the classical onset in #84 also remains separate.
