# Variable size of a rank-one increment

## Theorem

Use the column convention of [the projector theorem](projector.md) on an arbitrary complex three-torus. Let \(H=\sqrt{\det g}\,g^{-1}=H_0+S\), where \(H_0\) is constant Hermitian and \(S\) is a smooth Hermitian matrix of rank at most one. In either of the following cases every normalized solution of [#99](../../../problem.md) is the reference pair at every positive coupling.

* \(S=WW^\dagger\) or \(S=-WW^\dagger\) for a global smooth complex vector field \(W\), allowed to vanish.
* \(S=\ell P\) for a smooth real function \(\ell\) and a global smooth orthogonal projector \(P\) onto a line. Write \(\nu:X\to\mathbb P^2\) for the corresponding map. For local unit lifts \(v\) define
\[
 \Gamma=|\ell|\,(\iota_v\Omega)\wedge\overline{\iota_v\Omega},
 \qquad
 \int_X\nu^*\omega_{\rm FS}\wedge\Gamma=0 ,
 \tag{1}
\]
where the integral condition is the hypothesis and \(\omega_{\rm FS}\) is the positive Fubini–Study form. The form \(\Gamma\) is closed in distributions by balance, as shown below. The condition holds, in particular, when the line bundle has zero real first Chern class, or when \(\nu\) has a global smooth unit lift. The sign of \(\ell\) may vary.

The size \(\operatorname{tr}S\) need not be constant. Conversely, the earlier result for a constant increment size requires no cohomological hypothesis on the line. Both results concern a special rank condition in a fixed frame.

## Affine leaves

On the open set \(O=\{S\ne0\}\) write \(S=\ell vv^\dagger\), \(\ell=\operatorname{tr}S\ne0\), \(|v|=1\). Use a constant holomorphic volume form \(\Omega\). The form \(\Gamma\) in (1) is positive and closed there by \(\sum_i\partial_i S_{ij}=0\) and its conjugate. In the second case, \(\Gamma\) is globally closed in distributions since the signed form is closed and the weak derivative of \(|\ell|\) is \(\operatorname{sign}(\ell)\,d\ell\) almost everywhere. In the first case \(\Gamma=(\iota_W\Omega)\wedge\overline{\iota_W\Omega}\) is smooth and closed. The kernel of \(\Gamma\) on \(O\) gives a foliation by complex curves by the graph and closed-kernel argument in [the transverse volume calculation](plucker.md). Its Gauss map \(\nu\) along each curve is holomorphic, being the projectivized derivative of a holomorphic immersion. Thus
\[
 \nu^*\omega_{\rm FS}\wedge\Gamma\ge0\quad\text{on }O,
\]
with equality precisely where the line does not change along the leaf.

In the second case (1) immediately yields equality everywhere on \(O\). For the first case put \(\rho=|W|^2\). On \(O\) take the unit lift \(v=W/\sqrt\rho\). The real one-form \(\beta=-i v^\dagger dv\) satisfies \(d\beta=\nu^*\omega_{\rm FS}\) for the normalization \(\omega_{\rm FS}=i\partial\bar\partial\log(1+|w|^2)\) in a projective chart. This follows by taking \(v=(1,w)/\sqrt{1+|w|^2}\) there, since a change of unit phase adds a locally exact one-form to \(\beta\). We have
\[
 |\beta|\le C|dW|/\sqrt\rho,\quad
 |d\rho|\le 2\sqrt\rho\,|dW|,\quad
 |\Gamma|\le C\rho .
\]
Use a smooth cutoff \(\chi(\rho/\eta)\) equal to zero below 1 and one above 2 in its argument. By Stokes the integral of \(\chi\,d\beta\wedge\Gamma\) is bounded in absolute value by \(C\int_{\eta\le\rho\le2\eta}|dW|^2dV_0\), which tends to zero. Nonnegativity implies equality on \(O\) also in this case. All leaves in \(O\) are therefore locally affine.

We verify that they extend as affine lines inside \(O\) even when \(S\) vanishes elsewhere. In a flow box on the universal cover parametrize the plaques by \(F(z,b)=C(b)+z A(b)\) with \(b\) real transverse coordinates. The longitudinal vector \(A\ne0\) is independent of \(z\). Evaluating the pullback of \(\Gamma\) on the four transverse coordinates gives a strictly positive function of \(b\) independent of \(z\) by closedness, after choosing orientation. The determinant formula in (2) of [the transverse volume calculation](plucker.md) reads
\[
 |\ell(F)|^{-1}
 =\frac{\Theta\wedge\bar\Theta}{|A|^2\Gamma_b},\qquad
 \Theta(\xi,\eta)=\Omega(A,d_bF(\xi),d_bF(\eta)).
\]
For fixed \(b\) this is a polynomial in \(z,\bar z\) of bounded degree. In overlapping boxes the affine parameter along that line changes by an affine complex transformation. Thus on the connected component of its affine parameter domain in \(O\) through the initial point, the same polynomial represents the reciprocal. More explicitly, the set where the line is tangent to \(\nu\) is open there by local affine extension and closed by continuity. Polynomial agreement then extends along any chain of boxes. No boundary point at finite parameter is possible, since \(S\) would tend to zero there while the polynomial remains finite. Consequently the whole affine line projects into \(O\). In particular the direction is constant on its closure wherever \(S\ne0\). In fact \(\ell\) itself is constant on the line, since the reciprocal polynomial near any base point has bounded values along a sequence tending to infinity on each fixed ray by recurrence of linear translations of the torus. Its restriction to each ray is therefore constant.

## Eliminating a changing line

Suppose the line varies on some open set of \(O\) where \(d\nu\ne0\). No affine leaf meeting that set can be dense in the full torus. The same Baire argument as in [the fixed-size result](projector.md) gives a smaller open subset on which \(\nu\) lies in a fixed complex two-plane \(K\). Make a constant unitary coordinate change to put \(K=\mathbb C^2\times0\).

Let \(J\) be the closed subgroup generated by \(K\) modulo the lattice. All but countably many projective directions in \(K\) generate \(J\), by the character description in [the three-dimensional span proof](plucker.md). Since \(d\nu\ne0\) on our open set, the points with such nonexceptional directions are dense there. For each such point the entire matrix \(S\) is constant on its translate by \(J\), by the constancy of both size and direction on the affine line and continuity of \(S\). Thus all derivatives of \(H\) in the first two complex coordinates vanish throughout the open set by continuity.

As \(g=\operatorname{adj}H\), its curvature square vanishes there by dependence on only the third coordinate. The gauge curvature vanishes globally. The anomaly gives harmonicity in the third coordinate of the upper block of \(g\). As in [the fixed-size proof](projector.md), the upper block of \(S\) is then a harmonic matrix, since the \(33\) entry is fixed positive and the other entries off this block are constant. On a neighborhood of fixed sign, a harmonic semidefinite rank-one matrix has constant kernel. Indeed a constant vector in its kernel at a point gives a nonnegative harmonic scalar after adjusting the sign, and the minimum principle forces that vector into the kernel everywhere nearby. This contradicts variation of \(\nu\).

## A scalar equation across the zero set

We now know that the line is constant on each connected component of \(O\). If \(O=X\), choose a positive constant matrix \(H_0'\) equal to the value of \(H\) at any point and write \(H\) as \(H_0'\) plus a scalar times that same fixed projector. If \(O\ne X\), \(H_0\) itself is positive by evaluation at a zero. In either case normalize the positive constant part to \(I\) by a constant linear coordinate change, using the transformation law in [the Fourier theorem](jet-gap.md). The new increment on each component still has constant line and rank at most one.

In the resulting coordinates put \(k=\det H>0\). On each component rotate the constant line to the first axis, so \(H=\operatorname{diag}(k,1,1)\) and \(g=\operatorname{diag}(1,k,k)\). Balance gives \(\partial_1 k=0\). With \(D=i\partial\bar\partial\), \(\omega_I\) the constant form, and \(u=\log k\), the plane equation gives
\[
 Dk\wedge\omega_I^2+4\alpha'(Du)^2\wedge\omega_I=0 .
 \tag{2}
\]
Indeed locally \(Dk\) and \(Du\) have only transverse legs. The varying part of \(\omega\) is \(k(\omega_I-i\,dz_1\wedge d\bar z_1)\). Wedging its \(D\)-derivative with \(\omega_I\) gives exactly half of \(Dk\wedge\omega_I^2\), while the curvature term is \(-2(Du)^2\wedge\omega_I\). Multiplying by two gives (2).

Equation (2) holds also on the interior of the zero set and hence globally by smoothness. At a global minimum of \(u\), both terms are nonnegative and the first forces the complex Hessian to vanish. Writing the quadratic term as a linear contraction with the Hessian of \(u\) at this solution, and the gradient square in \(D e^u\) as a first-order term, gives a uniformly elliptic real linear equation near every minimum point. Its zeroth-order term vanishes. The strong minimum principle makes the global minimum set open and closed, so \(k\) is constant. If the original increment has a zero, the normalized constant is one and \(H=I\). Otherwise the line is fixed everywhere and constant \(k\) again gives constant \(H\). The harmonic condition now finishes the proof.

## A criterion with no global lift

The same result holds if on \(O\) alone the complex antilinear differential of \(\nu\) has complex rank at most one, even if the direction has no extension across the zero set. This includes direction maps with image in a complex projective curve. At smooth points of the curve the rank assertion is immediate. For a singular curve use that the singular set is finite and continuity of the minors, also on interiors mapped into singular points.

It suffices to prove that the leaves in \(O\) are locally affine. Take unitary linear coordinates adapted at a point so the line has slope \((1,w_2,w_3)\) with \(w=0\) at that point. Set
\[
 Z=\partial_1+\sum_{\alpha=2}^3 w_\alpha\partial_\alpha,\qquad
 q=|\ell|,\qquad \rho=q/(1+|w|^2).
\]
The kernel foliation gives \(\bar Z w=0\), and balance in the first column gives
\(Z\log\rho=-\sum_{\alpha=2}^3\partial_\alpha w_\alpha\).
The bracket \([Z,\bar Z]\) vanishes, as does the derivative of the coefficients of \(Z\) along \(\bar Z\). Differentiating the last identity along \(\bar Z\) and evaluating at the point gives
\[
 (\log q)_{1\bar1}=|\partial_1 w|^2+
 \operatorname{tr}(N\bar N),\qquad
 N_{\alpha\beta}=\partial_{\bar\beta}w_\alpha,\quad \alpha,\beta=2,3 .
\]
In fact \(\bar Z\partial_\alpha w_\alpha
=-\sum_\beta(\partial_\alpha\bar w_\beta)\partial_{\bar\beta}w_\alpha\), and the contribution of \(\log(1+|w|^2)\) is the first squared norm. The matrix \(N\) has rank at most one by assumption. If \(N=ab^t\), \(\operatorname{tr}(N\bar N)=|b^t\bar a|^2\ge0\).

Thus the Levi form of \(q\) in its own line direction is nonnegative everywhere on \(O\), and dominates \(q|\partial_1 w|^2\) in the adapted coordinates. The positive matrix \(qP\) on \(O\) has zero divergence in both conjugate senses. Test this inequality in flat volume against \(qP\) with an additional smooth nondecreasing cutoff in \(q\), vanishing below \(\eta>0\) and one above \(2\eta\). Integration by parts moves one derivative onto the cutoff and gives a nonpositive integral, since its derivative is nonnegative. Hence \(\partial_1 w=0\) where \(q>2\eta\) in adapted coordinates at every point. Letting \(\eta\) decrease proves constancy of the Gauss map along every leaf. The affine extension and anomaly arguments above now apply.
