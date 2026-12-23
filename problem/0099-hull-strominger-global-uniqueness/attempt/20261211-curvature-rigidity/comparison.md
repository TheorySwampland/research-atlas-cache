# A relative estimate for conformally balanced metrics

This is a derivation for the [Atlas data](source.md). It uses no anomaly equation. The constants below depend on the fixed data and on \(K\ge1\), independently of all derivatives of the unknown metric. Set \(D_c=i\partial\bar\partial\), \(f_g=\|\Omega\|_g\). We write \(g,\omega\) for a metric and its real \((1,1)\)-form, and use the fixed Ricci-flat background for all unmarked norms and derivatives.

## Statement

Let \(g_*\) be any conformally balanced metric with
\(\|\omega_*-\omega_0\|_{C^2}\le b\). Let \(g\) be a smooth conformally balanced metric with

\[
K^{-1}\omega_0\le\omega\le K\omega_0,\qquad
H_0(\omega-\omega_*)=0.
\]

For \(b\) sufficiently small, writing \(v=\omega-\omega_*\), \(A=\nabla^{1,0}_g-\nabla^{1,0}_{g_*}\), we have

\[
\boxed{\ \|v\|_{W^{1,2}}+\|A\|_2\le C\|dv\|_2,\qquad
\|dv\|_2^2\le C\int_X D_c v\wedge(f_g\omega-f_*\omega_*) .\ }
\tag{1}
\]

Here \(f_*=f_{g_*}\). The second inequality includes the sign of the integral. Comparable positive metrics are essential in this proof. No claim of a bound independent of \(K\) is made.

## Control of the undifferentiated difference

Use \(x=\|v\|_2\), \(y=\|dv\|_2\). The \(d\)-Hodge decomposition on the fixed background gives

\[
v=d\theta+e,\qquad \|\theta\|_2\le Cx,\qquad \|e\|_2\le Cy.
\]

Indeed the ordinary harmonic component vanishes, and \(e\) is coexact with \(de=dv\). We need no type condition on the two summands separately. By expansion and Stokes,

\[
\begin{split}
\left|\int_X(\omega^3-\omega_*^3-3v\wedge\omega_*^2)\right|
&=\left|\int_X v\wedge(3v\wedge\omega_*+v^2)\right|\\
&\le C(xy+bx^2).
\end{split}
\tag{2}
\]

For the \(e\) term use the \(L^2\) norm \(O(x)\) of the bracket, and for the \(d\theta\) term use the \(L^2\) norm \(O(y+bx)\) of its exterior derivative. The harmonic condition also gives \(\int_X v\wedge\omega_0^2=0\), hence \(\left|\int_X v\wedge\omega_*^2\right|\le Cbx\).

Put \(u=\log(\omega^3/\omega_*^3)\). Conformal balance determines \(d\log f_g\) from \(d\omega\) by
\(d\log f_g\wedge\omega^2=-2d\omega\wedge\omega\).
The inverse Lefschetz map and its coefficients vary smoothly on the prescribed matrix range. Subtraction gives

\[
\|du\|_2\le C(y+bx).
\tag{3}
\]

Denote by \(\bar u\) the mean for \(dV_*=\omega_*^3/6\). Poincaré, (2), bounded \(x\), and the Lipschitz bound of the exponential on the range in question give
\[
|e^{\bar u}-1|
\le C\left(\|u-\bar u\|_2+\left|\int_X (e^u-1)dV_*\right|\right)
\le C(y+bx).
\]
Thus \(\|u\|_2\le C(y+bx)\). For the eigenvalues of \(g_*^{-1}g\), uniform convexity of \(\lambda-1-\log\lambda\) on their range gives
\[
c x^2\le\int_X(\operatorname{tr}_* v-u)dV_*
=\int_X(\operatorname{tr}_*v-e^u+1)dV_*+\int_X(e^u-1-u)dV_*.
\]
By (2) and the preceding bound, the right hand side is at most \(C(xy+bx^2+y^2+b^2x^2)\). Absorb the terms involving \(b\) and use Young's inequality. This proves \(x\le Cy\). In particular the argument rules out loss in the closed part of \(v\) without assuming continuity of the unknown coefficients on a common scale.

## Derivative estimate

Use matrices for metrics on column vectors. Thus \(G_{pq}=g_{q\bar p}\), \(g^{i\bar j}=(G^{-1})_{ij}\), and matrix products use \(g\) for \(G\). In a holomorphic frame write \(W=g_*^{-1}g\), \(A_i=W^{-1}\nabla^*_iW\), \(R_g=\bar\partial(g^{-1}\partial g)\), and \(S_g=g^{i\bar j}(R_g)_{i\bar j}\) with \(dz^i\wedge d\bar z^j\) coefficients. Put \(d\mu=f_gdV_g\). Balance gives \(\partial_{\bar j}(f_g\det(g)\,g^{i\bar j})=0\). As \((R_g-R_*)_{i\bar j}=-\partial_{\bar j}A_i\), integration by parts yields the real nonnegative expression
\[
\begin{split}
I&=\int_X\operatorname{tr}\big((W-I_d)(S_g-g^{i\bar j}(R_*)_{i\bar j})\big)d\mu\\
 &=\int_X g^{i\bar j}\operatorname{tr}\big((\nabla^*_j W)^{*_{g_*}}W^{-1}\nabla^*_iW\big)d\mu .
\end{split}
\tag{4}
\]
Here \(I_d\) denotes the identity. The Chern derivative of \(W\) in type \((0,1)\) is the \(g_*\)-adjoint of the one in type \((1,0)\), and \(\nabla^*-\nabla^0=O(b)\). In particular \(\|\nabla^0v\|_2+\|A\|_2\le C(\sqrt I+bx)\).

The metric identity used below, with the output \((1,1)\)-form identified with an endomorphism by \(g\), is
\[
 S_g=B_g-L_g(D_c\omega),\qquad
 L_g(P)=g^{-1}(\Lambda_g P),\qquad
 (B_g)_{\bar p q}=\sum_{i,k}T^k{}_{iq}\overline{T^k{}_{ip}}
 \quad\text{in a unitary frame}.
\tag{5}
\]
Here identification removes the factor \(i\) in a real \((1,1)\)-form. For clarity, in coordinates with \(g=I_d\) at the point, the coefficient of \(\Lambda_gD_c\omega\) with indices \(q,\bar p\) is the sum over \(i\) of
\[
 \partial_i\partial_{\bar i}g_{q\bar p}
 +\partial_q\partial_{\bar p}g_{i\bar i}
 -\partial_i\partial_{\bar p}g_{q\bar i}
 -\partial_q\partial_{\bar i}g_{i\bar p}.
\]
For the second term differentiate \(\log\det g\). For the third and fourth differentiate the balance identity \(g^{i\bar j}\partial_i g_{q\bar j}=\frac12\partial_q\log\det g+\partial_q\log|\Omega_{123}|\) and its conjugate before evaluating at \(g=I_d\). The mixed derivative of \(\log|\Omega_{123}|\) is zero. After adding the Chern contraction the second derivatives cancel and the remaining sum is
\(\sum_{i,k}(\partial_i g_{q\bar k}-\partial_q g_{i\bar k})\overline{(\partial_i g_{p\bar k}-\partial_p g_{i\bar k})}\). This gives (5), also used in [the earlier flat argument](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/global-compactness.md).

Subtract (5) at the two metrics. Since \(R_*\) is bounded and \(B_g\) is algebraic and quadratic in \(d\omega\),
\[
 |S_g-g^{i\bar j}(R_*)_{i\bar j}+L_g(D_cv)|
 \le C(|v|+|dv|^2+b|dv|).
\tag{6}
\]
When tested against \(W-I_d\) the contribution of the right hand side is \(O(x^2+y^2)\), using \(\|v\|_\infty\le C\). Integrate the \(D_cv\) term once by parts against its full coefficient, including \(d\mu\). Relative to \(dV_0\) that coefficient is a smooth algebraic function of \(g,g_*\) and the parallel background tensors, vanishing when \(v=0\). Its \(\nabla^0\) derivative is bounded by \(C(|\nabla^0v|+b|v|)\) by the chain rule. Since \(D_cv=i\partial(\bar\partial v)\), this costs at most \(Cy(\|\nabla^0v\|_2+bx)\). Equations (4)–(6) now give \(I\le C(y^2+y\sqrt I)\). This proves the first estimate in (1).

## Test form for torsion

Let \(H_g=i(\partial-\bar\partial)\omega\), \(H=H_g-H_*\). On a conformally balanced threefold the Hodge star with the complex orientation obeys
\[
 f_g *_g H_g=-d(f_g\omega),\qquad dH=-2D_cv.
\]
For the first identity decompose \(\partial\omega=\psi-\frac12\partial\log f_g\wedge\omega\) with \(\psi\) primitive. The star acts by \(i\) on the primitive \((2,1)\) part and by \(-i\) on the Lefschetz part, with conjugate actions in type \((1,2)\). Hence, with \(Z=f_g\omega-f_*\omega_*\),
\[
\begin{split}
 2\int_X D_cv\wedge Z
 &=-\int_X H\wedge dZ\\
 &=\int_X f_g|H|_g^2dV_g+
 \int_X H\wedge(f_g *_g-f_* *_*)H_*\\
 &\ge c y^2-Cbxy.
\end{split}
\tag{7}
\]
Here \(H_*=O(b)\), \(H\) has the norm of \(dv\), and the coefficient difference is \(O(|v|)\). Absorption with \(x\le Cy\) proves the second estimate in (1). The same calculation gives
\(\|dZ\|_2\le Cy\).
