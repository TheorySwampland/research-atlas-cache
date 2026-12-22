# A single linear screen channel on the full low-energy space

## Result and continuation

The fourteenth batch recovers each low-energy uniform spectral density after a normalized radial localization. This proves counting inequalities, but the normalization f rho f/Tr(f rho f) depends on the input state. It is not by itself a single trace-preserving linear map on the whole low-energy space.

This note constructs such a map. It replaces that normalization by the polar normalization of the radial map on the entire finite spectral space, and controls the recovery energy through separate positive moments rather than the hard support radius. The result is one temperature-independent completely positive trace-preserving channel, valid for every input density in a prescribed low-energy window, with a joint operator inequality for energy and a subextensive maximum-eigenvalue budget.

During preparation, concurrent fourteenth-batch results were read at cache snapshot `bb714a434a8cff08717dac0e146a0af7d15a21a4`. Their [min-entropy screening](min-entropy-screening.md) and [spectral counting](casimir-spectral-counting.md) are retained unchanged and used as input. Their norm/counting result is not claimed again as a new contribution here. The new step is linearization on an entire spectral input space with one uniform energy bound.

## Pinned operator and geometric input

Fix 0<m<=1, 0<=a<1/5, c>0 and a finite density E_*>0. At rank n put

\[
\widehat H_n=H_{n,m}^{\rm amb}+cn^{-a}\mathcal C_n,
\qquad \mathcal C_n=\sum_A(G_n^A)^2,
\qquad S_n=\mathbf1_{[0,E_*n^2]}(\widehat H_n),
\quad \mathscr E_n=S_n\mathscr H_n^{\rm amb}.
\tag{1}
\]

H, the total Gauss Casimir and S_n strongly commute. Both Hamiltonians are nonnegative. At fixed positive mass, E_n is finite dimensional. All assertions are vacuous on a zero-dimensional input space; below it is assumed nonzero.

Set

\[
R=\max\{1,E_*/c\},\qquad
q_n=\lceil\sqrt{R+1}\,n^{(1+a)/2}\rceil,
\qquad M_n=n+q_n,\qquad
\gamma=(1-5a)/14>0.
\tag{2}
\]

The source geometry is [moment screen recovery](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/moment-screen-recovery.md) at the pinned read-only commit. The previous batch explicitly retains its full probability flavor average and its chargewise isometric branches, so the screen is a completely positive trace-preserving map on invariant inputs with finite radial support, once the geometric parameters are fixed. Prepending the compact-group twirl extends it to arbitrary inputs.

For a finite set F of allowed charges its norm budget is

\[
\|\Phi_n(\sigma)\|_\infty
\le\Gamma_n\|\sigma\|_\infty,
\qquad
\Gamma_n=J_n\sum_{\lambda\in F}d_\lambda,
\qquad J_n\le256n/q_n.
\tag{3}
\]

Different output images need not be orthogonal. Each flavor measure is a probability measure and contributes no counting factor. Equation (3) is inherited from the fourteenth batch, including the single, not squared, representation dimension factor.

## Whole-space radial Gram without an eigenvector count

Use the positive form inequality m^2 W_n<=H_(n,m)^amb, W_n=n|X|^2/2. Compressing it to E_n gives

\[
S_n|X|^2S_n\preceq (2E_*/m^2)n I_{\mathscr E_n}.
\tag{4}
\]

This is a first-moment form inequality on the whole spectral space. No summation of per-eigenvector probability estimates is used.

Choose K_0>=max{1,4E_*/m^2}, put K_n=K_0 n^gamma, and take smooth invariant radial cutoffs f_n,g_n with f_n^2+g_n^2=1, f_n=1 for |X|^2<=K_n n and f_n=0 for |X|^2>=2K_n n. Their kinetic IMS remainder is bounded by C/(K_n n^2). Define on E_n

\[
G_n=S_nf_n^2S_n,
\qquad \delta_n=\frac{2E_*}{m^2K_n}\le\tfrac12 n^{-\gamma}.
\tag{5}
\]

Since 1-f_n^2<=|X|^2/(K_n n), (4) proves

\[
\boxed{(1-\delta_n)I\preceq G_n\preceq I.}
\tag{6}
\]

Thus the linear polar map

\[
V_n=f_n S_nG_n^{-1/2}:\mathscr E_n\longrightarrow\mathscr H_n^{\rm amb}
\tag{7}
\]

is an exact isometry. Its entire range has the same finite radial support. It intertwines the source color representation, because S_n, f_n and G_n commute with that representation. It also preserves every charge block. No input-dependent postselection or discarded Gram kernel remains in (7).

## Operator energy allowance for the polar map

Write H_E=H_(n,m)^amb|_(E_n); it is positive, at most E_* n^2, and leaves E_n invariant. On the common form domain the scalar product identity gives

\[
S_nf_nHf_nS_n
=\tfrac12(G_nH_E+H_EG_n)+D_n,
\qquad
D_n=S_n\frac{|\nabla f_n|^2}{2n}S_n,
\quad 0\le D_n\le w_nI,
\quad w_n=\frac{C}{K_n n^2}.
\tag{8}
\]

The Yukawa potential is retained and commutes with the scalar cutoff. Formula (8) is not a commutation assumption about G_n and H_E. In particular,

\[
\left\|\tfrac12(G_nH_E+H_EG_n)+D_n-H_E\right\|
\le \delta_n E_*n^2+w_n.
\]

Conjugate by G_n^(-1/2). Expanding this inverse square root around I bounds the additional change in the H_E term by delta_n E_*n^2/(1-delta_n). Hence

\[
\boxed{
V_n^*H_{n,m}^{\rm amb}V_n
\preceq H_E+\frac{2\delta_n E_*n^2+w_n}{1-\delta_n}I.
}
\tag{9}
\]

The normalized error is O_(m,E_*)(n^(-gamma)). Neither an unbounded operator commutator nor a spectral gap inside E_n is required.

## Positive moments remove the growing-radius constant

One must not insert K_n into a theorem with an uncontrolled constant C_(K_n). The necessary uniformity follows from the actual pre-radius-substitution estimates of the source construction.

The pointwise bound ||F(X)||^2<=64(n^2-1)W_n implies

\[
T+V+(m^2/2)W_n
\preceq H_{n,m}^{\rm amb}+32(n^2-1)/m^2.
\tag{10}
\]

On E_n, each positive term therefore has its usual extensive bound. Multiplication by f_n contracts V, W_n and |X|^2 in form order. For T use f_nTf_n+g_nTg_n=T+W_IMS and positivity of the g_n branch. Finally ||G_n^(-1/2)||^2<=2. Thus every density sigma in the range of V_n obeys, with one constant A_0 depending only on m,E_*,

\[
\langle T_n\rangle_\sigma\le A_0n^2,
\quad \langle V_n+m^2W_n\rangle_\sigma\le A_0n^2,
\quad \langle|X|^2\rangle_\sigma\le A_0n.
\tag{11}
\]

These constants are independent of n and K_n. The radial support is still finite at each n.

The kinetic estimate of the source moment-screen theorem, equation (17), is

\[
\langle T_M\rangle\le k\langle T_n\rangle
+C\mathfrak B\mathcal C\,n^2/\Lambda^2.
\tag{12}
\]

Its geometric constants and charge derivatives do not depend on the hard corner radius. The radius-independent tube and localization hypotheses are documented also in [singlet rank continuity, Actual Gibbs modulus](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/singlet-rank-continuity.md#actual-gibbs-modulus).

For the multiplication part, use equations (3)-(5) of [mesoscopic screen potential](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/mesoscopic-screen-potential.md) before replacing moments by a support radius. With cross width u and spectator width v, their averaged allowance is

\[
\begin{aligned}
\Delta\langle V+m^2W+F\rangle
\le{}&\frac qn\langle V_n+m^2W_n\rangle
+144M u^2\langle|X|^2\rangle+8q\sqrt n\langle|X|\rangle\\
&+Mq[72v^4+2592u^2v^2+162u^4
+9m^2(u^2+v^2)+144(u+v)].
\end{aligned}
\tag{13}
\]

This is valid for charged inputs and arbitrary correlations. The original corner Yukawa term retains coefficient one. The source widths satisfy u^2<=C Lambda^2 q/n, v<=C Lambda and Lambda>=1. Insert (11) and use Cauchy--Schwarz on <|X|>. Equation (13) is then bounded by C_(m,A_0) Lambda^4 n q, independently of K_n.

On E_n all charges satisfy C_lambda<=R n^(2+a). The preceding screening budget verifies the shape conditions and mathfrak B<=C_R n^a. With b_n=n^a and z_n=(q_n/n)b_n^2, take the source parameters

\[
\kappa_{\rm geo}=\delta_{\rm geo}=\eta_{\rm geo}=z_n^{1/7}/4,
\qquad\Lambda^2=b_nz_n^{-3/7}.
\]

Then k-1, mathfrak B mathcal C/Lambda^2, and Lambda^4 q_n/n are all O(n^(-gamma)). Equations (11)-(13) prove, for the fixed full-average screen and every invariant density in the radial image,

\[
\langle H_{M_n,m}^s\rangle_{\Phi_n(\sigma)}
\le\langle H_{n,m}^{\rm amb}\rangle_\sigma+C n^{2-\gamma}.
\tag{14}
\]

The parameters and full flavor measures are fixed using the window E_* and worst-case charge/moment budgets, not selected separately for each input state. Each finite-rank construction remains inside the source's compact-support form-domain argument. No unbounded-support limiting map is invoked.

## The uniform channel theorem

Let T_n be the compact-group twirl on E_n. It is trace preserving, completely positive and unital. It commutes with the expectation of H_E and the Casimir. Define

\[
\boxed{\Psi_n(\rho)=\Phi_n\bigl(V_nT_n(\rho)V_n^*\bigr).}
\tag{15}
\]

This is one completely positive trace-preserving map from all densities on E_n to genuine physical densities at rank M_n. It is independent of temperature and of the input density.

Let F_n be the charges below R n^(2+a) and T_n^ch=R n^(1+a). The representation estimates C_lambda>=n ell_lambda and d_lambda<=n^(2ell_lambda) give a convenient explicit upper budget

\[
\overline\Gamma_n=
\left\lceil\frac{256n}{q_n}\right\rceil
(2\lfloor T_n^{\rm ch}\rfloor+1)^n n^{2T_n^{\rm ch}},
\qquad \log\overline\Gamma_n=O(n^{1+a}\log n)=o(n^2).
\tag{16}
\]

Because T_n is unital, V_n is an isometry and (3) holds, the channel obeys

\[
\boxed{\Psi_n(I_{\mathscr E_n})\preceq\overline\Gamma_n I_{\mathcal H_{M_n}^s}.}
\tag{17}
\]

The identity on the infinite target space is only a bounded comparison operator. Psi_n(I_E) itself is positive trace class, with trace dim E_n.

Combining (9), (14), and invariance of H_E under the twirl gives the simultaneous form inequality

\[
\boxed{
\Psi_n^*(H_{M_n,m}^s)
\preceq H_E+\varepsilon_n n^2I,
\qquad 0\le\varepsilon_n\le C_{m,E_*,a,c}n^{-\gamma}.
}
\tag{18}
\]

The adjoint on the unbounded target energy is defined by its finite form expectations on the finite-dimensional source; (18) makes it a bounded positive operator there. The stronger reference in (18) is the original unpenalized ambient H_E, not widehat H_n|E. The added positive penalty is available as a favorable energy difference in thermal applications.

Equations (17)-(18) are a joint, state-independent norm/energy statement for an actual cross-rank channel. They are not a claim of an isometry, a reverse channel, or a small trace distance. The twirl may erase coherences. Tensoring with an arbitrary finite reference system leaves (17)-(18) valid with the identity on that reference; it does not assert preservation of entanglement or recoverability of every input.

## Scope

The map needs the source low-energy spectral projection and its radial Gram. No efficient algorithm for those quantities is claimed. The output rank differs additively by o(n), rather than by a fixed multiplier with squared entropy amplification. Thus this theorem does not fill the separate multiplier-rank convergence criterion by itself.

The geometric isometries, their kinetic bounds and the pointwise potential comparison are inherited at the pinned source commit. The new whole-space radial Gram, polar-map energy bound, radius-independent positive-moment application and their composition into a single channel are derived here. No numerical example, old-script rerun, independent subagent review or formal verification was performed. All assertions first fix m>0; the constants are not uniform in mass removal. The original full-sequence energy limits and target coefficient remain unresolved.
