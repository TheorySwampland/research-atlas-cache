# 42. Corrected squarefree AJ conjecture for all knots

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-42) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Five-addition review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-five-additions-2026-09-29.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-42).

Stable problem ID: 42. Reviewed 2026-09-29. **Well-posedness: Pass for the specified revised version. Precision: A. Open status: Supported open; the unrevised multiplicity-sensitive formula is excluded.**

**Specified proposition.** For every smooth knot $K\subset S^3$, use the zero-framed, unreduced $\mathfrak{sl}_2$ colored Jones sequence in the convention

$$
J_U(n;t)=[n]=\frac{t^{2n}-t^{-2n}}{t^2-t^{-2}},\qquad
J_K(-n;t)=-J_K(n;t),\qquad J_K(0;t)=0.
$$

Thus the positive color $n$ denotes the $n$-dimensional representation. This sequence is not the reduced sequence normalized to $1$ on the unknot. Let $L$ shift color and $M$ multiply by $t^{2n}$, so $LM=t^2ML$. These are the conventions of [Tran, introduction and §1](https://arxiv.org/pdf/1111.5065).

In

$$
\mathcal T=\mathbb Q[t^{\pm1}]\langle M^{\pm1},L^{\pm1}\rangle/(LM-t^2ML),
\qquad
\mathcal A_K=\{P\in\mathcal T:PJ_K=0\},
$$

form the extended left ideal $\widetilde{\mathcal T}\mathcal A_K$ in

$$
\widetilde{\mathcal T}=\mathbb Q(t,M)[L^{\pm1};\sigma],
\qquad \sigma(f(t,M))=f(t,t^2M).
$$

Choose its generator with smallest $L$-exponent zero, clear coefficient denominators, and remove the common coefficient factor to obtain

$$
\alpha_K(t,M,L)=\sum_{i=0}^{d}D_i(t,M)L^i,
\qquad D_i\in\mathbb Z[t,M],\quad D_0D_d\ne0,
\quad \gcd(D_0,\ldots,D_d)=1.
$$

This is the primitive recurrence polynomial, unique up to sign. Its construction uses the localized recurrence ideal, not an arbitrary annihilator or an assumed recurrence of a chosen order. The general localization construction appears in [Garoufalidis, §2.2](https://arxiv.org/pdf/math/0306230); the precise coefficient-field convention here follows [Zhang, §1](https://arxiv.org/html/2603.10235v1#S1).

Let $A_K(M,L)$ be the usual squarefree $SL_2(\mathbb C)$ boundary-eigenvalue polynomial, with $M$ the meridian eigenvalue and $L$ the eigenvalue of the preferred zero-linking longitude. Include the abelian factor $L-1$. Use the reduced union of one-dimensional boundary images, with primitive integer coefficients and no coordinate monomial factors, not a polynomial recording mapping degrees or component multiplicities. The geometric construction is in [Cooper–Culler–Gillet–Long–Shalen](https://marc-culler.info/static/home/papers/CCGLS.pdf); the convention including the abelian factor is explicit in [Tran, §0.1](https://arxiv.org/pdf/1111.5065).

For a nonzero $P\in\mathbb Q(M)[L]$, define

$$
\operatorname{sf}_L(P)=\operatorname{monic}_L\!\left(
\frac{P}{\gcd(P,\partial_LP)}\right).
$$

The proposition is

$$
\boxed{\quad
\operatorname{sf}_L\!\bigl(\alpha_K(-1,M,L)\bigr)
=\operatorname{monic}_L A_K(M,L)
\quad\text{for every knot }K\subset S^3.\quad}
$$

Equality takes place in $\mathbb Q(M)[L]$. Consequently, precisely the nonzero rational functions of $M$ are ignored as scalar units; no $L$-dependent factor is an allowed normalization. This is the squarefree revision stated in [Zhang, introduction](https://arxiv.org/html/2603.10235v1#S1).

**Precision A.** The knot class, framing, sequence normalization, integer extension, coefficient field, recurrence generator, specialization order, abelian component, and equality relation are fixed. Specialization occurs after primitive normalization: if every $D_i(-1,M)$ vanished, $t+1$ would divide every coefficient, contradicting their coprimality. Therefore the specialization is nonzero, and the squarefree operation is defined. A degree drop under specialization is permitted; equality remains an unambiguous proposition in that case. One must not specialize an arbitrary rational multiple of the generator, which could acquire a pole or an artificial zero at $t=-1$.

**Scope: revised conjecture.** This assesses the all-knots squarefree formulation, retaining the unknot, composite knots, and satellite knots in its quantifier. It neither asserts the older polynomial identity with multiplicities retained nor identifies this formulation with the stronger ideal-level AJ conjecture. Radicalization of this one specialized polynomial should not be silently replaced by radicalization of an entire specialized recurrence ideal.

**Existing baseline (reviewed 2026-10-08).** [Garoufalidis–Lê](https://arxiv.org/abs/math/0309214) proves $q$-holonomicity, hence nonzero recurrences for all knots; it does not identify the minimal generator's classical support. Established AJ cases cover specific two-bridge, torus, pretzel and cable families. [Zhang, introduction and Theorem 1.1](https://arxiv.org/html/2603.10235v1#S1) adds $T(p,q)\#T(a,b)$ for the specified same-sign torus parameters and exhibits repeated $L$-factors when $pq=ab$ and $p\ne a$. The necessary squarefree correction is already part of this atlas proposition; the old multiplicity-sensitive formula's failure does not refute it.

[Galakhov–Morozov, v2, 23 September 2026](https://arxiv.org/abs/2605.22560v2) investigates higher-rank constructions and examples, not every knot's primitive minimal $SL_2$ recurrence. The remaining theorem is universal equality of the corrected classical supports, including composite and satellite knots beyond proved classes. Targeted primary-source searches through 8 October 2026 located no general proof or counterexample to that corrected target.

**Pure theoretical physics: Tier 2, upper.** A proof would recover the classical boundary flat-connection support from the quantum knot observable's minimal difference equation for every knot. This supplies universal structural information about Chern–Simons quantization beyond recurrence existence and verified families; the interpretation of the variables and curves is developed by [Gukov](https://arxiv.org/abs/hep-th/0306165). Only reduced support is recovered, so Tier 2 lower remains plausible. No choice of contributing integration cycle, dominant saddle, asymptotic rate, prefactor, or Stokes data follows merely from the displayed equality.

**Mathematics: Tier 1, lower.** The remaining contribution is an exact all-knots bridge between two independently constructed invariants: the primitive quantum recurrence and the reduced geometric boundary curve. It would close a central universal gap that neither $q$-holonomicity nor the known special classes fills. The range includes Tier 2 upper because the correspondence retains only generic reduced boundary support, without multiplicities, a complete character variety, or a classification of knots.

**Cross-field contribution and limits.** The bridge is between a difference operator and a classical moduli curve. It contains no volume-growth estimate, no root-of-unity limit, no complete WKB expansion, and no multiplicity or Stokes information. In particular, it is distinct from [problem 3](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/03-colored-jones-volume-conjecture.md), and its physics rating does not inherit that entry's leading-exponential geometric content. It also provides no classification of knots or character varieties.

**Plausible range and confidence.** Physics: Tier 2 lower–upper, medium. Mathematics: Tier 2 upper–Tier 1 lower, medium. These assess the remaining universal squarefree correspondence, without credit for a stronger quantum-geometry program.

## Well-posedness and open-status check

**Audit date: 2026-09-29. Verdict: fixed revised statement; precision A; supported-open.** The essential status correction is substantive: repeated $L$-factors are explicitly removed rather than hidden within a normalization convention. The original formulation and its localized construction were checked against the primary papers, alongside the 2026 connected-sum theorem and the counterexamples to retaining multiplicities.

The search located no primary general proof or counterexample to the displayed revision. Zhang explicitly describes the conjecture as largely open. A further current development, [Galakhov–Morozov, v2, 23 September 2026](https://arxiv.org/abs/2605.22560v2), proposes higher-rank constructions and studies particular examples; its stated results do not resolve this all-knots $SL_2$ proposition. This is a supported literature-status assessment, not an exhaustive verification of every unpublished claim. A proof must identify the primitive minimal recurrence's reduced specialization with every component of the specified $A$-polynomial; producing one annihilator with a suggestive classical limit does not suffice.
