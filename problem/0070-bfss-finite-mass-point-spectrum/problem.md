# 70. Finite-mass accumulation of the BFSS positive point spectrum

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-70) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Original admission record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-bfss-excited-states-research-2026-10-09.md) · [Current reassessment](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/bfss-probe-formulation-and-reassessment-2026-10-09.md)

Stable problem ID: 70. Formulation and open status reviewed 2026-10-09; current significance reassessed later that day. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Supported open.**

**Specified question.** For the canonical relative SU(N) BFSS operator $h_N$ fixed below, define its positive point spectrum by

$$
\mathcal P_N=\sigma_{\mathrm p}(h_N)\cap(0,\infty),\qquad
\mathcal A_N=\{2N\varepsilon:\varepsilon\in\mathcal P_N\}.
$$

Determine whether there exist strictly increasing integers $N_j\geq3$, numbers $\varepsilon_j\in\mathcal P_{N_j}$, and a number $\mu^2\in(0,\infty)$ such that

$$
2N_j\varepsilon_j\longrightarrow\mu^2.
$$

Membership in $\mathcal P_N$ means that there exists $\Psi\in D(h_N)$ with $\|\Psi\|=1$ and $h_N\Psi=\varepsilon\Psi$. Thus the question concerns exact square-integrable eigenvectors, including eigenvalues embedded in the essential spectrum. Each $\mathcal P_N$ is allowed to be empty. No common Hilbert space, identification of eigenvectors at different ranks, or preferred ordering of eigenvalues is assumed.

**Canonical operator and domain.** This is exactly the $g=1$ operator of [#4](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/04-bfss-ground-state.md), renamed $h_N$ to distinguish dimensionless eigenvalues from physical energies. For each $N$, set $d_N=N^2-1$, choose traceless Hermitian generators with $\operatorname{Tr}(t^at^b)=\delta_{ab}$, and an irreducible complex Clifford module $F_N\cong\mathbb C^{2^{8d_N}}$ with Hermitian generators obeying $\{\psi_\alpha^a,\psi_\beta^b\}=\delta_{\alpha\beta}\delta_{ab}$. Put $X_I=x_I^at^a$, $P_I=-i\partial_{x_I^a}t^a$, and $\psi_\alpha=\psi_\alpha^at^a$. Here $I=1,\ldots,9$ and $\alpha=1,\ldots,16$; the real symmetric gamma matrices satisfy $\{\Gamma^I,\Gamma^J\}=2\delta_{IJ}$. On

$$
\mathcal H_N=[L^2(\mathbb R^{9d_N})\otimes F_N]^{SU(N)},
$$

$h_N$ is the self-adjoint closure of

$$
\frac12\operatorname{Tr}\!\left(
\sum_I P_I^2-\frac12\sum_{I,J}[X_I,X_J]^2
-\sum_{I,\alpha,\beta}\psi_\alpha\Gamma^I_{\alpha\beta}[X_I,\psi_\beta]
\right)
$$

on $[C_c^\infty(\mathbb R^{9d_N})\otimes F_N]^{SU(N)}$. The gauge action is simultaneous adjoint action on the coordinates and its induced action on $F_N$. This includes all Spin(9) types and both fermion parities; it removes the free U(1) center of mass. There is no mass deformation, finite box, boundary condition at the commuting valleys, truncation, additive energy shift, or rank-dependent rescaling. Essential self-adjointness fixes the realization; see [Lundholm's thesis, Theorem 3.1](https://kth.diva-portal.org/smash/get/diva2%3A319330/FULLTEXT01.pdf) and the operator audit in #4.

**Mass normalization.** After the usual canonical rescaling of matrices, the Hamiltonian with Yang–Mills coupling $g_{\mathrm{YM}}$ obeys

$$
H_{\mathrm{rel}}^{(N)}=(g_{\mathrm{YM}}^2)^{1/3}h_N
=\frac{R_-}{\ell_*^2}h_N.
$$

The second equality defines the fixed length convention $\ell_*$. With $p^+=N/R_-$ and zero transverse center-of-mass momentum, light-cone kinematics gives

$$
(M_N\ell_*)^2=2N\varepsilon_N.
$$

For comparison, [Lin, arXiv:2508.20970v3, §3, equations (55)–(57), and §4.2, equations (86)–(89)](https://arxiv.org/html/2508.20970v3#S4.SS2), uses $R_-/\ell_p^2=(4\pi^2g_{\mathrm{YM}}^2)^{1/3}$. Consequently $\ell_*=(4\pi^2)^{1/6}\ell_p$ and $(M_N\ell_p)^2=2N\varepsilon_N/(4\pi^2)^{1/3}$ in that convention. A fixed positive conversion factor changes the limiting mass value, but cannot change the existence question. In 't Hooft units $\lambda=g_{\mathrm{YM}}^2N$, the same branch has $E/\lambda^{1/3}=N^{-1/3}\varepsilon_N=O(N^{-4/3})$. An ordinary fixed-$\lambda$ planar limit alone does not supply the scattering or particle interpretation. The exact identity above uses light-cone momentum and Hamiltonian conventions. Lin's equation (88) instead expands the energy above extremality on a spacelike circle at large boost; it must not be read as an exact finite-boost mass identity.

**Precision A.** The operator, positive point spectrum, rank quantifier, and strictly positive finite accumulation criterion are fixed. Existence of eigenvectors is a conclusion, not an unlisted assumption. The spectral question requires no prior ground-state theorem and no choice of large-rank observables.

**Scope: candidate formalization; subproblem.** This is a newly isolated spectral diagnostic of possible additional massive states in Matrix theory, rather than a named conjecture with an agreed affirmative answer. It addresses the energy scaling of exact finite-rank bound states. The corresponding stable-particle question additionally needs the physical-survival data discussed below. The higher-rank existence question [#69](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/69-bfss-higher-rank-excited-states.md) concerns whether positive point spectrum is unbounded at each rank; neither that result nor its SU(2) analogue supplies the accumulation criterion here. The zero-energy target #4 and the regulated thermodynamic limit [#21](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/21-bfss-low-temperature-energy.md) also have different conclusions.

**Existing baseline, checked 2026-10-09.** [Banks–Fischler–Shenker–Susskind, hep-th/9610043v3, center-of-mass separation in §4](https://arxiv.org/html/hep-th/9610043v3), motivates the absence of extra normalizable bound states in its Matrix-theory particle picture; this is not a proof of positive point-spectrum exclusion. [Lin v3, §3.1](https://arxiv.org/html/2508.20970v3#S3.SS1), still describes the finite-rank spectrum in terms of physical beliefs. The October 2026 [SU(2) announcement, Theorem 1.1](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Positive-eigenvalues-of-the-relative-SU-2-BFSS-Hamiltonian-October-5-2026/positive-eigenvalues-relative-su2-bfss.pdf), claims an unbounded sequence of positive eigenvalues at rank two. Its proof has not been independently certified here. Even if correct, its fixed-rank conclusion gives no sequence of positive eigenvalues at unbounded rank and no $1/N$ energy control. This dossier assumes neither that claim nor the separate all-rank zero-energy announcement.

**Pure theoretical physics: Tier 2, upper.** The displayed primary assessment concerns an affirmative answer. Exact positive-energy bound states would enter the finite invariant-mass window relevant to Matrix theory, excluding the explanation that all such states simply become infinitely heavy. This is a substantial challenge to the expected particle-content picture even before an asymptotic-particle construction. [Lin v3, §4.2, equations (83)–(86)](https://arxiv.org/html/2508.20970v3#S4.SS2), ties the standard scattering formulation to massless stable particles and the same $1/N$ energy scale. The result still does not identify a surviving particle or refute the complete duality. A negative answer retains **Tier 2 (subdivision unresolved)**: it supplies uniform massive-window exclusion across all rotation sectors and energy levels, but leaves massless accumulation and other large-N mechanisms open. The [reassessment record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/bfss-probe-formulation-and-reassessment-2026-10-09.md) preserves the earlier symmetric rating and explains the changed calibration.

**Mathematics: Tier 2, upper.** Either answer controls a rank-dependent spectral accumulation problem for noncompact supersymmetric matrix Schrödinger operators. The affirmative result combines exact eigenstate existence with controlled energies along unbounded rank; the negative result excludes embedded eigenvalues in every shrinking positive $1/N$ window. Neither outcome includes a complete spectral classification, resolvent convergence, or asymptotic completeness theorem.

**Cross-field contribution.** Relates point-spectrum estimates in changing-dimensional operator families to a specified light-cone invariant-mass scale. This is a rigorous spectral diagnostic with a kinematic physical interpretation; a spacetime particle correspondence remains additional work.

**Plausible range and confidence.** Physics: affirmative Tier 2 upper–Tier 1 lower, medium confidence; negative Tier 2 lower–upper, medium confidence. Mathematics: either answer Tier 2 lower–upper, medium confidence. These ratings do not condition on the SU(2) announcement, and do not count its possible discovery again.

## Well-posedness and open-status check

**Verdict: PASS for the specified candidate formulation; supported open.** The exact negation of the displayed existence claim is the massive-window exclusion statement

$$
\forall\,0<a<b<\infty\quad\exists N_0(a,b)\quad
\forall N\geq N_0(a,b):\quad
\mathcal A_N\cap[a,b]=\varnothing.
$$

To check the equivalence, failure of exclusion supplies elements of one compact window at arbitrarily large ranks; a subsequence converges inside that window. Conversely, a strictly positive finite limit eventually belongs to some such window. This remains valid if $\mathcal P_N$ is empty for many ranks or has no smallest element.

The stronger **uniform mass-escape** statement replaces $[a,b]$ by $(0,\Lambda]$ for every $\Lambda>0$. Equivalently, $\inf\mathcal A_N\to+\infty$, with $\inf\varnothing=+\infty$. It also excludes mass-zero accumulation and is therefore stronger than the negative answer to the main question. A positive energy branch could instead satisfy $2N\varepsilon_N\to0$. These are extensions within this dossier, not separate atlas entries. Taking the infimum of the full positive spectrum would lose the point-spectrum question because of the scattering continuum.

The all-rank existence of arbitrarily high positive eigenvalues in #69 would not place any of them at order $1/N$. Conversely, an affirmative answer here requires a sequence of ranks, not the all-rank unbounded towers demanded by #69. These implications distinguish the two admitted questions. The existence of a scattering continuum also does not settle the issue: a spectral-set statement alone does not exclude embedded point spectrum.

**Open-status audit.** The bounded primary-source search through **2026-10-09** covered BFSS positive-energy and embedded eigenvalues, normalizable excited states, higher-rank SU(N)/SU(3) extensions, and large-$N$ finite-mass scaling. The original BFSS paper and Lin v3 provide the motivation and expected scaling, not a theorem determining this accumulation set. The inspected October SU(2) announcement only treats $N=2$. The separate zero-energy announcement cannot control the positive point spectrum. No matching affirmative construction or uniform massive-window exclusion theorem was located.

Several nearby results do not close the question. [Danielsson–Ferretti–Sundborg, hep-th/9603081v2, §§3–5](https://arxiv.org/html/hep-th/9603081v2), discusses excited configurations in a Born–Oppenheimer approximation and possible metastability; such states need not be exact eigenvectors of the full operator. [Dias–Santos, arXiv:2510.07379v1, abstract and §§4–6](https://arxiv.org/html/2510.07379v1), studies localized and nonuniform thermal phases through supergravity. Its use of localized states does not construct the exact finite-rank point eigenvalues required here. Index counts of zero modes, mass-deformed or bosonic matrix spectra, numerical finite-cutoff levels, and long-lived resonances likewise have insufficient scope. This audit checks formulation and source coverage; it is not an independent proof audit of every cited result or a certificate against unindexed work.

## Fixed-probe refinement and physical-survival extension

**Independently tracked subproblem: [#71](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/71-bfss-quadrupole-point-spectrum.md).** The [subproblem register](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/subproblems.md#problem-71) preserves that refinement's own proposition, ratings and audits. This parent row still asks only the finite-mass point-spectrum question stated above; the reference zero modes and fixed-response requirement of #71 are not added to it. The [consolidation record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/bfss-target-consolidation-2026-10-10.md) explains the three-main-target, four-proposition organization of #69–72.

The [quadrupole-response refinement #71](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/71-bfss-quadrupole-point-spectrum.md) now supplies an A-grade version of the previously unspecified probe test. It fixes a bounded matrix-density operator, its Fourier momentum and angular projection, its normalization, and a nonvanishing singleton spectral weight. It also fixes the Spin(9) type to the 44-dimensional symmetric-traceless representation. The zero-mode reference state required there is an explicit part of that question's affirmative witness, not a premise of this question.

The implication is #71 affirmative ⇒ #70 affirmative. A negative answer to that one probe test does not exclude this broader spectral target: states can occur in other channels or have vanishing transition weight. No spatial bound on the raw matrix radius is imposed.

**Specified stable-particle completion — #72.** The [covariant massive-sector question](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/72-bfss-massive-asymptotic-sector.md) now fixes one sufficient completion: an all-rank branch and common full polarization module, actual matrix-block wave operators, and an eleven-dimensional covariant amplitude limit with scattering time taken to infinity before rank and radius. Its accompanying definitions turn the former B-grade extension into a separate A-grade candidate question. They are not assertions that the structures exist.

An affirmative answer to #72 implies #71 and this question. The converse is not established. In particular, the fixed Spin(9) component is not an entire massive Spin(10) multiplet, and the off-shell response does not by itself supply scattering covariance. The completion uses a deliberately stronger, specified benchmark; it does not characterize every possible stable particle or raise the ratings of the present spectral statement.
