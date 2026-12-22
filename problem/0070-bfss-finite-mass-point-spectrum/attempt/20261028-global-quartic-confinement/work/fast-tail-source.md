# Exponentially small fast-tail source with arbitrary fixed radius weight

## Result

The global quartic observation gives a direct exponential estimate for the actual removed fast coordinates of an ordered binary split. Unlike a mere unweighted norm observation, the same estimate pays every fixed positive power of the physical radius on the removed region. It also controls the real first-order source created by the fast gate, with an explicit polynomial coefficient and no chart count.

This note concerns an actual low spectral input before fast extraction. Its adapted-child version concerns a genuine low spectral subspace of the total canonical product, not an arbitrary forced child assigned fictitious spectral support.

Use the canonical parent variables and set

\[
 \rho=(1+r^2)^{1/2},\quad t=V/\rho,\quad
 P_E=\mathbf1_{[0,E]}(H_N),\quad
 C=4\sqrt{2N(N^2-1)}+E+\tfrac1{32},\quad T=8C/3.
 \tag{1}
\]

The companion [global observation](global-quartic-observation.md) proves

\[
 \|e^{(t-T)_+/4}P_E\|^2\le2.
 \tag{2}
\]

Let a_j be actual scalar ordered-root localizers with sum_j |a_j|^2<=1. The notation also allows the original continuous label integral. On the support of a_j the selected spectral split in coordinate e_j has gap

\[
 g_j\ge r/(16N^{3/2}).
 \tag{3}
\]

Let tau_j be the Hilbert--Schmidt radius of all off-block components in the other eight matrices; the selected coordinate itself is block diagonal. For b>0 define

\[
 A_{N,b}=512\sqrt2\,N^3/b^2,\qquad L=R/A_{N,b}.
 \tag{4}
\]

For every fixed s>=0, whenever R>=1 and L>=max(T,4s),

\[
 \boxed{\quad
 \left\|\left(r^s\mathbf1_{\{r\ge R,\,\tau_j\ge b\}}a_jP_E\right)_j\right\|^2
 \le2R^{2s}e^{-(L-T)/2}.
 \quad}
 \tag{5}
\]

The norm is from the original physical Hilbert space to the actual summed copy space. This includes the whole low window, not only point eigenvectors.

For a smooth fast gate zeta with zeta=1 on [0,1], zeta=0 on [2,infinity), and |zeta'|<=2, the new source row satisfies, for all sixteen original charges,

\[
 \boxed{\quad
 \left\|\left(r^s\mathbf1_{\{r\ge R\}}
       [Q_{N,\alpha},\zeta(\tau_j)]a_jP_E\right)_j\right\|^2
 \le4(1+4096N^3)R^{2s}
       e^{-(R/A_{N,1}-T)/2}.
 \quad}
 \tag{6}
\]

The hypotheses on R are those of (5) with b=1. The radius indicator observes this error; no discontinuous radius cutoff is differentiated.

At the mass scale E=B/(2N), fixed B, and R=c_0 N^{9/2} with any fixed c_0>32768/3, the right sides of (5)--(6), with b=1 and fixed s, are polynomial factors times exp(-c N^{3/2}), for sufficiently large N. Thus the fast-tail mechanism already opens at the N^{9/2} radius scale. This is not a claim that the complete forest's graph, frame-connection, or propagation estimates can all use that floor.

## Source interface

The gap, actual binary off-block coordinates, and scalar root partition are those of the pinned [first block line projection](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/block-line-projection.md), especially equations (1), (8)--(16). That theorem uses a polynomial fast-tail budget and then pays additional slow-energy and connection terms. We replace the fast-tail observation and its gate-derivative payment only. The other terms remain.

The input has the original SU(N) physical constraint and all fermions. Diagonalizing the selected matrix is only a pointwise proof of an inequality; no moving eigenbasis is inserted into the kinetic operator.

## 1. The quartic potential detects a bad fast radius

For a split with ordered spectral gap g, the off-block Sylvester map for the selected Hermitian matrix has singular values at least g. Thus

\[
 V\ge\tfrac12\sum_{i\ne e}\|[X_e,X_i]\|^2
   \ge\tfrac12g^2\tau^2.
 \tag{7}
\]

For the root partition, (3) gives

\[
 t=V/\rho\ge\frac{r^2\tau_j^2}{512N^3\rho}.
 \tag{8}
\]

On r>=1 one has rho<=sqrt(2)r. Therefore, on the removed region tau_j>=b,

\[
 t\ge r/A_{N,b},\qquad r\le A_{N,b}t.
 \tag{9}
\]

The second inequality is the extra fact that pays positive radius weights. A configuration very far out with a bad fixed-width fast component must be correspondingly far into the globally forbidden quartic region.

Let w_j=1_{r>=R,tau_j>=b} a_j. For a unit u in Ran P_E,

\[
 \sum_j\|r^s w_ju\|^2
 \le A_{N,b}^{2s}\int_{t\ge L}t^{2s}|u|^2.
 \tag{10}
\]

The partition sum removes the number of charts before any operator norm is taken. Equation (2) bounds the right side by

\[
 2 A_{N,b}^{2s}\sup_{x\ge L}
             x^{2s}e^{-(x-T)/2}.
\]

For L>=max(T,4s), the scalar function is nonincreasing on this interval. Its value at L, together with A_{N,b}L=R, proves (5). This is a general moment estimate, not a finite-rank or finite-radius sampling argument.

## 2. Differentiate the actual fast gate

Let P(X_e) denote the spectral block projection on one ordered-gap chart. For a variation Y of X_e, its off-diagonal derivative solves a Sylvester equation between the two ordered blocks. The gap integral representation gives

\[
 \|DP(X_e)[Y]\|_{\rm op}\le g^{-1}\|Y\|_{\rm op}
                         \le g^{-1}\|Y\|_{\rm HS}.
 \tag{11}
\]

Ordering of the two spectral intervals is used here. For completeness, shift a scalar between the two spectra. The equation for the off-block derivative has inverse given by the integral of the two decaying matrix semigroups, whose product norm is at most e^{-g t}. Its integral is g^{-1}. The full projection derivative has the same operator norm as that off-block block.

For i!=e the fast component is

\[
 O_P(X_i)=PX_i(I-P)+(I-P)X_iP.
\]

Its derivative with respect to P has four terms, and hence norm at most
4||DP||_op ||X_i||_HS. Variations of the other eight matrices themselves act through the orthogonal off-block projection, with norm at most one. Taking the derivative of their joint Euclidean norm yields, wherever tau_j>0,

\[
 |\nabla\tau_j|^2\le1+16r^2/g_j^2\le1+4096N^3.
 \tag{12}
\]

The nonsmooth norm at tau_j=0 is irrelevant because zeta is constant there. Each root multiplier is supported in a smooth gap chart; no derivative of a spectral projector across a collision is invoked.

The original scalar Clifford symbol gives pointwise

\[
 \|[Q_{N,\alpha},\zeta(\tau_j)]\|^2
 =\tfrac12|\nabla\zeta(\tau_j)|^2
 \le2(1+4096N^3)\mathbf1_{\{\tau_j\ge1\}}.
 \tag{13}
\]

This is uniform in the charge label and the fermion dimension. Sum with |a_j|^2, apply (5) with b=1, and obtain (6).

For an actual source Q_alpha psi=q psi Gamma_alpha+f_alpha, the ordered localization identity is still

\[
 Q_\alpha(\zeta_j a_j\psi)-q\zeta_j a_j\psi\Gamma_\alpha
 =\zeta_j a_j f_\alpha
   +[Q_\alpha,\zeta_j]a_j\psi
   +\zeta_j[Q_\alpha,a_j]\psi.
 \tag{14}
\]

Only the middle term receives the new estimate. The inherited source and the root-partition derivative have not disappeared. The proof of (6) applies when the input belongs to the true low spectral range. An ordinary small source norm by itself does not give that spectral premise with positive radius weights.

Unitary physical slice transfer preserves the bounds before a further extraction. A subsequent nonlocal projection or synthesis must keep its own operator order and mapping estimate.

## 3. The actual local curvature tail is also integrable

For the full original curvature multiplier M_alpha, the physical identity is M_alpha^2=V I. On the region in (9),

\[
 V=\rho t\le\sqrt2\,r t\le\sqrt2\,A_{N,b}t^2.
\]

Therefore, if L>=max(T,4(s+1)), the localized closed multiplication product obeys

\[
 \boxed{\quad
 \left\|\left(r^s w_jM_\alpha P_E\right)_j\right\|^2
 \le\frac{2\sqrt2}{A_{N,b}}R^{2s+2}e^{-(L-T)/2}.
 \quad}
 \tag{15}
\]

One proves this first with bounded spatial and potential cutoffs and then by monotone convergence. The assertion is about the displayed localized product: it does not assume that M_alpha P_E is globally defined as an unweighted L2 operator.

For example, the exact absolute deleted density has the bound, for unit u in Ran P_E and a norm-one right Clifford action Gamma_alpha,

\[
 \sum_j\int |w_j|^2
       |\langle u\Gamma_\alpha,M_\alpha u\rangle|
 \le 2^{5/4}\frac{R}{\sqrt{A_{N,b}}}e^{-(L-T)/2},
 \tag{16}
\]

provided L>=max(T,4). This is Cauchy--Schwarz with (5) and (15) at s=0. It is an estimate for an actual local multiplier, not for a nonlocal hard compression C_a M_a C_a. The latter still requires its original source/Ward transfer.

## 4. Spectator-adapted child geometry

The same mechanism applies before a chosen child operation in an ordinary canonical product. Let the child rank be n, its radius r_a, and let z contain every other bosonic coordinate. Use the actual adaptive rule

\[
 r_a^2\ge R_0^2+\delta^2|z|^2,\qquad
 \Omega^2=R_0^2+r_a^2+|z|^2,\qquad R_0\ge1,\quad0<\delta\le1.
 \tag{17}
\]

This is the active region of the pinned [ancestor-adapted frame](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/ancestor-adapted-frame.md). It implies

\[
 r_a^2\ge\frac{\delta^2}{1+\delta^2}\Omega^2.
\]

The child's root gap is g>=r_a/(16n^{3/2}), and the total V dominates that child's V. The total physical damping radius rho=(1+r_a^2+|z|^2)^{1/2} satisfies rho<=Omega. Consequently

\[
 \frac{V}{\rho}\ge
 \frac{\delta^2}{512(1+\delta^2)n^3}\,\Omega\tau^2.
 \tag{18}
\]

On tau>=b one may use

\[
 A_{n,\delta,b}=1024n^3\delta^{-2}b^{-2},\qquad
 \Omega\le A_{n,\delta,b}t.
 \tag{19}
\]

Replace r by Omega and A_{N,b} by A_{n,delta,b} in (5). The same proof gives every fixed Omega^s moment, on Omega>=R. The actual gate source is controlled by the counterpart of (6), with its derivative coefficient 1+4096n^3. The total parent kappa_N and energy cutoff E remain those of the entire canonical product.

At delta=1/(8 sqrt(N)), A_{n,delta,1}<=65536N^4. Thus this particular spectator-adapted bad-fast mechanism has its opening radius at order N^{11/2}, with the same exponential large-rank suppression above a sufficiently large fixed multiple. This scale concerns the bad-fast observation only.

In a sequential forest step one active child is processed in each copy, so the original direct-sum norm and the scalar partition sum still avoid a child or chart multiplicity factor. A simultaneous unweighted sum over many separate child observers would instead need its explicit sum; it is not covered by silently imposing sum_j |a_j|^2<=1.

## Remaining limitation

The new bound is strong on the bad-fast region and its actual gate source. It supplies positive radius weights because that region itself satisfies the geometric inequality Omega<=A t. Good fast-ground channels do not satisfy this bound and can extend to infinity.

The remaining fast-line complement, moving-line derivative, full retained connection, root-core mass, and hard-current propagation are not removed. The original exact point-spectrum accumulation problem is therefore not solved by this result. The improvement is a global, rank-explicit replacement for one previously polynomial source mechanism, not a wholesale replacement of the forest theorem.

This is a forward analytical derivation. No independent audit, matrix example, rank scan, or numerical spectrum was used.
