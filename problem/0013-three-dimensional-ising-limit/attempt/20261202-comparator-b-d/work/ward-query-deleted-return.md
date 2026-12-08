# Remove the queried edge before pricing multiport returns

The [multiport return bound](ward-multiport-return-matching.md) uses exterior connection probabilities with the queried magnetic bridge already forced open. This can insert a deterministic return between its two sides even when the remainder of the exterior graph barely connects them. The same bridge can instead be compared using the actual query-deleted exterior. Its return expansion has a second sector with two specified odd labels. A strong preexisting port identification away from the query can be removed at no statistical cost.

Keep a conditioned doubled-current record, with neutral piece \(K\), exterior \(H\), and one forced queried edge \(e=uv\). The exterior forced support has a path between the magnetic sources through \(e\), but no such path without \(e\); otherwise the chosen bridge test is identically zero. In the graph with the query removed, the magnetic sources are still forced-connected to the respective endpoints \(u,v\). Put \(H^-=H-e\). Add \(u,v\) to the port list of both graphs as isolated vertices of the neutral graph if needed. The optional law on \(H^-\) is defined using the same edge parameters and the remaining original forced support; it is the reference measure for an exact partition-function comparison, not a claim about the parity of a new current with the query edited.

First collapse the forced exterior components **in \(H^-\)**, including exterior records. For each component containing several port labels, identify those labels in \(K\), rather than adding them as new independent ports. This yields the same full support law on uncontracted optional edges after lifting. Indeed the forced component count is exactly the component count after the identification; weights of forced edges are constants. It also identifies the corresponding port spin law with the original isolated interior spin law conditioned on all equalities from the forced exterior components. Those isolated interior weights after conditioning are again ferromagnetic. No identification passes through the queried edge. This removes same-side forced return probabilities equal to one before either estimating a pairing budget or matching port moments. The interior and the exterior can now be treated as graphs meeting on distinct quotient ports, with \(u,v\) understood as their distinct remaining labels.

Let \(c_K=P_{H^-+K}(u\leftrightarrow v)\) in the optional FK law with \(e\) absent. Restoring the forced edge multiplies each optional configuration's weight by \(1\) if \(u,v\) are already connected and by \(1/2\) otherwise, up to a common constant. Because the magnetic endpoints attach to \(u,v\) on opposite forced sides, the exact bridge probability is
\[
 b_K=\frac{1-c_K}{1+c_K},\qquad
 |b_{K'}-b_K|=\frac{2|c_{K'}-c_K|}{(1+c_K)(1+c_{K'})}.
 \tag{1}
\]
This differs from estimating a generic connectivity readout of the graph with the query present.

## The sector with two odd labels

Write \(P^-\) for the isolated exterior reference law on \(H^-\), \(\pi\) for its port partition, and \(p_A^-=P^-(E_A(\pi))\), using the same even-per-block condition as before. Set \(S=\{u,v\}\). With \(m_A\) the isolated **identified** interior spin moments, define
\[
 D_K=\sum_A m_A p_A^-,\qquad L_K=\sum_A m_A p_{A\triangle S}^-,
 \qquad c_K=L_K/D_K.
 \tag{2}
\]
This is a color calculation on the isolated exterior. As before, gluing the interior inserts the exterior weight \(\sum_A m_A\prod_{i\in A}\sigma_i\) before integrating its uniform cluster colors. With no insertion this integrates to the even-per-component constraint for \(A\); for \(\sigma_u\sigma_v\) it gives that constraint for \(A\triangle S\). Edwards–Sokal identifies the normalized spin pair with connectivity in the glued graph. In particular \(D_K\ge1\), and
\[
 |c_{K'}-c_K|
 \le \frac1{D_{K'}}\sum_{A\ne\varnothing}|m_A'-m_A|\,
              |p^-_{A\triangle S}-c_K p_A^-| .
 \tag{3}
\]
The individual coefficient may have either sign. For example, with four ports in the order \(u,v,i,j\), a change in the four-spin moment is priced by \(p^-_{\{i,j\}}\) and \(c_Kp^-_{\{u,v,i,j\}}\), not by a return forced open by the query. When the changed four-set contains neither endpoint, the first term requires three edge-disjoint exterior returns and the second requires two. For any \(A\), use the previous independent-optional matching bound for each even set on the fully collapsed **query-deleted** exterior, with its exact forced record. The dual-matching expansion of the first term consists of alternating cycles plus an alternating open path between \(u\) and \(v\): each nonterminal used port has one edge of each color, and each of \(u,v\) has exactly one edge overall. Thus a high exterior path count in a disconnected sector cannot by itself create the open contribution. Even after pair matching, an interior four-set containing both endpoints can need only one optional exterior return; there is no blanket quadratic assertion in the query-deleted pair sum. Formula (3) should also be used together with the earlier relative bridge bound, not in place of it when \(b_K\) is small.

## A finite geometry which the old price overcounts

Consider exterior forced components \(U\) and \(V\) joined only by the query, and assume all other ports hang from one of these components by forced paths. Choose any number of these ports and permit arbitrary finite ferromagnetic couplings in either neutral piece. After identifying within \(U\) and \(V\), the full difference is controlled exactly by the change of the *single identified pair moment*: the exterior has no optional return, so \(c_K=m_{\{u,v\}}\). Two neutral pieces with that same moment have exactly the same bridge response regardless of their original high-order isolated moments. Before identification the old bound instead charges every raw port pair in either component with probability one and can have an arbitrarily large sum. The same identification is exact with optional returns restored, with only the genuinely distinct collapsed ports entering (2).

For the native Ward estimate this saves deterministic reweighting within a forced side and isolates the alternative route that actually bypasses the query. It does not show that typical original records collapse to few ports, or that moments of the identified interior can be matched at small total magnetic cost. The latter must be measured in the original critical source law, without declaring a realized optional path forced midway through the calculation.
