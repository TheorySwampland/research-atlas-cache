# 74. Complete KK index matching with specified supersymmetric boundaries

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-74) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Admission and assessment](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/exotic-seven-sphere-atlas-admission-2026-10-12.md) · [Preserved audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/exotic-seven-sphere-kk-index-audit-2026-10-12.md)

Stable problem ID: 74. Formulated, audited and admitted 2026-10-12. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

Current significance assessed 2026-10-12. This is a selected classical boundary-value problem around an existing cohomological index prescription, not a new generic AdS/CFT correspondence claim.

## Specified question

Use all definitions in the [boundary-specified KK contract](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-kk-index-2026-10-12.md), including its background, boundary-domain, gauge-quotient, index and corrected-character conventions. The following statement imports those definitions without weakening their requirements.

For each tuple \(\mathbf a\) in the fixed BGKT class \(\mathcal B\), let \(\mathcal G_{\mathbf a}\) be all normalized compatible quasi-regular SE metrics from contract section 1. Let \(\mathfrak C_{\mathrm{high}}(\mathbf a,g)\) be the explicitly constrained supersymmetric boundary-domain class of section 2. Let \(\mathcal I^{\mathrm{KK}}_{\mathbf a,g,B}\) be the full gauge-quotiented one-particle index of section 3, and \(J^{\mathrm{high}}_{\mathbf a}\) the independently defined stack/Jacobian character of section 4.

Determine whether
\[
\boxed{
\begin{gathered}
\forall\mathbf a\in\mathcal B\ \forall g\in\mathcal G_{\mathbf a}:\qquad
\mathfrak C_{\mathrm{high}}(\mathbf a,g)\ne\varnothing,\\
\forall B\in\mathfrak C_{\mathrm{high}}(\mathbf a,g):\qquad
\mathcal I^{\mathrm{KK}}_{\mathbf a,g,B}\text{ is coefficientwise finite},\qquad
(1-t^2)\mathcal I^{\mathrm{KK}}_{\mathbf a,g,B}(t)=J^{\mathrm{high}}_{\mathbf a}(t).
\end{gathered}}
\]
All equalities use the fixed physical R grading and every coefficient.

The essential boundary choices retained by this proposition are:

- Global AdS4 on its universal cover, fixed supersymmetric Freund–Rubin flux sector, specified \(\mathcal N=2\) algebra and \(R(\Omega_X)=2\); all linearized two-derivative eleven-dimensional supergravity fields are included.
- Closed maximal zero-flux domains of the specified renormalized symplectic form, positive-energy unitary evolution and full \(\mathrm{OSp}(2|4)\) invariance. No added boundary fields, boundary kinetic terms, branes or singleton sectors.
- Fixed metric and gravitino sources, electric Dirichlet massless vectors, and standard highest-spin branches with supersymmetric completion.
- Standard hypermultiplet fermion quantization, \(\Delta_\psi=3/2+|M_\psi\ell|\), with scalar energies \(1+|M_\psi\ell|\) and \(2+|M_\psi\ell|\). Scalar partners use the correlated standard/alternate branches; BF logarithms and singleton endpoints follow the contract.
- Every admissible zero-mass polarization remains in the quantified class. Gauge-null, zero-boundary-charge transformations are quotiented; nonzero asymptotic charges remain global symmetries. The index omits the identity, retains physical massless modes and includes BPS derivatives.

Existence is a conclusion, not an assumption. An affirmative resolution must establish nonempty admissible domains and the complete physical character identity, including independence of the remaining admissible polarizations. The physical Hilbert space is defined from the actual linearized equations, not from a list of cohomology groups selected to force agreement.

A negative resolution may exhibit a tuple and compatible metric with no admissible domain, an admissible domain with nonfinite coefficients, or one with a mismatching coefficient. It must identify which clause fails. Finite agreement is not an affirmative proof, and absence of admissible domains cannot make the proposition vacuously true.

**Precision A.** Objects, quantifiers, approximation, boundary selections, residual-choice class, gauge equivalence and trace are fixed independently of the proposed answer. The remaining analytic existence and completeness obligations are precisely part of the conclusion. No classification of all boundary domains or explicit formula for every SE metric is needed to state the question.

**Scope: candidate formalization / subproblem; selected classical boundary quantization.** The target supplies a complete KK realization of one selected character in one SE compactification family. It does not identify a unique M2-brane dual, construct an interacting CFT, prove a finite-\(N\) dictionary, or assert full spectral equivalence beyond the stated index and its realization requirements.

## Existing baseline and audits

[Eager–Schmude](https://doi.org/10.1007/JHEP12(2015)062) presents a general SE7 cohomological index computation as an existing result. Its formula is not counted again as a new contribution of this entry. [Schmude](https://arxiv.org/abs/1308.1027) supplies primitive-form Laplacian bounds; their old conjectural wording is not current open-status evidence. The remaining question concerns application and complete realization for the selected boundary convention and corrected BGKT character.

[Amsel–Marolf](https://arxiv.org/abs/0808.2184) and [Ishibashi–Wald](https://arxiv.org/abs/hep-th/0402184) provide relevant analytic boundary frameworks. [Klebanov–Klose–Murugan, Appendix B](https://arxiv.org/abs/0809.3773) demonstrates distinct supersymmetric hyperprimary assignments for the same bulk masses. These inputs explain why normalizability alone does not select the present index; they do not automatically establish the entire quantified statement.

The [October 12 audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/exotic-seven-sphere-kk-index-audit-2026-10-12.md) refutes the earlier uncorrected equality \((1-t^2)\mathcal I^{\mathrm{KK}}=J\): a certified BP example has a term \(t^{22/1759}\), forbidden by unitarity. It then independently defines and checks the finite correction selecting the higher hyperprimary branch. In the same example 124 Jacobian classes change branch and the exhibited low-charge obstruction disappears. This is an algebraic and branch-consistency check, not a complete physical-spectrum theorem.

The selected quantization also changes the smooth quadric control from its usual lower-hyperprimary choice. It must not be called the canonical M2-brane SCFT quantization by default. The universal short-graviton/Hilbert reconstruction remains separate and is not refuted by the old-character obstruction.

**Well-posedness verdict: PASS for the specified candidate formulation.** The [audit table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/exotic-seven-sphere-kk-index-audit-2026-10-12.md#3-well-posedness-audit) records the noncircular boundary prescription, fixed flux and symplectic conventions, endpoint handling, physical quotient, independent character and nonvacuous completion criteria. Statement precision does not establish physical existence.

**Open-status verdict: Status uncertain.** The [source audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/exotic-seven-sphere-kk-index-audit-2026-10-12.md#4-open-status-and-prior-result-audit) found no proof or counterexample for this exact boundary-existence and corrected-matching conjunction, but also no primary source recognizing it as an established open conjecture. Generic cohomological index matching is existing literature; derivational qualifications alone do not justify relabelling it newly open. This admission preserves Uncertain rather than promoting it to Supported open.

## Current significance

**Pure theoretical physics: Tier 3, upper.** An affirmative result would validate a definite supersymmetric boundary prescription and its complete classical one-particle index throughout the selected compactification family. It controls precisely which modes and boundary choices realize the corrected character, beyond a formal geometric calculation. This is a focused compactification result against the existing general index-computation baseline. It does not itself show that the character detects smooth type, which is [#73](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/73-exotic-seven-sphere-corrected-index-detection.md), or construct the canonical boundary SCFT.

**Mathematics: Tier 3, upper.** Establishes nonempty analytic boundary domains and an exact identity between a gauge-quotiented supergravity character and an independently defined stack/Jacobian expression, uniformly in the stated family and residual polarizations. These are genuine existence and completeness requirements, but their additional content is a selected classical realization around a known cohomological prescription. The grade does not pre-credit a general new spectral theorem, a new reusable proof method or an interacting QFT construction.

**Plausible range and confidence.** Affirmative physics: Tier 3 upper–Tier 2 lower, medium confidence. Affirmative mathematics: Tier 3 upper–Tier 2 lower, medium confidence. The upper ends reflect the value assigned to control of boundary-domain existence and complete analytic realization; the present primary assessments credit the specified scope without assuming broader methods or consequences. No † or ‡ applies: the statement is fixed and uses no atlas-designated announced-proof baseline.

**Negative answers are clause-specific.** A failure of the chosen boundary class, coefficientwise finiteness or character identity requires a different interpretation. A confined obstruction is a Tier 3 result; a demonstrated general physical or spectral mechanism could justify reassessment. No literal negation receives automatic Tier 2 credit, and none by itself refutes AdS/CFT or excludes every admissible quantization of the background. No single higher negative rating is assigned before its failed clause and scope are known.

**Cross-field contribution.** Connects a precise supersymmetric AdS boundary problem and its physical gauge quotient to graded cohomological data of weighted hypersurface stacks.

## Relation to the detector and next determination

An affirmative answer here identifies the corrected character with the selected KK index; it does not assert injectivity modulo \(\mu\). An affirmative #73 adds that information-retention result. Their conjunction gives the intended classical index detector, while the unrestricted finite-\(N\) SCFT extension remains B and is not admitted as a third target.

The next concrete check is to realize the corrected primitive-form modes and selected boundaries directly through the linearized equations and supersymmetry transformations on a certified BP background, while checking whether existing completeness results already cover this contract. The full audit and the old bridge's refutation remain linked above.
