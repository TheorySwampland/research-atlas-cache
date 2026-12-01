# Source survival, closed cuts, and the failure of ordinary capacity

Date: 2026-12-01. Status: exact finite graph theorem and a sharp obstruction to a proposed deterministic bridge. The obstruction already occurs inside one two-connected source block, with every edge on a simple source path. It does not prove an obstruction under the averaged critical cubic-lattice source law.

The normalized tensor construction must retain the probability of reaching its distinguished source output. Ordinary electrical capacity does not control that probability, even when there is no dangling cycle factor to remove. A prism over a tree gives an exact example: its uniform sourced parity component projects to independent bond percolation on the tree. The resulting source survival recursion can be subcritical while the electrical resistance to the target remains uniformly bounded.

There is also a complementary certificate, based on closed cuts. Its exact costs are binary restriction ranks together with the physical completion cost. This identifies what a capacity replacement would actually have to control: the probability mass of source-compatible closed cuts, including their multiplicity and overlap.

## 1. Exact probability of deleting a set of blue edges

Let \(K=(V,E)\) be a finite connected auxiliary FK source graph, let its two distinct sources be \(s,t\), and sample
\[
 \eta\sim\operatorname{Unif}\{x\subseteq E:\partial x=\{s,t\}\}.
\]
The index arithmetic is over \(\mathbb F_2\). Tensor coefficients and probability weights remain real or complex, as in the other work notes.

For any edge set \(F\subseteq E\), retain all vertices when forming \(K\setminus F\), and write \(c_F=c(K\setminus F)\). Let
\[
 r_F=|F|-c_F+1.
\]
Then
\[
 \boxed{
 P(\eta\cap F=\varnothing)
 =\mathbf1_{\{s,t\text{ lie in the same component of }K\setminus F\}}
   2^{-r_F}.
 }                                                            \tag{SC1}
\]

Indeed, the restriction map \(Z(K)\to\mathbb F_2^F\) has kernel \(Z(K\setminus F)\). Since
\[
 \dim Z(K)=|E|-|V|+1,\qquad
 \dim Z(K\setminus F)=|E|-|F|-|V|+c_F,
\]
its rank is \(r_F\). The affine zero restriction is feasible exactly when the two sources are connected in \(K\setminus F\). Equivalently, every component must contain an even number of sources. A feasible affine fiber has relative size \(2^{-r_F}\).

For several deletion events, their intersection is obtained by replacing \(F\) by the union of their edge sets. Thus all intersection probabilities are also explicit in (SC1). In particular, summing cut costs without accounting for overlaps is an upper bound on failure, rather than an identity.

## 2. A complementary cut certificate after the permitted reveal

Use the law and reveal order from [contact-activation.md](contact-activation.md): reveal the red native parity and the independent full-current completion \(\zeta\), and let \(B_0\) be their union. The remaining blue parity on its source graph \(K\) is still uniform in the sourced affine class. The same statement holds for any larger background built from independent, legitimately revealed blue factors, if its construction has been justified separately.

Let \(o\) denote the background component containing the red source pair. If \(o\) contains a blue source, connection is already certain. If \(o\) has no vertex in \(K\), the restricted graph \(B_0\cup\eta|_K\) cannot supply connection and its certificate is zero. In the remaining case, contract each background component meeting \(K\). The image of \(K\) is a connected multigraph \(H\); loops do not enter cuts.

Let \(\mathscr B\) be all bonds of \(H\) separating \(o\) from the image of \(s\). A bond means a cut with both induced shores connected in \(H\). Pull each cut back to its set \(F\) of blue edges. Repetitions, if any, may be removed. Put
\[
 \mathcal A
 =\sum_{F\in\mathscr B}
  \mathbf1_{\{s,t\text{ connected in }K\setminus F\}}2^{-r_F}.
\]
Then the restricted connection probability satisfies
\[
 \boxed{
 P(o\leftrightarrow s\text{ in }B_0\cup\eta|_K\mid B_0,K)
 \ge (1-\mathcal A)_+.
 }                                                            \tag{SC2}
\]

To see coverage, suppose connection fails and contract all components of the realized graph in \(H\). Take a bond of this quotient separating the source component from \(o\), and pull its shores back. Each shore is connected in \(H\), and every edge crossing it is absent from \(\eta\). Therefore at least one bond in \(\mathscr B\) is closed. Formula (SC1) and the union bound prove (SC2). Closed cuts which split the blue pair have zero probability automatically.

The shores of such a bond are connected in \(H\), not necessarily in \(K\). Replacing \(r_F\) by \(|F|-1\) would generally be wrong. The rank \(|F|-c_F+1\) is what the uniform blue law actually pays.

An upper bound \(N_j\) on the number of compatible bonds of rank \(j\) gives the sufficient condition
\[
 \sum_{j\ge0}N_j2^{-j}\le1-\varepsilon
 \quad\Longrightarrow\quad
 P(o\leftrightarrow s\mid B_0,K)\ge\varepsilon.                 \tag{SC3}
\]
This is a cut-count condition, not a claim that rank alone controls the probability. The exact affine intersections from (SC1) can improve the union bound when a tractable intersection structure is available.

Under the original source-weighted record law of the existing attempt,
\[
 p_R\ge E_{\rm src}(1-\mathcal A)_+ .                           \tag{SC4}
\]
If a favorable record set is used, its indicator stays inside this expectation. The fixed positive comparison fraction returning \(p_R\) to the field Binder quantity also remains unchanged. No lower bound for (SC4) is proved here. In particular, the old thick-window first and second moments do not bound the number of compatible closed cuts or their ranks.

## 3. The completion cost can be integrated before the reveal

For a fixed physical cut \(F=\delta_\Gamma U\) in a finite free graph \(\Gamma\), condition on the two independent auxiliary FK graphs \(\omega_r,\omega_b\). Write
\[
 \rho_i(F)=\dim Z(\omega_i)-\dim Z(\omega_i\setminus F),
 \qquad i\in\{r,b\},
\]
with all vertices retained and with all FK components included. Let \(I_i(F)\) be the indicator that every component of \(\omega_i\setminus F\) carries an even number of its color's sources. Then the exact probability that no edge of \(F\) lies in the full two-current union is
\[
 \boxed{
 P(F\cap\operatorname{supp}(n_r+n_b)=\varnothing
       \mid\omega_r,\omega_b)
 =(1-a)^{|F|}I_r(F)I_b(F)
   2^{-\rho_r(F)-\rho_b(F)},
 \qquad a=\tanh^2\beta.
 }                                                            \tag{SC5}
\]

This uses the independent auxiliary FK coupling of the activation note. The event requires both parity restrictions to vanish and every independent completion edge of the physical cut to be closed. All physical cut edges are counted in \(|F|\), including those absent from both auxiliary FK graphs. The positive-support FK coupling cannot be substituted here.

There is a direct original-law check of this payment. Define the current partition function
\[
 Z_\Gamma(A)=\sum_{\partial n=A}\prod_{e\in E(\Gamma)}
                     \frac{\beta^{n_e}}{n_e!},
 \qquad
 G_\Gamma(A)=Z_\Gamma(A)/Z_\Gamma(\varnothing).
\]
For fixed source pairs \(A_r,A_b\),
\[
 P(F\cap\operatorname{supp}(n_r+n_b)=\varnothing)
 =\frac{Z_{\Gamma\setminus F}(A_r)Z_{\Gamma\setminus F}(A_b)}
        {Z_\Gamma(A_r)Z_\Gamma(A_b)}.                            \tag{SC6}
\]
Thus, with the prescribed coefficients \(w\) and source normalizer
\(\mathcal N_\Gamma=\sum wG_\Gamma(A_r)G_\Gamma(A_b)\), averaging a deterministic cut gives exactly
\[
 \frac1{\mathcal N_\Gamma}
 \left(\frac{Z_{\Gamma\setminus F}(\varnothing)}
            {Z_\Gamma(\varnothing)}\right)^2
 \sum w\,G_{\Gamma\setminus F}(A_r)G_{\Gamma\setminus F}(A_b).
                                                                  \tag{SC7}
\]
If a cut depends on the source positions, its partition ratio stays inside the corresponding sum. Equation (SC7) retains the original source weights; it does not condition on a favorable cut or replace the denominator by a cut-graph normalizer.

Equations (SC5)--(SC7) are an exact check of the cut price. They are not themselves a new annealed estimate. To use a closed-cut union bound in the full graph, the chosen family must cover every failure being bounded. Arbitrarily truncating it to cuts in the observation window loses that property.

## 4. A single source block whose parity component is tree percolation

Let \(T\) be a finite tree with root \(r\). Its prism
\[
 K=T\mathbin\square K_2
\]
has two copies \(v^0,v^1\) of each tree vertex. For each tree edge \(e=uv\), include the two rails \(u^0v^0\) and \(u^1v^1\), and include one rung \(v^0v^1\) at every vertex. Put the blue sources at \(r^0,r^1\).

For every tree edge \(e=uv\), let \(C_e\) be its four-edge rectangle. These rectangles form a basis of \(Z(K)\): each has its own rail, so they are independent, and
\[
 \dim Z(K)=|E(T)|.
\]
The uniform blue sourced parity therefore has the exact representation
\[
 \eta=\{r^0r^1\}\mathbin\triangle
             \bigtriangleup_{e:\,x_e=1} C_e,
 \qquad x_e\stackrel{\rm iid}{\sim}\operatorname{Ber}(1/2).     \tag{SC8}
\]
Both rails over \(e\) are present precisely when \(x_e=1\). The rung at \(v\) is present when
\[
 \mathbf1_{\{v=r\}}+\sum_{e\ni v}x_e=1\pmod2.
\]

Let \(C_r(x)\) be the open root cluster of the independent bits \(x\) in the tree. Then the vertex set of the blue source component is exactly
\[
 \boxed{\quad V(S_b)=C_r(x)\times\{0,1\}.\quad}              \tag{SC9}
\]
Both copies of \(C_r\) are individually connected by their open rails. If \(C_r\) is a singleton, its root rung is present. Otherwise a non-root leaf of the finite tree \(C_r\) has its rung present, connecting the two layers. No rail leaves \(C_r\), proving (SC9).

Two geometric properties make this an obstruction specifically inside a large source block:

* Deleting any one vertex of \(K\) leaves it connected: the intact layer is a tree, and every surviving vertex of the other layer has its rung into that tree. Thus \(K\) is two-vertex-connected when \(T\) has an edge.
* Every edge of \(K\) belongs to a simple \(r^0\)-to-\(r^1\) path. For a rung, go from the root down the first layer to that rung, cross it, and return in the second layer. For a rail, take the rung at a descendant beyond that rail. Consequently every edge is in the two-terminal source core.

There is no independent off-corridor block to integrate out. The loss in (SC9) comes from the source-marked random connectivity inside the one retained block.

## 5. Bounded resistance and vanishing connection probability

Take a complete rooted binary tree of macro-depth \(n\), and replace every macro-edge by a path of \(L\) tree edges. Call it \(T_{n,L}\). Let a known red source component contain both copies of every leaf of this tree and no other vertex of \(K\). Such a connected background can be supplied by a red path through the leaf pairs, with its intervening segments outside \(K\). For the conditional calculation its presence is fixed.

In the specified graph consisting of the blue prism and the red path, with those as the entire respective auxiliary FK graphs, (SC9) says that odd connection occurs precisely when independent tree percolation reaches a leaf. Equivalently, the same calculation always gives the probability that the blue source component hits the designated red background, even if it is being used only as a lower event in a larger model. Let this probability be \(q_n\). A macro-edge succeeds with probability \(b=2^{-L}\), and the two child subtrees use disjoint cycle bits. Hence
\[
 \boxed{
 q_0=1,\qquad q_{n+1}=1-(1-bq_n)^2
                    =2bq_n-b^2q_n^2.
 }                                                            \tag{SC10}
\]
For \(L\ge2\),
\[
 q_n\le(2^{1-L})^n\longrightarrow0.                            \tag{SC11}
\]
Even \(L=1\) has vanishing survival: then \(q_{n+1}=q_n-q_n^2/4\), so \(q_n\downarrow0\), and
\[
 \frac1{q_{n+1}}-\frac1{q_n}
 =\frac{1/4}{1-q_n/4}\longrightarrow\frac14.
\]
It follows that \(nq_n\to4\).

Now give every prism edge unit conductance, wire the source pair together as one electrode, and wire every target leaf pair together as the other electrode. The layer-exchange symmetry forces equal electrical potentials in the two layers. The rungs carry no current, and each pair of rails is two identical resistors in parallel. Therefore
\[
 \boxed{
 R_{\rm eff}^{K}(\{r^0,r^1\},\text{leaf pair set})
 =\frac12R_{\rm eff}^{T_{n,L}}(r,\text{leaf set})
 =\frac L2\sum_{j=1}^n2^{-j}
 =\frac L2(1-2^{-n}).
 }                                                            \tag{SC12}
\]

The electrical resistance is bounded uniformly in \(n\), and the capacity is bounded below by \(2/L\). Nevertheless the exact odd joining probability goes to zero, exponentially for \(L\ge2\). This disproves any universal deterministic implication
\[
 R_{\rm eff}\le C\quad\Longrightarrow\quad
 P(\text{source joining}\mid\text{record})\ge c(C)>0
\]
for uniform affine cycle laws with a distinguished source event. The failure persists after the exact source-corridor reduction because the whole prism is one source block.

The recursion (SC10) is normalized composition with its event output retained. A successful branch needs both a serial path event and a child survival event; the two branches then combine by a union. Its linear growth factor is \(2b\), rather than the electrical conductance of the tree. This is the specific information lost by replacing the source-marked probability tensor with ordinary capacity.

## 6. Full-current completion on the finite graph

The obstruction also survives the correctly priced completion on the specified finite physical graph. Let that graph consist of the prism and the red connecting path just described, with no additional edges. Condition the independent auxiliary FK graphs to be the blue prism and the red path, respectively. The red native parity is then its path; the blue parity is (SC8). The independent completion on **every edge of this finite physical graph** has parameter
\[
 a=\tanh^2\beta\in(0,1).
\]

For a tree edge \(e\), any full-current path crossing its two-rail interface requires either \(x_e=1\), or at least one completion rail to be open. These necessary interface indicators are independent across tree edges and have probability
\[
 p_* =\frac12+\frac12\bigl[1-(1-a)^2\bigr]
     =1-\frac{(1-a)^2}{2}<1.                                  \tag{SC13}
\]
Completion rungs can change the layer on which a path travels, but cannot cross a missing interface. The red path touches the prism only at target leaves. Thus, before its first red contact, a connecting path must project to an open path from the tree root to a leaf in these necessary interface indicators. Consequently
\[
 \boxed{
 P(\text{full joining}\mid\text{these auxiliary FK records})
 \le P_{p_*}^{T_{n,L}}(r\leftrightarrow\text{leaf set})
 \le\bigl[2(p_*)^L\bigr]^n.
 }                                                            \tag{SC14}
\]
For any fixed finite \(\beta>0\), including the fixed coupling \(\beta=\beta_c\) of the target cubic-lattice model, choose one fixed integer \(L\) for which \(2(p_*)^L<1\). The full joining probability then vanishes exponentially while (SC12) stays bounded. No numerical estimate for \(\beta_c\) is used.

This finite graph statement does not put that graph at its own critical point. It fixes the same edge coupling as the target problem and checks a proposed graphwise certificate under its actual conditional current law. The record has positive finite-volume weight, but its weight has not been bounded below uniformly in \(n\).

## 7. What the obstruction does and does not transfer to the lattice

The prism family has uniformly bounded degree, but the unweighted family in (SC12) is not asserted to embed in the cubic lattice with uniformly bounded edge subdivision. An exponential binary tree cannot have a bounded-length lattice embedding at every level. Although every individual finite graph here can be embedded after sufficient subdivision in three dimensions, that subdivision can increase the electrical resistance. Accordingly (SC12) is a counterexample for the abstract bounded-degree graphwise bridge; it is not a constructed bounded-resistance cubic-lattice sequence.

The odd-parity representation remains transparent under subdivision: an internal degree-two vertex forces the parity to be constant along the subdivided edge. This preserves the odd source-hitting probability of the fixed FK record. It does not by itself preserve its ordinary electrical capacity. Fixing only the two source FK components in a larger graph also leaves exterior neutral parity components available; their alternating relays can enlarge the full odd-union connection event. The exact source-hitting calculation must not be turned into an upper bound for that enlarged event without accounting for them.

More importantly, under the full cubic-lattice model the independent completion lives on **all** physical edges. It can leave the auxiliary blue FK prism and re-enter it elsewhere. Equation (SC14), proved for the stated finite physical graph, cannot be used as an upper bound after merely conditioning an auxiliary FK source graph to have that prism shape inside an infinite lattice. Closing all exterior completion alternatives would require its actual probability cost and a separate argument. No such conditioning is imposed here.

The conclusion for the present attempt is therefore specific:

1. A general replacement of source-marked connection probability by ordinary electrical capacity is false, already inside one two-connected source block.
2. The exact normalized survival recursion (SC10), and the cut probabilities (SC1) and (SC5), retain information that this replacement discards.
3. To turn either construction into an Ising-scale lower bound, one must estimate the original-source-weighted distribution of the relevant conditional structures. Neither positive finite-record probability nor bounded deterministic capacity supplies that estimate.

The critical non-Gaussianity gap remains an annealed gap. This note rules out a deterministic shortcut and supplies a complementary, fully paid cut quantity that a successful replacement would need to control.

## Input

* [Full-current activation](contact-activation.md), especially the independent auxiliary FK coupling and original source normalizer.
* [Normalized composition](normalized-gluing.md), for the exact union and intersection laws.
* [Connected-shore rank](quotient-rank.md), for root-unit events and why connected shores must be specified in the correct graph.
* [Signed affine geometry](signed-affine-geometry.md), for the need to retain the distinguished event output.

All new identities and examples above are proved directly. No numerical critical-scaling input is used.
