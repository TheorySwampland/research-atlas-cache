# Local cycle space after the exterior parity is revealed

At the current Ising-cache head, a single ordinary FK cluster has a positive probability of visiting two ordinary source paths in many distinct sites under the hypotheses of [the magnetic path connector][MPC]. Its Eqs. (12)–(14) detect a genuine connection in the vacuum current obtained by coloring the FK graph whenever a global cycle-space quotient has positive dimension. Here is a local version with the boundary syndrome left in its original law. On disjoint boxes the costs add. A separate rank formula integrates the exterior parity exactly when a chosen neutral component has only a few independent boundary bits.

## Physical experiment

At fixed external sites take two independent original native \(ac\) and \(bd\) source paths. Independently sample the ordinary free FK graph \(\omega\) at the same \(\beta_c\), then sample a uniform binary even subgraph \(\eta\) on its open edges. Give each open edge an independent coin of parameter \(r=\tanh(\beta_c/2)\), writing \(J\) for the open coins. As in [MPC, Eq. (3)][MPC], \(\eta\cup J\) is the support of a single ordinary sourceless current. A component of this support meeting both source paths is a sufficient independent augmented-contact event. The earlier [fixed-endpoint comparison, Eq. (10)][FIXED] bounds its probability by \(2p-p^2\), where \(p\) is physical joining of the two original sourced currents at these sites. In particular half the auxiliary probability is a lower bound for physical joining. The relay of [the preceding comparison](backbone-source-transfer.md) can also use the independent second even-completion layer. The calculation here requires only this single vacuum.

Average these statements over the prescribed four windows with weight
\[
 \frac{\prod_{i=1}^4 f_{i,R}(x_i)G_\Gamma(a,c)G_\Gamma(b,d)}
      {C_{13,\Gamma,R}C_{24,\Gamma,R}} .
\tag{LQ1}
\]
For the stronger target consisting of a complete independent augmented blue source component, [MPC, Eq. (10)][MPC] gives the corresponding bounded-layer comparison with its indicated constant. All statements below are finite-graph statements, with the geometry and all coins sampled before observing \(\eta\). Local boxes, and sites from the two physical targets inside each box, may be chosen from those observations. The boxes have disjoint vertex sets. The source path edges themselves are used only to identify marked sites and to return to the physical joining event.

## The local affine calculation

In a box take its internal FK open edges, and contract the connected components of its **internal** \(J\)-edges. Denote the resulting physical multigraph by \(G\). An exterior edge touching the box has a marked incident vertex in this quotient. Call the set of such vertices \(L\). Conditional on all FK data, coins, and the exterior parity outside the chosen boxes, the remaining parity on \(G\) is uniform over
\(\mathcal C_T(G)=\{z:\partial z=T\}\), for a syndrome \(T\subseteq L\). The syndrome at a contracted vertex sums the outside odd incidences at all of its original vertices modulo two. This follows by taking the boundary of the uncontracted local restriction. Lifting a feasible quotient coloring across the contracted edges has the same number of solutions in every fiber, since its differences form the cycle space of those contracted edges. The local laws in vertex-disjoint boxes are conditionally independent. A local parity component meeting both targets gives a physical connection through \(\eta\cup J\), since paths crossing contracted vertices can be lifted inside actual positive bonds.

Let \(A,B\) be the local target vertex sets. An intersection after this contraction gives success with probability one. Otherwise form a bipartite multigraph \(H\) as in [MPC, Eq. (12)][MPC]. Its left vertices are the components of \(G-A\), its right vertices the components of \(G-B\). Each component of \(G-A-B\) provides one edge joining its containing left and right components. Each direct \(A,B\) edge provides an additional edge between the left component containing its \(B\) endpoint and the right component containing its \(A\) endpoint. Retain isolated vertices. Write \(c\) for cycle-space dimension. For any \(S\subseteq V(G)\), let \(H_S\) retain on the same bipartite vertex set only the neutral-component edges whose component meets \(S\). In particular, all direct \(A,B\) edges are omitted from \(H_S\). Put
\[
 d(S)=c(H)-c(H_S)\ge0 .
\tag{LQ2}
\]
For the actual exterior syndrome,
\[
 \Pr(\text{some local vacuum component meets both }A,B
          \mid \omega,J,\text{exterior parity})\ge 1-2^{-d(T)}.
\tag{LQ3}
\]
If the affine avoidance space below is empty, the probability is one. Formula (LQ3) also holds with \(d(L)\) in place of \(d(T)\). Its right hand side then depends only on the open graph, coins and marks. A neutral-component edge on a cycle of \(H\) gives \(d(T)\ge1\) as soon as that component contains no local odd boundary. The other neutral components may carry any feasible syndrome.

To prove (LQ3), let \(Z_X=\mathcal C(G-X)\) denote a binary cycle space, extended by zero. For fixed \(S\), define the edge space \(W_X=\{z\text{ supported on }G-X:\partial z\subseteq S\}\) and its boundary image \(D_X=\partial W_X\). If a configuration of boundary \(T\) has no component hitting both marks, distribute its components between graphs avoiding \(A\) and avoiding \(B\). Each part has boundary contained in \(T\). Therefore every avoidance configuration lies in
\(\mathcal C_T(G)\cap(W_A+W_B)\) with \(S=T\). The same inclusion works with any \(S\supseteq T\). Its affine consistency condition is \(T\in D_A+D_B\). When consistent, its direction inside the local cycle space is \((W_A+W_B)\cap \ker\partial\).

For an even sum \(z=x_A+x_B\) in this direction, the two boundaries agree. Taking their common value modulo \(D_{A\cup B}\) gives the exact isomorphism
\[
 \frac{(W_A+W_B)\cap\ker\partial}{Z_A+Z_B}
 \ \simeq\ \frac{D_A\cap D_B}{D_{A\cup B}} .
\tag{LQ4}
\]
Changing a decomposition adds a common chain in \(G-A-B\) to its two terms. This proves well-definedness. If the common boundary is realized by a chain in that overlap, subtracting the chain from both summands leaves two cycles. Every common boundary has independent lifts on the two sides, proving surjectivity.

The right side of (LQ4) is the cycle space of \(H_S\). To see this, record the parity of a common boundary on each component of \(G-A-B\). Such a boundary is supported only on \(S\setminus(A\cup B)\). The evenness constraints on the left and right components say precisely that the selected neutral-component edges form an even subgraph of \(H_S\). Conversely one can locate a single boundary site on each selected neutral component using any one of its \(S\)-sites. The resulting common boundary satisfies the left and right constraints. Zero neutral-component parities characterize \(D_{A\cup B}\). Finally, \(Z_A\cap Z_B=Z_{A\cup B}\), and subtracting their graphic cycle dimensions gives \(\dim\ker\partial-\dim(Z_A+Z_B)=c(H)\), including the direct physical edges. Thus the codimension of the affine avoidance space is exactly (LQ2). Uniformity proves (LQ3). This computes the mass of the entire affine space containing avoidance. Points inside that space can also physically join.

## Gluing to the full FK graph

For the vertex-disjoint boxes indexed by \(j\), their conditional independence gives
\[
 \Pr(\text{a local vacuum connection}\mid\omega,J,\text{exterior parity})
 \ \ge\ 1-2^{-\sum_j d_j(T_j)} .
\tag{LQ5}
\]
Use success one for a local target overlap or an inconsistent avoidance space. One can discard any unsuitable box while retaining its original probability. In particular,
\[
 \bar p_{\Gamma,R}\ge
 \tfrac12 E_{\rm original,\omega,J}\!\left[1-2^{-\sum_jd_j(L_j)}\right].
\tag{LQ6}
\]
Here and in (LQ5), a local connection is sufficient for the unrestricted auxiliary event.

There is a direct relation to the global cycle quotient. Suppose the two targets have disjoint images in the full contracted graph \(\omega/J\). Write \(\nu_{\rm glob}\) for the dimension in [MPC, Eq. (12)][MPC] using the complete target sets. Then
\[
 \nu_{\rm glob}\ \ge\ \sum_j d_j(L_j).
\tag{LQ7}
\]
A local cycle uses only internal edges outside \(J\), and is still a cycle upon the additional vertex identifications of the full contraction. These inclusions have disjoint edge coordinates. If a sum of such cycles belongs to the global sum of the spaces of cycles avoiding one or the other target, restrict both summands back to the physical uncontracted local edge coordinates (the edges outside the internal \(J\)). Each restriction avoids the respective local marks. Its possible divergences are supported on \(L_j\), since at any other local quotient vertex all incident edges and vertex identifications are already internal. Thus the local cycle in each box belongs to \((W_{A_j}+W_{B_j})\cap\ker\partial\) with \(S=L_j\). Choosing a linear complement to these spaces in each local cycle space gives independent classes in the global quotient. This proves (LQ7) even if exterior \(J\)-paths identify different boundary vertices. In particular a locally computed positive rank with this boundary correction survives arbitrary exterior wiring consistent with those exit sites.

## Integrating the actual boundary parity

Even when all potential exits could absorb a cycle, their actual parity can be charged before sampling the vacuum color. Given the geometry and coins, choose a neutral component \(C_i\) whose edge lies on a cycle of the local incidence graph. Define the linear map
\[
 F_i:\mathcal C(\omega)\longrightarrow\mathbb F_2^{V(C_i)},
 \qquad F_i(\eta)=T_j|_{V(C_i)} ,
\]
where \(T_j\) is the local syndrome computed from exterior edges of its box as above. The ordinary whole-graph vacuum parity is uniform on \(\mathcal C(\omega)\). Thus the flag \(F_i(\eta)=0\) costs exactly \(2^{-r_i}\), with \(r_i=\operatorname{rank}F_i\). For two flags their joint mass is \(2^{-r_{ii'}}\), where \(r_{ii'}=\operatorname{rank}(F_i,F_{i'})\).

These ranks also admit a component count. Contract only the internal \(J\)-edges of the selected boxes in the full open graph. Split its remaining edges into the union of the internal box graphs and the exterior graph. Make a second bipartite multigraph \(K\) with their respective connected components as vertices. Each interface site \(v\in\bigcup_j L_j\) supplies one edge \(e_v\) between its two components. An attainable joint syndrome has even intersection with every component on each side. Conversely this condition supplies separate internal and exterior chains having that same syndrome, which combine to a full even subgraph. All feasible syndromes therefore have equal mass, and their interface vectors are precisely the uniform cycle space of \(K\). For \(Y_i=\{e_v:v\in V(C_i)\cap L_j\}\), the projection of this space onto \(Y_i\) has kernel the cycle space of \(K-Y_i\). Consequently
\[
 r_i=c(K)-c(K-Y_i),\qquad
 r_{ii'}=c(K)-c(K-(Y_i\cup Y_{i'})).
\tag{LQ8a}
\]
In particular any interface site whose edge is a bridge of \(K\) has identically even syndrome. One may delete all such sites from \(L_j\) in the probability bounds (LQ3) and (LQ6).

Whenever a flag is true, (LQ3) supplies at least one half conditional success in its box. Every flag is measurable before the remaining local colorings in the disjoint boxes are drawn. Multiple candidates in the same box are allowed, since the following bound charges only existence of one true flag. For nonnegative geometry-measurable weights \(w_i\), Cauchy–Schwarz for the sum of flagged weights now gives
\[
 \bar p_{\Gamma,R}
 \ \ge\ \frac14 E_{\rm original,\omega,J}
 \frac{(\sum_i w_i\,2^{-r_i})^2}
      {\sum_{i,i'}w_iw_{i'}\,2^{-r_{ii'}}} .
\tag{LQ8}
\]
Use zero for an empty list or zero weights. The two factors of a half pay the local parity and the original source comparison. For example, a candidate with rank at most \(s\) on original unconditioned mass \(\delta\) gives a physical contribution of at least \(2^{-s-2}\delta\). Conditional flag correlations between boxes enter the denominator with their full joint weight.

With \(m\ge1\) candidates take \(w_i=2^{r_i}\). The ratio in (LQ8) equals \(m^2/\sum_{i,i'}2^{r_i+r_{i'}-r_{ii'}}\). If each \(r_i\le\log_2 m+C\) and each distinct pair has \(r_i+r_{i'}-r_{ii'}\le h\), the ratio is at least \(1/(2^C+2^h)\). Thus the many-box experiment can pay even a logarithmically increasing number of independent local boundary bits if the shared constraints between pairs have bounded dimension. For a single successful flag only one actual vacuum connection is required.

At fixed \(R\), (LQ6) and (LQ8) pass through the finite-free limsup of their right sides using the convergence of the physical spin fourth-deficit ratio. The inherited positive Wick fraction converts the result to the Binder probe. In the many-box Yukawa branch of [MPC, Eq. (5)][MPC], the additional input supplies positive mass for at least \(cM\) separated locally connected FK boxes with many actual sites on each source path. If \(\sum_jd_j(L_j)\ge1\), or if the flag ratio in (LQ8) stays positive, on a fixed positive fraction of those original reports, this would give the desired critical lower bound there. Under the entry assumptions of that branch and assumed vanishing defect, (LQ6) instead forces \(\Pr(\sum_j d_j(L_j)>0)=O(d_R)\). The same conclusion holds conditionally on any of its stated positive-probability FK bridge events. The flag test gives the corresponding \(O(2^s d_R)\) bound on the existence of a protected candidate of rank at most \(s\). No bound on either of those positive masses on the full critical lattice is currently established.

## Finite checks

An open lattice segment can meet target \(A\) at its first \(q\) vertices and target \(B\) at its final \(q\) vertices. Put \(\ell\) edges between the nearest marked sites and close all off-segment edges of this FK component. Its even subgraph is empty and a true vacuum connection requires all \(\ell\) intervening coins, so its conditional probability is exactly \(r^\ell\) for every \(q\). This gives arbitrarily many distinct contacts on each of two genuine path segments with an arbitrarily small conditional transfer probability. A critical lower bound must use how ordinary FK weights distribute the geometry of the reported bridges.

Take the four-cycle with opposite marked vertices \(a,b\), and let \(u,v\) be the two other vertices. Attach an exterior path from \(u\) to \(v\), disjoint from the square except at its endpoints, and take \(J\) empty in this conditional graph. The local incidence graph has two parallel neutral edges, while the exterior path merges the two neutral components in the global graph. Hence \(d(L)=\nu_{\rm glob}=0\). The parity on the exterior path is one fair bit. If it is zero, \(T=\varnothing\) and the local vacuum connects \(a,b\) with probability \(1/2\). If it is one, \(T=\{u,v\}\) and the local affine choices are the path through \(a\) and the path through \(b\). Neither joins both. Thus the actual conditional-on-geometry probability is \(1/4\), recovered exactly by the single flag and the local half. A zero global quotient can have a positive local contribution after the observed exterior parity is integrated.

For a path-length comparison, place two disjoint chains of \(N\ge2\) diamond blocks between the same opposite terminals, sharing only those terminals between chains. In each diamond the two short branches have the same endpoints. The two neutral interiors of these chains give a pair of parallel edges in the incidence graph. If all exterior exits lie on one chain, \(d(L)=1\), which supplies at least a half for every feasible exterior parity. In the graph with no exterior exits and \(J=\varnothing\), a specified simple terminal path chooses one branch in each of \(N\) diamonds. Conditional on the parity of through-flow in that chain, the internal diamond cycle bits are independent and fair. Each prescribed branch is entirely occupied with probability \(1/2\) in either through-flow sector, so the probability of retaining the specified route is \(2^{-N}\). The positive rank detects the unspecific terminal connection without paying for those branch choices. These finite conditional graphs isolate the effect of the estimate. The physical occurrence probability of comparable unprotected or protected geometry remains part of (LQ1).

[MPC]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/magnetic-path-connector.md
[FIXED]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md
