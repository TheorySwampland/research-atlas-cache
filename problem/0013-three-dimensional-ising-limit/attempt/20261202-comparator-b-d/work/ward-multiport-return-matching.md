# Multiport bridge comparison by disjoint return matchings

Fix the conditioned doubled-current split into exterior \(H\) and neutral interior \(K\) from the [two-port estimate](ward-neutral-two-port-transmission.md), now with any finite set \(U\) of genuine shared ports. The split must be chosen before sampling the optional edges used below. The exterior retains a forced magnetic path before removal of the forced query \(e\). Let \(B\) be the event that deleting \(e\) separates the magnetic sources in the exterior reference law \(P_H\). All queried edges lie outside the replaced neutral interior. This section treats a single forced bridge.

For an even set \(A\subseteq U\), write \(m_A=\mathbb E_K\prod_{i\in A}\sigma_i\), where the independent uniform colors are sampled on the isolated interior FK clusters. For a port partition \(\pi\), write \(E_A(\pi)\) for the assertion that \(A\) meets each block of \(\pi\) evenly. Set \(m_{\varnothing}=1\). The exact exterior tilt is
\[
 W_K(\pi)=2^{|U|-|\pi|}P_K(\sigma\text{ is constant on each block of }\pi)
          =\sum_{A\subseteq U}m_A{\bf1}_{E_A(\pi)}.
 \tag{1}
\]
The first expression follows from the FK component-count weight at gluing. If \(\alpha\) is the interior port partition, the conditional spin probability is \(2^{|\pi\vee\alpha|-|\alpha|}\). For the second expression, expand the equality indicators along a spanning tree in each exterior block. A tree's edge subsets correspond bijectively to the even vertex subsets via taking their odd-degree endpoints. In each block the factor of two per tree edge cancels.

On \(B\) let \(\pi^-\) be the exterior partition after removal of \(e\). The exact numerator for the bridge in the combined law is
\[
 N_K=P_H[{\bf1}_B(2W_K(\pi^-)-W_K(\pi))],\qquad
 Z_K=P_H[W_K(\pi)].
 \tag{2}
\]
Indeed, for a fixed interior partition \(\alpha\), the exterior split does not alter the gluing cycle rank unless the interior bypasses \(e\); in that case it lowers the rank by one. If one split side has no port the rank is unchanged and no bypass is possible. Thus the contribution is the full tilt if there is no bypass and zero if there is a bypass. No test-edge contraction is used in deciding that bridge. Define \(b=P_H(B)\) and \(b_K=N_K/Z_K\). The glue weight is increasing in the exterior support for any interior partition, so FK association and the monotone bridge event give \(0\le b_K\le b\) and \(Z_K\ge1\).

## Relative comparison without an exponential port-count constant

For two choices \(K,K'\), put \(\Delta m_A=m_A'-m_A\) and \(p_A=P_H(E_A(\pi))\). Then
\[
 |b_{K'}-b_K|\le 2b\sum_{\varnothing\ne A\subseteq U,\ |A|\ {\rm even}}
                   p_A|\Delta m_A| .
 \tag{3}
\]
To prove it, \(E_A(\pi^-)\subseteq E_A(\pi)\), so the absolute value of the coefficient of \(m_A\) in the bridge integrand is at most \({\bf1}_B{\bf1}_{E_A(\pi)}\). The event \(E_A(\pi)\) is increasing; FK therefore bounds the coefficient by \(bp_A\). The coefficient in the denominator is \(p_A\). Use the exact difference \((N_{K'}-N_K-b_K(Z_{K'}-Z_K))/Z_{K'}\). Formula (3) retains the complement to the cut and does not assume that the bridge correction has a sign when several interior moments change.

The exterior price \(p_A\) needs \(|A|/2\) **edge-disjoint** pair connections, not a single connection. In each occupied component containing an even number of \(A\)-ports, choose a tree joining them; its unique subforest with specified odd-degree vertices \(A\) decomposes into edge-disjoint paths pairing \(A\). This works after contracting forced edges for the purpose of connectivity, including coincident port labels by attaching distinct formal leaves with forced edges. The optional support is dominated by independent bonds with parameters \(p_e=1-\mathrm{sech}(2\beta_e)\) on that exterior quotient. Product-measure BK for the edge-disjoint connection witnesses now gives
\[
 p_A\le\sum_{\text{matchings }M\text{ of }A}\prod_{\{i,j\}\in M}c_{ij},
 \qquad c_{ij}=P_{\rm ind,H}(i\leftrightarrow j).
 \tag{4}
\]
Use \(c_{ij}=1\) for a forced connection. The analogous bound in the interior holds for \(m_A=P_K(E_A(\alpha))\) itself, and separately for \(m'_A\). Equations (3)–(4) thus attach an exterior return matching to each changed interior moment, with no need to resolve a particular realized optional partition. In the two-port case (3) gives exactly the earlier comparison bound.

In particular let \(S=\sum_{i<j}c_{ij}\), and suppose the two-port moments agree exactly (the pairs need not have small interior correlation). The total error is at most
\[
 2b (e^S-1-S).
 \tag{5}
\]
The coefficient of a \(k\)-pair matching is counted once by its endpoint set \(A\), and the sum of their nonnegative weights is at most \(S^k/k!\) by allowing all ordered tuples of edges. Since \(m_A,m_A'\in[0,1]\), the remainder starts at \(k=2\). With imperfect pair matching, add \(2b\sum_{i<j}c_{ij}|m'_{\{i,j\}}-m_{\{i,j\}}|\). Parallel connections, or alternating cycles across four ports, require no exceptional correction. Bound (5) becomes quadratic in the exterior connection budget even for a growing number of ports. It is not small if the actual quotient retains many strongly connected pairs.

## What three ports permit

For three ports (1) already depends only on the three pair moments. The isolated spin law is exactly a zero-field Ising triangle at finite couplings. If \(W_0\) and \(W_k\) are the strictly positive spin weights for all equal and for the singleton \(k\) minority (identifying each configuration with its global flip), the effective coupling is \(J_{ij}=\tfrac14\log(W_0 W_k/(W_i W_j))\ge0\) for distinct \(i,j,k\). Condition on \(\sigma_k=+\) and take the determinant of the \(2\times2\) table for the remaining pair: positive association gives precisely the inequality in this formula. Forced equalities are collapsed first. This effective triangle preserves (1)–(2) without any claim that it preserves an arbitrary interior connectivity observable. One may also compare effective triangles edge by edge using the sharper local two-port comparisons in each intermediate exterior graph.

The component-count formula and fixed-port cycle comparison were developed in a parallel audit. The disjoint return and quadratic remainder address the growing-port case when the exterior matching budget is small. The remaining native step is to find these controlled records in the **actual** critical source law and bound their unsigned magnetic-weighted cost, or to gain cancellation on the complementary records. Neither a uniform small \(S\) nor the signed Ward coefficient follows from the finite-graph comparison.
