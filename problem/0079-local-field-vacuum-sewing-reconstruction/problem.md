# 79. Local field reconstruction from all-genus raw vacuum sewing data

[Three-version comparison](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#cft-reconstruction-versions) · [Verification-pending register](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/announced-resolutions.md#problem-79) · [Admission and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/cft-reconstruction-three-versions-audit-2026-10-14.md)

Stable problem ID: 79. Formulated and audited 2026-10-14. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Claimed resolved; verification pending.** These metadata and the registered ratings refer to the original NS-local proposition. The [NS/R formal reconstruction extension](#nsr-formal-reconstruction-extension), added on the same date, has a separate B-grade formulation and uncertain open status.

Version 3 is the local reconstruction proposition under exactly N1–N6 of *Local Dynamics from All-Genus Vacuum Sewing Data: Unitary Two-Dimensional Field Algebras with Fermions*, unified v2.0, 9 October 2026. The source is pinned to [commit eff9e8cb, paper/main.tex](https://github.com/caiidd/Reconstruction-of-Unitary-VOAs-from-All-Genus-Partition-Functions/blob/eff9e8cb28658b72336410167dbc164d9f433993/paper/main.tex), SHA-256 `8c3c675c9050f23ba20f1bb172cc9b71ddd8bde5c6f5aad08f1eeed0d5c0da76`. The defined assertion, rather than the phrase “all CFTs,” is the evaluation unit.

The [current-version re-audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/78-79-current-version-audit-2026-10-14.md) separately checks this unchanged NS proposition and the NS/R supplement for well-posedness, open status and significance. It retains the original A/pending assessment, while completing the supplement's audit with a B/incomplete-formulation verdict. The pinned source statement and hash were rechecked; no full independent proof certification is implied.

## Specified proposition

Use the exact axioms in that source, section 2.2, and the data in section 2.4. In particular,
\[
F=\bigoplus_{\alpha=(h,\bar h,p)}F_\alpha,\qquad
h,\bar h\geq0,\quad p\in\{0,1\},\quad h-\bar h\in\mathbb Z+p/2.
\]
There is one normalized vacuum, a positive Hermitian form, and finitely many states below every finite total-energy bound. Two commuting unitary Virasoro actions supply the left and right stress tensors. All weight-resolved bilinear field products are part of the existing model. The specified antiunitary involution and ordinary symmetric invariant bilinear form, the exact spin-dependent inversion identity, and the scalar OPE convergence with spectators and finite nested trees are required. Neither \(c_L=c_R\), rationality, finite generation, thermal-trace convergence nor global sewing convergence is imposed. N6 is a local analytic condition, so this is not a claim requiring no analytic assumptions at all.

Let \(B(u,v)=\langle\theta u,v\rangle\), normalized by \(B(\Omega,\Omega)=1\), and take homogeneous \(B\)-dual bases \(e_{\alpha,i},e^i_\alpha\). Define the ordered contractions
\[
R^F_{\alpha_1,\ldots,\alpha_g}(\mathbf w,\mathbf z)
=\sum_{i_1,\ldots,i_g}
B\!\left(\Omega,
\left[\prod_{a=1}^{g}
Y(e_{\alpha_a,i_a};w_a,\bar w_a)
Y(e^{i_a}_{\alpha_a};z_a,\bar z_a)\right]\Omega\right).
\]
The product is ordered by increasing \(a\), with the \(w_a\) factor before the \(z_a\) factor. Each basis sum is finite at fixed labels. There is no extra supertrace sign in this raw definition; the source fixes all later exchange signs. Set
\[
\mathcal Z^{\mathrm{raw}}_{F,g}
=\sum_{\boldsymbol\alpha}R^F_{\boldsymbol\alpha}(\mathbf w,\mathbf z)
\prod_{a=1}^g\rho_a^{h_a+\bar h_a}\upsilon_a^{2(h_a-\bar h_a)},
\qquad \mathcal Z^{\mathrm{raw}}_{F,0}=1.
\]
These are generalized formal series with real radial exponents and integral angular exponents, not necessarily ordinary integer-power series. Absent labels have zero coefficient. The exponents retain the weights and parity since, writing \(\Delta=h+\bar h\) and \(k=2(h-\bar h)\),
\[
h=\Delta/2+k/4,\qquad \bar h=\Delta/2-k/4,\qquad p=k\bmod2.
\]
Equality means equality of every coefficient as a continued local real-analytic function of the same ordered endpoints. No common spectrum, multiplicities, field basis or individual OPE coefficients are supplied.

For every pair of N1–N6 models \(F,G\), prove
\[
\left[\mathcal Z^{\mathrm{raw}}_{F,g}=\mathcal Z^{\mathrm{raw}}_{G,g}
\text{ for every integer }g\geq0\right]
\Longrightarrow F\cong G.
\]
The isomorphism is one even complex-linear bijection preserving numerical weights, the Hermitian form, PCT, vacuum, both conformal vectors and every field product. It consequently extends to a Hilbert-space unitary. The map itself need not be unique. This is uniqueness among existing models, not existence from an arbitrary proposed scalar family.

**Precision A.** The pinned axioms and formulas fix all quantifiers, local convergence conventions, ordinary pairing, parity, equality and output. The fermionic convention is a restriction on the model class, not an unspecified sign choice.

**Scope: candidate formalization; NS-local field reconstruction with possible gravitational anomaly.** All products in this class are included, including even–odd and odd–odd products and nonfactorized left/right sectors. Coverage of arbitrary conventional fermionic CFTs is not established. Additional Ramond sectors, physical global spin amplitudes, anomaly-line reconstruction and global analytic sewing are outside this original assertion. The separate supplement below adds an NS/R formal target without transferring this assertion's proof claim to it.

## Well-posedness audit

**Verdict: PASS for the specified candidate formulation, 2026-10-14.**

| Check | Finding |
| --- | --- |
| Objects independent of conclusion | N1–N6 specify an existing field algebra without assuming reconstruction. |
| Finiteness and positivity | Every fixed-weight contraction is finite; the real form and Hermitian positivity are explicit. |
| Fermionic conventions | N4 uses an ordinary symmetric form; N5 fixes the spin phase and factor order. These are not silently replaced by a different VOSA convention. |
| Local limits | N6 includes spectators and finite OPE trees, with finite index contractions before absolute values. |
| Complete input | All genera, all numerical exponents and the ordered endpoint dependence are retained. No named local correlators are independently supplied. |
| Exact output | A single common map preserves all products and both stress tensors. |
| Broader interpretation | No global spin reconstruction or arbitrary-data existence is inferred from this local statement. |

The grade is about a fixed proposition. It does not certify the universal proof or identify this axiomatic class with all physical CFTs.

## Open-status audit

**Verdict: Claimed resolved; verification pending.** The pinned manuscript's Theorem 2.1 asserts exactly this positive statement. Its Corollaries 8.1 and 9.1 assert the bosonic specialization and [#31](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/31-all-genus-voa-reconstruction.md). The source and claim were checked against the local Git blob and its hash; earlier AI or human audit verdicts were not transferred to the unified manuscript.

Independent proof verification remains required for the complete mixed/odd contraction extraction, the passage to one common map, both stress vectors and the scalar VOA interface used for #31. An unchecked obligation is not a demonstrated gap. The manuscript's separate nonunitary counterexample does not refute this unitary proposition and is not included in its significance rating.

McNamara–Wang's global functorial result does not directly establish this assertion for all N1–N6 models. A model/data/equivalence bridge would be needed. The Johnson-Freyd categorical statement is a further relevant baseline, not evidence that such a bridge is impossible. The proposed source explicitly leaves the global interfaces outside its conclusion. Thus the status comes from an exact local proof claim, not from declaring the global theorem inapplicable merely by title.

The current audit also includes a narrow conditional comparison: Eberhardt–Levine claim spectrum-to-full-theory uniqueness in their discrete bosonic \(c_L=c_R=1\) setting with a convergent modular-invariant torus trace. They distinguish their rigorous modular-bootstrap analysis from the physics-language uniqueness argument. That scope does not cover arbitrary N1–N6 models or alter this pending status. [2609.16111v1, sections 1–2 and 4](https://arxiv.org/html/2609.16111v1)

## Relation to problem 31

An ordinary simple unitary CFT-type VOA embeds by
\[
F_{n,0}=V_n,\qquad \bar L_m=0,\qquad c_R=0,\qquad
Y_F(u;z,\bar z)=Y_V(u,z),\qquad p=0.
\]
The source's Lemma 9.2 checks the required scalar local convergence using VOA rationality and finite-tree expansions. With \(q_a=\rho_a\upsilon_a^2\), the raw series becomes precisely the Carpi–Codogni series in #31, including its rational coefficient comparison. No representation-theoretic rationality or thermal hypothesis is added. The stronger unitary output in this entry implies #31's requested algebraic isomorphism.

Consequently **#79 implies #31** through the stated interface. A reverse reduction for general coupled or fermionic local models has not been established. A larger object class by itself is not a proof of logical nonequivalence.

For the restricted bosonic class \(F=V_L\otimes\overline{V_R}\), the algebraic reconstruction statement, with the same output standard as #31 and fixed left/right labels, is equivalent to #31: the series factorizes, and its coefficient at all right vacuum weights recovers the left series, and conversely. Apply #31 to each factor; take \(V_R=\mathbb C\) for the converse implication. This argument does not independently establish preservation of a separately chosen unitary structure. General coupled models need not be of this form. [Carpi–Codogni, Definition 3.2 and Remark 3.8](https://arxiv.org/html/2605.26972v1), [Moriwaki, section 3.3](https://arxiv.org/html/2007.07327v4)

The later [VOSA extension under #31](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/31-all-genus-voa-reconstruction.md#vosa-vacuum-reconstruction-extension) supplies a local conditional deduction for standard simple unitary VOSAs: change PCT by parity, transport the raw pairing signs, and verify the super scalar finite-tree interface. This establishes a proposed applicability route for that conventional chiral NS class, subject to the [interface review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/31-vosa-extension-audit-2026-10-14.md) and this entry's pending main proof. It does not establish coverage of arbitrary nonchiral fermionic models or the separate NS/R supplement, and does not change the aggregate ratings.

## Current significance

**Pure theoretical physics: Tier 2 (subdivision unresolved) ‡.** Count #31 once, then credit completeness for the specified coupled bulk products and graded local algebra without a prior global realization. This supplies substantive local information beyond reconstructing two independent chiral algebras. The general vacuum-completeness principle is already present in the conditional global baseline, and the additional physical reach outside its domain has not been fully mapped. That supports broad Tier 2 without a settled upper/lower subdivision or Tier 1 promotion.

**Mathematics: Tier 2, upper ‡.** The combined result gives a complete separating invariant for the stated field-algebra class, recovers all multiplication, and includes the exact unitary VOA target. The essential candidate contribution is obtaining the requisite complete contractions from the specified raw data and applying known reconstruction tools. General real tensor-invariant separation is prior work, not a new theorem of this project. [Young, ICALP 2025](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2025.136)

**Plausible range and confidence.** Physics and mathematics: Tier 2 lower–upper, medium confidence. The marker ‡ uses McNamara–Wang v1 as a conditional public baseline; significance assumes a correct and original resolution of this local claim and is separate from proof-audit status. The general categorical precedent is also included in the novelty comparison.

### Whole-result comparison with problem 31

The current displayed assessment is the complete original #79 result above, including its #31 consequence once. The former marginal comparison that assumed #31 and its proof architecture already credited is retained in the [October 14 audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/78-79-current-version-audit-2026-10-14.md#current-significance-review). It is no longer a separate displayed rating. The [whole-result reassessment](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/cft-expanded-result-ratings-2026-10-14.md) also assesses the result after adding the NS/R candidate below. These overlapping results have separate evaluation units; their ratings are not additive. The nonunitary counterexample remains outside the assessments.

## Next verification

Audit the pinned positive theorem and its exact #31 specialization. Separately test whether standard fermionic model conventions meet N4–N6. For the new NS/R branch, complete the explicit local spin axioms and geometric raw-input definition, then audit contraction extraction and existing-theorem applicability. Physical global realization remains a separate problem.

## NS/R formal reconstruction extension

**Supplement added and re-audited 2026-10-14: precision B; well-posedness audit completed with formulation incomplete; open status Status uncertain.** The [candidate formulation and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/79-nsr-formal-reconstruction-2026-10-14.md) specify the intended NS/R objects, raw data, equivalence, remaining choices and literature boundary. They supplement #79 without replacing its original theorem or creating another stable ID.

The candidate asks whether **all closed marked spin vacuum sewing series determine an existing NS/R system**. Both sectors carry separate weight and parity labels. The output preserves NS–NS, NS–R, R–NS and R–R products, PCT/duality, both Virasoro actions and spin lifts, through one compatible pair of even unitaries. R parity is not inferred from the NS spin-statistics formula. Compare coefficients in one fixed even line anomaly, retaining every spin structure and both ordinary-trace and supertrace closures. No convergence of the higher-genus series is assumed.

This expands both the input and the output. Keeping only the original NS data cannot suffice: the [Arf diagnostic in the supplement](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/79-nsr-formal-reconstruction-2026-10-14.md#why-the-input-must-expand) distinguishes theories with the same NS vacuum algebra but different R parity. Thus this branch is not automatically a logical strengthening of the original #79, and does not inherit its implication to the full scope of #31.

| Branch within #79 | Precision and formulation audit | Open-status audit | Assessment unit |
| --- | --- | --- | --- |
| Original N1–N6 NS-local reconstruction | A; Pass for the specified candidate | Claimed resolved; verification pending | Existing aggregate: physics Tier 2 (subdivision unresolved) ‡; mathematics Tier 2 upper ‡. |
| Expanded result: original NS proposition AND NS/R supplement | B for the combined target; original NS remains A, while R duality/PCT/lifts, mixed covariance, branch/convergence axioms and raw sewings remain incomplete | Original NS claim pending; NS/R Status uncertain; no claim covers both | Whole result: physics Tier 2 (subdivision unresolved) †‡; mathematics Tier 2 upper †‡; low confidence. |

The expanded-result ranges are Tier 2 lower–upper in both columns, with low confidence because the NS/R formulation remains incomplete (†). The conditional external baseline (‡) is the same reconstruction precedent used for the original NS assessment; #31 and #79 are not assumed as prior established results and subtracted. The assessment concerns the conjunction of the two statements, since the NS/R candidate alone is not known to imply all of the original NS theorem. It retains the original reconstruction contribution and credits the mixed-sector scope once, without a primary-tier promotion. The [reassessment record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/cft-expanded-result-ratings-2026-10-14.md) preserves the earlier increment-only scores; the counted #79 row remains unchanged.

**Relation to #78.** This branch reconstructs formal/local NS/R operations without assuming an analytic global theory. Supplying actual closed spin amplitudes and all of #78's analytic assumptions instead returns to #78. Neither statement proves local-to-global existence, nor that one local algebra has a unique global completion. General superline or Clifford-valued anomalies are outside both chosen versions.
