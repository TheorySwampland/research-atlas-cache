# 77. Nonanomalous compact CFT reconstruction from closed surfaces

[Three-version comparison](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#cft-reconstruction-versions) · [Verification-pending register](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/announced-resolutions.md#problem-77) · [Admission and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/cft-reconstruction-three-versions-audit-2026-10-14.md)

Stable problem ID: 77. Formulated and audited 2026-10-14. **Well-posedness: Pass after clarification. Precision: A. Open status: Claimed resolved; verification pending.**

Version 1 of the CFT reconstruction comparison. This is a baseline-covered comparison entry, not a newly identified open problem. It records the requested nonanomalous CFT question in an existing functorial framework.

## Specified proposition

Choose either oriented bosonic surfaces or oriented spin surfaces, and use the corresponding two-dimensional Riemannian source and bordism setting of McNamara–Wang, arXiv:2607.01322v1, sections 3–4. No field insertions or additional internal-symmetry backgrounds are supplied. All metrics and, in the fermionic case, individual spin structures are retained. Fix the normalization and local counterterm scheme throughout.

Let \(F,G\) be two unitary functorial QFTs in exactly their Definition 4.6, in dimension two on this same source category. Their partition functions are finite and continuous in the specified source data. The CFT question is the restriction to conformal members of this class; the proposition is deliberately stated for the entire defined two-dimensional class, so an additional informal definition of CFT is not needed to apply it. The theories are nonanomalous in the sense that the functor is honest and the closed-surface amplitudes are scalars in the fixed scheme.

Prove
\[
\left[Z_F(\Sigma,m,s)=Z_G(\Sigma,m,s)
\text{ for every connected closed surface of every genus,
every metric }m\text{ and every applicable }s\right]
\Longrightarrow F\simeq G.
\]
Here \(s\) is omitted for bosonic theories. The equivalence is a unitary symmetric monoidal natural isomorphism of the source-preserving functors, with even components in the fermionic case. Equality on disconnected surfaces then follows from multiplicativity. Equality is exact, not equality after a moduli integral, a spin sum, a change of counterterms or a restriction to the torus.

“Nonanomalous” does not mean that the Weyl anomaly or the central charge vanishes. In a conformal example, the metric dependence is retained. Absence of a gravitational anomaly is more than merely asserting \(c_L=c_R\) while ignoring possible global anomalies.

**Precision A.** The source data, target category, analytic and unitarity requirements, equality and natural-isomorphism conclusion are fixed by the pinned definition and the conventions above.

**Scope: specified functorial formulation; CFT restriction of an existing broader claim.** Continuous spectra, divergent finite-volume thermal amplitudes and projective gravitational anomalies are outside this registered model class. The statement does not cover every formal VOA in [#31](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/31-all-genus-voa-reconstruction.md).

## Well-posedness audit

**Verdict: PASS after clarification, 2026-10-14.**

| Check | Finding |
| --- | --- |
| Model class | Definition 4.6 supplies an independent functorial definition; no reconstruction conclusion is an axiom. |
| Vacuum data | Every closed source surface is included, with full metric and spin dependence. Multiplicativity supplies disconnected data. |
| Fermions | Spin sources and super-Hilbert spaces are included. No spin sum discards sector information. |
| Equality | The normalization and counterterms are fixed before the comparison. |
| Output | One unitary monoidal natural isomorphism intertwines all bordism maps. Uniqueness is of the isomorphism class, not the map. |
| Completion | A proof covers every eligible pair; a counterexample must obey the same functorial axioms and agree on all the specified closed data. |

## Open-status audit

**Verdict: Claimed resolved; verification pending.** McNamara–Wang Theorem 1.1 and the uniqueness statement in Theorem 9.5 cover this proposition. Their unitary functorial definition allows fermionic statistics; their stated exclusion of gravitational anomalies does not exclude this version. This is an exact-scope applicability finding, not a new proof audit. [McNamara–Wang v1, sections 1.1, 4.2 and 9](https://arxiv.org/html/2607.01322v1)

The arXiv version history consulted on the audit date lists v1, submitted 1 July 2026. No counterexample to this exact statement was located in the bounded follow-up search. The positive source match, rather than search absence, determines the status. The entry belongs in the verification-pending register and is shown in the main document's three-version comparison; it is excluded from active-open totals.

## Current significance

**Pure theoretical physics: No remaining open-problem increment ‡.** On the explicitly adopted McNamara–Wang baseline, this CFT specialization contributes no new physical completeness theorem. This is not a low rating of that broader theorem's historical importance.

**Mathematics: No remaining open-problem increment ‡.** The requested uniqueness is already supplied by the baseline claim in the same model category. Verifying that proof or proving a genuinely broader statement is a different evaluation unit.

**Range and confidence.** No Tier interval is assigned to a baseline-covered specialization. Confidence in the scope match is high; this does not measure confidence in every step of the source proof. The marker ‡ conditions coverage and the no-increment assessment on the cited claim's correctness. If its scope or validity changes, reassess rather than automatically assigning a historical tier.

## Relation to the other versions

[#78](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/78-anomalous-analytic-cft-reconstruction.md) fixes a line-valued anomaly and asks an analytic global question. [#79](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/79-local-field-vacuum-sewing-reconstruction.md) uses marked local raw sewing data and reconstructs the local field algebra. Neither is obtained just by renaming the data in this entry. In particular, an all-genus formal VOA series does not by itself supply the finite global functor required here.
