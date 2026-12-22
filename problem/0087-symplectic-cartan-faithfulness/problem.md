# 87. Cartan faithfulness of physical symplectic stable cohomology

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-87) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Admission and source audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/stable-cartan-admission-audit-2026-10-17.md)

Stable problem ID: 87. Formulated, audited and admitted 2026-10-17. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

Current significance assessed 2026-10-17. This is a classical, physical-coefficient restriction of the former general stable-Cartan faithfulness conjecture. The original conjunction over several classical series is refuted; its symplectic restriction is a distinct proposition.

## Fixed objects

Use the [shared relative-cohomology contract](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/stable-cartan-relative-complex-2026-10-17.md), with ground field \(\mathbb C\), coefficient superalgebra

\[
A=\mathbb C[z_+,z_-]\otimes\Lambda(\theta_1,\theta_2,\theta_3),
\qquad I=\ker(A\longrightarrow\mathbb C),
\]

and the literal tower \(\mathfrak g_N=\mathfrak{sp}_{2N}\), for every integer \(N\ge1\). The inclusion adds a hyperbolic plane and extends the endomorphism by zero. It is not replaced by a tower identified through low-rank Lie-algebra isomorphisms.

Let \(H_N^{k;\nu}\) be relative Chevalley–Eilenberg cohomology of \((\mathfrak g_N[A],\mathfrak g_N)\), in CE degree \(k\) and fine degree

\[
\nu=(n_+,n_-;n_1,n_2,n_3)\in\mathbb Z_{\ge0}^{5}.
\]

The shared contract fixes the super signs, full algebraic dual, invariant cochains and natural zero sectors. Let \(H_\infty^{k;\nu}\) be the cohomology of its directly defined infinite-rank complex. Define

\[
M_N^{k;\nu}=\operatorname{im}\bigl(H_\infty^{k;\nu}\longrightarrow H_N^{k;\nu}\bigr),
\qquad
K_N^{k;\nu}=\ker\operatorname{res}_N^{k;\nu},
\]

where \(\operatorname{res}_N\) is restriction to the literal Cartan subalgebra, with target the Weyl-invariant full-dual Cartan cochains. The target differential is zero. The stable image is neither defined by its Cartan character nor replaced by an adjacent-rank image.

## Specified question

Determine whether

\[
\boxed{M_N^{k;\nu}\cap K_N^{k;\nu}=0
\quad\text{for every }N\ge1,\ \nu\in\mathbb Z_{\ge0}^{5},\ 0\le k\le|\nu|.}
\]

An affirmative proof establishes injectivity of Cartan restriction on the actual stable image in every stated sector. A counterexample supplies a nonzero finite-rank cohomology class, proves its membership in the intrinsic stable image, and proves that its Cartan restriction vanishes. Cartan vanishing alone is insufficient: the class could be exact or genuinely fortuitous.

**Scope: candidate formalization / physical-coefficient subproblem.** The coefficient algebra is the one used for classical \(1/16\)-BPS operator cohomology in \(\mathcal N=4\) SYM; see [2604.23549, §3](https://arxiv.org/html/2604.23549). The question does not quantify arbitrary numbers of even or odd coefficient generators. It is not a claim that all finite-rank cohomology is stable, that Cartan restriction is surjective, or that classical classes survive quantum corrections.

## Existing baseline and audits

The original project's general C2 assertion included unitary, symplectic and even-orthogonal towers. The [admission audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/stable-cartan-admission-audit-2026-10-17.md) records its counterexamples and the source-to-intrinsic comparison. Those failures do not determine the present symplectic statement.

The non-Coulomb unitary gravitons reported in [2610.20340v1](https://arxiv.org/html/2610.20340v1) cannot simply be transported along a Lie-algebra embedding: nontriviality, the relevant invariant expression and stable-image membership all require new checks. In particular, [2610.22332v1, §2](https://arxiv.org/html/2610.22332v1) describes symplectic stable multi-traces using even-length single-trace generators; the odd-length SU(3) example does not provide a symplectic counterexample.

The same October 15 paper constructs orthogonal non-Coulomb monotones from powers of the gaugino bilinear with rank \(r<m<h^\vee\). For \(Sp(2r)\), \(h^\vee-1=r\), so that interval is empty. This excludes that particular construction; it is not a faithfulness theorem. Likewise, a stable-range result \(H_N=M_N\) would reduce this question to \(K_N=0\) in that range, without proving it.

The broad SO/Sp comparison in 2610.20340v1 §2.1 does not by itself supply a symplectic witness. Its cited [2510.24008v1, §3](https://arxiv.org/html/2510.24008v1) and [2511.09519v1, §3](https://arxiv.org/html/2511.09519v1) place the explicit extra non-Coulomb monotone in SO(7). Their BMN-index comparisons do not establish a nonzero symplectic class in M intersect K; the admission audit records this source check.

**Precision A.** The field, coefficient algebra, literal tower, complex, restriction map, stable image and quantifiers are fixed.

**Well-posedness verdict: PASS for the specified candidate formulation.** Finite-rank fine sectors are finite dimensional, and the infinite source is explicitly defined. Both a complete proof and a counterexample have recognizable criteria. The original project's unresolved canonical-source attribution does not leave choices in this specified candidate.

**Open-status verdict: Status uncertain.** The October 17 audit found no proof or counterexample to this exact all-rank symplectic restriction. The older project OPEN label and the absence of the two known counterexample mechanisms are insufficient to certify its current literature status. This is a completed audit with an uncertain outcome, not an unchecked entry.

## Current significance

**Pure theoretical physics: Tier 3, upper.** An affirmative answer would establish that classical stable BPS data in the symplectic family contain no states invisible to Cartan restriction. It would clarify an important limitation of abelianized counting after that identification fails in other families, without determining the full BPS spectrum or quantum protection.

**Mathematics: Tier 3, upper.** The fixed contribution is an all-rank injectivity theorem on an intrinsic image in relative current-superalgebra cohomology. It does not classify all coefficient algebras or all classical series.

**Ranges and confidence:** physics and mathematics each Tier 3 upper–Tier 2 lower; medium confidence. A minimal isolated counterexample is provisionally Tier 3 upper in both columns; a complete family or a new general mechanism would be assessed for its additional content. Neither outcome receives credit for unproved implications about entropy or duality.
