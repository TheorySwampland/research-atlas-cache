# Recombine the two companion sectors before calibrating a plane

The [annealed overlap formula](ward-companion-overlap.md) appears to leave a one-edge cavity for the spin term and a two-edge cavity for the parity term. In fact their combination is an original-temperature local response with **no deleted edge**. This gives an exact check on which part of the bridge geometry can contribute to the planar Ward target.

## Removing both cavities

Use the notation of the overlap formula, with \(Q=\sigma_y\sigma_z\), \(H=G-e\), \(e=uv\), and \(f=uw\). Put \(s=\sinh(2\beta_c)\), \(c=\cosh(2\beta_c)\), and \(t=\tanh\beta_c\). In the two-replica expansion on \(H\), conditional on equal overlap colors across \(f\), retaining the odd term on edge \(f\) instead of summing its two parity terms inserts the signed factor
\[
 \frac{s\,\sigma_u\sigma_w}{c+s\,\sigma_u\sigma_w}
       =sc\,\sigma_u\sigma_w-s^2.
\]
This is an insertion in the expansion, not a probabilistic conditional odd-edge rule for fixed replica spins. Multiply it by \(\mathbf1_{\{\tau_u=\tau_w\}}\). In the centered bridge excess, its coefficient is \(-c^{-1}\); the pinned-mean term has coefficient \(-s^2/(2c)\) multiplying \(\tau_u\tau_w\). Since
\[
 -\frac{s^2}{2c}\tau_u\tau_w
 -c^{-1}\mathbf1_{\{\tau_u=\tau_w\}}(sc\,\sigma_u\sigma_w-s^2)
 +\frac{(c-1)^2}{2c}
 =
 (c-1)-\tfrac s2(\sigma_u\sigma_w+\widetilde\sigma_u\widetilde\sigma_w),
\]
the spin and parity contributions become a single symmetric replica insertion. The constant \(c-1\) cancels in the transverse difference. Expanding the opposite-overlap indicator gives the following expression for the bridge-weighted excess **modulo a term independent of \(w\)**:
\[
 -\frac{s^2}{4}\left(\frac{Z_H}{Z_G}\right)^2
 \left[
 C_H(v,w)-g_H(u,v) C_H(u,w)+g_H(u,w)C_H(u,v)
 \right].
 \tag{1}
\]
Here \(C_J(i,j)=\operatorname{Cov}_J(Q,\sigma_i\sigma_j)\), \(g_J(i,j)=\langle \sigma_i\sigma_j\rangle_J\), and the bridge excess is multiplied by the actual \(\langle Q\rangle_G\) as in the overlap formula. The zero-order products \(g_H(y,z)g_H(i,j)\) cancel algebraically.

Write \(g=g_G(u,v)\), \(d=1-tg\). Restoring the ambient graph by the spin tilt \(e^{-\beta_c\sigma_u\sigma_v}\) gives
\[
 \left(\frac{Z_H}{Z_G}\right)^2=\frac{d^2}{1-t^2},\quad
 g_H(u,v)=\frac{g-t}{d},\quad
 g_H(u,w)=\frac{g_G(u,w)-t g_G(v,w)}{d}.
\]
For the covariances differentiate these last two ratios after introducing the same external source \(hQ\) in both \(G,H\). For example \(C_H(u,v)=(1-t^2)C_G(u,v)/d^2\). Substitution removes all cavity factors in (1), leaving
\[
 -\frac{s^2}{4}
 \left[C_G(v,w)-g_G(u,v)C_G(u,w)+g_G(u,w)C_G(u,v)\right].
 \tag{2}
\]
No translation or reflection assumption is used in (2). In particular, when the two adjacent queried edges \(e,f\) exchange roles, the last two terms switch sign. After taking the centered differences in the two query directions, the sum of the two routings keeps only the diagonal covariance. This recovers the total plaquette response and also shows the individual routed thermal correction with its exact sign.

## One normal routing on a full plane

Fix \(e=(x,x+n)\) across a flat plane and take \(w_\pm=x\pm q\) for a coordinate tangent \(q\). In a homogeneous transverse periodic cylinder, or with homogeneous infinite-volume bond means, \(g_G(x,w_+)=g_G(x,w_-)\), and \(g_G(x,x+n)\) is constant along the plane. The last term in (2) therefore vanishes in the difference. The second term is a transverse discrete derivative of the response of a single tangential nearest-neighbor bond:
\[
 C_G(x,x+q)-C_G(x,x-q)
 = C_G(x,x+q)-C_G(x-q,x).
\]
On the complete periodic plane this sums to zero, with the two magnetic sources held fixed. Thus one normal routing by itself gives
\[
 -\tfrac{s^2}{4}
 \sum_{x\ \mathrm{in\ plane}}\operatorname{Cov}_G\!
 \left(Q,\,\sigma_{x+n}(\sigma_{x+q}-\sigma_{x-q})\right).
 \tag{3}
\]
This is exactly the diagonal bilinear used in [Astra Pro's fixed-cut calibration](https://github.com/TheorySwampland/research-atlas-cache/blob/7917ebe38846c9ed51a3ac782d25d8ba37f44ce4/problem/0013-three-dimensional-ising-limit/attempt/20261207-stress-ward-astra-pro/work/flat-flux-calibration.md), up to the displayed geometric sign and their separately fixed coefficient. If the plane is weighted by a compact function, summation by parts retains the thermal term with its exact coefficient times the discrete derivative of that function. One cannot discard it before checking the return geometry of a closed collar.

This comparison uses the pinned spin term and parity term together. Neither gives a distinct reservoir that can be added to the already calibrated native bilinear. For the same fixed magnetic pair, obtaining the nonlinear share of the separator contact still requires the actual diagonal matrix element (or the original body-term residual); the sector recombination does not pay it.
