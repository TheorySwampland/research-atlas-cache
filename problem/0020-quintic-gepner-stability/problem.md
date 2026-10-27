# 20. Gepner-type stability on smooth quintics (locally finite version)

[Main comparison table](../hep-th-open-problems-significance-2026-09-28.md#problem-20) · [Review record](../records/a-grade-review-2026-09-29.md)

Stable problem ID: 20. Formulation reviewed 2026-09-29; release scope checked 2026-10-07. **Well-posedness: Repaired. Precision: A. Open status: Claimed resolved; verification pending.**

## Release update of 2026-10-07

**Current disposition: claimed resolved; verification pending.** [Theorem 1.1 and Proposition 2.3](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-Gepner-stability-condition-on-every-smooth-quintic-threefold-September-24-2026/paper.pdf) claim the required symmetry-constrained stability condition for every smooth complex quintic, including local finiteness and an additional numerical support property. Under the cited Orlov equivalence, the autoequivalence corresponds to grade shift; the normalized eigencharge can be rescaled to the fixed supertrace charge below. The slicing and finiteness proof has not been independently certified here, and no family-level Lean proof is documented in the inspected catalog. The dossier moves to the [verification register](../announced-resolutions.md#problem-20), retaining its original weaker locally finite formulation and ratings.

[Full release review](../records/openai-mathematics-release-review-2026-10-07.md).

**Specified proposition.** For every homogeneous quintic \(W\in A=\mathbb C[x_1,\ldots,x_5]\) such that \(X=(W=0)\subset\mathbb P^4\) is smooth, prove that \(\mathrm{HMF}^{\mathrm{gr}}(W)\) admits a locally finite Bridgeland stability condition \(\sigma_G=(Z_G,\mathcal P_G)\) with the following conventions. A factorization has finite-rank graded free modules \(P^0,P^1\); writing \(P^i=\bigoplus_j A(n_j^i)\) with \(A(k)_\ell=A_{\ell+k}\), set \(Z_G(P^\bullet)=\sum_j e^{2\pi i n_j^0/5}-\sum_j e^{2\pi i n_j^1/5}\). Require the usual phase, shift, Hom-vanishing, and finite Harder–Narasimhan-filtration axioms, and local finiteness in the sense that for every phase \(\phi\), the quasi-abelian extension category \(\mathcal P_G((\phi-\epsilon,\phi+\epsilon))\) has finite length for sufficiently small \(\epsilon>0\). For the grade shift \(\tau=P^\bullet\mapsto P^\bullet(1)\), with \(\tau^5=[2]\), require \(\tau\mathcal P_G(\phi)=\mathcal P_G(\phi+2/5)\) for all \(\phi\in\mathbb R\). We explicitly select the locally finite formulation, with no additional numerical support-property requirement; this is the version assessed here.

**Precision A.** The polynomial class, finite-generator grading convention, exact central charge, slicing axioms, local finiteness, and Gepner symmetry are fixed. The central charge is the finite expression in Toda’s quintic paper, §2.2, equation (6) and its following display; Definition 1.1 of the earlier paper defines Gepner type and is not the supertrace definition. Local finiteness follows the earlier paper, §4, Step 2. This explicit convention avoids silently adding a numerical support-property requirement; such a requirement can instead be posed as a separately labelled strengthening. The repaired, fully specified existence assertion is A.

**Scope: specified formulation / subproblem.** The explicit locally finite Gepner formulation on smooth quintics, with no additional numerical support-property requirement. Equivalence to a numerical-support version is not established here; the significance ratings below apply to this selected scope.

**Baseline before the October 2026 release.** Xu proves the sheaf Bogomolov–Gieseker inequality motivated by Toda, but explicitly says the Gepner stability construction remains incomplete (4 January 2026, introduction following Theorem 1.2). Existence of other stability conditions does not impose this central charge and grade-shift symmetry. A 17 September 2026 SSRN posting claims a partial support/Harder–Narasimhan result and itself identifies a remaining complex-object inequality obstacle; it does not claim the complete target and is not treated here as an established construction. [Toda, §2.2, Conjecture 2.4](https://arxiv.org/html/1305.0345), [Toda, §4, Step 2](https://arxiv.org/html/1302.6293), [Xu](https://arxiv.org/html/2511.21288v2), [September partial claim](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7477912)

**Pure theoretical physics: Tier 2, lower.** Establishes a specified D-brane stability structure in a nongeometric phase of a standard compact CY₃.

**Mathematics: Tier 2, upper.** Constructs a stability condition constrained by an autoequivalence in the derived/matrix-factorization category of an important CY₃.

**Cross-field contribution.** Formalizes the D-brane prediction at the Gepner phase as a stability condition compatible with an autoequivalence.

**Limits.** Does not establish general Bridgeland existence, the full BPS spectrum, or all of Π-stability.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 lower, medium. Mathematics: Tier 2 lower–Tier 2 upper, medium.

## Earlier well-posedness and open-status check of 2026-09-29

This dated assessment is preserved as history. Its open-status conclusion is superseded by the release update above.

**Verdict: REPAIRABLE, now repaired to precision A; supported-open as checked on 2026-09-29.** The original entry points to the wrong numbered definition for the central charge and does not specify which finiteness convention accompanies “Bridgeland stability.” Those are fixable source and convention issues, not evidence against the conjecture. The selected repair uses the explicit locally finite formulation and preserves the specified Gepner phase.

The central charge is a finite sum over generators of the two free graded modules. Its signs depend on the displayed grading convention; it is not an ordinary trace of an operator on infinite-dimensional polynomial modules. The precise source is [Toda, §2.2, equation (6) and the following display](https://arxiv.org/html/1305.0345). Smoothness of the projective hypersurface ensures the associated homogeneous affine cone has an isolated singularity. The grade-shift identity and phase increment then specify a compatible categorical symmetry. This is a condition on the full slicing, not merely an eigenvector identity for the central charge.

Finiteness needs independent attention. [Toda, Remark 2.2](https://arxiv.org/html/1302.6293) mentions numerical and support properties without giving their definitions, while §4, Step 2 explicitly requires local finiteness. The repair spells out that latter requirement, alongside finite Harder–Narasimhan filtrations. It does not infer local finiteness from an assumed discrete central-charge image. Nor does it silently replace the target by a modern numerical stability condition with an unspecified charge lattice. The cited sources do not establish that Toda intended to exclude support, nor that the selected version implies a numerical support property. A numerical support-property version is meaningful but should be an explicit alternative, using the natural numerical Grothendieck group through Orlov equivalence, not the generally incorrect identification of the full Grothendieck group with a rank-four lattice.

The fresh status search checked [Xu’s 4 January 2026 revision](https://arxiv.org/html/2511.21288v2): its strong sheaf inequality is proved, and its introduction expressly leaves the Gepner construction open. A [17 September 2026 SSRN posting](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7477912) claims partial support/HN progress but does not assert the full symmetry-constrained existence theorem. Its abstract still leaves an inequality for complexes unresolved. That partial claim has not been independently verified in this audit and cannot close the target.

The remaining task is a slicing satisfying the fixed central charge, filtration and finiteness axioms, and the grade-shift equality simultaneously. Current sources support open status rather than a claimed resolution. The scope is a specified formulation/subproblem, without asserting equivalence to every version of Toda’s conjecture. Existing physics Tier 2 lower and mathematics Tier 2 upper remain conditional on this selected scope; a proof would not by itself classify all BPS states or establish general Π-stability.
