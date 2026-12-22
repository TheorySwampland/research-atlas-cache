# 82. Higher quantum lifting and E2 degeneration in N=4 SYM

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-82) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research and source audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/n4-sym-q-cohomology-research-2026-10-16.md)

Stable problem ID: 82. Formulated, audited and admitted 2026-10-16. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.** Scope: candidate formalization / formal perturbative quantum cohomology. Current significance assessed 2026-10-16.

## Specified question

Fix four-dimensional N=4 SYM with gauge group SU(N), N≥2, and Q=Q⁴₋. Use the gauge-invariant local-operator complex C_N after free-supercharge cohomology, including gaugini and both derivative directions, equations of motion, Grassmann relations and finite-N trace identities. Retain conformal descendants; do not quotient by total derivatives. The physical-letter and relative gauge-cohomology presentations use the constant gauge ghost removed.

Fix the full formal quantum differential

\[
Q(h)=Q_0+hQ_1+h^2Q_2+\cdots
\]

by the holomorphic-twist interaction and higher-bracket prescription of [Budzik–Kulp, 2512.07771v3, §§2.2.2–2.3 and 3.4](https://arxiv.org/html/2512.07771v3). Presentations related by filtration-preserving chain equivalence describe the same target. Q0 is the interacting classical differential after the free reduction; its cohomology is the leading one-loop **dilatation** BPS problem. The indices on Qr count subsequent supercharge corrections, not dilatation-loop orders.

Work blockwise at finite

\[
j=2(R_1+R_2+R_3)+3(J_1+J_2),
\]

refined by R1−R2, R2−R3 and J1−J2. Each coefficient space is finite dimensional. The differential is odd, so parity grades cohomology but does not define separate even and odd subcomplexes. Let

\[
E_1=H(C_N,Q_0),\qquad d_1[O]=[Q_1O],\qquad E_2=H(E_1,d_1).
\]

Use the reduced deformation-obstruction pages for **generic formal cohomology over C((h))**, rather than all columns of a one-sided h-adic spectral sequence. Inverting h removes boundary torsion that does not represent generic surviving states.

Determine whether, for every N≥2, every finite commuting-charge block b and each resulting parity ε,

\[
\boxed{\dim_{\mathbb C((h))}H^{\epsilon}(C_{N,b}((h)),Q(h))
=\dim_{\mathbb C}E_{2,b}^{\epsilon}.}
\]

Equivalently, all subsequent reduced obstruction differentials dr, r≥2, vanish. This is a dimension/permanent-cycle assertion, without a prescribed canonical identification of representatives at different couplings.

A proof must control all ranks, finite blocks and subsequent pages. A counterexample supplies one nonzero higher differential, certifying the source's previous-page survival and the target's nonzero class. In particular,

\[
Q_1^2+\{Q_0,Q_2\}=0,\qquad
 d_2[O_0]=[Q_2O_0+Q_1O_1],\qquad Q_0O_1=-Q_1O_0.
\]

The last class includes the E2 indeterminacy. A nonzero raw Q2, or Q2O0 alone, does not establish higher lifting.

## Completed well-posedness and open audits

**Precision A.**

**Well-posedness: PASS for the specified candidate formulation.** The gauge family, finite blocks, complete letter complex, all-orders prescription, equivalences, coefficient field and completion criterion are fixed. BMN is only an initial sector; it is not substituted for the full quantum complex. The statement concerns formal perturbation theory, not instanton corrections or exact strong-coupling cohomology.

**Open status: Status uncertain.** The inspected primary sources leave higher lifting unresolved, but the universal affirmative E2-collapse statement is this atlas's candidate, not an established named conjecture. The search through 2026-10-16 located neither its proof nor a certified nonzero higher obstruction.

The baseline includes explicit SU(2) first-quantum lifting in [2606.27955v2, §§2–3](https://arxiv.org/html/2606.27955v2); classical E1 degeneration is already false. [2610.22332v1, §§6–7](https://arxiv.org/html/2610.22332v1), submitted October 15, establishes restrictions on first-order sources and targets, not higher-page degeneration.

The pinned [fortuity-ai snapshot 2c565aa](https://github.com/davidsd/fortuity-ai/tree/2c565aa9ff70d70ea7a63d8aca841d31a5f3c623) supplies a derivative-free Q2 construction within an assumed graph form and selected vanishing d2 calculations. Its restricted construction does not define the full Q used here. This audit inspected source claims and stored records without independently reproducing them. It does not promote random finite-field ranks to characteristic-zero certificates.

## Current significance

**Pure theoretical physics: Tier 2, upper.** A positive resolution makes the first quantum differential sufficient for every finite-rank formal perturbative BPS count. Computing E2 would remain difficult; exact strong-coupling multiplicities and the entropy problem remain separate. Range: Tier 2 lower–upper; medium confidence.

**Mathematics: Tier 2, lower.** The direct advance is a structural degeneration theorem for finite-rank deformations of local-operator cohomology. It does not pre-credit unknown methods or a nonperturbative QFT construction. Range: Tier 3 upper–Tier 2 upper; medium confidence.

A single negative example is provisionally physics Tier 3 upper–Tier 2 lower and mathematics Tier 3 upper, depending on the lifting mechanism established. Neither answer automatically settles unsigned entropy. These ratings do not condition the target on correctness of the repository's incomplete computations; no † or ‡ applies.

## Subproblem and internal milestones

[#85, the R-007 second obstruction](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/85-n4-sym-r007-second-obstruction.md), is the separately tracked subproblem. The SU(2) hairy classes O1′ and O1″ of 2606.27955v2 Eqs. (3.4)–(3.5) provide further all-orders-survival milestones. Extending first-order lifting of that paper's core tower On to all n≥1 is a related calculation, not logically a subproblem of E2 degeneration. These milestones receive no additional main-table rows.
