# How many backbone ports can carry the relay?

For the original four compact source profiles, a tangentially translation-covariant choice of one backbone site on a fixed separating plane has point masses at most \(C/R^2\). This yields an upper estimate for the **actual** source-weighted relay experiment restricted to selected ports. At most \(k_r,k_b\) ports per layer in a slab of thickness comparable to \(R\) give
\[
 P(\text{some selected red and blue port join through the relay})
 \le C k_r k_b\,\frac{b_R}{R}
          \left[1+\log_+(R/b_R)\right],
 \qquad b_R=1+R^3h_R^2.
\tag{SP1}
\]
A second bound \(Ck_r k_b(1+\ell)/R\) applies when the selected endpoints of the successful relay must have displacement at most \(\ell\), at every SQ height. Both bounds include relay paths through the full exterior.

## The observation

Write a lattice site as \((s,u)\in\mathbb Z\times\mathbb Z^2\). Keep the independent original \(ac,bd\) pair priors, their fixed positive near/far ratio, and the slab \(|s|\le H=\lfloor\epsilon R\rfloor\) of [TH1–TH2][TH]. Its \(D=2H+1\) layers separate the two endpoints of each native source backbone. Draw a red backbone \(\lambda\), a blue backbone \(\gamma\), and the independent relay
\(\omega=\eta^\varnothing\cup\zeta_{\tanh^2\beta_c}\)
of [the whole-domain comparison](backbone-source-transfer.md). Each backbone is obtained by an ordering of nearest-neighbor directions that commutes with tangential translations. The colors can use different orders.

For each layer \(s\), choose up to \(k_r\) sites \(X_{s,i}\) of \(\lambda\) and up to \(k_b\) sites \(Y_{s,j}\) of \(\gamma\). Each slot uses its own color's endpoint/backbone record and commutes with tangential translations. A missing slot takes a cemetery value. Examples are the first, last, or \(i\)th distinct layer vertex in the oriented traversal. A randomized choice may also use an independent private seed for each color, provided the rules have the same covariance. The separate lists of choices are independent and precede the relay draw. The events below test whether two **selected vertices** belong to a common component of \(\omega\), including coincidence at a vertex. Their paths inside \(\omega\) may use any edges in the finite free graph.

We bound the limsup of these finite-volume probabilities along the prescribed exhaustion at fixed \(R\). For each pair of fixed sites the finite relay is dominated by double sourceless-current support by adding the second native parity. Thus its connection probability is at most \(G_\Gamma(x,y)^2\le G_c(x-y)^2\), including \(G_c(0)=1\). The last inequality follows from ferromagnetic domain monotonicity of the spin correlation. At fixed \(R\) the limiting compact source pair laws give finite native components almost surely by [WC5–WC9][WC]. The endpoint/backbone observations used here are functions of those components. On the event that a component lies in a given finite box, its complete record is determined by testing that box and its incident boundary edges. This and the native-record convergence in [TH][TH] pass expectations of bounded functions of the two records. The number of slots at each fixed \(R\) is finite, so the finite-volume upper bound using \(G_c^2\) passes without taking a limit of a whole relay component.

## Tangential smoothing under the actual prior

Consider one compact pair, with source coefficients \(f,g\), normalizer \(C_{fg,R}\asymp R^6h_R\), and original native law \(P_{fg,R}\). Let \(P_{G,R}\) be the Gaussian-profile pair law of [WC5–WC7][WC], with coefficients \(w_R(a)w_R(c)\), \(w_R(z)=e^{-|z|_2^2/(2R^2)}\), and normalizer \(V_{G,R}\le CR^6h_R\). Diagonal auxiliary endpoints, when present, may be assigned empty backbone and cemetery slots.

For every tangential integer translation \(\tau_v\) with \(|v|_\infty\le R\), the translated compact supports lie in a fixed multiple of the \(R\)-box. Consequently
\[
 f((a-v)/R)g((c-v)/R)\le Cw_R(a)w_R(c)
\]
uniformly in \(v\), where \(v\) is embedded tangentially. Translation invariance of the infinite free state and of the exploration order makes the conditional record laws agree given endpoints. The common two-point source factor cancels, giving the measure inequality on complete endpoint/backbone records
\[
 (\tau_v)_*P_{fg,R}\le C P_{G,R}.
\tag{SP2}
\]
The constants retain \(V_{G,R}/C_{fg,R}\). The Gaussian measure provides the comparison in (SP2) while each probability in (SP1) uses the specified compact source law.

Write \(p_s(u)=P_{fg,R}(X_s=(s,u))\) for any one slot, with its index suppressed. Its rule extends to the Gaussian experiment by the same covariant prescription and can take the cemetery value on noncrossing records. By (SP2), for every such \(v\),
\[
 p_s(u)\le C P_{G,R}(X_s=(s,u+v)).
\]
As \(v\) ranges over the tangential \(R\)-square, all sites on the right are distinct. Summing yields
\[
 \boxed{\sup_{s,u}p_s(u)\le C R^{-2}.}
\tag{SP3}
\]
Use the same argument for every slot in both colors. Independence then bounds the point masses of the difference of any red and blue tangential locations by \(C/R^2\). This remains true when a slot can be absent, with its law on the plane treated as a subprobability. Importing (SP3) for a slot selected using both colors or by inspecting the relay would require a new argument.

If the two rules and orders are mirror images, the first-visit ports on the central plane are iid. Both lie in its \(|u|_\infty\le MR\) portion with individual probability at least \(3/4\), for fixed \(M\) from [WC8–WC9][WC]. Their coincidence probability therefore lies between \(c/R^2\) and \(C/R^2\) by Cauchy–Schwarz and (SP3). This determines the order for actual **individual first visits**. The previous localization-based selector in WC uses a different tie-breaking rule.

## Summing the full relay over the slab

For specified slots in layers \(s,s'\), put \(d=|s-s'|\). Conditional on these two ports, comparison with the double current gives the upper kernel \(G_c(d,u-u')^2\). Put \(A_R=R^{3/2}h_R\), \(b_R=1+A_R^2\). On the inherited SQ scales \(1\le b_R\le CR\). For \(|u-u'|_\infty\le R\) the infrared and SQ envelopes give the plane sum
\[
 \sum_{|v|_\infty\le R}G_c(d,v)^2
 \le C\log\left(1+\frac{b_R}{1+d}\right),
 \qquad 0\le d\le 2H.
\tag{SP4}
\]
This is [TH15][TH], obtained from the two radial bounds \((1+r)^{-2}\) and \(b_R(1+r)^{-3}\). For \(|u-u'|_\infty>R\), (WC4) and axial monotonicity beyond the SQ margin give \(G_c(d,u-u')^2\le C h_R^2\), even for arbitrarily long excursions. By (SP3) the contribution of the inner region for a specified pair of slots is at most \(C R^{-2}\) times (SP4), and the outer contribution is at most \(Ch_R^2\). Since \(d\le cR\) and \(b_R\le CR\), the latter is absorbed. Thus
\[
 P(X_{s,i}\leftrightarrow Y_{s',j}\text{ through }\omega)
 \le \frac{C}{R^2}\log\left(1+\frac{b_R}{1+d}\right).
\tag{SP5}
\]
Here and below each probability upper bounds the finite-free limsup described above. Taking \(s=s'=0\), one pair of first visits in mirror orders has relay probability between \(c/R^2\) and \(C\log(1+b_R)/R^2\). At bounded SQ height this gives matching bounds.

Only a union bound is needed to cover the \(k_rk_bD^2\) possible pairs. For \(D,b\ge1\), let
\[
 F(D,b)=D\log(1+b/D)+b\log(1+D/b).
\]
Summing by layer separation and comparing the decreasing summand to its integral gives
\[
 \boxed{P(\text{some selected pair joins})
 \le \min\left(1,\frac{C k_r k_bD}{R^2}F(D,b_R)\right).}
\tag{SP6}
\]
At \(D\asymp R\), (SP6) proves (SP1). At bounded height this is \(Ck_rk_b\log R/R\). More generally, if \(k_rk_b\) is bounded, this restricted relay certificate vanishes whenever \(A_R^2=o(R)\). The upper bound at \(A_R^2\asymp R\) allows an order-one contribution. A success probability at least \(\delta>0\) on the bounded-height branch would require \(k_rk_b\ge c_\delta R/\log R\). The restriction concerns the number and selection rule of the physical ports used in this certificate.

## Short terminal displacement at every height

Let \(P^{(\ell)}\) count only successes with \(\|X_{s,i}-Y_{s',j}\|_\infty\le\ell\), where \(0\le\ell\le R\) is integral. Sum first over \(s'\) for each \(s\). Every offset \(s'-s\) occurs at most once. Applying (SP3) and the relay upper kernel gives
\[
 P^{(\ell)}
 \le \frac{C k_r k_bD}{R^2}
       \sum_{\|z\|_\infty\le\ell}G_c(z)^2.
\]
In three dimensions the shell multiplicity is \(O((1+r)^2)\). Inside the SQ margin, splitting between the infrared and SQ bounds at \(r\asymp b_R\) gives
\[
 \boxed{P^{(\ell)}
 \le \min\left(1,\frac{C k_r k_bD}{R^2}
        \min\{1+\ell,\ b_R[1+\log_+((1+\ell)/b_R)]\}\right).}
\tag{SP7}
\]
With \(\ell=0\), every selected true coincidence in the full thick slab has total probability at most \(Ck_rk_b/R\). For fixed \(k_r,k_b\), any \(\ell=o(R)\) contributes \(o(1)\) on every SQ branch, including \(A_R^2\asymp R\). The relay can have unbounded arclength and may leave the slab. Only the endpoint displacement is restricted. If a sparse-port construction with a fixed number per layer supplies probability at least \(\delta>0\), some successful port pairs at displacement at least \(c_\delta R\) must carry positive probability.

These are upper bounds for a particular physical readout of the relay. The original probability averages over every source pair with \(f_1f_2f_3f_4G(a,c)G(b,d)/(C_{13,R}C_{24,R})\). The factor-two comparison and marked Shannon lower bound still apply to the probe using every backbone vertex. Its scale-uniform positive lower estimate remains open.

[WC]: https://github.com/TheorySwampland/ising-model-cache/blob/768da88023e158f48f0911797915bda126b4b060/research/critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md
[TH]: https://github.com/TheorySwampland/ising-model-cache/blob/768da88023e158f48f0911797915bda126b4b060/research/critical-3d-ising-non-gaussian-tangent/work/native-thick-overlap.md

