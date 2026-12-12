# A fixed rank-one increment of the balanced matrix

## Theorem

Let \(X=\mathbb C^3/\Gamma\) carry a solution of [#99](../../../problem.md). Work in any constant linear holomorphic coordinates upstairs and put
\[
 g=(g_{j\bar i})_{ij},\qquad
 \omega=i\sum_{i,j} g_{j\bar i}\,dz_j\wedge d\bar z_i,\qquad
 H=\sqrt{\det g}\, g^{-1}.
\]
Here \(g\) acts on columns and \(H\) is the **transpose** of the balanced matrix in [the separated-profile proof](separated.md). In particular the equations give
\[
 g=\operatorname{adj} H,\qquad \sum_j\partial_j H_{ji}=0.
\]
Suppose
\[
 H=H_0+cP,\qquad P=vv^\dagger,\qquad v^\dagger v=1,
 \tag{1}
\]
where \(H_0\) is constant Hermitian, \(c\ne0\) is a real constant, and \(P\) is a smooth field of orthogonal projectors of rank one. Only local lifts \(v\) are required. Then the solution is the reference pair, at every positive coupling. The fixed \(H_0\) need not be scalar or positive. This includes metrics \(g\) having two distinct constant eigenvalues of multiplicity one and two in any fixed frame, with no assumption on how the eigenlines vary.

## Proof

As in [the diagonal reduction](../torus/complex-diagonal.md), the gauge curvature vanishes on a torus. Balance gives precisely (1) of [the three-dimensional span proof](plucker.md) for the line field \(\nu=[v]\). By that proof and [the planar exclusion](planar.md), \(\nu\) is constant along every projected affine line in its own direction.

Assume \(d\nu\ne0\) somewhere. No such affine line can be dense in the torus, since otherwise the direction is constant everywhere. Hence each line direction lies in one of the countably many complex hyperplanes \(\ker(\partial\xi)\) associated with nonzero real integral characters \(\xi\) of the torus. This follows from the character description of subtorus closures given in [the three-dimensional span proof](plucker.md). The inverse images of the corresponding projective lines are closed. Baire's theorem on the open set where \(d\nu\ne0\) gives a nonempty open set where \(\nu\) lies in a single fixed complex two-plane.

Make a constant unitary coordinate change and shrink the open set so \(\nu=[1:w:0]\). The field is constant along the affine lines, hence
\[
 Z w=Z\bar w=0,\qquad \bar Z w=0,\qquad Z=\partial_1+w\partial_2 .
\]
Balance in the first column gives
\[
 0=Z(1+|w|^2)^{-1}+(1+|w|^2)^{-1}\partial_2 w .
\]
Thus \(\partial_2 w=0\). Differentiating \(\bar Z w=0\) by \(\partial_2\) gives \(|\partial_{\bar2} w|^2=0\). The line equations now give both first-coordinate derivatives zero as well.

Consequently \(g\) depends locally only on \(z_3,\bar z_3\), and \(\operatorname{Tr} R_g^2=0\) since every curvature component has the same base legs. The anomaly forces \(\partial_3\partial_{\bar3} g\) to vanish in its upper \(2\times2\) block. The upper block of \(\operatorname{adj}H\) is \(H_{33}\) times the two-dimensional adjugate of the upper block of \(H\), plus a constant matrix from the cross entries. The scalar \(H_{33}\) is constant positive, and the two-dimensional adjugate is an invertible linear map. Thus \(\partial_3\partial_{\bar3}P=0\). Taking the Laplacian of \(\operatorname{tr}(P^\dagger P)=1\) shows \(dP=0\) there, a contradiction.

Therefore \(g\) is constant. The harmonic normalization fixes it to the reference metric, and the gauge metric is already fixed. The result also applies whenever the reference is flat and the form (1) holds on a finite torus cover, by the [flat gauge reduction](../holonomy.md) and descent of parallelism.

## Scope

The line argument uses the constant length of the increment in (1). If the coefficient of the projector varies, the transverse volume equation (2) in [the polarization argument](plucker.md) has an additional density, and the finite-dimensional polarization step does not follow. The theorem also leaves arbitrary constant spectra with three distinct eigenvalues open.
