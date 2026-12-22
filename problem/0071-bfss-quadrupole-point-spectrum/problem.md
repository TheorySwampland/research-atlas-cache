# 71. Finite-mass point-spectrum weight in the BFSS quadrupole response

[Subproblem register](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/subproblems.md#problem-71) · [Main-table location](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-71) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Formulation and reassessment record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/bfss-probe-formulation-and-reassessment-2026-10-09.md)

Stable problem ID: 71. Formulated and audited 2026-10-09. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Supported open.**

**Parent problem: [#70](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/70-bfss-finite-mass-point-spectrum.md).** This is an active, independently numbered subproblem, following the [2026-10-10 consolidation](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/bfss-target-consolidation-2026-10-10.md). Its proposition, ratings and completed audits are retained; it is no longer a separately ranked main-table row.

## Specified question

Use exactly the canonical, undeformed, relative, gauge-singlet SU(N) Hamiltonian \(h_N\), Hilbert space \(\mathcal H_N\), independent coordinates \(X_I\), Clifford module, gamma matrices, invariant compactly supported smooth core and self-adjoint closure fixed in [#70](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/70-bfss-finite-mass-point-spectrum.md). Equivalently, this is the \(g=1\) operator of [#4](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/04-bfss-ground-state.md). All operators below act on that full physical Hilbert space. There is no box, mass deformation, oscillator cutoff, or energy shift.

Let \(U_N\) be the usual Spin(9) action rotating the nine matrices and the sixteen-component fermions. Define the closed subspace
\[
\mathcal G_N=\ker h_N\cap\{\Omega:U_N(g)\Omega=\Omega\text{ for every }g\in\operatorname{Spin}(9)\}.
\]
It is permitted to be zero. Existence of a normalized vector in this subspace at the selected ranks will be part of the affirmative conclusion; no announced ground-state theorem or uniqueness assumption is imposed.

Let \(d\omega\) be the rotation-invariant probability measure on \(S^8\). Choose any real orthonormal basis \(Y_1,\ldots,Y_{44}\) of its degree-two spherical harmonics, with
\(\int Y_aY_b\,d\omega=\delta_{ab}\). Define bounded Hermitian multiplication operators, acting trivially on the fermions,
\[
D_N(n;X)=\frac1N\operatorname{Tr}\cos\!\left(\sum_{I=1}^{9}n_I X_I\right),
\qquad
O_{a,N}=\int_{S^8}Y_a(n)D_N(n;X)\,d\omega(n).
\]
The radial Fourier momentum is exactly one in the dimensionless coordinates of #70. No momentum, harmonic degree, normalization, or probe is fitted to the sought eigenstate. The cosine selects the real even part of the matrix density; its degree-two projection equals that of the complex exponential.

For \(\varepsilon>0\) let \(P_N(\varepsilon)=\mathbf1_{\{\varepsilon\}}(h_N)\), the singleton spectral projector, and for a unit \(\Omega\in\mathcal G_N\) set
\[
W_N(\varepsilon;\Omega)=
\sum_{a=1}^{44}\|P_N(\varepsilon)O_{a,N}\Omega\|^2.
\]
This definition also applies when \(\varepsilon\) is not an eigenvalue, in which case the weight is zero.

**Determine whether there exist strictly increasing integers \(N_j\ge3\), unit vectors \(\Omega_j\in\mathcal G_{N_j}\), positive numbers \(\varepsilon_j\), and constants \(\mu^2>0\) and \(z>0\), independent of \(j\), such that**
\[
\boxed{\quad
2N_j\varepsilon_j\longrightarrow\mu^2,
\qquad
W_{N_j}(\varepsilon_j;\Omega_j)\ge z
\quad\text{for every }j.
\quad}
\]

A nonzero singleton weight certifies an exact positive-energy eigenvector in \(D(h_N)\), rather than a narrow continuum band or a resonance. Rotation covariance and the singlet property of \(\Omega_j\) put every vector \(P_N(\varepsilon)O_{a,N}\Omega_j\) in the fixed symmetric-traceless rank-two, **44-dimensional Spin(9) type**. Thus the rotation labels cannot grow with N. This fixes one response channel; it does not require every component of the corresponding supersymmetry multiplet to transform as 44.

**Precision A.** The model, reference-state class, angular projection, Fourier momentum, absolute weight, rank sequence and limit are fixed. Changing the orthonormal harmonic basis mixes the 44 operators by a real orthogonal matrix and leaves \(W_N\) unchanged. Choosing a zero-energy reference vector does not permit choosing the unknown positive-energy eigenvector as the probe. If the zero-energy space is one-dimensional, its phase has no effect; if it is larger, the existential reference-state quantifier remains explicit.

**Scope: candidate formalization; fixed-probe spectral subproblem.** This is an atlas-authored determination question motivated by the proposed stable-particle direction, not a named affirmative conjecture in the literature. An affirmative answer implies [#70](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/70-bfss-finite-mass-point-spectrum.md), with additional response and rotation information. The converse is not asserted. The complete stable-particle question remains the separately identified extension below.

## Probe calibration and direct consequences

The probe uses the standard matrix prescription for longitudinal-momentum density. [Dasgupta–Nicolai–Plefka, hep-th/0003280v2, equations (3.9) and (5.4)](https://arxiv.org/html/hep-th/0003280v2), gives the exponential longitudinal graviton vertex and its \(N^{-1}\operatorname{STr}\) matrix regularization. [Taylor–Van Raamsdonk, hep-th/9812239v3, §3.6](https://arxiv.org/html/hep-th/9812239v3), fixes \(T^{++}=N/R_-\) at zero momentum. The normalized exponential is therefore the corresponding density per total longitudinal momentum in this prescription. The bounded finite-momentum operator, rather than a polynomial expansion of it, is the exact definition of this candidate.

In #70's length convention, physical transverse matrix coordinates are \(Y_I=\ell_*X_I\). The chosen Fourier magnitude is \(1/\ell_*\), independent of N. Dividing by N divides out the total longitudinal momentum; there is **no division by** \(\|O_{a,N}\Omega\|\), a susceptibility, or the unknown residue. Such a division could conceal a physically vanishing response.

The free center of mass has already been removed. Restoring it multiplies the Fourier density by its center-of-mass plane-wave factor. At initial zero transverse momentum it adds the known recoil energy \(q_\perp^2/(2p^+)\). The variable \(2N\varepsilon\) measures the internal mass square in \(\ell_*\) units after that recoil is removed, not the total excitation frequency including recoil.

This is a **specified background-response diagnostic**. A real nonzero transverse momentum with zero longitudinal transfer is an off-shell source configuration, not a real on-shell emitted graviton. The source vertex construction also leaves quantum composite-operator and boost-covariance issues for the full physical dictionary. The mathematical operator here is fixed and bounded; its use does not certify a complete nonperturbative graviton vertex or scattering amplitude.

Several exact bounds check that the normalization is meaningful. Bessel's inequality on \(S^8\) gives pointwise
\[
\sum_a|O_{a,N}(X)|^2\le1,\qquad
\sum_a|\nabla O_{a,N}(X)|^2\le\frac1N .
\]
For the derivative bound, differentiate the trace cosine and use the completeness relation for the traceless generators:
\[
\sum_b|\operatorname{Tr}(t^b\sin A)|^2
=\operatorname{Tr}\sin^2A-\frac1N(\operatorname{Tr}\sin A)^2\le N.
\]
The gradient includes all independent matrix coordinates. For a normalized zero mode, the Hamiltonian quadratic form \(q_N[\phi]=\|h_N^{1/2}\phi\|^2\), equivalently its supercharge form, consequently obeys
\[
\sum_a q_N[O_{a,N}\Omega]
=\frac12\int\sum_a|\nabla O_{a,N}(X)|^2\|\Omega(X)\|^2\,dX
\le\frac1{2N}.
\]
Bounded multiplication with bounded derivative preserves the form domain; the zero mode is annihilated by the supercharges. Thus the identity does not require separate finite expectations of kinetic and potential energy. These are elementary consequences of the fixed model and probe, not claims quoted from the current papers.

In particular,
\[
0\le W_N(\varepsilon;\Omega)\le1,\qquad
(2N\varepsilon)W_N(\varepsilon;\Omega)\le1.
\]
The proposed branch is compatible with this sum rule; it must satisfy \(\mu^2z\le1\). The bound neither constructs the branch nor rules it out.

More directly, the positive response measures
\[
\nu_N(B)=\sum_a\langle O_{a,N}\Omega,
  \mathbf1_B(2Nh_N)O_{a,N}\Omega\rangle,\qquad B\subset[0,\infty),
\]
have total mass at most one and first moment at most one. They are uniformly tight. On an affirmative branch they admit subsequential weak limits with an atom of weight at least \(z\) at \(\mu^2\). Unlike an arbitrary atom obtained by taking a continuum limit, this atom is explicitly inherited from exact finite-N point spectrum. This persistent line in a fixed response is the additional conclusion beyond #70.

## Canonical rotation-space identification on an affirmative branch

The following is a consequence of the specified statement, not an additional open problem. Fix an affirmative witness and write
\[
v_{a,N}=P_N(\varepsilon_N)O_{a,N}\Omega_N,
\qquad W_N=\sum_{a=1}^{44}\|v_{a,N}\|^2
\]
at its selected ranks. The spectral projector commutes with the actual Spin(9) action because the self-adjoint Hamiltonian is rotation invariant. The reference vector is a singlet, and the angular projection makes \(a\mapsto v_{a,N}\) an intertwiner from the complexified irreducible degree-two harmonic representation \(V_{44}\) to \(\mathcal H_N\). Its Gram operator therefore commutes with that irreducible representation. Schur's lemma and its trace give
\[
\langle v_{a,N},v_{b,N}\rangle
=\frac{W_N}{44}\delta_{ab}.
\]
Consequently
\[
J_N:V_{44}\longrightarrow\mathcal H_N,
\qquad J_Ne_a=\sqrt{\frac{44}{W_N}}v_{a,N},
\]
is an exact Spin(9)-equivariant isometry and obeys
\[
h_NJ_N=\varepsilon_NJ_N,
\qquad
\|(2Nh_N)J_N-J_N\mu^2\mathbf1_{44}\|
=|2N\varepsilon_N-\mu^2|\longrightarrow0.
\]
The norm is the operator norm from the fixed finite-dimensional space \(V_{44}\). Equivalently, for every finite \(T\), the internal dynamics satisfies
\[
\sup_{|t|\le T}
\|e^{-it2Nh_N}J_N-J_Ne^{-it\mu^2}\|\longrightarrow0.
\]

The word “canonical” here means determined by the chosen ground-state witness and the fixed probe; neither uniqueness of that witness nor a preferred phase across ranks is asserted. A change of harmonic basis only changes coordinates on \(V_{44}\). Normalizing the state vectors in \(J_N\) does not replace or weaken the independently required **absolute** response bound \(W_N\ge z\). Thus #71 already identifies a common rotation space and its scaled internal dynamics along its affirmative rank sequence. It does not identify a complete large-N observable algebra.

## Well-posedness and open-status check

**Verdict: PASS for the specified candidate formulation; supported open through 2026-10-09.**

The bounded probe avoids extra domain or high-moment assumptions on the threshold wavefunction. It preserves gauge invariance. Its angular projection enforces the fixed rotation type directly, and the absolute weight prevents a vanishing total response from being rescaled to one. Ground-state existence at the selected ranks is a conclusion. The original operator realization is unchanged.

For an exact negative alternative, define
\[
S_N([a,b])=\sup_{\substack{\Omega\in\mathcal G_N,\ \|\Omega\|=1\\
                             \varepsilon>0,\ 2N\varepsilon\in[a,b]}}
W_N(\varepsilon;\Omega),
\]
with \(S_N=0\) if \(\mathcal G_N=\{0\}\). The negation is
\[
\forall\,0<a<b<\infty:\qquad S_N([a,b])\longrightarrow0 .
\]
Failure of this condition yields a subsequence with a common positive weight and energies in one compact positive interval; compactness supplies a mass limit. Supremum attainment is unnecessary because one can reduce the positive weight threshold. A negative result can also arise from absence of the required zero modes, which would have separate physical significance.

The literature audit checked BFSS density and stress-tensor correlators, normalizable excited states, embedded eigenvalues, finite-N residues, large-N spectral functions, and the Matrix-theory energy window. [Hanada–Nishimura–Sekino–Yoneya, 1108.5153v3, §3.3, §4 and Appendix A](https://arxiv.org/html/1108.5153v3), studies polynomial \(T^{++}_\ell\) correlators, numerical power laws and spectral representations. Its polynomial quadrupole also raises infrared Fourier-transform issues. It does not prove or exclude this bounded finite-momentum singleton weight in the \(2Nh_N\) limit. The earlier [0911.1623](https://arxiv.org/abs/0911.1623) provides numerical correlation-function evidence, not an exact atom theorem.

[Lin, 2508.20970v3, §§3.1 and 4.2](https://arxiv.org/html/2508.20970v3), distinguishes the expected finite-N spectrum from the Matrix-theory scattering regime. The standard planar limit does not automatically control this fixed-Planck-wavelength, \(1/N\)-energy question. The [October 5 SU(2) announcement, Theorem 1.1](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Positive-eigenvalues-of-the-relative-SU-2-BFSS-Hamiltonian-October-5-2026/positive-eigenvalues-relative-su2-bfss.pdf), gives no unbounded-rank branch or fixed-44 transition residue even if correct. The zero-energy claim tracked in #4 does not establish the response. Neither announcement is assumed here.

No matching affirmative theorem or uniform exclusion of the specified residues was located. “Supported open” is a bounded source assessment of this exact candidate, not an exhaustive proof search. A smooth numerical spectral density, an approximate quasinormal mode, or an atom formed solely from continuum states would not decide it.

## Current significance and particle interpretation

**Pure theoretical physics: Tier 2, upper.** The displayed rating concerns an affirmative answer. It would produce a finite-mass spectral line with nonvanishing absolute weight in a prescribed gravitational density response and a fixed rotation type. This closes concrete escape routes left by #70 and creates direct tension with the standard particle-content picture in the relevant Matrix-theory regime. It does not yet construct an on-shell scattering channel or an eleven-dimensional particle representation.

**Mathematics: Tier 2, upper.** The affirmative statement combines embedded point spectrum in a shrinking energy window with uniform transition-weight control across changing-rank supersymmetric operators. The resulting atomic response limit carries more information than energy accumulation alone. Complete spectral classification or operator convergence is not included.

**Negative outcome.** Exclusion confined to this fixed response, while retaining the zero-mode baseline, is assessed as physics Tier 3 upper and mathematics Tier 2 lower. It may reflect the chosen momentum, angular channel, or vanishing transition weights; it does not exclude #70 or particles in other channels. A negative theorem that instead excludes threshold states must be reassessed for that additional content.

**Plausible range and confidence.** Affirmative physics: Tier 2 upper–Tier 1 lower, medium confidence; affirmative mathematics: Tier 2 lower–upper, medium confidence. Response-specific negative physics: Tier 3 upper–Tier 2 lower, medium confidence; mathematics: Tier 3 upper–Tier 2 upper, medium confidence. No ‡ applies: neither announced proof is a premise or adopted contribution baseline.

**Cross-field contribution.** Converts a fixed matrix-current response into an operator statement about exact point-spectrum weights and a controlled atomic limit. Its gravitational motivation is source-backed; a full spacetime particle correspondence is an additional conclusion to establish.

**Specified stable-particle completion — #72.** The [covariant massive-sector question](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/72-bfss-massive-asymptotic-sector.md) fixes the formerly B-grade completion as a separate A-grade candidate. It adds an all-rank branch, a common full supersymmetric polarization module containing the probe-selected 44, geometric matrix-block wave operators, and a covariant amplitude limit in the stated order. The massive little group is Spin(10); the 44 copy alone is not a massive multiplet. A nonzero off-shell response also does not substitute for an on-shell coupling theorem.

An affirmative #72 implies this question and #70, while the reverse implication is not established. The Schur-lemma construction above already supplies a physical, probe-selected common rotation subspace; it does not supply the remaining full-multiplet and scattering conditions. #72 receives its own stronger affirmative assessment. Those consequences are not credited as established by the present diagnostic, whose formulation and ratings remain unchanged.

A new stable massive sector would challenge the usual particle-content picture in the same limit. Refuting the full BFSS correspondence additionally requires an independent M-theory exclusion or a controlled observable mismatch; equality restricted to supergraviton amplitudes alone need not exclude additional particle content.
