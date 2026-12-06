# Native transfer-matrix test of the planar Ward current

For the exact nearest-neighbor Ising transfer matrix, the flat signed linear bond insertion is an explicit **nearest-neighbor hopping current in the \(X\)-spin basis**. The endpoint rewire instead inserts the sine of **total** tangential momentum. They agree up to one scalar on the one-flip sector but disagree already on a three-flip subspace of *exactly zero* total momentum. This rules out controlling the linear Ward error just by smoothness in the total momentum, before checking which transfer-energy states the buffered magnetic probes actually see.

## Two insertions into the original transfer matrix

Take a periodic two-dimensional slice of side \(N\) and regard the third direction as transfer time. Use the original ferromagnetic coupling \(\beta=\beta_c\) in every direction; the algebra also holds at other positive \(\beta\). Write
\[
 T=D K D,\qquad K_{\sigma,\tau}=\exp\big(\beta\sum_x\sigma_x\tau_x\big),
 \qquad D_{\sigma,\sigma}=\exp\big(\tfrac{\beta}{2}\sum_{\langle x,y\rangle_{\parallel}}\sigma_x\sigma_y\big).
\]
All matrices here use the usual configuration Hilbert space. Its row spin \(Z_x\) is diagonal, with Pauli \(X_x,Y_x\) in that basis. With \(\tanh h=e^{-2\beta}\), \(K\) is a positive scalar times \(e^{h\sum_x X_x}\). Let \(S\) be the unitary one-step slice translation with the convention \((KS)_{\sigma,\tau}=\exp(\beta\sum_x\sigma_x\tau_{x+e_1})\). It commutes with \(D,K,T\).

Use the complete plane rewire in a cylinder with free ends, or with infinite transfer time, so that the entire future half can be translated without introducing a second seam. At one bond between consecutive slices, the normalized signed **endpoint** insertion, divided by the unperturbed transfer on both sides, is
\[
 T^{-1/2}\frac{D K(S-S^{-1})D}{2a}T^{-1/2}
      =\frac{S-S^{-1}}{2a}.
\]
It is the exact translation difference on every buffered magnetic product. For the signed **linear** insertion the replacement is \(D B D/a\) where
\[
 B=\frac{\beta}{2}\sum_x
     (Z_x K Z_{x+e_1}-Z_{x+e_1}K Z_x).
\]
These antisymmetric kernels have zero one-point expectation in the original slice-reflection invariant state, so no centering correction is required. For normalized matrix elements at the cut, the unitary \(V=T^{-1/2}D K^{1/2}\) commutes with \(S\) and
\[
 T^{-1/2}D B D T^{-1/2}=V J V^*,\qquad
 J=\beta\cosh h\,\sinh h\sum_x i(Y_x Z_{x+e_1}-Z_xY_{x+e_1}).
\]
Indeed \(e^{-hX/2}Ze^{hX/2}=\cosh h\,Z+i\sinh h\,Y\); the inverse has the opposite sign. The \(ZZ\) and \(YY\) terms cancel when the bond orientation is subtracted. The identity is on the physical transfer space after \(V\); no independent surface measure or approximation to the true Gibbs law has been introduced.

## Why total momentum alone does not control the defect

In the \(X\)-basis, \(i(Y_x Z_y-Z_xY_y)\) flips both signs at \(x,y\) with coefficient \(s_x-s_y\). Thus \(J\) preserves the number of reversed \(X\)-spins, commutes with \(K\), and acts separately on each row parallel to \(e_1\). On a row with one reversed spin, \(J\) acts as a nearest-neighbor difference with eigenvalue \(4i\beta\cosh h\,\sinh h\sin k\) on the wave of momentum \(k\) (use the same orientation as \(S\)). This coefficient is \(2\beta/\sinh(2\beta)\) times \(i\sin k\). It gives one unique scalar calibration for the one-flip sector.

For three different parallel rows with one reversed spin each, take the tensor product of the three row waves at \(k,k,-2k\), with all other spins \(X=+1\). This is an invariant subspace for \(J\) and \(S\), since no term hops between rows. The endpoint generator annihilates this vector exactly: total momentum is zero. Yet the linear operator has eigenvalue
\[
 4i\beta\cosh h\,\sinh h\,(2\sin k-\sin(2k)).
\]
Take a sequence of allowed \(k\) tending to a fixed value in \((0,\pi)\). The modulus stays positive independently of \(N\). Applying \(V\) gives the same obstruction at the physical cut, including after multiplication by any nonzero scalar independent of the mesh. These vectors specify a failed operator comparison, not low transfer-energy Ising states.

There is also a genuine microscopic conservation defect. As \(V^* T V=K^{1/2}D^2K^{1/2}\) and \(J\) commutes with \(K\), \([VJV^*,T]=0\) would imply \([J,D^2]=0\). In the \(Z\)-basis \(J\) flips site \(x\) with coefficient proportional to \(\sigma_x(\sigma_{x-e_1}-\sigma_{x+e_1})\). If the two \(e_1\)-neighbors have opposite signs but the other two neighbors both have sign \(+\), the coefficient is nonzero and the flip changes \(D^2\). Thus this commutator is nonzero, for every positive \(\beta\) and an ordinary sufficiently large torus. The exact endpoint generator has no such defect. This calculation does not decide whether the defect survives after transfer in physical units.

## A reduced original-model estimate that would suffice on the plane

Normalize \(T\) by its top eigenvalue and put \(H_a=-a^{-1}\log(T/\lambda_{\max})\). For two source states at physical distances at least \(\delta>0\) from the cut, let the intervening transfers act on both sides. If the undamped states have bounded norm, the defect can be tested in the \(H_a\le L\log(1/a)\) space alone, for any \(L>3/\delta\) when \(N=O(a^{-1})\). In fact the full defect divided by \(a\) has norm \(O(a^{-1}N^2)=O(a^{-3})\); on either omitted side the transfer norm is at most \(a^{\delta L}\) by the spectral theorem. The same conclusion holds for polynomially bounded initial state norms upon increasing \(L\). This applies to powers of normalized \(T\) representing the intervening source-free slices (absorbing a bounded slice ambiguity by a slightly smaller \(\delta\)).

The concrete task is therefore a signed, low-transfer-energy matrix element comparison of \(VJV^*/a\) to \((S-S^{-1})/(2a)\) for the actual buffered source states. It must control relative-momentum contributions even at total momentum zero, or find an additional local term that cancels them. The operator obstruction explains why deriving the endpoint momentum from translational invariance alone cannot perform this step. The calculation is a full-plane diagnostic, not a closure of the compact collar, and does not prove existence of local stress or a separated non-Gaussian tangent.
