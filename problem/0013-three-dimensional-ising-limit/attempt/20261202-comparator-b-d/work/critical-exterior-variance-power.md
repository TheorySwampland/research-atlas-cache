# A power bound on exterior variance of the critical strain

The [compact exterior variance estimate](compact-exterior-variance-loss.md)
used the plus magnetization as a uniform bound on the amplitude of
each conditional prediction. There is a different bound on the
*mean square* of those predictions. Reveal a finite shield and use
one reflected two-point gradient on each martingale step. This gives
a power of the buffer without a critical one-arm exponent.

## Two original magnetic difference estimates

Use \(q(r)=G(\lfloor r\rfloor e_1)\), with the argument bounded below
by one for estimates. The original coordinate and face-diagonal
reflection transfer estimates imply, for each fixed axis direction
\(e\), and \(|z|\) large,
\[
 |(\tau_e-1)G(z)|\le C\frac{q(c|z|)}{|z|},\qquad
 |D_eG(z)|\le C\frac{q(c|z|)}{|z|^2},
 \quad D_e=\tau_e+\tau_{-e}-2.                               \tag{1}
\]
Here and below fixed microscopic offsets can change \(c,C\).
To verify the reductions, first use the allowed reflection directions
\(v\) (an axis or a face diagonal) with
\(|v\cdot z|\gtrsim |z|\). The separated reflection moment measure
bounds its first and second differences by
\(C q(c|z|)|z|^{-1}\) and \(C q(c|z|)|z|^{-2}\): keep a fixed
fraction of the transfer steps on both magnetic legs, and use
\(\sup_{0\le r\le1}r^l(1-r)^j\le C_jl^{-j}\) on the remaining
steps. MMS bounds the two reflected diagonal legs by \(q(c|z|)\).
The argument and the second-order algebra below are the
[original covariance difference estimate](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21/research/critical-3d-ising-lorentzian/work/rotation-spectral-reserve.md).
If the projection on \(e\) is not large, take a different axis
\(w\) with large projection. Then both \(w+e,w-e\) have large
projection by choosing the threshold for \(e\) small enough.
Use \(\tau_e-1=\tau_{-w}[(\tau_{w+e}-1)-(\tau_w-1)]\) for the
first bound. For the second use
\(2D_e=D_{w+e}+D_{w-e}-2D_w-D_wD_e\); the last term is bounded
by the good \(D_w\) estimate at three shifted arguments.

For a sheet reflection and a fixed microscopic footprint let
\(M_{u,v}(z)=G(z+v-u)-G(z+\theta v-u)\) on the anchor plane,
for offsets in the same half. The averaged conditional covariance
representation gives \(M_{u,v}\ge0\). For either orientation in
the compact score one has
\[
                  M_{u,v}(z)\le C\frac{q(c|z|)}{|z|^2}.      \tag{2}
\]
For a coordinate plane, the tangential argument is unchanged and
the two normal arguments are bounded. The latter can be compared
by telescoping second differences in (1), using reflection
evenness around the zero normal argument. This also applies to
coordinate bond midplanes, since the arguments of \(G\) themselves
are ordinary lattice displacements. For the diagonal plane it
suffices by the magnetic reflection-difference representation to
control diagonal-sheet translated covariances of
\(d_{u,x}=\sigma_{x+u}-\sigma_{x+\theta u}\). Write the tangent
separation \(z=(j,j,k)\), after rotating axes. If \(|j|\)
is a fixed fraction of \(|z|\), use the large projection of
the face diagonal \(e_1+e_2\) and the identity
\(D_{e_1-e_2}+D_{e_1+e_2}=2D_{e_1}+2D_{e_2}+D_{e_1}D_{e_2}\).
The mixed term here is bounded by the \(D_{e_1}\) estimate at
three shifted arguments. This bounds the normal diagonal second
difference; telescoping via reflection evenness on the normal
line (about an integer or a half-integer site in that line)
gives (2). If \(|j|\) is small, transfer along \(e_3\); both
\(d_{u,x}\) arguments have identical \(e_3\) depth. Each
\(d_{u,x}\) is a fixed sum of tangential single-axis differences.
After approximately half of the \(e_3\) transfer steps, the
squared norm of each such difference is
\(2(G(t e_3)-G(t e_3+e_i))\) at \(t\asymp |z|\), which is
bounded by (1) and evenness. Cauchy–Schwarz in transfer, the
remaining contraction, and tangential shifts then give (2).
Only finitely many offsets are needed. Infrared and MMS in
particular give \(q(r)\le C/r\).

## Mean-square prediction through a finite shield

Work in a symmetric finite free box with the middle-plane
variables fixed to \(\eta\) as before, adding midpoint spins
for bond-plane reflections. Consider an active spin \(y\) at
fixed microscopic distance on the positive side, and all
observed positive-side spins at distance at least \(H\) from
it. Denote their set by \(O_+\). With \(\eta\) already fixed,
the positive-half portion \(W\) of the boundary of a cube
of radius \(\lfloor H/4\rfloor\) centered at \(y\) shields
\(y\) from \(O_+\). There are \(O(H^2)\) shield sites.
Fixed-plane spins need not be revealed again. The conditional
mean predicted from \(O_+\) is, by the domain Markov property,
a conditional expectation of the mean predicted from \(W\).
Its conditional variance is therefore no larger.

Reveal \(W\) one spin at a time. If \(z\) is the site of the
next reveal, the conditional second moment of the update to
the predictor of \(\sigma_y\), given its history \(\mathcal H\)
including \(\eta\), is
\[
 \frac{\operatorname{Cov}(\sigma_y,\sigma_z\mid\mathcal H)^2}
      {\operatorname{Var}(\sigma_z\mid\mathcal H)}.           \tag{3}
\]
The denominator is bounded below uniformly by finite energy,
even with midpoint auxiliary fields: condition on all other
spins first to get the lower bound, then use total variance.
The numerator's unsquared covariance \(c_{\mathcal H}\)
is nonnegative by FKG and at most \(G(z-y)\) by
[Ding–Song–Sun's arbitrary-field covariance bound](https://arxiv.org/abs/2107.09243)
on the remaining pair graph, then GKS. Conditional on \(\eta\),
the means of \(\sigma_y,\sigma_z\) predicted by the previous
reveals are increasing functions of their spins. Those spins
are associated. Total covariance therefore gives
\(\mathbb E[c_{\mathcal H}\mid\eta]\le
 \operatorname{Cov}(\sigma_y,\sigma_z\mid\eta)\).
After averaging the plane, the right side is the difference
\(G(z-y)-G(z-\theta y)\) in the original model, by the two
reflected conditional halves. At these remote shield sites,
both \(z-y\) and \(z-\theta y\) are at distance \(\asymp H\)
and differ only by a fixed microscopic vector. The first
bound of (1) therefore bounds their difference by
\(C q(cH)/H\). Consequently summing the orthogonal updates
in (3) gives
\[
 \mathbb E\,\operatorname{Var}\big(
           \mathbb E[\sigma_y\mid \eta,O_+]\mid\eta\big)
              \le C H q(cH)^2.                             \tag{4}
\]
All identities involving the fixed middle plane are used
first in finite boxes; the original \(G\)-bounds are applied
after exhaustion at fixed shield and fixed observations. In
particular the finite-box reflection differences need not be
monotone in the box. The finite-volume unsquared covariance
bound does use the full infinite graph as a majorant, so it
is uniform in the exhaustion. Observation sets of arbitrary
size can then be obtained by the \(L^2\) martingale limit.

## Quantitative variance of the original exterior score

For each local reflection-odd \(B_x\), the oscillation
envelope of [the compact loss](compact-exterior-variance-loss.md)
bounds the conditional variance of its prediction by that
of its linear envelope. Equation (4) and Cauchy–Schwarz on
the fixed set of spins therefore bound its averaged variance
by \(C H q(cH)^2\). Applying Cauchy–Schwarz once more to a
pair of predicted \(B_x,B_y\), combine this cap with their
reflected kernel bound (2). Because the prediction is centered
conditional on the fixed plane, no extra plane variance is
introduced. For a single weighted sheet the result is
\[
 \left\|\mathbb E\!\left[\sum_x w_xB_x\mid O\right]\right\|_2^2
 \le C\|w\|_{\ell^2}^2
      \sum_{z\ {\rm tangential}}\min\!
          \left\{\frac{q(c(1+|z|))}{(1+|z|)^2},
                                 H q(cH)^2\right\}.          \tag{5}
\]
The geometry of \(O\) may be arbitrary outside the prescribed
distance from all active support. One enlarges it by reflection
for the estimate and contracts back to \(O\), as before.
The lower-side conditional prediction obeys the same bound
and spins in the fixed plane contribute no fluctuations at
that conditioning step.

With a global \(q(r)\le C(1+r)^{-p}\), \(p\ge1\), split the
two-dimensional sum at
\(L=H^{(2p-1)/(p+2)}\). Its short part costs
\(C L^2 H^{1-2p}\); its tail costs \(C L^{-p}\).
Thus the suppression in **norm** is
\(H^{-p(2p-1)/(2(p+2))}\). In particular the unconditional
infrared input \(p=1\) gives \(H^{-1/6}\) times the sheet
weight norm. With \(H\asymp R\), the full centered compact
trace-free representative from the preceding construction,
whose total layer weight norm is \(O(R^2)\), has exterior
norm at most \(C R^{11/6}\). This uses an actual finite
shield and the original zero-field pair kernel and needs
no rate for critical plus magnetization. It is still an
upper bound far above the physical order-one Ward target;
no interlayer cancellations or sign of the surviving
correlation have been shown.
