# A reflection derivative bound for the fully connected Ward terms

The [split estimate](native-ward-split-reflection.md) gives a derivative gain when the longitudinal difference is in a cumulant with a single magnetic probe. The same gain up to a logarithm holds for any fixed number of probes, including two probes in the same cumulant. The proof couples the conditional half-space laws with the first spin pinned to \(+\) and \(-\); it uses their actual local-field weights and no uniform gap.

Let \(d_x=\sigma_{x-e_1}-\sigma_{x+e_1}\), \(H=\{z_1=x_1\}\), and \(P\) be any uniformly bounded function of the spins in \(H\). Fix a macroscopic compact set of anchors \(ax\) in a slab, and smooth compact probes \(F_j=X_a(f_j)\), each separated from that slab in the first coordinate by a fixed positive buffer. Use \(a=1/R\) and \(u_R=\sqrt{\chi_R/R^3}\). In the original infinite free state, for any fixed \(n\ge1\),
\[
 \left|\left\langle d_x P\prod_{j=1}^n F_j\right\rangle\right|
 \le C_n\|P\|_\infty\, a u_R\,(1+\log R)^{(n-1)/2}.
 \tag{1}
\]
Probes on both sides can be split with smooth cutoffs into finitely many choices. It suffices to take nonnegative weights for each by decomposition with smooth envelopes.

## Conditional proof

First work in a sufficiently large reflection-symmetric finite free box centered at \(x\), condition on the plane \(\eta\), and put \(p=x+e_1,\,p'=x-e_1\). Write \(W_+,W_-\) for the products of the probes in the two half-spaces, an empty product being \(1\). The two half-spaces are conditionally independent and \(\sigma_p,\sigma_{p'}\) have equal conditional means. Hence
\[
 \mathbb E[(\sigma_p-\sigma_{p'})W_+W_-\mid\eta]
  =\operatorname{Cov}(\sigma_p,W_+\mid\eta)\,\mathbb E[W_-\mid\eta]
   -\mathbb E[W_+\mid\eta]\,\operatorname{Cov}(\sigma_{p'},W_-\mid\eta).
\]
For the first term take a conditional monotone coupling of the positive half with \(\sigma_p=+1\) and \(\sigma_p=-1\). It exists by ferromagnetic monotonicity even with mixed plane spins. Sample the negative half independently given \(\eta\), using the same sample in both coupled worlds. If \(q=\mathbb P(\sigma_p=+1\mid\eta)\), the covariance with \(W_+\) is \(2q(1-q)\) times the conditional expected product difference in this coupling. Compare the second term with the reflected coupling.

All coupled marginal probes obey a common sub-Gaussian tail after averaging over the original plane law. The unpinned law does so by fixed-scale Gaussian moment domination (the pair bound for all even moments with a uniform two-point quadratic form). Averaging one of the pinned marginals against the unchanged plane law changes expectations of nonnegative tests by at most \(c^{-1}\), because \(c\le q\le1-c\) by the finite energy of one spin, uniformly in \(\eta\) and box size. This also bounds the same marginal in the coupling. For \(M=K\sqrt{1+\log R}\), the event that any probe value in either coupled world exceeds \(M\) in absolute value contributes \(O(R^{-N})\) to the untruncated product estimate for any specified \(N\), by Hölder, the common tail, and fixed-order moments. Choose \(K\) for that \(N\).

On the complementary event the telescoping product difference is bounded by \(M^{n-1}\sum_{j\in+}(F_j^{+}-F_j^{-})\). The summands are nonnegative by the coupling. With their actual weights \(2q(1-q)\), their mean over the plane is exactly \(\mathbb E\,\operatorname{Cov}(\sigma_p,F_j\mid\eta)\). This is the unconditioned reflected two-point dipole with \(F_j\), by the same half-space identity with one probe. After taking the box limit, the dipole is at most \(C a u_R\) by shifting the two lattice positions onto the smooth weight, as in the split estimate. All other constants and tail estimates were independent of the box, so the box limit proves (1). The construction requires neither conditional mixing at infinity nor an infinite-half-space Gibbs uniqueness assertion.

## Fully connected consequence and remaining scale loss

For one local cumulant block consisting of \(d_x\), finitely many spins in \(H\), and both buffered probes, expand the cumulant into products of moments. Its block containing \(d_x\) vanishes if it contains no magnetic probe, by reflection. With one or two magnetic probes (1) bounds it by \(C a u_R\sqrt{1+\log R}\); all other factors are bounded. Hence the originally oriented quartic and sextic **fully connected** parts each have this bound pointwise. This estimate is for the actual connected cumulants, not just raw moments with two independent external legs.

At Ward normalization the bound is \(C R^3 u_R\sqrt{1+\log R}\), not \(o(1)\). In the split sector the additional factor \(u_R\) from the other group gives the earlier stronger bound \(C\chi_R\) without a logarithm. The fully connected argument pays for the displacement in one magnetic leg, but uses a moment bound in the other; the missing cancellation is in the conditional coupling's product difference with the signed plane weights. The result does not claim control of the full improved flux or of contact/tightness limits.
