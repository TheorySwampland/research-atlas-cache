# 36. Maulik–Toda sheaf invariants equal GW-defined BPS coefficients

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-36) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-36).

Stable problem ID: 36. Reviewed 2026-09-29. **Well-posedness: Repaired. Precision: A. Open status: Supported open.**

**Specified proposition.** For every smooth projective complex threefold \(X\) with a fixed nowhere-vanishing holomorphic volume form, ample polarization \(H\), and nonzero effective class \(\beta\in H_2(X,\mathbb Z)\), let \(M_\beta\) be the moduli scheme of pure one-dimensional \(H\)-stable sheaves \(F\) with fundamental class \(\beta\) and \(\chi(F)=1\). Let \(\pi:M_\beta^{\mathrm{red}}\to\operatorname{Chow}_\beta(X)\) be the Hilbert–Chow map. Assume that its canonical d-critical structure admits global CY orientation data relative to \(\pi\), in [Maulik–Toda Definition A.4](https://arxiv.org/html/1610.07303v4). For any such orientation, let \(\phi_{M_\beta}\) be the associated perverse sheaf of vanishing cycles with \(\mathbb Q\)-coefficients and define
\[
\sum_i\chi\!\left(\operatorname{Chow}_\beta(X),
{}^{p}\!H^i(R\pi_*\phi_{M_\beta})\right)y^i
=\sum_{g\ge0}n^{MT}_{g,\beta}(y^{1/2}+y^{-1/2})^{2g},
\]
where \(\chi\) is hypercohomological Euler characteristic. Define \(n^{GW}_{h,\alpha}\) by the formal GV transform of connected, unmarked Gromov–Witten invariants:
\[
\sum_{\alpha>0}\sum_{g\ge0}
\mathrm{GW}_{g,\alpha}\lambda^{2g-2}Q^\alpha
=\sum_{\alpha>0}\sum_{h\ge0}\sum_{k\ge1}
\frac{n^{GW}_{h,\alpha}}{k}
\left(2\sin\frac{k\lambda}{2}\right)^{2h-2}Q^{k\alpha}.
\]
Here \(\alpha\) ranges over nonzero effective integral curve classes, in the Novikov completion. Prove \(n^{MT}_{g,\beta}=n^{GW}_{g,\beta}\) for every \(g\ge0\).

**Precision A.** The class of threefolds, fixed volume form, sheaf moduli, relative global CY-orientation hypothesis, coefficient field, perverse construction, and formal GW transform are fixed. Definition A.4 is the correct orientation reference. Independence among such CY orientations is established by Lemma A.5; arbitrary orientations or merely local choices cannot replace this hypothesis in the displayed global formula.

**Scope: original conjecture / conditional version.** Maulik–Toda Conjecture 3.18, with the existence hypothesis of Definition 3.7 explicit.

**Existing baseline.** Reviewed 2026-10-08. GW-defined BPS integrality and fixed-class genus finiteness are established, and the primary GW/DT(PT) correspondence supplies another curve/sheaf comparison for projective CY3s. None identifies the independently defined Maulik–Toda perverse-sheaf invariants. Local-surface, smooth-cycle and degree-two local-curve comparisons cover restricted geometries and genus ranges. The general relative CY-orientation hypothesis is retained rather than proved by this target. [Doan–Ionel–Walpuski, GW finiteness](https://annals.math.princeton.edu/articles/22419), [Pardon, primary GW/DT(PT) correspondence, v3](https://arxiv.org/abs/2308.02948v3), [Maulik–Toda, Conjecture 3.18 and Remark 3.19](https://arxiv.org/html/1610.07303v4), [Davison–Koseki, Theorems 1.2–1.3 and §1.3](https://arxiv.org/html/2408.11698v2), [Kinjo–Koseki, JEMS 2026, Conjecture 2.7](https://ems.press/content/serial-article-files/52161)

**Pure theoretical physics: Tier 2, lower.** Supplies a controlled geometric realization of unrefined topological-string BPS coefficients by the specified sheaf and vanishing-cycle model, across compact CY3s satisfying the orientation hypothesis. The contribution is substantial protected-spectrum structure beyond the existing numerical and curve-counting results. The rating does not count known integrality, finiteness or GW/DT correspondence again, and does not include a refined two-spin spectrum or full IIA/M-theory duality.

**Mathematics: Tier 2, upper.** Identifies stable-map virtual invariants with a particular perverse-vanishing-cycle construction on singular sheaf moduli throughout the stated projective class. This broad geometric correspondence remains beyond GW/DT(PT) and numerical integrality, even with global CY-orientation existence assumed. No unknown proof methods or conjectural refined upgrade are counted.

**Cross-field contribution.** Connects the BPS interpretation of topological strings to a precise perverse-cohomology construction.

**Limits.** Does not prove universal existence of CY orientations, a refined two-spin correspondence, or full type-IIA/M-theory duality. Established GW/PT correspondence alone does not identify this independently defined sheaf invariant.

**Plausible range and confidence.** Physics: Tier 2 lower–Tier 2 upper, medium. Mathematics: Tier 2 upper–Tier 1 lower, medium.

## Well-posedness and open-status check

**Original verdict: REPAIRABLE, with a specific definition-reference error. Precision after repair: A. Open-status assessment: supported-open, checked 2026-09-29.**

The original hypothesis pointed to Definition A.2 for “global CY orientation data.” In [Maulik–Toda, v4, 2018-03-30](https://arxiv.org/html/1610.07303v4), A.2 defines CY d-critical schemes and fibrations; the required orientation is defined in **A.4**. The replacement names A.4 and the Hilbert–Chow map explicitly. The orientation's square-root line bundle must descend through the Stein factorization. This is stronger than an arbitrary orientation and stronger than choosing CY orientations separately on neighborhoods in the Chow variety.

The global hypothesis is retained as an assumption, so its general existence is not being claimed. Lemma A.5 makes the resulting integers independent of the qualifying orientation. The locally defined alternative uses Definition 3.9 and Euler integration as in Remark 3.10; it cannot be substituted silently into the single global-perverse-sheaf formula. Fixing the holomorphic volume form already addresses the choice underlying the canonical d-critical structure. No extra fineness assumption is needed here: the specified Euler characteristic one gives the fine sheaf moduli and polarization independence in §3.1.

The revised formula states the coefficient field, the reduced source of Hilbert–Chow, and the meaning of the Euler characteristic. It also writes the connected GW multicover transform explicitly. These details prevent confusion with total cohomology, intersection cohomology without vanishing cycles, disconnected GW invariants, or a formal definition that builds the desired equality into the sheaf side.

The fresh search included “Maulik Toda Gopakumar 2026 correspondence,” together with checks of the original conjecture, the 2026 journal version of [degree-two local-curve comparisons](https://arxiv.org/html/2408.11698v2), and [Kinjo–Koseki, JEMS 28 (2026), Conjecture 2.7](https://ems.press/content/serial-article-files/52161). The former proves the comparison in a specific degree-two setting and certain genus ranges; the latter still separates the general CY condition from established local-curve results. Neither supplies a proof for every projective threefold in this conditional statement. No general claimed resolution or counterexample was found.

The gap is identification of two independent constructions, not numerical integrality or eventual genus vanishing on the GW side. Established GW/PT results alone leave the sheaf/perverse comparison to prove, so the scope stays conditional and all-genus. The current significance assessment is recorded in the [2026-10-08 full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-36). Search evidence supports openness without proving that no later unindexed result exists.
