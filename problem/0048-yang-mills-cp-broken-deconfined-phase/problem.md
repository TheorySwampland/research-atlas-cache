# 48. A CP-broken deconfined thermal phase in pure SU(2) Yang–Mills

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-48) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-round4-research-2026-09-30.md) · [Formulation revision](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/b-grade-formulation-2026-09-30.md)

Stable problem ID: 48. Reviewed and reformulated 2026-09-30. **Well-posedness: Version awaiting specification. Precision: B. Open status: Open in source; formulation incomplete.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-48).

## Physical target retained

Consider ordinary four-dimensional pure SU(2) Yang–Mills theory at $\theta=\pi$, at positive temperature $T$ on $\mathbb R^3\times S^1_{1/T}$ in Euclidean signature. There is no dynamical fundamental matter, supersymmetric extension, center-stabilizing deformation, or compact spatial direction in the final theory. Use the integer-normalized angle and common regulator specified in [the common regulator](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/su2-theta-regulator-2026-09-30.md).

The proposed physical phase is a nonempty open temperature interval in which **CP and the thermal $\mathbb Z_2$ center symmetry are both spontaneously broken in the same extremal equilibrium state**. In the topological-density and fundamental-Polyakov-loop version retained from the previous dossier, its completion criterion is
$$
\exists\,0<T_1<T_2<\infty\quad
\forall\,T\in(T_1,T_2)\quad
\exists\,\omega_T:\qquad
q(\omega_T)\ne0,\qquad \ell_R(\omega_T)\ne0.
$$
Here $\omega_T$ must be a translation-invariant extremal thermal KMS state of the source-free continuum theory, $q$ the real physical CP-odd topological-density expectation, and $\ell_R$ a specified renormalized fundamental Polyakov-line expectation in its Euclidean thermal description. The necessary state and thin-line identification are the remaining completion tasks below. Neither separate states carrying the two order parameters nor one isolated temperature proves this interval claim.

The shorthand $T_{\mathrm{dec}}(\pi)<T_{\mathrm{CP}}$ describes the target only if there is a single relevant deconfinement transition and a single CP-restoration transition with the ordinary intervening phases. No exclusion of additional transitions or reentrant phases is assumed here.

## Fixed regulated test formulation

This section supplies an **A-level mathematical test formulation**, not an upgrade of the full physical entry. It chooses explicit finite integrals, an ultraviolet sequence, two observables, and an order of source removal. Its equivalence to the extremal-state target above is not asserted.

**Shared ultraviolet definition.** Use exactly the admissible SU(2) Wilson integral, overlap-index charge $Q_n$, coupling $g_n^2=1/n$, lattice spacing $a_n$, periodic extents $N_0,N_s$, and four-volume $\mathcal V_n$ defined in [the common regulator](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/su2-theta-regulator-2026-09-30.md). Set $\tau=1/T$, so the ultraviolet limit is taken with $T$ and $L$ fixed, not at a fixed temporal number of lattice sites. Write $V_{3,n}=a_n^3N_s^3$.

**A fixed finite-flow center probe.** Starting from $U$, evolve the links by Wilson gradient flow, using the usual unrestricted Wilson plaquette action as the flow generator, with initial condition $V_0=U$. Precisely, use the link-flow equation (1.4) of [Lüscher, *Properties and uses of the Wilson flow in lattice QCD*](https://arxiv.org/abs/1006.4518v3), with its generator and coupling conventions and with SU(3) replaced by SU(2). The hard admissibility constraint defines the integration domain only; it is not differentiated in the flow equation. Choose physical flow time
$$
s_T=\frac{\tau^2}{3200},\qquad \sqrt{8s_T}=\frac{\tau}{20},
$$
and evaluate the lattice flow at dimensionless time $s_T/a_n^2$. Define
$$
P_{n,T}(\mathbf x)=\frac12\operatorname{tr}
\prod_{k=0}^{N_0-1}V_{s_T/a_n^2,0}(k,\mathbf x),\qquad
\overline P_{n,T}=\frac{1}{N_s^3}\sum_{\mathbf x}P_{n,T}(\mathbf x).
$$
The ordered product follows the positive temporal direction. For SU(2), $P_{n,T}$ is real and bounded between $-1$ and $1$. It is CP even and changes sign under multiplication of all temporal links on one time slice by $-\mathbf1$. Wilson flow respects this transformation, and the shared definition proves that $Q_n$ is unchanged by it. Thus this is an exactly center-odd probe, with no unspecified multiplicative renormalization constant.

Positive flow time is a deliberate observable prescription. It is not a claim that the flowed loop equals a thin Polyakov loop in a conventional static-energy subtraction scheme. The use of flow for Polyakov-loop renormalization is motivated by [Petreczky–Schadler, *Polyakov loop renormalization with gradient flow*](https://arxiv.org/abs/1511.04591); the fixed ratio $\sqrt{8s_T}/\tau=1/20$ is our choice.

**Sources and finite-volume averages.** For real $\theta$ and real center source $h$, define
$$
Z^h_{n,T,L}(\theta)=\int_{\mathcal A_n}dU\,
\exp\!\left[-S_n(U)+i\theta Q_n(U)
+h a_n^3\sum_{\mathbf x}P_{n,T}(\mathbf x)\right].
$$
The source $h$ has units of inverse length cubed. Where $Z^h\ne0$, let $\langle A\rangle_{n,T,L;\theta,h}$ be the corresponding normalized integral. Define the pair
$$
\bigl(q_n^h,\ell_n^h\bigr)(T,L;\theta)=
\left(-\frac{i}{\mathcal V_n}\langle Q_n\rangle_{n,T,L;\theta,h},\,
\langle\overline P_{n,T}\rangle_{n,T,L;\theta,h}\right).
$$
The factor $-i$ follows from the chosen $e^{i\theta Q_n}$ convention: the first component is the derivative with respect to $\theta$ of the free-energy density wherever an ordinary real logarithm is defined. No absolute-value partition function or complex-logarithm branch is substituted. These finite averages need not define a positive quantum state.

**Candidate interval assertion.** There exist $0<T_1<T_2<\infty$ such that, for every $T\in(T_1,T_2)$ and $\sigma\in\{+1,-1\}$, the following ordered limits exist, with every inner normalized average eventually defined, and
$$
\begin{aligned}
(q_\sigma(T),\ell_\sigma(T))
&=\lim_{\epsilon\downarrow0}\lim_{h\downarrow0}
  \lim_{L\to\infty}\lim_{n\to\infty}
  \bigl(q_n^h,\ell_n^h\bigr)(T,L;\pi-\sigma\epsilon),\\
q_+(T)&=-q_-(T),\qquad 0<|q_+(T)|<\infty,\\
\ell_+(T)&=\ell_-(T)\in\mathbb R\setminus\{0\}.
\end{aligned}
$$
Here $L\to\infty$ ranges over positive real physical box sizes; $h\downarrow0$ means positive center source. For an iterated limit, existence includes existence of its inner limits on a punctured neighborhood of the next limit point. A persistent zero denominator or failed limit disproves this specified candidate assertion rather than being repaired by a different prescription. CP gives the relative signs, and negative center source yields the center-conjugate pair whenever these limits exist. Nonzero $\ell$ is not assumed to have a chosen sign merely from positivity of $h$, since positivity of the complex measure is unavailable.

The order is **ultraviolet removal → spatial thermodynamic limit → center-source removal → approach to $\theta=\pi$**. It selects both reported numbers using one common branch and fixes a previously unspecified choice. A simultaneous $h,\epsilon\to0$ path, or reversing the last two limits, is a different candidate. The chosen approach also asks for branch continuation from nearby real angles; the original phase claim at exactly $\pi$ has not been shown to imply it. Thus even this fully fixed test formulation is not silently called an equivalent or necessary reformulation.

## What is fixed and what remains B

The revision fixes the formerly missing regulator, integer charge and angle convention, explicit ultraviolet trajectory, finite-flow center observable, source normalization, and all four limiting prescriptions. Unproved existence of these explicitly specified limits is part of the candidate assertion, not a precision defect.

**Precision B.** The full physical entry retains this grade for two substantive reasons:

1. **Continuum identification and thermal state completion.** Specify a continuum observable algebra, time evolution, and convergence/reconstruction statement relating the regulated source-free limits to ordinary Yang–Mills thermal KMS states. The stated ultraviolet sequence does not by itself prove a nonzero physical scale, universality, positivity, or KMS reconstruction. The flowed source is nonlocal in Euclidean time, so it cannot be treated as an ordinary local Hamiltonian perturbation without an argument after source removal.
2. **Extremality and observable matching.** Complete a state-selection prescription that yields an extremal state carrying both order parameters, and identify its topological-density insertion and renormalized thin Polyakov line with the chosen regulated observables, including a fixed thin-line subtraction scheme. Nonzero joint averages in one limiting functional alone are insufficient: a mixture of a CP-broken center-symmetric phase and a CP-symmetric center-broken phase can have both averages nonzero without a jointly broken extremal component. A nonzero center-odd flowed observable would certify center breaking in an identified physical state, but neither that identification nor equality with the specified thin-line criterion follows merely from the flow construction.

These are precise remaining tasks. We do not insert purity, positivity, or a conjectural equivalence as an assumption solely to award A. The regulated scalar test is not a new atlas entry and does not replace the proposition being evaluated.

## Evidence and open-status check

**Existing baseline (2026-10-08).** The mixed anomaly constrains infrared behavior and, under the relevant phase assumptions, gives only non-strict thermal ordering. It does not force a positive-width interval. [Gaiotto–Kapustin–Komargodski–Seiberg, §5, equation (5.1)](https://arxiv.org/abs/1703.00501v3). A calculable analogous phase in softly broken supersymmetric Yang–Mills with periodic gluinos on a small spatial circle requires an extrapolation to the ordinary thermal theory. [Chen–Fukushima–Nishimura–Tanizaki](https://arxiv.org/abs/2006.01487v1).

The published SU(2) study supports separated CP-restoration and deconfinement temperatures using fixed Nt = 5, a stout-smeared topological charge and imaginary-angle analytic continuation; cutoff removal remains unresolved. [Hirasawa et al., §§3–5](https://arxiv.org/html/2412.03683v4#S3). An independent fixed-Nt = 8 subvolume study estimates the deconfinement line only through approximately 0.9 pi, without a continuum joint-phase conclusion. [Yamada–Yamazaki–Kitano, §§2.1–2.2](https://arxiv.org/html/2411.00375v2). The [March 2026 follow-up, §1 and §§5–6](https://arxiv.org/html/2603.09604v1#S1), explicitly describes the earlier SU(2) result as fixed-spacing; its own preliminary calculations concern SU(3). These results give evidence for the qualitative prediction, while the continuum KMS identification, joint extremality and nonempty interval remain unsupplied.

**Audit verdict, 30 September 2026.** The source-supported physical interval remains open; no complete proof or counterexample was located in the primary-source checks. The exact regulated assertion above is a new candidate test formulation, not a published conjecture independently certified open. No proof was located for it either, and existing simulations use different cutoff and charge prescriptions. The audit does not infer continuum validity from numerical separation, substitute a periodic spatial circle for a thermal one, or promote the full entry to A merely because its scalar core is now fixed.

## Significance of the retained physical proposition

**Scope: original physical phase prediction; regulated candidate test; physical interpretation conditional on continuum identification.** The ratings concern an actual jointly broken extremal thermal phase over a nonempty interval. They do not separately credit construction of four-dimensional Yang–Mills theory or assign the same ratings to scalar complex-integral limits without the state bridge.

**Pure theoretical physics: Tier 2, lower †.** The remaining gain is controlled existence of a positive-width interval of jointly broken CP and thermal-center symmetry in ordinary continuum SU(2). Existing simulations already favor this phase, but do not provide the required continuum extremal-state result. This discriminates allowed thermal phase structures; it does not determine a complete phase diagram, exact transition temperatures, critical exponents or a universal confinement/CP rule.

**Mathematics: Tier 2, lower †.** Supplies an interval of extremal continuum KMS states carrying both specified nonzero order parameters. This gives state-theoretic information beyond a pair of regulated averages or a mixture of separately broken phases. It does not classify all thermal states or establish a general coexistence theorem. Completion of the state and observable definitions remains material to the tier.

**Cross-field contribution.** The requested bridge connects topological and anomaly constraints with actual continuum equilibrium phases. The dynamical and state-theoretic step remains essential; an anomaly calculation or a pair of scalar limits alone does not complete it.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 upper, low. Mathematics: Tier 3 upper–Tier 2 upper, low. Both concern the full retained extremal-state interval; † records the incomplete continuum and observable identification.

**Relation to #47.** The two propositions remain independent targets within one fixed regulator family. A zero-temperature cusp does not establish a thermal coexistence interval. A nonzero-temperature interval does not control the $T\downarrow0$ limit. Their state bridges must be completed separately.
