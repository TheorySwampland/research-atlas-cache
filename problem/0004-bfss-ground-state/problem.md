# 4. Unique L² zero-energy state of SU(N) BFSS for every N

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-4) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Stable problem ID: 4. Formulation reviewed 2026-09-29; release scope checked 2026-10-07. **Well-posedness: Pass after clarification. Precision: A. Open status: Claimed resolved; verification pending.**

## Release update of 2026-10-07

**Current disposition: claimed resolved; verification pending.** [Theorem 1.1, pp. 2–3](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/paper.pdf), claims exactly one L² zero-energy state for every finite N ≥ 2 in the undeformed relative SU(N) model on full configuration space. The supercharge-form realization matches this dossier's self-adjoint closure; §7.4 claims an unsigned existence-and-uniqueness count. This is a full-scope claim, not just a formal index or a valley boundary problem. The all-cluster estimates and limiting argument have not been independently certified here. No family-level Lean proof is documented in the inspected release catalog. The dossier moves to the [verification register](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/announced-resolutions.md#problem-4); the original proposition and ratings are unchanged.

[Full release review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/openai-mathematics-release-review-2026-10-07.md).

**Specified proposition.** For each integer \(N\ge2\), put \(d_N=N^2-1\), choose traceless Hermitian generators \(t^a\) with \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), and let \(F_N\cong\mathbb C^{2^{8d_N}}\) be the irreducible complex Clifford module with Hermitian generators \(\{\psi_\alpha^a,\psi_\beta^b\}=\delta_{\alpha\beta}\delta_{ab}\), \(1\le\alpha,\beta\le16\). Set \(X_I=x_I^at^a\), \(P_I=-i\partial_{x_I^a}t^a\), and \(\psi_\alpha=\psi_\alpha^at^a\), for \(1\le I\le9\). Fix real symmetric \(16\times16\) matrices \(\Gamma^I\) with \(\{\Gamma^I,\Gamma^J\}=2\delta_{IJ}\). On \(\mathcal H_N=[L^2(\mathbb R^{9d_N})\otimes F_N]^{SU(N)}\), let \(H_N\) be the self-adjoint closure of
\[
\frac12\operatorname{Tr}\!\left(\sum_I P_I^2-\frac12\sum_{I,J}[X_I,X_J]^2-\sum_{I,\alpha,\beta}\psi_\alpha\Gamma^I_{\alpha\beta}[X_I,\psi_\beta]\right)
\]
initially defined on \([C_c^\infty(\mathbb R^{9d_N})\otimes F_N]^{SU(N)}\). The gauge action is the simultaneous adjoint action on bosonic coordinates and its induced action on the Clifford module. Prove \(\dim_{\mathbb C}\ker H_N=1\) for every \(N\ge2\). This is the center-of-mass-removed model at \(g=1\), with no additive energy shift.

**Precision A.** The independent \(\mathfrak{su}(N)\) coordinates, Clifford representation, gauge-singlet Hilbert space, operator core and self-adjoint closure are now explicit. Essential self-adjointness is established, so selecting the closure adds no boundary-condition choice. The claim quantifies over every finite \(N\ge2\); square-integrability and one-dimensionality of the zero-energy eigenspace are the conclusions. Changes of orthonormal basis or equivalent gamma-matrix representation do not alter the proposition.

**Scope: subproblem.** A fixed model and a necessary spectral condition for Matrix theory.

**Baseline before the October 2026 release.** The canonical operator realization is established; [Lundholm's 2010 thesis, Theorem 3.1 and Conjecture 3.5](https://kth.diva-portal.org/smash/get/diva2%3A319330/FULLTEXT01.pdf), separates that fact from the still-conjectural threshold ground state. [Lin–Zheng, §1.1, v3 dated 27 August 2025](https://arxiv.org/html/2410.14647v3), continues to describe a unique normalizable state as argued rather than proved, and obtains bootstrap bounds. [Boulton–García del Moral–Restuccia, 1 February 2021](https://arxiv.org/abs/2102.00886), treats unbounded valley regions with boundary conditions, not the complete configuration-space theorem. Targeted primary-source searches through 29 September 2026 found no full proof or refutation.

**Pure theoretical physics: Tier 2 (subdivision unresolved).** Promotes the bound-state structure required by Matrix theory from strong evidence to a controlled spectral fact. This is substantive consistency information, but provides no additional scattering or thermodynamic data; the Tier 2 subdivision remains uncertain.

**Mathematics: Tier 2, upper.** Uniform existence and uniqueness of a threshold eigenstate for noncompact supersymmetric matrix Schrödinger operators at all N is a direct spectral-theory result.

**Cross-field contribution.** Turns a single-particle/D0 bound-state prediction into an operator spectral problem.

**Limits.** Excludes an explicit wavefunction, the large-N limit, eleven-dimensional Lorentz symmetry, scattering, and full equivalence to M-theory.

**Plausible range and confidence.** Physics: Tier 2 lower–upper, medium. Mathematics: Tier 2 lower–upper, medium.

## Earlier well-posedness and open-status check of 2026-09-29

This dated assessment is preserved as history. Its open-status conclusion is superseded by the release update above.

**Verdict: PASS after clarification; precision A.** The original reference to the standard self-adjoint BFSS operator was defensible, but an independently readable dossier should identify its core. The replacement uses independent traceless matrix coordinates, an irreducible Clifford module, and the invariant compactly supported smooth core. [Lundholm's 2010 thesis, Theorem 3.1](https://kth.diva-portal.org/smash/get/diva2%3A319330/FULLTEXT01.pdf), establishes essential self-adjointness; its Conjecture 3.5 separately states the ground-state assertion. There is consequently no hidden choice of boundary conditions at the commuting valleys. The noncompact configuration space remains the entire Euclidean space of traceless matrices.

The explicit basis also avoids a finite-N normalization trap. [Lin–Zheng, v3, §1.1, equations (2)–(3), dated 27 August 2025](https://arxiv.org/html/2410.14647v3), says the matrices are traceless but prints matrix-entry canonical relations without the traceless projector. In independent coordinates the algebra is unambiguous; if written in matrix indices, the bosonic relation contains \(\delta_{il}\delta_{jk}-N^{-1}\delta_{ij}\delta_{kl}\). The Hamiltonian itself is taken with their equation (3) convention and \(g=1\). Its positive overall coupling scale does not affect the kernel, whereas an additive energy shift would; none is allowed. The SU(N) condition removes the free U(1) center. One should not count the center-of-mass supermultiplet's polarizations in the claimed one-dimensional kernel.

The quantifier is every integer \(N\ge2\), and the conclusion includes both existence and uniqueness of an actual normalizable state at zero energy. Formal solutions, an index calculation requiring uncontrolled continuum boundary terms, or large-N moment constraints do not by themselves establish it. The finite-N threshold spectral statement is narrower than construction of Matrix-theory scattering or proof of the full M-theory correspondence.

Status was checked through **29 September 2026**, using searches for BFSS normalizable ground-state proofs, uniqueness, and 2025–2026 results. The latest verified Lin–Zheng revision still treats the state as argued. A potentially misleading title is [Boulton–García del Moral–Restuccia, 1 February 2021](https://arxiv.org/abs/2102.00886): its existence result is on specified unbounded valley regions with boundary data, not a globally glued state on full configuration space. The recent [high-precision multi-matrix bootstrap paper](https://arxiv.org/abs/2507.21007) concerns bosonic models and does not supply this theorem. No complete resolution or counterexample was located. The remaining gap is the uniform-in-N, global L² existence-and-uniqueness theorem. Retain physics Tier 2 with unresolved subdivision and mathematics Tier 2 upper; the clarification changes neither scope nor rating.
