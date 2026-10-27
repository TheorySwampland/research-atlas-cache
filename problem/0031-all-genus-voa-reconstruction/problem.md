# 31. Reconstruction of unitary VOAs from all-genus partition functions

[Main comparison table](../hep-th-open-problems-significance-2026-09-28.md#problem-31) · [Verification-pending register](../announced-resolutions.md#problem-31) · [Current source audit](../records/cft-reconstruction-three-versions-audit-2026-10-14.md) · [Original review](../records/a-grade-review-2026-09-29.md)

Stable problem ID: 31. Reviewed 2026-09-29; source status updated 2026-10-14. **Well-posedness: Pass after clarification. Precision: A. Open status: Claimed resolved; verification pending.**

Current significance retained on 2026-10-14, with the McNamara–Wang conditional baseline explicitly marked ‡. The [October 8 review](../records/full-current-significance-review-2026-10-08.md#problem-31) records the earlier assessment. A matching proof claim is now tracked with the broader local proposition [#79](79-local-field-vacuum-sewing-reconstruction.md); no independent proof verdict is inherited.

**Specified proposition.** For every pair of simple unitary CFT-type complex VOAs \(U,V\), use the formal sewing series \(\mathcal Z_{U,g},\mathcal Z_{V,g}\) of Carpi–Codogni Definition 3.2, with invariant bilinear forms normalized by \((\Omega,\Omega)=1\). Compare the same labeled sewing variables, identifying each coefficient with its rational function as in Remark 3.7, so that
\[
\mathcal Z_{U,g},\mathcal Z_{V,g}\in
\mathbb C(w_1,\ldots,w_g,z_1,\ldots,z_g)[[q_1,\ldots,q_g]].
\]
Prove
\[
\left[\mathcal Z_{U,g}=\mathcal Z_{V,g}\ \text{for every integer }g\ge0\right]
\Longrightarrow U\cong V
\]
as VOAs, preserving the vacuum, conformal vector, and state-field correspondence. Equality means coefficientwise equality in this ring; at \(g=0\) the coefficient ring is \(\mathbb C\).

**Precision A.** The model class, normalized invariant form, labeled sewing variables, rational coefficient functions, genus quantifier, and VOA isomorphism are fixed. No analytic convergence on all moduli space or comparison of unchosen trivializations is required.

**Scope: conditional version.** The unitary restriction of Carpi–Codogni Conjecture 1.3. Its unrestricted self-dual CFT-type formulation uses “self-dual” to mean self-contragredient, not holomorphic.

**Historical baseline before the full-scope repository claim.** As of 2026-10-08, equal all-genus data are known to recover the partition-function subalgebra and the VOA as its module, but general vertex multiplication remains missing. Holomorphic lattice VOAs and unitary holomorphic c=24 cases with nonzero weight-one space are already reconstructed. McNamara–Wang establish closed-manifold reconstruction in their unitary functorial-QFT setting, while explicitly excluding gravitationally anomalous chiral theories. This supplies a neighboring physical completeness principle without proving the formal chiral theorem here. No later applicable general proof or counterexample was located. [Carpi–Codogni, Conjecture 1.3 and Theorems 12.19, 13.9, 14.2](https://arxiv.org/html/2605.26972v1), [McNamara–Wang, Theorem 1.1 and §1.1 footnote 5](https://arxiv.org/html/2607.01322v1)

**Pure theoretical physics: Tier 2, lower ‡.** Establishes completeness of formal all-genus vacuum sewing data for the full specified unitary chiral class. The missing recovery of local operator products is substantive, but the broader completeness principle is already present in the neighboring nonanomalous functorial-QFT theorem. The present contribution concerns its unresolved chiral algebraic setting rather than a first general assertion that closed-manifold data can determine local physics.

**Mathematics: Tier 2, upper ‡.** Shows that a specified family of formal geometric invariants separates every unitary VOA isomorphism class, recovering the vertex multiplication still absent from the subalgebra-and-module reconstruction theorem. This remains a substantial structural result without implying a finite-genus algorithm or classification.

**Cross-field contribution.** Relates closed-surface sewing data to the full chiral operator algebra. Interpreting the series as global geometric modular forms requires the additional hypotheses stated in the source.

**Limits.** No finite bound on the required genus or efficient reconstruction is asserted. This does not by itself prove Monster uniqueness ([#16](16-monster-voa-uniqueness.md)): equality of all higher-genus data with the Monster remains a separate requirement. Neither convergence on all moduli space nor reconstruction of general nonchiral CFTs is included.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 upper, medium. Mathematics: Tier 2 lower–upper, medium.

## Current source and status audit

**Well-posedness verdict: PASS after clarification, retained 2026-10-14.** The original quantifiers, Carpi–Codogni input and VOA-isomorphism conclusion above are unchanged.

**Open-status verdict: Claimed resolved; verification pending.** The unified v2.0 manuscript explicitly states this proposition as Corollary 9.1 and checks its local-model interface in section 9, including Lemma 9.2. The source is pinned to [commit eff9e8cb, paper/main.tex](https://github.com/caiidd/Reconstruction-of-Unitary-VOAs-from-All-Genus-Partition-Functions/blob/eff9e8cb28658b72336410167dbc164d9f433993/paper/main.tex), SHA-256 `8c3c675c9050f23ba20f1bb172cc9b71ddd8bde5c6f5aad08f1eeed0d5c0da76`. This is a matching claim, not a certification of its proof. The complete mixed-contraction extraction, all-weight reconstruction and exact scalar VOA interface remain independent verification tasks.

The supplied positive route is #79, then its bosonic specialization, then #31. A failure in a broader fermionic argument would need to be assessed for its actual effect on the bosonic/chiral route; neither success nor failure is transferred automatically. The general reverse implication from #31 to #79 is not established. The entirely factorized bosonic algebraic version is equivalent to #31 by extracting the opposite side's vacuum coefficient.

The ‡ marker conditions the significance comparison on McNamara–Wang v1 in its own framework. The retained tiers describe the contribution of a correct, original resolution of #31 against that public baseline; they do not first count the proposed repository proof as established knowledge. The broader #79 rating counts this contribution once. The [October 14 admission record](../records/cft-reconstruction-three-versions-audit-2026-10-14.md) records the exact-version comparison and placement change.

## VOSA vacuum reconstruction extension

The [VOSA formulation and interface deduction](../formulations/31-vosa-vacuum-reconstruction-2026-10-14.md), added on 2026-10-14, extends the model class to simple unitary CFT-type vertex operator superalgebras with the standard half-integer grading and spin–statistics relation. Its input is the explicitly defined all-genus raw vacuum series, including odd states, with coefficients in the same rational-function field and propagation powers \(t_a^{2h_a}\). Its output is an even VOSA isomorphism. In the purely even case, \(q_a=t_a^2\) recovers the original proposition above.

**Supplement precision: A. Well-posedness: Pass for the specified candidate formulation. Open status: Claimed resolved; verification pending, as a locally derived conditional corollary of #79.** The deduction converts the standard PCT convention by \(\theta_-=P\theta_+\), transports the dual-basis signs and checks the scalar finite-tree convergence needed for N6. It is a separate local derivation, not an extra assertion already contained in the source's ordinary-VOA Corollary 9.1. The [interface and rating audit](../records/31-vosa-extension-audit-2026-10-14.md) records its dependencies and review limits.

The implication chain is **#79 ⇒ this VOSA extension ⇒ original #31**, conditional on the correctness of #79's pending theorem. A reverse reduction from #31 alone has not been established. The extension reconstructs the NS vacuum algebra; it does not choose Ramond sectors, an \(N=1\) superconformal vector, or a global spin CFT. The [NS/R supplement to #79](../formulations/79-nsr-formal-reconstruction-2026-10-14.md) remains a different target.

**Full VOSA proposition: physics Tier 2 lower ‡; mathematics Tier 2 upper ‡.** Physics range: Tier 3 upper–Tier 2 upper; mathematics range: Tier 2 lower–upper; medium confidence in both. At the user's request these assess the complete extended theorem, including ordinary #31, against the external baseline rather than assuming #79 already established. The [whole-result reassessment](../records/cft-expanded-result-ratings-2026-10-14.md) replaces the displayed interface-only scores and retains them in history. Standard fermionic chiral coverage enlarges the result without justifying a higher primary tier. The original ratings above and the supplement's A/pending status are unchanged; it has no separate stable ID or counted row.

## Historical well-posedness and open-status check

**Review date: 2026-09-29. Verdict: PASS with clarification; precision A; status supported-open.**

The original statement cites a definite sewing construction and is sufficiently specified for A. Its main avoidable ambiguity is the phrase “coefficientwise”: vertex-operator correlation functions can have different Laurent expansions in different radial-ordering regions. The replacement specifies the rational coefficient functions in common labeled variables, following Remark 3.7. This is an equivalent, more transparent comparison convention, not a stronger equality requirement. It avoids an accidental dependence on a Laurent-expansion chamber.

Unitarity in the specified CFT-type class supplies a nondegenerate invariant bilinear form, and vacuum normalization fixes the convention used in the sewing contraction. The ring in the replacement fixes what equality means without assuming global analytic convergence or identifying sections of a line bundle without a trivialization. The quantifiers range over every eligible pair and every nonnegative integer genus; no unannounced finite-genus cutoff, rationality, or holomorphicity assumption is introduced. The conclusion is VOA isomorphism, rather than merely equality of characters, module categories, or Hilbert-space dimensions. The forms and formal series have independent definitions, so the hypothesis does not presuppose the desired isomorphism. [Carpi–Codogni, 2605.26972v1, Definition 3.2, Remarks 3.6–3.7 and §12.1](https://arxiv.org/html/2605.26972v1)

A serious apparent status conflict emerged in fresh searches for the source identifier and for “unitary partition functions reconstruction 2026 VOA proof counterexample.” McNamara–Wang's July 2026 paper announces reconstruction of unitary functorial QFTs from closed-manifold partition functions and discusses Friedan–Shenker reconstruction. However, §1.1 footnote 5 explicitly excludes gravitationally anomalous theories, including chiral CFTs, from Theorem 1.1 as stated. The footnote also cites Carpi–Codogni. This is a concrete hypothesis mismatch, not a reason to declare the VOA conjecture resolved or to silently replace it by nonchiral reconstruction. [McNamara–Wang, 2607.01322v1, Theorem 1.1 and footnote 5](https://arxiv.org/html/2607.01322v1)

The remaining gap is recovery of the whole vertex multiplication from the all-genus invariants in the unrestricted unitary VOA class. Existing reconstruction of the partition-function subalgebra and its ambient module does not supply that multiplication; special holomorphic cases do not cover every pair. No applicable general proof or counterexample was found. [Carpi–Codogni, 2605.26972v1, Conjecture 1.3 and Theorem 12.19](https://arxiv.org/html/2605.26972v1)

The clarification preserves scope. The [2026-10-08 review](../records/full-current-significance-review-2026-10-08.md#problem-31) supplies the current significance assessments. The conclusion remains a uniqueness principle for formal chiral data. It neither asserts a finite reconstruction algorithm nor upgrades the result to a full nonchiral CFT construction.
