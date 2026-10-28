# Quantitative charged-gap continuation

Date: 2026-10-28. Continue the same attempt after `597cef09ec054bf2f4c512d5fc1894035082e8be`. The initial remote-main snapshot was `d4674b2931b240ca0ecfbf37a0fdf85578e954a9`. The source BFSS main was read and remains `104716666422a5bb310d009b335baf713fea58a5`. Only this attempt is modified.

**The original all-rank unbounded positive point-spectrum question remains unresolved.** This continuation closes the previously unevaluated rate in the charged-child threshold and in the whole local fast-complement gap. It does not complete the full-parent higher-order remainder estimate or produce an eigenstate.

## 1. A quantitative classical estimate with the Gauss defect retained

The [charged-threshold proof](../work/su2-quantitative-charged-threshold.md) first removes a singularity that prevented a direct finite-scale semiclassical estimate. For arbitrary SU(2) classical positions and momenta, with angular skew parameters l_1>=l_2>=l_3 and the actual trace-normalized Gauss moment G, it proves

\[
\boxed{H_B\ge
\left(1-\frac{|G|^2}{4(l_2^2+l_3^2)}\right)_+^{2/3}F(l_1,l_2,l_3).}
\]

There is no exact Gauss-zero hypothesis. The derivation retains the antisymmetric part of X-transpose-P in the angular tail inequalities. Its error is divided by the second covariance eigenvalue, not the possibly vanishing third one. The zero-second-angular case has the trivial zero comparator.

Gaussian phase-space probabilities then give exact finite angular and gauge variances, rather than only support properties of a limiting measure. The complete Clifford fiber and finite color Casimir remain in the calculation. On mu_2>=ck, mu_1<=Mk and e_2(mu,tau)<=E_0 k^(4/3),

\[
\boxed{e_2(\mu,\tau)\ge
k^{4/3}F(\mu_1/k,\mu_2/k,\mu_3/k)
-Ck^{5/6}-C_G\tau(\tau+1)k^{-2/3}.}
\]

All constants for this lower estimate are displayed in the proof. An energy ceiling also bounds mu_1/k explicitly, so the estimate controls an infimum over all relevant child labels, not a finite sampled list. The complete charged space is not replaced by a singlet.

## 2. The sharp ordinary threshold now has an effective rate

The [quantitative gap proof](../work/su3-quantitative-sharp-fast-gap.md) makes the existing exact highest-weight harmonic-polynomial trial uniform at repeated radii and at a zero third angular weight. A shrinking invariant shape cutoff has width proportional to sqrt(log(k)/k). Its normalization loses only an explicitly bounded polynomial factor, while its derivative support is suppressed by a fixed large power of k. The entire angular kinetic energy is retained through the exact harmonic-polynomial identity.

This supplies the matching physical SU(2) upper bound. Consequently, for a whole compact positive-threshold parent cone rho_3>=ck and rho_1<=Ak,

\[
\boxed{\tau_\rho=
 k^{4/3}F(\rho_2/k,\rho_3/k,\rho_4/k)
 +O_{c,A}(k^{5/6}\sqrt{\log(k+2)}).}
\]

Here tau_rho is the lowest allowed physical ordinary binary-channel energy. Its identification with the actual parent essential-spectrum bottom still uses the pinned full-operator exterior theorem. The new rate is uniform without first fixing one angular ray, and includes the third-child-weight boundary. It is not claimed optimal, and no numerical threshold value is computed.

## 3. Every fast occupation can be included at a stated power-law radius

At grade j, the physical constraints give mu_i>=rho_(i+1)-j-2 and tau<=j/2. The new quantitative charge loss, monotonicity/Lipschitz control of F, and ambient nonnegativity combine into one full-grade form inequality,

\[
\boxed{h_2^{amb}\ge k^{4/3}f_\rho-C_0k^{5/6}
-Vk^{1/3}\mathcal N_f,\qquad
f_\rho=F(\rho_2/k,\rho_3/k,\rho_4/k).}
\]

All grades and compensating child colors are included. Applying the previously established original-operator scalar-normal form inequality yields

\[
\boxed{q_3[\Psi]\ge(\tau_\rho+\sqrt{3/2}R_0)\|\Psi\|^2,
\qquad R_0\ge\max\{2^{20},C_*k^{5/6}\sqrt{\log(k+2)}\}.}
\]

This holds on the same precisely specified supported, scalar-fast-vacuum-orthogonal local form domain. Under the inherited exterior theorem, it is centered at the actual sharp parent threshold. The proof gives C_* in terms of the explicit lower-estimate constants and the constructive trial constant; it contains no unknown spectral deficit D_k or unquantified convergence modulus.

The former statement only supplied some R_k=o(k^(4/3)). The new sufficient radius is a concrete power law, with R_0/tau_rho=O(k^(-1/2)sqrt(log(k))). It is still larger than the natural k^(1/3) scale. The earlier natural-scale result on one actual Yukawa source image has a different scope and is not inflated into an all-vector theorem.

## Boundary and research direction

This removes one quantitative obstruction needed before the fast-complement estimate can be used to pay physical graph and remainder errors. It does **not** yet bound the full order-six physical remainder relative to the proven k squared R^(-5) force repulsion. The constrained local form is not a reducing part of the parent Hamiltonian; projected boundary currents, the corrected ground graph, the other configuration regions and global assembly remain necessary.

There is no new positive parent eigenstate, no global point-spectrum exclusion interval and no resolution of the original all-rank assertion. The full-child force-model sign theorem is unchanged. The present result is the finite-Gauss stability estimate, the quantitative sharp threshold and the explicit all-grade gap radius, not a new claim for the already established leading classical minimum.

The work is analytic. No numerical example, new spectral diagonalization, research script, independent audit, formal verification or unavailable subagent execution was added. Internal checks were limited to the new covariance tail error, Gaussian/Weyl constants, exact trial normalization, cutoff derivatives, full-color bookkeeping and the all-grade form summation. The previous entry is archived by its existing Git blob. Earlier proofs, reports, scripts and source records are preserved. Publication uses an expected-SHA update of main, creates no temporary branch and does not claim deletion of the old pending branches. Provenance is in [source-quantitative-charged-gap.json](../input/source-quantitative-charged-gap.json).
