# Compactness at the cubic inverse trace

This conditional argument is a draft awaiting final independent review.

## Statement

For a sequence of [normalized Atlas solutions](../source.md) assume
\[
 Z=\operatorname{tr}_g g_0,\qquad
 \sup\int Z^3 dV_0<\infty,\qquad
 \epsilon=a(1+\|R_g\|_{\infty,g})\to0 .
 \tag{1}
\]
There is no uniform integrability assumption on \(Z^3\). In the notation of [the inverse trace argument](inverse.md), pass to a subsequence. We obtain
\[
 r\to r_\infty>0,\qquad \omega\to\eta\quad\text{in measure},
 \tag{2}
\]
where the first convergence is also in measure, and \(\eta\) is smooth Ricci-flat Kähler. For a smooth Ricci-flat Kähler family \(\omega_*\to\eta\) chosen as in (20) of that argument, put \(j=\min(1,|\omega-\omega_*|_0)\). Then
\[
 \|j\|_{L^3(dV_0)}^2+
 \int_{\{R_1\le r\le R_2\}} |\mathcal T|_g^2 dV_0\le C a
 \tag{3}
\]
for any fixed \(0<R_1<R_2<\infty\). Here \(\mathcal T\) is Chern torsion. We also get the weighted versions below. There is a curvature gap with the following stronger smallness assumption. Write \(m=1+\|R_g\|_{\infty,g}\). For any fixed \(p>3/2\), if
\[
 \boxed{\qquad \sup_n\int Z^3dV_0<\infty,\qquad
               a m^p\longrightarrow0\qquad}
 \tag{A}
\]
then the solutions are the local pairs eventually. Equivalently, for each fixed datum, exponent and inverse-cube bound there is a positive threshold for this expression ensuring equality. The proof does not establish the curvature gap under (1) alone. It uses no rescaling of the metrics.

## Initial estimates

Use \(T=\operatorname{tr}_0g,\ \rho=r^3,\ f=r^{-3},\ u=\log f,\ d\mu=\rho dV_0\). We first show that for each sufficiently large fixed \(N\)
\[
 \int r^{-N}(1+Z)^{11/4}dV_0\le C_N .
 \tag{4}
\]
In the argument of (13)–(14) in [the inverse trace proof](inverse.md) take \(g_*=g_0,\ P=11/6,\ t=1/48\), with \(d\) sufficiently large, so \(W=f^d Z^P k^t,\ k=T Z\). Take \(\delta>0\) so small that \(33\delta\) is below the fixed Tian integrability exponent. Choose \(L_0\) as in that argument, but use a cutoff \(\zeta(r)\) equal to one for \(r\le s\), vanishing for \(r\ge 2s\). Choose \(s>0\) small and fixed after \(L_0\). Indeed
\[
 \int\zeta Z_b^3 dV_0\le (2s)^6\int Z^3 dV_0,\qquad Z_b=r^2 Z .
\]
For the auxiliary Monge–Ampère potential with density \(1+L_0^3\zeta Z_b^3\) normalized to mean one, take \(\sup\phi=0\) as there. With \(\widehat W=e^{\delta\phi}W\) the same proof gives
\[
 \int_{\{r\le s\}}\widehat W Z\,d\mu\le
          \tfrac12\int \widehat W Z\,d\mu .
\]
The right side is finite for each solution. On \(r>s\),
\[
 \widehat W Z\rho\le C r^{3-3d+6t} Z^{P+1+3t}
 \le C_s(1+Z^3)
\]
since \(k\le C r^6 Z^3\) and \(P+1+3t<3\). Thus \(\int\widehat W Z\,d\mu\le C\). Hölder gives \(\int(WZ\rho)^{33/34}dV_0\le C\) using \(\int e^{-33\delta\phi}dV_0\le C\). This proves (4) with \(N=(3d-3)33/34\), since \((P+1)33/34=11/4\), \(k\ge9\), and \(r\) is bounded below when \(Z<1\).

In the rest of the proof the weights have no auxiliary potential. For \(P=0,\ 0<t\le 1/100\), \(d\) sufficiently large, and any of the smooth comparable references of [the inverse trace argument](inverse.md), (4) gives
\[
 W=f^d k^t,\qquad
 \|W\rho Z\|_{L^{8/3}(dV_0)}\le C .
 \tag{5}
\]
Indeed \(k\le C r^6 Z^3\) and \((8/3)(1+3/100)<11/4\). As before separate \(r\le1\) and \(r\ge1\) for the two endpoint powers of \(r\).

Use (11) of that argument with \(P=0,\ t=\sqrt\epsilon\). We obtain \(\int r^{3-3d}|\mathcal T|^2dV_0=o(1)\). As \(\int T\,dV_0=3\operatorname{Vol}_0(X)\), the fixed gradient of \(r^{(3-3d)/2}\) tends to zero in \(L^1\) by Cauchy–Schwarz and the torsion trace identity. Its average is bounded above by (4) and below by \(\fint r^2\le1\). Poincaré gives the first convergence in (2) on a subsequence.

On any fixed compact \(r\)-annulus write \(K_r=\{R_1\le r\le R_2\}\). We have
\[
 \int_{K_r}(|\mathcal T|^2+a|R_g|^2)d\mu=o(1),\qquad
 \int_{K_r}|\partial\log Z|_g^2 d\mu\le C .
 \tag{6}
\]
For the weighted curvature integral use (7), (11) of [the inverse trace argument](inverse.md) with any small fixed \(t>0,\ P=0\), multiplying (7) by \(a\) and using (5). The weight is bounded below on \(K_r\). For the derivative estimate take \(P=1\), a sufficiently large \(d\) and two different sufficiently small fixed \(t>0\). By (4) each weight has bounded \(\int W Z\,d\mu\), since \(2+3t<11/4\). Both weights are bounded below on \(K_r\) by \(Z\ge3r^{-2}\). The two \(L^2\) estimates for
\(d\,\partial u+\partial\log Z+t\,\partial\log k\)
from (11), together with \(|\partial u|\le C|\mathcal T|\), imply the last bound of (6).

## A closed limit and its regularity

Choose a smooth cutoff \(\chi(r)\) supported in a compact \(r\)-annulus and equal to one around \(r_\infty\). The forms \(\chi\omega\) converge in measure on a subsequence by the compactness argument preceding (18) in [the inverse trace proof](inverse.md). Indeed the further cutoff in \(Z\) makes the metrics uniformly comparable, so (10)–(11) there with (5) give fixed \(W^{1,2}\) bounds for each such cutoff. The omitted volume tends uniformly to zero as the \(Z\) threshold increases. The first convergence in (2) gives the same measure limit for \(\omega\). Also \(T\le C r^6 Z^2\), so \(\chi\omega\) is bounded in \(L^{3/2}\) and converges in \(L^1\). The limit \(\eta\) is positive definite almost everywhere with determinant \(r_\infty^6\) relative to the background, and \(Z_\eta=\operatorname{tr}_\eta g_0\) satisfies \(\int Z_\eta^3dV_0\le C\) by Fatou.

For the exterior derivative it is important to use the three-form conversion rather than a cube of the upper trace. For the ordered eigenvalues \(\lambda_1\ge\lambda_2\ge\lambda_3\) of \(g\) the squared conversion factor is bounded by \(C\lambda_1^2\lambda_2\le C T r^6 Z\), since a real eigendirection occurs at most twice. On the cutoff annulus this is \(O(Z^3)\), and the intrinsic norm of \(d(\chi\omega)\) is bounded by \(C|\mathcal T|\). Thus (6) and (1) give \(\|d(\chi\omega)\|_{1,0}=o(1)\). This proves \(d\eta=0\).

To establish smoothness, we first gain integrability of \(Z_\eta\) **after** taking the measure limit. Let \(P_1>0\) be fixed, \(\delta>0\) below the Tian exponent, and \(\phi\) any fixed smooth function. Put \(V=P_1\log Z+\delta\phi\). By (6) of [the inverse trace proof](inverse.md) with \(g_*=g_0\),
\[
 \Delta_g V\ge \delta\Delta_g\phi-C P_1 Z-C P_1 a|R_g|^2 .
\]
Test against \(\chi(r)\theta(V)d\mu\), where \(0\le\theta\) is bounded and nondecreasing. Take smooth \(\theta\) first. The term \(-\chi\theta'(V)|\partial V|^2\) on integration by parts is nonpositive. The derivative of \(\chi\) contributes \(o(1)\) by (6) and Cauchy–Schwarz, also using \(\int_{K_r}|\partial\phi|_g^2d\mu\le C_\phi\int Z\,dV_0\). The curvature term is \(o(1)\) by (6). All remaining integrands are dominated in absolute value by \(C_{\phi,\theta,P_1}(1+Z)\) on the cutoff, a uniformly integrable family, and converge in measure. Dividing by the limiting constant density \(r_\infty^3\) gives
\[
 \int\theta(P_1\log Z_\eta+\delta\phi)
       \big(\delta\Delta_\eta\phi-C P_1 Z_\eta\big)dV_0\le0 .
 \tag{7}
\]
Here \(\Delta_\eta\phi\) is just the measurable contraction of the smooth complex Hessian. By approximation (7) applies to \(\theta(x)=\min(e^x,N)\). The original convergence in measure has been used only with bounded tests.

Take \(P_1=80\). We construct smooth auxiliary potentials **for the fixed limit**. For \(L\) a large fixed number choose \(H_1\) so large that \(G=\mathbf 1_{\{Z_\eta>H_1\}}Z_\eta^3\) has \(\int L^3G\,dV_0<\operatorname{Vol}_0(X)/2\). This uses only integrability for the single limit. Approximate \(G\) in \(L^1\) and almost everywhere by smooth nonnegative \(G_i\). Let \(\phi_i\) be the smooth Monge–Ampère potential for the background density \(1+L^3G_i\) divided by its mean, with \(\sup\phi_i=0\). For large \(i\) the mean is at most two, so
\[
 \Delta_\eta\phi_i\ge c r_\infty^{-2} L G_i^{1/3}- Z_\eta.
\]
Choose \(L\) so large that \(\delta\Delta_\eta\phi_i-C P_1 Z_\eta\ge Z_\eta\) wherever \(Z_\eta>H_1\) and \(G_i\ge G/2\). The integrand coefficient is bounded below by \(-(\delta+C P_1)Z_\eta\) everywhere. On \(Z_\eta\le H_1\) the multiplier is at most \(H_1^{P_1}\). On \(Z_\eta>H_1,\ G_i<G/2\) the integral of \(N Z_\eta\) tends to zero for each fixed \(N\). Thus (7) gives
\[
 \limsup_{i\to\infty}
 \int\min(e^{\delta\phi_i} Z_\eta^{P_1},N)\,Z_\eta\,dV_0
 \le C_{H_1}
\]
uniformly in \(N\). Where \(Z_\eta^{P_1}\le N\) the minimum selects the first argument. Cauchy–Schwarz and the uniform Tian bound \(\int e^{-\delta\phi_i}\le C\) therefore give a uniform bound for \(\int_{\{Z_\eta^{P_1}\le N\}}Z_\eta^{(P_1+1)/2}dV_0\). This proves \(Z_\eta\in L^{40}\).

Consequently \(\operatorname{tr}_0\eta\in L^{20}\) by the determinant relation. The heat regularization argument following (18) of [the inverse trace proof](inverse.md) applies with \(p=8\) and \(\eta^3=r_\infty^6\omega_0^3\). In detail the rough heat flow dominates \(c s^{3/8}\omega_0\) by Jensen applied to \(Z_\eta\), and the Hodge heat flow differs by \(O(s^{5/8})\). Thus the closed heat regularizations lie in one Kähler class. Its smooth Ricci-flat representative has the same determinant as \(\eta\) by integration of cubes. The arithmetic and geometric mean inequality and the equality of the integrals against the square of that representative identify it with \(\eta\) almost everywhere. This proves (2).

## Relative estimate with a nonclosed weight

Choose \(\omega_*\) by the small harmonic modulation (20) of [the inverse trace proof](inverse.md), with cutoff \(\vartheta\) in \(|\omega-\eta|_0\). We recall the definitions
\[
 v=\omega-\omega_*,\quad j=\min(1,|v|_0),\quad
 z^2=\int j^2dV_0,\qquad I_j=\int j^2 W Z\,d\mu .
\]
In this section \(W=f^d k^t\) as in (5), using the modulated reference. Then \(z^2+I_j\to0\), uniformly for the allowed \(t\), by (2) and (5). Use (12) of [the inverse trace proof](inverse.md) with \(P=0,\ M\) replaced in the estimates by \(m=1+M\), and \(\varepsilon\) by \(\epsilon=am\). This replacement is valid for bounded \(M\) too, since \(m\) dominates the smooth low curvature in that proof. When \(\epsilon/t\) is sufficiently small the result is
\[
 E_T+L^2+t B^2\le C\{a+(t+\epsilon) I_j\},
 \qquad L^2=\int W|\partial\log W|^2d\mu .
 \tag{8}
\]
Here \(B\) is the weighted norm of the off-line derivative of the identity on endomorphisms. By (10) there we have
\[
 \int_{\{|v|_0<2b_0\}}|\nabla^0 v|_0^2 dV_0
 \le C(E_T+B^2+z^2).
 \tag{9}
\]

We record the extra term in the [capacity estimate](mass.md) caused by the weight. Suppose \(X_1\to0\) is positive and
\[
 z^2+I_j+E_T+B^2+L^2\le C X_1 .
\]
Set
\[
 F=\min(1,8|v|_0/b_0),\qquad
 d\nu=(1+W\rho Z)dV_0,\qquad d\tau=F^2 d\nu .
\]
Then \(\tau(X)+\int|dF|_0^2dV_0\le C X_1\) by (9). For all small radii \(s\), uniformly in \(x\),
\[
 \tau(B_0(x,s))\le C X_1 s .
 \tag{10}
\]
Indeed use \(p=\chi_0\log(|w|^2+s^2)\) in a fixed-size holomorphic chart centered at \(x\) as in (3) of [the mass calculation](mass.md). Pair its complex Hessian with
\(F^2(\omega_0^2/6+W\Psi)\), \(\Psi=f\omega^2/2\), whose trace measure is \(\tau\). The lower bound on the ball is \(c s^{-2}\) times the background metric and the negative part is uniformly bounded. Integrate by parts using \(d\Psi=0\). Since \(|dp|_0\le C/s\), the derivative of \(F\) costs \(C X_1/s\) by Cauchy–Schwarz and uniform comparability on its support. The additional derivative costs
\[
 C\int F^2 W|d\log W|_g |dp|_g d\mu
 \le (C/s)L\left(\int F^2 W Z\,d\mu\right)^{1/2}
 \le C X_1/s .
\]
This proves (10).

Let \(F_s\) denote the background ball average at radius \(s\). As in (5) of [the mass calculation](mass.md), Fubini gives \(\int F_s^2d\tau\le C\int F^2d\tau_s\) for \(d\tau_s(y)=s^{-6}\tau(B_0(y,s))dV_0(y)\). Its mass on a ball of radius \(h\) is bounded by \(C X_1 h\) for \(h\ge s\) and \(C X_1 s^{-5}h^6\) for \(h\le s\). Thus the positive Green potential for \(1+\nabla_0^*\nabla_0\) is bounded by \(C X_1 s^{-3}\) by summing the order-minus-four kernel bound over dyadic annuli. Testing against \(F^2\) divided by the potential as there gives
\[
 \int F_s^2d\tau\le C X_1^2 s^{-3}.
\]
Take \(s=X_1^{5/16}\). The portion of \(\{F=1\}\) with \(F_s\ge1/2\) has \(\nu\)-mass \(O(X_1^{17/16})\). The remainder has volume \(O(s^2 X_1)=O(X_1^{13/8})\) by the fixed Poincaré estimate \(\|F-F_s\|_2\le C s\|dF\|_2\). Hölder with (5) yields
\[
 \nu(\{F=1\})=o(X_1)
 \tag{11}
\]
because \((13/8)(5/8)>1\).

Suppose \(z^2/a\to\infty\) on a subsequence. Take \(t=\sqrt\epsilon+\sqrt{a/z^2}\) and \(X_1=z^2+I_j\). Equation (8) and \(a/t=o(z^2)\) imply the assumed bound for (10). Thus \(I_j\le C z^2+o(X_1)\) by (11), since the density \(W\rho Z\) is bounded on \(F<1\). It follows that \(E_T=o(z^2)\), \(B^2=O(z^2)\). The harmonic contradiction preceding (21) in [the inverse trace proof](inverse.md) now applies. Specifically, (9) bounds \(\vartheta v/z\) in fixed \(W^{1,2}\), (11) gives the \(L^2\) norm tending to one, and \(E_T=o(z^2)\) gives closedness and constant trace for the strong \(L^2\) limit. This contradicts the imposed zero harmonic projection.

We have \(z^2=O(a)\). For any sufficiently small fixed \(t>0\), (8) now allows \(X_1=a+I_j\) in (10). Then (11) again gives \(I_j\le C z^2+o(X_1)\). Hence
\[
 I_j+E_T+B^2+L^2\le C a .
 \tag{12}
\]
The fixed Sobolev inequality applied to \(F\) and (9) give \(\|j\|_3^2\le C a\). Since \(W\) is bounded below on each fixed \(r\)-annulus, (12) also gives the second assertion in (3).

## A nearly critical weighted mass

We improve (12) on the set \(\mathcal V=\{|v|_0>b_0\}\) where comparability is not assured. Fix a small \(t>0\), take \(P=1/2-4t,\ d=1+2t\), and use
\[
 W=f^d Z_*^P k^t,\qquad I_j=\int j^2 WZ\,d\mu .
\]
We may take \(t\) arbitrarily small but fixed, since \(P,d\) stay bounded and \(d\) is bounded below in the argument of (4) in [the inverse trace proof](inverse.md). With the same meaning of \(L^2\) as in (8), (12) of that proof gives
\[
 L^2\le C(a+I_j).
\]
The constants may depend on this choice of \(t\). Now
\[
 W\rho Z\le C Z^{3/2-t},\qquad
 \int |dF|_0^2 dV_0\le Ca,\qquad F=\min(1,8|v|_0/b_0).
 \tag{13}
\]
The first bound uses \(k\le C r^6 Z^3\), whose power of \(r\) exactly cancels the scale factor. The second follows from (9), (12) with the **previous** weight, since the cutoff itself has not changed. Thus \(1+W\rho Z\) is bounded in \(L^q\) for \(q=3/(3/2-t)>2\), so \(I_j\to0\) by convergence in measure.

For clarity we extend the capacity argument to this exponent. Use \(d\nu=(1+W\rho Z)dV_0,\ d\tau=F^2d\nu,\ X_1=a+I_j\). Then \(\tau(X)+\|dF\|_{2,0}^2+L^2\le C X_1\), which suffices for (10). In fact for each \(\delta>0\) we have
\[
 \tau(B_0(x,s))\le C_\delta X_1 s^{2-\delta}.
 \tag{14}
\]
To see this repeat the test in (10) with \(p_s=\chi_0\log(|w|^2+s^2)\). The fixed-metric derivative of \(F\) now costs \(C X_1\) by the fixed Hardy inequality in [the mass calculation](mass.md), using \(|dp_s|_0\le C/\operatorname{dist}_0(x,\cdot)\) and the bounded density on the derivative support. The weight derivative costs at most
\[
 C \sqrt{X_1}
 \left(\int(s+\operatorname{dist}_0(x,\cdot))^{-2}d\tau\right)^{1/2}.
\]
If the ball bound holds with exponent \(2-\delta\), this is \(O_\delta(X_1 s^{-\delta/2})\) by dyadic summation, giving the ball bound with exponent \(2-\delta/2\). Starting at (10) proves (14).

The Green estimate after (10) now gives
\(\int F_s^2d\tau\le C_\delta X_1^2 s^{-2-\delta}\).
Choose \(s=X_1^\beta\) where \(1/(2(q-1))<\beta<1/(2+\delta)\), possible by taking \(\delta>0\) sufficiently small. As before, the portion with \(F=1,\ F_s\ge1/2\) has mass \(o(X_1)\). The remainder where \(F=1\) has volume \(O(X_1^{1+2\beta})\), hence mass \(o(X_1)\) since \((1+2\beta)(1-1/q)>1\). This gives \(I_j\le C z^2+o(X_1)\). By (3),
\[
 \int_{\mathcal V} r^{-6t}Z^{3/2-4t}\,dV_0\le C I_j\le Ca.
 \tag{15}
\]
Here we used \(k\ge9\) in the lower bound for the new density.

## A maximum principle under stronger curvature smallness

We now impose (A), and fix the exponent \(p>3/2\) there. Choose constants \(0<\sigma<2/3\) and \(1<w<3/2\), sufficiently near their upper endpoints so that
\[
 \sigma(3-w)<1,\qquad (1+\sigma w)/3>1/p.
 \tag{16}
\]
Indeed first choose \(\sigma\) sufficiently close to \(2/3\) with the second inequality strict at \(w=3/2\), then decrease \(w\) a little. Next choose a fixed \(D>12\) sufficiently large that
\[
 (1+\sigma w)(1/3-2/D)>1/p.
\]
Take \(t>0\) in (15) so small that \(3/2-4t-6t/D\ge w\).

Let \(\psi\) be a smooth nonnegative function, zero for \(x\le\log 4\) and equal to \(x-\log 4\) for \(x\ge\log 8\), with \(0\le\psi(x)\le\max(0,x)\) and bounded first and second derivatives. Use
\[
 G=\log Z-D\psi(\log r).
\]
With \(D_c=i\partial\bar\partial\) there is a constant independent of \(m\) such that
\[
 D_cG\ge-C_D(\omega_0+m\omega).
 \tag{17}
\]
Indeed the full complex Hessian log norm formula for the holomorphic identity \((TX,g)\to(TX,g_0)\) has a nonnegative off-line derivative square and a curvature term bounded from below by \(-C(\omega_0+m\omega)\). This follows by evaluating on each tangent vector, using the source and target curvature norms in their own fibers. Also \(D_c\log r\) is a constant multiple of the traced Chern curvature since \(g_0\) is Ricci-flat. Its absolute value as a Hermitian form is bounded by \(Cm\omega\). The other Hessian term from \(\psi\) uses \(|\partial\log r|_g^2\le Cm\) by the scalar identity.

Set \(G_0=\sigma\log(1/a)\) and \(\mathcal U=\{G>G_0\}\). On a tail \(G_0>0\), and
\[
 \mathcal U\subset\mathcal V,\qquad Z>a^{-\sigma},\qquad
 r\le 8 Z^{1/D}\quad\text{on }\mathcal U .
\]
In fact \(Z\) is uniformly bounded on the comparable complement of \(\mathcal V\). Thus (15) yields
\[
 \int_{\mathcal U} Z^w\,dV_0\le Ca,\qquad
 |\mathcal U|\le C a^{1+\sigma w}.
 \tag{18}
\]
For every fixed \(C_2\ge1\) we claim
\[
 \int_{\mathcal U}\frac{(C_2(\omega_0+m\omega))^3}{\omega_0^3}dV_0=o(1).
 \tag{19}
\]
The density is bounded by a constant times \(1+mT+m^2r^6 Z+m^3r^6\) by the elementary symmetric polynomials. Since \(T\le C r^6 Z^2\), the coefficient of \(m^j\) on \(\mathcal U\) is \(O(Z^{3-j+6/D})\) for \(j=1,2,3\). By Hölder, (1) and (18), the integral is at most
\[
 C\left(|\mathcal U|+
 \sum_{j=1}^3 m^j a^{(1+\sigma w)(j/3-2/D)}\right).
\]
This tends to zero by (A) and the choice of \(D\).

Fix any sufficiently large finite \(N\). Choose \(\delta_1>0\) with \(N\delta_1\) below the Tian exponent. Take \(C_2\) so large that
\[
 \omega_0+\delta_1^{-1} C_D(\omega_0+m\omega)\le C_2(\omega_0+m\omega)
\]
with \(C_D\) from (17). Let \(\chi_1(G)\) be a smooth cutoff between zero and one, vanishing up to \(G_0\) and equal to one from \(G_0+1\) onwards. Solve the background complex Monge–Ampère equation with density
\[
 1+4\chi_1(G)\frac{(C_2(\omega_0+m\omega))^3}{\omega_0^3}
\]
divided by its background mean and with \(\sup\phi=0\). The mean lies in \([1,2]\) by (19). At a maximum of \(G+\delta_1\phi\), (17) implies
\[
 0<\omega_0+D_c\phi\le C_2(\omega_0+m\omega).
\]
If \(G\ge G_0+1\) there, the equation makes the cube of the left side larger than the cube of the right side. Consequently \(G+\delta_1\phi\le G_0+1\) everywhere. By [exponential integrability of normalized potentials](https://arxiv.org/pdf/0801.4179#page=45),
\[
 \int e^{NG}\,dV_0
 \le e^{N(G_0+1)}\int e^{-N\delta_1\phi}\,dV_0\le C_N a^{-\sigma N}.
 \tag{20}
\]

## Finishing under (A)

Choose a fixed \(\alpha>D\) sufficiently large that, with \(h=3+6/\alpha\) and \(\gamma=1-D/\alpha\),
\[
 \sigma(h-w)<\gamma .
\]
This is possible by (16). Choose \(A>1\) so large that
\(E=\{Z>A(1+r^\alpha)\}\subset\mathcal V\)
on a tail. On \(E\), \(r\le Z^{1/\alpha}\), so \(G\ge\gamma\log Z\) by the upper bound on \(\psi\). We get from (15) and (20)
\[
 \int_E Z^w dV_0\le Ca,\qquad
 \int_E Z^{\gamma N} dV_0\le C_N a^{-\sigma N}.
\]
For \(N\) large and fixed, interpolate with \(\theta=(h-w)/(\gamma N-w)\). This gives
\[
 \int_E Z_b^3\,dV_0\le\int_E Z^h dV_0
     \le C_N a^{1-\theta(1+\sigma N)}=o(1).
\]
Indeed \(\theta(1+\sigma N)\) tends to \(\sigma(h-w)/\gamma<1\) as \(N\to\infty\). The small-tail condition (1) of [the inverse trace theorem](inverse.md) follows, so the solutions are eventually the local pairs. All subsequence choices can be made starting from any purported sequence of additional solutions under (A). This proves the asserted curvature gap.

The stronger curvature assumption is used in (19). The weighted mass bound (15) under (1) alone does not ensure the needed smallness of the determinant integral in that argument.
