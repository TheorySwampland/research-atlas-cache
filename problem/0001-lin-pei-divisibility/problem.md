# 1. Lin–Pei divisibility for holomorphic VOA characters

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-1) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Stable problem ID: 1. Reviewed 2026-09-29. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-1).

**Specified proposition.** For every integer \(n\geq1\) and every strongly rational holomorphic complex VOA \(V=\bigoplus_{m\geq0}V_m\) of central charge \(c=24n\), prove
\[
\frac{24}{\gcd(24,2n)}\mid\dim_{\mathbb C}V_n.
\]
Here strongly rational means simple, self-contragredient, rational, \(C_2\)-cofinite, and of CFT type; holomorphic means that \(V\) is its only irreducible module up to isomorphism. The character is \(\operatorname{Tr}_V q^{L_0-c/24}=\sum_{m\geq0}(\dim V_m)q^{m-n}\), so the specified integer is its constant coefficient.

**Precision A.** The integer parameter, VOA class, grading, character normalization, and divisibility conclusion are fixed. The added explicit \(n\in\mathbb Z_{\geq1}\) and standard definition of strong rationality are clarifications. Neither a construction of a TMF class from an arbitrary VOA nor the Stolz–Teichner correspondence is assumed.

**Scope: conditional version.** The strongly rational version of the original conjecture.

**Existing baseline.** As of 2026-10-08, Lin–Pei's lattice, low-central-charge and orbifold checks, together with Lin's further Monster symmetric-product constructions, leave the universal arithmetic assertion open in the specified strongly rational class. The latter paper's separate conjecture about McKay–Thompson coefficients is not a proof of this target. The exact remaining advance is a realizability obstruction for every eligible character, beyond those examples; no general proof or counterexample was located in this round. [Lin–Pei, v2, §§3–5, Eq. (4.3) and Conjecture 1](https://arxiv.org/html/2112.10724v2), [Lin, v3, §1 and §§3–4](https://arxiv.org/html/2207.14076v3)

**Pure theoretical physics: Tier 2, lower.** Supplies a universal arithmetic constraint on holomorphic chiral CFT realizability beyond modularity and integral characters, with concrete exclusions such as the c=48 extremal candidate. This is substantive new information, but its direct content is one character-coefficient congruence rather than the full TMF correspondence or a general determination of extremal CFT existence.

**Mathematics: Tier 2, lower.** Adds a necessary arithmetic condition across the specified holomorphic VOA class. Its universal reach is useful for realizability, but it does not establish existence, isomorphism classification, or a VOA-to-TMF construction.

**Cross-field contribution.** Connects VOA character arithmetic with obstructions to CFT realization; it captures only part of the TMF prediction.

**Limits.** The condition is vacuous when n is a multiple of 12. It does not exclude all extremal theories at arbitrarily large c or prove the full TMF correspondence.

**Plausible range and confidence.** Physics: Tier 2 lower–upper, medium. Mathematics: Tier 2 lower, medium.

## Well-posedness and open-status check

**WELL-POSEDNESS CHECK — PASS, with clarifications; retain A.** The original formula is the strongly rational restriction of Lin–Pei's explicitly algebraic Conjecture 1. Its coefficient is unambiguous: with the stated vacuum shift, the coefficient of \(q^0\) is \(\dim V_n\). The replacement makes the previously implicit positive-integer domain of \(n\) explicit and expands the standard VOA terminology. These edits do not change the intended class or conclusion. No choice of TMF lift, physical Hilbert space completion, or supersymmetric extension is part of the proposition.

There are two useful elementary boundary checks. The divisor is one precisely when \(12\mid n\); those instances are tautological but do not trivialize the other instances of the universal statement. At \(c=48\), an extremal candidate would have \(\dim V_2=1\), which fails divisibility by six. This is a genuine obstruction conditional on the proposed theorem, rather than a counterexample furnished by a known VOA. The assertion does not ban every extremal theory at every large central charge.

**OPEN CHECK — supported-open as of 2026-09-29.** The pinned original source is [Lin–Pei, v2, 16 September 2022, Conjecture 1](https://arxiv.org/html/2112.10724v2). [Lin's follow-up](https://arxiv.org/abs/2207.14076) treats explicit Monster constructions rather than the universal VOA class. A separate recent check found [Yoshida, 15 September 2026](https://arxiv.org/html/2609.17359v1), which still assumes the related TMF divisibility input for an \(\mathcal N=1\) Ramond index. That is a different observable and supports only the limited observation that the wider TMF program remains conjectural; it is not independent proof that this exact bosonic statement is open.

Fresh searches included “Lin-Pei divisibility conjecture proof 2026”, “holomorphic VOA divisibility conjecture 2026”, “Lin Pei divisibility constraint VOA”, and the exact original title plus “proof”. No later universal proof, counterexample, or credible claimed resolution was located. The open assessment therefore combines an exact conjecture source, checked follow-up scope, and a negative literature search; it does not claim exhaustive coverage of unpublished work.

**Scope/significance impact.** Retain the strongly rational conditional-version label. A successful proof supplies the specified arithmetic restriction; it must not be credited with proving a general VOA-to-TMF correspondence. Current ratings are given above and in the [2026-10-08 review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-1).
