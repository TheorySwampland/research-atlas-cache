# A derivative gain for the split Ward response from half-space conditioning

The [right-angle obstruction](native-ward-split-orbit.md) shows that no further local divergence removes the quartic split term coefficient by coefficient. The original ferromagnetic measure nevertheless gives that term a spatial derivative gain. The gain comes from conditioning, applies to each oriented plane monomial before cancellation between stencils, and does not use any exponent or limiting law.

## Reflected triple

Use the plane \(H=\{z_1=x_1\}\), and put \(p=x+e_1\), \(p'=x-e_1\). Write \(\eta\) for the spins in \(H\). In a reflection-symmetric finite free box, the two half-spaces are conditionally independent given \(\eta\) and have reflected copies of the same conditional law. For \(y_1>x_1\) and any bounded plane observable \(P\),
\[
 \langle (\sigma_{p'}-\sigma_p) P(\eta)\sigma_y\rangle
   =-\mathbb E\!\left[P(\eta)\,C_\eta(p,y)\right],
 \qquad C_\eta(p,y)=\operatorname{Cov}(\sigma_p,\sigma_y\mid\eta).
\]
Conditional means cancel identically, even with the factor \(P\). Ferromagnetic association gives \(C_\eta(p,y)\ge0\) in each conditional law, including arbitrary mixed plane spins. Taking \(P=1\) thus yields the original-law pointwise bound
\[
 |\langle d_x P(\eta)\sigma_y\rangle|
 \le \|P\|_\infty
       \left[\langle\sigma_p\sigma_y\rangle
             -\langle\sigma_{p'}\sigma_y\rangle\right].
 \tag{1}
\]
The right side is nonnegative. Reflection gives the opposite half-space bound, and the left side is zero on the plane. Each bound passes from finite free boxes to the infinite free state; no assumption about infinite-volume conditional independence is needed.

For the reflected right-angle triples, cumulant Wick ordering gives \(P=\sigma_x\sigma_{x+e_2}-\langle\sigma_x\sigma_{x+e_2}\rangle\) exactly. In the finite box, the normalized reflected-triple difference for a nonnegative probe in the positive half-space is
\[
 -\frac{\langle d_x P X_a(g)\rangle}
        {\langle(\sigma_p-\sigma_{p'})X_a(g)\rangle}
 =
 2\left(\mathbb P_{C_g}[\eta_x=\eta_{x+e_2}]
       -\mathbb P[\eta_x=\eta_{x+e_2}]\right),
\]
where the tilt is the nonnegative conditional covariance \(C_g=\operatorname{Cov}(\sigma_p,X_a(g)\mid\eta)\), provided its expectation is positive. Thus the signed comparison is about how the half-space connected response biases a particular plane bond, not about the unweighted sign of the local bond.

## Ward-scale gain for the two-probe split sector

Fix a smooth \(h\) supported in a slab and smooth compact \(f,g\) whose first-coordinate projections each have a fixed positive distance from that slab. They may be on opposite sides. Put \(u_R=\sqrt{\chi_R/R^3}\) and \(a=R^{-1}\) as in [the flux correction](native-ward-multipole.md). For either probe on one side, dominate its absolute weight by a nonnegative smooth weight \(w\) strictly on that side. Applying (1) and shifting the two lattice points onto \(w\) gives
\[
 \big|\langle d_x P X_a(f)\rangle\big|
 \le C\|P\|_\infty a u_R
 \qquad (ax\in\operatorname{supp} h).
\]
Indeed the two shifted weights differ by at most \(C a\) and the sum of the original two-point function over their support is at most \(C\chi_R\). A probe with components on both sides can be split using the fixed buffer.

Every non-divergence stencil in the quartic and sextic defect has just one longitudinal difference \(d_x\), with all other slots on \(H\). In the split two-probe expansion the cumulant group containing \(d_x\) is tested against exactly one external probe. By symmetry all contractions of \(d_x\) with plane slots vanish, so that group's cumulant is the expectation of \(d_x\) times the cumulant-Wick polynomial of its plane slots times the external probe. These finitely many plane polynomials have uniformly bounded sup norm. The other group is \(O(u_R)\) by the pairing bound. This includes degree six split into \(3+3\): one three-local group still contains \(d_x\). For the earlier local flux correction, a simultaneous translation of a whole stencil directly moves the difference onto the two smooth probes and gives the same \(O(a u_R^2)\) bound on its split product.

Consequently the full split sector for these two probes is bounded after \(h/(2a)\) smearing by
\[
 C R^4 a u_R^2 = C\chi_R .
\]
The bound without using the reflected conditional cancellation is \(C R\chi_R\). This is a full factor \(R\) on the actual original-law split contribution, but still far above the \(o(1)\) target. The conditional formula singles out a well-defined weighted plane-bond comparison for pursuing the sign; summing the bounds separately does not control it. Fully connected terms with two external sources in the same cumulant block remain untreated.
