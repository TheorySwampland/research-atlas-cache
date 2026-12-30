# 2. Uniform boundedness of Hodge numbers for projective CY₃s

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-2) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Stable problem ID: 2. Reviewed 2026-09-29. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-2).

**Specified proposition.** There exists a single integer \(B\geq 0\) such that, for every smooth connected complex projective threefold \(X\) satisfying \(K_X\simeq\mathcal O_X\) and \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\), one has \(h^{1,1}(X)+h^{2,1}(X)\leq B\). The bound must be independent of \(X\); neither an effective value nor an optimal value is required.

**Precision A.** The assertion has the global quantifier order \(\exists B\,\forall X\), a fixed geometric class, and standard Hodge-number definitions \(h^{p,q}(X)=\dim_{\mathbb C}H^q(X,\Omega_X^p)\). No polarization, degree, fibration, or fundamental-group bound is an input. Writing the quantifiers explicitly is an editorial clarification of the existing uniform claim and does not lower its precision grade.

**Scope: original conjecture.** The Hodge-number boundedness question for the specified CY₃ class, a subproblem of broader Calabi–Yau boundedness and classification. It does not assert finiteness of deformation or topological types.

**Existing baseline (2026-10-08).** Fibered CY₃s are bounded by [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollaries 1.2/8.3](https://arxiv.org/html/2507.00973v1). [Filipazzi–Xu, §1.1.1](https://arxiv.org/html/2607.27048v1) still identify unrestricted dimension-three middle-Betti boundedness as open; their Hodge-bundle integrality bypasses that estimate. [September polarized estimates, Theorem 5.6](https://arxiv.org/html/2609.17513v1) depend on very ample degree and bound the Hodge-number difference. [August 2026 quartic K3-fibered scroll classifications](https://arxiv.org/abs/2608.21934) also stay inside a restricted fibered class. The remaining target is an absolute sum bound even outside those classes; no matching proof or counterexample was located in this review.

**Pure theoretical physics: Tier 2, lower.** An affirmative result would exclude sequences with unbounded numbers of geometric compactification moduli even outside the already bounded fibered classes. This is new qualitative control of low-energy field content, although no effective numerical ceiling or classification of vacua follows. The unrestricted quantifier remains substantial beyond current special-class results.

**Mathematics: Tier 1, lower.** The unrestricted uniform bound would control basic discrete invariants throughout the strict projective CY₃ class. This closes a major global boundedness gap beyond fibered and polarized results. It is weaker than deformation finiteness and does not classify varieties, but the remaining universal statement is still foundational for this class.

**Cross-field contribution.** Converts algebraic-geometric boundedness into restrictions on degrees of freedom in geometric compactification.

**Limits.** Does not imply finiteness of topological types, deformation types, flux choices, or string vacua.

**Plausible range and confidence.** Physics: Tier 2 lower–upper, medium. Mathematics: Tier 2 upper–Tier 1 lower, medium. These assess the remaining contribution of the fixed proposition as of 2026-10-08.

## Well-posedness and open-status check

**Verdict: PASS with editorial clarification; precision A; supported-open as checked on 2026-09-29.** The existing words “independent of X” already state uniformity, so the revised leading quantifiers do not change the problem. Writing \(\exists B\,\forall X\) prevents an inattentive reading as \(\forall X\,\exists B_X\), which would follow merely from finite-dimensional cohomology. No mathematical assumption needs to be invented or selected.

Connectedness, smoothness, projectivity, dimension three, trivial canonical bundle, and the two structure-sheaf vanishings fix the geometric class. The quantification includes varieties with finite nontrivial fundamental group; it does not silently impose simple connectedness or a chosen polarization. A degree-dependent bound is insufficient, as is a bound restricted to a prescribed fibration type. Since the two Hodge numbers are nonnegative integers, bounding their sum is equivalent to simultaneous uniform bounds on them, with possibly different constants. The proposition does not assert a numerical optimum, an algorithm for finding the constant, or boundedness of moduli.

The status check independently revisited the recent fibered boundedness theorem: [Engel et al., Corollary 1.2 and Corollary 8.3](https://arxiv.org/html/2507.00973). Its geometric restriction leaves a genuine gap to the universal claim. More directly, [Filipazzi–Xu, §1.1.1, 29 July 2026](https://arxiv.org/html/2607.27048v1) identify dimension-three middle-Betti boundedness as open. Their Hodge-bundle integrality result bypasses that missing estimate; it does not prove it. The searches on 29 September also checked the newly posted [polarized Chern-bound paper, Theorem 5.6](https://arxiv.org/html/2609.17513v1): its parameter \(d=H^3\) remains in the bound, and the invariant there is \(h^{1,1}-h^{2,1}\). Neither feature yields the requested absolute bound on the sum.

No source located in this audit claims a resolution or supplies a counterexample in the stated projective class. The outstanding gap is precisely a constant valid across all such threefolds without auxiliary geometric bounds. The scope description should call this the Hodge-number boundedness question, or a boundedness subproblem; it must not identify it with the stronger finiteness of deformation or topological types. This is a scope-description correction, not a weakening of the displayed target. Current significance is assessed in the [2026-10-08 full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-2).
