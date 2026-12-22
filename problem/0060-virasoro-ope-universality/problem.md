# 60. Rigorous large-spin Virasoro mean-field OPE-density universality

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-60) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-modular-spectra-research-2026-10-05.md)

Stable problem ID: 60. Prepared and checked 2026-10-05. **Well-posedness: Version awaiting specification. Precision: B. Open status: Open in source; formulation incomplete.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-60).

## Physical target and scope

The target is a rigorous universality theorem relating the large-spin, OPE-weighted spectrum of a two-dimensional unitary compact CFT to the prediction obtained by applying the Virasoro fusion kernel to the crossed-channel identity block. The identity block includes the entire Virasoro vacuum module, so this reference incorporates stress-tensor descendants rather than only the identity global conformal block.

**Scope: original conjecture family; analytic-bootstrap subproblem; version awaiting specification.** The intended baseline is a fixed central charge $c_L=c_R=c>1$, a unique normalizable vacuum, a discrete locally finite spectrum, and a strictly positive twist gap for nonvacuum Virasoro primaries. The conclusion concerns CFTs satisfying these assumptions; it does not construct one, certify the CFT realization of a modular spectrum, or identify a gravitational path integral. A joint large-$c$ and large-spin limit would require a separate statement with additional uniformity.

## Objects and proposed comparison

Let $\mathcal O$ be a Hermitian scalar Virasoro primary with $h_{\mathcal O}=\bar h_{\mathcal O}>0$, normalized by

$$
\langle\mathcal O(z,\bar z)\mathcal O(0)\rangle=|z|^{-4h_{\mathcal O}}.
$$

For each exchanged primary level $\alpha$ choose an orthonormal basis in its multiplicity space and define

$$
p_\alpha=\sum_{r=1}^{d_\alpha}|C_{\mathcal O\mathcal O\alpha r}|^2,
\qquad J_\alpha=h_\alpha-\bar h_\alpha,
\qquad t_\alpha=\min(h_\alpha,\bar h_\alpha).
$$

Then the twist is $2t_\alpha$ and the positive OPE measure at spin $J$ is

$$
\mu_{\mathcal O,J}=\sum_{\alpha:\,J_\alpha=J}p_\alpha\,\delta_{t_\alpha}.
$$

For the identical bosonic scalar OPE, only even integer spins can have nonzero coefficients. The weights $p_\alpha$ are not integer degeneracies: they are dynamical data and can vanish on parts of the CFT spectrum. The vacuum coefficient is one and is kept separate when imposing the nonvacuum twist gap. The baseline gap assumption is global in the CFT, $t_\alpha\ge t_*>0$ for every nonvacuum Virasoro primary; a hypothesis only on $\mathcal O\times\mathcal O$ would be a distinct relaxation.

Use Virasoro blocks normalized by $\mathcal F_h(z)\sim z^{h-2h_{\mathcal O}}$ in the direct channel. The vacuum reference is the fusion transform of the crossed-channel vacuum block in this same convention. Its chiral measure $\nu^{\mathrm{vac}}_{c,h_{\mathcal O}}$ is specified by the identity-kernel contour and residues in [Collier–Gobeil–Maxfield–Perlmutter, §§1.2, 2.1–2.2 and 3](https://arxiv.org/html/1811.05710v2). In the usual parametrization,

$$
c=1+6Q^2,\qquad Q=b+b^{-1},\qquad h=\alpha(Q-\alpha),
\qquad A=Q^2/4=(c-1)/24.
$$

The reference includes a continuous part at $h\ge A$ and, for sufficiently light external weights, discrete residue contributions below $A$. These residues must be retained if the chosen external-weight range crosses the relevant poles. They cannot be removed by calling the reference a smooth density. The product of the two chiral reference measures is formal OPE data with continuous spin, so it also requires an explicit averaging or projection prescription before comparison with the even-spin measures above.

A prospective theorem would compare the normalized action of $\mu_{\mathcal O,J}$ on twist test functions with the correspondingly normalized vacuum reference as spin grows. It might instead compare a smoothed sum over even spins or a cumulative-spin measure. These alternatives need not imply each other. No one of them, nor an all-orders error estimate, is claimed to have been fixed by the present entry.

## Well-posedness check and remaining choices

**Precision B.** The observable, representation-theoretic reference and physical limit are identifiable, but the following finite list of choices changes the proposition.

1. **External weights and pole sectors.** Select the external-weight range, whether the result is uniform over that range, and which below-threshold residues are included. For identical external operators the pole structure changes at $\alpha_{\mathcal O}=Q/4$; threshold and pole-collision cases require their own limiting prescription. A first result restricted to the continuum sector is legitimate, but it would not prove the discrete Regge-trajectory statements as well. The analytic continuation needed for $1<c<25$ should be specified rather than silently using the real-$b$ contour valid for $c>25$.
2. **Order of limits.** The current target is fixed $c$ and fixed external weights followed by spin tending to infinity. If a theorem instead allows $c\to\infty$, specify the external-weight scaling, the spin-to-$c$ relation, and which bounds remain uniform. Fixed-$c$ error constants cannot simply be used in such a simultaneous limit.
3. **Spin resolution.** Choose individual even spins, smooth averaging over even spins with a specified width, or cumulative spin. Do not test odd spins against a nonzero continuum reference. The spacing-two lattice and the crossed-channel contributions appropriate to identical external operators must be included in the normalization; sampling a continuous kernel at an integer spin does not by itself establish the required projection.
4. **Twist windows and convergence.** Specify the test-function class, window locations and widths, whether windows may approach $A$ or a discrete pole, and whether they shrink with spin. Fix weak convergence, a relative smeared-density limit, or a quantitative error norm. Ratios must be restricted to tests with nonzero reference mass. Pointwise agreement of an atomic measure with a continuous function is not a suitable conclusion.
5. **Block and measure normalization.** Keep the external two-point and block conventions above, and explicitly give the spin-dependent normalization of the measured OPE mass. Converting the kernel from Liouville momentum to conformal weight requires its Jacobian; discrete residues require their actual weights. A leading normalized limit and a complete inverse-spin expansion are different targets.
6. **Control of the full nonidentity contribution.** Decide whether the CFT axioms, Euclidean OPE convergence and the twist gap alone suffice, or identify independently meaningful extra hypotheses with stated domains and dependence on cutoffs. Suppression of every individual crossed-channel primary is not a bound on their infinite sum. Interchanging fusion integrals, infinite block sums and the lightcone limit also requires justification. Assuming that the entire transformed tail already vanishes in exactly the desired norm would assume the essential content of universality and would produce a much narrower conditional lemma.

The analytic CFT assumptions should include reflection positivity, crossing and convergent Euclidean OPE expansions in their ordinary domains. Such convergence is not automatically uniform in the singular lightcone regime used to extract the asymptotics. Establishing the needed extension of control is part of the target, not an unstated axiom. Unproved existence of CFTs satisfying the specified twist-gap assumptions is not the reason for grade B.

## Baseline and open-status check

**Current baseline review, 2026-10-08.** The vacuum-kernel calculation and individual-exchange suppression are established inputs; the missing result controls their relation to the full OPE-weighted correlator. [Pal–Qiao–van Rees, §5](https://arxiv.org/html/2505.02897v1#S5) still separates sphere-VMFT foundations from its torus counting theorem. Newer [Roussillon–Tsiares, 2512.03172v2, introduction and main results](https://arxiv.org/html/2512.03172v2) develops crossing-kernel identities, without supplying collective nonidentity-tail control for compact-CFT OPE data.

**Vacuum-kernel analysis.** [Collier–Gobeil–Maxfield–Perlmutter, 1811.05710v2, §§3.1–3.2](https://arxiv.org/html/1811.05710v2#S3), supplies the VMFT reference, its Regge-trajectory predictions and suppression from individual nonvacuum exchanges. Thus the proposed advance is not the discovery or computation of the vacuum kernel. The reference is not itself a compact, integer-spin, fully crossing-symmetric CFT correlator.

**Explicit remaining proof gaps.** [Pal–Qiao–Rychkov, 2212.04893v3, §5](https://arxiv.org/html/2212.04893v3#S5), distinguishes VMFT universality from the twist-accumulation results it proves. It identifies two unresolved steps: the legitimacy of exchanging fusion integration with the infinite crossed-channel sum, and collective suppression after summing all nonidentity exchanges. These are the gaps addressed by this entry.

**Later open-status evidence.** [Pal–Qiao–van Rees, 2505.02897v1, §5](https://arxiv.org/html/2505.02897v1#S5), still identifies a rigorous foundation for sphere four-point VMFT as a further direction. Its Theorem 4.4 instead establishes smoothed large-spin asymptotics for the unweighted Virasoro primary density extracted from a torus partition function at fixed $c$. That theorem does not supply the four-point OPE coefficients or the required Virasoro-block tail estimates.

**Relation to the initiating paper.** [Chang–Liu–Ma, 2609.39930v1, §§2 and 7](https://arxiv.org/html/2609.39930v1#S7), constructs genus-one spectra and explicitly separates their OPE completion from torus consistency. Its all-spin smoothed BTZ entropy result concerns multiplicities, not $\mu_{\mathcal O,J}$. It neither proves nor disproves the four-point universality target here.

**Audit verdict, 5 October 2026.** The reviewed primary sources support an outstanding VMFT universality problem, and no theorem settling the proposed general OPE-measure target was located in the follow-up search. Because the averaging, normalization, external-weight sectors and quantitative convergence statement remain unselected, the status is **Open in source; formulation incomplete**. This is not a certification that every possible sharper formulation is open or true.

## Significance and limits

**Pure theoretical physics: Tier 2, lower †.** A substantive universality theorem would establish when the known vacuum fusion kernel controls actual OPE-weighted large-spin data, including collective corrections. That would determine the controlled scope of an important analytic-bootstrap prediction. It would not discover VMFT anew, construct a sparse CFT, determine individual coefficients without averaging, or establish a full AdS3 duality.

**Mathematics: Tier 2, lower †.** The remaining theorem would connect a Virasoro fusion transform to a precisely defined asymptotic limit of discrete positive OPE measures, controlling infinite sums and a singular limit rather than only individual exchanges. Lower Tier 2 is the primary assessment for the presently unspecified fixed-$c$ target. It does not receive credit for simultaneous large-$c$ control, shrinking threshold windows, all pole sectors or general CFT reconstruction. A substantive stronger formulation could justify the upper end of the range; assuming the desired collective tail suppression would instead require a smaller assessment.

**Cross-field contribution.** The concrete bridge runs from the representation-theoretic fusion kernel to asymptotic statements about measurable CFT OPE data. It would establish when formal continuum reference data constrain discrete spectra with positive OPE weights, and distinguish universal stress-tensor effects from model-dependent collective corrections.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 upper, low confidence. Mathematics: Tier 2 lower–upper, low confidence. The daggers mark the existing formulation choices; the ranges assess scope and priorities, not proof validity.

**Negative outcomes.** A counterexample to a particular window size, individual-spin statement or rate can identify the necessary limits of universality without refuting the vacuum-kernel calculation. Its significance depends on which physical interpretation is changed. A failure caused only by an inconsistent normalization is a formulation correction, not a new physical obstruction.

## Next formulation step

Start with a fixed-$c$ continuum-sector version, external weights away from a pole transition, and twist tests compactly supported above $A$. Derive the correctly normalized vacuum reference for the chosen even-spin observable before deciding between cumulative spin and a specified smooth spin window. Then state the desired convergence independently of the nonidentity-tail estimate and identify which available CFT bounds might prove that estimate. Add discrete residues, shrinking windows and simultaneous large-$c$ limits only as separately stated extensions.
