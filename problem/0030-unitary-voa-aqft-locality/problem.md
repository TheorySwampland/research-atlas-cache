# 30. Universal AQFT-locality of unitary VOAs

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-30) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Stable problem ID: 30. Reviewed 2026-09-29. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-30).

## Release update of 2026-10-07

**Retain the universal A target.** [Theorem 1.1](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Strongly-rational-unitary-vertex-operator-algebras-and-conformal-nets-September-25-2026/paper.pdf) claims polynomial energy bounds and strong locality for simple unitary **strongly rational** VOAs. Rationality and C₂-cofiniteness restrict the class beyond this dossier's assumptions. The [family 280 Lean scope](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/280.md) covers the initial energy-bound/local-net construction in that subclass, not the unrestricted target or all subsequent representation-category claims. This substantial partial result does not settle the proposition below. The current significance ratings below evaluate the additional contribution of completing this unchanged target against the conditional release baseline; the [reassessment record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/current-significance-reassessment-2026-10-07.md) preserves the earlier ratings and explains the change.

[Full release review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/openai-mathematics-release-review-2026-10-07.md).

**Specified proposition.** Let \(V=\bigoplus_{n\ge0}V(n)\), with \(V(0)=\mathbb C\Omega\) and finite-dimensional \(V(n)\), be any unitary VOA in Henriques–Tener Definitions 3.1 and 3.3. Let \(H\) be its Hilbert completion. For \(v\in V\) and \(f\in C^\infty(S^1)\), define
\[
Y(v,f)=\overline{\left.\int_{S^1}f(z)Y(z^{L_0}v,z)\frac{dz}{2\pi iz}\right|_V},
\]
where the integral means Fourier smearing of the vertex-operator distribution on the algebraic finite-energy domain \(V\), followed by its canonical operator closure, as in Definition 8.2. For every \(u,v\in V\) and \(f,g\in C^\infty(S^1)\) with disjoint supports, prove that \(\mathsf{vN}\{Y(u,f)\}\) and \(\mathsf{vN}\{Y(v,g)\}\) commute. Here \(\mathsf{vN}\{T\}\) is the smallest von Neumann algebra with which the closed operator \(T\) is affiliated. This is AQFT-locality in Definition 8.3.

**Precision A.** The VOA class, Hilbert completion, finite-energy smearing domain, canonical closures, test functions, and affiliation-based meaning of strong commutation are fixed. Closability is an established input, not an extra conjectured conclusion or a choice of self-adjoint extension. Polynomial energy bounds are not assumed.

**Scope: original conjecture / subproblem.** The remaining VOA-to-net direction for vacuum chiral theories.

**Knowledge baseline (2026-10-07).** The current significance assessment is conditional on the correctness of the relevant paper in OpenAI's October 6 release. The marker **‡** records this conditional knowledge baseline; it does not certify the proof or a complete independent verification. The proposition, precision A and open-status assessment are unchanged.

**Existing baseline.** Reviewed again on 2026-10-08. Henriques–Tener construct AQFT-local VOAs from conformal nets and recover the original VOA on the AQFT-local subclass. Their August 2026 trace-class theorem makes finite-dimensional vacuum energy spaces automatic for nets, without proving locality for arbitrary abstract VOAs. Under the pinned conditional release baseline above, locality is additionally established for simple unitary strongly rational VOAs. Familiar nonrational examples, including unitary Virasoro and the specified unitary W₃ vacuum representations, already have locality theorems. The remaining increment is universal coverage beyond all these classes; no broader applicable theorem was located. [Henriques–Tener, 2507.20735v3, Introduction and Theorem 8.9](https://arxiv.org/html/2507.20735v3), [2608.24437v1, Theorem 4.1](https://arxiv.org/html/2608.24437v1), [CKLW, known strongly local examples](https://arxiv.org/abs/1503.01260), [Carpi–Tanimoto–Weiner, W₃ locality](https://arxiv.org/abs/2103.16475)

**Pure theoretical physics: Tier 2, lower ‡.** Removes the remaining admissibility gap between algebraic chiral operator products and local observable algebras beyond the strongly rational class and other previously controlled examples. The universal extension remains substantive, but it does not count again the release theorem's rational-class realization or the known nonrational examples, and supplies no new spectrum or full nonchiral CFT.

**Mathematics: Tier 2, upper ‡.** Completes the remaining universal vacuum direction of the VOA–net correspondence without rationality or C₂-cofiniteness. Combined with the reverse construction, this closes a substantial existence-and-equivalence gap across the specified classes; the strongly rational part has already been counted in the conditional baseline.

**Cross-field contribution.** Extends the passage from formal operator-product locality to locality of von Neumann algebras on Hilbert space beyond the classes already covered by the conditional baseline.

**Limits.** Does not classify CFTs, determine new spectra, identify every representation tensor category, or construct a full nonchiral CFT. The statement is weaker than requiring polynomial energy bounds as well. Failure of strong rationality must not be equated with a noncompact target or a continuous full-CFT spectrum, and many nonrational examples already satisfy locality. Unknown proof methods and hypothetical counterexamples are not credited in this affirmative assessment.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 upper, low. Mathematics: Tier 2 upper–Tier 1 lower, medium. Both assess the remaining affirmative contribution under the identified conditional baseline; confidence concerns the tier assignment, not proof validity.

## Well-posedness and open-status check

**Review date: 2026-09-29. Verdict: PASS with clarification; precision A; status supported-open.**

The original proposition is already fixed by its explicit references. Its main presentation risk is that a reader could mistake the displayed integral for an integral of bounded operators, or interpret “generated by” as an unspecified choice of self-adjoint extension. Neither reading is intended. The replacement makes distributional Fourier smearing, its initial dense domain, canonical closure, and affiliation explicit. These are clarifications of Henriques–Tener Definitions 8.2–8.3, not new assumptions.

The Hilbert space and initial domain follow from the specified unitary VOA structure. Finite-dimensional weight spaces and the algebraic direct sum determine the finite-energy vectors. Smooth smearing on that domain is already closable; this does not require polynomial energy bounds. The generated von Neumann algebra is defined through affiliation and therefore also makes sense for the complex test functions and non-Hermitian vectors allowed by the universal quantifiers. There is no hidden request to choose a normal or self-adjoint realization. The cited source distinguishes this property from the stronger convention called strong locality, which additionally requires polynomial energy bounds. [Henriques–Tener, 2507.20735v3, §8, Definitions 8.2–8.3](https://arxiv.org/html/2507.20735v3)

Logical locality of formal vertex operators does not itself establish the asserted commutation of von Neumann algebras. Thus the conclusion is not already among the VOA axioms, and the statement does not assume the analytic property it seeks. Familiar unitary examples make the admissible class nonempty; inclusion of the trivial VOA does not make a universal assertion vacuous. A counterexample would be a VOA in this exact class and two disjointly supported smears whose affiliated algebras fail to commute.

Fresh searches on the review date included “AQFT-locality proof counterexample 2026 Henriques Tener,” “AQFT-local 2026,” and the source identifier with “2026 locality.” The direct source retains the universal locality conjecture. The newer August 2026 result is a theorem about the conformal-net starting point; it does not convert an arbitrary abstract VOA into a local net. No general proof or counterexample was located. The remaining gap is strong commutation for arbitrary unitary VOAs, beyond the subclass obtained from nets or covered by separate locality arguments. [Henriques–Tener, 2608.24437v1, Introduction and Theorem 4.1](https://arxiv.org/html/2608.24437v1)

The audited scope remains the vacuum chiral correspondence. It does not establish equivalence of every representation category or construct full nonchiral CFTs. “Supported-open” records the checked literature, rather than a guarantee that no unpublished resolution exists. The current significance assessment above incorporates the October 6 release as a conditional baseline; the [reassessment record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/current-significance-reassessment-2026-10-07.md) preserves the earlier ratings.
