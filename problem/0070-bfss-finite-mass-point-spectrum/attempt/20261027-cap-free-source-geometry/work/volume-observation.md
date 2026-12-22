# Volume observation for the whole BFSS low spectral space

## Result and scope

For the actual native BFSS operator, small Euclidean volume gives an exponentially small observation norm on a fixed low spectral window, without any interior-distance or matrix-cap margin. The proof uses a two-variable elliptic lift of the spectral projection and a scalar subharmonic mean-value estimate. It pays no fermion-dimension factor.

Applied to the complete rotated four-unitary family of source batch 100, this controls its **entire wider neighborhood**, rather than only a buffered interior: the squared observation norm on \([0,1]\) is at most \(4e^{-(N^2-1)/8}\) for all sufficiently large ranks. Every candidate finite-mass exact point state lies in that window eventually. The original existence problem remains unresolved because the complement is not controlled.

All source inputs are read-only and pinned at
[104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/commit/104716666422a5bb310d009b335baf713fea58a5).
The full-volume family estimate is inherited from
[core-fiber-family-source.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-fiber-family-source.md).
The observation theorem below is a new derivation.

## Operator and theorem

Let \(d=N^2-1\), \(D=9d\), \(h=d^{-1}\), and use the original native physical operator

\[
L_N=-h^2\Delta+V_N(y)\ge0,\qquad V_N=2U+2\Phi,
\qquad U\ge0,\qquad \|\Phi(y)\|\le4\sqrt2|y|.
\]

Thus \(V_N(y)\ge-8\sqrt2|y|\,I\). The operator and bound are those of the source
[actual physical bridge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-actual-heat-source-bridge.md).
Let \(\Pi_E=\mathbf1_{[0,E]}(L_N)\), where \(E\ge0\).

**Theorem.** For every measurable \(S\subset B_D(R)\), every \(s>0\), and

\[
W=8\sqrt2(R+s),
\]

one has

\[
\boxed{
\|\mathbf1_S\Pi_E\|^2
\le
\left[\frac{2(D+2)}{D+4}\right]^2
\frac{|S|}{|B_D(s)|}
\exp\left[\frac{2(W+E)s^2}{h^2(D+8)}\right].
}
\]

The trivial bound \(1\) may always be taken in addition. In particular, if
\(|S|/|B_D(R)|\le e^{-\kappa d}\), then

\[
\boxed{
\|\mathbf1_S\Pi_E\|^2
\le4\exp\left[
-\kappa d+D\log(R/s)+
\frac{2(W+E)s^2d^2}{D+8}
\right].
}
\]

This is a bound on the entire spectral subspace, including continuous spectrum and all eigenvalue multiplicities. It is not obtained by summing separate eigenfunction bounds. Every Spin(9) type and both parities remain in scope. No bound on an upper position moment is used.

## Spectral lift and Kato inequality

Fix \(u\in\operatorname{Ran}\Pi_E\), \(\|u\|=1\), and define, by the spectral theorem,

\[
U(y,t)=\bigl[\cosh(t\sqrt{L_N}/h)u\bigr](y).
\]

The spectral support is bounded, so this expression and every derivative in \(t\) are defined locally in \(t\), with

\[
\|U(\cdot,t)\|_2\le\cosh(|t|\sqrt E/h).
\]

Moreover

\[
\partial_t^2U=L_NU/h^2,\qquad
(\Delta_y+\partial_t^2)U=V_N(y)U/h^2.
\]

Vectors in a bounded spectral subspace belong to every power domain of \(L_N\). Local elliptic regularity therefore justifies the displayed differential equation componentwise. The same identity follows by local distributional approximation if preferred. Restriction to gauge-invariant vectors causes no loss: averaging test functions over the compact gauge group gives the full equivariant distributional equation.

For \(x\in B_D(R)\), work in a ball of radius \(s\) around \((x,0)\) in the \((y,t)\) variables. There \(V_N(y)\ge-WI\). The vector Kato inequality gives

\[
(\Delta_y+\partial_t^2)\|U(y,t)\|\ge
-\frac W{h^2}\|U(y,t)\|.
\]

For a direct regularization proof, replace the norm by
\((\|U\|^2+\epsilon^2)^{1/2}\). Cauchy--Schwarz makes the quadratic derivative remainder nonnegative; the potential lower bound supplies the displayed right side, and \(\epsilon\downarrow0\) gives the weak inequality.

Consequently

\[
v(y,t,z)=e^{\sqrt W z/h}\|U(y,t)\|
\]

is nonnegative and subharmonic on the radius-\(s\) ball in \(D+2\) variables centered at \((x,0,0)\).

## The mean-value integral

Write \(v_D=|B_D(1)|\). The subharmonic mean-value inequality, followed by Cauchy--Schwarz only in the \(y\) slice, yields

\[
\begin{aligned}
\|u(x)\|
&\le\frac1{v_{D+2}s^{D+2}}
\int_{t^2+z^2<s^2}
e^{\sqrt W z/h}
\int_{|y-x|^2<s^2-t^2-z^2}\|U(y,t)\|\,dy\,dt\,dz\\
&\le
\frac{\sqrt{v_D}}{v_{D+2}s^{D+2}}
\int_{t^2+z^2<s^2}
(s^2-t^2-z^2)^{D/4}
e^{\sqrt W z/h}\cosh(t\sqrt E/h)\,dt\,dz.
\end{aligned}
\]

The use of the exact \(\cosh\) norm bound inside the last integral is essential. Replacing it by its maximum would unnecessarily lose an order-\(d\) term.

Normalize the unit-disk probability density

\[
d\rho_D(\tau,\zeta)
=\frac{D+4}{4\pi}
(1-\tau^2-\zeta^2)^{D/4}
\mathbf1_{\{\tau^2+\zeta^2<1\}}\,d\tau\,d\zeta.
\]

Its normalization follows by polar integration. For \(A,B\in\mathbb R\), another polar beta integral gives

\[
\mathbb E_{\rho_D}(A\tau+B\zeta)^{2j}
=
\frac{(2j)!}{4^j j!}
\frac{\Gamma(D/4+2)}{\Gamma(D/4+j+2)}
(A^2+B^2)^j.
\]

Odd moments vanish. Expanding the exponential and using
\((D/4+2)_j\ge(D/4+2)^j\) therefore proves

\[
\boxed{
\mathbb E_{\rho_D}e^{A\tau+B\zeta}
\le\exp\left[\frac{A^2+B^2}{D+8}\right].
}
\]

Reflection symmetry in \(\tau\) makes the same upper bound valid for
\(\mathbb E e^{B\zeta}\cosh(A\tau)\). Taking
\(A=s\sqrt E/h\), \(B=s\sqrt W/h\), and using
\(v_{D+2}=2\pi v_D/(D+2)\), gives

\[
\|u(x)\|
\le
\frac{2(D+2)}{D+4}\,
\frac1{\sqrt{v_D}s^{D/2}}\,
\exp\left[\frac{(W+E)s^2}{h^2(D+8)}\right].
\]

Squaring, integrating over \(S\), and taking the supremum over all such \(u\) proves the theorem. The fiber norm was retained throughout, so no factor \(2^{8d}\) appears.

## A concrete native calibration

Choose

\[
R=2,\qquad s=\frac34,\qquad 0\le E\le1.
\]

Then \(W=22\sqrt2\) and

\[
D\log(R/s)+\frac{2(W+E)s^2d^2}{D+8}
\le
d\left[9\log(8/3)+\frac{1+22\sqrt2}{8}\right]
<\frac{103}{8}d.
\]

The last strict inequality admits an elementary rational certificate:
\(\sqrt2<17/12\), and
\(\log(8/3)<983/1000\), the latter following from
\(\sum_{j=0}^{5}(983/1000)^j/j!>8/3\).
These substitutions give

\[
9\cdot\frac{983}{1000}+\frac{193}{48}
=\frac{103}{8}-\frac{43}{6000}.
\]

Thus every measurable \(S\subset B_D(2)\) with relative volume at most \(e^{-\kappa d}\) satisfies

\[
\boxed{
\|\mathbf1_S\Pi_1\|^2
\le4e^{-(\kappa-103/8)d}.
}
\]

This bound includes arbitrary measurable sets. They need not be open, connected, invariant, or separated from the boundary of a local-gap domain. Gauge-invariant choices are appropriate for scalar source deletion, but not required for the observation inequality itself.

## The whole wider family is suppressed

The pinned source family theorem defines the full good four-unitary family, saturated under all spatial rotations, and its native-cap distance \(\rho_N\). Its wider open neighborhood

\[
\widehat{\mathcal U}_N=\{\rho_N<1/100\}\subset B_D(2)
\]

has

\[
\frac{|\widehat{\mathcal U}_N|}{|B_D(2)|}
\le e^{-\widehat\kappa_Nd},
\qquad
\widehat\kappa_N\longrightarrow13.3196607908\ldots>13.
\]

This complete cover already pays all gauges, spatial rotations and family parameters. Hence, for all sufficiently large \(N\),

\[
\boxed{
\|\mathbf1_{\widehat{\mathcal U}_N}\Pi_1\|^2
\le4e^{-d/8},
\qquad
\|\mathbf1_{\widehat{\mathcal U}_N}\Pi_1\|
\le2e^{-d/16}.
}
\]

The original source estimate used a buffer \(\rho_N\le1/200\), a window \([0,10]\), and an exponent of order \(N^{3/2}\). The new result controls the entire open neighborhood and has an exponent of order \(N^2\), on the smaller fixed window \([0,1]\). Both statements are valid at their stated windows.

For the narrower neighborhood \(\mathcal U_N=\{\rho_N<10^{-3}\}\), the source bound \(\kappa_N>24.7\) yields

\[
\|\mathbf1_{\mathcal U_N}\Pi_1\|^2
\le4e^{-(473/40)d}.
\]

The broader neighborhood is the more useful geometric removal; the narrower estimate is retained as a calibration.

## Exact point witness and original form source

For an exact original witness with \(2N\varepsilon_N\in[A,B]\), the source native dilation has eigenvalue

\[
E_N=\frac{2\varepsilon_N}{dN^{1/3}}
\le\frac{B}{dN^{4/3}}.
\]

It lies below \(1\) for sufficiently large \(N\). Its entire occupation of the wider neighborhood therefore obeys

\[
\boxed{
\|\mathbf1_{\widehat{\mathcal U}_N}\widetilde\Psi_N\|^2
\le4e^{-(N^2-1)/8}.
}
\]

This is a necessary condition on every exact massive-window witness. It also applies to zero states; it does not separate positive point spectrum from the zero kernel.

For a genuine source row \(T\) with \(\|T\|\le A\) and
\(q_{L_N}[Tu]\le e_N\|u\|^2\), decompose at the actual full spectral projection \(\Pi_1\). Positivity gives \(\|(1-\Pi_1)T\|\le\sqrt{e_N}\), and therefore

\[
\|\mathbf1_{\widehat{\mathcal U}_N}T\|
\le 2A e^{-d/16}+\sqrt{e_N}.
\]

This is the original source, with all spectators and correlations retained. Its lost Gram on the wider family is at most the square of the displayed bound. Thus an \(o(h)\) form source has \(o(h)\) lost Gram, with a much stronger geometric exponential than the prior distance-buffer argument.

A scalar cutoff supported in the wider neighborhood has its derivative error paid by this same observation whenever its derivative bound is supplied. This note does not assert a new heat-trace comparison or an unproved current derivative bound; the existing source interfaces remain available at their original scope.

## Remaining gap

The observation theorem converts paid volume directly into suppression of the entire actual low spectral space. It removes the margin penalty for this purpose and applies to any additional family whose full volume can be bounded.

A full negative answer still requires control of the complementary configurations and the unbounded exterior. The new estimate alone supplies neither an exact positive eigenvector nor a covering of every possible low-energy state by negligible sets.

