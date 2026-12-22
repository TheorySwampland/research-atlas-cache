# Scale sums for two prescribed visit orders

Fix \(n=k+1\) labeled sites and two permutations \(\pi,\sigma\) of their labels. Join consecutive labels along each order to form a multigraph \(H\) with \(2k\) edges, counting multiplicities. Anchor one label at the origin. Write \(q(t)=G(te_1)\), \(g_D(z)=G(z)\mathbf1_{\{|z|_\infty\le D\}}\), \(B_D=\sum g_D^2\), \(N=\lfloor\log_2D\rfloor\), and set
\[
 a_0=1,\qquad a_j=2^{3j}q(2^j)^2\quad(1\le j\le N).
\]
The finite-radius magnetic diagram is \(S_D(H)=\sum_{\mathbf y}\prod_{uv\in H}g_D(y_u-y_v)\), with one sum for each unanchored label. All constants below can depend on \(k\). Only the axial comparison \(q(|z|_1)\le G(z)\le q(|z|_\infty)\) and monotonicity of \(q\) are needed. In particular \(\sum_{j=0}^N a_j\asymp B_D\). For the upper bound on individual \(a_j\) use a smaller disjoint shell of radius \(2^j/8\) on which \(G\ge q(2^j)\). For the opposite comparison sum the axial upper envelope on each dyadic shell of the ball.

## Finite-radius formula

Give a spanning tree of the complete labeled graph a total ordering of its \(k\) edges. Start with singleton components and add those tree edges in order. At merge \(i\), \(w_i\) edges of \(H\) join the two merging components, counting repeated edges. Define \(W_i=\sum_{t\le i}w_t\), \(d_i=2i-W_i\), \(d_0=d_k=0\). Then
\[
 S_D(H)\asymp_k
 \max_{\text{ordered trees}}\ 
 \sum_{0\le j_1\le\cdots\le j_k\le N}
   \prod_{i=1}^k a_{j_i}^{w_i/2}\,
   2^{-\frac32\sum_{i=1}^{k-1}d_i(j_{i+1}-j_i)} .                 \tag{V1}
\]
The integers \(d_i\) are nonnegative. Each of the two magnetic paths induces a forest on each current component \(A\), using at most \(|A|-1\) edges. Summing over components after \(i\) merges gives \(W_i\le2i\). Equality holds exactly when every current component is a consecutive interval of labels in **each** order.

For the upper bound choose a minimum spanning tree for the maximum-norm distances of the given positions. Rank its edges by increasing length and fix all ties. An edge of \(H\) first joined at merge \(i\) has length at least that of the \(i\)-th tree edge by the minimum bottleneck property. The tree-edge lengths are all at most \(D\) on the diagram support because the first magnetic path already connects every label using edges of length at most \(D\). Let \(2^{j_i}\) be the dyadic lower endpoint of that tree-edge length, counting lengths zero and one at index zero. For fixed tree and indices there are at most \(C_k\prod_i2^{3j_i}\) anchored configurations. Each of the \(w_i\) newly joined magnetic legs is bounded by \(q(2^{j_i})\) for \(j_i>0\), and by one for \(j_i=0\). Factoring the powers of \(2\) out of \(\prod_i2^{3j_i}q(2^{j_i})^{w_i}\) with the index-zero convention and summing by parts gives the summand in (V1). There are finitely many ranked labeled trees.

For the reverse inequality take **any** ranked tree and any listed indices. For a link at radius \(r=2^{j_i}\) choose its displacement independently from \(r/(8k)<|z|_\infty\le r/(4k)\). For the bounded number of low indices with \(r<16k\) choose the zero displacement. There are at least \(c_k r^3\) choices per link in either convention. For a pair first joined at merge \(i\) its tree route contains at most \(k\) links, all with \(\ell^1\) length at most \(3r/(4k)\). Thus its argument has \(\ell^1\) norm at most \(r\le D\), and its magnetic leg is at least \(q(r)\). When \(j_i=0\) both positions coincide and the leg is exactly one. The edge displacements bijectively determine all anchored positions. The disjoint annuli recover every high index from these positions. Ambiguity at the zero displacements costs at most \(C_k\). Summing proves the reverse inequality. This part counts the unrestricted deterministic magnetic diagram, for which coincident positions are allowed.

## Which gaps can be large

In a given ranked tree list the indices where \(d_i=0\), including \(k\) but omitting \(0\). Let \(m\) be the **maximum number** of these indices among all ranked trees. Put \(A=\sum_{j=0}^N a_j\), \(a_*=\max_j a_j\). Then
\[
 \frac{S_D(H)}{B_D^k}\le C_k\left(\frac{a_*}{B_D}\right)^{k-m}.
                                                                    \tag{V2}
\]
Indeed between successive zero indices there is a group of \(r\) consecutive links whose \(w_i\) sum to \(2r\). Weighted AM–GM bounds the corresponding product of \(a_{j_i}^{w_i/2}\) by a weighted mean of \(a_{j_i}^r\). Inside the group all \(d_i\ge1\), so for any distinguished \(j_i\) the other \(r-1\) gaps sum geometrically in both directions. Dropping constraints across groups bounds the group's charge by \(C_k\sum_j a_j^r\le C_k A\,a_*^{r-1}\). Multiplication and \(a_*\le A\asymp B_D\) give (V2).

If there is no common proper interval containing at least two labels, every intermediate nontrivial component incurs a strict deficit. Then \(m=1\) and (V1) gives the sharp unnormalized estimate
\[
                    S_D(H)\asymp_k\sum_{j=0}^N a_j^k.                \tag{V3}
\]
For the lower bound retain \(j_1=\cdots=j_k\) in (V1). For example the four-site orders \(1234,2413\) and \(1234,3142\) give six different edges, the complete graph \(K_4\). [Four actual visits and their Binder test](native-order-affinity.md#four-common-sites-in-incompatible-visit-orders)

More generally \(m=k\) exactly when the two orders admit a common successive splitting into binary intervals as in [the limiting order tensor](hierarchical-chain-contraction.md). If they do not, \(m\le k-2\). To see this, suppose some merge history has a single nonzero intermediate deficit at \(i\). The preceding and following component partitions are both made of common intervals. If merges \(i,i+1\) are disjoint then the intermediate blocks are already common intervals. Otherwise they form one final block from three earlier blocks. All three are intervals in both orders and partition the final common interval. Any two linear orders on three objects have some adjacent pair in common. Merge this pair first inside the block and the third next. This makes the entire history tight and contradicts incompatibility. Thus every incompatible pair pays at least two powers of \(a_*/B_D\) in (V2). For example, enumerating the merge recurrence over the 24 relative orders at four sites gives 22 with \(m=3\) and two with \(m=1\). At five sites the counts at \(m=1,2,4\) are \(6,24,90\), respectively.

For an explicit scalar example take \(q(r)\asymp r^{-3/2}(\log r)^\tau\), \(\tau\ge0\), at large \(r\). Then \(B_D\asymp (1+N)^{1+2\tau}\) and
\[
                  S_D(H)/B_D^k\asymp_k (1+N)^{m-k} .                \tag{V4}
\]
The upper bound follows from (V2). In a maximizing history choose a single index for each group between zeros, all in increasing order in the upper half of \([0,N]\). These \(c_k N^m\) or more choices have zero gap penalty in (V1) and each contributes at least \(c_k N^{2\tau k}\) for large \(N\). Constants in this example also depend on the comparison for \(q\). For four interlaced sites (V4) costs \((\log D)^{-2}\). The scalar profile here is an example, not an assumption on the physical critical exponent.

## Consequence for the original pair of currents

In a source-free observation slab of diameter \(D\asymp R\), let \(X_{\pi,\sigma}\) count ordered lists of \(k+1\) distinct sites whose first visits occur in the two prescribed orders in the two independent native backbones. If constants \(h_1,h_2\) bound the normalized exterior magnetic legs of each respective color, set \(J=R^3 h_1h_2\). Cut each backbone at those visits in its own order. Multiplication of the two ordered-chain upper bounds, followed by summation over the anchor in the slab, gives
\[
                 E X_{\pi,\sigma}\le C_k J S_D(H).                   \tag{V5}
\]
Thus for \(p=k-m>0\), if \(E X_{\pi,\sigma}/(J B_D^k)\ge\theta>0\) on infinitely many scales, (V2) requires \(a_j\ge c_k\theta^{1/p}B_D\) on one shell at each such scale. Since \(B_D\to\infty\), the chosen shell radii \(t=2^j\) tend to infinity. On each such radius the axial lower comparison gives \(t^{-3}(\sum_{Q_t}G)^2\ge c a_j\); the [fixed-probe inverse-bubble estimate, (2)][BUB] then gives \(d_t(F)\ge c_{k,F}\theta^{1/p}\) on that sequence. This finite-scale criterion concerns the actual two orders and can detect a deficit at a smaller radius than the observation window. A critical-lattice lower bound on such interlaced visits at the required normalization is still missing. Even a positive probability of an ordinary meeting gives no four-order lower bound by itself.

[BUB]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md
