# 66. Small-mass k-string sine law in SU(N) adjoint QCD2

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-66) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research and review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-symmetry-confinement-holography-cigar-research-2026-10-09.md)

Stable problem ID: 66. Researched and audited 2026-10-09. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Supported open.**

## Specified proposition

Consider the following fixed candidate formulation of the small-mass confinement conjecture for two-dimensional SU(N) gauge theory with **one adjoint Majorana fermion**. The global gauge group is SU(N), not PSU(N); there is no independent four-fermion deformation.

**Regulator.** For an integer $N\geq2$, a coupling $g>0$, a circumference $L>0$, and an even number $M$ of sites, put $a=L/M$. Use the full, untruncated periodic staggered-Majorana Hamiltonian and gauge-invariant Hilbert space of [Dempsey–Pufu–Søgaard–Klebanov, 2409.19164v2, §§2.1–2.3, equations (2.1)–(2.8)](https://arxiv.org/html/2409.19164v2#S2):
$$
H_{N,M,L}(m,g)=\sum_{j=0}^{M-1}\left[
\frac{g^2a}{2}L_j^A L_j^A
-\frac{i}{2}\left(a^{-1}+(-1)^j m\right)
\chi_j^A U_j^{AB}\chi_{j+1}^B
\right].
$$
Indices $j$ are periodic. The source fixes the Majorana algebra, fundamental-generator normalization, adjoint link matrix and Gauss law; its color rank $N_c$ is $N$ here, and its site count is $M$. Each link retains all of $L^2(\mathrm{SU}(N))$. Take the self-adjoint realization obtained from the electric quadratic form plus the bounded fermion-link term on the Gauss-law subspace.

Let $E_{N,p}(M,L;m,g)$ be the lowest energy in flux sector $p\in\mathbb Z/N\mathbb Z$, where **$p$ is the N-ality of the representation on link 0**. This agrees with the source's center generator, equation (2.35). The reference is $p=0$, with the positive-mass convention fixed by the Hamiltonian above.

**Tension and order of limits.** For $m>0$, define, if the limits exist,
$$
T_{N,p}(m,g):=
\lim_{L\to\infty}\frac{1}{L}
\lim_{\substack{M\to\infty\\M\text{ even}}}
\left[E_{N,p}(M,L;m,g)-E_{N,0}(M,L;m,g)\right].
$$
The inner limit is taken at fixed $L,m,g$, with $a=L/M$; $L$ subsequently tends to infinity through positive real values. The subtraction uses the same Hamiltonian in the two sectors.

**Conjecture.** For each $N\geq2$, there are constants $\delta_N>0$ and $c_N\in(0,\infty)$ such that:

1. For every $g>0$ and $0<m<\delta_Ng$, the inner energy differences exist as finite real limits for every $L>0$, and the subsequent tensions exist and obey $T_{N,p}(m,g)>0$ for $1\leq p<N$.
2. For every fixed $g>0$ and $1\leq p<N$,
$$
\boxed{\quad
\lim_{m/g\downarrow0}\frac{T_{N,p}(m,g)}{gm}
=c_N\sin\!\left(\frac{\pi p}{N}\right).
\quad}
$$

Thus the complete order is **continuum limit at fixed circumference → infinite circumference → small positive mass**, with $N$ fixed throughout. Existence of all displayed limits is part of the conclusion. The positive finite $c_N$, shared by all sectors, prevents a vacuous ratio of vanishing leading slopes. In particular,
$$
\lim_{m/g\downarrow0}\frac{T_{N,p}(m,g)}{T_{N,1}(m,g)}
=\frac{\sin(\pi p/N)}{\sin(\pi/N)}.
$$
No value of $c_N$, finite-mass correction, uniformity in $N$, or large-$N$ limit is asserted.

**Precision A.** The finite operators, sector labels, mass sign, energy reference, cutoff sequence, limit order and conclusion are fixed. A failed limit is a counterexample to this candidate, not permission to retune its regulator. Choosing a different Hamiltonian or adding a four-fermion counterterm would define another proposition.

**Scope: original-conjecture subproblem; candidate regulator formulation.** The physical motivation is the leading string tension generated when a fermion mass breaks the non-invertible symmetries of massless adjoint QCD2. The regulated statement is authored for this atlas and is not quoted verbatim from the source. Its equivalence to other definitions of continuum QCD2 is not assumed. It asks for specific spectral limits, without claiming a complete axiomatic construction or the full phase diagram.

## Existing baseline and remaining advance

[Komargodski–Ohmori–Roumpedakis–Seifnashri, 2008.07567v2, §6.4, equation (6.50) and the following discussion](https://arxiv.org/html/2008.07567v2#S6.SS4), proposes the sine law for all ranks. Their calculations through $N=5$ use the proposed infrared gauged-WZW description. The all-rank step concerns how the mass-deformed vacuum-energy minima behave under discrete gauging. These calculations do not establish the continuum limits of the Hamiltonian above. Massless screening is already part of the baseline and is not a separate new target here.

The [2025 Hamiltonian study, §§4.3–4.5](https://arxiv.org/html/2409.19164v2#S4), supplies numerical evidence in small ranks and an argument against an induced marginal four-fermion interaction. It does not prove symmetry restoration for every rank. The [2026 infinite-lattice study, §4.1, equations (4.2)–(4.4)](https://arxiv.org/html/2601.16262v1#S4.SS1), tests the SU(4) condensate ratios supporting the small-mass prediction. Its [§5](https://arxiv.org/html/2601.16262v1#S5) still identifies an analytical gap in explaining restoration of non-invertible symmetry without unwanted four-fermion terms. Its use of an infinite lattice also does not prove interchangeability with our chosen order of limits.

Two nearby results must be distinguished. The [adjoint-Dirac analysis, 2409.17989v2, equation (3.38)](https://arxiv.org/html/2409.17989v2#S3), invokes the Majorana sine scaling in a decoupling limit rather than proving it at all ranks. The [supercurrent construction, 2507.17138v3, revised 2026-05-23](https://arxiv.org/abs/2507.17138v3), concerns a nonzero supersymmetric mass, not the limit $m/g\downarrow0$.

**Pure theoretical physics: Tier 2, lower.** A complete affirmative result would establish a quantitative confinement law across this gauge-theory family and control the spectral limit underlying it. The direct connection between symmetry data and the response of electric flux sectors is useful beyond a qualitative confinement statement. The remaining contribution is reduced by the existing low-rank calculations and numerical confirmation. This does not solve four-dimensional confinement or determine a four-dimensional flux-tube worldsheet.

**Mathematics: Tier 2, lower.** The stated result controls continuum and infinite-volume spectral differences of an interacting gauge Hamiltonian and proves an exact relation among their first mass responses. A finite-dimensional calculation in an assumed infrared TQFT alone would be a weaker result. Neither a new general theory of non-invertible symmetries nor unknown proof methods are credited.

**Cross-field contribution.** The proposed bridge relates representation-theoretic and topological information about flux sectors to quantitatively defined energies of a regulated gauge theory. Establishing the bridge requires more than evaluating the already proposed infrared model.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 upper, medium confidence. Mathematics: Tier 3 upper–Tier 2 lower, medium confidence. These assessments concern affirmative completion. A negative result would need separate assessment according to whether it changes the physical sine law or only shows that this regulator fails to realize the intended continuum theory.

## Well-posedness and open-status check

**Verdict: precision A; supported open through 2026-10-09.** An independent audit found no fatal issue after fixing the following points:

- **Self-adjoint finite problem:** the compact-group electric Laplacian is bounded below, and the fermion-link term is bounded for finite $M,a,m$. Restriction to the invariant Gauss-law and center sectors gives well-defined lowest energies. No finite representation cutoff is part of the definition.
- **Even-rank sectors:** neighboring link representations need not have identical N-ality. Defining $p$ at link 0 avoids an incorrect sector assignment. The relevant center formula is (2.35), not the fermion-parity formula (2.23).
- **Mass sign and reference:** $m\downarrow0$ is one-sided. Changing the mass sign can permute the flux universes. The fixed $p=0$ reference agrees with the positive-heavy-mass convention in the Hamiltonian source's §4.1; no assumption of adiabatic continuation across all masses is made.
- **Dimensions and normalization:** $g$ and $m$ have mass dimension one, while $T$ has dimension two. The conjecture fixes $T/(gm)$, and its common unknown $c_N$ is not fitted independently in each sector.
- **Continuum identification:** the finite lattice does not exactly preserve the required non-invertible symmetry. Restoration, the absence of a harmful induced interaction, and the passage from source TQFT calculations to these spectral limits remain substantive obligations. Precision A does not certify that this identification is already established.

Searches for the adjoint-QCD sine law, all-rank string tensions and 2025–2026 follow-ups found the numerical and supersymmetry results above but no matching proof or counterexample. The check treats the source's all-rank gap as supported open; it is not a certificate that no other solution exists.

This target is distinct from [#7](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/07-yang-mills-existence-mass-gap.md), which concerns four-dimensional pure-Yang–Mills existence and gap, and [#47](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/47-yang-mills-theta-pi-cp-breaking.md)–[#48](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/48-yang-mills-cp-broken-deconfined-phase.md), which concern four-dimensional theta-dependent phases. It concerns neither the abstract amplitude existence statement in [#61](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/61-froissart-growth-elastic-unitarity.md) nor a universal sine law for ordinary four-dimensional Yang–Mills strings.
