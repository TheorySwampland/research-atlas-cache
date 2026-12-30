# 101. Massive-bulk AdS4 boundary F inequality

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-101)

Stable problem ID: 101. Admitted 2026-10-23.

Research and assessment date: **2026-10-23**, Asia/Shanghai. Formulated 2026-10-22; admission audit and endpoint-normalization clarification 2026-10-23.

**Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

See the [second admission audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/broad-expansion-second-admission-audit-2026-10-23.md), [initial precise formulation and counterterm audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/ads4-boundary-f-refinement-2026-10-22.md), and [evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md).

## Fixed proposition

For a fixed bulk QFT on AdS4, does every admissible relevant boundary flow satisfy

\[
 F(B_{\rm UV})-F(B_{\rm IR})\geq0
\]

for the relative partition-function finite part defined below? This is a **conditional version and candidate formalization** of the massive-bulk boundary F conjecture. The renormalizability and endpoint covariance hypotheses below are part of the class; their validity for every conceivable massive AdS theory is not asserted.

### Admissible theories and flows

Quantify over every datum \((L,\mathcal T,\gamma,B_{\rm UV},B_{\rm IR})\) satisfying all of the following.

1. \(L>0\), and \(\mathcal T\) is a fixed ultraviolet-complete unitary local bulk QFT on the universal cover of Lorentzian AdS4, with a reflection-positive Euclidean continuation to \(H^4_L\). Fix all bulk masses, couplings, curvature couplings and improvements, background contact terms, global sectors and spin data. Keep them and \(L\) fixed throughout. There is no dynamical gravity or simultaneous bulk RG deformation. Stability is required on AdS; no flat-space limit or flat-space vacuum is assumed.

2. \(\gamma\) is a local boundary RG trajectory generated at its ultraviolet fixed point by a finite sum of Hermitian scalar perturbations

   \[
   \delta S=\sum_a\lambda_a\int d^3x\,\widehat{\mathcal O}_a(x),
   \qquad\Delta_a<3.
   \]

   Include all induced boundary couplings. Additional local three-dimensional fields may participate if they belong to the specified ultraviolet bulk–boundary system. The joint system is local; the effective boundary theory need not be an autonomous local three-dimensional QFT with its own conserved stress tensor. Marginally relevant initial perturbations are outside this version.

3. The trajectory has fixed-point limits \(B_{\rm UV},B_{\rm IR}\). Both preserve the connected AdS isometry group, have a unique invariant vacuum and a discrete boundary radial spectrum with finite multiplicities, and admit finite nonzero renormalized sphere partition functions. Exclude unfixed vacuum mixtures, continuous vacuum degeneracy and spontaneously broken conformal symmetry. Physical exactly marginal boundary couplings, if any, are fixed endpoint data.

4. Endpoint identification is identification of the renormalized theories, including the vacuum and source functionals on the round \(S^3\) and its smooth conformal representatives, not merely convergence of normalized separated-point correlators. The identity, measure, empty-bordism and sewing conventions are inherited from the same ultraviolet theory and trajectory. Global-sector and sewing data, wherever defined by this fixed joint theory, are inherited as well; they are not reconstructed from local correlators alone. All emergent or surviving topological factors are retained. Independent positive rescaling of an endpoint partition function, or appending/removing a topological theory, is forbidden. Ordinary coupling-dependent local vacuum and curvature subtractions may be made along the nonconformal flow before taking an endpoint limit. The residual freedom at the endpoints is restricted by the next paragraph. These conditions do not normalize a hemisphere state to unit norm.

5. The relative endpoint generating functional exists with the local renormalization contract below. At zero operator and background-gauge sources its real part is invariant under every smooth boundary Weyl change \(\widehat h\mapsto e^{2\sigma}\widehat h\), holding bulk masses, couplings and \(L\) fixed and Weyl inert. This is a condition on arbitrary smooth conformal representatives, stronger than invariance under constant rescalings alone. The only boundary geometries required here are these representatives of \(S^3\), with their fixed hyperbolic bulk realization; existence on arbitrary boundary topologies is not assumed.

### Observable, counterterms and limits

Use the round conformal boundary and the geodesic defining function

\[
 ds^2=\frac{L^2}{z^2}\left[dz^2+\left(1-\frac{z^2}{4}\right)^2d\Omega_3^2\right],
 \qquad 0<z\leq2.
\]

Regulate at \(z=\epsilon\), and use one common local covariant ultraviolet regulator of proper length \(a\). Remove \(a\) at fixed \(\epsilon\) before removing \(\epsilon\). Define

\[
 \Delta F(\mathcal T;B_{\rm UV},B_{\rm IR})
 :=\operatorname{FP}_{\epsilon\downarrow0}
 \operatorname{Ren}_{a\downarrow0}
 \left[-\log\left|\frac{Z_{B_{\rm UV}}(a,\epsilon)}
 {Z_{B_{\rm IR}}(a,\epsilon)}\right|\right].
\]

Both renormalizations use local covariant counterterms. At fixed endpoints, allowed scheme differences are integrals of polynomials in background sources, curvature, regulator-surface extrinsic curvature and finitely many covariant derivatives, with coefficients smooth in the fixed dimensionless parameters. They must preserve the endpoint Ward identities and the unitary Euclidean reality condition. Exclude nonlocal terms, nonpolynomial curvature expressions such as \(\mathcal R^{3/2}\), and explicit defining-function powers without a covariant source-counterterm interpretation. Terms involving dynamical boundary operators that change the boundary condition are physical changes, not scheme choices. Finite-part existence is a hypothesis; no sign is assumed.

This class fixes the real relative constant:

- Fixed bulk counterterms, including a fixed Euler term and its prescribed boundary completion, cancel between the two endpoints.
- Finite boundary identity terms such as \(L^{-3}\int\sqrt{\widehat h}\) or \(L^{-1}\int\sqrt{\widehat h}\,\mathcal R\) violate the stated boundary Weyl identity. Replacing coefficients by functions of the fixed bulk masses does not make them admissible.
- Pure metric Weyl-invariant polynomial counterterms do not shift the real sphere constant in three dimensions. Gravitational Chern–Simons shifts only the phase under the unitary Euclidean reality convention, so it drops out of the modulus. The relevant geometric classification is [Gerchkovitz–Gomis–Komargodski, Section 1](https://arxiv.org/pdf/1405.7271); applying it here also uses the explicit Weyl-inert bulk-scale condition.
- On the specified exact-hyperbolic geodesic cutoffs, geometric polynomial invariants have even defining-function expansions. With the volume factor they give powers \(z^{-3+2n}\), not a finite constant. The conformal boundary carries no independently variable physical extrinsic-curvature source.

A topological boundary sector can have a unique \(S^2\) vacuum and a nontrivial real sphere free energy. Its contribution is included and is not a counterterm ambiguity.

**Conjecture.** For every admissible datum,

\[
 \boxed{\Delta F(\mathcal T;B_{\rm UV},B_{\rm IR})\geq0.}
\]

Equality is allowed. No characterization of equality, monotone off-critical sphere function, or identification with an entropic charge is part of the assertion.

## Well-posedness audit

**Precision A.** **Pass after clarification.** Objects, flow class, endpoint comparison, global-sector normalization, real-part prescription, allowable counterterms and order of limits are fixed. A proof or counterexample can be recognized without adding a choice that changes the truth value. A counterexample must be an actual admissible trajectory with a negative relative finite part; an independent rescaling of one partition function does not qualify.

The added endpoint-functional comparison closes a real loophole in using only separated-point correlators: such correlators do not determine an overall partition-function normalization or a decoupled topological sector. This comparison imposes no ordering between the two endpoint values. Ordinary local off-critical subtractions remain available, so it does not inadvertently require a massive trajectory's unrenormalized sphere functional to converge.

The class is nonempty and contains nonconformal bulk examples. A free scalar with \(\nu=\sqrt{9/4+m_{\rm eff}^2L^2}=3/4\) has \(m_{\rm eff}^2L^2=-27/16>-9/4\), and the alternate/standard dimensions are \(\Delta_-=3/4\), \(\Delta_+=9/4\). Its positive double-trace deformation has dimension \(2\Delta_-=3/2<3\) and gives the familiar alternate-to-standard flow. Fix the curvature coupling and improvement as physical data. This is a checked example, not the proposed general theorem; the class also permits interacting boundary fields coupled to nonconformal bulk dynamics.

The proposition assumes existence of the endpoint observable in the stated class. It neither constructs all admissible QFTs nor proves that all massive boundary conditions satisfy its assumptions. Vacuum-degenerate endpoints, marginally relevant starting perturbations and simultaneous bulk flow are excluded, as in the initial refinement.

## Open-status audit

**Supported open, checked 2026-10-23.** [Bason et al., 2512.18392v1, equations 1–3 and Sections II–IV](https://arxiv.org/html/2512.18392v1) proposes the massive-bulk boundary free-energy ordering. For AdS4 its relative prescription has the sign used above. It proves AdS2 and checks examples rather than establishing the general AdS4 statement. The primary arXiv record still lists v1 as the latest version. The present restricted class contains its nonconformal examples and fixes additional comparison assumptions; it is not claimed equivalent to every possible interpretation of the broader proposal.

The baseline includes **generic-AdS entropic irreversibility**. [Casini–Salazar Landea–Torroba, 2303.16935v2, Section 7](https://arxiv.org/html/2303.16935v2) goes beyond conformal-ambient defect flows and discusses universal relative-entropy terms for generic QFTs in AdS with boundary-condition flows. Its entropic endpoint charge must not be silently identified with the real partition-function finite part above. That general comparison, including any stress-tensor one-point and improvement terms, is not established by the cited section. The conjecture does not assume it.

The [2026 AdS irreversibility paper, 2603.10117v1](https://arxiv.org/html/2603.10117v1), concerns bulk deformations and spherical regions within AdS. Section 4.3, footnote 7 distinguishes its setup from fixed-bulk boundary flows; its arXiv record remains at v1. The [sphere-interpolant counterexample, 2603.09799v1](https://arxiv.org/html/2603.09799v1), concerns failure of monotonicity along an entire trajectory and preserves the usual endpoint F inequality. Neither establishes nor refutes this proposition.

The current search checked the source identifier and exact title, massive-AdS boundary monotonicity, the source's forthcoming-work authors, and the nearest 2026 irreversibility results. No proof or counterexample for the stated class was located. This is a supported literature assessment, not a proof of absence of an unpublished resolution.

## Current significance

**Pure theoretical physics: Tier 2, lower.** Range: Tier 2 lower–upper; medium confidence. A complete affirmative result makes a specified partition-function quantity a universal ordering constraint on boundary conditions of admissible nonconformal bulk theories. The result would supply useful information beyond the entropic ordering already in the baseline, while leaving the equality between the two observables a possible route rather than an assumption. It does not earn credit as the first theorem of generic-AdS irreversibility or as a theorem for simultaneous bulk and boundary evolution. The earlier Tier 2 upper screening estimate was reduced in the linked refinement for this reason.

**Mathematics: Tier 2, lower.** Range: Tier 3 upper–Tier 2 upper; medium confidence. The target is a nonperturbative inequality for renormalized bulk–boundary partition functions across a specified curved-background class. It extends beyond explicit determinant inequalities, but does not construct arbitrary QFTs or every endpoint renormalization. Its potential relation to quantum-information inequalities is a research route, not a credited theorem already implied by the statement.

A genuine counterexample would distinguish partition-function ordering from the known entropic ordering. Its significance would depend on the example and mechanism and should be assessed separately from the affirmative rating.

## Relation to existing atlas targets

The six-dimensional bulk a-theorem [#12](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/12-six-dimensional-a-theorem.md) changes a bulk theory and asks about a different anomaly charge. This problem instead fixes a four-dimensional bulk theory on AdS and changes its asymptotic boundary dynamics. Its endpoint partition-function statement also differs from the sandwiched-Renyi QNEC question [#67](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/67-noninteger-renyi-qnec.md). No new numbered subproblem is needed for the entropic comparison at admission: it is a potential proof route for this same target.
