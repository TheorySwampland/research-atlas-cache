# A long return of one path near a single approach by the other

Use the two original independent backbones with the normalized endpoint-leg bounds \(h_1,h_2\) in a source-free window \(W\) of volume \(O(R^3)\), and put \(J=R^3h_1h_2\). Allow a fixed macroscopic source-free margin around \(W\). The event below needs only **one blue visit**. At some time red visits \(x\in W\), subsequently reaches distance at least \(D\) from \(x\), and later returns to a site \(y\) within \(t\) of \(x\). At any time blue visits a site \(z\) within \(t\) of \(x\). Denote this event by \(U(t,D)\). No relation between the blue time and either red time is imposed. Distances are in the maximum norm and \(x=y\) is permitted if the two red occurrences are different.

On the square-marginal branch \(G(w)=(1+|w|)^{-3/2+o(1)}\) uniformly in direction, and \(L(\beta_c e^{-v})=v^{-2/3+o(1)}\). For \(1\le t\), \(D\ge100(t+1)\), \(D=O(R)\), with the \(O(t+1)\) source clearance used below, for every \(\epsilon>0\),
\[
        \Pr(U(t,D))\le C_\epsilon J\,(1+t)^{3/2+\epsilon}
                                      D^{-3/2+\epsilon}.                \tag{E1}
\]
In particular in the fixed four-window geometry with \(J=R^{o(1)}\), for \(t=R^{\alpha+o(1)}, D=R^{\beta+o(1)}\), \(0\le\alpha<\beta\le1\), the upper bound is \(R^{-\frac32(\beta-\alpha)+o(1)}\). Thus a subpower probability lower bound for **one blue approach to the mouth of a long red return** on such scales would rule out the all-Gaussian alternative. The earlier [four-site mixed-scale criterion](interlaced-approach.md) requires information about both visit orders; (E1) can be tested from a single blue site and a segment of red. The bounds under the all-Gaussian alternative used here follow from the [fixed-probe inverse-bubble estimate, (4)][BUB] and [the cold-side length implication, (T2)](thermally-filled-backbone.md). Interchanging the two colors gives the same assertion with blue making the return.

## The middle magnetic leg

Consider an ordered red segment after a cut at \(u\), ending at a specified occurrence of \(v\), with \(|v-u|\le D/8\). Require that it reaches distance \(D/2\) from \(u\) in between. Uniformly in the graph of bonds left by preceding cuts, the unnormalized magnetic cost of this constrained segment is at most
\[
                              C_\epsilon D^{-3/2+\epsilon}.            \tag{E2}
\]
Here a segment cost means the sum of its allowed backbone prefix weights with the usual deleted-domain concatenation. The continuation, including an external source leg, can be bounded on the remaining graph separately. Endpoints that have already occurred earlier along the whole path are allowed. For any fixed list of tags the unrestricted cost to the next tag is at most \(C G(u-v)\), also for a later occurrence: first cut at first hit, then at successive first returns to that vertex. A cubic edge-self-avoiding trail visits any given vertex at most seven times. A first-return weight is at most six, by summing over its first outgoing edge (factor at most one) and using the first-hit magnetic bound of one from the neighbor back to the tag. These fixed constants are uniform in all preceding deletions. The same cuts apply at \(u=v\) with the intermediate far tag inserted. [Ordered cuts and sparse exit estimate (I2)](interlaced-approach.md).

To prove (E2), tag the first crossing of radius \(\lfloor D/2\rfloor\) at \(a\), and read the outgoing interval up to first exit from \(Q_{2d}(a)\), \(d=\lfloor D/32\rfloor\). This exit precedes the marked return to \(v\). All interval sites and exit sites lie at distances comparable to \(D\) from both \(u\) and \(v\). Fix small \(\delta>0\) and \(k_d=\lfloor d^{3/2-\delta}\rfloor\). If the interval contains at least \(k_d\) distinct sites, the ordered red trace gives at least \(k_d\) choices of an intermediate tag \(w\) in that annulus. Dropping the first-crossing constraint after choosing \(w\), the total dense cost is at most
\[
              \frac{C}{k_d}\sum_{w:\, |w-u|\asymp D,\ |w-v|\asymp D}
                         G(w-u)G(w-v)\ \le\ D^{-3/2+\delta+o(1)}.
\]
Each fixed pair of endpoints is retained in this bound. There are \(O(D^3)\) candidate sites and each of the two magnetic legs is at most \(D^{-3/2+o(1)}\).

For a sparse outgoing interval use the mixed-temperature prefix bound (I2) in its own inherited deleted domain. At \(v_d=d^{-3/2+\delta/2}\), the positive cost \(C v_d k_d\) is bounded and \(d/(1+L(\beta_c e^{-v_d}))=d^{\delta/3+o(1)}\). Thus after summing its possible exit sites the sparse prefix costs less than \(d^{-M}\) for any fixed \(M\) at sufficiently large \(d\). Sum over the \(O(D^2)\) choices of \(a\), bounding the leg to \(a\) and the leg from its exit to \(v\) by one. This contribution is negligible. Take \(\delta\) sufficiently small for the requested \(\epsilon\), and adjust constants at bounded \(D\). This proves (E2). The two endpoint graphs of a segment are linked by the native concatenation rule; no independence of earlier and later segments has been assumed.

## Counting the three local occurrences

Fix a deterministic witness on each report in \(U(t,D)\), choosing actual occurrences of \(x,y,z\). At each such occurrence read the outgoing segment of its own path up to the first exit from its radius-\(2t\) cube. The first red interval ends before the excursion reaches distance \(D\); the second starts after that distant visit. Both intervals exist, including the one after the return, since the source terminals lie outside the local cubes. The intervals may use the same neighborhood in space. They are disjoint in red time and the blue path is independent.

For large \(t\) call an interval dense if it contains at least \(k_t=\lfloor t^{3/2-\delta}\rfloor\) distinct sites. Choose one actual replacement site from each dense interval. For each sparse interval retain the original tag and enforce its sparse outgoing prefix. For a fixed status with \(d'\) dense tags, there are at least \(k_t^{d'}\) distinct lists of positions on the report. Even if the red intervals share sites, their positions occupy separate slots in a list; the intermediate long excursion distinguishes their times. A position with multiple possible times costs only the bounded occurrence factor in the ordered cuts above.

The red starting replacement, or the exit from its sparse prefix, and the red return replacement are within \(6t+3\) of one another. The marked red segment between them reaches distance at least \(D-2t-1\) from its start. Apply (E2) to that middle leg. If a local prefix was sparse, its exit may be random; (E2) is uniform over all these nearby exits and every resulting deleted graph. An ordinary source leg on either side has the normalized exterior bound in \(W\) with its working margin. More explicitly one can bound the endpoint convolutions by their separate suprema in that margin divided by the original pair normalizer, as in (B3) and (I1). The sparse estimate (I2) at scale \(t\) with \(v_t=t^{-3/2+\delta/2}\) costs at most \(1/k_t\) per sparse occurrence. Each such prefix is costed only when reached, in the graph left by the earlier cuts. Taking \(k_t=1\) for bounded \(t\) makes every interval dense there.

There are at most \(CR^3\) red starting replacements, and \(C(1+t)^3\) choices apiece for the red return and blue replacements relative to the starting one. If the first tag is sparse it is its original position that is enumerated; its exit was already summed by (I2). After division by \(k_t^{d'}\), the dense divisors and sparse estimates together give \(k_t^{-3}\). Both colors contribute their true exterior factors. Summing the eight possible statuses gives an upper bound
\[
       C_\eta J(1+t)^6 k_t^{-3} D^{-3/2+\eta}.
\]
Choose \(3\delta,\eta<\epsilon\) to obtain (E1). The argument first takes finite free exhaustion at fixed scales, using infinite-volume magnetic legs as upper bounds in the finite deleted graphs.

In particular, even conditioning on one exact meeting in the inner slab of the [every-radius construction](bubble-native-intersection.md) cannot turn \(U(t,D)\) into a frequent event on this branch: the conditioning costs only \(R^{o(1)}\). The growing four-site patterns proved by [the first-approach construction](first-approach-order.md) all fit inside a region of diameter \(O(g)\). Those patterns are consistent with (E1). The missing physical input for the return criterion is a lower bound before conditioning on a successful long return.

## A finite-radius test at the excursion scale

The same proof also gives a bound without a magnetic or thermal exponent hypothesis. Put
\[
 b_s=1+B_{C_0(1+s)},\quad K_s=b_s^3\log(2+s),\qquad
 r=\max(1,\lfloor c_*D\rfloor)
\]
where \(c_*>0\) is an absolute, sufficiently small constant. Then
\[
 \Pr(U(t,D))\ \le\ C J\left(\frac{1+t}{D}\right)^{3/2}
              K_t^{3/2} K_D^{1/2}\,D^3q(r)^2 .                       \tag{E3}
\]
Indeed, at each scale \(s=t\) or \(s=\lfloor D/32\rfloor\), the [finite-radius choice in (I2)–(I3)](interlaced-approach.md) gives \(k_s\ge c(1+s)^{3/2}/\sqrt{K_s}\) and a sparse outgoing cost at most \(1/k_s\). When \(b_s>\sqrt{s}\) a deterministic initial portion of length of order \(s\) before exit suffices. At the outer crossing, in both the dense and the sparse sum the incoming and outgoing magnetic legs are bounded by \(q(r)\); for a sparse prefix its summed exit is still far from the terminal tag. The \(O(D^2)\) choices of the sparse shell site and the \(O(D^3)\) dense replacement choices each cost at most \(C D^3 q(r)^2/k_{\lfloor D/32\rfloor}\) after their respective sparse factor or dense divisor. Using the three local factors as before proves (E3), with constants enlarged at bounded scales.

Axial comparison gives \(D^3 q(r)^2\le C r^{-3}(\sum_{Q_r}G)^2\). By the [inverse-bubble estimate (2)][BUB], for a fixed smooth positive broad probe \(F\),
\[
 d_r(F)\ \ge\
 \frac{c_F\,\Pr(U(t,D))}{J B_r K_t^{3/2}K_D^{1/2}}\,
                   \left(\frac{D}{1+t}\right)^{3/2}.                 \tag{E4}
\]
This fixes the scale of the inferred physical four-point deficit to a fixed multiple of the excursion radius. Both (E3) and (E4) concern ordinary source pairs and the costs to remove the marked visits are explicit.

[BUB]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md
