# 50. Type-II Calabi–Yau threefold degenerations: the b ≤ 19 bound

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-50) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-swampland-landscape-research-2026-10-04.md)

Stable problem ID: 50. Reviewed 2026-10-04. **Well-posedness: Pass. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-50).

**Specified proposition.** For every proper flat projective degeneration $f:\mathcal X\to\Delta$ over the complex unit disk, smooth over $\Delta^*=\Delta\setminus\{0\}$, assume that each noncentral fiber $X_t$ is a smooth connected projective threefold satisfying
$$
K_{X_t}\simeq\mathcal O_{X_t},\qquad H^1(X_t,\mathcal O_{X_t})=H^2(X_t,\mathcal O_{X_t})=0.
$$
After a finite base change making the monodromy $T$ on $H^3(X_t,\mathbb Q)$ unipotent, set $N=\log T$. Let $(H^3_{\lim},W,F_{\lim})$ denote the resulting limiting mixed Hodge structure. Suppose the degeneration is of type II:
$$
N\ne0,\qquad N^2=0,\qquad N(F^3_{\lim})\ne0.
$$
If $I^{p,q}$ is the Deligne bigrading, define
$$
b=\dim_{\mathbb C}I^{2,2}=\dim_{\mathbb C}I^{1,1}=\operatorname{rank}_{\mathbb Q}N-2.
$$
Then **$b\le19$**, independently of the family and of $h^{2,1}(X_t)$.

**Precision A.** The family, limiting Hodge structure and integer are fixed. The type-II condition includes the limiting Hodge line; $N^2=0$ alone would also admit finite-distance degenerations that are outside this question. Base change multiplies $N$ by a positive integer and leaves its rank unchanged. A counterexample must be a geometric family meeting these hypotheses, not merely abstract allowed Hodge data. Neither a Tyurin decomposition nor the Emergent String Conjecture is assumed.

**Scope: original-conjecture subproblem / conditional version.** This is the numerical bound in equation (6.7) of [Hassfeld–Monnee–Weigand–Wiesner, 2504.01066v2, Conjecture 2](https://arxiv.org/html/2504.01066v2#S6.SS2), restricted explicitly to projective CY3 families. Their full prediction specifies a semistable central-fiber geometry; that stronger conclusion is not part of this row. Section 2.1 supplies the type-$\mathrm{II}_b$ convention. Abstract Hodge constraints give $b\le h^{2,1}-1$, so new content begins at $h^{2,1}>20$.

**Existing baseline (2026-10-08).** [Hassfeld–Monnee–Weigand–Wiesner v3, Conjecture 2 and equation (6.7)](https://arxiv.org/html/2504.01066v3), the January 2026 published version, retains the numerical bound as conjectural beyond the Tyurin evidence. [Type III/IV and multiparameter work](https://arxiv.org/abs/2509.07056v2) and [type-II₀/NS5 analysis](https://arxiv.org/abs/2510.02435v2) treat neighboring sectors. [Monnee, 2610.00470v1, Theorem 1.1 and §3](https://arxiv.org/html/2610.00470v1) establishes a multiparameter Weil–Petersson distance criterion, including abstract CY-type variations; it does not constrain b or construct stable BPS towers. The remaining issue is the geometric rank bound for arbitrary allowed type-II families, without assuming the predicted central-fiber geometry.

**Pure theoretical physics: Tier 2, lower.** The bound would exclude asymptotic compactification data permitted by abstract Hodge constraints, giving a quantitative geometric test of a critical-string-emergence prediction. The new distance criterion does not supply that restriction. This rating credits the numerical test, without treating it as construction of the emergent string, proof of universal emergence, or control of axion ranges.

**Mathematics: Tier 2, upper.** A bound independent of the original Hodge numbers would distinguish geometrically realizable CY₃ limiting mixed Hodge structures from abstract allowable data. The current distance and special-degeneration results leave this realization constraint unresolved. The contribution is substantial degeneration structure, without a full central-fiber classification or a total Hodge-number bound.

**Cross-field contribution.** The proposed link is quantitative: a prediction motivated by the degrees of freedom of a critical string becomes a bound on the rank and Hodge decomposition of geometric monodromy. The mathematical statement can be tested without presupposing the physical conjecture that motivated it.

**Plausible range and confidence.** Physics: Tier 2 lower–upper, medium. Mathematics: Tier 2 lower–upper, medium. These assess the remaining contribution of the fixed proposition as of 2026-10-08.

## Well-posedness and open-status check

**Verdict: precision A; supported open through 2026-10-04.** A proof establishes the same integer inequality throughout the specified projective class. A family with type-II limiting filtration and $\operatorname{rank}N\ge22$ refutes it. Semistable reduction can be used in a proof but is not an additional input that restricts the central fiber to the expected configuration. No assumption of mirror symmetry, a K3 fibration, a two-component central fiber or a single known compactification is imposed.

The status search checked the source conjecture, its numerical bound, type-II/Tyurin follow-ups and the later papers above. No general proof or counterexample was located. The source appeared as JHEP 01 (2026) 140; journal publication of a conjecture is not its resolution. The checked follow-ups expand physical understanding in particular degeneration classes rather than eliminating the unrestricted rank question. “Supported open” records this literature assessment, not an exhaustive certification of all mathematical publications.
