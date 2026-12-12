# A quadratic curvature threshold from a finite trace moment

## Statement

For any \(p>9\), a fixed bound on \(\|\operatorname{tr}_0 g\|_{L^p(dV_0)}\) suffices for uniqueness of every solution with \(a(1+\|R_g\|_\infty)^2\) sufficiently small. As in [the original trace estimate](trace.md) the threshold depends on \(D,p\) and the moment bound. The exponent of curvature is now two on all of \(p>9\), including backgrounds with nonzero curvature. The [flat case](flat.md) needs no trace bound.

Write \(T=\operatorname{tr}_0 g\), \(Z_0=\operatorname{tr}_g g_0\), \(M=\|R_g\|_{\infty,g}\), \(L=\max(2,\sup T)\), \(f=\|\Omega\|_g/\|\Omega\|_0\), \(d\mu=\rho\,dV_0=f\,dV_g\), so \(\rho=\sqrt{\det(g_0^{-1}g)}\). Use \(\tau=a(1+M)^2\). Constants can depend on the data, exponent and moment bound. The estimates (2)–(6) of [trace](trace.md) give
\[
 \rho\ge c,\qquad L\le C(1+M)^{3/(p-3)}\le C(1+M)^{1/2}
\tag{1}
\]
for small \(\tau\). No pointwise lower bound on \(g\) is part of the hypotheses.

## Inverse estimate

The trace form of the Bochner identity on the identity map \((TX,g)\to(TX,g_0)\), or the formula in (6) below with \(g_*=g_0\), gives
\[
 \Delta_g Z_0\ge-C(Z_0+a M^2)Z_0.
\]
Indeed the mean curvature endomorphism \(S_g\) is bounded below by \(-CaM^2 I\) by [the metric identity](comparison.md) and anomaly. The HYM term \(a\Lambda_g\operatorname{Tr}F_h^2\) is nonnegative: write the curvature in a real skew-unitary basis and contract minus the square of each real primitive \((1,1)\)-form. Each gives twice its Hermitian matrix square. The background curvature endomorphism on the target has norm \(O(Z_0)\) in \(g_0\).

By (1), \(\rho Z_0\le CT^2\), \(\rho\le CT^{3/2}\), and \(T\ge c\). Test with \(Z_0^{k-1}\) in measure \(\mu\) for \(k\ge2\). The resulting bound and the fixed Sobolev inequality give
\[
 \|Z_0\|_{k\chi}\le(Ck)^{1/k}\|Z_0\|_{kp/(p-2)},\qquad
 \chi=\frac{3p}{2p+3}.
\]
Indeed \(\|dZ_0^{k/2}\|_{2p/(p+1)}^2\le Ck\int T^2 Z_0^k dV_0\) by comparison of the gradient with \(\sqrt T |dZ_0^{k/2}|_g\) and (1). The norm term in the Sobolev estimate is controlled by the same integral. For \(p>9\), \(\chi>p/(p-2)\); the first right side for \(k=2\) is bounded by \(Z_0\le CT^2\). Iteration gives \(Z_0\le C\). We now have
\[
 g\ge c g_0,\qquad
 \lambda_1\ge\lambda_2\ge\lambda_3\ge c,\qquad
 \rho=(\lambda_1\lambda_2\lambda_3)^{1/2}
\tag{2}
\]
for the background-relative eigenvalues. In particular
\[
 |b|_0\le C T\,\sqrt{\rho}\,|b|_g\quad\text{for real three-forms }b,
 \qquad
 |\xi|_0\le C T^{1/4}\sqrt{\rho}\,|\xi|_g\quad\text{for one-forms }\xi.
\tag{3}
\]
For the first estimate the largest possible conversion before division by \(\sqrt\rho\) is \(\lambda_1\sqrt{\lambda_2}\), since each Hermitian eigenvalue occurs twice on real directions.

## Comparing the forms

Take \(g_*\) to be the local branch or the reference, with \(g_*-g_0=O(a)\) in \(C^2\), and use
\[
 v=\omega-\omega_*,\quad w=\log(\omega^3/\omega_*^3),\quad
 b^2=\operatorname{tr}_*v-w+e^w-1-w,\quad
 x=\|b\|_{2,0},\quad y=\||dv|_g\|_{2,\mu}.
\]
Here \(b\) is the nonnegative square root of the displayed scalar, with both summands nonnegative. We use only the background \(L^9\) bound on \(T\) from now on. Let \(W=g^{-1}g_*\) and \(j=\min(1,|v|_0)\). By (2) and the scalar eigenvalue inequalities for \(\lambda-1-\log\lambda\),
\[
 x\le C,\quad |v|_0\le C\sqrt T\,b,\quad
 |W-I|_g+|g^{-1}-g_*^{-1}|_0\le Cj,\quad
 \rho j^2\le C b^2.
\tag{4}
\]
For the last bound, on a compact eigenvalue range \(b^2\) controls \(|v|_0^2\), while at large \(T\), \(e^w\ge cT\) and \(e^w-1-w\) controls \(\rho^2\).

We claim \(x\le C L y\). Unmarked Lebesgue exponents in this paragraph refer to \(dV_0\). We have
\[
 \|v\|_{9/5}\le Cx,\quad \|dv\|_{18/11}\le Cy,\quad
 \|dw\|_{36/19}\le C(y+ax).
\]
The first two are (3)–(4) and Hölder. For the last one, write \(dw\) using the torsion trace as the contraction by \(g^{-1}\) of \(dv\), up to a constant and an \(O(aj)\) term in the fixed norm from the inverse difference acting on \(d\omega_*\). The first term is bounded by \(C|dv|_g\) in the \(g\)-norm, hence by \(C T^{1/4}\sqrt{\rho}|dv|_g\) in the fixed norm. Sobolev and Poincaré yield \(\|w-\bar w\|_{36/13}\le C(y+ax)\), with \(\bar w\) the starred mean. In the decomposition \(v=d\theta+e\) with coexact \(e\), fixed Hodge estimates give
\(\|\theta\|_{18/7}\le Cx\), \(\|e\|_{9/4}\le Cy\). Thus, as in [comparison (2)](comparison.md),
\[
 \left|\int (e^w-1-\operatorname{tr}_*v)dV_*\right|
 \le C L x(y+a x),\qquad
 \left|\int\operatorname{tr}_*v\,dV_*\right|\le Cax .
\]
Indeed \(3v\wedge\omega_*+v^2\) has \(L^{9/5}\) norm \(\le C L x\) and exterior derivative in \(L^{18/11}\) of norm \(\le CL(y+a x)\). Since \(w\) is bounded below and \(\bar w\) is bounded above by Jensen, \(|e^w-e^{\bar w}|\le C(1+T^3)|w-\bar w|\). It follows that \(|\bar w|\le C L(y+a x)\), using \(x\le C\). Moreover
\[
 \int(e^w-1-w)dV_*\le
 C\int(1+T^3)(|w-\bar w|^2+|\bar w|^2)dV_0
 \le C L^2(y+a x)^2 .
\]
In the oscillation term use \(\|1+T^3\|_{18/5}\le C L^{1/2}\), since \(T\in L^9\). The starred and fixed volume measures are uniformly comparable. Adding the preceding estimates gives
\(x^2\le C[Lx(y+a x)+L^2(y+a x)^2]\).
Since \(aL\) is small by (1), this proves
\[
 x\le C L y .
\tag{5}
\]

## A derivative square with an inverse weight

Let \(A=A_{g,g_*}\) be the relative tangent connection. In a \(g\)-unitary frame set \(\mathcal E=\sum_i\operatorname{Tr}(A_i^\dagger W A_i)\), \(P=\int\mathcal E\,d\mu\). From \(\nabla'_g W=-W A\), the curvature identity \(R_g-R_*=\bar\partial A\) and direct differentiation give
\[
 \Delta_g\operatorname{Tr} W=\mathcal E+
 \operatorname{Tr}\!\big(W(S_g-g^{i\bar j}(R_*)_{i\bar j})\big).
\tag{6}
\]
The integral of the trace of the curvature difference contracted by \(g\) is zero in measure \(\mu\), by the scalar determinant formula. We may therefore use \(W-I\) in its pairing. We show
\[
 P\le C(y^2+\sqrt L x^2),\qquad
 \||A|_g\|_{2,\mu}\le C L^{7/4} y .
\tag{7}
\]
For details, use \(S_g=B_g-L_g(D_c\omega)\) from [comparison (5)](comparison.md), subtract the starred formula and leave \(-L_g(D_cv)\) apart. The other terms have \(g\)-norm bounded by
\[
 C\big(|dv|_g^2+a|dv|_g+\sqrt L\, j\big).
\]
For \(B_g\) use its quadratic expression in \(d\omega\), with both slots measured in \(g\); terms containing \(dv\) have the first two bounds. For the coefficients evaluated on \(d\omega_*,D_c\omega_*,R_*\), their differences in fixed norms cost \(Cj\) since all inverse matrices are bounded. Passing to the \(g\)-endomorphism norm costs at most \(C\sqrt L\). Testing against \(W-I\) and using (4) now gives a bound \(C(y^2+\sqrt L x^2)\) after integration.

The remaining term pairs \(D_cv\) with
\(\Phi=f[(\operatorname{Tr} W-2)\omega-\omega_*]\), by the Lefschetz identity in dimension three. We have
\[
 |d\Phi|_g/f\le C(\sqrt{\mathcal E}+|dv|_g+a j).
\]
In fact \(d\operatorname{Tr}W\) costs \(C\sqrt{\mathcal E}\) since \(\operatorname{Tr} W\) is bounded, the bracket is \(O(j)\) in \(g\), and \(|d\log f|_g\le C(|dv|_g+a)\) by balance. Its other differentiated terms are \((\operatorname{Tr}W-2)dv+(\operatorname{Tr}W-3)d\omega_*\). Integration by parts costs \(Cy(\sqrt P+y+ax)\). Absorption proves the first bound in (7), and \(W\ge c L^{-1}I\) and (5) give the second.

Let \(Z=f\omega-f_*\omega_*\). From [the star argument (7)](comparison.md),
\[
 \||dZ|_g/f\|_{2,\mu}\le C y,\qquad
 \int D_cv\wedge Z\ge c y^2 .
\tag{8}
\]
To check the variable scale, on the starred torsion \(H_*=O(a)\) we have
\[
 |(f *_g-f_* *_*)H_*|_g/f\le Ca L j.
\]
For small \(|v|_0\) this follows by smooth dependence. Otherwise \(j\) is bounded below and \(\rho|b_3|_g\le CL |b_3|_0\) for a three-form \(b_3\), since \(\rho/(\lambda_3\sqrt{\lambda_2})=\sqrt{\lambda_1/\lambda_3}\). Thus the relative error is \(\le Ca L x\le Ca L^2y\) in \(L^2(\mu)\), as required in (8). The same reasoning with a two-form uses \(\rho/\lambda_3\le C L\), giving \(|Z|_g/f\le C L j\).

The relative tangent transgression (3) of [the initial theorem](gap.md) now satisfies
\[
 a\left|\int(P_g-P_{g_*})\wedge Z\right|
 \le C a(M+\sqrt L)L^{7/4}y^2 .
\tag{9}
\]
Here \(R_*\) has \(g\)-norm at most \(C\sqrt L\). The coefficient is \(O(\tau)\) by (1). Taking \(g_*=g_0\) first, the sign of the HYM square, the closedness of \(\omega_0\), and \(\int |f\omega|_0dV_0\le C\) give \(y^2\le Ca\) by (8)–(9). Thus (5) gives \(x\le C L\sqrt a\) for the reference comparison. The same smallness holds with the local pair. Indeed the two definitions of \(b^2\) in (4) are comparable up to a bounded factor and \(O(a^2)\) on bounded eigenvalues by quadratic equivalence to squared distance, and both comparable to \(T+\rho^2\) for large eigenvalues. Take the local pair for the rest of the proof.

## Gauge term

Use \(s=\log(h_*^{-1}h)\), a tracefree Hermitian bundle endomorphism. For scalar functions there is a uniform weighted Sobolev inequality
\[
 \|w\|_{2\chi,\mu}\le C\left(\||dw|_g\|_{2,\mu}+\|w\|_{2,\mu}\right)
 \quad\text{for some }\chi>1 .
\]
Indeed (3) puts \(dw\) in \(L^{36/19}(dV_0)\), giving \(w\) in \(L^{36/13}(dV_0)\), and \(\rho\) is bounded in \(L^6(dV_0)\). One may take \(2\chi=30/13\). The same embedding with the tracefree Poincaré inequality for \(\mathcal D=\nabla_{h_*}\) yields \(\|s\|_{2,\mu}\le C\||\mathcal D s|_g\|_{2,\mu}\). Since \(|g^{i\bar j}(F_{h_*})_{i\bar j}|\le Cj\) in the fixed bundle norm, the argument of (7)–(8) of [the initial theorem](gap.md) gives \(\|s\|_{2,\mu}\le C(1+\|s\|_\infty)x\). The relative log trace satisfies \(\Delta_g\log(\operatorname{Tr}e^s/\operatorname{rk}E)\ge-Cj\). Use the just-proved weighted Sobolev iteration as in that theorem, with \(\mu(X)\le C\). We obtain \(\|s\|_\infty\le C(1+\|s\|_{2,\mu})\). As \(x\le C L\sqrt a\) is small, \(\|s\|_\infty\le C\), \(\|s\|_{2,\mu}\le Cx\).

In the [relative gauge identity](gauge.md), write \(G=F_h-F_{h_*}\). The same nonunitary and nonprimitive errors cost \(C(\|s\|_{2,\mu}^2+x^2)\) by (2),(4). The reference-square error from \(f_*\omega_*-\omega_0\) is at most \(Ca L\||G|_g\|_{2,\mu}^2\), since \(|f_*\omega_*-\omega_0|_g/f\le Ca\rho/\lambda_3\le CaL\) on the **test form** in the wedge pairing. In particular this does not estimate the fixed norm of the curvature itself by a product of distinct eigenvalues. The cross term against \(Z\) costs \(CL x\||G|_g\|_{2,\mu}\) by (8) and the bound on \(|Z|_g/f\) just after it. We obtain
\[
 \int(P_h-P_{h_*})\wedge Z
 \ge c\||G|_g\|_{2,\mu}^2-C L^2 x^2 .
\]
Combining this with (8)–(9), the subtracted anomaly equation and (5) gives
\[
 c y^2\le C\left(a(M+\sqrt L)L^{7/4}+a L^4\right)y^2\le C'\tau y^2 .
\]
Choosing \(\tau\) small proves \(y=x=0\), and the gauge metric equality follows. The moment bound and quadratic smallness in the statement are essential inputs to this argument.
