# Signed cluster links on an asymmetric cap

The fixed-strength comparison can cancel the normalizing factors of all components not carrying magnetic probes before estimating the response. The resulting object is a connection between a folded even cluster and a folded odd cluster, with a sign transported along the connection. This uses the actual asymmetric Gibbs endpoint and does not require microscopic agreement between the endpoints.

## Joint law

Start on a finite reflected free host with a [compensated cap reference](closed-collar-compensated-cap-fold.md). Conditional on the label set, sample the two independent free FK graphs. Denote the pair of uncolored graphs and their label set by \(\omega\). Conditional on \(\omega\), give each even or odd cluster an independent uniform sign. A folded \(U_aV_b\) term is zero if the species at either site is wrong, and otherwise equals the product of their respective cluster signs. Group the active terms of \(Q\) between the same pair of clusters, with signed sum \(K_{ij}\); discard zero sums. This produces a bipartite graph on the even and odd clusters.

For a link \(ij\), write \(s_{ij}=\operatorname{sgn}K_{ij}\) and \(p_{ij}=1-e^{-2|K_{ij}|}\). Its factor is
\[
    e^{K_{ij}\tau_i\tau_j}
    = e^{|K_{ij}|}\left[(1-p_{ij})+p_{ij}{\bf1}_{\{\tau_i\tau_j=s_{ij}\}}\right].
\]
Let \(B\) be the set of links chosen from the second summand. Conditional on \(\omega\), the product Bernoulli weight is multiplied by \(2^{-r(B)}{\bf1}_{\{\mathrm{consistent}\}}\), where \(r(B)\) is the number of cluster vertices minus the number of components including isolates. The factor follows by counting signs obeying the edge constraints: an inconsistent cycle gives zero, while a consistent component has exactly two colorings. The joint measure also has the factor \(\exp(\sum_{ij}|K_{ij}|)\) multiplying the reference geometry before normalization. In particular its geometry marginal is tilted; neither the odd cluster tail in the reference nor its unweighted susceptibility can be inserted under this marginal without a comparison.

Changing \(Q\) to \(-Q\) leaves the joint uncolored measure identical: all cycles of the cluster-link graph are even, and flipping every odd cluster sign bijects valid colorings. Conditional on the link and geometry realization, each connected component gets a single independent uniform base sign. For an even probe at \(x\) and an odd probe at \(y\), the sign product has mean zero if their cluster vertices lie in different components, and equals the sign product on any connecting link path otherwise. A point of the wrong label is assigned zero. Therefore the signed endpoint difference for \(Y=FG\) is exactly
\[
    2\sum_{x,y} f_x g_y\,\mathbb E_*\!
    \left[{\bf1}_{\{x\in U,\;y\in V,\;C_x\leftrightarrow C_y\}}\,
    s(C_x,C_y)\right].
\]
Here \(f,g\) are the representative-half window coefficients, \(\mathbb E_*\) is the common normalized geometry-and-link law, and \(s\) is the product of link signs. A component containing neither magnetic source has no sign factor in this formula. Its influence through the tilted geometry remains.

## Which bond control survives

Given the geometry and all other links, an auxiliary link has conditional opening probability \(p/(2-p)\) if its endpoints are in distinct link components, \(p\) if they are already connected with matching parity, and zero if they are already connected with opposite parity. Thus conditional on the geometry the auxiliary links are dominated by independent Bernoulli links of probabilities \(p_{ij}\). This follows by revealing links in any fixed order, averaging the all-other-links conditional bound over the unrevealed links, and coupling one uniform random number per link.

One can equivalently retain physical parallel terms rather than group them. This gives the same sign law after summing the auxiliary sets, but keeps bounded physical incidence and each auxiliary probability at its microscopic scale. Conditional on the label set and on all other native and auxiliary bonds, a native edge obeys the same three-way rule with sign \(+1\). If its endpoints are already linked by native edges of its species, both original and tilted probabilities are \(p\). If the endpoints are disconnected even in the augmented graph, both probabilities are \(p/(2-p)\). The modification to the native conditional probability can therefore occur only if an auxiliary-link path joins an otherwise disconnected pair of same-species native clusters. Such a path needs at least two auxiliary links. This is a local identity, not stochastic domination of the tilted native edge set by the reference FK law.

For fixed strength the missing estimate is now on the common tilted geometry: control how often pairs of auxiliary links complete a same-species bypass, with the magnetic weights and path signs in the display above. Bypasses created by odd clusters that stay close to the cut can still be numerous. The geometry comparison must consequently keep track of which bypasses reach the buffered windows or change the signed propagation to them, rather than sum their unweighted probability over the cap.
