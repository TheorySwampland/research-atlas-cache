# A threshold with an integral bound in place of pointwise metric comparison

## Statement

Fix an [Atlas datum](source.md), \(p>3\), and \(K<\infty\). Define
\[
 T=\operatorname{tr}_{\omega_0}\omega,\quad M=\|R_\omega\|_{\infty,\omega},\quad
 N(p)=\max\{2,\,1+144/(p-3)\}.
\]
There is \(\tau(D,p,K)>0\) such that every normalized smooth solution with
\[
 \|T\|_{L^p(dV_0)}\le K,\qquad a(1+M)^{N(p)}<\tau
\tag{1}
\]
equals the local pair. For a flat reference the [intrinsic gap](flat.md) dispenses with the trace hypothesis and needs only small \(aM\). In particular for \(p\ge147\) the exponent two works on every background. The exponents are sufficient, with no assertion of optimality. There is no pointwise metric comparison hypothesis, even for the inverse metric. The class condition alone controls \(L^1\) of \(T\), so (1) is still conditional.

We use unmarked norms for the fixed background, \(f=\|\Omega\|_\omega/\|\Omega\|_{\omega_0}\), \(d\mu=f\,dV_g=f^{-1}dV_0\), \(u=\log f\) and \(\delta=a M^2\). Constants \(c,C\) below may depend on \(D,p,K\), independently of the particular solution.

## The density cannot collapse

The pointwise scalar identity [used in the curvature theorem](gap.md) is
\[
 \Delta_g u=|\partial\omega|_g^2+
 a(|F_h|^2+|\Lambda_g R_g|^2-|R_g|^2)\ge|\partial\omega|_g^2-\delta
\tag{2}
\]
in intrinsic norms. The scalar complex Laplacian is in divergence form for \(d\mu\). Test (2) by \(f\) and integrate, using \(f\,d\mu=dV_0\), to get
\[
 \int_X (|\partial u|_g^2+|\partial\omega|_g^2)dV_0\le C\delta .
\tag{3}
\]
In particular
\[
 \|d\omega\|_1\le C\sqrt\delta,\qquad
 \|du\|_1\le C\sqrt\delta
\tag{4}
\]
by \(|d\omega|_0\le CT^{3/2}|\partial\omega|_g\), \(|du|_0\le CT^{1/2}|\partial u|_g\) and \(p>3\).

For small \(\delta\), the total volume is close to background volume, uniformly in the sense that \(\int\omega^3\to\int\omega_0^3\) as \(\delta\to0\) subject to the trace bound. To see this decompose \(\omega=\omega_0+d\theta+e\) by background Hodge theory, with \(e=d^*G_d d\omega\) coexact, \(G_d\) the ordinary Green operator. Then \(\|e\|_p\le C\) by the order-zero Hodge projection. Moreover \(\|d\omega\|_{2p/(p+3)}\le C\sqrt\delta\) by (3), with exponent strictly greater than one. Thus the order-minus-one operator gives small \(e\) in this exponent as well. Interpolation gives \(\|e\|_3\to0\). The cubic integral of \(\omega-e\) is the reference integral by Stokes, and the uniform \(L^3\) bounds show the difference tends to zero.

It follows that the means \(\bar u\) are bounded above for sufficiently small \(\delta\). Otherwise a sequence \(\delta\to0,\ \bar u\to+\infty\) would have \(u\to+\infty\) in measure by (4) and Poincaré, so \(f^{-2}=dV_g/dV_0\) would tend to zero in measure. It is uniformly integrable, since \(f^{-2}\le (T/3)^3\) and \(p>3\). This contradicts the volume conclusion. Hence \(u\) is bounded above on a set of at least half the background volume, by (4).

In fact \(f\) is uniformly bounded above. For \(k\ge2\) test (2) against \(f^{k+1}\), obtaining
\[
 \int |\partial(f^{k/2})|_g^2dV_0
 \le C k\delta\int f^k dV_0 .
\]
For any scalar \(w\), \(\|dw\|_{2p/(p+1)}\le C\||dw|_g\|_{2}\) by Hölder with \(T\). For \(k=2\), this estimate, the fixed Sobolev inequality and Poincaré give
\(\|f-\bar f\|_2\le C\sqrt\delta\,\|f\|_2\), because \(2p/(p+1)>3/2\). On a set of fixed positive measure \(f\) is bounded above. Thus \(\bar f\le C+C\sqrt\delta\,\|f\|_2\), giving \(\|f\|_2\le C\) for small \(\delta\). Sobolev with \(1/(2\chi)=1/3+1/(2p)\) now gives
\[
 \|f\|_{k\chi}\le(C k)^{1/k}\|f\|_k,\qquad \chi>1 .
\]
Iteration proves
\[
 f\le C,\qquad \det(g_0^{-1}g)\ge c .
\tag{5}
\]
Neither gauge regularity nor any positive lower eigenvalue bound was used in proving (5).

## The upper peak

Let \(L=\max(2,\sup T)\). On a fixed finite collection of holomorphic charts the log of the trace of the matrix \(g\) in the coordinate frame satisfies
\[
 \Delta_{\rm Eucl}\log \sum_j|\partial_{z_j}|_g^2\ge -CM L .
\]
Indeed this trace is the squared norm of the tuple of holomorphic frame vectors in a direct sum bundle; the gradient term after taking the logarithm is nonnegative by Cauchy–Schwarz. Each coordinate curvature contraction is bounded by \(M\) times the corresponding \(g\)-length squared. Choose a chart with uniform interior margin around a maximizing point of \(T\). For \(L\) large, apply the ordinary submean inequality after adding \(CML|z|^2\) on a ball of radius \(c((1+M)L)^{-1/2}\) there. Equivalence of the background and chart norms and Jensen's inequality show that the average of \(T^p\) on the ball is at least \(c L^p\). Hence
\[
 L^{p-3}\le C(1+M)^3,\qquad
 \|g^{-1}\|_0\le CL^2,\qquad c\le d\mu/dV_0\le C L^2 .
\tag{6}
\]
The inverse estimate follows from (5) and the two remaining eigenvalues. An analogous submean inequality for the inverse alone would not have supplied the determinant lower bound.

The rest of the argument works for general backgrounds and does not rely on a parallel frame.

## Explicit dependence on \(L\)

It suffices to prove uniqueness under (5)–(6), \(\|T\|_p\le K\), and
\[
 \eta L^{48}\ \text{sufficiently small},\qquad \eta=a(1+M).
\tag{7}
\]
By (6) this holds on choosing \(\tau\) small in (1). We track deliberately loose powers to make the dependence uniform. In this part use \((g_*,h_*)\) for the local pair at the same coupling or for the reference pair. Write \(v=\omega-\omega_*, x=\|v\|_2,\ y=\|dv\|_2,\ Z=f\omega-f_*\omega_*\), with \(f_*\) normalized like \(f\). We have \(x\le C\) by the trace bound, and the starred data and their first two derivatives differ from the reference by \(O(a)\).

### Metric estimates

Put \(w=\log(\omega^3/\omega_*^3)\). The balance identity for the trace of torsion gives
\(\|dw\|_2\le C L^2(y+a x)\). Indeed the inverse coefficient multiplying \(dv\) is \(O(L^2)\), and the inverse difference is \(O(L^2|v|)\) multiplying \(d\omega_*=O(a)\). Expanding the cubic as in (2) of [comparison](comparison.md) gives
\[
 \left|\int_X(e^w-1-\operatorname{tr}_*v)dV_*\right|
 \le C L(xy+ax^2),\qquad
 \left|\int_X\operatorname{tr}_*v\,dV_*\right|\le Ca x .
\]
Here \(v^2\) is estimated using \(\|v\|_\infty\le CL\). We have \(c\le e^w\le C L^3\). By Poincaré and the Lipschitz bound \(C L^3\) for the exponential on this range,
\[
 \|w\|_2\le C L^5(y+a x).
\]
This uses the \(dV_*\)-mean and \(x\le C\) to estimate \(|e^{\bar w}-1|\) as in [comparison](comparison.md). The scalar inequality \(\lambda-1-\log\lambda\ge c(\lambda-1)^2/L\) for \(0<\lambda\le CL\) follows by integrating \(1-1/\lambda\). Thus
\[
 cL^{-1}x^2\le\int_X(\operatorname{tr}_*v-w)dV_*
 \le C L(xy+ax^2)+C L^{13}(y^2+a^2x^2).
\]
Under (7), absorption gives \(x\le C L^7 y\).

Let \(A=A_{g,g_*}\). For the integral \(I\) in (4) of [comparison](comparison.md), positivity gives
\[
 \|\nabla^0 v\|_2\le C L\sqrt I+Ca x,\qquad
 \|A\|_2\le C L^3\sqrt I .
\]
There are two inverse metrics in the derivative square, each bounded below by \(c/L\), and \(d\mu\ge c\,dV_0\). For clarity we detail the losses in its upper bound. In fixed norms the torsion Gram endomorphism \(B_g\) in the metric identity consists of three inverse coefficients times two exterior derivatives of the metric. Its difference from \(B_*\) is bounded by
\[
 C L^6(|dv|^2+a|dv|)+C L^8 a^2 |v| .
\]
For example, a single inverse difference costs \(C L^2|v|\) with the remaining factors bounded by \(CL^2\) each. The contraction \(L_g\) of \(D_c\omega\) uses two inverses. Terms from changing that contraction on the fixed \(D_c\omega_*\) or from changing the contraction on \(R_*\) are bounded by \(C L^6|v|\). Testing against \(W-I\), \(W=g_*^{-1}g\), and multiplying by the density in (6) therefore costs at most \(C L^{10}(x^2+y^2)\) for all terms except \(L_g(D_cv)\). For the latter, the full coefficient has norm at most \(C L^6 |v|\); its derivative is bounded by \(C L^9(|\nabla^0v|+a|v|)\) by the product rule, since differentiating an inverse or the density adds at most \(C L^2|\nabla^0g|\) as a relative factor, and \(|v|\le CL\). One integration by parts gives
\[
 I\le C L^{10}(x^2+y^2+\sqrt I\,y),\qquad
 \sqrt I\le C L^{12} y,\qquad \|A\|_2\le C L^{15}y .
\]
Finally, the operator \(f *_g\) on three-forms costs at most \(C L^8\) from the volume density and three inverse coefficients, and its difference from the starred operator costs \(C L^{10}|v|\) by the same bounds along the metric segment. Its determinant lower bound follows from concavity of the log determinant. Its positive quadratic form is at least \(c L^{-3}\) times the fixed one. As in (7) of [comparison](comparison.md), this proves
\[
 \|dZ\|_2\le C L^8 y,\qquad
 \int D_c v\wedge Z\ge c L^{-3} y^2
\tag{8}
\]
by absorbing an error \(Ca L^{10}xy\) under (7).

### Preliminary closeness and gauge control

First take the starred data at zero coupling. Then \(y=\|d\omega\|_2\). Drop the nonpositive gauge term in the torsion test. The relative tangent curvature formula (3) of [the gap theorem](gap.md) gives
\[
 cL^{-3} y^2\le Ca+C\eta L^{3+15+8} y^2 .
\]
Indeed the fixed curvature-square integral against \(f\omega\) is bounded by (5) and the trace integral. The factor \(L^3\) bounds conversion of curvature from the intrinsic norm to the fixed one: \(L\) for the form indices and at most \(C L^{3/2}\) for the endomorphism. Absorption yields \(y\le C L^{3/2}\sqrt a\). Switching to the local pair for all subsequent differences, we have
\[
 x\le C L^9\sqrt a .
\tag{9}
\]

Write \(s=\log(h_*^{-1}h)\), \(L_s=\|s\|_{\infty,h_*}\). From (7) of [the gap theorem](gap.md) and Poincaré we have
\[
 \|s\|_{W^{1,2}}\le C L^5(1+L_s)x .
\]
The lower bound on \(\mu g^{-1}\) costs \(L\), while its density and the relative inverse metric on the forcing term each cost \(L^2\). For \(w_h=\log(\operatorname{Tr}(e^s)/\operatorname{rk}E)\ge0\), \(\Delta_g w_h\ge-CL^2 |v|\). Apply the upper contact argument of [the distortion theorem](distortion.md) at its maximum \(m_h>0\). On the contact set \(w_h\ge 3m_h/4\), the real Hessian of \(-w_h+m_h |z|^2/R^2\) is nonnegative and has norm at most \(C L^3(m_h+|v|)\). Thus
\[
 m_h^6\le C L^{18}(m_h^4\|s\|_2^2+ L^4 x^2),\qquad
 m_h\le C\big(L^9\|s\|_2+L^4 x^{1/3}\big).
\]
The two terms on the first right side use the volume of the contact set bounded by \(C m_h^{-2}\|s\|_2^2\), and \(\int|v|^6\le C L^4x^2\), respectively. If \(m_h=0\) there is nothing to prove. Since \(L_s\le C(1+m_h)\), (7),(9) imply \(L_s\le C\) by absorption of \(C L^{14}x\) and boundedness of \(L^4 x^{1/3}\). Consequently
\[
 \|A_{h,h_*}\|_2\le C L^5 x\le C L^{12}y .
\]

### Equality

The pointwise gauge estimate (9) of [the gap theorem](gap.md) gives \(a|F_h|_0\le C\sqrt\eta L\), using the just-proved bundle comparison. Subtract the two anomaly equations and use the endpoint formula and (8). We obtain
\[
 cL^{-3} y^2
 \le C(\eta L^{3+15+8}+\sqrt\eta L^{1+12+8})y^2.
\]
The two required small factors are \(\eta L^{29}\) and \(\sqrt\eta L^{24}\), both covered by (7). Hence \(y=0\), and the metric and gauge comparisons prove equality. This concludes the proof under (1).
