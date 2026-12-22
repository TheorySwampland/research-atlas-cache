# 73. Smooth type detection by the corrected BGKT index character

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-73) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Admission and assessment](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/exotic-seven-sphere-atlas-admission-2026-10-12.md) · [Preserved audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/exotic-seven-sphere-kk-index-audit-2026-10-12.md)

Stable problem ID: 73. Formulated, audited and admitted 2026-10-12. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

Current significance assessed 2026-10-12. This entry concerns the corrected character \(J^{\mathrm{high}}\), not the earlier \(J\) whose physical bridge was refuted.

## Specified question

Use the exact BGKT arithmetic class \(\mathcal B\) in the [reconstruction benchmark, section 1](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-reconstruction-2026-10-12.md#1-geometric-domain): sorted five-tuples satisfying the stated Sasaki–Einstein sufficient inequalities and homotopy-sphere graph criterion. For each tuple fix the Fermat cone \(X_{\mathbf a}=\{\sum_i z_i^{a_i}=0\}\), the natural complex-boundary orientation of its link \(Y_{\mathbf a}\), and
\[
d=\operatorname{lcm}(a_i),\quad w_i=d/a_i,\quad I=\sum_iw_i-d>0,
\quad Z_{\mathbf a}=[(X_{\mathbf a}\setminus\{0\})/\mathbb C^*],
\quad L_Z=\mathcal O_Z(1).
\]
The action has weights \(w_i\). Use ordinary coherent cohomology on this smooth proper stack, retaining its stabilizers. Set \(R(\Omega_X)=2\), so a twist \(m\) has charge \(r_m=2m/I\).

Define
\[
E^p_{\mathbf a}(t)=\sum_{m>0}\chi(Z_{\mathbf a},\Omega_{Z_{\mathbf a}}^p\otimes L_Z^m)t^{r_m},
\qquad
J_{\mathbf a}=E^0_{\mathbf a}-E^2_{\mathbf a}+t^2(E^1_{\mathbf a}-E^3_{\mathbf a}),
\]
\[
h_m=\dim\left(\mathbb C[z_1,\ldots,z_5]/(z_1^{a_1-1},\ldots,z_5^{a_5-1})\right)_{d-I+m},
\qquad
J^{\mathrm{high}}_{\mathbf a}(t)=J_{\mathbf a}(t)+
\sum_{0<m<I/2}h_m\bigl(t^{2-r_m}-t^{r_m}\bigr).
\]
The first formula is a strict-positive-twist Euler datum; the second is the specified finite Jacobian correction. These are independent algebraic definitions, not definitions by a presumed physical trace. Their derivation and neutral-mode conventions are in the [shared formulation, section 4](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-kk-index-2026-10-12.md#4-an-independently-defined-corrected-character).

Determine whether
\[
\boxed{\quad
\forall\mathbf a,\mathbf b\in\mathcal B:\qquad
J^{\mathrm{high}}_{\mathbf a}(t)=J^{\mathrm{high}}_{\mathbf b}(t)
\ \Longrightarrow\
\mu(Y_{\mathbf a})=\mu(Y_{\mathbf b})\quad}
\]
with \(\mu(Y)=-\sigma(W)/224\pmod1\) for the naturally oriented Milnor fiber. Equality of \(\mu\) classifies the oriented smooth types in this homotopy-sphere domain. Standard and exotic types are both included.

Character equality means all-orders equality in the fixed physical R grading, using a common rational exponent lattice; independent fugacity rescalings are forbidden. A proof may use exact rational-function identities and a certified complete enumeration. A counterexample must give two admissible tuples, distinct exact \(\mu\)-values and an all-orders equality certificate. A finite equal prefix is insufficient; one unequal coefficient disproves equality for that pair.

**Precision A.** The domain, polynomial, stack, grading, correction, orientation, target invariant, quantifiers and equality notion are fixed. A proof or counterexample does not require choosing an SCFT or an AdS boundary domain. The existence of a physical realization is assessed separately in [#74](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/74-exotic-seven-sphere-kk-index-matching.md).

**Scope: candidate formalization / subproblem; corrected-character detection.** The broader goal is detection of compactification smooth structure from AdS4/CFT3 data. This entry fixes one compressed geometric character in one arithmetic family. It does not ask for reconstruction of the cone, the SE metric, an interacting SCFT or every SE seven-sphere.

## Existing baseline and audits

[BGKT](https://arxiv.org/abs/math/0311293) supplies the selected SE construction and smooth-type computation, reporting 8,610 SE metric deformation classes across all 28 oriented smooth types. The atlas has not independently reproduced that enumeration. The [Hilbert/short-graviton benchmark](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-reconstruction-2026-10-12.md) already reconstructs the Brieskorn–Pham exponents and hence \(\mu\) from finer data. Neither fact proves that this compressed corrected character retains \(\mu\).

The [boundary audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/exotic-seven-sphere-kk-index-audit-2026-10-12.md) establishes an obstruction to the earlier bridge: \(\mathbf a=(2,3,7,43,47)\) gives \([t^{22/1759}]J=1\), below the non-vacuum unitary bound. This refutes the old physical identification, not the present corrected detection implication. The audit checks the finite correction and its branch interpretation; it does not perform a complete collision search. Agreement or disagreement of the equality fibers of \(J\) and \(J^{\mathrm{high}}\) has not been proved.

**Well-posedness verdict: PASS for the specified candidate formulation.** The October 12 audit fixes the required geometric conventions, includes negative-twist hypermultiplets through duality, excludes an extra CPT copy and retains the appropriate universal sector. Those checks concern the statement and the algebraic character; they do not assert complete physical matching.

**Open-status verdict: Status uncertain.** The bounded searches and source-scope comparisons in the [initial audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/exotic-seven-sphere-index-audit-2026-10-12.md) and [corrected audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/exotic-seven-sphere-kk-index-audit-2026-10-12.md#4-open-status-and-prior-result-audit) locate no proof or counterexample for this corrected implication and no source identifying it as a recognized open conjecture. It may reduce to an exact finite computation or a direct algebraic theorem. Admission records an unresolved candidate; it does not upgrade the finding to Supported open.

## Current significance

**Pure theoretical physics: Tier 3, upper.** An affirmative result shows that one compressed character preserves the oriented smooth-type information throughout the selected compactification family, beyond the known reconstruction from the finer Hilbert/short-graviton data. Its physical-index interpretation requires #74, while an interpretation in a specified M2-brane SCFT requires further input. The entry receives credit for a focused information-retention result, not for establishing those correspondences or reconstructing full SCFT data.

**Mathematics: Tier 3, upper.** The result relates an explicit stack/Jacobian character to the Eells–Kuiper classification invariant on the stated finite family. It would certify constancy of \(\mu\) on every character fiber, including all represented smooth types. It does not supply a new classification of homotopy spheres or an invariant with demonstrated detection power on arbitrary singularities or SE spaces. Unknown proof methods receive no advance credit.

**Plausible range and confidence.** Affirmative physics: Tier 3 lower–Tier 3 upper, medium confidence. Affirmative mathematics: Tier 3 upper–Tier 2 lower, medium confidence. The mathematical upper end reflects the value one assigns to a uniform character-to-smooth-invariant theorem within this family; it does not assume a broader theorem. The precision is fixed, so no † applies. No announced proof is adopted as a conditional baseline, so no ‡ applies.

**Negative answer.** A certified cross-\(\mu\) collision would show that this character loses smooth-type information; physics and mathematics would each have a focused Tier 3 upper assessment, with ranges Tier 3 lower–Tier 3 upper and medium confidence. If #74 holds, the same pair has equal indices for the selected classical quantization. This does not imply that all boundary observables, all quantizations or a complete SCFT fail to distinguish the geometries.

**Cross-field contribution.** Tests exactly how much a cohomological character, motivated by supersymmetric compactification, retains of an oriented differential-topological invariant.

## Relation to the second target

A positive answer here plus #74 makes the complete one-particle KK index a detector of \(\mu\) in the specified domain and quantization. Neither target alone establishes that joint conclusion, and their ratings do not each count the whole two-stage program. They are separate main-table questions; neither definition includes the other's conclusion, and no parent/subproblem placement is assigned.

The superseded \(J\)-based geometric detector remains in its [historical formulation](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-index-2026-10-12.md). It is not assigned another ID. The next determination is a certified exact comparison of \(J^{\mathrm{high}}\) fibers, with primary-source novelty checks kept separate from arithmetic validation.
