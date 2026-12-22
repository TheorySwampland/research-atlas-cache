# Four interlaced approaches of the same two native paths

Consider two independent ordered backbones in the original separated four-source law. The source-free window \(W\) has diameter \(O(R)\) and has the source clearance used in [the near-approach estimate](packed-approach-tail.md), including an \(O(g+1)\) margin. The two normalized exterior magnetic legs of color \(i\) cost at most \(C h_i\) even when their inner arguments move inside this margin. Write \(J=R^3h_1h_2\), \(q(r)=G(\lfloor r\rfloor e_1)\), \(a_0=1\), \(a_j=2^{3j}q(2^j)^2\) for \(j\ge1\). All distances below use the maximum norm.

On a physical report, form a packing of pairs of **timed occurrences** \((x_i,t_i;y_i,u_i)\) on the red and blue paths in \(W\), with \(|x_i-y_i|\le g\), and \(|x_i-x_j|\ge s\ge100(g+1)\) for distinct pairs. A quartet is a four-element subset of this one packing. In red chronological order name its members \(1,2,3,4\). Count it when its blue chronological order is \(2413\) or \(3142\). Let \(I(s,g)\) be the maximum number of counted quartets over all such packings, each quartet counted once in its packing. This covers packings chosen after both paths and their return times are observed. A restriction to first visits, or to one prescribed occurrence per occupied cell, can only reduce the count. For cells, take representatives satisfying the stated distance and separation.

For \(b_g=1+B_{C_0(1+g)}\) with \(B_t=\sum_{|z|\le t}G(z)^2\), put \(A_g=b_g^3\log(2+g)\). At criticality, for fixed geometric constants \(c,C>0\),
\[
 E I(s,g)\ \le\ C J A_g^4
           \sum_{\substack{j\ge0\\cs\le 2^j\le CR}}a_j^3 .          \tag{I1}
\]
Small bounded radii are included by adjusting \(c,C\). In particular, on the square-marginal branch \(A_g=R^{o(1)}\) uniformly for \(g\le CR\). The cube of the *single-shell* weight in (I1) is important when the bubble is spread across many shells. For \(g=0\) one can take a fixed constant in place of \(A_g\). The bound counts genuine near approaches under the physical measure; the two selected places of a pair may be different lattice sites.

## A time interval that retains the order

For a chosen occurrence at \(x\), consider its contiguous outgoing subtrail up to the first subsequent exit from \(Q_{2g}(x)\). Its endpoint has radius \(2g+1\), and such an exit exists before the distant source terminal. Every later marked occurrence of this color from this packing lies after that exit. Call the occurrence dense if it visits at least \(k\) distinct sites in the cube during this interval. Otherwise it is sparse. This uses a single time interval in each color. A lower bound on the mass of the whole path in the cube by itself gives no information about the times of supplementary visits.

There is a uniform unnormalized upper bound on the magnetic weight of a sparse outgoing subtrail summed over all its first exit sites, valid inside any inherited deleted-edge domain \(H\):
\[
    \varepsilon_g(k,v)
       \le C(1+g)^2\exp\{Cvk-cg/(1+L(\beta_c e^{-v}))\}.
                                                                        \tag{I2}
\]
Indeed a sparse subtrail traverses at most \(6k\) internal bonds. Compare just this prefix at \(\beta_c\) to its counterpart with the cube's internal bonds cooled to \(\beta_c e^{-v}\), paying \(e^{Cvk}\) by monotonicity of the high-temperature partition ratio, as in [(T1)](thermally-filled-backbone.md). At a fixed outer-boundary exit site \(z\), the prefix has not previously visited \(z\). Its total mixed weight, even after dropping the sparsity and first-exit constraint, is bounded by the free mixed two-point function from \(x\) to \(z\). The backbone concatenation uses the inherited \(H\) here, followed by GKS domination by the full mixed graph. The local Simon–Lieb iteration from \(x\) gives the exponential in (I2), with the last magnetic leg bounded by one. There are at most \(C(1+g)^2\) possible \(z\). After this prefix the remaining path is critical in its own deleted domain. Its magnetic leg to a later marker is still bounded by the uncooled \(q\) of that separation, allowing the known \(2g+1\) displacement.

For large \(g\) with \(b_g\le\sqrt g\), take \(t=K\log g\) and the choice of \(v\) and \(k\) from [(B2)–(B4)](bubble-native-intersection.md), decreasing the constant in \(k\) if necessary for one cold leg. This gives
\[
 k\ \ge\ c\,g^{3/2}/(b_g^{3/2}\sqrt{\log g}),\qquad
 k\le Cg^{3/2},\qquad \varepsilon_g(k,v)\le 1/k.
\]
In detail the homogeneous sharp length is \(O(g/t)\), and the small coefficient in \(vk\le c't\) leaves a negative exponent \(-c''t\). A fixed large \(K\) absorbs the boundary area and \(k\). If \(b_g>\sqrt g\), take \(k\) of order \(g\); every outgoing subtrail to the boundary deterministically visits this many distinct sites. Bounded \(g\) uses \(k=1\). In all cases
\[
                 (1+g)^3/k^2\ \le\ C A_g.                            \tag{I3}
\]

## Counting quartets on one report

Fix a maximizing packing by a deterministic rule. There are at most \(2^8\) possible dense/sparse status assignments for the eight occurrences of a quartet. For a fixed assignment with \(d\) dense occurrences, each such quartet supplies at least \(k^d\) replacement lists: in each dense interval choose one of its distinct sites, observed at any one fixed visit in that interval; use the original mark for each sparse occurrence. The pair displacements in a replacement list are at most \(5g\), and the chronology in each color is preserved. In this fixed packing the disjoint red cubes around the packed centers identify all four original pairs from the four replacement red sites. Thus distinct quartets supply disjoint lists, even though the packing was selected adaptively.

A replacement site may have been visited earlier on its path. The following version of the ordered-chain bound permits arbitrary timed subsequences and the sparse first-exit constraints. Read each specified next label by first-hit cuts, specifying also which occurrence of that label is used after the preceding cut. There are at most seven permitted occurrences of a given vertex on the edge-self-avoiding cubic-lattice trail. The segment up to its first visit costs at most the ordinary magnetic leg in the inherited domain. Each required further visit to the same vertex can be produced by a first-return excursion. Sum over the at most six first edges of such an excursion; each first-edge factor is at most one, and the remaining first-hit leg back to its initial vertex costs at most one by the chain bound. Thus all additional returns per label cost at most a fixed constant. At a sparse label read the subtrail in (I2) before the next cut. Other labeled neighborhoods are disjoint from this interval. The final source leg is summed in the usual way. These are upper bounds on constrained positive backbone weights in successive deleted domains, so no conditioning of the physical measure on success is involved.

Sum over deterministic tagged replacement positions for each status and each of the two blue orders. Every sparse occurrence contributes the factor \(\varepsilon_g\), and each dense occurrence has the counting divisor \(k\). The division by \(k^d\) and \(\varepsilon_g^{8-d}\le k^{-(8-d)}\) therefore supply \(k^{-8}\). For fixed red replacements \(z_1,z_2,z_3,z_4\), each corresponding blue position has at most \(C(1+g)^3\) choices. After all possible sparse exits and blue offsets, any internal magnetic leg for labels \(i,j\) is bounded by \(q(\lfloor c_1 |z_i-z_j|\rfloor)\), because the red replacements are separated by at least \(s-4g\), and all possible endpoint displacements are \(O(g+1)\). The external factors supply \(C h_1h_2\). The three red and three blue internal legs give all six edges of \(K_4\).

There are \(O(R^3)\) anchor choices. Apply [the finite-radius \(K_4\) contraction, (O6)](native-order-affinity.md#four-common-sites-in-incompatible-visit-orders) to the other three red positions. Every edge of a minimum spanning tree of the four sites has length at least \(s-4g\) and at most \(CR\), so all three dyadic indices in its power-counting proof lie in the truncated range of (I1). Replacing \(q(r)\) by \(q(\lfloor c_1 r\rfloor)\) shifts these shell indices by a fixed number and changes the geometric constants. The resulting sum is bounded by \(C\sum_{cs\le2^j\le CR}a_j^3\). Finally \((1+g)^{12}/k^8\le C A_g^4\) by (I3). This proves (I1).

## A Binder test confined to the observation scales

Let \(\mathcal I=\{j\ge0:cs\le2^j\le CR\}\), \(D\ge CR\) and \(S_1=\sum_{j\in\mathcal I}a_j\). For nonempty \(\mathcal I\) the actual packing count satisfies
\[
 \frac{E I(s,g)}{J A_g^4\,S_1\, B_D^2}
 \ \le\ C\max_{j\in\mathcal I}
       \left(\frac{a_j}{B_D}\right)^2 .
                                                                        \tag{I4}
\]
At a shell \(t=2^j\), \(a_j\le C t^{-3}(\sum_{Q_t}G)^2\le C_F B_t d_t(F)\) by axial comparison and the [fixed-probe inverse-bubble estimate, (2)][BUB]. Consequently a positive limsup \(\theta\) of the left side on a sequence would give \(d_t(F)\ge c_F\sqrt{\theta}\) at radii **within the specified shell range**. These radii are unbounded as \(D\to\infty\), because (I4) forces \(a_j\) of order the divergent \(B_D\). No lower bound of the required size on the ordinary packing count is established. The estimate retains the two actual chronological orders while relaxing exact coincidence to distance \(g\) with its explicit cost.

## A single quartet with two different length scales

There is a test requiring just one physical quartet. In the preceding count also require that the minimum separation of its original four red centers is at most \(r\) and their diameter is at least \(t\), for \(s\le r\le t\le CR\). Denote the maximum count under these restrictions by \(I_{\le r,\ge t}\). Then
\[
 E I_{\le r,\ge t}\le
 C J A_g^4\,(r/t)^{3/2}\,[1+\log(t/r)]
       \sum_{j\in\mathcal I}a_j^3 .                                  \tag{I5}
\]
If the four red centers form two pairs of diameters at most \(r\) whose mutual distance is at least \(t\), the factor \((r/t)^{3/2}[1+\log(t/r)]\) improves to \(C(r/t)^3\).

Indeed replacements move each red center by at most \(2g\ll s\). In the converted magnetic diagram let \(a\le b\le c'\) denote the three dyadic MST lengths. The smallest is at most \(C r\), and the largest is at least \(c_2 t\) since every tree route has at most three edges. The [six-leg calculation](native-order-affinity.md#four-common-sites-in-incompatible-visit-orders) retains a factor \((a/c')^{3/2}\) for a tree growing from a pair to a triple, and \((ab/(c')^2)^{3/2}\le(a/c')^{3/2}\) when two pairs form first. After weighted AM–GM fix the index carrying \(a_j^3\). The two nonnegative gaps between consecutive tree shell indices have sum at least \(L=\max(0,\lfloor\log_2(t/r)\rfloor-C_3)\). At total gap \(h\) there are at most \(h+1\) choices, with weight at most \(2^{-3h/2}\). Their sum for \(h\ge L\) is at most \(C(1+L)2^{-3L/2}\), proving (I5). Constant shifts in the magnetic shell arguments are harmless. In the two-pair case with \(t/r\) sufficiently large, the first two tree mergers are the two disjoint within-pair links. If the two shell gaps are \(h_1,h_2\), then \(h_2\ge L\) and the weight is \(2^{-3(h_1+2h_2)/2}\). Summing these gaps costs \(C2^{-3L}\). Bounded \(t/r\) is already covered by (I1).

In any of the stated source geometries with \(J=R^{o(1)}\) on the square-marginal branch, also \(A_g=R^{o(1)}\), \(B_{CR}=R^{o(1)}\), and \(\sum_{\mathcal I}a_j^3=R^{o(1)}\) as an upper bound. Fix \(0\le\alpha<\beta\le1\). Taking \(r\le C R^\alpha\), \(t\ge c R^\beta\), Markov's inequality gives
\[
 \Pr\{\text{at least one interlaced quartet of the stated geometry}\}
       \le R^{-\frac32(\beta-\alpha)+o(1)} .                          \tag{I6}
\]
For two separated pairs the exponent improves to \(3(\beta-\alpha)\). Constants in the geometric thresholds allow a bounded microscopic \(r\) when \(\alpha=0\). The same exponents hold as upper bounds conditional on the literal meeting from [(B1)](bubble-native-intersection.md), since its probability on this branch is at least \(R^{-o(1)}\).

If all field subsequential limits were Gaussian, the [inverse-bubble bound, (4)][BUB] would force the square-marginal branch. Thus probability \(R^{-o(1)}\) of even a single such quartet on an unbounded sequence, or any power lower bound with exponent strictly below the appropriate value in (I6), would imply a non-Gaussian subsequential limit. This criterion uses the original path probabilities, including their two-point source weights. Four interlaced visits created inside one fixed neighborhood of an exact meeting have comparable or bounded separations and do not supply the two scales in (I6). A physical lower bound for the mixed-scale event is still open.

[BUB]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md
