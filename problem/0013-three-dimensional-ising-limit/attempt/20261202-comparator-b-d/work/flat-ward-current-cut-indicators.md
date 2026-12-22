# Exact cut indicators for the flat Ward drift

The [Ising cache switching identity (5)–(6)](https://github.com/TheorySwampland/ising-model-cache/blob/ffdcccef1a920c6e3e42d9a59c5de787bc7a81a8/research/critical-3d-ising-stress-renormalization/work/transverse-fold-drift.md) yields a second exact expression for the same [Wick-free cut drift](flat-shear-wick-free-drift.md). At row-segment length one its three-site transfer coefficient is \(-(\sinh 2\beta_c)d_x(U+D)/4\), versus \((\beta_c/2)d_x(U+D)\) in the convention of the comparator. In the displayed insertions \(F T\) the ratio is therefore \(-\sinh(2\beta_c)/(2\beta_c)\). Below, averaging over all splits of a fixed total current localizes each parity character exactly rather than using the union of the queried edge sets.

Work in a finite zero-field cylinder first. At a given row anchor, \(P\) denotes the two local sources of the cache identity and \(Y\) the two distinct buffered sources, disjoint from \(P\). Write \(S=P\triangle Y\). For a set of queried edges \(A\), put \(X_A(\mathbf n_1)=(-1)^{\sum_{e\in A}\mathbf n_1(e)}\). If \(m=\mathbf n_1+\mathbf n_2\), let \(E_m=\{e:m_e>0\}\). Call \(A\) a cut on \(m\) when \(A\cap E_m=\delta_{E_m} W\) for some vertex set \(W\), with the empty cut allowed.

## Conditional parity

Given \(m\), give its \(m_e\) copies of each edge distinct labels. Coloring copies into the two currents generates the binomial weights of the original conditional split. For prescribed first source set \(B\), the odd-edge graph of the first current is uniform on the affine binary space of edge sets in \(E_m\) with boundary \(B\): on each occupied edge exactly half of the subsets of copies have either specified parity. Thus
\[
 \mathbb E[X_A\mid m,\ \partial\mathbf n_1=B]=
 \begin{cases}
  (-1)^{|B\cap W|},& A\cap E_m=\delta_{E_m} W,\\
  0,&\text{otherwise}.
 \end{cases}
 \tag{1}
\]
For a cut the parity is the boundary charge on \(W\). Otherwise there is a cycle with odd intersection with \(A\); toggling it pairs the two signs. This argument does not modify the total graph. The cut sign does not depend on the choice of \(W\) because the symmetric difference of any two such choices is a union of components and \(B\) has even charge in each component.

Let \(\mu\) be the total graph law under source pair \((S,\varnothing)\), and \(J=\{y_1\leftrightarrow y_2\text{ in }E_m\}\). The alternative split \((P,Y)\) is feasible exactly on \(J\). There, its number of edge colorings is the same by a path toggle. Hence the difference between the original weighted character averages is exactly
\[
 G_S\,\mathbb E^{S,\varnothing}X_A-G_PG_Y\,\mathbb E^{P,Y}X_A
 = G_S\,\mathbb E_\mu\left[
  {\bf1}_{A\ {\rm cut}}(-1)^{|P\cap W|}
  \big((-1)^{|Y\cap W|}-{\bf1}_J\big)\right].                         \tag{2}
\]
On \(J^c\) the integrand means \({\bf1}_{A\ {\rm cut}}(-1)^{|S\cap W|}\); a first-source sign for \(P\) need not be well-defined there by itself. On \(J\), it is exactly
\[
 -2\,{\bf1}_{A\ {\rm cut}}{\bf1}_{|Y\cap W|=1}(-1)^{|P\cap W|}.
 \tag{3}
\]
Thus the connected-total-graph contribution vanishes unless the **individual** parity-query set, rather than its union with the other three, forms a cut separating the two magnetic endpoints. For a single queried future edge this requires that edge to be a bridge separating them. A three-edge queried character is zero whenever there is a supported cycle meeting precisely one or all three of its queried edges.

For the cache observable \(U_I\), use \(U_I=(X_{L(I)}-X_{L(I)\cup B(I)})/2\), and analogously for \(I+1\). Combine (2) for those four queries with the signs of \(D_s=U_I-U_{I+1}\). The unconditional alternate expectation of \(D_s\) vanishes as in the cache identity, so (2) sums to the actual insertion, with the original law, root weights and no absolute-value relaxation. Everything holds pointwise in the buffered source locations and can be smeared before comparing the two fixed cuts.

## What the formula leaves open

The relevant geometric comparison is now between total graphs carrying **exact supported cuts**, with their source charges. The \(J^c\) contribution cannot be dropped: a disconnected total graph is allowed under \((S,\varnothing)\). The bridge character on \(J\) likewise cannot be assigned a fixed sign without considering the split of \(P\). Neither the smallness of the sum over the two macroscopically separated cuts nor the single-cut normalization follows from (2). In particular, keep the single-cut amplitude test in the [parallel calibration](https://github.com/TheorySwampland/research-atlas-cache/blob/f7a85e68d9d08d0ed67dfc22963305b650085945/problem/0013-three-dimensional-ising-limit/attempt/20261207-stress-ward-astra-pro/work/flat-flux-calibration.md) distinct from this drift.
