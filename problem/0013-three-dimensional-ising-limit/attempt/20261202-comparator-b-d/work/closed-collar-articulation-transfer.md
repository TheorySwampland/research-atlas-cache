# Exact source transfer through cap articulations

Keep the actual tilted native geometry of the [signed endpoint representation](closed-collar-signed-cluster-link.md). Conditional on that geometry, use the auxiliary signed pair model before odd-sign decimation. This permits exact handling of the high-degree stars that [force the global spectral test to fail](closed-collar-global-mixing-obstruction.md), including when a source pair crosses one of them.

## Transfer of a pair

Let \(r\) separate the two source clusters in a connected signed auxiliary graph. The two branches are conditionally independent given \(\tau_r\). Since the field is zero, the mean of any sign in a branch given \(\tau_r\) is its isolated-branch correlation with \(\tau_r\), multiplied by \(\tau_r\). In fact the partition function of a branch with fixed root sign is invariant under changing that sign. Thus the source-pair correlation equals the product of its transfer factors in the successive biconnected blocks along the unique block-cut tree path; a bridge counts as a block of two vertices. Each factor is the correlation between the entry and exit vertices in the isolated block, with its actual signed couplings. A disconnected pair has zero correlation. In the star of the obstruction, the transfer between two leaves is the product of their signed \(\tanh K\) factors, independent of every unused leaf.

A source-free piece with two attachment vertices gives a single signed interaction equal to the inverse hyperbolic tangent of its isolated terminal correlation. A piece with three attachment vertices also gives only pair terms: the logarithm of its strictly positive boundary weight is invariant under simultaneous spin flip, so its Walsh expansion contains precisely the constant and at most the three pair terms. Add interactions with their signs before applying any absolute envelope. The boundary constants in these reductions are not dropped from the distribution of geometries.

## Transfer of full magnetic windows

For simultaneous evaluation, keep a core and separate from it disjoint branches \(b\), each attached to exactly one retained vertex \(r_b\). Let \(F_b,G_b\) be the original linear window sums inside that branch, excluding \(r_b\), and write \(f_b=\mathbb E_b[F_b\tau_{r_b}]\), \(g_b=\mathbb E_b[G_b\tau_{r_b}]\), \(h_b=\mathbb E_b[F_bG_b]\) in the isolated branch law. Conditioning on all core signs makes the branches independent. Their conditional first moments become \(f_b\tau_{r_b},g_b\tau_{r_b}\); the conditional product moment stays \(h_b\) by simultaneous flip. Hence
\[
    \mathbb E_K[FG]=
    \mathbb E_{\mathrm{core}}\!\left[
        \Big(F_{\mathrm{core}}+\sum_b f_b\tau_{r_b}\Big)
        \Big(G_{\mathrm{core}}+\sum_b g_b\tau_{r_b}\Big)\right]
    +\sum_b(h_b-f_b g_b).
\]
Branch contributions to each window can carry either sign. If only one of the original windows has mass in a branch, its same-branch correction vanishes. This formula also works for several branches with the same attachment vertex.

## A deterministic attenuation threshold

For a block whose entry or exit vertex has sum of absolute incident couplings within that block at most \(J_0\), its transfer magnitude is at most \(\tanh J_0\). Condition on every other sign in the isolated block and use the bounded conditional field at that vertex. This does not require any mixing inside the rest of the block. In particular, at threshold \(J_0\) a bridge counts whenever its grouped signed exchange has magnitude at most \(J_0\).

The original deterministic absolute window sums are \(O(R^3/A_R)\) each. If a set of source pairs has at least \(m\) such blocks on every route, its total contribution to the Ward-scaled difference is bounded by
\[
    C\frac{R^4}{\chi_R}(\tanh J_0)^m
\]
pointwise in the geometry (using \(A_R^2=R^3\chi_R\)); thus averaging in the tilted law costs nothing. For fixed \(0<J_0<\infty\), \(m\ge 5\log R/|\log\tanh J_0|\) makes this vanish even using just \(\chi_R\ge1\). More generally discard pairs for which the accumulated negative logarithms of the absolute block transfers exceed \(5\log R\). This restricts what needs probabilistic control: source pairs connected through few attenuating blocks, or through blocks with strongly coupled entry and exit vertices. It gives no estimate yet for the signed magnetic weight of those pairs. The exceptional-event bound for the full window product cannot simply be applied to arbitrary pairwise deletions without establishing a suitable domination.
