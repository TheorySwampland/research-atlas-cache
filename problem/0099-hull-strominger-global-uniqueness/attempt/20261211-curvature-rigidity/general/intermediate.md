# An upper trace exponent between three and four

This conditional argument is a draft awaiting final independent review.

## Theorem

Fix the [Atlas datum](../source.md), \(3<p\le4\) and \(K<\infty\). Define
\[
 m=1+\|R_g\|_{\infty,g},\qquad
 T=\operatorname{tr}_0g,\qquad
 \theta=1+\frac{p(5-p)}{(p-2)^2}.
\]
There exists \(\tau>0\) depending only on the datum, \(p,K\) such that every smooth normalized solution satisfying
\[
 \boxed{\qquad
 \int T^p\,dV_0\le K,\qquad
 \frac{a m^\theta}{\log^{\theta-2}(e+m)}<\tau
 \qquad}
 \tag{1}
\]
equals the [local pair](../local.md). Here \(\theta=2\) at \(p=4\), recovering the [fourth moment result](four.md), and \(\theta\to7\) as \(p\downarrow3\). For fixed \(3<p<4\), any fixed bound on \(a m^\theta\) suffices if \(a\) is sufficiently small.

This conditional estimate compares the ball growth of a positive \((1,1)\)-form with that of a truncated balanced form. We use a set of centers of positive mass where the same comparisons hold for all radii. The last step uses the Green energy of that set.

## Reduction to a concentrated measure

Assume there is a sequence of additional solutions with the moment bound in (1) and the curvature expression tending to zero. Then \(a m^2\to0\) since \(\theta\ge2\). Use
\[
 \epsilon=am,\quad
 \rho=(\omega^3/\omega_0^3)^{1/2},\quad Z=\operatorname{tr}_g g_0,\quad
 H=\rho Z,\quad\Psi=\rho^{-1}\omega^2/2,\quad
 d\mu=\rho\,dV_0,\quad d\nu=(1+H)dV_0 .
\]
The proof of (2)–(5) in [the original trace estimate](../trace.md) gives
\[
 \rho\ge c,\qquad H\le C T^2,\qquad
 \omega\longrightarrow\omega_0\quad\text{in measure}.
 \tag{2}
\]
For the last conclusion, that argument gives \(\|d\log\rho\|_{1,0}=o(1)\) and \(\int\rho^2dV_0\to\operatorname{Vol}_0(X)\) by the Hodge decomposition and the integral of the cube. The upper bound \(\rho^2\le(T/3)^3\) gives uniform integrability since \(p>3\). Poincaré and the lower bound give \(\rho\to1\) in measure. Then \(T-3\rho^{2/3}\ge0\) tends to zero in \(L^1\) by the fixed trace integral, proving the metric convergence.

Compare with the local solution \((\omega_*,h_*)\) in the original class. As in [the relative estimate](four.md), take \(v=\omega-\omega_*\), \(j=\min(1,|v|_0)\), \(U=\{|v|_0\le b\}\), \(V=X\setminus U\) with \(0<b<1/4\) fixed small, and write
\[
 z^2=\int j^2d\nu,\qquad
 d\lambda=(\mathbf1_U |dv|_g^2+\mathbf1_V |d\omega|_g^2)d\mu .
\]
Since \(H\) is bounded in \(L^{p/2}\), we have \(z\to0\). The estimates (2)–(6) of that proof use just the smallness of \(\epsilon\) and give
\[
 z>0,\qquad \lambda(X)\le C\epsilon z^2,\qquad
 \int_{|v|_0<2b}|\nabla^0 v|_0^2dV_0\le Cz^2 .
 \tag{3}
\]

Use two nested cutoffs
\[
 P=\min(1,16|v|_0/b),\qquad
 F=\min(1,(16|v|_0/b-1)_+).
\]
In particular \(F\le P\le Cj\), and \(P=1\) on the support of \(F\). Their fixed \(W^{1,2}\) norms are \(O(z)\) by (3), and \(H\) is bounded on the support of their derivatives. Sobolev gives \(|\{P=1\}|\le C z^3\), where set volume uses \(dV_0\).

The cutoff argument in [the fourth moment proof](four.md) between (8) and (9) still gives \(\|\vartheta v\|_{2,0}=o(z)\) for a smooth cutoff in \(|v|_0\) equal to one up to \(b/4\) and zero from \(b/2\) onwards. In fact
\[
 z^{-1}\int_{\{\vartheta\ne1\}}|v|_0dV_0\le C z^{3(1-1/p)-1}=o(1).
\]
Thus the normalized low difference has zero limiting harmonic projection. Its fixed \(W^{1,2}\) bound and the vanishing of the limiting exterior derivatives of the form and its trace follow from (3) as in [the closed current argument](closed.md). This proves the asserted vanishing by harmonicity.

Define
\[
 d\sigma=z^{-2}F^2H\,dV_0,\qquad
 d\Lambda=T^p dV_0+z^{-2}(|dF|_0^2+|dP|_0^2)dV_0
                      +(\epsilon z^2)^{-1}d\lambda .
\]
We suppress the index \(n\). The low difference just estimated accounts for \(o(z^2)\) of \(z^2\) on \(\{F<1\}\), where \(H\) is bounded. On \(\{F=1\}\) the background volume is \(O(z^3)\). Thus
\[
 \sigma\{F=1\}\ge1-o(1),\qquad
 \sigma(X)+\Lambda(X)\le C .
\]
Using \(P\) in (2)–(5) of [the mass estimate](mass.md), with \(X_1=z^2\), gives
\[
 \sigma(B_0(x,r))\le Cr^2,\qquad
 \int P_r^2d\sigma\le C z^2/r^2 .
 \tag{4}
\]
Here \(P_r\) is the fixed ball average for small \(r\). These two estimates use only the ball and smoothing arguments there. No uniform integrability of \(H^2\) is required.

## Selecting centers for every radius

Choose a finite collection of holomorphic charts with smaller relatively compact subcharts covering \(X\). After extraction one smaller subchart has \(\sigma\)-mass bounded below by a positive constant on \(\{F=1\}\). In the rest of the proof, centers are in this smaller subchart and balls \(B_r(x)\) are Euclidean coordinate balls, up to a fixed \(r_0>0\) with a uniform chart margin. Use Euclidean volume for the averages \(P_r\) here. Both inequalities in (4) still hold for these balls by comparison to background balls, since \(P\ge0\).

We can choose a set \(G\) of centers with \(\sigma(G)\ge c>0\) satisfying all of the following, for constants independent of the sequence index:
\[
 \begin{gathered}
 F(x)=1,\quad H(x)\ge c_1 z^{-2},\qquad
 \Lambda(B_r(x))\le C_1\sigma(B_r(x))\quad(0<r\le r_0),\\
 P_r(x)\le\eta\quad\text{if }r=2^{-k}r_0\ge Lz,\quad k\ge0 .
 \end{gathered}
 \tag{5}
\]
Fix \(0<\eta<p/16\). By (4) the union of failures of the last condition has mass at most \(C/(\eta^2L^2)\), so choose \(L\) large. At the smallest indicated dyadic radius \(r\in[Lz,2Lz)\), the set where \(F=1,\ P_r\le\eta\) has background volume at most \(C L^2 z^4\) by \(\|P-P_r\|_{2,0}\le Cr\|dP\|_{2,0}\). On the smaller subchart this ball-average inequality follows by the same fixed Poincaré estimate in the larger chart. The part where \(H<c_1z^{-2}\) thus costs at most \(C c_1L^2\) in \(\sigma\)-mass. Choose \(c_1\) small after \(L\).

For the ratio in (5) the set of centers with any violating radius has \(\sigma\)-mass at most \(C\Lambda(X)/C_1\). Here is the covering proof. Start with any finite list of positive radii and process violating balls in decreasing order of radius, selecting centers outside all previously selected open balls until every violating center is covered. At each radius only finitely many centers are needed by separation. The multiplicity is bounded by a dimensional constant. Indeed at any common point, the vectors to the selected centers make pairwise angles at least \(60^\circ\), since the distance between any two centers is at least the larger of their radii. A selected center itself cannot lie in a second selected ball. Summing the strict inequalities on the selected balls proves the mass estimate. Exhaust a countable dense set of radii by finite lists. For each solution both measures have densities, so ball masses are continuous in the radius. This proves the estimate for all radii together. Taking \(C_1\) large proves (5).

## Two bounds at a selected center

Fix \(x\in G\). Constants will be uniform on \(G\). Set \(M(r)=\sigma(B_r(x))\), \(q=z^{2/(p-2)}\) and \(\ell=\log(1/z)\), taking \(z\) small. First we have
\[
 m z^{\,2-4/p}\ge c\ell .
 \tag{6}
\]
Indeed let \(T_e\) be the trace of \(g\) in the holomorphic coordinate frame. It is comparable to \(T\), and \(\Delta_{\mathrm{Eucl}}\log T_e\ge-CmT\) by the holomorphic tuple log norm formula as in [the trace proof](../trace.md). For every \(s\le r_0\),
\[
 \int_{B_s(x)}T\,dV_0\le C s^{6-4/p}
\]
by Hölder and \(\int_{B_s}T^p\le C M(s)\le C s^2\). Thus the Euclidean ball submean bound for \(\log T_e\) has additive error \(C m r^{2-4/p}\), by integrating the spherical mean derivative. Use \(r\in[Lz,2Lz)\) from (5). At the center \(\log T_e(x)\ge\ell-C\) by (2), (5). The fraction \(\beta\) of this ball where \(P=1\) is at most \(\eta\), and \(T_e\) is bounded on the complement. Jensen on that fraction bounds the whole average from above by
\[
 C+(\beta/p)\log(C r^{-4}/\beta)\le C+(4\eta/p)\ell,
\]
interpreting the extra term as zero for \(\beta=0\). This proves (6).

Second, for each dyadic \(r=2^{-k}r_0\),
\[
 |B_r(x)\cap\operatorname{supp}F|\le C\min(r^6,z^2r^4).
 \tag{7}
\]
For \(r\ge Lz\), use \(P=1\) on this set, the average bound in (5) and Poincaré. The resulting upper bound is \(C r^2\int_{B_r}|dP|_0^2dV_0\le C r^2 z^2 M(r)\). For smaller radii the ball volume suffices.

## Comparing the two positive forms

Translate coordinates to \(w(x)=0\) and write \(\phi=|w|^2,\ \Omega_e=dd^c\phi,\ d^c=\tfrac i2(\bar\partial-\partial)\). Define
\[
 Q=F^2\omega,\quad
 N(r)=r^{-4}\int_{B_r} Q\wedge\Omega_e^2,\qquad
 J(r)=z^2 r^{-4} M(r).
\]
The following bounds hold for every radius up to \(r_0\):
\[
 J(r)\le C\min\big((z/r)^2,(r/q)^2\big),\qquad
 q J(r)\le C N(r),\qquad
 \int_{B_r} F^2 TH\,dV_0\le C z^2 q^{-1}M(r).
 \tag{8}
\]
For the first use (4) and
\[
 z^2 M(r)\le C\int_{B_r}T^2dV_0\le C M(r)^{2/p} r^{6-12/p}.
\]
For the second interpolate the square between the first and \(p\)-th powers in the measure \(F^2dV_0\):
\[
 z^2 M(r)\le C\big(r^4 N(r)\big)^{(p-2)/(p-1)} M(r)^{1/(p-1)} .
\]
For the last use \(H\le CT^2\) to write
\[
 TH\le C (T^p)^{1/(p-2)} H^{(p-3)/(p-2)}
\]
and apply Hölder in the same measure. All three calculations use the ratio in (5).

For a positive \((1,1)\)-form \(Q\) with Lipschitz coefficients, the ball formula gives
\[
 \sup_{0<r\le r_0}N(r)
 \le N(r_0)+C\sum_{k\ge0}r_k^{-3}\int_{B_{r_k}}|dQ|_0dV_0,\qquad
 r_k=2^{-k}r_0 .
 \tag{9}
\]
To check the error, use Stokes on a ball and then an annulus as in (14) of [the closed current calculation](closed.md). Here the boundary integral is that of \(Q\wedge d^c\log\phi\wedge dd^c\log\phi\). The annulus term \(Q\wedge(dd^c\log\phi)^2\) is nonnegative. The differentiated \(Q\) on the annulus costs at most \(C|w|^{-3}|dQ|_0\). The radius-\(r\) ball error is \(r^{-4}\int_{B_r}dQ\wedge d^c\phi\wedge\Omega_e\) up to sign, with the same bound since \(|w|\le r\). Summing over dyadic annuli proves (9).

Now \(N(r_0)\le C z^{3(1-1/p)}\le C z^2\) by the support volume and (1). The term from differentiating \(F\) in (9), at each dyadic radius, costs
\[
 C r^{-3}z M(r)^{1/2}\min(r^3,z r^2)
 \le C\min(zr,z^2)
\]
by (5), (7) and comparability where \(dF\ne0\). Its sum is \(O(z^2\ell)\). For the remaining term use \(|d\omega|_0\le C\sqrt{\rho TH}\,|d\omega|_g\) from [the three-form conversion](mass.md), applying the same bound to \(dv\) on \(U\), where \(d\omega_*=O(a)\) in fixed norm. This gives
\[
 \begin{aligned}
 r^{-3}\int_{B_r}F^2|d\omega|_0dV_0
 &\le C r^{-3}\lambda(B_r)^{1/2}
            \left(\int_{B_r}F^2TH\,dV_0\right)^{1/2}+Ca z^2 r\\
 &\le C\sqrt{\epsilon/q}\, r J(r)+Ca z^2 r
 \end{aligned}
\]
by (5), (7), (8).

Set \(N_*=\sup_{r\le r_0}N(r)\), finite for each solution. From (8), \(rJ(r)\le C\min(rN_*/q,z^2/r)\), so the sum of these terms over the dyadic radii is at most \(C z\sqrt{N_*/q}\) by splitting at the crossing of the two bounds. By (9) and Young's inequality
\[
 N_*\le C z^2\ell+C\frac{\sqrt\epsilon\,z}{q}\sqrt{N_*},\qquad
 \sup_r J(r)\le C\left(\frac{z^2\ell}{q}+\frac{\epsilon z^2}{q^3}\right).
 \tag{10}
\]

## The Green energy of the selected centers

Write \(\alpha=2-4/p\), so \(\alpha(\theta-1)=2(5-p)/(p-2)\). Thus
\[
 \frac{\epsilon z^2}{q^3}
 =\frac{a m^\theta}{(m z^\alpha)^{\theta-1}}.
\]
Put \(u=m z^\alpha\). By (6), \(u\ge c\ell\), so \(\log(e+m)\le C u\) from \(\log m=\log u+\alpha\ell\). Consequently the displayed quantity is \(o(1/\ell)\) by (1). Also \(z^2\ell/q=o(1/\ell)\) since \(p>3\). Uniformly for \(x\in G\), (10) now gives
\[
 \sum_{k\ge0} J(r_k)=o(1).
 \tag{11}
\]
Indeed the radii \(r_k\ge q^2\) number \(O(\ell)\), while at smaller radii use \((r_k/q)^2\) in (8) and sum the geometric series.

Let \(\sigma_G=\mathbf1_G\sigma\). The positive Green operator for \(1+\nabla_0^*\nabla_0\) has kernel bounded above by \(C(1+\operatorname{dist}_0^{-4})\) on the fixed six-dimensional background. For centers \(x\in G\) its potential of \(\sigma_G\) is at most
\[
 C+C\sum_{k\ge0}r_k^{-4}M(r_k)=o(z^{-2})
\]
uniformly, by (11) and the fixed chart margin. Integrating against \(\sigma_G\) shows \(\|\sigma_G\|_{H^{-1}}^2=o(z^{-2})\). The densities are bounded for each individual solution, so this Green energy identity can also be applied directly in fixed \(L^2\). But \(F=1\) on \(G\) and \(\|F\|_{W^{1,2}}\le Cz\), giving
\[
 0<c\le \sigma(G)=\int F\,d\sigma_G
 \le \|F\|_{W^{1,2}}\|\sigma_G\|_{H^{-1}}=o(1).
\]
This contradiction proves the theorem. The trace moment and curvature rate in (1) are extra assumptions on the solutions.
