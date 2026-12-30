# Counting near approaches of the two ordinary source paths

Let \(W\) be the source-free thick rectangular window of the [reflected four-source experiment](layer-backbone-intersection.md), of volume \(O(R^3)\) with all three side lengths comparable to \(R\). Both native backbones, all four end profiles and all comparisons are those of that experiment. Let \(q(r)=G(\lfloor r\rfloor e_1)\), \(u_r=\sum_{Q_r}G\), \(\bar h_R=u_R/R^3\), \(J_R=R^3\bar h_R^2\), \(B_r=\sum_{Q_r}G^2\). Use the macroscopic leg comparisons on the indicated scales. All distances below are in the maximum norm. Work in the infinite free state by first exhausting at each fixed scale.

For \(1\le g\le s\le c_0R\), let \(\mathcal N(s,g)\) be the largest number of pairs \(x_i\in\Gamma_1\cap W,\ y_i\in\Gamma_2\cap W\) such that \(|x_i-y_i|\le g\) and \(|x_i-x_j|\ge s\) for \(i\ne j\). Counting the red centers suffices for packing. The variable can inspect both complete native paths. The upper estimate below also holds for other separated macroscopic source windows satisfying the one-visit upper bound and the cold comparison. The lower estimate uses reflection through each layer and the fixed auxiliary source profiles.

## An upper bound from both local path masses

Let \(s\ge 10g+10\) and assume \(Q_{4g}(W)\) has a fixed macroscopic clearance from the sources. With \(L_v=L(\beta_c e^{-v})\) the homogeneous sharp length and any integer \(k\ge1\),
\[
 E\mathcal N(s,g)\ \le\
 C J_R(1+g)^3\left[k^{-2}+\exp\{Cvk-cg/(1+L_v)\}\right],
 \qquad 0<v<1/4 .                                                       \tag{C1}
\]
Indeed count all ordered pairs of native sites \(u,w\) with \(u\) in a fixed enlargement of \(W\) and \(|u-w|\le5g\). The expected number is at most \(C J_R(1+g)^3\) by the one-visit upper bound \(C\bar h_R\) and independence of the two original source currents. For a packed approach at \(x_i,y_i\), if each path has at least \(k\) sites in the cube of radius \(2g\) about its own mark, that approach supplies at least \(k^2\) such pairs. Distinct packed approaches supply disjoint pairs because their red cubes are disjoint. Every other approach has a thin red or blue site and an opposite-color site within \(g\). For blue as well as red, the number of such exceptional **pairs** bounds the number of exceptional approaches. The [one-site cooling inequality (T1)](thermally-filled-backbone.md) bounds the thin color and the single-visit inequality bounds the independent opposite color. Sum over \(O(R^3(1+g)^3)\) choices. This proves (C1), including after maximizing the packing.

On the remaining square-marginal branch, for every \(\eta>0\),
\[
                 E\mathcal N(s,g)\le C_\eta J_R(1+g)^\eta .           \tag{C2}
\]
To see this, choose \(k=\lfloor g^{3/2-\delta}\rfloor\), \(v=g^{-3/2+\delta/2}\) with \(0<2\delta<\eta\). Then \(vk\le1\), and \(g/(1+L_v)=g^{\delta/3+o(1)}\) by (T2). The sparse-pair contribution is summable in \(g\) after factoring out \(J_R\). Enlarge the constant for bounded \(g\). In particular, if \(g\le M^A\) for fixed \(A\), \(s\asymp R/M\), \(M=R^{o(1)}\to\infty\), a fixed positive probability of \(\zeta M\) packed near approaches requires \(J_R\ge M^{1-o(1)}\). For \(J_R\le M^{1-\xi}\) the probability is at most \(C_{\xi,A,\zeta}M^{-\xi/2}\) for each fixed \(\xi>0\), by Markov. This constrains the possible choice of the coarse resolution in the sufficient Binder criterion on the actual source law.

This also settles the status of the polynomial sufficient condition (D3) in the [block-diagonal estimate](block-diagonal-connection.md). On this branch \(J_R=R^{o(1)}\). For \(g\asymp R^\gamma,\ s\asymp R^\sigma\) with \(0<\gamma<\sigma\le1\) and every fixed \(\mu>0\), (C2) yields
\[
 \Pr\{\mathcal N(s,g)\ge c R^\mu\}\le R^{-\mu+o(1)}.                 \tag{C2a}
\]
Indeed apply Markov for arbitrarily small fixed \(\eta>0\). Thus the positive-probability polynomial input of (D3) is ruled out in its own square-marginal geometry, including its example \((\mu,\gamma)=(0.48,0.44)\), \(\sigma=1-\mu\). The finite weighted witness (D1) still applies to the actual lists. The slow-diagonal criterion (T6) asks for subpower many cells and (C2a) does not decide its probability.

## A lower bound from the native occupation in the slab

Let \(\ell_R=E|\Gamma_{\mathrm{aux}}\cap W|\) in the auxiliary single-pair law of (LI5) and put \(a_R=\ell_R^2/R^3\). For integer grid scales \(1\le g\le s\le c_0R\) with \(g\) dividing \(s\), write
\[
 D(t,g)=\frac{u_{C_1g}^2}{g^3}
             +\sum_{c_1g\le |z|\le C_1t}G(z)^2,\qquad t\ge g ,
\]
with fixed geometric constants \(0<c_1<1<C_1\). There are constants, uniform in the scales, such that
\[
 \Pr\!\left\{\mathcal N(s,g)\ge
       c\,\frac{a_R^2}{J_R D(s,g)}\right\}
       \ \ge\ c'\,\frac{a_R^2}{J_R D(R,g)} .                         \tag{C3}
\]
Positive noninteger thresholds on an integer count imply at least one pair. The estimate uses the thick-window native mass; in particular it has no error for replacing an augmented source site by a nearby native site. It uses only single and double native visits in setting its two moment costs. Rectangles at the exterior of the grid can be intersected with \(W\).

Partition into \(g\)-cells \(P\) nested in \(s\)-cells \(Q\), and let
\(Z_Q=g^{-3}\sum_{P\subset Q}|\Gamma_1\cap W\cap P|\,|\Gamma_2\cap W\cap P|\),
\(Z=\sum_Q Z_Q\). Reflection in the layer of any individual site \(x\in W\) gives each original color visit probability at least \(c p_x\), where \(p_x\) is the auxiliary native visit probability at \(x\). Independence and the \(O((R/g)^3)\) fine cells give
\[
 EZ\ge c g^{-3}\sum_P\left(\sum_{x\in W\cap P}p_x\right)^2
       \ge c a_R .
\]
Thus the reflected comparison applies even when the individual test sites lie on different layers.

For \(P,P'\), set \(S(P,P')=\sum_{x\in P,x'\in P'}G(x-x')\). In the moment upper bound the indicators include \(W\). The native two-visit estimate for each color bounds the product of its two cell counts in expectation by \(C\bar h_R S(P,P')\); diagonal labels are allowed. Multiply the estimates for the two independent colors. For neighboring cells (including identical cells), \(S\le Cg^3u_{C_1g}\), with \(O(1)\) neighbors per fine cell. For cells farther than a fixed number of grid steps apart, Cauchy–Schwarz gives \(S^2\le g^6\sum_{x\in P,x'\in P'}G(x-x')^2\) with \(|x-x'|\ge c_1g\). Sum these bounds and multiply by \(g^{-6}\bar h_R^2\). In \(EZ^2\) the outer distance is \(O(R)\); in \(\sum_Q E Z_Q^2\) it is \(O(s)\). Hence
\[
 EZ^2\le C J_R D(R,g),\qquad \sum_Q E Z_Q^2\le C J_R D(s,g).
\]
Truncate each \(Z_Q\) to \(T=C'J_RD(s,g)/a_R\). The loss in the summed mean is at most \(\sum_Q E Z_Q^2/T\); choose \(C'\) to retain mean at least \(ca_R\). Cauchy–Schwarz gives probability at least \(c a_R^2/[J_RD(R,g)]\) that the truncated sum is at least \(c'a_R\). At least \(c'a_R/T\) coarse cells then contain two opposite-color sites in the same fine cell. Choose the largest of a fixed number of grid classes spaced by at least \(s\) and take one pair per cell. This proves (C3). The cell second-moment organization is adapted from [the source-plus-vacuum construction, (6)–(7)][GAP].

In the square-marginal regime (T3) gives \(\ell_R\ge R^{3/2-o(1)}\) in this source-free window. All quantities \(D(R,g)\), \(J_R\) are at most \(R^{o(1)}\) for \(g\le c_0R\), by the two-point estimates and Cauchy–Schwarz. Formula (C3) then gives at least subpower probability for a nonempty report; its explicit threshold specifies when it also supplies several separated cells. The factor \(D(R,g)\) includes the bubble from distances between \(g\) and \(R\). A slowly divergent outer bubble can still drive the probability lower bound to zero. The conditional Binder criterion needs a uniform positive probability.

[GAP]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/magnetic-backbone-gap.md
