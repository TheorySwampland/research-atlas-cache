# A near approach of two native backbones and the fourth cumulant

Work at zero field and the exact nearest-neighbor critical coupling on \(\mathbb Z^3\). Put \(G(z)=\langle\sigma_0\sigma_z\rangle\), \(q(t)=G(\lfloor t\rfloor e_1)\), \(B_t=\sum_{Q_t}G(z)^2\), \(\bar h_R=R^{-3}\sum_{Q_R}G\), and \(J_R=R^3\bar h_R^2\). Here \(\bar h_R\) is the mean two-point function of the cited cache. Use its four separated endpoint windows, original two-point sampling law for each pair, independent sourced currents, fixed deterministic backbone orders, and a working box with a fixed macroscopic margin from the endpoints. Assume the exterior magnetic legs are comparable to \(\bar h_R\) as in the cache. Write \(d_R(F)=-\kappa_4(\Phi_R(F))/\operatorname{Var}(\Phi_R(F))^2\) for the broad nonnegative profile covering this geometry. Fixed window normalizations may change constants below.

Suppose \(G(z)=(1+|z|)^{-3/2+o(1)}\) on the remaining square-marginal branch. On the original, unconditioned pair of backbones suppose that with probability at least \(\rho>0\), at least \(\zeta M\) distinct cells separated by \(cR/M\) each contain a red site and a blue site within \(g\) lattice spacings in the central working region. Here \(\zeta>0\) is fixed, \(M\to\infty\), \(M=R^{o(1)}\), and \(4\le g\le M^{A}\) for fixed \(A\). Distances in this note are in the maximum norm unless specified.

Fix \(\epsilon>0\), set \(L=\lceil C_\epsilon(1+g)^{1+\epsilon}\rceil\), \(\mathcal B=1+B_{C_1L}\), and
\[
 H=C_{\rho,\zeta,\epsilon}\mathcal B
       [1+\log_+(J_R(1+L)^3/M)].
\]
Then the two original sourced currents satisfy
\[
 d_R(F)\ \ge\ c_{\rho,\zeta,\epsilon}
       \min\!\left\{1,\frac{M g^2q(C_2g)^2}
           {H^2\,\min\{H,g\mathcal B\}^{\,2}}\right\}.                 \tag{G1}
\]
In particular \(g=M^{\alpha+o(1)}\), \(\log(2+J_R)\le M^{\lambda+o(1)}\), with fixed \(\alpha>0,\lambda\ge0\), give a uniform lower bound if
\[
             \alpha+2\lambda+2\min\{\alpha,\lambda\}<1.              \tag{G2}
\]
At \(\alpha=1/4,\lambda=1/8\) the new exponent is \(3/4\), whereas the previous sufficient condition \(\alpha+12\lambda<1\) gives \(7/4\). The earlier rate-independent criterion \(\alpha<1/6\) also leaves this example open. Both exponent comparisons require the stated near-approach supply on the same sequence. The ordinary FK contact theorem and qualitative Yukawa convergence currently furnish different estimates. In particular a separation of order \(R/T(M)\) for each fixed refinement \(T(M)\) does not imply \(g=M^\alpha\) after a slow diagonal choice. [Upstream near-approach theorem, (12)–(15)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/magnetic-backbone-gap.md)

## An exponential estimate on the native path

Start in a finite free box. The backbone of a current with sources \(a,b\) has unnormalized weight summing to \(G_\Lambda(a,b)\). On the event that \(v_0,\ldots,v_k\) each lie on it, cut at first visits in their observed order. The stopped prefix ending at the next new mark is a backbone to that mark in the remaining graph. Its continuation has the successive queried edges removed. Summing the last segment first and bounding its two-point function by the full free function, then doing the same for each prefix, bounds the original unnormalized visitation weight by
\[
 \sum_{\pi\in S_{k+1}}
 G(a-v_{\pi(0)})\!
 \prod_{i=1}^kG(v_{\pi(i-1)}-v_{\pi(i)})
 G(v_{\pi(k)}-b).                                                     \tag{G3}
\]
For repeated labels, group equal sites consecutively in a permutation compatible with the first visits to distinct sites. The inserted diagonal factors are one. The construction also allows the path to revisit an unmarked vertex. The inequality uses monotonicity of the summed two-point functions in the available edges. Individual path weights may behave differently under deletion. [Backbone expansion, (5.13), (5.16), (5.18)](https://arxiv.org/html/2510.23423v2#S5.SS2)

Let \(u\) be in the working region and set \(S_u=\sum_{w\in\Gamma\cap Q_{C_0 L}(u)}G(u-w)\). In (G3) mark \(u,w_1,\ldots,w_k\). The two exterior legs and the source normalizer contribute at most \(C\bar h_R\). For fixed endpoints, this follows from upper bounds for the two legs and the lower bound on \(G_\Lambda(a,b)\) after exhaustion at fixed \(R\). Equivalently sum against the two original profiles before dividing by their two-point integral. In a given order, sum the \(w\)'s from either outside end of the chain toward \(u\). Each step costs at most
\[
 \sum_{w\in Q_{C_0L}(u)}G(u-w)G(w-z)\le B_{C_1L}
\]
by Cauchy–Schwarz for \(z\) in that cube. An exterior leg was already bounded, so each removed vertex has exactly one remaining chain factor. Thus
\[
 E[\mathbf1_{\{u\in\Gamma\}} S_u^k]
       \le C\bar h_R(k+1)!\mathcal B^k,\qquad
 P(u\in\Gamma,\ S_u>t)\le C\bar h_R e^{-ct/\mathcal B}.              \tag{G4}
\]
The exponential moment follows by summing \((k+1)c^k\) for \(0<c<1\). This argument uses the **ordered native backbone**. The larger sourced-plus-vacuum cluster used for the earlier estimate has a different multivisit bound. The corresponding tagged-site exponential estimate for a full-window source profile was already obtained in the [magnetic backbone mass budget, (3)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/magnetic-backbone-mass-budget.md). Here it is localized to a near approach of two independently sampled paths.

Independence of the original colors and the one-visit case of (G3) bound the probability that the other backbone comes within \(C_0L\) of \(u\) by \(C(1+L)^3\bar h_R\). Summing over the working box gives the following expected number of bad sites of either color:
\[
 C J_R(1+L)^3 e^{-cH/\mathcal B}.                                    \tag{G5}
\]
All post-selection of near pairs is still allowed. Choose at most \(\lceil\zeta M\rceil\) candidate cells per successful report. In each center a cube \(V_j\) of half-width \(L\) at the chosen red site. Write \(P_{ij}=\Gamma_i\cap V_j\) and \(K_{ij}=\max_{z\in P_{ij}}\sum_{w\in P_{ij}}G(z-w)\). A bad cell with \(K_{ij}>H\) contains a bad site charged in (G5) within \(C_0L\) of the other color. Distinct cells charge distinct sites. By the choice of \(H\) and Markov's inequality, at least \(c\zeta M\) cells with both \(K_{ij}\le H\) remain with probability at least \(\rho/2\), for all sufficiently large \(R\).

## Two operator bounds for the boundary transfer

In a retained cube choose \(X_i\subset P_i\) of order \(g\) on distinct levels of a signed lattice coordinate. For each color follow its backbone from the near pair toward its endpoint until the first exit of a cube of radius \(g\) centered on that color's site. Select one first passage on each level up to the coordinate displacement \(g\) attained on exit. The two coordinates may differ. Both lists lie within distance \(3g+3\) of the red center. The six-face free-box estimate in the upstream proof gives \(G_V(x,y)\ge c_\epsilon q(C_2g)\) for \(x\in X_1,y\in X_2\), by subtracting \(O(q(cL))\) from the full-lattice lower bound. For bounded \(g\) a fixed larger free cube suffices.

Put \(D_V=V-P_1-P_2\) and let \(A_i\) be the external vertex neighbors of \(P_i\) in \(D_V\). The two Simon–Lieb cuts from upstream (8) bound the unpunctured cross matrix entrywise by \(U_1 G_{D_V}|_{A_1,A_2}U_2^{\mathsf T}\), where
\[
 U_i(x,v)=\beta_c\sum_{z\in P_i:\,z\sim v}G_V(x,z).
\]
The full set \(P_i\) occurs in the puncture and the boundary coefficients. Only the input rows are restricted. By bounded degree the maximum row sum of \(U_i\) is at most \(C K_i\). The maximum column sum is at most \(C\), since for every \(z\)
\[
 \sum_{x\in X_i}G_V(x,z)\le 1+2\sum_{t\ge0}q(t)<\infty .
\]
Indeed \(G(x-z)\le q(|x-z|_\infty)\) by axis comparison, and the selected sites have distinct coordinate levels; at most two correspond to each absolute coordinate displacement from \(z\). Schur's bound yields \(\|U_i\|^2\le C K_i\). Also the bounded degree and Cauchy–Schwarz give
\[
 \|U_i\|^2\le\|U_i\|_{\rm HS}^2
 \le C\sum_{x\in X_i,z\in P_i}G_V(x,z)^2
 \le Cg\mathcal B .
\]
Consequently the squared Hilbert–Schmidt norm of the punctured cross block is at least
\[
 \frac{\sum_{x\in X_1,y\in X_2}G_V(x,y)^2}
 {C\,\min(K_1,g\mathcal B)\min(K_2,g\mathcal B)}.                    \tag{G6}
\]
All entries are nonnegative. The numerator is at least \(c g^2 q(C_2g)^2\).

For clarity, the remaining two factors of \(H\) in (G1) are the within-shore normalizations of the actual completion. Conditional on the native backbones, use their common vertex-deleted domain \(D\) and the double-vacuum connection between its external neighbor sets. Upstream (1)–(2) bound the chance \(p_\Gamma\) of joining the two original sourced currents below by \(c\min(1,\|C_0\|_{\rm HS}^2/(\|A_0\|\|B_0\|))\) for the weighted cross and same-shore blocks of \(G_D\). Within cell \(j\) take vertex weight \(1/(C K_{ij})\) on each shore. Assigning each external neighbor to one adjacent site on its backbone, the nearest-neighbor GKS comparison bounds that cell's same-shore block by operator norm one. Its total weight is at most \(C/q(6L+6)\), since \(K_{ij}\ge |P_{ij}| q(6L+6)\) and \(|A_i|\le6|P_i|\). Between cells separated by \(s_0\asymp R/M\), the full-lattice kernel is at most \(q(\lfloor s_0\rfloor)\); both global same-shore norms are at most \(1+C M q(\lfloor s_0\rfloor)/q(6L+6)=1+o(1)\). By free-domain monotonicity \(G_D\ge G_{D_{V_j}}\) on each cross block. Sum their weighted squares in (G6), then average the retained reports. If the paths are ever at graph distance at most three the upstream short-connection bound already gives \(p_\Gamma\ge c\). In both cases the original four-terminal switching comparison \(E p_\Gamma\le C d_R(F)\) proves (G1). This uses one conditional completion for the full report; it assumes no independence among cell connections. All comparisons can be made in finite free volumes and exhausted at each fixed \(R\) before taking the scale sequence.

Finally \(\mathcal B=M^{o(1)}\), \(H\le M^{\lambda+o(1)}\) and \(g^2 q(C_2g)^2=M^{-\alpha+o(1)}\). Substitution yields (G2). Establishing a positive frequency of these absolute lattice-scale approaches for the same two paths on critical radii remains the missing probabilistic input.
