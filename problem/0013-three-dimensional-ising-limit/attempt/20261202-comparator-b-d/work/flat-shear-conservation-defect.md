# The flat Ising current has an exact transverse conservation defect

The [native flat linear Ward insertion](flat-shear-transfer-current.md) has an exact local continuity test on the original transfer space. Moving its cut one lattice slice changes the response by the matrix element of an explicit **three-site operator**, with no logarithm of the transfer matrix and no signed rewiring interpolation. The defect vanishes identically with one tangential dimension (2D Ising). In 3D it is purely due to the second tangential direction.

## Normalized commutator on the physical slice

Use the preceding notation: \(T=DKD\), \(D\) is the half-weight of the in-slice ferromagnetic bonds, \(K\) is a scalar times \(e^{h\sum X_x}\), \(\tanh h=e^{-2\beta}\), and \(V=T^{-1/2}DK^{1/2}\). The signed linear insertion before the \(1/a\) normalization is \(Q=VJV^*\), with
\[
 J=\beta\cosh h\,\sinh h\sum_x i(Y_x Z_{x+e_1}-Z_xY_{x+e_1}),\qquad
 [J,K]=0 .
\]
Put \(W=D^2\). Since \(V^*TV=K^{1/2}WK^{1/2}\) and \(VK^{1/2}D=T^{1/2}\), there is no conjugation remaining in the normalized commutator:
\[
 F:=T^{-1/2}[Q,T]T^{-1/2}
    =W^{-1/2}[J,W]W^{-1/2}.
 \tag{1}
\]
The same identity holds with \(T\) replaced by \(T/\lambda_{\max}\). Both \(F\) and the following formulas act on the full physical slice Hilbert space.

In the \(Z\)-configuration basis, \(J|\sigma\rangle\) has coefficient
\(\beta\cosh h\,\sinh h\,\sigma_x(\sigma_{x-e_1}-\sigma_{x+e_1})\) on the configuration with site \(x\) flipped. Thus the coefficient of \(F|\sigma\rangle\) on that flip is
\[
 2\beta\cosh h\,\sinh h\,
 (\sigma_{x-e_1}-\sigma_{x+e_1})
 \sinh\left(\beta\sum_{y\sim_\parallel x}\sigma_y\right).
\]
Here the ratio of the two diagonal weights in (1) uses the exact local Ising flip energy. When the two \(e_1\) neighbors agree, the leading difference is zero. When they disagree, they cancel inside the hyperbolic sine. The remaining sum is \(\sigma_{x-e_2}+\sigma_{x+e_2}\), whose values are \(-2,0,2\); its hyperbolic sine is therefore \(\tfrac12\sinh(2\beta)(\sigma_{x-e_2}+\sigma_{x+e_2})\). Using \(\cosh h\,\sinh h=1/(2\sinh(2\beta))\) gives
\[
 \boxed{
 F=\frac{\beta}{2}\sum_x X_x
          (Z_{x-e_1}-Z_{x+e_1})(Z_{x-e_2}+Z_{x+e_2}) .
 \ }
 \tag{2}
\]
All factors in each term of (2) commute. The defect is self-adjoint, even under global spin flip, odd under reflection in \(e_1\), and vanishes identically in 2D, where the transverse term is absent. Thus in 2D the bare planar current is *exactly conserved*, though exact conservation by itself does not prove its normalization as the continuum translation charge. In 3D (2) is nonzero for an ordinary torus: take unequal longitudinal neighbors and equal transverse neighbors. This identifies what breaks conservation directly on the critical model; it is not a lower bound in the continuum.

## Adjacent-cut and separated-source test

Write \(P=T/\lambda_{\max}\). Let fixed prepared states \(\psi,\varphi\) on either side of a source-free cut be separated by \(m+n\) transfer steps, and use \(\langle\psi,P^{m}Q P^{n}\varphi\rangle/a\) for the insertion, placing the cut at a slice midpoint to account for half steps. There is an exact adjacent-cut formula (integer powers for the displayed algebra; positive half powers can instead be put in the prepared states):
\[
 \frac{\langle\psi,(P^m Q P^n-P^{m+1}QP^{n-1})\varphi\rangle}{a}
   =\frac{\langle\psi,P^{m+1/2} F P^{n-1/2}\varphi\rangle}{a}.
 \tag{3}
\]
The true endpoint generator \((S-S^{-1})/(2a)\) commutes with \(P\); its value is exactly unchanged by this cut move. Thus comparing two cuts at fixed physical separation inside the buffer gives a test of the linear candidate **independent of its overall scalar**. If the summed right side of (3) has a nonzero limit and the true common Ward value is nonzero, no fixed nonzero scalar can match both cuts. Conversely, uniform \(o(a^2)\) for the *unscaled, buffered* matrix elements of (2) is sufficient for the linear responses to agree at all cuts in a bounded physical range: there are \(O(1/a)\) terms in the telescope and a further factor \(1/a\). Agreement of these cuts would still leave one common amplitude to match. No \(o(a^2)\) estimate is asserted here.

One exact cancellation removes the unrestricted zero-total-momentum obstruction from a useful subset of actual probes. In the infinite cylinder, the Perron state of \(P\) is unique (entrywise positivity), hence even under \(e_1\) reflection. A single magnetic source summed over \(e_1\) with constant weight, with arbitrary profile in \(e_2\) and transfer time, creates an \(e_1\)-even state. Both \(Q\) and \(F\) are odd under that reflection, so their matrix elements between two such source states vanish exactly, as does the endpoint generator. The zero-total-momentum three-flip witness uses states outside this single-source reflection-even channel. Nonzero longitudinal Fourier modes and general multi-source states are not covered by this cancellation.

The next native estimate is (3) for two nonzero-longitudinal-momentum, positively buffered magnetic probes. Equation (2) can be read directly in the original transfer experiment: it is a one-site flip times a signed difference and a sum of its two kinds of tangential neighbors. The aim is to bound the telescope or detect a nonzero difference between equal Ward targets, not compare the full operator on unrestricted states. This remains a flat-plane diagnostic, not a closed-surface Ward identity.
