# A trace moment above six

## Theorem

Fix \(p>6\), a bound on \(\|\operatorname{tr}_{\omega_0}\omega\|_{L^p(dV_0)}\), and the [Atlas datum](source.md). Then every normalized solution with
\[
 \tau=a(1+\|R_\omega\|_{\infty,\omega})^2
\]
sufficiently small, depending only on those inputs, is the perturbative pair. The trace bound is an integral hypothesis. No pointwise comparison for either base metric or bundle metric is assumed. The [flat case](flat.md) has a stronger conclusion.

Here we refine [the weighted proof](weighted-trace.md) using a background complex Monge–Ampère equation and a comparison of the two closed balanced forms. We give the modified estimates in detail. Notation \(T,Z_0,L,M,\rho,\mu\) is as in that proof. Use (2)–(6) of [the first trace argument](trace.md), valid since \(p>3\). They give
\[
 \rho\ge c,\qquad L\le C(1+M)^{3/(p-3)}\le C(1+M).
\tag{1}
\]

## Inverse bound by a scalar auxiliary equation

The log trace of the identity homomorphism \((TX,g)\to(TX,g_0)\) satisfies
\[
 \Delta_g\log Z_0\ge-C(Z_0+aM^2).
\tag{2}
\]
Indeed in [the inverse estimate](weighted-trace.md) the positive derivative square in (6) bounds \(|\partial Z_0|_g^2/Z_0\) by Cauchy–Schwarz. We have \(Z_0\le C T^2\) by the volume lower bound, and
\[
 \rho^2(1+Z_0)^3\le C(1+T^6)
\]
because \(\rho^2 Z_0=\lambda_1\lambda_2+\lambda_2\lambda_3+\lambda_3\lambda_1\). For a large fixed \(B\), let \(\chi\) be a smooth cutoff between zero and one, supported on \(Z_0>B\) and equal to one for \(Z_0\ge 2B\). Fix \(A\) so large that \(3A^{1/3}>2C+2\) for the constant in (2). Then choose \(B\) so large that
\[
 \int_X A\chi \rho^2(1+Z_0)^3\,dV_0<\tfrac12\operatorname{Vol}_0(X)
\]
uniformly. Indeed \(Z_0>B\) requires \(T\ge c\sqrt B\), and \(p>6\). Add a constant in \((1/2,1]\) to this density to obtain \(Q\) with mean one. Its \(L^{p/6}\) norm is uniformly bounded.

By the Calabi–Yau theorem take \(\omega_0+D_c\phi>0\) with cube \(Q\omega_0^3\) and \(\max\phi=0\). The [uniform estimate for \(L^r\) densities, \(r>1\)](https://arxiv.org/abs/1112.1388) gives \(\operatorname{osc}\phi\le C'\), independent of the solution. On \(Z_0\ge2B\), the arithmetic and geometric mean inequality gives
\[
 \Delta_g\phi\ge 3(Q/\rho^2)^{1/3}-Z_0
 \ge 3 A^{1/3}(1+Z_0)-Z_0 .
\]
Thus \(\log Z_0+\phi\) cannot attain its maximum in this region, by (2) and \(\tau\le1\). This proves \(Z_0\le C''\), or \(g\ge c' g_0\). In particular (2)–(3) of [the weighted proof](weighted-trace.md) apply.

## A relative entropy

As in that proof use \(g_*\) for either the local branch or the reference, \(v=\omega-\omega_*\), \(j=\min(1,|v|_0)\), \(W=g^{-1}g_*\), \(y=\||dv|_g\|_{2,\mu}\). Put \(d=\rho/\rho_*\), \(w=2\log d\), \(d\mu_*=\rho_*dV_0\), and define
\[
 x^2=\int_X\big[(\operatorname{tr}_* v-w)+
                  d(w-\operatorname{tr}_g v)\big]d\mu_* .
\tag{3}
\]
Here \(d\) without an argument is the relative density. Both brackets are nonnegative by the log determinant inequalities for a matrix and its inverse. In particular
\[
 x\le C,\qquad
 \int_X\left(\frac{|v|_0^2}{T}+\rho j^2\right)dV_0\le C x^2,\qquad
 \|v\|_{2,0}\le C\sqrt L\,x .
\tag{4}
\]
To check these, the uniform lower metric bound implies \(w\ge-C\) and bounded inverse eigenvalues. The integrand is bounded by \(C(1+T+\rho\log(2+T))\), integrable with the present trace bound. For \(T\) large the first bracket dominates \(cT\) and the second bracket before multiplication by \(d\) dominates a positive constant. On bounded ranges use the quadratic comparison. As before \(|W-I|_g+|g^{-1}-g_*^{-1}|_0\le C j\).

We prove
\[
 x\le C\sqrt L\, y .
\tag{5}
\]
In this subsection unmarked Lebesgue exponents use \(dV_0\). From (3) of [the weighted proof](weighted-trace.md), the balance trace formula for \(dw\), and the fixed \(L^6\) bound on \(T\),
\[
 \|dv\|_{3/2}\le Cy,\qquad
 \|dw\|_{24/13}\le C(y+a x),\qquad
 \|w-\bar w\|_{8/3}\le C(y+a x),
\tag{6}
\]
where \(\bar w\) uses \(d\mu_*\). Here \(1/(24/13)=1/2+1/24\); the fixed coefficient error in \(dw\) is \(O(aj)\). Since \(d\le C T^{3/2}\) lies in bounded \(L^4\), these estimates imply
\[
 \int_X(1+d)(w-\bar w)^2d\mu_*\le C(y+a x)^2,\qquad
 |\overline{d w}-\bar d\,\bar w|\le C(y+a x)^2 .
\tag{7}
\]
In the covariance notation \(d w\) means the product of the two scalar functions. The second estimate follows by replacing \(d\) by \(d-e^{\bar w/2}\) in the covariance. The mean \(\bar w\) is uniformly bounded by the moment bound.

Take \(\Psi=f\omega^2/2\) and \(\Psi_*=f_*\omega_*^2/2\), both closed. In fixed norms \(|\Psi-\Psi_*|_0\le C|v|_0\), since \(\rho Z_0\le CT\) now follows from \(g\ge c'g_0\), and the coefficients vary smoothly for bounded \(T\). Set
\[
 I=\int_X\operatorname{tr}_*v\,d\mu_*,\qquad
 J=\int_X\operatorname{tr}_g v\,d\mu .
\]
Harmonic projection gives \(|I|\le Ca x\) by \(\Psi_*-\omega_0^2/2=O(a)\), \(\|v\|_1\le Cx\). For the decomposition \(v=d\theta+e\) with \(e\) coexact we have \(\|e\|_2\le C\|dv\|_{3/2}\). Closedness gives
\[
 |I-J|=\left|\int_X e\wedge(\Psi_*-\Psi)\right|\le C\sqrt L\,x y.
\tag{8}
\]
The first bracket in (3) yields \(\bar w\le Ca x\). The second gives \(\int d\,w\,d\mu_*\ge J\). Hence (7),(8) and \(\bar d\ge c\) give
\[
 |\bar w|\le C\big(a x+\sqrt L\,x y+(y+a x)^2\big) .
\]
We may suppose \(y\le1\), otherwise (5) already holds by bounded \(x\). Since \(x\le C\), the last inequality gives \(|\bar w|\le C(\sqrt L\,y+a x)\). Finally
\[
 x^2=I-J+\int_X(d-1)w\,d\mu_*
 \le C\left(\sqrt L\,x y+L y^2+a^2x^2\right).
\]
Here \((d-1)w\le C(1+d)w^2\), and we used (7). This proves (5).

## The final powers

We spell out changes in the remaining estimates of [the weighted proof](weighted-trace.md), to which we refer for the differential identities and endpoint transgression.

* The derivative square \(P\) of its (6) satisfies \(P\le C(y^2+x^2)\). In the estimate of \(S_g-g^{i\bar j}(R_*)_{i\bar j}\), the terms containing \(dv\) have \(g\)-norm \(O(|dv|_g^2+a|dv|_g)\). The lower-order terms left after separating \(L_g(D_cv)\) involve only changes of inverse coefficients acting on fixed tensors. They have **fixed** endomorphism norm \(O(j)\). In the trace pairing with \(W-I\) we may measure both factors in the fixed norm, since \(|W-I|_0\le Cj\). Thus their integral is \(O(x^2)\) with no \(\sqrt L\) loss. The derivative test \(\Phi\) there costs \(Cy(\sqrt P+y+a x)\), as before. Consequently \(\||A|_g\|_{2,\mu}\le C\sqrt{L P}\le C L y\).
* Estimate (8) there holds again, since \(a L x\le Ca L^{3/2} y\) and (1) makes this small relative to \(y\). Its tangent estimate (9) is now \(Ca(M+\sqrt L)L y^2\le C'\tau y^2\). The initial comparison to \(g_0\) gives \(y^2\le Ca\) by dropping the nonpositive HYM term, so \(x\le C\sqrt{La}\) is small. Switching to the local branch preserves this bound. On bounded eigenvalue ranges use quadratic comparison with the squared difference up to \(O(a^2)\). On sufficiently large \(T\) the entropy density is comparable to \(T+\rho\log\rho\) for either reference.
* The weighted Sobolev iteration for the gauge logarithm still applies. Indeed (3) of [the weighted proof](weighted-trace.md) gives \(dw\in L^s(dV_0)\) from the weighted derivative norm with \(1/s=1/2+1/(4p)\). The fixed Sobolev exponent \(s^*\) satisfies \(1/s^*=1/3+1/(4p)\), and \(\rho\in L^{2p/3}\). Thus \(s^*(1-3/(2p))>2\) for \(p>6\). The relative gauge logarithm is uniformly bounded and has \(L^2(\mu)\) norm \(O(x)\).
* For \(G=F_h-F_{h_*}\), the reference-square error is \(Ca L\||G|_g\|_{2,\mu}^2\) as before. For \(Z=f\omega-f_*\omega_*\) one still has \(\|Z\|_{2,0}\le Cx\), since \(|Z|_0\le C\sqrt T\,j\) under the inverse bound and \(|v|_0\ge cT\) for large \(T\). To control the cross term write \(G=\bar\partial A_{h,h_*}\). The previous step gives \(\||A_{h,h_*}|_g\|_{2,\mu}\le Cx\) from the logarithm energy and uniform bundle comparison. The Bianchi identity \(\bar\partial F_{h_*}=0\) moves \(\bar\partial\) in the integral of \(\operatorname{Tr}(G\wedge F_{h_*})\wedge Z\) onto \(Z\). Its cost is at most \(Cxy\) since \(|F_{h_*}|_{g,h_*}\le C\) and \(\||dZ|_g/f\|_{2,\mu}\le Cy\). Thus the gauge pairing is at least \(c\||G|_g\|_{2,\mu}^2-C(x^2+xy)\).

Consequently the relative torsion test and subtracted anomaly imply
\[
 c y^2\le C a\big((M+\sqrt L)L+L^2\big)y^2\le C'\tau y^2.
\]
Choosing \(\tau\) sufficiently small gives equality of the base and then of the gauge metric. This proves the theorem.
