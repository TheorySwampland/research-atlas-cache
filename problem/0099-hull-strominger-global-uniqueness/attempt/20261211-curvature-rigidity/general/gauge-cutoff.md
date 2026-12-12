# A bounded gauge test without a weighted Poincaré inequality

## Purpose

The following is a different final step for the [comparison with a moving local solution](../distortion-threshold.md). It eliminates the global comparison of the two bundle metrics before proving equality. In particular no varying-measure Poincaré or supremum estimate for the bundle logarithm is needed. This isolates the compactness question on the tangent metric alone.

Keep the notation of [the two-region argument](../integral-gap.md) and [the two-section estimate](../moment.md). Thus \(a>0\), \(m=1+\|R_g\|_{\infty,g}\), \(\epsilon=am\to0\), and \((g_*,h_*)\) is a local solution with \(\delta=o(1)\) distance from the references in fixed \(C^2\). The original pair solves the same differential equations. Write
\[
 \begin{gathered}
 f=\|\Omega\|_g/\|\Omega\|_0,\quad d\mu=f dV_g,\quad
 Z=\operatorname{tr}_g g_0,\quad d\nu=dV_0+Z\,d\mu,\\
 v=\omega-\omega_*,\quad j=\min(1,|v|_0),\quad
 U=\{|v|_0\le b_0\},\quad V=X\setminus U,\\
 z^2=\int j^2d\nu,\qquad
 y^2=\int_U |dv|_g^2d\mu+\int_V|d\omega|_g^2d\mu .
 \end{gathered}
 \tag{1}
\]
Here \(b_0>0\) is a fixed small number. If \(z\le C y\) along this sequence, the two pairs must agree eventually. We do not assume that \(y,z\) are bounded here. Uniform comparability to the reference on \(\{|v|_0<2b_0\}\) is automatic.

## The bounded endomorphism

Let \(B=h_*^{-1}h=\exp s\), with \(\operatorname{tr}s=0\), and use the Chern connection \(\mathcal D\) of \(h_*\). Define
\[
 P=\tanh s,\qquad P_0=P-\frac{\operatorname{tr}P}{\operatorname{rk}E}I,\qquad
 p=\min(1,|s|_{h_*}) .
\]
Then \(|P|\le Cp\) and \(|P_0|\asymp p\). Indeed the extreme eigenvalues of \(s\) bracket zero, and the larger absolute value is at least a fixed multiple of \(|s|\), so the spread after applying \(\tanh\) bounds \(p\) below up to a fixed factor. In rank one \(s=0\) and the assertions are vacuous.

Use \(P\) as the multiplier in the relative HYM identity (7) of [the initial gap proof](../gap.md). Since the prescribed determinant is the same, the scalar part is immaterial. With \(A_h=B^{-1}\mathcal D'B\), integration by parts in the divergence measure gives
\[
 D=\int g^{i\bar j}\operatorname{tr}((\mathcal D_{\bar j}P)(A_h)_i)d\mu
 =-\int\operatorname{tr}\big(P\, g^{i\bar j}(F_{h_*})_{i\bar j}\big)d\mu.
 \tag{2}
\]
In an \(h_*\)-unitary eigenbasis of \(s\) with eigenvalues \(\lambda_i\), the coefficient of each squared entry of \(\mathcal D' s\) on the left is
\[
 d_{ij}\frac{e^{\lambda_j-\lambda_i}-1}{\lambda_j-\lambda_i},\qquad
 d_{ij}=\frac{\tanh\lambda_j-\tanh\lambda_i}{\lambda_j-\lambda_i}
\]
with the continuous values on the diagonal. These are the divided differences from differentiating the two matrix functions. Since \(0<d_{ij}\le\min(1,2/|\lambda_j-\lambda_i|)\), the coefficient dominates \(c\,d_{ij}^2\). Where \(|s|\le2\) the quantities multiplying derivatives in both matrix functions are uniformly bounded above and below. Consequently
\[
 \int|\mathcal D P_0|_{g,h_*}^2d\mu
 +\int_{|s|\le2}(|\mathcal D s|_{g,h_*}^2+|A_h|_{g,h_*}^2)d\mu\le C D.
 \tag{3}
\]
The full real derivative of a Hermitian endomorphism uses both adjoint components.

The forcing in (2) costs \(CZ j\) in the starred norm by HYM at \(g_*\). Since \(j\ge c>0\) on \(V\) and \(p\le1\), (2) gives
\[
 D\le C z^2+C z\|p\|_{2,U,0}.
 \tag{4}
\]
Take a cutoff \(\theta_g=1\) on \(U\), zero outside \(\{|v|_0<2b_0\}\), with fixed smooth transition in \(|v|_0\). The two-section derivative estimate (9) of [the tangent calculation](../moment.md) gives
\[
 \|d\theta_g\|_{2,0}\le C(y+z).
\]
This estimate uses no control on \(h\) and follows by the same integration with the \(o(1)\) reference deviation as in the [modulated argument](../distortion-threshold.md). Apply the ordinary fixed-background Poincaré inequality for the tracefree endomorphism \(\theta_g P_0\). The constant is uniform for the connections \(\mathcal D\to\nabla_{h_0}\) by simplicity of \(E\) and Rellich compactness in the fixed metric. This gives
\[
 \|p\|_{2,U,0}\le C\big(\sqrt D+y+z\big).
\]
By (4) and Young's inequality,
\[
 D\le C(z^2+zy),\qquad
 \|p\|_{2,U,0}^2\le C(y^2+z^2).
 \tag{5}
\]
No size assumption on \(s\) was made, and the forced term on \(V\) was integrated only with \(Z\,d\mu\).

## A combined cutoff

Let \(\theta_s\) be a smooth cutoff in \(|s|\), one up to 1 and zero from 2 onwards. Set \(\theta=\theta_g\theta_s\). By (3)–(5), the background volume of \(U\cap\{|s|\ge1\}\) is \(O(y^2+z^2)\) and
\[
 \|d\theta\|_{2,0}\le C(y+z).
 \tag{6}
\]
Indeed on the transition in the bundle variable the cutoff in the base variable restricts to comparable metrics. On \(\operatorname{supp}\theta\) both pairs of metrics are comparable, and \(\|s\|_2,\ \|A_h\|_2\) there are \(O(y+z)\) by (3)–(5) and the volume of the base transition region. The support of \(d\theta\) lies in the comparable base region and has volume \(O(y^2+z^2)\) even when the bundle metric is not comparable. Only the base metric is used on that support in cutoff errors for the metric equation.

We now assume \(z\le Cy\). Retain the curvature energies \(J,\mathcal B\) in (7) of [the tangent estimate](../moment.md) defined using the **original** two base regions \(U,V\). The tangent result (6) of [the comparison](../integral-gap.md) still gives \(\mathcal B\le C(J+m y^2)\) with the original cutoff. Use instead the combined cutoff in the anomaly pairing (7) of that comparison, namely
\[
 \mathcal L=\int\theta D_c v\wedge(f\omega-\Phi_*)+
              \int(1-\theta)D_c\omega\wedge(f\omega-\omega_0),
 \qquad \Phi_*=f_*\omega_* .
\]
Here \(f_*\) is the starred normalized volume factor. The new portion of \(U\) with \(1-\theta\ne0\) has volume \(O(y^2)\). Replacing \(dv\) by \(d\omega\) there changes its norm by at most \(C\delta y\) in \(L^2\), since \(d\omega_*=O(\delta)\). All cutoff terms in the integration by parts are bounded by \(C\delta y^2\) by (6) and the same volume bound. Thus \(\mathcal L\ge c y^2\). The corresponding tangent curvature pairing before multiplication by \(a\) is bounded above by \(C(\mathcal B+m y^2)\). Indeed the new unstarred square is bounded by the old difference square plus \(O(y^2)\) from the starred curvature on that set. In the fixed-form transgression error the derivative of \(\theta\) now costs \(O(y)\), and the tangent connection difference on its support still has \(L^2\) norm \(O(y)\) by the same two-section estimate.

Use \(G_h=F_h-F_{h_*}\) and
\[
 E=\int\theta |G_h|_{g,h_*}^2d\mu
      +\int(1-\theta)|F_h|_{g,h}^2d\mu.
\]
The gauge lower bound (8) of [the comparison](../integral-gap.md) holds with these choices. On the first term, where both metrics are comparable, the nonunitary and nonprimitive errors are controlled by \(\int\theta(|s|^2+j^2)d\mu=O(y^2)\). Off the cutoff the unstarred HYM sign gives the second term exactly when paired with \(f\omega\). Combining the constant-form contributions by Chern–Weil gives a starred remainder bounded by \(C\operatorname{Vol}_0(\theta\ne1)=O(y^2)\). The starred form deviation costs \(O(\delta E)\). In the cross term use \(G_h=\bar\partial A_h\) and move \(\bar\partial\) onto \(\theta(f\omega-\Phi_*+\omega_0)\). Its derivative is \(O(y)\) in \(L^2\) by (6) and the balance star identity, and on its support \(A_h\) has \(L^2\) norm \(O(y)\) by (3). Thus the gauge contribution before multiplication by \(a\) is at least \(c E-Cy^2\).

Finally, on \(U\) split the square of the anomaly difference using \(\theta\) and \(1-\theta\). In the first part compare the gauge curvatures in equivalent metrics as usual. In the second use \(|P_h-P_{h_*}|_g\le C(|F_h|_{g,h}^2+1)\), where \(P_h=\operatorname{Tr}F_h^2\). The constant is integrated only on a set of volume \(O(y^2)\). On \(V\) use the original equation and when \(\theta\ne0\) on \(V\) compare to the starred curvature only on the comparable transition of volume \(O(y^2)\). The intrinsic pointwise bound \(a^2 |F_h|_{g,h}^2\le C\epsilon\) and the corresponding tangent estimates therefore give
\[
 J\le C\epsilon^2\mathcal B+C\epsilon(E+y^2),\qquad
 \mathcal B\le C(m y^2+\epsilon E).
\]
Absorption in the anomaly pairing proves
\[
 c y^2+c a E\le C a(\mathcal B+m y^2)
                 \le C'\epsilon y^2+C'a\epsilon E .
\]
Thus \(y=z=0\) for sufficiently small \(\epsilon,\delta\). The base metrics coincide. Equations (2)–(5) then give \(p=0\) and hence identical bundle metrics. This proves the asserted final step.

## Scope

The only conditional coercivity input in this argument is \(z\le Cy\) for the base metric. It can be proved under the hypotheses of [the support theorem](support.md) by the existing tangent estimates. The argument here removes both gauge compactness and the gauge supremum construction from that proof. It does not eliminate the need to establish the base coercivity and the small dimensionless curvature condition.
