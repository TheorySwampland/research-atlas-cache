# High-number spectral tail

## Result and boundary

At every fixed positive scalar mass, the complete low-energy spectral subspace of the original BFSS Hamiltonian is almost contained in a finite bosonic oscillator window of size `K N^2`. The error is `exp(-c N^(3/2))`, without multiplying by the number of low-energy eigenvectors. All original fermions and the exact singlet constraint remain present.

This strengthens the first-moment Galerkin reduction in the source [planar variational route](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/planar-variational-route.md). The earlier [low-number barrier](boson-number-barrier.md) controls the opposite end of the number axis. Unlike that mass-uniform lower-end result, the present upper cutoff diverges as mass vanishes. Neither result alone compares different ranks.

The proof below uses only the elementary massive oscillator lower bound, the actual Yukawa coefficient norm, and polynomial bandwidth. It does not adopt the source extensive heat-covering or dilute-block theorem. The weighting method is related to Combes--Thomas estimates for unbounded block matrices; see Janas, Naboko and Silva, [arXiv:1801.01924](https://arxiv.org/abs/1801.01924). No theorem from that paper is used as an unverified BFSS input: the finite-section argument and its limit are given here. No independent review or formal verification has been performed.

## Convention and explicit statement

Use the original physical Hilbert space, prescribed coupling `1/N`, and energy zero. Set
\[
d=N^2-1,\quad D=9d,\quad
H=H_{N,m}=T+V+F+m^2W,\quad W=N|X|^2/2,
\]
\[
\mathcal N=T+W-D/2,\qquad
P_j=\mathbf1_{\{\mathcal N\le j\}},\qquad
\Pi_j=\mathbf1_{\{\mathcal N=j\}}.
\tag{1}
\]
The frequency-one number operator is auxiliary, not conserved. Its projections commute with the gauge action and keep the whole fermion module.

Fix `N >= 2`, `0 < m <= 1`, and an energy density `e >= 0`. Define
\[
\alpha=m^2/2,\quad \gamma=32/m^2,\quad \tau=m/128,
\quad \kappa=1+2(\gamma+e+2)/\alpha,
\]
\[
J=\lceil\kappa N^2\rceil,\qquad
L=\lceil(2\kappa+3)N^2\rceil+4,
\]
\[
A_\kappa=384(\kappa+2)^2,\qquad
c_\kappa=\tau(\sqrt2-1)\sqrt{\kappa+2},\qquad
r_N=A_\kappa N e^{-c_\kappa N^{3/2}},
\quad S=\mathbf1_{[0,eN^2]}(H).
\tag{2}
\]

**Theorem 1.** These constants give
\[
\boxed{\|\mathbf1_{\{\mathcal N\ge L-4\}}S\|
\le\min\{1,r_N\}.}
\tag{3}
\]
The four-level guard band is intentional. For `r_N < 1`, write
\[
C=P_LHP_L|_{P_L\mathcal H},\qquad
M_L=128(L+N^2)^2/N,
\quad \eta_N=\frac{(M_L+2eN^2)r_N^2}{1-r_N^2}.
\tag{4}
\]
There is an isometry `U:S H -> P_L H` with
\[
\|U-\iota_S\|\le r_N+(1-r_N^2)^{-1/2}-1,
\qquad
\|U^*CU-H|_{S\mathcal H}\|\le\eta_N.
\tag{5}
\]
In particular, eigenvalues ordered with multiplicity satisfy
\[
\boxed{\lambda_j(H)\le eN^2
\ \Longrightarrow\quad
0\le\lambda_j(C)-\lambda_j(H)\le\eta_N.}
\tag{6}
\]
A bound on the compressed quadratic form in (5) is not an assertion that `U` exactly intertwines the two Hamiltonians.

## Elementary massive confinement

In the normalization `F=psi^T h_X psi/2`, the one-particle matrix obeys
\[
h_X^*=h_X,\quad h_X^T=-h_X,\quad
\|h_X\|_{\rm HS}^2=32N|X|^2.
\]
The adjoint Casimir is `2N`. The Clifford normal form gives
\(\|F(X)\|\le\operatorname{Tr}|h_X|/4\). Since there are `16d` real fermions,
\[
\|F(X)\|^2\le32Nd|X|^2=64dW(X).
\tag{7}
\]
This calculation retains every signed Yukawa term. Completing a scalar square yields
\[
8\sqrt{dW}\le (m^2/2)W+32d/m^2.
\]
Thus, as closed forms,
\[
\boxed{H\succeq T+(m^2/2)W-32d/m^2
\succeq\alpha\mathcal N-\gamma N^2.}
\tag{8}
\]
The separately known identity `H_{N,0}=sum Q_alpha^2/16` supplies `H >= 0`. These are the same elementary conventions as the source [operator audit](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/operator-audit.md). Equation (8) implies compact resolvent at positive mass.

## Complete column and bandwidth

The oscillator identities give, for every integer `j >= 0`,
\[
\||X|^2P_j\|\le(2j+D+1)/N,\quad
\||X|^4P_j\|\le(2j+D+5)(2j+D+1)/N^2.
\tag{9}
\]
For example, write `N|X|^2=mathcal N+D/2+(B+B^*)/2`, with `B=sum a_A a_A`. On degrees at most `j`, its annihilation and creation norms are bounded by `sqrt(j(j+D-2))` and `sqrt((j+2)(j+D))`. Applying the first bound a second time after the degree increase by two proves the second part of (9).

Pointwise, `0 <= V(X) <= N|X|^4`. Squaring this scalar multiplication inequality before integrating is legitimate and bounds the full column `VP_j`, not just its compression. Fourier symmetry gives the same column bound for `T` as for `W`. Put `z=j+N^2`. Since `D=9N^2-9`, (9) gives
\[
\|VP_j\|\le81z^2/N,\qquad
\|(T+m^2W)P_j\|\le9z.
\]
Also (7) gives
\[
\|FP_j\|^2\le32d(2j+D+1)\le288N^2z,
\qquad \|FP_j\|\le17z.
\]
Here `z >= N^2` and `N >= 2`. Therefore
\[
\boxed{\|HP_j\|\le128(j+N^2)^2/N.}
\tag{10}
\]
No operator-monotonicity assertion for squaring a general form inequality is used.

Polynomial degree gives
\[
\Pi_iH\Pi_j=0\quad (|i-j|>4),\qquad
\|\Pi_iH\Pi_j\|
\le128(\min\{i,j\}+N^2)^2/N.
\tag{11}
\]
For the second inequality use (10) on the smaller index, taking the adjoint when necessary. All finite Hermite columns lie in the original operator domain.

## Weight on a finite high-number section

First work in `P_M H`, with `M >= J+4`, and set
\[
H^{[M]}=P_MHP_M,
\quad R_M=\mathbf1_{\{J\le\mathcal N\le M\}},
\quad A_M=R_MH R_M.
\]
On `R_M H` define a positive invertible diagonal weight
\[
W_M\Pi_n=e^{f(n)}\Pi_n,\qquad
f(n)=\tau\sqrt N\,[\sqrt{n+N^2}-\sqrt{J+N^2}].
\tag{12}
\]
The symbol `W_M` here is a number-space weight, distinct from the spatial multiplier `W` in (1).

Let `A_{M,w}=W_M A_M W_M^{-1}`. The `i,j` block of its Hermitian part is `cosh(f(i)-f(j))` times the original block. For `|i-j| <= 4`, put `z=min(i,j)+N^2`. Then
\[
|f(i)-f(j)|\le2\tau\sqrt{N/z}<1,
\quad
\cosh(f(i)-f(j))-1\le4\tau^2N/z.
\]
Combining this with (11) bounds an off-diagonal defect block by `512 tau^2 z`. There are at most eight off-diagonal neighbors. The inequality `2uv <= u^2+v^2` therefore proves the form estimate
\[
|\langle u,(\operatorname{Re}A_{M,w}-A_M)u\rangle|
\le4096\tau^2\langle u,(\mathcal N+N^2)u\rangle.
\tag{13}
\]
This retains the quadratic, rather than linear, dependence on the weight increment.

Since `4096 tau^2=alpha/2`, equations (8), (13), and the definition of `J` imply
\[
\boxed{\operatorname{Re}A_{M,w}
\succeq (\alpha/2)\mathcal N-(\gamma+\alpha/2)N^2
\succeq(e+2)N^2.}
\tag{14}
\]
The constants are independent of the outer cutoff `M` and of the dimensions of the number blocks.

## Sylvester estimate without an eigenvalue-count loss

Let `S_M` be any spectral subspace of `H^[M]` with energies at most `(e+1)N^2`, and let `h_M` be its bounded spectral restriction. Regard its inclusion as a map into `P_M H`. Put
\[
X_M=R_MS_M,\qquad
B_M=R_MH P_{J-1}S_M.
\]
The exact equation is
\[
A_MX_M-X_Mh_M=-B_M.
\tag{15}
\]
The range of `B_M` is in degrees `J,...,J+3`. There `exp(f) <= exp(1)`, so (10) gives
\[
\|W_MB_M\|\le128\exp(1)(J+N^2)^2/N.
\]
The solution of the weighted equation is
\[
W_MX_M=-\int_0^\infty
 e^{-tA_{M,w}}W_MB_Me^{th_M}\,dt.
\tag{16}
\]
Accretivity (14) and `h_M <= (e+1)N^2` give a gap of `N^2`. Thus
\[
\boxed{\|W_MX_M\|\le128\exp(1)(J+N^2)^2/N^3.}
\tag{17}
\]
This is an operator-norm estimate for the whole subspace; no eigenbasis sum or Hilbert--Schmidt norm is inserted.

For every integer `q >= J`, (17) yields
\[
\|\mathbf1_{\{q\le\mathcal N\le M\}}S_M\|
\le\frac{128\exp(1)(J+N^2)^2}{N^3}
 e^{-\tau\sqrt N(\sqrt{q+N^2}-\sqrt{J+N^2})}.
\tag{18}
\]

## Removal of the finite section

At fixed `N,m>0`, finite Hermite singlet vectors form a form core. To see the needed density, approximate compact smooth physical vectors in the Schwartz topology by Hermite partial sums. Polynomial multiplication and first derivatives are continuous in that topology. Gauge averaging commutes with each number cutoff and with the form. This gives density in the common massive form norm of `T+V+W`.

Compact resolvent, the variational principle, and this form-core density imply convergence of the Ritz eigenvalues and of the finite-dimensional spectral subspaces at thresholds outside the spectrum. More explicitly, approximate the finite set of exact eigenvectors below such a threshold in form norm; min--max gives their eigenvalue convergence, and the positive spectral separation from the remaining eigenvalues gives norm convergence of their spectral projections. There is no spectral pollution below a fixed threshold for these nested Ritz spaces.

Choose an auxiliary threshold in `(eN^2,(e+1)N^2)` outside the exact spectrum. The corresponding `S_M` converge to a spectral projection containing `S`. Applying (18) and passing to the limit proves the same bound on `S`. This slack also handles an eigenvalue exactly at `eN^2`.

Finally `J+N^2 <= (kappa+2)N^2`, and at `q=L-4`,
\[
\sqrt{q+N^2}-\sqrt{J+N^2}
\ge(\sqrt2-1)\sqrt{\kappa+2}\,N.
\]
Since `128 exp(1) < 384`, (18) proves (3).

## Guard-band Ritz comparison

Set `P=P_L`, `R=1-P`, `h=H|_{S H}`, and let `V_0:S H -> H` be the inclusion. Put
\[
X=PV_0,\quad D_S=V_0^*RV_0,\quad
G=X^*X=I-D_S,\quad U=XG^{-1/2}.
\]
Equation (3) gives `||D_S|| <= r_N^2`, hence `U` is an isometry when `r_N<1`. It also gives (5)'s first bound.

The original spectral relation `HV_0=V_0h` gives the exact identity
\[
X^*CX=h-hD_S-V_0^*RH P V_0.
\tag{19}
\]
Although the right-hand expression is not manifestly symmetric, it equals the self-adjoint left side. The last term has **two** small factors. Indeed bandwidth four forces `RH P` to vanish on degrees at most `L-4`. Therefore (3) and (10) imply
\[
\|V_0^*RH P V_0\|
\le M_L r_N^2,
\qquad
\|X^*CX-h\|\le(M_L+eN^2)r_N^2.
\tag{20}
\]
This guard-band estimate avoids replacing one small factor by one.

Conjugate by `G^{-1/2}`. Its squared norm is at most `(1-r_N^2)^{-1}`, and
\[
\|G^{-1/2}hG^{-1/2}-h\|
\le eN^2\,r_N^2/(1-r_N^2).
\]
Together with (20) this proves (5)'s second bound. Min--max on the images under `U` of the first `j` exact eigenvectors gives the upper inequality in (6); ordinary compression min--max gives the lower one.

The constants are deliberately coarse. The cutoff coefficient depends on `m,e`, and no statement at `m=0` is obtained. The original regulator and order of limits are unchanged.
