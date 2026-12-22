# 78. Analytic CFT reconstruction with a fixed line-valued sewing anomaly

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-78) · [Three-version comparison](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#cft-reconstruction-versions) · [Admission audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/cft-reconstruction-three-versions-audit-2026-10-14.md) · [Theorem applicability and candidate proof](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/78-anomaly-reconstruction-applicability-audit-2026-10-14.md) · [Six-step proof review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/78-six-step-proof-review-2026-10-14.md)

Stable problem ID: 78. Formulated and audited 2026-10-14. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Claimed resolved; verification pending.**

Version 2 concerns existing global theories that allow gravitational anomaly and satisfy the specified analytic functorial axioms; the complete ordinary complex line-valued anomaly \(\alpha\) is fixed in advance. “Functorial” here means sewing twisted by that fixed \(\alpha\). Its sewing and reflection maps, charges, cylinder lifts and normalizations are all supplied as input. The specified analytic axioms include trace-class conditions, analytic dependence and cylinder limits. This is a uniqueness question within the restricted anomaly class below, not a reconstruction of an unknown anomaly or a statement about arbitrary anomalous CFTs.

The [current-version audit of #78 and #79](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/78-79-current-version-audit-2026-10-14.md) rechecks well-posedness, open status and current significance after this wording clarification. The formal definition block is unchanged. It retains A, the specified-class pass, the local proof claim's verification-pending status and both primary ratings; the additional AI review does not constitute external proof certification.

## Fixed source and anomaly

Use the Segal sewing category of finite disjoint unions of parametrized oriented circles and compact oriented Riemann surfaces with analytically parametrized incoming and outgoing boundary circles. Surfaces carry analytic collars; sewing is along matching parametrizations. Include all positive-modulus annuli and all genera. For the fermionic version use spin surfaces, spin boundary parametrizations and both bounding (NS) and nonbounding (R) circles. Orientation reversal with complex conjugation gives reflection. Formal identity cylinders are allowed; trace-class requirements below apply to surfaces of positive collar width, not to these identities.

Fix, once for the whole comparison, an ordinary complex line-valued sewing anomaly \(\alpha\). Concretely it assigns a line \(L_\alpha(\Sigma)\) to each source surface, naturally in surface isomorphisms and real-analytic families, together with specified line isomorphisms for disjoint union, composition and self-sewing. Include the empty-surface unit and antilinear reflection maps. These satisfy the associativity, symmetric-monoidal, involution and sewing coherence identities. In the spin version these anomaly lines are concentrated in even parity; signs in the state spaces and spin sewing are still retained. More general superline and Clifford-valued anomalies are outside this chosen version.

The entire anomaly, including its sewing maps, charges and normalizations, is given. Fix the scalar lift of standard cylinders and the vacuum normalization. The same lines are used for both theories. This rules out independently rephasing amplitudes surface by surface. Comparing two isomorphic anomaly presentations is allowed only after transporting through one specified isomorphism compatible with all the above structure.

This is the usual line-extension form of projective functoriality, now with an explicit restricted comparison convention. Segal-type Hilbert-space constructions are exemplified by [Tener, introduction and sections 3–4](https://arxiv.org/pdf/1608.02095v1). No assertion that every conventional fermionic anomaly has this form is made.

## Specified model class and proposition

An eligible theory assigns a separable Hilbert space to each circle type (a super-Hilbert space for spin circles), tensor products to disjoint unions, and even line-valued operators
\[
Z_F(\Sigma):H_F(B_{\rm in})\longrightarrow
H_F(B_{\rm out})\widehat\otimes L_\alpha(\Sigma).
\]
Require the following operational Segal conditions:

1. Disjoint union is tensor product. Composition and self-sewing are the corresponding operator composition and partial traces under the fixed anomaly maps. Spin lifts determine the fermionic sewing signs; both NS and R sewings are included.
2. Reflection gives the Hilbert adjoint through the anomaly's reflection map. Empty-surface amplitude is one. The bounding-circle vacuum is unique and has norm one in the fixed convention.
3. Positive-width surfaces give trace-class operators after a local trivialization of the line, with locally trace-norm real-analytic dependence on surface and boundary parameters. The maps are bounded, and shrinking cylinders converge strongly to the identity. No extra Hilbert summand on which all positive-width bordisms vanish is permitted.
4. Cylinder rotations and dilations have commuting self-adjoint conformal generators, with left and right conformal weights bounded below and finite-dimensional joint eigenspaces below every finite total-energy bound. Fix the vacuum energy shift in the anomaly lift; the vacuum conformal weights are zero. Annulus heat operators are trace class for every positive modulus. No equality of \(c_L\) and \(c_R\) is required.

**Explicit spin sewing convention, clarified in the October 14 follow-up.** In clause 1, for each spatial NS or R circle \(b\), the two temporal closures of the standard cylinder compute \(\operatorname{Tr}(e^{-tK_b})\) and \(\operatorname{Tr}((-1)^{F_b}e^{-tK_b})\), respectively, after applying the supplied anomaly-line lift and sewing maps. Changing a boundary spin lift inserts \((-1)^{F_b}\), and permutations use the graded signs. The temporal antiperiodic closure is the ordinary trace. This expands the existing partial-trace convention; a weaker definition containing only spin labels and arbitrary even operators is not intended. The [follow-up audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/78-anomaly-reconstruction-applicability-audit-2026-10-14.md#trace-and-spin-conventions-used-in-the-candidate-deduction) distinguishes this convention from a proof of abstract unitary duality.

Local trivializations here define norms and analytic dependence, not a license to compare different trivializations as scalar data. The registered conclusion concerns this global sewing theory, including its circle sectors and all surface maps. It does not require a separately chosen VOA presentation.

For every fixed source type and every anomaly \(\alpha\) above, and every pair \(F,G\) in this model class, prove
\[
\left[Z_F(\Sigma)=Z_G(\Sigma)\in L_\alpha(\Sigma)
\quad\text{for every connected closed surface, every conformal structure,
and every applicable spin structure}\right]
\Longrightarrow F\simeq_\alpha G.
\]
An \(\alpha\)-preserving equivalence is a family of even Hilbert-space unitaries, monoidal on disjoint unions, that intertwines every displayed operator and acts as the identity on the fixed anomaly lines. Uniqueness is up to such an isomorphism. Disconnected data follow from multiplicativity. No sum over spin structures, absolute value, phase quotient or moduli integration is taken.

**Precision A.** The category, anomaly presentation, parity restriction, operator ideals, continuity, comparison data and equivalence are specified. The existence of particular models is not assumed as a reconstruction conclusion. The source-category properties needed to apply a particular reconstruction theorem are an applicability question, not an omitted part of the definition.

**Scope: candidate formalization; analytic global theory with fixed ordinary line anomaly.** It permits anomalous theories in this restricted class, and it does not reconstruct the anomaly itself. General modular-functor or Clifford-valued anomalies and arbitrary formal VOAs are not included. In particular, no implication to the full quantifiers of [#31](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/31-all-genus-voa-reconstruction.md) is claimed.

## Well-posedness audit

**Verdict: PASS for the specified candidate formulation, 2026-10-14.**

| Potential ambiguity | Fixed convention |
| --- | --- |
| Scalar versus anomalous amplitude | Equality of sections in the same supplied line, with one coherent identification if presentations differ. |
| Which anomalies | Ordinary complex line extensions, even in the spin case; their full sewing and reflection data are fixed. |
| Which fermionic theory | Both NS and R circles, both temporal trace closures, boundary parity insertions and every closed spin surface are retained. |
| Analytic versus formal input | Actual trace-class surface operators, real-analytic families and finite amplitudes are required. |
| Identity and nondegeneracy | Only positive-width bordisms must be trace class; shrinking-cylinder limits exclude invisible state summands. |
| What is reconstructed | The whole specified sewing functor up to an anomaly-preserving unitary natural isomorphism. |
| What constitutes a counterexample | Two inequivalent eligible theories with identical line-valued amplitudes on all the stated closed surfaces. |

The A grade applies to this restriction, not to the broader phrase “all gravitationally anomalous bosonic or fermionic CFTs.”

## Open-status audit

**Verdict: Claimed resolved; verification pending, after the October 14 six-step proof review.** The [review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/78-six-step-proof-review-2026-10-14.md) checks the local candidate against the unchanged definition above and supplies the graph-realization, spin-sign and trace-norm details. Formal identity cylinders are handled separately from trace-class factors. With those proof repairs, no remaining gap was found for the entire registered class. This is a local Codex-generated claim with a same-model second-pass review; independent external verification is pending. No external scope-matching resolution or claim of priority has been established.

McNamara–Wang v1 excludes gravitational anomalies in its stated CFT application. Johnson-Freyd's report gives a more general reconstruction announcement, but it requires a rigid firm symmetric monoidal dagger source with a unitary dual functor. Fiorenza–Vuppulury's anomaly linearization does not by itself establish those analytic and unitary hypotheses. These three sources therefore do not yet provide a verified direct application to every anomaly quantified here. [McNamara–Wang, section 1.1](https://arxiv.org/html/2607.01322v1#S1.SS1), [Johnson-Freyd, pages 1–3](https://categorified.net/JohnsonFreyd-MFO2612.pdf), [Fiorenza–Vuppulury v2](https://arxiv.org/html/2506.01521v2)

The original three comparison obligations are now separated:

1. **Scalarization and closed input: checked.** On the dual-line extension, \(\widetilde Z(\Sigma,a)=(1\otimes a)Z(\Sigma)\). The given line maps supply composition and reflection, and equality of closed sections supplies equality on every closed lift.
2. **Analytic and source-category requirements: distinguished.** Trace class, local trace-norm analyticity and strong cylinder nondegeneracy survive scalarization. Source rigidity, enriched firmness and compatible unitary duality have not been certified for the entire extension class. Adjoining formal identities does not repair infinite-dimensional rigidity.
3. **Descent: checked.** An even monoidal unitary intertwining all scalar lifts automatically satisfies \((U_{\rm out}\otimes1_L)Z_F(\Sigma)=Z_G(\Sigma)U_{\rm in}\), because dual evaluations separate \(L\). No extra descent theorem or newly reconstructed anomaly action is needed.

The [finite-energy proof](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/78-anomaly-reconstruction-applicability-audit-2026-10-14.md#candidate-finite-energy-proof-of-uniqueness), with the [review's detailed completion](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/78-six-step-proof-review-2026-10-14.md), avoids the unresolved categorical application. It recovers energy/parity blocks from torus traces, approximates their projectors by positive-length cylinders, and obtains every finite tensor contraction from closed sewings. Classical unitary invariant theory gives simultaneous unitaries on finite families; compactness of the product of the block unitary groups gives one choice for all surfaces and energies. Boundedness extends it to the full Hilbert spaces. Fixed anomaly phases, both spin sectors, coupled left/right maps, and all conformal structures are retained.

The full-scope written claim and completed second-pass check justify moving this entry to the [verification register](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/announced-resolutions.md#problem-78), without certifying the proof as independently verified. The spin-statistics convention (T), made explicit before this review, is essential; no claim is made for a weaker spin-labelled even-operator model. The deduction supplies neither existence from arbitrary closed data nor the unrestricted formal VOA conclusion. The local manuscript for [#79](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/79-local-field-vacuum-sewing-reconstruction.md) does not assert this global result.

## Current significance

**Pure theoretical physics: Tier 3, upper ‡.** A correct original proof adds vacuum completeness for the specified anomalous analytic class, including its spin sectors, to the external reconstruction baseline. This is an extension of controlled scope. The reviewed argument does not determine an unknown anomaly or cover the general formal VOA class, and the assessment gives no separate credit for an abstract uniqueness principle already in the baseline.

**Mathematics: Tier 2, lower ‡.** The specified result controls uniqueness of the complete analytic sewing theory with anomaly, including one simultaneous unitary for all energies and surfaces. This supports the existing primary assessment. The finite-energy proof does not establish a general theorem about rigidity of anomaly extensions and receives no separate credit for classical invariant theory or a new abstract reconstruction principle.

**Plausible range and confidence.** Physics: Tier 3 lower–upper, medium confidence. Mathematics: Tier 3 upper–Tier 2 lower, medium confidence. The narrowed ranges reflect the now checked scope: a global uniqueness application, without a stronger anomaly or formal-VOA theorem. Confidence concerns the tier assignment, not proof certification. The marker ‡ retains the external McNamara–Wang and Johnson-Freyd baselines in their stated frameworks. If a prior full-scope source is identified, the original contribution and remaining open-problem increment must be reassessed separately.

The initial exploratory chat entertained physics Tier 2 lower and mathematics Tier 2 upper for a genuinely new anomalous theorem. The completed audit narrows the credited increment in view of the abstract reconstruction route; the [admission record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/cft-reconstruction-three-versions-audit-2026-10-14.md) preserves that reassessment.

The [second-pass review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/78-six-step-proof-review-2026-10-14.md#revised-status-and-significance) retains the primary ratings, narrows both ranges and raises rating confidence from low to medium. A proof using classical tools is not itself a reason to lower the result's significance. Nor does checking our own candidate establish earlier literature coverage or erase its potential original contribution. The local proof is being verified, not silently added to the prior knowledge baseline.

## Relations and remaining verification

The trivial-anomaly case overlaps [#77](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/77-nonanomalous-cft-vacuum-reconstruction.md) where the analytic and Riemannian functorial frameworks are identified. No whole-domain equivalence to the formal local problem [#79](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/79-local-field-vacuum-sewing-reconstruction.md) is assumed. An external reviewer can now check the written graph construction, parity signs, explicit norm estimate and compactness argument. This review found no outstanding internal lemma in that route. General rigid-firm applicability and prior-art matching remain separate questions; neither is being substituted for verification of the local proof.
