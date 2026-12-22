# Recovery of a many-contact FK bridge on the physical port tables

A single critical FK cluster can visit \(b^{1/4-o(1)}\) marked sites on each of two separated source paths with probability bounded below. On those same reports the probability that the recovered ordinary vacuum current connects **any** red marked site to **any** blue marked site is at most \(b^{-1+o(1)}\) on the square-marginal branch. Even replacing the blue table by a whole augmented source component inside a separated bulk window gives at most \(R^{-1/2+o(1)}\). This identifies the loss in transferring the recent FK bridge to the original four compact magnetic sources.

## Finite-volume estimate

Set \(f_i(x)=f_{i,R}(x)\) for the four fixed compact profiles at scale \(R\). Use a finite free host \(H\) at \(\beta_c\) and the original two independent pairs with source weights \(f_1(a)f_3(c)G_H(a,c)\) and \(f_2(b)f_4(d)G_H(b,d)\), each divided by its own sum. Let \(\mathcal S\) contain the source records and any auxiliary blue vacuum independent of the next draw. Pick finite vertex tables \(P_1,P_2\) jointly from \(\mathcal S\). Independently sample a free Ising FK configuration \(\omega\) on \(H\). Conditional on \(\omega\), draw its uniform even subgraph \(\eta\), and retain each FK-open edge additionally with probability \(r=\tanh(\beta_c/2)\), independently. The union \(v\) of the retained edges and \(\eta\) has the support law of one ordinary sourceless current. Conditional on \(\eta\), an even edge is FK-open with probability \(t=\tanh\beta_c\), independently, and \(tr=1-\operatorname{sech}\beta_c\) is its positive-even current probability. The same coupling with retention \(t\) in place of \(r\) gives the stronger one-parity relay \(Q=\eta\cup\operatorname{Ber}(t^2)\) of [the source-transfer estimate](backbone-source-transfer.md).

For \(D=v\) or \(Q\) let \(Z_D\) count ordered pairs in \(P_1\times P_2\) whose sites lie in the same \(D\)-component. Paths can use the whole host. Both supports are dominated by the union of two independent ordinary vacuum currents. For \(v\) simply add another vacuum. For \(Q\), write each vacuum as its parity plus an independent \(1-\operatorname{sech}\beta_c\) floor. Their two floors together have density \(t^2\), so adding the second parity gives the domination. The switching lemma gives the double-vacuum connection probability exactly \(G_H(x,y)^2\). Therefore
\[
 E[Z_D\mid\mathcal S]\le B(\mathcal S),
 \qquad B(\mathcal S)=\sum_{x\in P_1,\,y\in P_2}G_H(x,y)^2 .
 \tag{FR1}
\]
For any event \(E\) of original probability \(p>0\) read from the sources and FK graph, and any FK cluster \(C_*\) selected on \(E\),
\[
 \Pr(Z_D>0\mid E)\le \frac{E B}{p},\qquad
 E\!\left[\frac{Z_D(C_*)}{|C_*\cap P_1|\,|C_*\cap P_2|}
                   \,\middle|\, E\right]\le\frac{E B}{p\,g_1g_2}
 \tag{FR2}
\]
when the two marked contact counts are at least \(g_i>0\) on \(E\). Here \(Z_D(C_*)\) counts surviving ordered pairs in that cluster. Both inequalities use \(E[Z_D{\bf1}_E]\le E Z_D\). The second quantity is the success probability for one uniformly sampled pair of the observed contacts. The indicators and conditional denominators are kept under the ordinary source–FK law. Selecting a cluster, winning cell or subset of its contacts afterwards is covered by the full, source-selected tables.

## Two choices of shore

For two path sections of diameter \(O(b)\) separated by at least \(c b\), take \(O(b)\) actual first stations from each native path. The two coordinate directions and the sections may be chosen from the joint source records. Suppose the cross-table correlations are bounded above by \(Cq_b\). Then
\[
 E B\le Cb^2q_b^2.                                                   \tag{FR3}
\]
Under the two-point and short-distance hypotheses of [the FK bridge, (1) and (2)][FK], its ordinary event \(E\) has \(p\ge p_*>0\) with \(g_1,g_2\ge c bq_b/\pi(b)\), up to rounding, whenever this quantity tends to infinity. Here \(\pi(b)\) is the source's wired one-arm upper bound at a fixed fraction of \(b\). For instance, take path sections at two macroscopically separated starting windows for \(b=R\). The fixed window radii and the chamber size for each section can be chosen small relative to the window separation and the distance to its partner. The four endpoint weights and both partners are preserved. On the square-marginal branch \(q_b=b^{-3/2+o(1)}\). Equations (FR2)–(FR3) give conditional probability \(O(b^2q_b^2)=b^{-1+o(1)}\) for even one surviving pair, and \(O(\pi(b)^2)\) for a uniform FK contact pair. The latter uses both observed contact counts without size-biasing the report.

For the asymmetric bridge [in (11)][FK], the red table has at most \(CR\) sites and \(P_2=K_2\cap W_2\), where \(K_2\) is the complete blue source component after adjoining its own independent vacuum. The bulk \(W_2\) lies at distance \(\asymp R\) from the red table and blue source windows. Use the original bulk one-visit estimate \(E|P_2|\le C u_R\), \(u_R=R^3h_R\), and the cross-table bound \(G_H(x,y)\le C h_R\). In the ordinary joint law, before conditioning on the FK bridge,
\[
 E B\le C R u_R h_R^2=C R^4h_R^3 .                                \tag{FR4}
\]
Equation (11) supplies a joint event of probability at least \(p_*\) with \(g_1\ge cR h_R/\pi(R)\), \(g_2\ge c u_R h_R/\pi(R)\). Divide (FR4) by this joint probability. This gives \(R^{-1/2+o(1)}\) for any surviving pair at \(h_R=R^{-3/2+o(1)}\), and \(O(\pi(R)^2)\) for a uniformly sampled contact pair. A uniform recovery upper bound conditional on each realization of \(K_2\) would need its actual size in (FR1).

## Conditional parity and missing bonds

Both estimates also constrain the *typical* FK realization on its positive-probability bridge event. Take \(D=v\) and write \(e=E B/p\). After revealing \(\eta\), let \(L\) be the minimum number of edges outside \(\eta\) used by an FK-open path from \(P_1\) to \(P_2\), with \(L=\infty\) when there is no FK path. The minimizing path can leave both marked regions. Conditional on the sources, \(\omega\) and \(\eta\), that path survives with probability at least \(r^L\). For \(0<e<1\) and \(0<\delta<1\),
\[
 \Pr\!\left(L\le\frac{(1-\delta)\log(1/e)}{|\log r|}\ \middle|\ E\right)
 \le e^\delta .                                                       \tag{FR5}
\]
The lower bound for the number of required positive-even edges is consequently \((1-\delta)(1+o(1))\log b/|\log r|\) for the two path tables, and \((1-\delta)(1/2+o(1))\log R/|\log r|\) for the enlarged blue shore. These bounds use the two-point kernel and the actual bridge probability. They require no rate for decay of the fourth deficit.

For the complementary reveal order expose the independent \(r\)-floor \(J\subset\omega\) first. Contract its physical components, denote the multigraph by \(G=\omega/J\), and take \(A,B'\) to be the images of the two port tables. If they overlap, the current already joins. Otherwise, for the mod-two cycle space \(\mathcal C\) set
\[
 \nu=\dim\mathcal C(G)-
       \dim\!\left(\mathcal C(G-A)+\mathcal C(G-B')\right).
\]
The projected parity is uniform on \(\mathcal C(G)\), since every extension within \(J\) has the same number of choices. Conditional on the contracted graph and the tables (equivalently for this calculation, on \(\mathcal S,\omega,J\)), let \(X,Y\) be its parity on all edges incident to \(A,B'\) respectively. The conditional Shannon mutual information in bits is exactly \(\nu\). Indeed the kernels of the two trace maps are \(\mathcal C(G-A)\) and \(\mathcal C(G-B')\), and the joint kernel is their intersection. Uniformity on the joint image gives
\[
 \|\mathcal L(X,Y)-\mathcal L(X)\otimes\mathcal L(Y)\|_{\rm TV}
    =1-2^{-\nu}.
\]
Every parity having no component touching both shores belongs to the sum of the two deletion spaces, by decomposing it into its components. Hence this total variation is bounded by the conditional joining probability, as in [the FK cycle criterion, (12)–(16)][FK]. After averaging,
\[
 \Pr\!\left(A\cap B'\ne\varnothing\ \text{or}\
         [A\cap B'=\varnothing,\ \nu>0]\ \middle|\ E\right)\le 2e.    \tag{FR6}
\]
Thus on almost every one of these many-contact bridge reports, after the independent floor is exposed, the two incident-edge parity traces have an exact product law. Mixing over the exposed graph can introduce dependence. Zero rank also permits successful parity configurations.

## Multiple cells at a Yukawa scale

On the positive-mass Yukawa tangent branch, the [common-cell construction][CELL] and [local FK bridge construction][FK] supply \(m\asymp M\) source-selected candidate cells with \(b=\lfloor R/M\rfloor\) on an event of original probability bounded below. Truncate the list to \(\lfloor cM\rfloor\) cells before inspecting \(\omega\), leaving it empty when the sources fail. The candidates can be retained from a sufficiently spaced grid class with a \(c b\) buffer between the enlarged boxes. Each contains two separated \(O(b)\)-site tables as in (FR3). With positive joint probability a positive fraction of the cells have a many-contact FK bridge. Indeed each fixed selected cell already has the uniform lower probability from the local free box. The expected number of successes is therefore at least a constant times the deterministic list length, which proves the claim.

For connections between marks of the **same** candidate cell, summing (FR1) gives \(CM b^2q_b^2\) for the probability of even one recovery anywhere on the list. For connections also allowed between different cells, if the correlations for **all** cross-table separations are bounded above by \(Cq_b\), the bound becomes \(CM^2 b^2q_b^2\). Here the extra bound follows from the \(c b\) buffer and the axial monotonicity upper envelope \(q(c' b)\le Cq_b\) on the stated Yukawa sequence. The relay may traverse edges outside every displayed box. Both estimates persist after division by the positive probability of the multi-cell FK event.

Take finite free exhaustion at each fixed \(R,M\), then \(R\to\infty\) with \(M\) fixed in the Yukawa comparisons. For the crossed-cell envelope only fixed factors of \(b\) are required. The local FK supply uses the short-distance domination and ordered limits specified in [its proof][FK]. On a sufficiently slow diagonal \(M\to\infty\) one may additionally impose \(M=R^{o(1)}\). If \(h_R=R^{-3/2+o(1)}\), \(q_b\asymp M h_R\), both recovery bounds are \(R^{-1+o(1)}\). The finite-host upper estimates use \(G_H(x,y)\le G_c(x-y)\). The supplied positive probabilities use fixed-scale exhaustion. All conclusions concern an independent neutral connector with endpoints in the specified tables. Unrestricted contacts on the native paths, closer opposite-color sites, and alternating source and vacuum components are still available to a proof of non-Gaussianity.

[FK]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/magnetic-path-connector.md
[CELL]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/yukawa-bare-root-box.md
