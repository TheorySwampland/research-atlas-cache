# The common-deletion path can force large inverse-transport error

Endpoint localization of the inverse-covariance residual does not extend uniformly through the common-deletion path. For the exact periodic double cap, any positive separated mixed response of constant size forces an order-one relative raw residual for a time of order \(\min(1,R/\chi_R)\). When an exterior port plane receives a fixed fraction of the original magnetic image, the absolute port budget of either branch is bounded below in Ward units. The second conclusion uses an explicit additional surface-mass condition; the first does not.

## Raw residual on a whole time interval

Use the [periodic double cap](closed-collar-periodic-pin-cancellation.md) with linear size comparable to \(R\), positive original covariance \(G_0\), periodic row sum \(\chi_R\), and \(A_R^2=R^3\chi_R\). Let \(f,g\) denote lattice coefficient vectors of fixed nonnegative smooth magnetic windows on opposite sides, divided by \(A_R\), with fixed buffers. Suppose \(f^{\mathsf T}G_0g\ge b>0\) along the scales considered. On either branch \(G_t\), set \(r_f=K_tG_0f-f\), so \(G_t r_f=(G_0-G_t)f\).

At \(t=0\) the two slabs are independent. On the whole branch the zero-field ferromagnetic switching or Lebowitz bound and GKS give \(0\le G'_t\le G_t D G_t\) entrywise, where \(D\) is the symmetric matrix of inserted couplings. Also \(G_t\le G_{\rm end}\) entrywise, and \(G_{\rm end}\) is an exact permutation of \(G_0\). In particular every row sum of \(G_t\) is at most \(\chi_R\). Put \(M_R=\chi_R/A_R\). Each magnetic image on the right side of the derivative bound has sup norm at most \(C M_R\), and \(D\) has total mass \(O(R^2)\). Thus
\[
 0\le g^{\mathsf T}G_t f\le C tR^2 M_R^2=Ct\chi_R/R .
\]
For \(0\le t\le\tau_1=\min(1,cR/\chi_R)\), with \(c\) small in terms of \(b\) and the windows, \(g^{\mathsf T}G_t r_f\ge b/2\). Since \(\|G_t g\|_\infty\le C M_R\), this forces
\[
 \|r_f\|_1\ge c_b/M_R\asymp R^3/A_R.
\]
The identical lower bound holds for \(r_g\). It applies to the signed residual itself, before replacing its coefficients by their absolute values in the port test. In a regime with \(\chi_R/R^2\to0\), it is parametrically larger than the [endpoint bound](closed-collar-endpoint-jump-transport.md) when that endpoint estimate is available.

## Lower bound on the absolute port test

Let \(P\) be the port planes and \(P_{\mathrm{out}}\) one exterior port plane. Assume also that the undeformed image has positive average there:
\[
 |P_{\mathrm{out}}|^{-1}\sum_{z\in P_{\mathrm{out}}}(G_0 f)_z\ge b' M_R.
\]
Write \(H_R=\max_{z\in P}\sum_{x\in P}G_0(z,x)\). Both endpoint permutations preserve each individual port plane as a set, so this same \(H_R\) bounds the port row sums on both branches. The pointwise derivative bound at \(z\in P_{\mathrm{out}}\) gives
\[
 0\le (G'_t f)_z\le C M_R H_R.
\]
Indeed the first matrix \(G_t\) is summed only over \(P\), and \(DG_tf\) is bounded by \(C M_R\) and vanishes off \(P\). Now \((G_{t=0}f)_z=0\) on the exterior plane. Therefore for \(0\le t\le\tau_2=\min(1,c'/H_R)\), at least \(b'M_R/2\) remains in the averaged exterior image difference. With \(e_f=G_t|r_f|\) one has \(e_f\ge |(G_0-G_t)f|\) pointwise and hence \(\sum_{z\in P}e_f(z)\ge cR^2 M_R\) on this interval. Consequently a single linear term in the [sufficient absolute budget](closed-collar-monotone-precision-path.md) obeys
\[
 R M_R\int_0^1\sum_{z\in P}e_f(z)\,dt
 \ \ge\ c\,\chi_R\,\min(1,c'/H_R).
\]
The scaling before time integration is \(R^3 M_R^2=\chi_R\), not \(\chi_R/R\); the latter is the bound on the derivative of the normalized two-*window* response, with no Ward factor. Since \(H_R\le\chi_R\) and \(\chi_R\ge1\), the displayed bound is already bounded away from zero under just the positive averaged port-response hypothesis. If \(H_R\le C\chi_R/R\) and \(\chi_R/R\) is bounded below, the absolute budget is at least order \(R\).

For one concrete sufficient covariance condition for both positive-response hypotheses, suppose on the cubic torus \(G_0(0,x)\ge c R^{-3+p}\) at the distances between the two windows and from the exterior port plane to the interior window, while \(\chi_R\le C R^p\). Nonnegative nonzero smooth windows have sums comparable to \(R^3/A_R\), which gives both hypotheses directly. A matching pointwise upper envelope \(C(1+\operatorname{dist}(0,x))^{-3+p}\) with \(p>1\) gives \(H_R\lesssim R^{p-1}\); the diagonal on the port plane is included. These covariance hypotheses are sufficient, not estimates established here for the original critical model.

The raw lower bound concerns the exact periodic deletion geometry, and the port lower bound identifies a failure of the **positive sufficient estimate**, not a lower bound on the signed connected response. The plus and minus paths lose the same whole-slab transmission at \(t=0\). Any useful transport estimate must cancel that common loss, or avoid a path that cuts the transmission in the first place. The argument does not assert that the cubical common graph disconnects the two probes.
