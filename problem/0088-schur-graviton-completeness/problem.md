# 88. Schur-sector graviton completeness in interacting SU(N) SYM

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-88) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Admission and source audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/schur-graviton-completeness-admission-audit-2026-10-17.md)

Stable problem ID: 88. Formulated, audited and admitted 2026-10-17. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Current significance assessed 2026-10-17. The target is completeness of a specified strong-generating set for the exact interacting Schur vertex operator superalgebra. The original proposal is due to Beem et al.; Chang–Lin–Wu formulate its Schur-graviton interpretation and supply further evidence.

## Fixed objects and generators

For every integer \(N\ge2\) and every finite coupling

\[
\tau=\frac{\theta}{2\pi}+\frac{4\pi i}{g_{\mathrm{YM}}^2}\in\mathbb H,
\]

let \(V_N(\tau)\) be the vacuum conformal vertex superalgebra obtained from ordinary local operators of four-dimensional \(\mathcal N=4\), \(SU(N)\) SYM by exact physical cohomology

\[
V_N(\tau)=H_{\mathbb Q}(\mathcal O_N(\tau)),
\qquad \mathbb Q=Q^4_-+\overline S^{\dot-3}.
\]

Use the standard twisted translation to a fixed complex plane and its induced holomorphic operator product, as in [Chang–Lin–Wu, §2.1, (2.3)–(2.4)](https://arxiv.org/html/2310.20086v2#S2.SS1). Work in exact physical cohomology, including its null-state relations. Retain holomorphic derivatives. Neither a classical letter complex nor a quotient by all descendants defines this object.

Regard the theory as an \(\mathcal N=2\) vector multiplet and adjoint hypermultiplet, with flavor doublet scalars \(X_i\), \(i=1,2\). For each Casimir degree \(p=2,\ldots,N\), select the protected short multiplet whose bottom fields are the Schur images of

\[
\operatorname{Tr}X_{(i_1}\cdots X_{i_p)},
\]

with trace in the fundamental representation. These are the polarized half-BPS Casimir operators. Normalization and triangular redefinitions by products of lower-degree Casimirs do not affect the assertion below.

Let \(S_N(\tau)\) contain all components of these small-\(\mathcal N=4\) short multiplets. For \(p=2\), include the three affine currents, four supercurrents and stress tensor, with

\[
c_{2d}=-3(N^2-1),\qquad k=\frac{c_{2d}}6=-\frac{N^2-1}{2}.
\]

For each \(p=3,\ldots,N\), include the following fields and every component of the indicated flavor-spin representation:

| Components | Conformal weight \(h\) | Flavor spin \(j\) | Parity |
| --- | --- | --- | --- |
| Bottom multiplet | \(p/2\) | \(p/2\) | Even |
| Two middle multiplets | \((p+1)/2\) | \((p-1)/2\) | Odd |
| Top multiplet | \((p+2)/2\) | \((p-2)/2\) | Even |

These are the conventions of [Gaberdiel–Li, §2, (2.10), and §3.1](https://arxiv.org/html/2506.14655v2#S2). Half-integral conformal weight does not itself specify parity. The generating set need not be minimal: finite-rank relations can make some listed components composite.

## Specified question

Determine whether, for every stated \(N,\tau\),

\[
\boxed{
V_N(\tau)=\operatorname{Span}_{\mathbb C}
\left\{\mathbf1,\ :\partial^{n_1}A_1\cdots\partial^{n_r}A_r:
\ \middle|\ r\ge1,\ n_i\in\mathbb Z_{\ge0},\ A_i\in S_N(\tau)\right\}.
}
\]

Here \(\partial=L_{-1}\), and the colons denote a fixed nested ordering of the actual VOA \((-1)\)-products. Each product and linear combination is finite. This is strong generation in the physical algebra, with its actual relations; no free generation or completion is asserted. Closing a set under arbitrary singular OPEs is a weaker generation criterion and does not replace the displayed span.

A proof establishes the spanning equality at every conformal weight, for all finite ranks and finite interacting couplings, with the stated identification of generators. A counterexample supplies one \(N,\tau\) and a nonzero exact Schur class outside the span. A signed character match or an abstract algebra with these generators alone supplies neither certificate.

**Scope: original conjecture, specified interacting SU(N) formulation.** The source is [Beem et al., Conjecture 3, §5.3.3](https://arxiv.org/html/1312.5344#S5.SS3.SSS3), specialized to this gauge family; [Chang–Lin–Wu, Conjecture 1 and §2.3](https://arxiv.org/html/2310.20086v2#S2.SS3) explain the graviton formulation. The free cusp is excluded. The all-finite-coupling quantifier belongs to the conjecture: OPE nonrenormalization for operators that remain protected does not, by itself, prove persistence of the entire protected spectrum. See [Beem et al., §§3.4.1–3.4.2](https://arxiv.org/html/1312.5344#S3.SS4).

No \(U(1)\) factor, other gauge family, defect module or large-rank approximation enters the statement. Identifying an additional \(R\)-filtration, classifying every null relation, or constructing a universal \(\mathcal W\)-algebra at arbitrary central charge is not part of the required result.

## Existing baseline and audit verdicts

The classical relative \(1|2\) cohomology problem and the exact physical VOA problem require a comparison; they are not identified by definition. In particular, [2310.20086v2, §3.2](https://arxiv.org/html/2310.20086v2#S3.SS2) distinguishes quantum BRST corrections and operator-product prescriptions. A classical extra class or a classical completeness computation settles this entry only with the necessary exact comparison. Low-rank searches and signed-index bounds are evidence of different strengths, not an all-rank, all-weight theorem.

The [September 2026 published Bonetti–Meneghelli paper, §1 item (5)](https://link.springer.com/article/10.1007/JHEP09(2026)021) still conjectures the relevant universal-algebra quotient's identification with the physical SYM VOA; its §4.5.2 comparison covers \(h\le4\), although it works at arbitrary rank. [Maruyoshi–Moon–Song, August 2026, §2.3, (19)](https://arxiv.org/html/2608.18926#S2.SS3) independently retains that conjectural status. These are positive recent status evidence, not merely a failure to find a proof.

The all-rank geometric construction and free-field embedding in [Arakawa–Kuwabara–Möller, Theorem 6.11](https://arxiv.org/html/2309.17308v2#S6) do not assert exhaustion by the particular Casimir strong generators. Its \(N=2\) simplicity result does not settle the general case. The [admission audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/schur-graviton-completeness-admission-audit-2026-10-17.md) distinguishes this theorem from later shorthand descriptions that a free-field conjecture has been proved, and checks additional 2025–2026 follow-ups.

**Precision A.** The physical algebra, gauge family, coupling domain, generating fields, product, derivatives, quantifiers and equality are fixed. This uses the atlas's standard physical-QFT baseline rather than adding constructive existence of SYM as a separate prerequisite.

**Well-posedness verdict: PASS after clarification.** There are recognizable affirmative and negative completion criteria without choosing a universal-algebra quotient or a classical-to-quantum identification.

**Open-status verdict: Supported open.** The October 17 audit supports the unresolved general statement using explicit 2026 conjectural-status sources and scope checks of adjacent theorems. It does not certify every existing calculation or exclude unpublished developments.

## Current significance

**Pure theoretical physics: Tier 2, lower.** A complete affirmative result would establish an exact organization theorem for the entire Schur sector of this gauge family, excluding additional protected operator families that signed-index cancellations could conceal. It would settle a substantive finite-rank completeness question and bound unsigned Schur state growth. Its scope remains a particular protected sector; it does not determine the full \(1/16\)-BPS spectrum or establish a full gravitational duality.

**Mathematics: Tier 2, lower.** The direct advance is a uniform strong-generation theorem for a central family of super VOAs, beyond existing constructions and finite checks. The specified conclusion does not classify their complete defining ideals, modules or all super \(\mathcal W\)-algebras, and does not establish uniqueness from a list of weights.

**Ranges and confidence:** physics Tier 2 lower–upper; mathematics Tier 3 upper–Tier 2 upper; medium confidence in both assessments. These are independent affirmative-result ratings against the dated baseline. No unfinished-formulation or conditional-proof marker is required.

### Direct entropy consequence and its limits

The following is an atlas deduction conditional on the displayed completeness statement. There are \(4p\) listed component fields at degree \(p\), including the eight small-\(\mathcal N=4\) currents at \(p=2\). Ordered derivative monomials bound the unsigned dimension from above. Allowing all \(p\ge2\) and treating odd generators as bosonic only enlarges the bound. At doubled conformal weight \(m\), the number of available generator derivatives is at most \(C m^2\), uniformly in \(N\). Thus a bounding partition product has

\[
\log Z_{\mathrm{bound}}(e^{-\beta})
\le C\sum_{m\ge1}m^2\log(1-e^{-\beta m})^{-1}
=O(\beta^{-3}).
\]

For the cumulative unsigned dimension \(D_N(H)=\sum_{h\le H}\dim V_N(\tau)_h\), optimizing \(2\beta H+O(\beta^{-3})\) gives \(\log D_N(H)=O(H^{3/4})\). Consequently \(H=O(N^2)\) implies \(\log D_N(H)=O(N^{3/2})=o(N^2)\). This follows from strong generation, not from the signed Schur index. Under the usual holographic interpretation it excludes macroscopic black-hole entropy in this specified Schur sector; it is not a classification of every \(1/8\)-BPS geometry.

**Minimal negative outcome:** one certified extra exact Schur class has primary physics and mathematics assessments Tier 3 upper, each with range Tier 3 upper–Tier 2 lower. It refutes completeness but need not produce an exponentially large family, black-hole entropy, or a failure of the 4d/2d correspondence. A larger counterexample mechanism would be assessed for its actual additional content.

## Relation to other atlas targets

- [#17](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/17-higgs-branch-reconstruction.md) concerns Higgs geometry and the VOA's reduced \(C_2\) geometry across general \(\mathcal N=2\) theories; neither statement implies the other here.
- [#80](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/80-n4-sym-dressed-unsigned-entropy.md) and [#81](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/81-n4-sym-index-dressed-entropy.md) concern full five-charge entropy. Schur completeness does not determine those larger-sector asymptotics.
- [#82](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/82-n4-sym-e2-degeneration.md)–[#85](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/85-n4-sym-r007-second-obstruction.md) concern formal quantum or classical BMN statements, while [#86](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/86-stable-cartan-image-saturation.md)–[#87](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/87-symplectic-cartan-faithfulness.md) concern classical stable-image restriction. Their complexes and conclusions are distinct from exact Schur strong generation.

This is therefore a separate main-table target, with no duplicate numbered subproblem.
