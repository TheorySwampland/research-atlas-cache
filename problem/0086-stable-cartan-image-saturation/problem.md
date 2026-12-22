# 86. Stable Cartan-image saturation

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-86) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Admission and source audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/stable-cartan-admission-audit-2026-10-17.md)

Stable problem ID: 86. Formulated, audited and admitted 2026-10-17. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

Current significance assessed 2026-10-17. The physical application is classical weak-coupling N=4 SYM cohomology; the proposition quantifies over a larger, explicitly specified family of relative current-superalgebra complexes.

## Fixed statement

Use the [shared relative-complex contract](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/stable-cartan-relative-complex-2026-10-17.md), including its characteristic-zero field, graded exterior signs, augmentation, full algebraic duals, literal block-zero towers and contragredient Weyl action. In particular,

\[
A_{r|s}=\mathbb C[z_1,\ldots,z_r]\otimes\Lambda(\theta_1,\ldots,\theta_s),
\qquad A_{r|s,+}=\ker\varepsilon,
\]

with the z generators even and the theta generators odd. For a literal tower \(\mathfrak g_N\), define sectorwise

\[
H_N^{k;\nu}=H^k(\mathfrak g_N[A_{r|s}],\mathfrak g_N;\mathbb C)_\nu,
\quad
M_N^{k;\nu}=\operatorname{im}(\rho_N:H_\infty^{k;\nu}\to H_N^{k;\nu}),
\quad
K_N^{k;\nu}=\ker(\operatorname{res}_N).
\]

The stable source is the cohomology of the invariant full-algebraic-dual complex over the direct-limit Lie algebra. It is not defined by an adjacent-rank image. Write \(T_N^{k;\nu}\) for the contract's Weyl-invariant Cartan target.

**Candidate conjecture.** For every finite pair \(r,s\in\mathbb Z_{\ge0}\), every one of the literal towers

\[
\mathfrak{gl}_N,\qquad\mathfrak{sl}_N,\qquad\mathfrak{sp}_{2N},
\]

every \(N\ge1\), every \(\nu=(\alpha;\beta)\in\mathbb Z_{\ge0}^{r+s}\), and every integer \(0\le k\le|\nu|\),

\[
H_N^{k;\nu}=M_N^{k;\nu}+K_N^{k;\nu}.
\]

The plus sign means an ordinary subspace sum. Equivalently,

\[
\operatorname{res}_N(H_N^{k;\nu})=
\operatorname{res}_N(M_N^{k;\nu}).
\]

Include the unit sector and natural-zero conventions: in particular a sector with some \(\beta_j>k\) is zero; an odd species may nevertheless occur in multiple distinct CE inputs. Literal \(\mathfrak{sl}_1=0\) remains included. Neither orthogonal tower belongs to this conjecture.

A proof must cover all these quantifiers. A counterexample must specify a tower, \(r,s,N,k,\nu\), and a class \([x]\in H_N^{k;\nu}\) whose restriction does not belong to \(\operatorname{res}_N(M_N^{k;\nu})\), with valid nonboundary and stable-image exclusion arguments. A class outside M alone, or a nonzero class in \(M\cap K\), is insufficient. The statement does not assert \(\operatorname{res}H=T\), \(K=0\), or a direct-sum decomposition.

**Scope: source-defined candidate formulation.** The atlas adopts the explicit C1 statement in the stable-cartan project's pinned public exposition. That project distinguishes the exposition from an unreconciled canonical source; no equivalence to an unseen canonical formulation is claimed. The physical \(2|3\) specialization is a milestone within this row.

## Well-posedness audit

**Precision A.** Objects, towers, sectors, maps and quantifiers are fixed by the shared contract and the displayed statement. The infinite-rank object is specified before taking its finite-rank image. No choice of a complement to M is needed: C1 says the natural map \(K\to H/M\) is surjective. The finite-dimensional sector formulation supplies recognizable proof and counterexample criteria.

The provenance boundary does not leave a truth-affecting choice in this adopted version. Fixed-rank GL/SL splitting does not identify their literal towers, so such an identification is neither assumed nor used. C1 remains meaningful when stable classes have nonzero Cartan kernel.

## Open-status audit

**Open-status verdict: Status uncertain.** The local source explicitly states C1 as open, and its latest residual handoff retains unresolved universal GL and SL cells. The public-source search through October 17 found no resolution of the exact all-r,s, all-rank GL/SL/C statement. Independent literature support for this particular universal formulation remains insufficient for a stronger open-status label.

The local project reports C1 in the GL/SL stable range k<=N, the C stable range k<=2N, and further type-A rank-one, top-degree and low-sector cases. Its reported GL2 k=3 campaigns close total fine degrees four and five. The latest prospective tests are GL (N,k,|nu|)=(2,3,6) and literal SL (2,4,5); their exhaustive campaigns are not certified completed results. These are reported project baselines, not computations independently replayed by this audit. See the [admission record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/stable-cartan-admission-audit-2026-10-17.md) for provenance.

The relevant public results have narrower or different conclusions:

- [BFPRW, 1410.0043v2, Theorem 4.2 and §§8.5.3–8.5.4](https://arxiv.org/html/1410.0043v2) supplies stable-trace and finite Cartan surjectivity results for the two-variable derived-commuting problem. It does not establish this arbitrary polynomial–exterior coefficient theorem. Its three-variable failure of surjectivity onto the full Cartan target is not a C1 counterexample.
- [Super-Chevalley Restriction, 2604.23549v1, §§3–4](https://arxiv.org/html/2604.23549v1) relates the physical 2|3 complex, stable classes and finite-rank fortuity. Failure of H=M and failure of Cartan injectivity do not decide C1.
- [Non-Coulomb Q-Cohomology, 2610.22332v1, §6.2](https://arxiv.org/html/2610.22332v1#S6.SS2) proves a discriminant-torsion statement for Cartan-zero classes. Its preliminary subtraction of a monotone component cites an earlier argument; it is not an independent proof of the universal image equality.

## Current significance

**Pure theoretical physics: Tier 2, lower.** Plausible range: Tier 3 upper–Tier 2 lower. Confidence: medium. In the physical 2|3 specialization, an affirmative result establishes that all Cartan-visible classical BPS information is supplied by stable classes. Every fortuitous coset would admit a Cartan-zero representative, without a uniqueness claim. This clarifies finite-rank BPS organization; it does not determine quantum lifting, exact-coupling multiplicities or black-hole entropy. The extra coefficient algebras do not independently raise the physics rating.

**Mathematics: Tier 2, lower.** Plausible range: Tier 3 upper–Tier 2 upper. Confidence: medium. The affirmative result supplies a finite-rank stable-image restriction theorem beyond the established stable ranges and restricted coefficient examples. Its contribution is the image equality, without credit for unknown methods or stronger restriction isomorphisms.

**Negative outcome.** A counterexample inside the physical 2|3 scope would expose Cartan-visible information unavailable from stable classes; its physics assessment could reach Tier 2 lower. An isolated counterexample in a coefficient algebra without an identified physical realization is provisionally Tier 3 upper in physics and mathematics. A general obstruction mechanism would require a separate assessment of the additional theorem.

## Research milestones and relation to other entries

Keep the physical 2|3 case, type-A/type-C workstreams and first residual finite sectors under this single row. The nearby [#83](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/83-n4-sym-first-obstruction-parity.md) concerns a quantum differential and parity selection, and [#84](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/84-n4-sym-classical-bmn-onset.md) concerns the first appearance of classical nongravitons. Neither follows from C1 alone. Previously proposed stable-image Cartan faithfulness is a separate assertion; its counterexamples do not refute this saturation problem.
