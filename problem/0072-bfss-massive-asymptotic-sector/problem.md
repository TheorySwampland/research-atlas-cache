# 72. Covariant massive BFSS asymptotic sector in the ordered scattering limit

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-72) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Formulation and audit record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/bfss-massive-sector-formulation-2026-10-10.md)

Stable problem ID: 72. Formulated 2026-10-09–10. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Supported open.**

## Specified question

Determine whether the undeformed BFSS Hamiltonians admit **all the data and limits in the [massive-sector contract](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/bfss-massive-sector-2026-10-09.md)**, using its fixed [geometric block-channel prescription](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/bfss-block-channels-2026-10-09.md). The following summary does not replace those definitions.

The contract asks simultaneously for:

1. **An all-rank finite-mass branch.** For every sufficiently large N, exact positive-energy relative eigenstates have \(M_N^2=2N\varepsilon_N\to\mu^2>0\). Unit even Spin(9)-singlet zero modes also exist at these ranks. The fixed quadrupole response of [#71](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/71-bfss-quadrupole-point-spectrum.md) has an absolute singleton weight \(W_N\ge z>0\) with a full-sequence limit \(W_N\to w>0\).
2. **One fixed full polarization structure.** Isometries from a finite-dimensional graded module into these eigenspaces intertwine the actual relative BFSS supercharges, Spin(9) and parity, and contain the probe-selected 44 copy. After restoring the 256 center-of-mass fermion states, they realize a finite-polarization massive eleven-dimensional supermultiplet, with Spin(10) little group and zero tensorial brane charges.
3. **Actual multiblock scattering channels.** At each finite rank and radius, the prescribed product of internal states, center-of-mass packets and off-diagonal oscillator factors defines incoming and outgoing wave operators. The combined channel maps are isometries and intertwine the actual BFSS charges. The channel family includes every finite number of the specified massive and massless species.
4. **A fixed order of limits and full asymptotic covariance.** First take \(t\to\pm\infty\) at finite rank and radius. Then take \(R=L\to\infty\), discretizing \(p_i^+=N_i/L\) by the fixed cell-average maps. All channel amplitudes converge and obey the connected eleven-dimensional Poincaré covariance and 32-supercharge Ward identities specified in the contract.

These are joint conclusions, not hypotheses. Neither a ground-state announcement nor a massive particle or scattering construction is presumed. The representation spaces and maps are existentially quantified over explicitly defined classes; the BFSS operators, probe and block-injection recipe are fixed independently of the proposed exact dynamics.

**Scope: candidate formalization / sufficient stable-particle scattering completion.** The result would construct a stable massive **asymptotic sector in the specified ordered limit**. It would not construct a Lorentz action on every microscopic BFSS observable or assert that the selected particle channels exhaust the theory. This specifies the former B-grade extension of #70–71; it is stronger than those spectral diagnostics.

**Precision A.** The operators, rank quantifiers, representation class, probe identification, channel injections, convergence topologies and order of limits are fixed by the two linked specifications. The remaining existential representation choices range over stated mathematical classes; they are variables of the proposition, not undefined completion criteria. Passing this formulation audit does not establish existence or equivalence with every particle definition.

## Why the conclusion is a particle sector

The relative eigenstates are exact, not resonances. The full-rank and common-polarization conditions allow longitudinal wavepackets at arbitrary positive physical momentum. The physical center-of-mass Hamiltonian gives their relativistic dispersion relation; covariance is then tested on amplitudes computed from the actual BFSS Hamiltonians.

The limiting sector is defined by the Gram matrices of the incoming and outgoing BFSS states. If S is the limiting channel compression, these give the positive form with block matrix
\[
\begin{pmatrix}1&S\\ S^*&1\end{pmatrix}.
\]
Quotienting its null space and completing yields a common Hilbert space with isometric incoming and outgoing Fock maps. Their one-particle restrictions coincide. The covariance and charge conditions induce the eleven-dimensional super-Poincaré action on this same space. Thus the mass-\(\mu\) one-particle subspace has nonzero norm and participates in the specified asymptotic channels. This conclusion is proved from the contract's requirements in its section 7; it is not an additional physical interpretation assumed after the spectral calculation.

The restriction to an ordered scattering limit matters. No interchange of rank and long-time limits, uniform bound on raw matrix size, off-shell operator limit, or asymptotic completeness is claimed. Nor must S be unitary on just these channels: collisions may access other species. A massive particle can coexist with a continuum containing that particle plus arbitrarily soft gravitons; an isolated mass gap is not required.

The fixed quadrupole matrix elements survive, but they remain a specified off-shell density response. A nonzero on-shell production or decay amplitude is not an extra particle-existence requirement, and a nonzero decay rate would be incompatible with stability.

## Well-posedness check

**Verdict: PASS for the specified candidate formulation, reviewed 2026-10-10.** Independent checks of the main contract and geometric appendix covered the following points:

- The relative Hamiltonian, gauge domain, length convention and actual supercharges are fixed; no energy shift or regulator changes the spectrum.
- All rank quantifiers, common polarization data, reference zero modes and absolute response limits are explicit. The 44-dimensional copy is not mistaken for the entire supermultiplet.
- Weighted cell averages define bounded comparison maps on Hilbert space; point values of an arbitrary \(L^2\) wavefunction are never used.
- The channel injection is a geometric matrix-block construction, with gauge measure, fast oscillator, phases, cutoffs and permutation prescription specified. It is not an arbitrary embedding into continuous spectrum.
- Strong time limits are required before the full-sequence weak amplitude limit. Aggregate isometry includes mutual channel orthogonality. No unitarity or completeness conclusion is smuggled into the chosen channel family.
- Covariance applies to the actual limiting amplitudes for all transformations on the completed Fock space. Supersymmetry is stated through fixed self-adjoint charge components and their spectral unitary groups, avoiding ambiguous Grassmann exponentials or unlisted operator domains.

**Exact negative alternative.** There is no collection of witness data satisfying the entire contract. Failure can arise from its full-rank requirement, probe visibility, multiplet compatibility, fixed scattering prescription, amplitude convergence or covariance. It does not by itself exclude every conceivable massive BFSS particle. A theorem must identify its actual exclusion scope.

## Open-status check

**Source assessment: Supported open for this specified candidate, checked 2026-10-09–10.** No matching construction or exclusion of the complete conjunction was located. The candidate is authored here; it is not a named affirmative conjecture attributed to the sources. The bounded search does not certify the absence of unindexed work or validate every proof cited below.

[Lin, 2508.20970v3, §§3.1 and 4.2](https://arxiv.org/html/2508.20970v3#S4.SS2), states the customary excited-state exclusion and gives the \(1/N\) energy window and fixed-momentum scattering limit. Its massless stable-particle picture is an expectation in the proposed correspondence, not an independent theorem that settles the present question.

[Plefka–Waldron](https://arxiv.org/abs/hep-th/9801093), [Hasler–Hoppe](https://arxiv.org/html/hep-th/0206043v1), and [Lin–Yin](https://arxiv.org/html/1402.0055) supply asymptotic-state constructions, oscillator factorization, or ground-state asymptotics. They do not establish this all-rank massive branch and exact covariant scattering sector.

Significant Lorentz/soft-theorem work exists. [Tropper–Wang, 2303.14200](https://arxiv.org/html/2303.14200), relates soft theorems to eleven-dimensional scattering symmetry. [Herderschee–Maldacena, 2312.15111](https://arxiv.org/html/2312.15111), uses explicit assumptions on a smooth large-N amplitude limit and massless external particles. [Laurenzano–Wheater, 2510.15488v4](https://arxiv.org/html/2510.15488v4), proves soft factorization in the stated large-distance effective description. These results do not construct the proposed massive states or their exact wave operators.

The 2026 neighboring calculations also leave the target open: [Asano–Ishiki–Murayama, 2602.11667](https://arxiv.org/html/2602.11667), localizes a BFSS problem with special boundary conditions relevant to graviton three-point momentum dependence; [Guevara–Lupsasca–Maldacena–Strominger, 2608.25239](https://arxiv.org/html/2608.25239), obtains protected single-minus graviton amplitudes using a BPS index. Neither settles this unprotected massive multiplet in general channel kinematics.

The [pinned October 5 SU(2) positive-eigenvalue announcement](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Positive-eigenvalues-of-the-relative-SU-2-BFSS-Hamiltonian-October-5-2026/positive-eigenvalues-relative-su2-bfss.pdf) and the zero-mode claim tracked in [#4](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/04-bfss-ground-state.md) are not premises or contribution baselines here. Even if correct, they do not give the required all-rank branch, absolute residue or scattering limit.

## Current significance

**Pure theoretical physics: Tier 1, lower.** This primary rating concerns an affirmative answer. The result would establish additional finite-mass stable particle content, with eleven-dimensional supersymmetry and covariant channel amplitudes, in a specified flat-space Matrix-theory scattering prescription. It would directly change the standard massless-only asymptotic particle picture. Unlike #70–71, the result includes the state, polarization and scattering obligations rather than receiving advance credit for an unspecified extension. The restricted sector and order of limits do not settle the whole BFSS/M-theory equivalence.

**Mathematics: Tier 2, upper.** The affirmative result combines exact embedded point spectrum at unbounded rank, a fixed supersymmetric polarization module and response limit, exact multichannel wave operators, and a covariant amplitude limit. The resulting common asymptotic Hilbert space is explicitly constructed from BFSS Gram limits. It does not include asymptotic completeness, a joint time/rank limit, or convergence of the complete microscopic operator algebra.

**Plausible range and confidence.** Affirmative physics: Tier 2 upper–Tier 1 upper, medium confidence. Affirmative mathematics: Tier 2 upper–Tier 1 lower, medium confidence. No † applies to the specified, audited formulation, and no ‡ applies: unverified announcements are not adopted as premises or contribution baselines.

**Negative outcomes require the failed clause to be identified.** A result excluding only this fixed probe-visible, all-rank benchmark while retaining the ordinary massless baseline can have physics Tier 3 upper / mathematics Tier 2 lower significance, with ranges through Tier 2 upper. A failure that instead establishes absence of threshold states, violation of a required physical symmetry, or a no-go for all admissible massive sectors could be far more important. The literal negation of the conjunction receives no automatic Tier 1 credit.

**Cross-field contribution.** Relates the spectral theory of supersymmetric matrix operators and exact many-body scattering to a finite-polarization relativistic particle sector obtained from concrete limiting amplitudes.

## Relation to BFSS falsification

An affirmative answer implies #71 and #70. It need not imply [#69](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/69-bfss-higher-rank-excited-states.md), which asks for unbounded positive point spectrum at every rank. It contradicts the original finite-rank no-extra-bound-states assertion and, in this same scattering prescription, the assertion that only the massless supergraviton multiplet supplies stable asymptotic particles.

It does **not**, by itself, refute unrestricted BFSS/M-theory equivalence. That additionally requires an independently justified M-theory exclusion of this massive sector, or an observable mismatch under the stipulated dictionary. Conversely, one need not prove the entire duality before refuting it: a controlled mismatch in one of its required observables would suffice. The distinction between a particle-content expectation and the core equivalence is explicit in the [research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/bfss-massive-sector-formulation-2026-10-10.md).
