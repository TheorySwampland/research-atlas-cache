# 97. Smooth stationary Kerr uniqueness without a small-spin hypothesis

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-97)

Stable problem ID: 97. Admitted 2026-10-23.

[Admission and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/broad-expansion-second-admission-audit-2026-10-23.md) · [Initial screening](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-broad-expansion-screening-2026-10-22.md) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md)

Formulated and audited 2026-10-23. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Current significance assessed 2026-10-23. Scope: a fixed conditional version of smooth stationary vacuum black-hole uniqueness, using the complete geometric hypotheses of Alexakis–Ionescu–Klainerman except their smallness requirement. It is an exterior classification statement, not a stability or collapse theorem. The current ratings use the explicitly identified conditional knowledge baseline below.

## Exact admissible class

Retain exactly [Alexakis–Ionescu–Klainerman, 1304.0487v2, Sections 1.1.1–1.1.2, equations (1.1)–(1.4)](https://arxiv.org/html/1304.0487v2), using \(G=c=1\):

Take a connected, oriented, time-oriented, paracompact smooth boundaryless Lorentzian four-manifold with \(\operatorname{Ric}(\mathbf g)=0\) and smooth stationary Killing field \(\mathbf T\). Put \(E_s=\{|x|>s\}\subset\mathbb R^3\). Parametrize an embedded spacelike partial Cauchy surface by \(\Phi_0:E_{1/2}\to\Sigma^0\), and require

\[
\Sigma_1=\Phi_0(E_1),\qquad
\mathcal S_0=\Phi_0(\{|x|=1\}),\qquad
\operatorname{tr}_{h}k|_{\Sigma_1}=0.
\]

Here \(h,k\) are the induced metric and second fundamental form.

**GR.** Extend the end chart to \(\Phi_0:\mathbb R\times E_{R_0}\to\mathbf M^{\rm end}\), with \(\mathbf T=\partial_t\) and

\[
g_{00}=-1+\frac{2M}{r}+O_6(r^{-2}),\qquad
g_{ij}=\delta_{ij}+O_6(r^{-1}),\qquad
g_{0i}=-\frac{2\epsilon_{ijk}S^jx^k}{r^3}+O_6(r^{-3}),
\]

\[
M>0,\qquad J=|S|\in[0,M^2),\qquad
\mathbf E=I^-(\mathbf M^{\rm end})\cap I^+(\mathbf M^{\rm end}).
\]

Use differentiated decay through order six. Require globally hyperbolic \(\mathbf E\),

\[
\Sigma^0\cap I^-(\mathbf M^{\rm end})
=\Sigma^0\cap I^+(\mathbf M^{\rm end})=\Sigma_1,
\]

and a nowhere-zero \(\mathbf T|_{\mathbf E}\) whose complete orbits intersect \(\Sigma_1\) transversally.

**SBS.** Near \(\mathcal S_0\), the boundaries \(\partial I^\mp(\mathbf M^{\rm end})\) are smooth transverse null hypersurfaces \(\mathcal H^\pm\), intersecting in \(\mathcal S_0\). Both have zero null expansion and are tangent to \(\mathbf T\), with

\[
\mathbf T|_{\mathcal S_0}\not\equiv0.
\]

Their intersections with \(\Sigma^0\) are exactly \(\mathcal S_0\).

## Specified conjecture

For every spacetime in this class, there is a global Lorentzian isometry from its entire open domain of outer communications \((\mathbf E,\mathbf g)\) onto the Kerr exterior with the same asymptotic mass and angular momentum. After rotating the asymptotic spatial axes, the Kerr parameters can be written

\[
a=J/M,\qquad 0\le a<M,\qquad
r>r_+=M+\sqrt{M^2-a^2}.
\]

The conclusion is surjective global isometry of exteriors. Local isometry, matching an asymptotic neighborhood, or agreement of all asymptotic multipoles is insufficient.

The sole omitted source requirement is equation (1.5),

\[
\|\mathbf g(\mathbf T,\mathbf T)\|_{L^\infty(\mathcal S_0)}<\epsilon^2
\]

for sufficiently small \(\epsilon\) depending on the source's geometric bounds. No other assumption is removed or added. In particular, the conjecture does not impose analyticity, axisymmetry, closeness to a Kerr metric, a small Mars–Simon tensor, small ADM angular momentum, or the nontrapping condition discussed below.

## Well-posedness audit

**Precision A.** The differential equation, smooth category, chosen asymptotic end, decay convention, geometric boundaries, charge range, quantifiers and equivalence relation are fixed. There is no limit or perturbation norm to choose. The remaining task is a universal classification theorem, so there is no unspecified threshold defining which data are close enough to Kerr.

Several scope checks are essential:

- The strict ADM bound \(J<M^2\) already belongs to the retained source hypotheses. Removing the horizon smallness condition does not admit extremal or superextremal charges.
- Maximality means zero mean curvature of the specified exterior slice. It does not refer to a maximal spacetime development.
- The separate source conditions \(J\ge0\) and \(\mathbf T|_{\mathcal S_0}\not\equiv0\) are both retained. No unproved equivalence between nonvanishing horizon rotation and positive ADM angular momentum is inserted as an assumption. In particular, the definition does not silently replace \(J\ge0\) by \(J>0\).
- The smooth bifurcation sphere and the prescribed exterior slice topology fix a connected-horizon version. Matter fields, disconnected horizons, and a horizon formed only in the future are outside this statement.
- The exterior itself need not be axisymmetric. Inferring a global rotational symmetry is a possible proof route, not an assumption disguised as regularity.
- Ordinary rotating subextremal Kerr spacetimes satisfy the class, so the implication is nonvacuous. A counterexample must satisfy every geometric hypothesis and fail global Kerr isometry; a local metric fragment or a solution with a conical defect does not suffice.

These choices establish a formulation pass; they do not establish the conjecture. The result would not classify arbitrary smooth black holes after dropping maximality, the bifurcate-horizon assumptions, or the prescribed topology.

## Open-status audit

**Open-status verdict: Supported open as of 2026-10-23.** The search checked smooth stationary uniqueness, global axial extension, and current rigidity claims against the exact retained class. No proof or counterexample with this scope was located. This is a statement-scope and literature audit, not a line-by-line verification of the cited PDE proofs.

The earlier baseline consists of local smooth rotational rigidity and global uniqueness with additional assumptions. [Alexakis–Ionescu–Klainerman, 0904.0982](https://arxiv.org/abs/0904.0982) treats a perturbative Kerr class controlled by its Mars–Simon tensor. The 2013 defining paper proves the conclusion under the omitted horizon smallness condition. Neither permits dropping all smallness conditions. [Chruściel, 2305.07329v1, Theorem 1.1](https://arxiv.org/abs/2305.07329) addresses the global analytic case; smooth stationarity does not supply analyticity inside an ergoregion.

The principal current comparisons are:

| Source checked | Announced scope | Why it does not settle this proposition |
| --- | --- | --- |
| [Radu, 2610.09729v1, Theorems 1.1–1.2 and Section 6](https://arxiv.org/html/2610.09729v1), 7 October 2026 | Theorem 1.1 claims global rigidity for sufficiently small ADM angular momentum at fixed geometric bounds. Theorem 1.2 claims exact Kerr matching near spatial infinity under the qualitative geometric hypotheses, without a small-spin restriction. | The first still has a smallness condition; the second has a local exterior conclusion. Section 6 explicitly distinguishes asymptotic matching from extension across an ergoregion. |
| [Radu, 2609.23872v2, Section 1.1, Theorems 1.1–1.2](https://arxiv.org/html/2609.23872v2), revised 5 October 2026 | Global Kerr rigidity under GR, SBS and **NT**. NT excludes a maximal null geodesic with zero stationary energy whose projection remains in a compact subset of the stationary-orbit quotient. | NT is additional. The target does not assume it, and this audit found no theorem deriving it from the target's geometric hypotheses. Ordinary nonzero-energy photon trapping is not what NT forbids. |
| [Han–Khuri–Weinstein–Xiong, 2608.23325v2, Section 1 and Theorem 1.1](https://arxiv.org/html/2608.23325v2), revised 9 September 2026 | Exclusion of regular multi-horizon equilibrium configurations in the stationary **axisymmetric** vacuum class. | Global axisymmetry is an input. The present target already has a connected bifurcation sphere and still requires the missing symmetry/classification step. |

Combining the first two claims does not supply the omitted NT hypothesis: a local identification near infinity says nothing by itself about zero-energy null geodesics confined to an interior ergoregion. Likewise, the local continuation counterexamples discussed in the rigidity literature are obstructions to unrestricted proof methods, not admissible counterexamples to this global black-hole statement.

This distinction is explicit in [2610.09729v1, Section 6](https://arxiv.org/html/2610.09729v1#S6): the proposed direct continuation from the timelike stationary region fails its required pseudoconvexity test at a rotating Kerr ergosurface. This rules out that shortcut, not every possible continuation argument. [Baines, 2606.14076v1](https://arxiv.org/html/2606.14076v1) also does not settle the target: its classification assumes axisymmetry and additional separability and Killing–Yano structure.

The full-subextremal dynamical stability claims [2606.28253](https://arxiv.org/abs/2606.28253) and [2609.40068](https://arxiv.org/abs/2609.40068) concern sufficiently small initial perturbations of Kerr. They do not classify every stationary exterior satisfying the present hypotheses. Stability and uniqueness must not be conflated in the admission audit.

## Conditional knowledge baseline and current significance

The marker **‡** means that the current assessments provisionally credit the two stated conclusions of **2610.09729v1, Theorems 1.1–1.2, dated 7 October 2026**, and the **2609.23872v2 nontrapping theorem, revised 5 October 2026**, as correct. Their proofs have not been independently verified here. The especially material advance is the arbitrary-spin identification with Kerr near infinity: on this baseline, the remaining proposition cannot receive credit for first determining the asymptotic stationary geometry or its multipole data. It must provide the global extension/classification beyond those claims. A correction or withdrawal of those claims would require a fresh significance assessment.

**Pure theoretical physics: Tier 2, lower ‡.** A complete affirmative resolution would exclude further smooth stationary vacuum exterior geometries in the specified connected, bifurcate, subextremal class, including possible deviations confined to regions not controlled by asymptotic matching or the known smallness assumptions. This is a substantive restriction on possible equilibrium black holes. The asymptotic Kerr information and the already claimed small-spin and nontrapping cases are credited to the baseline. The result does not establish generic formation, convergence after collapse, stability, or interior cosmic censorship.

**Mathematics: Tier 2, upper ‡.** The remaining theorem would complete a substantial global smooth Lorentzian classification beyond the known conditional continuation regimes. Local rigidity and asymptotic matching do not themselves produce a global isometry across an ergoregion. No credit is assigned in advance for a new unique-continuation method, for extending the result to extremal or multiple horizons, or for a stronger data class.

**Ranges and confidence:** physics Tier 3 upper–Tier 2 upper, medium; mathematics Tier 2 lower–Tier 1 lower, medium. These are assessments conditional on the named baseline, not averages over whether the announced proofs are valid. The primary ratings assess a complete affirmative resolution. An admissible smooth non-Kerr counterexample could have higher physical importance by demonstrating additional stationary black-hole structure; its actual rating would depend on the constructed geometry and direct consequences. No specific counterexample mechanism is assumed.

## Relation to the atlas and research entry point

The candidate is distinct from [#49](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/49-kerr-cauchy-horizon-inextendibility.md), which concerns generic dynamical interior inextendibility, [#34](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/34-ads-scalar-collapse.md), which concerns evolution with a reflecting AdS boundary, and [#35](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/35-ads-riemannian-penrose-inequality.md), which concerns a time-symmetric geometric inequality. It does not duplicate a full-range Kerr stability target.

The most useful next research step is to identify an explicit geometric consequence of GR, SBS and maximality that supplies global continuation without assuming the desired Kerr conclusion. Deriving NT would be one sufficient route if the announced nontrapping theorem is correct; it is not asserted to be necessary or the only route. A proof confined to small spin or to a neighborhood of infinity should be reported as partial progress with those boundaries retained.
