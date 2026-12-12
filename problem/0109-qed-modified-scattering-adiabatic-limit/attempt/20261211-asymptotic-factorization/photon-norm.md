# A photon cut at fixed total momentum

We prove a norm bound for gluing neutral blocks across an arbitrary positive-energy **photon** cut. It includes a cut with a single photon, single-particle channels in either layer, multiple connected factors and spectator photons. The bound survives the restoration of a narrower total-momentum window. The vertices of the two-layer diagram are the connected numerical kernels of [the neutral estimate](neutral.md). We state the induction hypothesis explicitly. An \(L^2\) norm bound by itself, without localization or a fixed-total bound, is insufficient for the argument.

The [neutral decomposition](photon.md) uses this lemma inductively. The [position proof](position.md#elimination-of-long-massive-cuts) treats the complementary terms with massive particles on the cut. Convergence requires a further cancellation proved in [the variation argument](limit.md).

## Positive norms and scale

Ignore constants in the Lorentz measure, fixed finite sums over polarizations, and the constants depending on the number of vertices. All norms use the positive product measures and Euclidean norms on the finitely many components. The Krein metric is retained in a photon contraction **until** the estimate on that contraction below. Absolute values are permitted on its resulting amplitude. Taking absolute values inside its component sum in an arbitrary basis before the Ward cancellation could discard needed information.

Take \(0<t\le s\le1\). The scale \(s\) is the injection width of the separated factors. The total width finally required can be \(t\). External photon energies are bounded by \(K\ge1\). The estimates permit powers of \(1+K\), the aperture constants and \(1+|\log s|\). For a compact injection test write \(\mathbf1_s(V)\) for \(\mathbf1_{\{|V|\le C s\}}\), allowing fixed enlargements of \(C\) at successive occurrences. The energy of every cut particle is bounded by a constant times \(1+K\) by positivity. The proof is at finite perturbative order.

Let \(\mu=d\mu_0\). For the total momentum \(P\) of \(j\) labelled photons define
\[
 \nu_0=\delta_0^{(4)},\qquad
 \nu_1=\mu,\qquad
 d\nu_j(P)=\mathbf1_{\{P^0>0,\,P^2>0\}}\,d^4P\quad(j\ge2).
\]
Use the one-dimensional Hilbert fiber for \(j=0,1\) before the finite polarization factor. For \(j\ge2\) use
\[
 \mathcal H_j(P)=L^2(d\Phi_j(P)),\qquad
 d\Phi_j(P)=\delta^4\!\left(P-\sum k_i\right)\prod_i d\mu(k_i).
\]
These give the disintegration of the product measure. For \(j\ge2\) the null boundary has zero measure. The fiber mass at future timelike \(P\) is \(c_j(P^2)^{j-2}\). For \(j=2\) compute in the rest frame. For \(j>2\) integrate one photon against the remaining \((j-1)\)-body mass and rescale the rest-frame energy by \(\sqrt{P^2}\). In particular the density on a constrained two-body total stays bounded as it approaches the light cone. Delta notation for fibers will be used only through this disintegration or the coarea estimate below.

Write
\[
 D_j(P;s)=
 \begin{cases}
 s^4&j=0,\\
 s(P^0+s)&j=1,\\
 1&j\ge2.
 \end{cases} \tag{1}
\]
The elementary shell estimate \(\mu\{|k-p|\le Cs\}\lesssim s^3/(|p|+s)\), with the obvious modification for an empty intersection, implies
\[
 \int \mathbf1_s(P-Q)D_j(Q;s)d\nu_j(Q)\lesssim s^4. \tag{2}
\]

## Kernel and induction hypothesis

For a block \(a\to b\), with \(h=a+b\) physical photon ends, let \(M_s\) be a nonnegative majorant for its **reduced** amplitude near prescribed shell momenta. The full kernel here is
\[
 K_s=s^{-4}\mathbf1_s(Q-P) M_s,\qquad
 P=\sum_{\rm in} k_i,\quad Q=\sum_{\rm out} k_i . \tag{3}
\]
In application \(M_s\) bounds the reduced numerical coefficient tested on all independent relative momentum arguments at width \(s\). For example one can use the sum over the finitely many components of the suprema of the absolute pairings over smooth normalized tests supported in a fixed ball, bounded by one in \(C^N\), with \(N\) sufficiently large at this order. All but one vertex center are the momenta of their signed photon legs or zero, and the missing argument is fixed by conservation. The missing argument differs from the corresponding physical one by \(O(s)\). The majorant can allow all these centers to vary by \(O(s)\). Equivalently, increase the compact support of the normalized test by a fixed amount. Whenever the kernel argument changes in any of its legs by \(O(s)\), the old bound is dominated by a majorant of the same type at the new arguments with enlarged support and aperture. We need the induction hypothesis for these enlarged envelopes. A supremum may be taken over a countable dense family on a slightly larger compact set, or bounded using such a family, to keep the kernels measurable.

At lower orders assume for \(a,b\ge2\) the uniform estimate
\[
 \big\|K_s(Q,P)\big\|_{\mathcal H_a(P)\to\mathcal H_b(Q)}
 \ \lesssim\ s^{-4}\mathbf1_s(Q-P). \tag{4}
\]
It is for positive envelopes, with arbitrary fixed enlargements as just specified. The right side here and below may carry the polynomial and logarithmic factors stated above. The compact-test seminorm can be increased at the higher order so that the indicated lower estimates apply. Indeed, a finite joint test bound for a tensor product follows by differentiation in the other variables before applying each lower bound. There are no derivatives of the external wave packets or the crossing photon momenta in this step.

For the other cases with \(a+b\ge2\), even, we will derive
\[
 \big\|K_s(Q,P)\big\|_{\mathcal H_a(P)\to\mathcal H_b(Q)}
 \ \lesssim\ s^{-4}\mathbf1_s(Q-P)
       \sqrt{D_a(P;s)D_b(Q;s)} . \tag{5}
\]
In particular (4) and (5) have one common form. A kernel satisfying (5) globally has bounded ordinary \(L^2\) norm up to the allowed losses, by weighted Schur with weights \(\sqrt{D_j}\) and (2).

Consider two time-ordered layers. Each factor has a nonempty set of cross photons, with total number \(r\ge1\). An early factor takes exterior inputs and produces exterior outputs and some cross photons. A late factor takes cross photons and possibly exterior inputs, and produces exterior outputs. All crossing momenta are future in this orientation. Include unaltered propagation of the exterior spectators of each layer. Assume that the union gives a connected term. No massive cut line is allowed in this lemma. The overall numbers of inputs and outputs are \(m,n\), with \(m+n\ge4\). Odd port counts vanish.

In the width-\(s\) reduced numerical coefficient, the remaining component deltas in a cut cost \(s^{-4(c-1)}\) for \(c\) connected factors. Each factor's conservation discrepancy must be \(O(s)\). This follows by using one total per component except one and independent lower relative momenta, as in [the cut representation](neutral.md#causal-representation-of-the-connected-kernel). Inserting the common \(s^{-4}\) of (3) makes the volume factor precisely \(\prod_{i=1}^c s^{-4}\). Thus the cut, including this one common factor, is bounded by a composition of kernels (3), except that the contraction estimate in the next section has to be carried out first. The cuts for a relative-position shell away from coincidence can also be obtained directly by a smooth finite partition on the unit sphere of relative positions and causal factorization into two time-ordered products. Connectedness follows by resolving each side into cumulants and retaining only the connected Wick graphs. All partitions and normalized test derivatives can be absorbed into the indicated finite seminorms.

The claim for the resulting nonnegative kernel \(\mathcal K_s\) is
\[
 \boxed{\quad
 \left\|(s/t)^4\mathbf1_t(Q-P)\mathcal K_s(Q,P)\right\|
 \ \lesssim\ t^{-4}\mathbf1_t(Q-P)
               \sqrt{D_m(P;t)D_n(Q;t)} .
 \quad} \tag{6}
\]
For \(m,n\ge2\) it is enough to prove (4) at width \(s\), since in this case both \(D\)'s equal one. We use (4) recursively only on strictly lower factors. No estimate on a charged factor has been inserted.

## Singleton and soft transition

Suppose one side of a block consists of a single photon \(p\), and the other of \(l\) photons. Put \(E=p^0+s\), \(h=l+1\). Every energy is \(O(E)\). When \(p^0\gg s\), positivity and the total window imply \(k^-\lesssim s\) on every other leg, with the axis of \(p\). Thus the bound (2) in [the neutral proof](neutral.md#main-estimate), with \(R\asymp E\), bounds the reduced coefficient by
\[
 H_h(E,s)=E^{\,2+h/2}s^{\,2-h/2}. \tag{7}
\]
If \(p^0\lesssim s\), isotropic (7) of that proof gives at least the same bound. For \(E>1\) we permit polynomial growth as stated. In the basis of \(p\), on any chosen vector index, the maximal null component costs at most \(H_h\), a transverse one \(H_h\sqrt{s/E}\), and the opposite null component \(H_h s/E\), by undoing the boost with the other indices estimated at worst. The maximal direction for an upper index is the null direction of \(p\). For a lower index use the lowered vectors. If \(w\) is one of the photons on either side of this block, put
\[
 g_s(w)=\sqrt{s/(w^0+s)}.
\]
The direction of \(w\) differs from that of \(p\) by \(O(g_s(w))\) when \(w^0\gg s\), since \(w^-\lesssim s\). The same three bounds in the null basis of \(w\) are therefore
\[
 H_h,\quad H_h g_s(w),\quad H_h g_s(w)^2. \tag{8}
\]
Indeed the overlap of the two null directions under the metric is of order the angle squared, and their transverse overlaps are of first order. For \(w^0\lesssim s\) the worst bound suffices.

If an edge \(w\) of the singleton transition meets an arbitrary neutral block, the leading direction in (8) contracts with a component bounded by \(C g_s(w)^2\) times the other block's scalar envelope. To see this for \(w^0\gg s\), write the other block's full current momentum as \(\pm w+sZ\). Its Ward identity gives
\[
 \frac{w^\mu}{w^0}T_{\mu\ldots}
   = \mp\frac{s}{w^0} Z^\mu T_{\mu\ldots}.
\]
Here \(Z\) is uniformly bounded with all required derivatives on the normalized test support, also for a dependent slot. It can be passed to the test. This identity is imposed on the lower full kernel **before** localization in the relative injection test, so a Ward identity for a separately truncated graph is unnecessary. The remaining two components from (8) cost at most \(C g_s(w)\) in total. Consequently this edge gains one \(g_s(w)\) on the singleton end. If both ends are singleton transitions, (8) on both sides gives \(g_s(w)^2\) without using Ward, by the metric pairing of opposite null components and of transverse components. Allocate one \(g_s(w)\) to each end. This argument is valid even when the numerical pairing began with a joint test across several factors, since one can use the tensor-product seminorm estimate after the indicated linear combination. In the estimates we will select at most one such cross edge.

For \(l\ge3\) the fiber on the many-particle side has mass \(O((Es)^{l-2})\), because its total differs from \(p\) by \(O(s)\). The scalar bound (7) times the square root of this mass is
\[
 H_{l+1}(E,s)(Es)^{(l-2)/2}
    = E^{l+1}\sqrt{sE}. \tag{9}
\]
This proves (5) since \(\sqrt{D_1}=\sqrt{sE}\). For \(l=1\), \(H_2=E^3s\), so division by the two square-root weights in (5) leaves \(O(E^2)\). In all cases if the positive block bound carries the extra \(g_s(w)\) in (8), one gains a factor \(\sqrt s\) in (5), up to logs and polynomial growth in \(1+K\). If \(w\) is the singleton this follows directly. If \(w\) is one of the \(l\ge3\) photons it follows from the uniform estimate
\[
 \int g_s(w)^2\,d\Phi_l(Z)
 \ \lesssim_l\ \frac{s}{s+Z^0}\big(1+\log(1+Z^0/s)\big)
             \int d\Phi_l(Z). \tag{10}
\]
For its proof use the rest frame of \(Z\), put \(z=2Z\cdot w/Z^2\) and integrate the remaining \(l-1\) photons. The resulting probability measure in this rest frame is proportional to \(z(1-z)^{l-3}\,dz\,d\omega\), \(0<z<1\). The lab energy is \((Z^0/2)z(1+v\cos\theta)\) with \(0\le v<1\). For \(v\le1/2\) the angular average is \(O(s/(s+Z^0 z))\). For \(v>1/2\) the elementary angular integral adds at most \(C(1+\log(1+Z^0/s))\) to that bound as a multiplicative factor. The weight \(z\) makes the \(z\)-integral uniform. This includes the endpoint at vanishing longitudinal fraction. Since \(s+Z^0\asymp E\), the factor \(E^{l+1}\) in (9) absorbs the inverse square root of \(E\). This uses the energy of this particular transition on both sides of (9). A larger parent energy cannot be used in the denominator of the angular average for a low-energy child.

If one side is empty, the other has even size \(l\ge2\) and total energy \(O(s)\). Use isotropic degree \(d_l\) from [the neutral proof](neutral.md#isotropic-induction). The reduced fiber norm is \(O_{\log}(s^{d_l+l-2})\), at most \(O_{\log}(s^4)\). The weight in (5) is \(s^2\), so a gain of \(\sqrt s\) is available without a Ward estimate. An incident \(w\) has \(w^0\lesssim s\), hence \(g_s(w)\) is bounded below. This also covers a soft end of a selected edge opposite a singleton.

## A tensor-product estimate

First treat totals with future energies bounded by \(C(1+K)\). Suppose
\[
 P^2,\ Q^2\ \ge c\sigma,\qquad
 \sigma\ge C_0 E_*s,\qquad
 E_*=\max(P^0,Q^0,s),\quad C_0>0\ \text{sufficiently large}.
 \tag{11}
\]
All supporting total discrepancies are \(O(s)\). In an application \(P^2,Q^2\) will be comparable and \(C_0\) will be chosen larger than the fixed total-window constants.

Consider one layer of \(N\) independent transitions \(a_i\to b_i\), each obeying (5) with a possible additional multiplier \(c_i\) on the right. Each of its two sides may include single-particle spectators represented for now by kernels of the form (3), (5). Write
\[
 \delta_a=\mathbf1_{\{\text{every }a_i\le1\}},\qquad
 \delta_b=\mathbf1_{\{\text{every }b_i\le1\}}.
\]
The total counts on the two sides are at least two. The layer's tensor product satisfies
\[
 \left\|\bigotimes_i K_{s,i}(Q,P)\right\|
 \ \lesssim\
  s^{-4}\mathbf1_s(Q-P)
  (1+E_*/\sqrt{\sigma})^{(\delta_a+\delta_b)/2}\prod_i c_i .
 \tag{12}
\]
The tensor-product notation means that the full product has been disintegrated at its two global totals, with the individual block totals still integrated.

Here is a proof. At fixed \(P\) the input is itself a direct integral over the block totals \(P_i\), with measure
\[
 \delta^4(P-\textstyle\sum_i P_i)\prod_i d\nu_{a_i}(P_i)
\]
and internal fiber \(\bigotimes_i\mathcal H_{a_i}(P_i)\). There is a corresponding output decomposition. These assertions follow by disintegrating the unrestricted product of the labelled photon measures in the two orders. For the internal fibers take the product of the operator norms in (5). This reduces the estimate to the Schur test on the individual totals with weights \(\prod_i\sqrt{D_{a_i}(P_i;s)}\) and \(\prod_i\sqrt{D_{b_i}(Q_i;s)}\). For example the required output integral at fixed input totals is
\[
 \int\delta^4(Q-\textstyle\sum_i Q_i)
     \prod_i \mathbf1_s(Q_i-P_i)D_{b_i}(Q_i;s)\,d\nu_{b_i}(Q_i)
 \ \lesssim\ s^{4(N-1)}(1+E_*/\sqrt{\sigma})^{\delta_b}. \tag{13}
\]
If one \(b_i\ge2\), eliminate that \(Q_i\), whose weight is one, then apply (2) to all the others. If all \(b_i\le1\), at least two are singles. Since \(Q^2\ge c\sigma\), one pair on the support has \(Q_i\cdot Q_j\ge c'\sigma\). Sum over the finitely many choices. For this pair both energies are bounded below by \(c''\sigma/E_*\gtrsim s\). Eliminate the three spatial constraints, calling the total left for the pair \(Z\). With \(x=\vec Q_i\) the last constraint is
\[
 |x|+|\vec Z-x|=Z^0,\qquad
 |\nabla_x(|x|+|\vec Z-x|)|=|\omega_i-\omega_j|
      \gtrsim\sqrt{\sigma}/E_* .
\]
Use one coordinate derivative with this lower bound up to a fixed factor. For fixed values of the two other coordinates there are at most two roots with a nonzero such derivative by convexity. The projected area of the ball for \(x\) is \(O(s^2)\). Each factor \(D_1d\mu\) has spatial density \(O(s)\) for these two momenta. Their constrained integral therefore costs at most \(C s^4 E_*/\sqrt{\sigma}\). Apply (2) to the rest. This proves (13), including the cases with zero-particle groups. The input estimate is identical. Taking the geometric mean of the two Schur bounds gives (12).

The largest cost of a single layer in (12), when both its sides have only single or empty groups, is \(O((1+K)^{1/2}s^{-1/2})\). A single gain \(\sqrt s\) in that layer suffices. This is the reason to keep the metric contraction until (8) has been used.

## Spectator and common intermediate space

At this point replace each exact spectator transmission through one layer by the positive smearing kernel
\[
 I_s(k',k)=C_1 (k^0+s)s^{-3}\mathbf1_{\{|k'-k|\le c_1s\}},
 \tag{14}
\]
with \(c_1>0\) fixed. Its integral in \(k'\) is bounded above and below by positive constants, and likewise in \(k\). This follows directly by integrating a three-ball of radius comparable to \(s\) on the graph \(k^0=|\vec k|\). Choose \(C_1\) large enough for a lower bound of one. The weights \(k^0+s\) and \(k'^0+s\) are comparable on the ball. Thus (14) satisfies (5) for \(1\to1\).

To justify the replacement as an upper bound, every exterior leg passing unchanged through the first layer is active in the second, and conversely. There are no entirely free legs in the stated connected kernel. For a fixed physical exterior momentum, change the argument of the active factor to the nearby intermediate momentum and use its enlarged envelope. The preceding bound at the original argument is then dominated uniformly for every momentum in the ball in (14). Integrate the positive kernel over that ball. A spectator of the other layer is treated in the opposite direction. Do this separately for every spectator. This operation changes no exterior argument of either \(L^2\) test function and uses no wave-packet regularity. The selected crossing photon is never changed. For singleton scalar bounds (7), enlargement is harmless since the energies plus \(s\) remain comparable, and \(g_s\) on the selected cross photon remains unchanged. The argument is pointwise in physical momenta before disintegration.

## Composition away from null total momentum

Assume \(m,n\ge2\) and \(P^2\) is much larger than \(E_*s\), in the sense of (11) with a sufficiently large constant. The final total \(Q\) is within \(O(s)\) of \(P\). After (14), the same holds for the intermediate total \(S\). Hence their invariant squares are comparable, since \(|P^2-S^2|\lesssim E_*s\). Take \(\sigma=P^2\). If the intermediate state consists of only one photon, its total square is zero, impossible here. Otherwise the intermediate disintegration uses \(d^4S\).

For each layer with \(\delta_a+\delta_b>0\) in its own version of (12), **every active transition** of that layer has a zero- or one-particle side. Select any photon across the cut. Its endpoint in each such layer belongs to a soft or singleton transition, since there is a crossing photon on every active component. If precisely one layer needs the gain, use (8) and Ward at the opposite endpoint before taking the positive envelopes, or the direct soft estimate. If both layers need it, use (8) at both ends, allocating one \(g_s\) to each, or use the soft estimates when an end is soft. If neither needs it, use the ordinary component bounds. The multiplicative estimates (9)–(10) provide \(c_i=\sqrt s\) up to the allowed losses on one factor in every layer needing that gain. Thus each complete layer restricted to its total fibers has norm \(\lesssim s^{-4}\mathbf1_s\) by (12). For the second layer enlarge the constants in the same way as for the first.

There is a single intermediate total integration. Its volume on the two windows is \(O(s^4)\), and the composition of the two fiber operators is bounded by their norm product. This proves (4) for the assembled cut, including the spectator factors. Inserting \((s/t)^4\mathbf1_t\) gives (6). This proof needs just one crossing photon. It handles both \(r=1\) and \(r\ge2\), including the transitions \(1\to3\) and \(3\to1\) on opposite sides. In particular it never takes the product of two independent singleton delta constraints on fixed spectator fibers. Without the smearing step (14) that product would require a separate restriction argument.

## Near-null total and the parent singleton boundary

Put \(E_*=P^0+Q^0+s\) in the comparable estimates here. If \(P^2\lesssim E_*s\) and the two totals differ by \(O(s)\), then \(Q^2\lesssim E_*s\). Choose the axis of the spatial part of \(P\) if \(P^0\gg s\). Positivity and
\[
 P^0-|\vec P|=P^2/(P^0+|\vec P|)
\]
put every physical photon in the common tube \(k^-\lesssim s\). If \(P^0\lesssim s\), every energy is \(O(s)\) and any axis works. At these centers, use bound (2) or its cut version (10) in [the neutral proof](neutral.md#moving-center-cut-and-split). Thus for the complete block or its unmodified causal cut the **reduced** bound is \(H_{m+n}(E_*,s)\). The same applies to a normalized relative-position annulus test by the Schwartz-test extension explained below. This step uses the full contraction tensor and does not require the fiber induction. One can terminate the recursion here.

If \(m,n\ge2\), the product of the square roots of the two fiber masses is at most \(C(E_*s)^{(m+n-4)/2}\). It cancels the negative power of \(s\) in (7), leaving \(C E_*^{m+n}\). This proves (6) at near-null totals for these counts. The restriction of a particular positive envelope to (6) concerns the one chosen by this estimate in the near-null case. For example, one may sum the absolute values of the terms after metric contraction and application of the boosted bounds on the components of each complete lower kernel. One need not use the larger majorant obtained by first taking absolute values in a fixed lab basis.

If \(m=1\) and \(n\ge3\), use the narrower total window now. With \(E_t=P^0+Q^0+t\), the output invariant mass squared is \(O(E_t t)\), and the square root of its fiber mass is at most \(C(E_t t)^{(n-2)/2}\). If \(E_t\gtrsim s\), then \(E_*\asymp E_t\) and \(H_{n+1}(E_*,s)\lesssim H_{n+1}(E_t,t)\) since \(n+1\ge4\). Equation (9) at scale \(t\) gives (6). If \(E_t\lesssim s\), the reduced coefficient is bounded since \(H_{n+1}(E_*,s)\lesssim s^4\), and the fiber mass already gives at least \(\sqrt{t E_t}\) of smallness. The borderline is \(1\to3\), which gives exactly that power. The same proof works for \(n=1,m\ge3\). Finally \(m=0,n\ge4\) forces \(Q^0\lesssim t\). The square root of the output fiber mass is \(O(t^{n-2})=O(t^2)\), sufficient for (6) since the reduced coefficient is bounded. Reverse the argument for \(n=0\).

Thus (6) holds in all stated parent channels. Weighted Schur at width \(t\) gives the ordinary \(L^2\) operator estimate. The two-point and vacuum parents were deliberately excluded from (6). Their full terms can be kept together and handled by the common-switching jet calculation and the vacuum normalization in [the neutral proof](neutral.md#integral-over-the-full-common-collinear-tube).


## Smooth shell and tail estimates

For clarity about the scales, take a normalized compact test of width \(t\) on the independent relative injections at the top. A smooth factor supported on \(|y|\asymp1/s\), uniformly smooth in \(sy\), multiplies its inverse Fourier transform in relative position. After factoring the central exponential, this gives a smooth function of \(sy\) with bounded seminorms because \(t/s\le1\). Its Fourier transform is a normalized Schwartz test at width \(s\), with arbitrary prescribed finite bounds controlled by finitely many initial seminorms. The causal partition on this annulus has the same property. The global conservation delta has a separate \(t^{-4}\) and a total window at \(t\). This gives exactly the normalization in (6). For the relative exterior \(|y|\gtrsim1/t\) take \(s=t\) and multiply a homogeneous causal partition away from the origin by the original rapidly decreasing relative-position test and a smooth exterior cutoff. This still gives a Schwartz test. The compact relative-position part at \(|y|\lesssim1\) is smooth with polynomial growth in the centers, by temperedness. Its fixed-total fiber bound for \(m+n\ge4\) follows from the bounded energy fiber masses and the last two paragraphs at the parent singleton boundary.

For a normalized Schwartz test at width \(s\), partition its relative argument into dyadic shells of radius \(M\ge1\), change to a fixed compact test, and use width \(u=Ms\). Every preceding argument applies with \(u\) in place of \(s\) and the same narrower total width \(t\), so long as \(u\le1\). Enlarging a total window by a common factor costs at most a fixed polynomial in that factor. The relative Jacobians, derivative bounds and any change of aperture in the restored total consume only fixed powers of \(M\), absorbed by rapid decay. If \(u>1\), the numerical cut is tempered, so it has polynomial growth in \(u\) and the centers after this normalized smoothing. Here \(M\gtrsim s^{-1}\), and the \(t\)-dependence left in the total restriction is still treated by the elementary fiber masses, including the singleton and vacuum cases. This proves the assertion for the indicated Schwartz tests. The weight \((s/t)^4\langle(Q-P)/t\rangle^{-N}\) in place of the compact total factor follows by a second dyadic sum for sufficiently large \(N\). On a total shell of radius \(M t\) use \(M t\) as the narrower width as long as \(M t\le s\), absorbing \(M^4\) in the decay. Beyond it the original \(O(s)\) window applies, with the same absorption. Joint Schwartz tests may be partitioned first in their original normalized variables to keep the constants polynomial.

## Scope of a cut induction

The estimates apply under the following precise readings.

* At a cut containing only photons across it, use the lower **complete** neutral coefficients. A.10 holds on these coefficients. The implication from (4) at lower orders to (6) for this cut uses no estimate on a charged connected factor. At a near-null total one can instead use the complete neutral coefficient at once. Indeed all cross momenta for a cut with bounded normalized injections have boosted energy \(O(\sqrt{E_*s})\) by positivity and cannot include a massive particle below its gap. For a Schwartz relative test the part reaching a mass threshold costs arbitrary decay in the normalized radius when \(E_*s\) tends to zero. For example, the needed dyadic width \(u\) obeys \((P^0+Q^0+u)u\gtrsim m^2\) up to the fixed constants, so \(u/s\gtrsim_m ((1+P^0+Q^0)s)^{-1}\). At bounded energy the tail is \(O(s^N)\) for every requested \(N\) by taking sufficiently many seminorms. At large energy one retains the indicated polynomial loss. The same argument works at the all-soft boundary.
* Alternatively, in an exact recursive expansion of complete coefficients, apply the contraction estimate by the algebraic Ward substitution **before** further splitting the opposite complete factor. Then recursively expand the resulting ordinary tested coefficients. Terms encountering a massive cross contraction outside the preceding gap regime must be carried as a separate remainder until estimated. The proof bounds the positive envelopes of the branches using only photon cuts and the stated terminal estimates. One can take a supremum over \(O(s)\) changes in physical arguments by using fixed enlarged windows and tests. At the boundary between the near-null and the other estimates take overlapping fixed threshold constants since a shift by \(O(s)\) changes the total square by \(O(E_*s)\). In the overlap the near-null upper bound or the Schur estimate, as applicable to the chosen expansion, has the same required fiber size. Equivalently, choose the threshold tests as part of the admitted center sets before deciding on the branch. The finite freedom among labels, choices of a marked edge and order of terms only changes constants.
* A generic sum obtained by removing individual massive propagator graphs or deleting terms **before** imposing Ward need not satisfy A.10. A relative-position multiplier on a Ward slot produces a derivative of that multiplier, as in (19) of [the neutral proof](neutral.md#ward-projection-for-the-low-part). Its cost is the inverse length of that multiplier. One cannot replace this by the smaller total width when the inverse length is larger. The preceding recursive reading avoids that replacement. If one uses other terminal kernels, their versions of the metric or Ward estimate must be verified, in addition to (4).

At fixed order there are only finitely many cut levels, so a logarithm per dyadic sum and finite powers from lower levels remain powers of a logarithm. This argument does not authorize dropping a large-distance massive contribution in the full theory. Nor does an \(L^2\) bound of this size justify convergence of a shell sum without additional decay, cancellation, or a separate limiting argument.
