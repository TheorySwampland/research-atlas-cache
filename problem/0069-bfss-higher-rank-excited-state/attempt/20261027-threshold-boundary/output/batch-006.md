# Batch 006: complete atom visibility and exact Hermite residuals

Date: 2026-10-28. This continues the same attempt after [batch 005](batch-005.md), merged at [c0fa8ac24128526310d7b52267569fb16ca77839](https://github.com/TheorySwampland/research-atlas-cache/commit/c0fa8ac24128526310d7b52267569fb16ca77839). The read-only source main was checked and remains at `104716666422a5bb310d009b335baf713fea58a5`, source batch 108. Only this attempt is changed.

**The original higher-rank unbounded positive point-spectrum assertion remains unresolved.** This batch does not produce an eigenvalue or certify an eigenvalue-free interval. It changes the finite-dimensional observable so that an actual band eigenvector cannot evade detection merely by belonging to the directions discarded in batch 005.

## 1. A full physical frame with a uniform atomic gap

The [complete-frame note](../work/complete-hermite-atom-detector.md) assumes the inherited actual SU(3) first-moment estimate

\[
\|\langle X\rangle\psi\|\le C_M\|\psi\|,
\quad H_3\psi=e\psi,\quad0<e\le M.
\]

It includes all parities and rotation types; its numerical constant remains unknown. The original physical Yukawa matrices have the explicit coarse bound \(\|V_F(X)\|\le2688|X|\). Form localization therefore gives the oscillator budget

\[
\langle\psi,(-\Delta+|X|^2+1)\psi\rangle
\le K_M:=2M+5376C_M+C_M^2.
\]

Choose the **complete physical** Hermite projection \(P_n\) with
\(2n+75\ge4K_M\), retaining every Clifford component before exact gauge projection. Then every positive band eigenspace satisfies

\[
\boxed{\Pi_eP_n\Pi_e\ge\tfrac34\Pi_e.}
\]

For an orthonormal frame \(U_n\) of its range, every nonzero eigenvalue of the atomic Gram \(A_e=U_n^*\Pi_eU_n\) lies in \([3/4,1]\), and its rank is exactly the full physical eigenvalue multiplicity. This is a band-wide visibility statement, not a selected packet subspace. It is conditional on the unevaluated moment budget; no numerical cutoff is guessed.

The normalized full response

\[
R_\eta(E)=U_n^*\eta^2[(H_3-E)^2+\eta^2]^{-1}U_n
\]

converges monotonically in matrix order and in norm to \(A_E\) as \(\eta\downarrow0\). Thus its rank above the fixed threshold \(1/2\) eventually equals the physical multiplicity, a multiple of 256 at positive energy. Finite-height matrices themselves need not have supersymmetric rank divisibility.

The note derives rigorous one-height exclusion and multiplicity upper bounds, and a quadratic-response energy integral whose shrinking-height limit retains exactly squared atomic Grams while both continuous spectral types disappear. The finite-height buffered integral also provides a sufficient absence test without assuming a limiting absorption principle. These are proved criteria, not evaluated BFSS inequalities. Standard Poisson/Wiener-type spectral mechanisms are not presented as new general spectral theory.

## 2. The entire BFSS residual fits in four extra shells

The [full-residual note](../work/hermite-full-residual.md) proves, for every fixed rank and the complete physical Hamiltonian,

\[
\boxed{(1-P_{m+4})H_NP_m=0.}
\]

Kinetic terms have oscillator bandwidth two, the bosonic potential has bandwidth four, and the full Yukawa term has bandwidth one. Gauge projection preserves this identity. Therefore a global Hermite trial column of occupation at most m has an exactly finite **full** nonreal-resolvent residual in occupation at most m+4. A square compressed equation is insufficient; the rectangular output shells contain real physical error.

For \(X=U_mY\), the norm of

\[
(H_N-E-i\eta)X-U_n
\]

equals the norm of the corresponding rectangular residual matrix. If this is bounded by r and \(\|\eta X\|\le a\), the normalized response Gram error is at most \(2ar+r^2\), plus certified arithmetic error. This is a global-domain statement without an unestimated spatial boundary term. The finite physical Hermite span is an operator core, so the fixed-height least-squares residual tends to zero as the trial occupation grows. No uniform rate in height or practical complexity bound is claimed.

This resolves the *form* of the full-residual obligation from batch 005. It does not solve a large physical linear system or make its actual residual small.

## 3. An exact calculation in the original SU(3) operator

The executed script now includes an original-model calculation, separate from its small synthetic spectral tests. Let \(\Omega\) be the normalized 72-dimensional bosonic oscillator vacuum times the color-invariant vacuum of all 64 complex fermions. It is a physical gauge singlet and a global Schwartz vector. With the problem's exact normalization,

\[
\boxed{\langle H_3\rangle_\Omega=234,\qquad
\|H_3\Omega\|^2=60579,\qquad
\|(H_3-234)\Omega\|^2=5823.}
\]

The calculation checks all Gell-Mann commutators, all real spatial gamma anticommutators, the full Yukawa action by 128-Majorana bit arithmetic, and the Gaussian quartic moments. It also verifies a nonzero grade-four amplitude \(1/2\), proving that four output shells really are needed on the physical space.

The scalar compression onto this one trial vector has energy 234, but the full least-squares residual at \(234+i/16\) has squared norm \(1490688/1490689\). **This is not a BFSS eigenvalue certificate.** It is a concrete original-model check that retaining only a compressed energy would conceal a large residual.

## Verification and remaining work

[check-hermite-detector.py](../script/check-hermite-detector.py) was executed with `uv run --offline` and SymPy 1.14.0; [the exact output](hermite-detector-certificate.json) is retained. Its published script blob matches the executed local script, and the recorded output has the computed local blob. The separate rational four-atom/three-dimensional test checks response monotonicity, the exclusion algebra and the atomic integral; it is explicitly not a BFSS discretization.

The finite-frame visibility depends on the inherited moment theorem, whose constant and proof chain have not been independently certified here. The bandwidth identity and physical vacuum-column calculation depend only on the specified polynomial Hamiltonian and the checked normalization. No full detector matrix, numerical moment bound, actual good-energy interval, core-tail nonzero margin, or new higher-rank eigenvalue was computed.

The next substantive tasks are to make the uniform first-moment constant quantitative, construct tractable symmetry-adapted physical Hermite blocks, and obtain a certified full response bound or a genuine atom-persistence result. The earlier source-response and core/channel routes remain available. The new framework addresses the possibility that all atoms were hidden in discarded directions, but has not decided whether any such atom exists.
