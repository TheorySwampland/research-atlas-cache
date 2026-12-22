# 47. Zero-temperature CP breaking in pure SU(2) Yang–Mills at theta = pi

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-47) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Original research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-round4-research-2026-09-30.md) · [Formulation review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/b-grade-formulation-2026-09-30.md)

Stable problem ID: 47. Reviewed 2026-09-30; formulation revised the same day. **Well-posedness: Version awaiting specification. Precision: B. Open status: Open in source; formulation incomplete.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-47).

**Specified target.** In ordinary four-dimensional pure SU(2) Yang–Mills theory, without matter or a supersymmetric or center-stabilizing deformation, the vacuum energy has a nonzero topological-density cusp at $\theta=\pi$. Its two one-sided branches must correspond to distinct CP-conjugate pure infinite-volume vacuum states. The global gauge group is SU(2), with its fundamental Wilson lines and an angle of period $2\pi$. Neither confinement, a mass gap at $\pi$, nor the desired vacuum degeneracy is an assumption.

This revision fixes a regulator, topological-charge definition, scale sequence, finite-volume functions, and all scalar limit orders below. It thereby supplies a **fixed scalar subproblem**. It does not silently replace the full vacuum-state target by that subproblem: completing the state-level bridge remains part of #47, so the row stays B.

## Fixed scalar subproblem

Use the [specified common regulator](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/su2-theta-regulator-2026-09-30.md), and let $F_n(\tau,L;\theta)$ and $q_n(\tau,L;\theta)$ be its real free-energy difference density and logarithmic derivative where defined. The following proposition is a candidate mathematical formalization authored for this atlas, not a theorem statement quoted from the numerical papers.

Prove that there is $\delta\in(0,\pi/2)$ such that, writing
$$
I_\delta=(\pi-\delta,\pi)\cup(\pi,\pi+\delta),
$$
the following conclusions all hold:

1. For every $\tau,L>0$ and every compact $K\subset I_\delta$, there is an integer $n_0(\tau,L,K)$ such that $Z_{n,\tau,L}(\theta)>0$ for all $n\ge n_0$ and all $\theta\in K$. The pairs $(F_n,\partial_\theta F_n)$ converge uniformly on $K$ to $(F,\partial_\theta F)$ for a finite real $C^1$ function $F(\tau,L;\theta)$.
2. For every fixed $L>0$, the limit $E_L(\theta)=\lim_{\tau\to\infty}F(\tau,L;\theta)$ exists in $C^1_{\mathrm{loc}}(I_\delta)$. The subsequent limit $e(\theta)=\lim_{L\to\infty}E_L(\theta)$ also exists in $C^1_{\mathrm{loc}}(I_\delta)$. Here $C^1_{\mathrm{loc}}$ means uniform convergence of the function and its first $\theta$ derivative on every compact subset of $I_\delta$; $\tau,L$ approach infinity through positive real values, not selected subsequences.
3. The left and right limits of $e(\theta)$ at $\pi$ agree and are finite, defining a continuous extension there, while
$$
q_-:=\lim_{\epsilon\downarrow0}e'(\pi-\epsilon),\qquad
q_+:=\lim_{\epsilon\downarrow0}e'(\pi+\epsilon),\qquad
q_-=-q_+,\qquad 0<|q_-|<\infty.
$$

Thus the order is **cutoff removal, zero temperature at fixed spatial volume, infinite spatial volume, and finally the one-sided angle limit**. Positivity and all stated convergence are conclusions, not premises. The compact-set quantifier avoids demanding uniform control through the proposed singular point. It also fixes the derivative/free-energy correspondence instead of assuming that derivatives commute with pointwise limits.

**Precision of this subproblem: A.** The finite integrals exist on a nonempty domain. All sequences, convergence topologies, exceptional domains, signs, and limit orders have been fixed. A failure of positivity or one of the limits would refute this particular formalization; it would not, by itself, disprove every possible continuum CP-breaking formulation. This scalar subproblem has no separate atlas ID and does not change the B grade of the larger problem.

## What still prevents the full target from receiving A

**Precision B.** Two specific completion choices remain. First, select a continuum algebra of renormalized gauge-invariant observables, with an explicit embedding or limiting prescription from this regulator, and a convergence topology for the branch expectation functionals. The scalar functions $F$ and $e$ do not specify that algebra or the limiting local state. Second, give the reconstruction and vacuum-selection criterion under which these functionals define positive physical states, are ground states of the same dynamics, are pure, and are interchanged by CP. Scalar nonanalyticity alone is not such a criterion.

The remaining issue is **specification of this state-level bridge**, not merely the mathematical difficulty of proving existence after the statement has been fixed. One may eventually choose a fully specified state-construction conjecture or a precise conditional framework. The present dossier does neither, and does not quantify over a vaguely defined class of “all Yang–Mills theories.”

**Scope: original physical expectation; specified regulator subproblem; full state completion outstanding.** The new core is a concrete route to the original dynamical question. Its equivalence to the original question is not asserted. The hard admissibility prescription, fixed overlap mass, scale convention, and $C^1$ completion are chosen here. Proving universal regulator independence or the complete Clay construction is outside the scalar core. If these become additional conclusions in a future version, their significance must be reassessed separately.

**Existing baseline (2026-10-08).** The mixed CP/center anomaly and stronger infrared obstructions constrain possible phases without selecting the ordinary SU(2) vacuum. [Gaiotto–Kapustin–Komargodski–Seiberg, §2.2](https://arxiv.org/abs/1703.00501v3), [Córdova–Ohmori](https://arxiv.org/abs/1910.04962v2). Continuum-extrapolated numerical susceptibility and the first non-Gaussian coefficient concern the expansion at theta = 0; the behavior at pi is inferred, not directly controlled by that calculation. [Kitano–Yamada–Yamazaki, §§II.4, III.2 and IV](https://arxiv.org/html/2010.08810v2). The [subvolume study, §§V–VI](https://arxiv.org/html/2102.08784v3), and [SU(2) thermal study, §§3–5](https://arxiv.org/html/2412.03683v4), supply finite-cutoff evidence near pi with finite-volume, charge-prescription and continuation limitations. The [March 2026 SU(3) follow-up, §1](https://arxiv.org/html/2603.09604v1#S1) explicitly identifies the earlier SU(2) evidence as fixed-spacing. Together these results strongly support the expectation, but do not determine the continuum cusp and CP-conjugate pure ground states required here.

**Pure theoretical physics: Tier 2, upper †.** A controlled determination of the undeformed finite-color pi vacuum would select actual CP-breaking dynamics among anomaly-compatible possibilities. The qualitative expectation already has substantial evidence; it is not counted as a fresh prediction. Continuum branch control and physical pure-state identification remain substantial new content. This concerns one group and angle, without credit for the strong-CP naturalness problem, all-group Yang–Mills construction or domain-wall dynamics.

**Mathematics: Tier 2, upper †.** Ties nonanalytic continuum vacuum energy and its nonzero one-sided slopes to two distinct CP-related pure physical ground-state sectors. This is a substantial phase result in a fixed four-dimensional interacting theory. A proof of the regulated scalar test alone, without its physical state bridge, must not inherit this assessment; no general phase classification or all-group construction is assumed.

**Cross-field contribution.** The topological normalization and anomaly constraints are linked to a proposed thermodynamic order parameter. The remaining bridge must identify the scalar branches with physical vacuum states.

**Plausible range and confidence.** Physics: Tier 2 lower–upper, low. Mathematics: Tier 2 lower–upper, low. Both concern the full retained physical target, including the unfinished pure-state bridge, rather than the scalar subproblem alone.

## Well-posedness and open-status check

**Verdict: substantial specification progress; retain B for #47.** The regulator core now fixes the previous bare-angle ambiguity and scalar limits. Its index is integer, its cutoff configuration space has positive Haar measure, and normalized finite integrals are explicit. It does not assume the existence of a CP-broken state to prove CP breaking. The nontrivial two-branch slope, positivity, and convergence remain conjectural conclusions.

The source audit was repeated through **30 September 2026**, including overlap/admissible-regulator and SU(2) CP-breaking searches. The [2026 SU(3) follow-up, §1](https://arxiv.org/html/2603.09604v1#S1) expressly identifies the earlier SU(2) evidence as obtained at fixed lattice spacing. It does not establish cutoff removal, the above limit order, or vacuum reconstruction. Neither the index/locality theorems cited in the regulator companion nor the anomaly restrictions prove the newly selected scalar subproblem. No proof or counterexample to that exact core was located. Its status is **candidate formalization; no resolution located**, supported by the still-open broader physical question, rather than a claim that a source stated this exact regulator conjecture.

The CP-conservation claim in [Ai–Garbrecht–Tamarit, v2](https://arxiv.org/abs/2404.16026v2) uses infinite volume before the sum over topological sectors. The present finite-torus integrals perform that sum before their limiting operations. The cited claim therefore does not establish a result for this specific ordered-limit core; no judgment on the broader dispute is needed here.

The pure-state target remains open in the checked literature and incompletely formulated here. [#48](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/48-yang-mills-cp-broken-deconfined-phase.md) remains distinct: a zero-temperature cusp does not determine the existence or width of a thermal coexistence interval, and such an interval does not control cooling to zero temperature without extra assumptions.
