# 44. D1–D5 BPS non-renormalization beyond second-order lifting

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-44) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-five-additions-2026-09-29.md)

Stable problem ID: 44. Reviewed 2026-09-29. **Well-posedness: Version awaiting specification. Precision: B. Open status: Open in source; formulation incomplete.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-44).

**Specified target.** Consider the finite-$N$ D1–D5 conformal theories obtained by $\mathcal N=(4,4)$-preserving exactly marginal deformation of $\operatorname{Sym}^N(T^4)$, $N\ge2$, starting at generic torus moduli. The nontrivial sector is the right-moving quarter-BPS spectrum. Use the zero momentum and winding sector and the twist-two deformation described in [Chang–Lin–Zhang, v4, §§2.2–2.3](https://arxiv.org/html/2501.05448v4). Their **Conjecture 1** asserts that second-order lifting already determines the exact BPS spectrum: surviving states undergo no further lifting.

To expose the intended comparison, let $L^{(2)}_{N,a,\Phi}$ denote the second-order effective lifting matrix for deformation direction $\Phi$ on an orbifold BPS block labelled by preserved quantum numbers $a$. Schematically, the target is
$$
b^{\mathrm{exact}}_{N,a}(\text{generic deformation})
=\dim\ker L^{(2)}_{N,a,\Phi}
$$
for every finite $N$ and every such block, with every survivor extendable to an exact BPS state. The notation is a specification aid, **not an A-grade theorem statement**: the meaning of generic deformation and exact continuation remains to be fixed below. This is the full higher-order non-renormalization target, not merely a computation of the displayed matrix.

**Precision B.** The model, initial state space, supersymmetry and leading lifting calculation are concrete. Four choices still affect the proposition:

1. Specify the allowed deformation directions and paths, including whether the claim concerns the source's particular twist-two direction or a generic combination of moduli, and define the exceptional loci excluded by “generic.”
2. Fix preserved sector labels, state transport and treatment of degeneracies. Extra symmetries of the orbifold need not remain valid gradings away from it.
3. Fix the renormalized higher-order supercharge and effective lifting construction, including contact terms, operator mixing and equivalence under scheme changes.
4. Specify completion: formal survival at every order, analytic continuation near the orbifold, or exact survival at generic finite coupling. For the full target, a formal argument needs an analytic bridge and a declared domain of continuation.

These are identifiable choices in this particular deformation problem. The grade does not reflect computational difficulty or lack of a classification of all CFTs.

**Scope: original conjecture; version awaiting specification.** The evaluated scenario is a complete affirmative resolution throughout the specified finite-$N$ family and charge sectors. Restricting to low charges, leading large $N$, or formal perturbation alone would produce a smaller result requiring reassessment.

**Existing baseline, reviewed 2026-10-08.** Leading lifting is described by projected-supercharge cohomology and has finite low-charge checks. [Chang–Lin–Zhang, v4, §1, Conjecture 1 and §3](https://arxiv.org/html/2501.05448v4) still presents full higher-order exactness as a conjecture. The remaining advance is protection and exact continuation throughout the specified family, rather than another computation of second-order lifting.

[Hughes–Shigemori, v3, §5.3, 25 August 2026](https://arxiv.org/html/2603.18138v3#S5.SS3) identifies exactness of the second-order spectrum as a requirement for full protection of their resolved elliptic genus. It also warns that an orbifold symmetry used in the first-order analysis is broken after deformation. Protected indices alone cannot exclude extra pairs of states whose signed contributions cancel.

**Pure theoretical physics: Tier 2 (subdivision unresolved) †.** An exact result across the specified finite-N family and charge sectors would make accessible second-order lifting data reliable for determining which quarter-BPS states survive the interacting deformation. It would exclude further recombination, including pairs invisible to a signed index. This is substantive information beyond existing low-charge checks, but non-renormalization alone would not evaluate every kernel, identify all black-hole microstates, or establish a bulk interpretation of each class.

**Mathematics: Tier 2, lower †.** The remaining content is a uniform vanishing of higher-order obstructions together with the declared exact continuation for this family of supersymmetric state complexes. That goes beyond preserving an index or computing a leading formal kernel. No general spectral-sequence degeneration theorem or method for arbitrary deformations is assumed to follow.

**Cross-field contribution.** The bridge is the identification of supersymmetric states with supercharge cohomology. Higher-order deformation obstructions have a direct physical interpretation as loss of BPS states. A proof must preserve that identification under the chosen completion.

**Plausible range and confidence.** Physics: Tier 2, lower–upper, low confidence. Mathematics: Tier 3, upper–Tier 2, upper, low confidence. The daggers mark the existing formulation choices; the ranges assess scope and priorities, not proof validity.

## Well-posedness and open-status check

**Verdict: retain B; do not certify a fixed open theorem.** A useful proposed subproblem is a completed filtered complex with
$$
Q(\lambda)=Q_0+\lambda Q_1+\lambda^2Q_2+\cdots,
\qquad E_1=H(Q_0),\qquad E_2=H(E_1,d_1),
$$
and vanishing higher differentials. Once filtration and convergence are specified, $E_2=E_\infty$ describes formal obstruction vanishing. It does not by itself exclude effects invisible to a power series or prove finite-coupling continuation. Nor is it a literal quotation of source Conjecture 1. The separate large-$N$ $E_1$-collapse conjecture in v1 concerned another filtration and is absent from v4; it is not evidence for this $E_2$ formulation.

The source check used current **2501.05448v4** and **2603.18138v3**, supplemented by searches for D1–D5 higher-order lifting and non-renormalization through **29 September 2026**. No general resolution was located. The latter paper discusses failure of analogous extrapolations in $\mathcal N=4$ SYM; that is not a D1–D5 counterexample. The outstanding physical assertion is protection against all further lifting, while the outstanding formulation work is the four-item list above. These are separate gaps.
