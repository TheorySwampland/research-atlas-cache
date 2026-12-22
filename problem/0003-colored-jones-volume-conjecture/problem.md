# 3. Colored-Jones volume conjecture for all hyperbolic knots

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-3) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-3).

Stable problem ID: 3. Reviewed 2026-09-29. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

**Specified proposition.** For every smooth hyperbolic knot \(K\subset S^3\), let \(J_N^{\mathrm{red}}(K;q)\) be the zero-framed \(\mathfrak{sl}_2\) colored Jones polynomial for the \(N\)-dimensional representation, in the Murakami–Murakami convention, normalized to 1 on the unknot by reduction at generic \(q\) before specialization. Set \(A_N(K)=J_N^{\mathrm{red}}(K;e^{2\pi i/N})\), with \(q^{1/2}=e^{\pi i/N}\) if the polynomial convention uses half-powers. For every \(\varepsilon>0\), prove that there is \(N_0(K,\varepsilon)\) such that for all integers \(N\ge N_0\),
\[
e^{N(V_K-\varepsilon)/(2\pi)}<|A_N(K)|<e^{N(V_K+\varepsilon)/(2\pi)},
\qquad V_K=\operatorname{Vol}_{-1}(S^3\setminus K).
\]
This is the full-sequence logarithmic volume limit, with eventual nonvanishing made explicit; equivalently \(|A_N(K)|^{2\pi/N}\to e^{V_K}\).

**Precision A.** The knot class, representation dimension, polynomial convention, reduction-before-specialization prescription, exact root sequence, full integer sequence, and curvature \(-1\) volume are fixed. The exponential inequalities avoid an implicit convention for \(\log0\); they are equivalent to the intended finite logarithmic limit, not a limsup or a subsequence version.

**Scope: original conjecture / subproblem.** The hyperbolic-knot version of the original conjecture.

**Existing baseline (reviewed 2026-10-08).** The root evaluation and normalization are fixed by [Murakami–Murakami, Theorem 4.9 and §5, especially Remark 5.3](https://arxiv.org/pdf/math/9905075). Exact asymptotic results cover restricted knot families: [Chen–Zhu, Theorem 1.2 and Lemma 1.3](https://arxiv.org/pdf/2307.13670) cover their twist knots \(K_p\), \(p\ge6\). [Jun Murakami, arXiv:2501.00225v3, introduction, Theorem 1 and Remark 2](https://arxiv.org/html/2501.00225v3) announces the broader double-twist family. Its displayed Theorem 1 appears to omit a logarithm, whereas the preceding conjectures and following exponential formula identify the intended asymptotic claim. This is recorded as a scoped claim with a display/typographical discrepancy, not an independently verified exact theorem match.

[Kakuta, Theorems 1.2 and 1.4](https://arxiv.org/html/2604.10472v1) concerns specific figure-eight and Borromean cone-angle/color limits; [Ibarra–McQuire–Purcell, 2026, §§3–4](https://nyjm.albany.edu/j/2026/32-1v.pdf) treats augmented/shadow links and Turaev–Viro asymptotics. Neither supplies the specified universal knot limit. The remaining gap is full-sequence volume recovery for arbitrary hyperbolic knots, beyond these families. Targeted primary-source searches through 8 October 2026 found no general resolution. The proposed ratings do not materially depend on accepting the double-twist claim.

**Pure theoretical physics: Tier 2, upper.** A complete result would make leading-exponential recovery of hyperbolic knot-complement geometry from the specified quantum observable universal. It would control the cancellations and possible zeros relevant to that limit beyond explicitly analyzed knot families. This is substantial structure at the Chern–Simons/quantum-topology interface, without providing an arbitrary-topology quantum-gravity construction, subleading coefficients, or a general path integral.

**Mathematics: Tier 1, upper.** A proof would close the central asymptotic correspondence between quantum knot invariants and hyperbolic volume throughout the hyperbolic knot class. Known families do not establish that correspondence for arbitrary complements, so this remains the principal contribution rather than a minor completion of those calculations. The upper subdivision is sensitive to the priority placed on universal leading-volume information; the range includes Tier 1 lower. No new proof method or full reconstruction of knot geometry is assumed.

**Cross-field contribution.** Direct recovery of classical geometry from asymptotics of a quantum topological invariant.

**Limits.** Only the leading exponential is included, not all three-manifolds or a complete complex Chern–Simons expansion. No direct inclusion relation with the Chen–Yang/Turaev–Viro conjecture is asserted.

**Plausible range and confidence.** Physics: Tier 2 lower–upper, medium. Mathematics: Tier 1 lower–upper, medium. These assess the remaining universal correspondence beyond the dated family-level baseline.

## Well-posedness and open-status check

**Audit date: 2026-09-29. Verdict: clarified; precision A retained; status supported-open.**

The existing entry is the standard hyperbolic-knot volume conjecture, not an ill-defined path integral. Its only editorial vulnerabilities are the convention for the Jones variable and the treatment of zeros inside the logarithm. The replacement specifies reduction at generic \(q\), before evaluating at a root where the unreduced unknot quantum dimension vanishes. Murakami–Murakami's original paper explicitly flags this normalization issue; its Theorem 4.9 fixes the relation with Kashaev's invariant, while §5 states the volume limit. Its Remark 5.3 also excludes a careless extension to split links. These are concrete checks on the stated object, not conjectural choices.

The exponential bounds give a completely elementary completion criterion. They quantify over every sufficiently large positive integer \(N\), with \(N_0\) allowed to depend on the knot and the error. In particular, infinitely many zero evaluations would refute this version. No prior theorem asserting nonvanishing is smuggled into the assumptions. A finite initial set of zeros is harmless. Replacing the limit by a limsup, or checking only odd colors, would materially weaken the proposition and is not proposed.

The exact color/root relation matters. Lê's [lecture notes, §4.9 and Exercise 4.10](https://letu.math.gatech.edu/Papers/Lectures_Luminy_2014_new.pdf) explain why a nearby double limit can fail: taking the root order one higher than the color gives value 1. Thus the proposed clarification does not permit arbitrary root sequences merely approaching the same semiclassical ratio. Changing framing contributes unit-modulus factors at these roots and does not affect this absolute-value statement; zero framing nevertheless fixes the presentation.

The status check combined the original formulation with Chen–Zhu's explicit restricted theorem and fresh searches for general proofs, counterexamples, root-of-unity vanishing, and 2025–2026 advances. Kakuta's April 2026 paper concerns the figure-eight knot and Borromean rings under specific deformations; it does not settle the class quantified here. [Hughes et al., February 2025, §5](https://arxiv.org/html/2502.18575v1) propose a different numerical phase prescription, which is neither a proof nor a refutation of this row. No authoritative general resolution was located. This is a supported literature-status assessment, not a guarantee that every unpublished claim has been examined.

The audit fixes the scope as leading exponential recovery of hyperbolic volume for all hyperbolic knots. The current contribution assessment is in the [8 October 2026 review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-3). Do not add all links, closed-manifold Turaev–Viro asymptotics, coefficient-level Chern–Simons expansions, or consequences of the stronger arbitrary-knot simplicial-volume conjecture.
