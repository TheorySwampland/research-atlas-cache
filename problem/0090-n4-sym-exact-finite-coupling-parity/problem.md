# 90. Exact finite coupling parity selection in N=4 SYM

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-90) · [First-obstruction subproblem #83](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/83-n4-sym-first-obstruction-parity.md) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Full formulation and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/83-finite-coupling-parity-audit-2026-10-18.md) · [Admission and significance assessment](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/n4-sym-exact-parity-admission-2026-10-18.md)

Stable problem ID: 90. Formulated, audited and admitted 2026-10-18. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

Current significance assessed 2026-10-18. The assessed result is the complete exact finite-coupling conjecture below, including existence of comparison frames, exact cusp limits, full coverage, the graviton bridge and parity selection. It is a strengthened candidate formalization of the physical goal, not an established equivalent of the source's verbal conjecture.

## Fixed objects and comparison

The definitions and normalization conditions in [the formulation contract, §§1–3](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/83-finite-coupling-parity-audit-2026-10-18.md#1-exact-theory-and-quantum-graviton-space) are incorporated into this statement in full. In particular:

- For every N >= 2, use vacuum local operators of exact SU(N) N=4 SYM on the unit radial three-sphere, Q = Q^4_-, every finite coupling g > 0 and every theta modulo 2pi. Keep derivatives, descendants and actual finite-N identities. No restriction to generic couplings, BMN origins or a regular interval is imposed.
- Let \(\mathscr H\) be exact harmonic Q-cohomology. Define \(\mathscr G\) independently as the span of the identity and all finite regular cohomological OPE products of all exact half-BPS multiplet cohomologies, with all multiplicities, descendants and parenthesizations. The product is the specified Bochner–Martinelli mode of the punctured OPE. Neither parity nor Cartan restriction defines \(\mathscr G\).
- At each physical weight c, use the finite free-BPS Wick space W, the Q_0-harmonic classical cohomology E_1, its actual stable-image graviton space G^cl and its fixed increasing Y filtration.
- Admissible exact comparison frames satisfy actual correlation-function and radial-Gram limits, graph-norm compatibility with the normalized first interacting Q_0 and its adjoint, and compatibility with the fixed free superconformal action. The same global probe assignment supplies source and target frames. The quantifier is existence of a frame and the conclusion for every admissible frame; this includes additional invariance requirements, not merely an unspecified preferred comparison.

Write \(J_g:W_{N,c}\to V_{N,c}(g,\theta)\) for the Gram-normalized isometry and \(P_H,P_G\) for the exact orthogonal projections onto \(\mathscr H\) and \(\mathscr G\). Define

\[
A_H(g)=J_g^\dagger P_H(g,\theta)J_g,\qquad
A_G(g)=J_g^\dagger P_G(g,\theta)J_g.
\]

These are actual finite-coupling operators. A formal perturbation series does not substitute for them. Classical Y is only a boundary grading, not an exact quantum charge or an individual-state transport label.

## Specified conjecture

For every N >= 2 and every theta, admissible frames exist. For every such frame and every physical charge c, assert the following conjunction, using the exact [C1–C4 contract](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/83-finite-coupling-parity-audit-2026-10-18.md#4-specified-exact-completion-candidate).

**C1. Exact cusp limits.** For C-invariant subspaces \(G_0\subset S_0\subset E_{1,c}\subset W_{N,c}\),

\[
A_H(g)\longrightarrow P_{S_0},\qquad
A_G(g)\longrightarrow P_{G_0}
\quad(g\to0^+)
\]

in operator norm.

**C2. Full finite-coupling coverage.** For every finite g > 0 and epsilon = +/-1,

\[
\dim\mathscr H_{N,c}(g,\theta)^{C=\epsilon}
=\dim S_0^{C=\epsilon},\qquad
\dim\mathscr G_{N,c}(g,\theta)^{C=\epsilon}
=\dim G_0^{C=\epsilon}.
\]

This excludes unrepresented sectors and dimension jumps along each fixed-theta ray, including isolated special points.

**C3. Graviton bridge.**

\[
G_0=S_0\cap G^{\rm cl}_{N,c}.
\]

This identifies surviving classical gravitons, without asserting that every classical graviton survives.

**C4. Parity selection.** For \(L_0=S_0/G_0\), set

\[
F_yL_0=\bigl((S_0\cap F_y^Y E_{1,c})+G_0\bigr)/G_0.
\]

Require

\[
\boxed{\left(\operatorname{gr}^Y_y L_0\right)^{C=(-1)^y}=0
\quad\text{for every integer }y.}
\]

Frame existence and C1–C3 are conclusions, not assumptions used to restrict C4 to a favorable class of states. The target includes nonperturbative effects through the exact projectors. A complete proof establishes the entire conjunction. A negative answer identifies which requirement fails; a failure of comparison or coverage alone is not a physical parity counterexample.

## Audit conclusions and source scope

**Precision A.** **Well-posedness verdict: Pass for the specified candidate formulation.** The [completed audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/83-finite-coupling-parity-audit-2026-10-18.md#5-well-posedness-audit) fixes the independent quantum graviton space, coupling domain, actual comparison limits, equivalences, quantifiers and quotient filtration. Its rejected free-phase comparison prescription remains recorded. Existence of the specified comparison objects is part of the conjecture, so being unproved does not itself lower precision.

**Open-status verdict: Status uncertain.** The [2026-10-18 source audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/83-finite-coupling-parity-audit-2026-10-18.md#6-open-status-audit) found neither a complete proof nor a direct refutation of this strengthened candidate. [2610.20340v1, §2.4](https://arxiv.org/html/2610.20340v1#S2.SS4) motivates eventual quantum parity selection. [2610.22332v1, §§6–7](https://arxiv.org/html/2610.22332v1#S7) supplies first-order lifting restrictions and leaves a universal first-order question open. Neither specifies or settles this complete exact comparison. Source-supported openness of a related question is not transferred to the new conjunction.

The original verbal parent remains B as an unqualified source formulation. This A-grade candidate is a new, explicitly strengthened completion; its equivalence to that source formulation has not been proved.

## Relation to first-obstruction subproblem #83

[#83](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/83-n4-sym-first-obstruction-parity.md) is retained under #90 as an independently numbered **research subproblem and first-order diagnostic**. This is an editorial relationship, not a claimed logical implication in either direction.

An affirmative #83 removes same-parity BMN nongravitons at the first obstruction and therefore suffices for the corresponding BMN-origin formal survivor restriction. It does not establish frame existence, C1–C3, the non-BMN part of C4 or exact coverage at all finite couplings. Conversely, #90 allows same-parity classical classes to survive the first obstruction and disappear later, so it does not require an affirmative #83. A counterexample to #83 need not refute #90.

#83 retains its own A / Pass / Supported open audit and its physics Tier 2 lower, mathematics Tier 3 upper assessment. Its narrower proposition and rating are not absorbed into this row. Formal E2 degeneration in [#82](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/82-n4-sym-e2-degeneration.md) also remains distinct: this exact conjecture does not determine which perturbative page removes a class.

## Current significance

**Knowledge baseline, 2026-10-18.** Exact charge conjugation, protected half-BPS multiplets, the cohomological product framework, finite-sector cohomology calculations and first-order source–target restrictions already exist. The additional result assessed here is the universal exact comparison and selection conjunction. Standard exact N=4 SYM is the theory being studied, not a new QFT construction supplied by this proposition.

**Pure theoretical physics: Tier 2, upper.** A proof would give exact structural control of the interacting 1/16-BPS sector at every rank and finite coupling: no missing sectors or jumps along the specified rays, a quantum–classical graviton correspondence, and a parity restriction on the full nongraviton boundary quotient. The principal increase over #83 comes from exact coverage and the graviton bridge, together with extending selection beyond BMN origins. It would not determine the surviving spaces or their degeneracies, compute unsigned black-hole entropy, identify all bulk microstates, or establish a full duality. Those limits keep the assessment below Tier 1.

**Mathematics: Tier 2, lower.** The result relates an exact SCFT cohomology subspace generated by a specified OPE operation to filtered classical operator cohomology, with multiplicity constancy along every fixed-theta ray and an involution constraint. This is a structural correspondence beyond a focused obstruction-kernel statement. It supplies neither a classification of the full cohomology nor a general theorem for arbitrary deformations or SCFTs.

**Ranges and confidence:** physics Tier 2 lower–Tier 2 upper, medium; mathematics Tier 3 upper–Tier 2 upper, medium. No dagger marker is needed because the proposition is fixed. No conditional-proof-baseline marker is introduced merely by the Uncertain open status or by citing recent results.

**Negative answers are clause-specific.** A failure caused by the comparison prescription is a focused formulation result, not automatically a Tier 2 physical advance. A genuine finite-coupling multiplicity jump violating C2 may merit physics Tier 2, according to its sector and mechanism. A failed C3 distinguishes the two graviton constructions and requires its own scope assessment. A minimal forbidden C4 eigenspace, with the relevant C1–C3 certified, is provisionally physics Tier 3 upper–Tier 2 lower and mathematics Tier 3 upper; a general mechanism could warrant more. No negative answer automatically inherits the full affirmative rating.

**Cross-field contribution:** an exact operator-cohomology and OPE construction is compared with a filtered classical complex and stable image. The correspondence is explicitly part of the claimed result; unknown methods or further applications receive no advance credit.
