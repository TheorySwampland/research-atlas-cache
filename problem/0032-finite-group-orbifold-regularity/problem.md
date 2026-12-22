# 32. Strong rationality of arbitrary finite-group VOA orbifolds

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-32) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Stable problem ID: 32. Reviewed 2026-09-29. **Well-posedness: Pass. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-32).

**Specified proposition.** For every strongly rational complex VOA \(V\) and finite subgroup \(G\le\operatorname{Aut}(V)\), prove that
\[
V^G=\{v\in V:g(v)=v\text{ for every }g\in G\}
\]
is strongly rational. Here this means simple, self-contragredient, of CFT type, rational, and \(C_2\)-cofinite, with \(C_2(W)=\operatorname{span}_{\mathbb C}\{a_{(-2)}b:a,b\in W\}\) and \(C_2\)-cofiniteness meaning \(\dim_{\mathbb C}W/C_2(W)<\infty\). Automorphisms preserve the conformal vector; use the module conventions of Gannon–Riesen §2.2.

**Precision A.** The VOA class, universal finite-group and action quantifiers, fixed-point construction, conformal-vector convention, module convention, and required finiteness and semisimplicity properties are specified. No solvability, unitarity, or anomaly-cancellation hypothesis is imposed.

**Scope: original conjecture.** Finite-group fixed-point closure of the strongly rational VOA class.

**Existing baseline.** As of 2026-10-08, finite solvable groups are covered, and McRae reduces the arbitrary finite-group assertion to C₂-cofiniteness of the fixed points. Xu's August 2026 preprint announces that property for the particular rank-one icosahedral action; Gannon–Rayhaun's September c=1 classification explicitly makes its converse conditional on that result. This is progress on a benchmark, not arbitrary nonsolvable actions. The universal VOA conjecture and the already-established conformal-net counterpart remain distinct. No general resolution was located. This rating does not materially depend on Xu's claim being correct. [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/abs/1603.05645v4), [McRae, Corollary 4.23](https://arxiv.org/abs/1910.13226v2), [Xu, Theorem 1.1 and Corollary 1.2](https://arxiv.org/html/2608.13872v1), [Gannon–Rayhaun, §1.1, Theorem 3.1 and Proposition 3.2](https://arxiv.org/html/2609.00122v1), [Gannon–Riesen, §§2.1–2.2 and Conjecture 1](https://arxiv.org/html/2410.00809v1)

**Pure theoretical physics: Tier 2, lower.** Extends controlled closure of rational chiral operator algebras under finite symmetry projection to every eligible action. The remaining nonsolvable and general algebraic cases matter, while the physical principle is calibrated against solvable examples and the existing conformal-net theorem; it does not supply a new universal gauging or anomaly-cancellation prescription.

**Mathematics: Tier 2, upper.** Resolves the universal C₂-cofiniteness gap for finite-group fixed-point VOAs, after which the established conditional rationality theorem applies. This is a general closure theorem for a central VOA construction, concerning every action rather than selected categorical realizations.

**Cross-field contribution.** Links symmetry projection of chiral field algebras with finite, semisimple representation theory and categorical descriptions of orbifold sectors.

**Limits.** A fixed-point chiral algebra is not automatically an anomaly-free holomorphic extension or a completed nonchiral orbifold CFT. No anomaly cancellation, universal gauging prescription, or classification follows from the proposition alone.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 lower, medium. Mathematics: Tier 2 lower–upper, medium.

## Well-posedness and open-status check

**Review date: 2026-09-29. Verdict: PASS; precision A; status supported-open. Baseline correction required.**

The proposition has a well-defined model class, symmetry action, fixed-point algebra, and conclusion. The original source reference fixes module conventions; spelling out the finite-dimensional quotient condition only expands the standard meaning of \(C_2\)-cofiniteness. No substantive formulation repair or grade change is required. The significant correction concerns what remains unknown, rather than whether the sentence is mathematically decidable.

The universal quantifier includes all finite subgroups of conformal-vector-preserving automorphisms and every strongly rational VOA over \(\mathbb C\). A subgroup action is faithful by definition; allowing a homomorphism with kernel would give the same fixed points after quotienting its image. The proposition imposes neither unitarity nor a trivial orbifold anomaly, because it concerns the fixed-point chiral algebra. Those extra requirements would change the scope. The assertion is nonvacuous, and taking \(G\) trivial gives a consistent limiting case without resolving the nontrivial universal assertion.

McRae's Corollary 4.23 already proves the rationality step once \(V^G\) is \(C_2\)-cofinite, under the stated assumptions on \(V\) and finite \(G\). Consequently, an equivalent remaining target is simply \(\dim_{\mathbb C}V^G/C_2(V^G)<\infty\) for every pair. This is not permission to assume that condition. Likewise, categorical results whose hypotheses include strong rationality of the fixed-point VOA cannot be used circularly to establish it. [McRae, 1910.13226v2, Corollary 4.23](https://arxiv.org/abs/1910.13226v2), [Gannon–Riesen, 2410.00809v1, §2.2, Conjecture 1 and Theorem 2.2](https://arxiv.org/html/2410.00809v1)

Fresh searches on the review date included “strongly rational finite group 2026 orbifold,” “orbifold conjecture 2026 vertex regularity proof,” and searches for September 2026 rationality results. They located Xu's August 2026 preprint proving \(C_2\)-cofiniteness and strong rationality for the icosahedral \(A_5\) action on the rank-one lattice VOA \(V_{L_2}\). Theorem 1.1 and Corollary 1.2 apply to that specific action, not to every nonsolvable group and VOA. This is a newly located partial result, not a claimed resolution of the universal statement. The preprint's proof and exact computation have not been independently re-proved in this bibliographic audit. [Xu, 2608.13872v1, Theorem 1.1, Corollary 1.2 and §10.3](https://arxiv.org/html/2608.13872v1)

No general resolution or counterexample was found. Solvable-group induction does not automatically extend to arbitrary groups: generating a finite group by cyclic subgroups does not provide a normal cyclic series or a theorem preserving regularity under arbitrary intersections. The remaining universal \(C_2\)-cofiniteness gap supports the open designation. Scope and ratings are retained: physics Tier 2 lower; mathematics Tier 2 upper. The updated baseline prevents crediting a still-independent general rationality obstruction or implying that all nonsolvable cases are untouched.
