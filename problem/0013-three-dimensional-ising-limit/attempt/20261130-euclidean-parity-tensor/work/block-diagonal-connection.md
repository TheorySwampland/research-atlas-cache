# A block-diagonal connection witness with the actual intercell kernel

Continue [G1–G6](backbone-gap-transfer.md) at the exact critical coupling, in the same four-source law and with the same broad positive probe \(F\). The new point is that connections in different cells should be summed as random witnesses, rather than putting all the intercell magnetic correlations into two global operator norms. The four-cycle estimate then charges the square of the intercell kernel. It also permits local normalization by the actual row sums instead of a cell-wide maximum.

## Finite-volume estimate

Freeze the two ordinary ordered backbones. If their graph distance is at most three, the original completion gives a fixed positive conditional joining probability. Otherwise let \(D\) be their common vertex-deleted domain and take vertex-disjoint cubes \(V_j\) with external neighbor sets \(A_j,B_j\) of the two paths inside \(V_j\). The sets are those of the local common deletion, and are subsets of the corresponding full-domain neighbor sets. Use exactly the conditional double-vacuum comparison (1) in [the upstream backbone-gap proof][BG]; thus a connection in the common free domain \(D\) between either of the two full neighbor sets costs only a fixed factor in the original joining probability \(p_\Gamma\). All cubes and weights below may depend on the frozen paths, before drawing the two residual vacua. No local resampling of a source path is used.

Write \(G_D\) for the free two-point function. Give each \(A_j,B_j\) nonnegative weights \(\alpha_j,\beta_j\) such that
\[
 \|\sqrt{\alpha_j}G_D|_{A_j,A_j}\sqrt{\alpha_j}\|\le1,\qquad
 \|\sqrt{\beta_j}G_D|_{B_j,B_j}\sqrt{\beta_j}\|\le1.
\]
Here diagonal multiplication by the indicated weights is understood. Put
\[
 U_j=\sum_{u\in A_j}\alpha_j(u),\quad W_j=\sum_{v\in B_j}\beta_j(v),
 \quad a_j=\sqrt{U_jW_j},\quad
 s_j=\sum_{u,v}\alpha_j(u)\beta_j(v)G_D(u,v)^2,\quad S=\sum_j s_j.
\]
Let \(b_{jk}\) upper-bound the *full-lattice* two-point function between any two sites of \(V_j,V_k\); no deleted-domain lower estimate is assumed. Then, with zero right hand side when \(S=0\),
\[
 \boxed{p_\Gamma\ge c\,\frac{S^2}
 {S^2+S+\displaystyle\sum_{j\ne k}b_{jk}^2a_ja_k\sqrt{s_js_k}
           +\displaystyle\sum_{j\ne k}b_{jk}^4 a_j^2 a_k^2}.}          \tag{D1}
\]
All sums use ordered cell pairs. For example, the third term is at most \(S\max_j\sum_{k\ne j} b_{jk}^2a_ja_k\). There is no global same-shore operator norm in (D1).

**Proof.** In one pair of independent free sourceless currents on \(D\), let
\(X_j=\sum_{u,v}\alpha_j(u)\beta_j(v)\mathbf1_{\{u\leftrightarrow v\}}\), with the sum restricted to the \(j\)-th cell. Switching gives \(EX_j=s_j\). The distinct-component term in \(E X_jX_k\) is at most \(s_js_k\), including when \(j=k\): reveal the complete first component and use the free two-point function in its complement for the second pair. The four-label same-component term is at most a universal constant times the sum of the three cyclic products of four two-point functions. This is the nonnegative four-cycle upper bound from [the upstream four-label estimate, (3)][FOUR], also used in (2) of [BG]. It permits repeated labels, with \(G_D(u,u)=1\). For \(j=k\), summing the alternating cycle gives at most \(s_j^2\); the other cycles give at most \(s_j\) by the two local operator bounds (trace of the cross block times the two same-shore blocks). For \(j\ne k\) the cycles containing the two within-cell legs are bounded by
\[
 b_{jk}^2\Big(\sum_{A_j,B_j}\alpha_j\beta_jG_D(u,v)\Big)
          \Big(\sum_{A_k,B_k}\alpha_k\beta_kG_D(u,v)\Big)
 \le b_{jk}^2a_ja_k\sqrt{s_js_k}.
\]
The cycle with all four legs between the cells is bounded by \(b_{jk}^4 U_jW_jU_kW_k\). Summing gives the denominator of (D1) up to a fixed factor. Cauchy–Schwarz for \(X=\sum_j X_j\) proves a lower bound for \(P(X>0)\). This event actually joins the two neighbor sets; the frozen-path comparison returns it to \(p_\Gamma\). This computation keeps the same whole-domain pair of currents for all the cells.

## Sitewise normalization of the transfer

There is an additional local option for the numerator in (D1). Fix one cube \(V\), put \(P_i=\Gamma_i\cap V\), and let \(A_i\) be the corresponding local outside-neighbor sets in \(V-P_1-P_2\). Take \(X_i\subset P_i\) on distinct levels of a signed coordinate (the coordinates of the two lists may differ). Define
\[
 r_i(u)=\sum_{v\in A_i}G(u-v),\quad
 \alpha_i(u)=r_i(u)^{-1},\quad
 U_i(x,u)=\beta_c\sum_{z\in P_i:z\sim u}G_V(x,z),\quad
 T_i(x)=\sum_{u\in A_i}U_i(x,u)r_i(u).
\]
The local same-shore norm with these weights is at most one: the positive vector \(\sqrt{r_i}\) is an eigenvector of eigenvalue one for the corresponding full-lattice weighted matrix, which dominates the \(D\) matrix entrywise. The double Simon–Lieb cut gives, with \(C=G_{V-P_1-P_2}|_{A_1,A_2}\),
\[
 G_V|_{X_1,X_2}\le U_1 C U_2^{\mathsf T}
\]
entrywise. For each column of \(U_i\), the sum over \(X_i\) is bounded by a constant, by the coordinate-level separation and the summability of \(\sum_{n\ge0}q(n)\) in the square-marginal case. For the matrix \(W_i=\operatorname{diag}(T_i^{-1/2})U_i\operatorname{diag}(r_i^{1/2})\), use positive Schur test vectors \(\sqrt{T_i}\) and \(\sqrt{r_i}\). The row test is an equality and the column test has the preceding constant bound. Thus \(\|W_i\|^2\le C\). Zero rows can be dropped: the cut inequality assigns them zero cross correlation. Nonnegativity, free-domain monotonicity, and the Hilbert–Schmidt inequality give
\[
 \boxed{s_j\ge c\sum_{x\in X_1,y\in X_2}
       \frac{G_{V_j}(x,y)^2}{T_1(x)T_2(y)}.}                           \tag{D2}
\]
The actual \(s_j\) in this formula uses the weights \(1/r_i\) and the *full* deleted domain \(D\). Also \(U_j,W_j\le C/q(6L+6)\) for cubes of half-width at most \(L\), since every within-shore pair has full-lattice magnetic leg at least \(c q(6L+6)\). This alternative does not pay a large row sum at a site unrelated to the chosen inputs through a maximum. It makes a weighted, rather than worst-case, geometric target available. The constant-weight G6 construction remains a separate option and gives \(s_j\ge c g^2q(Cg)^2/[H^2\min(H,g\mathcal B)^2]\) on retained good cells. Both constructions obey the same bound on total shore weights. No claim of a scale-uniform bound on the \(T_i\)'s is made.

## A polynomial-scale consequence

Assume the square-marginal pointwise envelope \(G(x)=(1+|x|)^{-3/2+o(1)}\) (in both directions), and the separated-window magnetic comparisons in G1. Suppose, on an ordinary source event of probability at least \(\rho>0\), one can select \(m\asymp R^\mu\) sites of near approach in cells with center separation at least \(s_0\asymp R^\sigma\), each approach at distance at most \(g\asymp R^\gamma\), with \(\mu,\sigma,\gamma>0\). All centers are in the fixed central working region. No subpower restriction on \(m\) is imposed in this statement. Assume
\[
             \mu>\gamma,\qquad \sigma>\gamma,\qquad
                         \mu+6\sigma>8\gamma.                        \tag{D3}
\]
Then \(d_R(F)\ge c>0\) on that sequence.

Indeed choose a fixed sufficiently small \(\epsilon>0\) and take \(L=\lceil C_\epsilon (1+g)^{1+\epsilon}\rceil=o(s_0)\). The local exponential native row-sum estimate (G3–G5) works without \(m=R^{o(1)}\): its only counting input is the expected number \(C J_R(1+L)^3\exp[-cH/\mathcal B]\) of bad sites near the opposite path. Select exactly a fixed multiple of \(R^\mu\) cells on the successful records, and choose \(H=C_{\rho}\mathcal B[1+\log_+(J_R(1+L)^3/m)]\). Since \(\mathcal B=1+B_{C_1L}=R^{o(1)}\), \(H=R^{o(1)}\). Markov leaves at least a fixed fraction of the cells with both local path row sums bounded by \(H\), on original probability at least \(\rho/2\). The short-distance branch, if present, is paid directly. Use the constant local weights and the coordinate-level lists of G6 on the retained cells, including the within-cell Schur normalization, but not its final global operator bound. The six-face free box estimate is valid with this \(L\); both paths have at least \(c g\) distinct projected input sites there. Consequently
\[
 s_j\ge R^{-\gamma-o(1)},\qquad S\ge R^{\mu-\gamma-o(1)},\qquad
 a_j\le R^{(3/2)\gamma(1+\epsilon)+o(1)} .
\]
The uniform power notation allows harmless constants and is only used on the stated sequence.

Order the other centers by distance to center \(j\). The \(k\)-th has distance at least \(c s_0 k^{1/3}\), by packing disjoint balls. Since \(L=o(s_0)\), for any sufficiently small fixed \(\delta>0\) this gives
\[
 \max_j\sum_{k\ne j}b_{jk}^2
 \le C_\delta s_0^{-3+2\delta}(1+m^{2\delta/3}),\qquad
 \max_j\sum_{k\ne j}b_{jk}^4\le C_\delta s_0^{-6+4\delta}.
\]
For the third denominator term of D1 the row sum \(\max_j\sum b_{jk}^2 a_j a_k=o(1)\), by \(\sigma>\gamma\) and sufficiently small \(\epsilon,\delta\). The last term divided by \(S^2\) is at most
\[
 R^{-\mu+8\gamma-6\sigma+6\gamma\epsilon+4\delta\sigma+o(1)}=o(1).
\]
Here the strict final inequality in D3 permits the choices of \(\epsilon,\delta\). The first condition gives \(S\to\infty\). D1 therefore yields a uniform conditional joining floor on the retained reports. Average with their original probability and apply switching with the same four positive source windows to obtain the fourth deficit floor. Everything can be proved in finite free hosts and exhausted at each fixed \(R\) before taking the sequence.

In the geometry of the common-cell route, \(m\asymp M=R^\mu\) and \(s_0\asymp R/M\). D3 becomes \(\mu>\gamma\), \(\mu+\gamma<1\), \(5\mu+8\gamma<6\). For example \((\mu,\gamma)=(0.48,0.44)\) is covered. Extending the earlier global-norm proof using the same packing estimate for the *unsquared* kernel would require \(\mu>\gamma\) and \(3\mu+4\gamma<3\) when the global row sums grow as a power; that sufficient test fails in this example. The improved estimate follows from summing actual within-cell connection witnesses, not from a change of source weighting.

**Remaining input.** The currently proved common-cell supply uses a slow diagonal in \(M\) and only supplies distance \(O(R/T(M))\) for an arbitrarily prescribed fixed refinement function, before the diagonal is taken. It does not supply the simultaneous polynomial rates of D3. No constant Binder floor follows from it yet. The finite formula D1 is applicable without polynomial parameters, and D2 can use the full observed potential distribution. A genuine next gain must lower-bound its numerator on the original measure or control the needed geometric approach rates; the FK many-contact event alone does not imply either condition.

[BG]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/magnetic-backbone-gap.md
[FOUR]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/plane-overlap-pressure.md
