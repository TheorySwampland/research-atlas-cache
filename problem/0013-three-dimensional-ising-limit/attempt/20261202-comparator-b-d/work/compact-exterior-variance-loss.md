# Buffered variance bound for the entire compact trace-free score

The [flat diagonal estimate](diagonal-sheet-exterior-variance-loss.md)
treated one simple score and two parallel far regions. The original
compact representative can be covered by the same argument, including
its return geometry, with two kinds of reflection. This section
estimates its exterior projection at the \(R^2\) norm scale; the
physical closed Ward comparison uses the unscaled score instead.

## Arbitrary distant observations of one local reflection-odd sheet

Fix a coordinate or diagonal reflection \(\theta\), with a sheet
of anchors in its fixed plane (at a bond midplane, use the tangential
plaquette anchors). Let \(B_x\) be a translated local real function,
odd under \(\theta\), with a fixed finite footprint centered at
the sheet. It may use spins from both halves and the middle plane.
Its footprint can be taken reflection invariant. Use the
oscillation bound \(2L_u\) for the change from flipping a spin at
offset \(u\) in either open half. Let \(O\) be an arbitrary set of
original spins at graph distance at least \(H\) from all active
footprints; it need not be a pair of parallel walls. Enlarge it to
\(O\cup\theta O\), which retains the separation, and argue in a
symmetric finite free box.

Conditional on the reflection-plane variables \(\eta\), the
two halves are independent reflected ferromagnets. For sites in
the two halves let \(L_x(\sigma)=\sum_u L_u\sigma_{x+u}\), now
using all the offsets in both halves. Both \(L_x+B_x\) and
\(L_x-B_x\) are increasing with \(\eta\) fixed. Conditional
prediction onto pins in either half is order preserving, so the
two sign pairs of FKG bound
\[
 \left|\operatorname{Cov}\big(\mathbb E[B_x\mid\eta,O],
                             \mathbb E[B_y\mid\eta,O]\mid\eta\big)\right|
 \le\operatorname{Cov}\big(\mathbb E[L_x\mid\eta,O],
                           \mathbb E[L_y\mid\eta,O]\mid\eta\big)
 \le\operatorname{Cov}(L_x,L_y\mid\eta).
\]
The second inequality is total covariance and conditional FKG
after pinning \(O\). Conditional FKG holds on the actual remaining
pair graph with the induced signed fields. The two halves
contribute independently to the last expression. On averaging
over \(\eta\), their covariance kernels are the original
reflected magnetic differences, as in
[the diagonal kernel proof](diagonal-shear-area-variance.md).
Call the resulting nonnegative row kernel \(K_B\).

There is also a uniform amplitude bound. Couple the extrema
(all plus pins, all minus pins) monotonically conditional on
\(\eta\). For each site used by \(B_x\), the resulting spin
contrast is at most \(2m^+_{\lfloor cH\rfloor}\) by
[Ding–Song–Sun](https://arxiv.org/abs/2107.09243), removing
the middle-plane background and then comparing with a plus
cube inside the pin distance. The same monotone coupling
bounds the difference of expectations of a possibly
nonmonotone \(B_x\) by its single-site oscillation envelope.
As \(\mathbb E[B_x\mid\eta]=0\) by reflection, this bounds
\(\left|\mathbb E[B_x\mid\eta,O]\right|\) by
\(C_B m^+_{\lfloor cH\rfloor}\). In particular the conditional
mean given just \(\eta\) is zero for every such prediction,
so averaging its conditional covariance incurs no extra term.
Take the smaller of this squared bound and \(K_B\) for each
covariance entry. Conditioning back down onto the original \(O\)
and summing with \(2|w_xw_y|\le w_x^2+w_y^2\) gives
\[
 \left\|\mathbb E\!\left[\sum_xw_x B_x\mid O\right]\right\|_2
 \le \sqrt{\tau_B(H)}\,\|w\|_{\ell^2},\qquad
 \tau_B(H)=\sum_z\min\{K_B(z),C_B(m^+_{\lfloor cH\rfloor})^2\}.
                                                               \tag{1}
\]
Free exhaustion is taken first with a finite number of observed
sites and finite score support. Infinite observation sets follow
by \(L^2\) martingale convergence. This proof does not assume
conditional independence of infinite half states.

## The actual coordinate plaquette works at a bond midplane

For the reflection across \(x_i=j+\tfrac12\), subdivide each
crossing nearest-neighbor bond with an auxiliary spin and two
equal couplings \(K>0\) satisfying
\(\tanh^2 K=\tanh\beta_c\). Summing the new spin gives a constant
times the original bond weight, since the pair dependence is
\(1+\sigma\sigma'\tanh^2 K\). Thus the original-spin marginal,
including all observed spins and original correlations, is
unchanged. Conditioning the auxiliary midplane makes the
original halves independent. The larger \(K\) appears only in
the fixed middle-plane fields; the contrast argument removes
these fields before comparing to the original plus cube,
whose pair coupling is \(\beta_c\).

The reflected kernel is summable also in this geometry.
For an original magnetic site at positive-side displacement
from the midplane with integer distance \(h\) to its image,
the diagonal reflection difference has Fourier multiplier
\(1-\cos(hk_i)\). Tangential Fejér averages and the original
infrared bound leave a uniformly bounded normal integral of
\(\min(Ch^2,C|k_i|^{-2})\), of order \(h\). Mixed offsets
follow by Cauchy–Schwarz on the plane sums exactly as for the
diagonal plane. A coordinate site-plane can be treated
without decoration. Hence \(K_B\) in (1) is summable in all
the required geometries. The 3D critical
[vanishing of plus magnetization](https://arxiv.org/abs/1311.1937)
then implies \(\tau_B(H)\to0\) by dominated convergence.

On a crossing plaquette with vertices \(A=x,B=x+e_i,
C=x+e_q,D=x+e_i+e_q\), the reflection exchanges \(A,B\)
and \(C,D\), so
\(\sigma_B\sigma_C-\sigma_A\sigma_D\) is odd. Thus the
[exact plaquette formula for the compact shear](compact-symmetric-shear.md)
is in the class (1), sheet by sheet, with its original weights.

## Assemble the compact representative, including its diagonal terms

Use the [centered trace-free score](compact-trace-free-ward-flux.md)
for a fixed smooth compact solenoidal velocity at lattice
mesh \(a=1/R\), with weights \(w_i^q=-a^{-1}\delta_i(v_a)_q\).
All weights are bounded and supported in a fixed physical
collar. For \(i\ne q\), the plaquette formula expresses
the score as the off-diagonal plaquette contrasts, sliced
by plane \(x_i=j+\tfrac12\). The diagonal part also admits
a reflection-odd decomposition. Since
\(\sum_i w_i^i=0\) exactly it is a sum of
\(w_i^i(x)(M_i^i(x)-M_3^3(x))\), \(i=1,2\).
For each fixed \(j=x_i-x_3\) use the affine reflection
exchanging axes \(i,3\) about the plane \(x_i-x_3=j\).
It fixes the anchors \(x\). The exact site-centering and
cubic covariance of the bond expressions exchange
\(M_i^i,M_3^3\). Their difference is thus a bounded local
reflection-odd polynomial to which (1) applies.

For each orientation there are \(O(R)\) active sheets,
each with \(O(R^2)\) bounded weights. Although the number
of sheets grows, summing the norms in (1) pays
\(\sum_{\rm sheets}\|w_{\rm sheet}\|_{\ell^2}=O(R^2)\).
For observations at distance \(H_R\to\infty\) from the
collar footprints the **full** centered compact score
\(\widehat{\cal F}_a(v)\) satisfies
\[
   \|\mathbb E[\widehat{\cal F}_a(v)\mid O]\|_2
               \le C_v R^2\max_B\sqrt{\tau_B(H_R)} =o(R^2).
\]
There are only finitely many local functions \(B\) in the maximum.
If the observation region approaches some of the footprints,
split on each layer into far and close anchors. Apply (1) to
the far part and its raw-area bound (use \(K_B\) alone) to
the close part. If the total squared close weight over
the \(O(R)\) layers is \(o(R^3)\), their sum of norms is
also \(o(R^2)\) by Cauchy–Schwarz. Hence a subvolume
exception does not affect this conclusion.

This proves invisibility of the compact representative divided by
\(R^2\) to all bounded-\(L^2\) sufficiently buffered exterior
tests. It does not show that the unscaled compact score, whose
signed mixed response is needed for the Ward identity, has bounded
variance or the correct limit. The bound for growing sheets uses a
triangle inequality, so pays no intersheet cancellation.
The compact observation-set argument and bond decoration are from
a follow-up calculation; the diagonal trace-free decomposition and
growing layer estimate are included here.
