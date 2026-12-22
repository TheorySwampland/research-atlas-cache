# A global form bound for the full color inertia

## Theorem

The previous batch classified a majority block within polynomial radius windows. This continuation gives a full-color statement throughout configuration space, including the origin and the entire exterior.

Use the exact native representation of the prescribed canonical operator,

\[
d=N^2-1,\qquad h=d^{-1},\qquad D=9d,\qquad
L_N=-h^2\Delta+2U+2\Phi\ge0,\qquad
\|\Phi(y)\|\le4\sqrt2|y|.
\]

Write \(\rho(y)=\max\{1,|y|\}\), \(Y_i=\sqrt N\,y_i\), and

\[
g_N(y)=
\inf_{\substack{A=A^*,\ \operatorname{Tr}A=0\\ A\ne0}}
\frac{\sum_{i=1}^{9}\|[A,Y_i]\|_{\rm HS}^2}{\|A\|_{\rm HS}^2}.
\]

This is the least eigenvalue of the full traceless color inertia \(N\Lambda_y\). Any commutant direction contributes zero; the definition does not discard zero eigenvalues.

For \(N\ge3\), put

\[
\epsilon_N(y)=\frac{1}{2^{26}N^{7/2}\rho(y)^5},\qquad
\mathcal B_N=\{y:g_N(y)<\epsilon_N(y)\},\qquad
\delta_N=2^{-20N}+\frac{\pi^2}{7d^2}.
\]

Then, for every vector in the original physical form domain,

\[
\boxed{
\|\mathbf1_{\mathcal B_N}u\|^2
\le4q_{L_N}[u]+\delta_N\|u\|^2.
}
\tag{1}
\]

In quadratic-form notation, \(\mathbf1_{\mathcal B_N}\le4L_N+\delta_NI\). Consequences include:

\[
\boxed{
\|\mathbf1_{\mathcal B_N}\mathbf1_{[0,E]}(L_N)\|^2
\le\min\{1,4E+\delta_N\};
}
\tag{2}
\]

\[
\boxed{
L_{N,\mathcal B_N}^D\ge\frac{1-\delta_N}{4}I>\frac6{25}I;
}
\tag{3}
\]

and, for an actual source map with \(\|T\|\le A\) and
\(q_{L_N}[Tv]\le e_N\|v\|^2\),

\[
\boxed{
T^*\mathbf1_{\mathcal B_N}T
\preceq(4e_N+\delta_NA^2)I.
}
\tag{4}
\]

In particular an original \(o(h)\) form source has \(o(h)\) Gram in the bad region. Equation (4) is an observation of the unchanged source. It does not assert that a sharp spatial deletion belongs to the form domain, or that a smooth cutoff with an unbounded exterior gradient preserves source energy.

For every exact original mass-window witness \(2N\varepsilon_N\le B\), the native eigenvalue is at most \(B/(dN^{4/3})\). Therefore

\[
\boxed{
\|\mathbf1_{\{g_N(y)\ge\epsilon_N(y)\}}\widetilde\Psi_N\|^2
\ge
1-2^{-20N}-\frac{4B}{dN^{4/3}}-\frac{\pi^2}{7d^2}.
}
\tag{5}
\]

There is no position-moment hypothesis and no exterior exception. This is a geometric necessary condition on every candidate witness. The original point-spectrum question remains unresolved.

## Source boundary

The source BFSS unit is read-only, pinned at
[104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/commit/104716666422a5bb310d009b335baf713fea58a5).
The only source inputs used here are the actual operator bound and the
[pointwise spectral cut](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-adaptive-block-inertia.md).

The complete operator-norm flag net is from the previous attempt,
[block geometry at commit 0e191fb](https://github.com/TheorySwampland/research-atlas-cache/blob/0e191fbb6a7b186836e88be76dfe007ab6f5dd20/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-cap-free-source-geometry/work/block-geometry.md).
Its subharmonic beta-moment argument is from that attempt's
[volume observation](https://github.com/TheorySwampland/research-atlas-cache/blob/0e191fbb6a7b186836e88be76dfe007ab6f5dd20/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-cap-free-source-geometry/work/volume-observation.md).

The new work is a partial-coordinate version of that observer, a positive radial comparison that supplies a global potential floor, and an all-profile shell sum. The target operator is never replaced.

## Partial-coordinate observation

Let \((x,z)\in\mathbb R^{D-M}\times\mathbb R^M\) be any orthogonal coordinate decomposition. Suppose

\[
H=-h^2(\Delta_x+\Delta_z)+V(x,z)\ge0,\qquad V(x,z)\ge-WI
\]

on its chosen reducing physical subspace. The physical projection need not factor between the tangent coordinate \(x\) and normal coordinate \(z\).

For \(W\ge0\), \(F\ge0\), \(b>0\), and \(W+F>0\),

\[
\boxed{
\left\|\mathbf1_{\{|z|\le b\}}\mathbf1_{[0,F]}(H)\right\|^2
\le
4\left[
\frac{2\sqrt{e(W+F)}\,b}
{h\sqrt{M(M+8)}}
\right]^M.
}
\tag{6}
\]

The minimum with one is implicit. This bound pays the normal dimension \(M\), not the ambient dimension \(D\).

### Weak Kato argument

Choose \(u\in\operatorname{Ran}\mathbf1_{[0,F]}(H)\), \(\|u\|=1\), and define

\[
U(x,z,t)=\bigl[\cosh(t\sqrt H/h)u\bigr](x,z),
\qquad
G(z,t)=\left(\int_{\mathbb R^{D-M}}\|U(x,z,t)\|_{\rm fiber}^2\,dx\right)^{1/2}.
\]

The spectral theorem gives

\[
\|G(\cdot,t)\|_{L^2_z}\le\cosh(|t|\sqrt F/h),\qquad
(\Delta_x+\Delta_z+\partial_t^2)U=VU/h^2.
\tag{7}
\]

For a compact symmetry restriction, the ambient weak equation follows by averaging arbitrary test functions. No factorization of physical states is used.

The potential lower bound implies global \(H^1\) control of \(U\) on every compact time interval from its spectral form energy. The positive matrix \(V+WI\) is form integrable there. For

\[
G_\varepsilon(z,t)
=\left(\int_x\|U\|^2+\varepsilon^2\right)^{1/2},
\]

test the weak lifted equation with
\(\varphi(z,t)U/G_\varepsilon(z,t)\), for \(\varphi\ge0\) smooth and compactly supported. First insert a compact cutoff in \(x\); the global gradient and potential-form bounds allow its removal. Since \(G_\varepsilon\) is independent of \(x\), the tangent term has the favorable sign

\[
\frac{\int_x\|\nabla_xU\|^2}{G_\varepsilon}\ge0.
\]

The remaining derivative-norm terms are nonnegative by Hilbert-space Cauchy--Schwarz. The potential term is at least
\(-W\int_x\|U\|^2/(h^2G_\varepsilon)\).
Letting \(\varepsilon\downarrow0\) yields

\[
(\Delta_z+\partial_t^2)G\ge-\frac W{h^2}G
\tag{8}
\]

in distributions. There is no varying Dirichlet fiber boundary.

Thus \(e^{\sqrt W\,s_2/h}G(z,t)\) is subharmonic in \(M+2\) variables. The previous mean-value and beta-moment calculation, with \(M\) replacing \(D\), gives for every \(s>0\)

\[
\left\|\mathbf1_{\{|z|\le b\}}\mathbf1_{[0,F]}(H)\right\|^2
\le
\left[\frac{2(M+2)}{M+4}\right]^2
\left(\frac bs\right)^M
\exp\left[\frac{2(W+F)s^2}{h^2(M+8)}\right].
\tag{9}
\]

Its elementary probability input is the normalized disk density
\((M+4)(1-t^2-s_2^2)^{M/4}/(4\pi)\), whose beta moments imply
\(\mathbb E e^{At+Bs_2}\le e^{(A^2+B^2)/(M+8)}\).
Optimize (9) at

\[
s^2=\frac{h^2M(M+8)}{4(W+F)}
\]

and bound its prefactor by \(4\) to obtain (6).

## A global potential floor at each shell

Set \(a_0=8\sqrt2\). For \(R\ge1\), let \(H_R\) be the Friedrichs realization on the canonical physical core of

\[
H_R=L_N+a_0(|y|-4R)_+I.
\tag{10}
\]

It is nonnegative because the added scalar form is nonnegative. Its potential satisfies the global pointwise bound

\[
V_R(y)\ge-a_0|y|+a_0(|y|-4R)_+
\ge-4a_0R\,I=-32\sqrt2 R\,I.
\tag{11}
\]

It agrees with the original form on vectors supported in \(B_D(4R)\). This auxiliary realization is only a proof device; the final left sides in (1)--(5) refer to the original Hamiltonian.

Apply (6) to \(H_R\) with

\[
F=R,\qquad W=32\sqrt2 R,\qquad
c_0=1+32\sqrt2,\qquad K_0=\frac{\sqrt{ec_0}}4.
\tag{12}
\]

## The complete profile estimate

For a profile \(\boldsymbol n=(n_j)\) define

\[
q=N^2-\sum_jn_j^2,\qquad
e_{\boldsymbol n}(y)=\min_P\|y-\mathsf E_Py\|.
\]

At a fixed flag, the off-block coordinate space has dimension \(M=9q\). All block coordinates, including every relative scalar center, are integrated as tangent coordinates.

Choose

\[
\theta=N^{-1},\qquad
\eta_R=\eta_0\theta^{5/8}R^{-3/4},\qquad
\eta_0=2^{-6},\qquad
\delta=\eta_R\frac{\sqrt q}{N}.
\tag{13}
\]

Every nontrivial profile has \(q\ge2N-2\ge\theta N^2=N\). If \(|y|\le2R\), a nearest block projection has norm at most \(2R\). The complete \(q\)-dimensional flag net at unitary mesh \(\delta/(32R)\) therefore covers the moving tube by at most

\[
\left(1+\frac{64\pi R}{\delta}\right)^q
\le
\left[(1+64\pi)\frac R{\eta_R}\frac N{\sqrt q}\right]^q
\tag{14}
\]

fixed-flag tubes of width \(9\delta/8\). Here \(\delta\le R\), as follows directly from (13).

For each such fixed tube, (6) and
\(\sqrt{9q(9q+8)}\ge9q\) give

\[
\left\|\mathbf1_{\{e_P\le9\delta/8\}}
\mathbf1_{[0,R]}(H_R)\right\|^2
\le
4\left[K_0\eta_R\sqrt R\,\theta^{-1/2}\right]^{9q}.
\tag{15}
\]

Multiplying by (14) gives the complete profile bound

\[
4\left[(1+64\pi)K_0^9\theta^{-5}
\eta_R^8R^{11/2}\right]^q.
\tag{16}
\]

The choice \(\theta^{5/8}\) cancels \(\theta^{-5}\); the radius exponent becomes \(-1/2\). Elementary constants suffice:

\[
1+64\pi<2^9,\qquad
K_0<\frac{\sqrt{147}}4<4,
\]
\[
(1+64\pi)K_0^9\eta_0^8
<2^{9+18-48}=2^{-21}.
\tag{17}
\]

The first inequalities use only \(\pi<4\), \(e<3\) and \(\sqrt2<3/2\).

Let

\[
f_{\rm all}(y)=
\min_{\boldsymbol n\ {\rm nontrivial}}
\frac{Ne_{\boldsymbol n}(y)}{\sqrt{q(\boldsymbol n)}}.
\tag{18}
\]

This is exactly the source \(f_{1/N}\); no nontrivial profile is omitted. Summing at most \(2^{N-1}\) profiles, each with \(q\ge2N-2\), gives

\[
\boxed{
\left\|\mathbf1_{\{|y|\le2R,\ f_{\rm all}\le\eta_R\}}
\mathbf1_{[0,R]}(H_R)\right\|^2
\le A_N(R):=2^{43-41N}R^{-(N-1)}.
}
\tag{19}
\]

The sum is applied to the squared observation of each individual vector before taking the supremum. No multiplier is commuted through a spectral projection.

## Return to an arbitrary original form vector

Take any \(u\in D(q_{L_N})\). Choose a radial angle

\[
\vartheta_R(y)=\frac\pi2
\operatorname{clip}\!\left(\frac{|y|-2R}{2R},0,1\right),
\qquad
\chi_R=\cos\vartheta_R,\qquad
\zeta_R=\sin\vartheta_R.
\]

Then \(\chi_R=1\) on \(B_D(2R)\), \(\chi_R=0\) outside \(B_D(4R)\), and

\[
\chi_R^2+\zeta_R^2=1,\qquad
|\nabla\chi_R|^2+|\nabla\zeta_R|^2
\le\frac{\pi^2}{16R^2}.
\tag{20}
\]

The original scalar IMS formula and nonnegativity of its complementary physical form imply

\[
q_{H_R}[\chi_Ru]=q_{L_N}[\chi_Ru]
\le q_{L_N}[u]+\frac{\pi^2h^2}{16R^2}\|u\|^2.
\tag{21}
\]

The added radial potential vanishes on \(\chi_Ru\). Lipschitz form approximation justifies (20)--(21); no eigenvalue equation is assumed.

Split \(\chi_Ru\) by the actual auxiliary projection \(\mathbf1_{[0,R]}(H_R)\). Its high component obeys

\[
\|\mathbf1_{(R,\infty)}(H_R)\chi_Ru\|^2
\le \frac{q_{L_N}[u]}R+\frac{\pi^2h^2}{16R^3}\|u\|^2.
\]

For any subset \(S\) of the radius-\(2R\) tube in (19), it follows that

\[
\boxed{
\|\mathbf1_Su\|^2
\le2A_N(R)\|u\|^2+
\frac{2q_{L_N}[u]}R+
\frac{\pi^2h^2}{8R^3}\|u\|^2.
}
\tag{22}
\]

The auxiliary operator has disappeared from the observed vector and its energy. Equation (22) retains the original source and requires no upper-radius bound.

## One shell sum for all of configuration space

Set \(R_k=2^k\). Partition the coordinate space, up to null boundaries, into

\[
\mathcal A_0=\{|y|\le2\},\qquad
\mathcal A_k=\{2^k<|y|\le2^{k+1}\},\quad k\ge1.
\]

For \(y\in\mathcal A_k\), \(\rho(y)\ge R_k\), also for \(k=0\). Hence

\[
\mathcal T_N=
\left\{y:
f_{\rm all}(y)\le
\eta_0N^{-5/8}\rho(y)^{-3/4}
\right\}
\tag{23}
\]

is, on each \(\mathcal A_k\), contained in the tube of (19) at \(R=R_k\). Summing (22) gives

\[
\begin{aligned}
\|\mathbf1_{\mathcal T_N}u\|^2
\le{}&
2^{44-41N}\sum_{k\ge0}2^{-k(N-1)}\|u\|^2\\
&+2\sum_{k\ge0}2^{-k}q_{L_N}[u]
+\frac{\pi^2h^2}{8}\sum_{k\ge0}2^{-3k}\|u\|^2\\
\le{}&
4q_{L_N}[u]
+\left(2^{45-41N}+\frac{\pi^2h^2}{7}\right)\|u\|^2\\
\le{}&
4q_{L_N}[u]+\left(2^{-20N}+\frac{\pi^2h^2}{7}\right)\|u\|^2.
\end{aligned}
\tag{24}
\]

For \(N\ge3\), the first geometric series is at most \(2\), and \(45\le21N\) proves the last inequality. There is no divergent sum of source budgets: the energy at shell \(R_k\) is divided by \(R_k\).

## From the profile distance to every color direction

At the actual point \(y\), use

\[
M_y=\sqrt N\,\rho(y),\qquad
\eta(y)=\eta_0N^{-5/8}\rho(y)^{-3/4},
\qquad
\epsilon(y)=\frac{\eta(y)^4}{4M_y^2}
=\epsilon_N(y).
\tag{25}
\]

The cap is valid because
\(\sum_iY_i^2\preceq N|y|^2I\preceq M_y^2I\).
The pointwise threshold is set using this actual \(\rho(y)\), before any comparison with a shell radius.

The source spectral-cut estimate at the full root block gives

\[
g_N(y)<\epsilon(y)
\ \Longrightarrow\
\exists\hbox{ nontrivial binary profile }\boldsymbol n:
\quad
e_{\boldsymbol n}(y)^2
\le 2M_y\sqrt{\epsilon(y)}
\frac{q(\boldsymbol n)}{N^2}.
\tag{26}
\]

For clarity, this is the source's median/coarea argument applied to a traceless Hermitian color Rayleigh vector. Its row-sum bound is \(M_y^2\). It retains the two native off-block rectangles, so the resulting \(q\) is the actual broken color dimension; relative centers are not removed.

By (25), the right side of (26) is
\(\eta(y)^2q/N^2\). Therefore

\[
\mathcal B_N=\{g_N<\epsilon_N\}\subset\mathcal T_N.
\tag{27}
\]

Combine (24) and (27) to prove (1). Only one spectral cut is needed; there is no measurable selection of a hierarchy. The strict bad-set inequality leaves the non-strict full gap \(g_N\ge\epsilon_N\) on its complement.

## Spectral, Dirichlet and source consequence

Equation (2) follows from (1) and the spectral theorem. The set \(\mathcal B_N\) is gauge and spatial-rotation invariant and open, since \(g_N\) and \(\rho\) are continuous. Every vector in the ordinary Dirichlet form domain on \(\mathcal B_N\), extended by zero, has its entire norm on \(\mathcal B_N\). Equation (1) therefore gives (3).

The explicit constant is positive at every stated rank: for \(N\ge3\), \(d\ge8\), and

\[
\delta_N
\le2^{-60}+\frac{\pi^2}{448}
<\frac1{25}.
\]

Thus \((1-\delta_N)/4>6/25\). This is a true physical Dirichlet gap on an unbounded domain, not a multiplication-potential or heat-majorant statement.

Applying (1) to \(Tv\) gives (4) without changing \(T\). In particular
\(e_N=o(h)\) and bounded \(A\) imply observed bad Gram \(o(h)\), because
\(\delta_N=O(h^2)+O(2^{-20N})\).

A bounded-domain restriction can inherit the same form inequality by zero extension. No claim is made that the characteristic deletion or an arbitrarily narrow exterior cutoff preserves source energy. The global tube width shrinks with \(\rho\), and derivative costs must still be paid in any such construction.

## Exact mass-window witness and remaining task

The native operator is related to the prescribed canonical one by the exact dilation identity

\[
L_N=\frac{2}{dN^{1/3}}\,
\mathcal D_Nh_N\mathcal D_N^{-1}.
\]

Hence \(2N\varepsilon_N\le B\) implies
\(E_N\le B/(dN^{4/3})\), and (2) proves (5). The lost probability is
\(O_B(N^{-10/3})+O(N^{-4})+O(2^{-20N})\).

The theorem gives the original tuple a full color gap on almost all of every possible massive-window state, at every radius. It does not imply a gap of \(L_N\), spatial tightness, an inverse-inertia moment on the discarded set, or a bound on the surviving signed current.

The radius decay matters. The removed block distance is proportional to \(\rho^{-3/4}\), while a separated-channel oscillator has width proportional to \(\rho^{-1/2}\) at fixed rank. Thus low-energy scattering remains compatible with the theorem. A further dynamical input on the surviving region is still needed to decide positive point-spectrum accumulation.

