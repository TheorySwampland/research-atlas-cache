# 37. Genus-zero DT4/GV correspondence with one degree-four insertion

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-37) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-37).

Stable problem ID: 37. Reviewed 2026-09-29. **Well-posedness: Repaired. Precision: A. Open status: Supported open.**

**Specified proposition.** Let \(X\) be any smooth projective complex fourfold with a fixed nowhere-vanishing holomorphic volume form and ample polarization \(H\). For each nonzero effective integral curve class \(\beta\in H_2(X,\mathbb Z)\), let \(M_\beta\) parametrize pure one-dimensional \(H\)-stable sheaves with fundamental class \(\beta\) and \(\chi=1\). Equip its determinant line with the Serre-duality quadratic form. Prove that there exists an orientation \(o_\beta\) of this determinant data such that its Borisov–Joyce DT4 virtual class \([M_\beta]^{\mathrm{vir}}_{o_\beta}\in H_2(M_\beta,\mathbb Z)\), in [Cao–Maulik–Toda's conventions](https://arxiv.org/html/1801.02513v1), satisfies
\[
\forall\gamma\in H^4(X,\mathbb Z),\qquad
n_{0,\beta}(\gamma)=
\int_{[M_\beta]^{\mathrm{vir}}_{o_\beta}}\tau(\gamma),
\quad
\tau(\gamma)=\pi_{M*}\!\left(
\pi_X^*\gamma\cup\operatorname{ch}_3(\mathcal E)\right).
\]
Here \(\mathcal E\) is a universal sheaf on \(X\times M_\beta\), and the two maps in the insertion are the projections. Define
\[
\mathrm{GW}_{0,\beta}(\gamma)
=\int_{[\overline M_{0,1}(X,\beta)]^{\mathrm{vir}}}
\mathrm{ev}_1^*\gamma,
\qquad
\mathrm{GW}_{0,\beta}(\gamma)
=\sum_{\substack{k\ge1,\ \alpha>0\\k\alpha=\beta}}
k^{-2}n_{0,\alpha}(\gamma).
\]
The latter sum runs over all effective integral \(\alpha\), so it also fixes the meaning of multicover division when \(H_2(X,\mathbb Z)\) has torsion. Empty sheaf moduli are allowed and contribute zero. The same orientation must work for every insertion \(\gamma\).

**Precision A.** The quantifiers are \(\forall X,\beta\;\exists o_\beta\;\forall\gamma\), with orientation existence included in the conclusion. Euler characteristic one removes strictly semistable sheaves and gives a fine proper moduli scheme. The insertion is unchanged by tensoring the universal sheaf with a line bundle from the moduli scheme. The virtual class and torsion-sensitive multicover indexing are specified; no unrestricted orientation theorem is assumed.

**Scope: original conjecture / subproblem.** The single degree-four-insertion sector of Conjecture 1.3; the sector with two degree-three insertions is excluded.

**Existing baseline.** Reviewed 2026-10-08. Compact examples, local calculations and conditional fiber-class comparisons are known. Cao's October 5 preprint claims the primary GW/DT4 correspondence in every positive degree on \(\operatorname{Tot}(\mathcal O_{\mathbb P^2}(-1)\oplus\mathcal O_{\mathbb P^2}(-2))\), with specified orientations. This is a substantive noncompact local example; its localization description does not establish the result for arbitrary projective fourfolds and all degree-four insertions. The general rating does not depend on this new claim supplying a major part of the target. [Cao, Theorem 0.1 = Theorem 1.3, v1](https://arxiv.org/html/2610.06024v1)

Cao–Qu's April 2026 revision retains orientation compatibility for the fiber-class comparison and removes an earlier flawed Hilbert-scheme argument. Local Mukai–Umemura calculations and the August 2026 equivariant CY4 wall-crossing theorem supply additional restricted comparisons and structure, not the universal GW/DT4 identity. Genus-zero GV integrality is already known. The orientability erratum leaves a topological condition in its corrected theorem but gives no counterexample to the projective sheaf target; the existential orientation quantifier remains part of this problem. [Cao–Qu, Theorems 1.1–1.2](https://arxiv.org/html/2012.04415v2), [Chung–Won, Conjecture 1.1 and Theorem 1.2](https://arxiv.org/html/2603.05823v1), [Bojko–Kuhn–Liu–Thimm, §1.2 and §4.1](https://arxiv.org/html/2608.23515v1), [orientability erratum, Corollary 1.17′](https://arxiv.org/html/1811.09658v3), [genus-zero integrality, §1.1](https://www.sciencedirect.com/science/article/abs/pii/S0001870821006150)

**Pure theoretical physics: Tier 2, lower.** Supplies a general controlled curve/sheaf realization of the specified higher-dimensional protected BPS-type sector. Its physical scope is genus zero with one degree-four insertion, narrower than all-genus compact CY3 BPS counting. The new local theorem leaves the main compact, arbitrary-class content outstanding; the rating does not include the full DT4 program, compactification dynamics, or already established integrality.

**Mathematics: Tier 2, upper.** Establishes a universal correspondence between independent stable-map and sheaf invariants on projective CY4s, including the existence of one suitable orientation for all insertions and the associated singular virtual geometry. Local examples and orientation-dependent wall crossing do not supply this general comparison. Odd-insertion and higher-genus sectors remain outside the proposition.

**Cross-field contribution.** Makes a higher-dimensional BPS counting proposal into an equality of stable-map and sheaf invariants. Product geometries relate some examples to CY3 theory, while the general fourfold problem has distinct virtual geometry.

**Limits.** Does not include genus one, odd-insertion sectors, a canonical orientation algorithm, or full compactification duality. Matching a single number by choosing a sign is insufficient.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 lower, medium. Mathematics: Tier 2 lower–Tier 2 upper, medium.

## Well-posedness and open-status check

**Original verdict: REPAIRABLE at the level of multicover notation; the orientation quantifier was already correct. Precision after repair: A. Open-status assessment: supported-open, checked 2026-09-29.**

The original shorthand \(\beta/k\) can be ambiguous when integral homology has torsion. The replacement sums over every effective \(\alpha\) with \(k\alpha=\beta\), without adding an unnecessary torsion-free hypothesis. Positive ample degree makes this a finite recursive definition. The GW invariant is now explicitly the connected one-point stable-map integral.

No additional assumption that the sheaf moduli is nonempty, smooth, or independently fine is required. Euler characteristic one excludes strictly semistable objects and yields the fine moduli in [Cao–Maulik–Toda, Remark 1.2](https://arxiv.org/html/1801.02513v1). Empty moduli contribute zero. A universal sheaf can be changed by a line bundle pulled back from \(M_\beta\); because its lower Chern-character terms vanish in this one-dimensional-support setting, its \(\operatorname{ch}_3\) insertion is unchanged. The displayed cohomological degrees pair correctly with a virtual real two-cycle.

The virtual class is the oriented Borisov–Joyce class, rather than an unspecified obstruction-theory choice. Modern algebraic constructions also treat this stable proper setting; their existence *after an orientation is supplied* must be separated from any claimed universal orientability. [Oh–Thomas, v4, §§1 and 4, 2025-07-15](https://arxiv.org/html/2009.05542v4) supplies the construction background.

The essential quantifier remains \(\exists o_\beta\,\forall\gamma\). Choosing signs independently after inspecting each insertion would weaken the problem. The [Cao–Gross–Joyce erratum, v3, 2025-03-27](https://arxiv.org/html/1811.09658v3) refutes its general gauge-theoretic orientability theorem and replaces the CY4 consequence with a result under an additional topological condition. Its stated counterexample uses the real eight-manifold SU(3); it is not a counterexample to this projective CY4 sheaf-moduli claim. Thus the target retains an unresolved existence assertion, not an undefined input.

Fresh searches included “DT4 Gopakumar 2025,” “DT4 Gopakumar 2026,” “genus zero DT4 counterexample,” and “DT-GV 2026 correspondence.” [Cao–Qu, v2, 2026-04-20](https://arxiv.org/abs/2012.04415v2) proves a fiber-class comparison under orientation compatibility and explicitly removes a flawed earlier Hilbert-scheme argument. [Chung–Won, v1, 2026-03-06](https://arxiv.org/html/2603.05823v1) still states the general primary equality as a conjecture while computing a local example. Neither resolves arbitrary compact fourfolds. No general claimed proof or counterexample was located; this is a bounded literature check.

The scope remains a single degree-four insertion. The current significance assessment, including the subsequent local-projective-plane result, is recorded in the [2026-10-08 full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-37).
