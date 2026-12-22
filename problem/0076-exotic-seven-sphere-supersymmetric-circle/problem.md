# 76. Supersymmetry-preserving locally free circles on exotic SE seven-spheres

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-76) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Full formulation and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-circle-2026-10-13.md) · [Admission record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/exotic-seven-sphere-phase-ring-circle-audit-2026-10-13.md)

Stable problem ID: 76. Formulated, audited and admitted 2026-10-13. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

Current significance assessed 2026-10-13. This asks for geometric compatibility sufficient for smooth supersymmetric cyclic quotients of an exotic covering sphere. It is not a claim about a CS–matter dual.

## Specified question

Use the complete definitions in [formulation section 1](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-circle-2026-10-13.md#1-specified-determination-problem). Does there exist a tuple \((Y,\mathcal S,\Pi,\rho,\widehat\rho)\) satisfying:

1. \(Y\) is a closed connected oriented smooth homotopy seven-sphere with \(\mu(Y)\ne0\in\frac1{28}\mathbb Z/\mathbb Z\). Use the SE-compatible orientation, and the complex-boundary orientation for a cone presentation; on a parallelizable filling \(W\), \(\mu=-\sigma(W)/224\pmod1\).
2. \(\mathcal S=(g,\eta,\xi,\Phi)\) is a smooth Sasaki–Einstein structure with \(\operatorname{Ric}(g)=6g\). All regular, quasi-regular and irregular structures are allowed; no BP or hypersurface restriction is imposed.
3. On the unique spin structure, \(\Pi\) is the real two-plane spanned by a chosen orthonormal pair of same-sign real Killing spinors, with Killing constant of magnitude \(1/2\), whose bilinears determine \(\mathcal S\). Either sign with the corresponding Freund–Rubin flux convention is allowed; supersymmetry enhancement is not excluded.
4. \(\rho:S^1=\mathbb R/(2\pi\mathbb Z)\to\operatorname{Isom}^{+}(Y,g)\) is a smooth injective homomorphism and every stabilizer is finite. Thus the action is effective and locally free.
5. \(\widehat\rho\) is a genuine \(S^1\) action on the spin principal bundle, covering \(d\rho\), commuting with the right \(\operatorname{Spin}(7)\) action, and fixing \(\Pi\) pointwise.

Determine whether the independently defined class of these tuples is nonempty:
\[
\boxed{\mathscr E_{\mathrm{lf},2}\ne\varnothing.}
\]

The global lift is essential: a Lie-algebra action or lift only of the double cover is insufficient. Setwise preservation of the spinor plane is insufficient. The existence question is invariant under oriented spin isometries intertwining all the supplied data.

One complete witness resolves it affirmatively. A negative resolution excludes the entire class, including SE structures beyond known BP constructions. No classification of all SE metrics is requested or admitted.

**Precision A.** The topology, orientation, normalization, preserved spinors, circle period, effectiveness, local freeness, global lift and completion criterion are fixed. No boundary CFT or quantization choice enters this geometric truth value.

**Scope: candidate formalization / geometric feasibility subproblem.** This is a subproblem of the broader unnumbered circle-quotient research direction. It is an independent main-table target, not a registered child of #73, #74 or #75.

## Direct implication and its limits

Compactness gives finitely many orbit types. If \(M\) is a common multiple of the finite stabilizer orders, then for every \(k\) coprime to \(M\), the subgroup \(\mathbb Z_k\subset S^1\) acts freely. The genuine spin lift descends with the invariant spinors. Hence a positive answer gives smooth SE quotients \(Y/\mathbb Z_k\) retaining the chosen supersymmetry for arbitrarily large suitable \(k\).

It does not give a CS-level dictionary, a weakly coupled gauge or matter theory, quantum flux/rank matching, or a CFT detector of \(\mu\). A negative answer leaves fixed-locus reductions, orbifold/D6 constructions, isolated finite-group quotients and non-circle approaches available.

## Baseline and completed audits

The round standard \(S^7\) with weights \((1,1,-1,-1)\) supplies a free circle in \(SU(4)\) preserving the canonical pair of cone spinors. It is excluded because \(\mu=0\). The Reeb circle, by contrast, rotates the SE spinors rather than fixing them pointwise; [Bobev–Bomans, section 2](https://arxiv.org/abs/2112.10532) also discusses the finite-quotient restrictions.

The audit derives a **restricted no-go for natural polarized BP structures** from [BGK, Proposition 37](https://arxiv.org/html/math/0309408v2) and [Boyer–van Coevering, section 5](https://arxiv.org/abs/1608.06184). The sphere graph allows at most three quadratic variables. The continuous compact Sasaki symmetries have Lie algebra \(\mathbb R\xi\oplus\mathfrak{so}(q)\), with \(q\) the number of quadratic variables (only the Reeb part for \(q\le1\)). Fixing the spinors excludes the Reeb component. Every remaining circle rotates one quadratic plane and fixes nonzero points of the cone, hence of its link. The [full proof and scope](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-circle-2026-10-13.md#33-restricted-no-go-for-the-natural-bp-structures) retain the compact-group conjugation argument. This is an inference from existing results, not a located theorem under the present title. It does not exclude other SE structures on the same smooth sphere.

[Liu–Sano–Tasin](https://arxiv.org/abs/2203.08468) nevertheless provides nearby exotic SE controls with flavor circles having fixed loci: \(L(2,2,3,4,5)\), \(\mu=13/14\), and \(L(2,2,9,11,13)\), \(\mu=1/7\). Both pass the exact natural-Reeb SE criterion and sphere test; two arithmetic procedures agree on their signatures. Thus “no supersymmetry-preserving circle at all” would be too strong. Local freeness is the remaining condition here.

Known smooth free circle actions on exotic spheres, reviewed in [Xu, Remark 4](https://arxiv.org/html/2409.04938v2), do not establish SE or Killing-spinor compatibility. Averaging a metric does not preserve the Einstein equation.

**Well-posedness verdict: PASS for the specified candidate formulation.** The [audit table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-circle-2026-10-13.md#5-well-posedness-audit) checks every geometric and global choice.

**Open-status verdict: Status uncertain.** The [source audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/exotic-seven-sphere-circle-2026-10-13.md#4-open-status-audit) located neither a resolution of the unrestricted conjunction nor a source identifying that exact question as a recognized open conjecture. Existing SE metrics, smooth actions and finite supersymmetric quotients address different combinations of conditions. This is a completed audit with an uncertain result, not an unaudited A entry.

## Current significance

**Pure theoretical physics: Tier 3, upper.** An affirmative result supplies a geometric construction route to arbitrarily large smooth supersymmetric cyclic quotients with an exotic covering space. Its actual conclusion remains upstream of explicit field theory, weak coupling and smooth-type detection.

**Mathematics: Tier 3, upper.** Establishes compatibility of SE geometry, exotic smooth type and a specified globally lifted circle action beyond separate existence results and the natural BP obstruction. One witness does not classify SE moduli or group actions.

**Plausible range and confidence.** Affirmative physics: Tier 3 lower–Tier 2 lower, medium confidence. Affirmative mathematics: Tier 3 upper–Tier 2 lower, medium confidence. No † or ‡ applies; the mathematical inputs are existing baseline results.

**Negative answer.** Primary physics and mathematics assessments remain Tier 3 upper, with respective ranges Tier 3 lower–Tier 2 lower and Tier 3 upper–Tier 2 lower, medium confidence. A universal obstruction would close this exact geometric route across all SE exotic seven-spheres. Credit for a new rigidity mechanism or classification requires that further result actually be proved.

**Cross-field contribution.** Tests compatibility of differential topology and special geometry with the global spinorial condition for supersymmetric reduction.

## Relation to other targets and next step

This does not require either index proposition [#73](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/73-exotic-seven-sphere-corrected-index-detection.md) or [#74](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/74-exotic-seven-sphere-kk-index-matching.md), and its answer does not settle them. Nor is it a prerequisite for [#75](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/75-exotic-cone-quantum-chiral-ring.md), whose possible constructions may use circles with fixed loci.

The next useful search must go beyond the natural polarized BP models or establish a general obstruction there is reason to expect extends beyond them. Any proposed example needs all three checks: homotopy-sphere smooth type, compatible SE geometry, and a globally lifted locally free action fixing the chosen spinors.
