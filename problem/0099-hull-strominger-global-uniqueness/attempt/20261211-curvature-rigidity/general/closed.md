# Concentration on compact analytic curves under two trace bounds

## Result

Fix the [Atlas datum](../source.md). For a sequence of smooth normalized solutions write
\[
 T=\operatorname{tr}_0g,\qquad Z=\operatorname{tr}_g g_0,\qquad
 \rho=(\omega^3/\omega_0^3)^{1/2},\qquad
 \Psi=\rho^{-1}\omega^2/2,\qquad H=\rho Z .
\]
We suppress the sequence index \(n\) when convenient. The positive form \(\Psi\) is closed and \(\omega_0\wedge\Psi=H\,dV_0\). All set volumes and unmarked function spaces below use the fixed background. Assume
\[
 \epsilon=a(1+\|R_g\|_{\infty,g})\longrightarrow0,\qquad
 \sup_n\int_X(T^2+H^2)\,dV_0<\infty .
 \tag{1}
\]

**Theorem.** Under (1), \(\omega\to\omega_0\) in measure. If there are infinitely many solutions different from the [local pair](../local.md), pass to a subsequence of those solutions. After further extraction there is a nonzero positive **\(d\)-closed** current \(\mathcal C\) of bidegree \((2,2)\) supported on the closed set
\[
 E=X\setminus\bigcup\left\{U\text{ open}:
 \lim_{\delta\downarrow0}\ \sup_n\,
 \sup_{\substack{A\subset U\\0<|A|\le\delta}}
 |A|^{-1/2}\int_A H_n\,dV_0=0\right\}.
 \tag{2}
\]
The sets \(A\) are measurable. The union can be defined using the original sequence. The conclusion also holds for the smaller exceptional set obtained by using just the extracted subsequence.

More precisely, write
\[
 H_n^2\,dV_0\rightharpoonup 9\,dV_0+\gamma,\qquad
 \sigma=\omega_0\wedge\mathcal C .
\]
Then \(\gamma\) is a nonnegative measure and the current can be chosen so that
\[
 0<\sigma(X)<\infty,\qquad
 \sigma(B_0(x,s))\le C s^2,\qquad
 \sigma(A)\le C\gamma(A)^{1/3}
 \tag{3}
\]
for all Borel sets \(A\). Thus the trace measure is absolutely continuous with respect to the excess in the squared balanced trace.

In fact the Lelong number of \(\mathcal C\) is positive at \(\sigma\)-almost every point. Consequently
\[
 \mathcal C=\sum_j m_j[Y_j],\qquad m_j>0 ,
\]
with a finite or countable family of irreducible compact analytic curves \(Y_j\subset E\). At least one such curve \(Y\) satisfies
\[
 \int_Y\omega_0\le C,\qquad \gamma(Y)\ge c_0>0
\]
with constants depending only on the fixed data and the bound in (1).

It follows that equality to the local pair holds on a tail if \(E\) contains no compact analytic curve. Another sufficient condition is that every possible \(\gamma\) gives zero mass to each such curve. These are conditional statements. The argument allows concentration of \(H_n^2\) and gives a necessary condition for it to obstruct uniqueness.

## A truncation at finitely many levels

Put \(d\mu=\rho\,dV_0\) and let \(\mathcal T\) denote Chern torsion. Equations (7)–(10) of [the mass calculation](mass.md) use only a bound on \(\int H\,dV_0\) to obtain
\[
 \int|\mathcal T|_g^2d\mu\le C\epsilon\int H\,dV_0=o(1).
\]
The three-form conversion there costs at most \(\sqrt{\rho TH}\), and the torsion trace controls \(d\log\rho\) in \(g\). Hence
\[
 \|d\omega\|_1+\|d\sqrt\rho\|_1
 \le C\left(\int|\mathcal T|_g^2d\mu\right)^{1/2}
       \left(\int (TH+T)\,dV_0\right)^{1/2}=o(1).
 \tag{4}
\]
Since \(\rho^{2/3}\le T/3\), Poincaré gives \(\rho\to c\ge0\) in measure on a subsequence. We show that
\[
 \int H\,dV_0\longrightarrow3c\operatorname{Vol}_0(X).
 \tag{5}
\]
The issue is the pairing of two factors bounded only in \(L^2\).

Use the fixed de Rham Hodge projection and Green operator. The prescribed harmonic part gives
\[
 \omega=\omega_0+d\alpha_n+e_n,\qquad
 \alpha_n=d^*G_d\omega,\qquad e_n=d^*G_d d\omega .
\]
We have \(\|\alpha_n\|_{W^{1,2}}\le C\) by elliptic estimates and (1), and \(\|e_n\|_1\to0\) by (4) and the integrable order-minus-one kernel. Embed the real cotangent bundle smoothly into a trivial Euclidean bundle using finitely many charts and a partition of unity, and let \(u_n\) denote the image of \(\alpha_n\). Take \(M_n\) to be the Hardy–Littlewood maximal function of \(|u_n|+|du_n|\). Its \(L^2\) norm is bounded uniformly. In particular
\[
 \sum_{k\ge0}2^{2k}|\{M_n>2^k\}|\le C
\]
by summing the geometric series pointwise. Fix a large integer \(K\). For each \(n\) choose some integer \(K\le k\le2K\) with
\[
 L=2^k,\qquad D_n=\{M_n>L\},\qquad L^2|D_n|\le C/K .
 \tag{6}
\]

On \(X\setminus D_n\), the components of \(u_n\) are bounded by \(L\) and are \(CL\)-Lipschitz. For two nearby points at distance \(r\), compare the values to their ball averages at radius \(r\) by telescoping the averages at radii \(2^{-j}r\). Poincaré bounds the sum at each point by \(Cr M_n\) there. Comparing the two averages on a common ball of radius \(3r\) has the same cost. At larger separations the value bound suffices. Extend each component by the McShane formula and truncate to \([-L,L]\). Apply a smooth left inverse of the bundle embedding to obtain a Lipschitz one-form \(\widetilde\alpha_n\) with
\[
 |\widetilde\alpha_n|_0+|\nabla^0\widetilde\alpha_n|_0\le CL,\qquad
 d\widetilde\alpha_n=d\alpha_n\quad\text{a.e. on }X\setminus D_n .
\]
The derivative equality follows at almost every density point of the coincidence set by differentiability.

Set \(\widetilde\omega_n=\omega_0+d\widetilde\alpha_n\). Closedness of \(\Psi_n\) and Stokes for a Lipschitz primitive give
\[
 \int\widetilde\omega_n\wedge\Psi_n=\int H_n\,dV_0 .
\]
On \(D_n\) the absolute integral on the left is at most \(CL|D_n|^{1/2}\|H_n\|_2\le C K^{-1/2}\). For fixed \(K\) the forms
\[
 \mathbf1_{X\setminus D_n}\big(\widetilde\omega_n\wedge\Psi_n-3c\,dV_0\big)
\]
converge to zero in measure. Indeed \(\omega_n\wedge\Psi_n=3\rho_n\,dV_0\) and \(\widetilde\omega_n-\omega_n=-e_n\) on that set, while \(e_n\to0\) in measure and \(H_n\) is bounded in \(L^2\). These truncated differences are bounded in \(L^2\) with a constant depending on \(K\) by \(L\le 2^{2K}\). Their integrals thus tend to zero. The constant term on \(D_n\) costs at most \(3c|D_n|\). Taking first \(n\to\infty\), then \(K\to\infty\), proves (5).

Now \(\int T\,dV_0=3\operatorname{Vol}_0(X)\) and the \(L^2\) bound on \(T\) force \(\int\sqrt T\,dV_0\) bounded below by interpolation. Since \(H\ge\sqrt{T/3}\), (5) gives \(c>0\). The inequalities \(H\ge3\rho^{1/3}\) and \(T\ge3\rho^{2/3}\) give \(c\ge c^{1/3}\) and \(1\ge c^{2/3}\) by Fatou. Therefore \(c=1\) and \(\int(T-3\rho^{2/3})\,dV_0\to0\). Equality in the arithmetic and geometric mean inequality at determinant one gives \(\omega\to\omega_0\) in measure. The argument applies to every subsequence, so the convergence holds for the full sequence.

## The normalized difference on a comparable region

Suppose infinitely many solutions are additional and retain just those solutions. Use the [harmonic adjustment](../distortion-threshold.md) near \(\omega_0\), with a fixed sufficiently small \(0<b<1/4\). The nearby local pair \((\omega_*,h_*)\) converges to \((\omega_0,h_0)\) in \(C^2\) and satisfies
\[
 H_0[\vartheta v]=0,\qquad v=\omega-\omega_* .
\]
Here \(H_0\) is the fixed harmonic projector and \(\vartheta\) is a smooth cutoff in \(|\omega-\omega_0|_0\), one up to \(b/4\) and zero from \(b/2\) onwards. This adjustment needs only convergence in measure. Define
\[
 \begin{gathered}
 j=\min(1,|v|_0),\quad d\nu=(1+H)dV_0,\qquad
 z^2=\int j^2d\nu,\\
 y^2=\int_{|v|_0\le b}|dv|_g^2d\mu+
      \int_{|v|_0>b}|d\omega|_g^2d\mu .
 \end{gathered}
\]
We have \(z\to0\) by convergence in measure and the \(L^2\) bound on \(H\). If \(z\le Cy\) held along the sequence, [the bounded bundle test](gauge-cutoff.md) would give equality to the adjusted pair on a tail, and the prescribed harmonic projection would fix its parameter to zero. We may therefore pass to
\[
 z>0,\qquad y/z\longrightarrow0 .
 \tag{7}
\]
By [the two-section estimate](../moment.md), as used in (12) of [the mass argument](mass.md),
\[
 \int_{|v|_0<2b}|\nabla^0 v|_0^2dV_0\le C(y^2+z^2)\le C'z^2 .
 \tag{8}
\]
Only \(\int_{|v|_0>b} Z\,d\mu\le C z^2\) is needed on the high region in this estimate.

The sequence \(\vartheta v/z\) is bounded in fixed \(W^{1,2}\) by (8). On the transition one has \(b/8\le |v|_0\le b\) eventually, so its volume is \(O(z^2)\) and \(\|d\vartheta\|_2=O(z)\) by (8) and bounded derivatives of the references. Every strong \(L^2\) subsequential limit is closed and has constant trace. In fact on the support put \(w=\log(\omega^3/\omega_*^3)\). The torsion trace difference gives \(|dw|_0\le C(|dv|_0+o(1)j)\). Thus \(d(\vartheta v/z)\) and \(d(\vartheta w/z)\) tend to zero in \(L^1\) by (7), since the terms differentiating \(\vartheta\) cost \(O(z)\) by Cauchy–Schwarz. Also \(w=\operatorname{tr}_*v+O(|v|_0^2)\) there, so \(\vartheta w/z-\operatorname{tr}_0(\vartheta v/z)\to0\) in \(L^1\). The Kähler star identity makes the limit harmonic, and the adjustment gives zero harmonic projection. Rellich compactness now yields
\[
 \|\vartheta v/z\|_2\longrightarrow0 .
 \tag{9}
\]

## The closed current

Let \(F=\min(1,8|v|_0/b)\) and \(A_n=\{|v|_0\ge b/8\}\). We have \(F\le Cj\), and \(dF\) vanishes almost everywhere outside the comparable region. Thus (8) gives
\[
 \int F^2d\nu+\int|dF|_0^2dV_0\le C z^2,\qquad
 H\le C\quad\text{a.e. where }dF\ne0.
 \tag{10}
\]
Sobolev in dimension six gives \(|A_n|\le\int F^3dV_0=O(z^3)\). On its complement \(\vartheta=1\) eventually and \(H\) is bounded. Thus by (9)
\[
 \int_{X\setminus A_n}F^2d\nu=o(z^2),\qquad
 \int_X F^2dV_0=o(z^2).
 \tag{11}
\]
In particular almost all of \(z^2\) comes from \(A_n\), and the \(dV_0\) part there is negligible. The positive forms
\[
 \mathcal C_n=z^{-2}F^2\Psi,\qquad
 \sigma_n=\omega_0\wedge\mathcal C_n=z^{-2}F^2H\,dV_0
\]
have masses bounded above by (10) and below by \(1-o(1)\) since \(j\le F\). Moreover
\[
 \|d\mathcal C_n\|_1\le C z^{-2}\|F\|_2\|dF\|_2=o(1)
\]
by (10)–(11) and \(d\Psi=0\). Weak compactness of the coefficient measures gives the nonzero positive closed limit \(\mathcal C\) and \(\sigma_n\rightharpoonup\sigma\) after extraction. The ball estimate (3) of [the mass argument](mass.md) applied with \(X_1=z^2\) bounds \(\sigma_n(B_0(x,s))\le C s^2\), and the same holds for the limit.

## Location and size of the trace measure

Write \(F_s\) for the fixed ball average of \(F\) at radius \(s=L z\), with \(L\ge1\) fixed while \(n\to\infty\). Equation (5) of [the mass argument](mass.md) uses just (10), giving
\[
 \int F_s^2d\sigma_n\le C/L^2 .
\]
Since \(\|F-F_s\|_2\le C s\|dF\|_2\), the set \(B_n=A_n\cap\{F_s<1/2\}\) has fixed volume at most \(C L^2 z^4\). For any Borel set \(U\), splitting into the low region in (11), the region with \(F_s\ge1/2\) and the remaining set gives
\[
 \sigma_n(U)\le o(1)+C/L^2+z^{-2}\int_{U\cap B_n}H_n\,dV_0 .
 \tag{12}
\]
If \(U\) is open and satisfies the condition in (2), the last term is \(o_L(1)\) as \(n\to\infty\) at fixed \(L\). Thus \(\sigma(U)=0\) by weak convergence and then \(L\to\infty\). This proves the support assertion.

Extract also a weak measure limit of \(H_n^2dV_0\). On \(X\setminus A_n\) the balanced trace is bounded and \(H_n\to3\) in measure, so \(\mathbf1_{X\setminus A_n}H_n^2\to9\) in \(L^1\). Consequently \(\mathbf1_{A_n}H_n^2dV_0\rightharpoonup\gamma\ge0\). Cauchy–Schwarz bounds the last term of (12) by \(CL(\int_{U\cap A_n}H_n^2dV_0)^{1/2}\). For open \(U\) it follows that
\[
 \sigma(U)\le C/L^2+C L\gamma(\overline U)^{1/2}.
\]
Shrink open neighborhoods to any compact set and use inner regularity to get this inequality with the same Borel set on both sides. Choose \(L=\gamma(A)^{-1/6}\) for \(0<\gamma(A)\le1\), and take \(L\to\infty\) for \(\gamma(A)=0\). The total mass bound handles larger values and proves (3).

## Density at the scale of the difference

We next show that for every \(0<\eta<1/2\) there are \(D_\eta,c_\eta>0\) such that
\[
 \sigma_n(B_0(x,D_\eta z))\ge c_\eta z^2
 \tag{13}
\]
outside a set of \(\sigma_n\)-mass at most \(\eta\), for all large \(n\). Constants here can be chosen using only \(\eta\), the data and the bound in (1).

Choose a large fixed \(L\) and small fixed \(\delta>0\). By the estimate preceding (12), the \(\sigma_n\)-mass where \(F_{Lz}>1/4\) is bounded by \(C/L^2\). In the opposite direction
\[
 \sigma_n\{F_{\delta z}<1/2\}\le o(1)+C\delta .
\]
Indeed outside \(A_n\) use (11). Within \(A_n\), the volume of this set is at most \(C\delta^2 z^4\) by the same ball-average estimate, so use Cauchy–Schwarz and (1). Choose \(L,\delta\) so the two exceptional masses together are below \(\eta/2\) eventually.

At each remaining center \(x\) put \(B=B_0(x,Lz)\). The averages over \(B_0(x,\delta z)\) and \(B\) differ by at least \(1/4\). Thus
\[
 c(\delta z)^6\le\int_B |F-F_{Lz}(x)|^2dV_0
 \le C(Lz)^2\int_B|dF|_0^2dV_0
\]
by Jensen and the fixed small-ball Poincaré inequality. Each such ball accounts for at least \(c_{\delta,L} z^4\) of the gradient integral in (10). A maximal disjoint family therefore has at most \(C_{\delta,L}z^{-2}\) members, and their doubled balls cover the remaining centers. Discard the doubled balls of \(\sigma_n\)-mass below \(c_\eta z^2\), with \(c_\eta\) small enough that their total mass is at most \(\eta/2\). Every point in a retained doubled ball has that entire ball within distance \(4Lz\). This proves (13).

## Local monotonicity with an error

We must propagate (13) to radii independent of \(n\). We give the error estimate because the forms \(\mathcal C_n\) before passage to the limit have only approximate closedness.

Use finitely many holomorphic charts with uniformly positive interior margins on smaller charts covering \(X\). For a center \(x\) in a smaller chart translate the coordinates to \(w(x)=0\), let \(\phi=|w|^2\), and denote the coordinate ball of radius \(r\) by \(B'_r\). There are fixed \(A\ge1\) and \(r_*>0\) such that for \(r\le r_*\)
\[
 B_0(x,r/A)\subset B'_r\subset B_0(x,Ar),\qquad
 A^{-1}\omega_0\le dd^c\phi\le A\omega_0 ,
 \qquad d^c=\tfrac i2(\bar\partial-\partial).
\]
Write
\[
 N_n(r)=r^{-2}\int_{B'_r}\mathcal C_n\wedge dd^c\phi,\qquad
 J_n(r)=\int_{B'_r}d\mathcal C_n\wedge d^c\phi .
\]
For \(0<r<R\le r_*\), Stokes on the two balls and their annulus gives
\[
 \begin{aligned}
 N_n(R)-N_n(r)
 &=\int_{B'_R\setminus B'_r}\mathcal C_n\wedge dd^c\log\phi
   +\int_{B'_R\setminus B'_r}d\mathcal C_n\wedge d^c\log\phi\\
 &\quad-R^{-2}J_n(R)+r^{-2}J_n(r).
 \end{aligned}
 \tag{14}
\]
Indeed \(d^c\log\phi=r^{-2}d^c\phi\) on the inner sphere, with the corresponding identity on the outer sphere. Lipschitz coefficients suffice by smoothing in the chart. The first term is nonnegative. Since \(|d^c\log\phi|_0\le C/|w|\) off the center and \(r^{-2}|d^c\phi|_0\le C/|w|\) inside \(B'_r\), all three errors together are bounded in absolute value by
\[
 C P_n(x),\qquad
 P_n(x)=\int_X\frac{|d\mathcal C_n(y)|_0}{\operatorname{dist}_0(x,y)}\,dV_0(y).
\]
This comparison uses only the chosen chart and no derivative of a spatial cutoff.

The uniform ball bound for \(\sigma_n\) gives
\(\sup_y\int_X\operatorname{dist}_0(x,y)^{-1}d\sigma_n(x)\le C\)
by summing the dyadic annuli. Hence
\[
 \int P_n\,d\sigma_n\le C\|d\mathcal C_n\|_1=o(1).
 \tag{15}
\]
In particular a small total variation error suffices after averaging over the centers, even though the inner radius in (14) tends to zero.

For a center satisfying (13) take \(r=A D_\eta z\). Then \(N_n(r)\ge b_\eta>0\). By (15) the centers where \(CP_n>b_\eta/2\) have \(\sigma_n\)-mass \(o(1)\). Thus there are measurable sets \(G_n\) with
\[
 \sigma_n(X\setminus G_n)\le\eta+o(1),\qquad
 \sigma_n(B_0(x,s))\ge b'_\eta s^2
 \quad (x\in G_n,\ A^2D_\eta z\le s\le r_*) .
 \tag{16}
\]
This follows by taking \(R=s/A\) in (14). The constants in (16) are uniform across the finite set of charts.

## Passage to analytic curves

For fixed \(\eta\) pass to a weak limit \(\lambda\) of \(\mathbf1_{G_n}\sigma_n\). Then \(0\le\lambda\le\sigma\) and \(\lambda(X)\ge\sigma(X)-\eta\). For \(x\in\operatorname{supp}\lambda\) and \(0<s\le r_*\), the ball \(B_0(x,s/4)\) meets \(G_n\) eventually by weak convergence. Apply (16) at a point of this intersection with radius \(s/2\). The resulting ball lies in \(\overline B_0(x,3s/4)\), so passage to the limit on that closed ball gives
\[
 \sigma(B_0(x,s))\ge b'_\eta s^2/4 .
\]
Comparing with coordinate balls gives a positive lower bound \(b''_\eta\) for the Lelong number of the positive closed current \(\mathcal C\) throughout \(\operatorname{supp}\lambda\). The Lelong number here is the small-radius limit of the coordinate mass ratio as in (14), up to a fixed normalization. As \(\eta\) was arbitrary, the set of zero Lelong number has \(\sigma\)-measure zero.

By [Siu's analyticity theorem, Demailly, Chapter III, Corollary 8.5](https://www-fourier.ujf-grenoble.fr/~demailly/source_files/analgeom/agbook.pdf#page=174), each positive upper level of the Lelong number is analytic of dimension at most one. Use the countable levels \(1/k\). Isolated points and intersections of distinct irreducible curves have zero trace mass by (3). On each irreducible curve the restriction of the current is its generic Lelong number times the integration current by [Demailly, Chapter III, Proposition 8.16](https://www-fourier.ujf-grenoble.fr/~demailly/source_files/analgeom/agbook.pdf#page=180). The trace measure is carried by these levels, so their distinct curve components give the claimed sum with total mass \(\sigma(X)\). Each such curve lies in \(E\) by positivity and closedness of the support.

Finally fix \(\eta=1/4\). Since \(\sigma(X)\ge1\), the level \(b''_\eta\) has positive trace mass and contains a curve \(Y\) with generic Lelong number at least \(b''_\eta\). Thus \(b''_\eta\int_Y\omega_0\le\sigma(X)\). Each compact analytic curve has area bounded below by a positive background constant, by applying closed-current monotonicity in a uniform chart at a smooth point of its integration current. Consequently \(\sigma(Y)\) is bounded below, and (3) bounds \(\gamma(Y)\) below as asserted.

The hypotheses in (1) and the exclusion of the indicated curves remain additional inputs. The argument gives no bound on the two traces or dimensionless curvature for unrestricted solutions.
