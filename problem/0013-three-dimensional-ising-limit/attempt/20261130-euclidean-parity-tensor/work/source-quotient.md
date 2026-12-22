# A source-aware quotient that preserves physical connection

## Result

Exact compression of an existing affine matching event cannot lower its rank. A different, sound compression is possible when the quotient identifies only vertices that are guaranteed to lie in the same sampled odd-union component. Source-mandatory vertices provide such classes without observing the cycle-space sample. Revealing one color allows its actual components to be collapsed, leaving a one-color affine rank problem for the independent unrevealed color. Both versions give a connection certificate of rank at most the number of retained classes minus one. A bounded-degree lattice example reduces one fixed matching rank from an arbitrary value to zero.

This is a finite-record result. It does not supply a positive, scale-uniform mass of favorable records in the original critical source law.

## 1. Exact event preservation leaves the rank unchanged

Let the allowed cycle parameters form the nonempty affine space
\[
\mathcal W=z_0+V_0
\]
over \(\mathbb F_2\). Let \(L:\mathcal W\to P\) be the restriction of a linear map on an ambient vector space, and suppose \(Lz=d\) is compatible on \(\mathcal W\). Choose a solution \(z_*\in\mathcal W\). For a linear quotient \(Q:P\to\bar P\), the following are equivalent:

1. \(Lz=d\) if and only if \(QLz=Qd\) for every \(z\in\mathcal W\).
2. \(\ker(QL|_{V_0})=\ker(L|_{V_0})\).
3. \(\ker Q\cap L(V_0)=\{0\}\).

Indeed, write \(z=z_*+v\). The original condition is \(Lv=0\), whereas the quotient condition is \(QLv=0\). This proves all equivalences and, by rank-nullity,
\[
\operatorname{rank}(QL|_{V_0})=
\operatorname{rank}(L|_{V_0}).                         \tag{SQ1}
\]
Their row spaces in \(V_0^*\) are also equal, since each is the annihilator of the same kernel. Consequently, if every cut event in a family is compressed exactly, then its individual ranks, joint ranks, common row-space dimensions, and the existing second-moment denominator are unchanged. Conditioning on earlier affine constraints may replace the domain by a smaller \(V_0\), but that same reduction was already available before quotienting. An incompatible event has probability zero and supplies no connection gain.

Thus a useful lower-rank quotient must enlarge the matching event. Its new states must be justified by a physical connection argument.

## 2. Geometric region labels are not sufficient

Take two vertex-disjoint lattice paths, one from \(a\) to \(b\), the other from \(c\) to \(d\), crossing the same macroscopic slab in parallel. In each color let the whole FK graph consist of its specified path and isolated remaining vertices. Both cycle spaces vanish, so their affine odd graphs are the paths themselves. Choose a separating cut on each path and mark its crossing at distinct physical vertices \(u,v\).

The two traces are \(e_u,e_v\). Physical trace matching is impossible, and the two integer-current supports cannot connect because the FK vertex sets are disjoint. A quotient that identifies \(u\) and \(v\) merely because they belong to the same spatial region makes the compressed traces equal with probability one. This is a false connection certificate.

The finite FK records have positive probability at the actual critical coupling. Their probability is not claimed to remain positive uniformly in the path length. The example excludes a deterministic implication from coarse region labels, even before averaging.

## 3. A connectivity-respecting quotient

Fix the FK source components \(K_r,K_b\), source pairs \(a,b\) and \(c,d\), and source paths \(\gamma_r,\gamma_b\). Sample independently
\[
\eta_r=\gamma_r\mathbin\triangle\xi_r,
\qquad
\eta_b=\gamma_b\mathbin\triangle\xi_b,
\qquad
\xi_i\sim\operatorname{Unif} Z(K_i).
\]
All neutral odd components inside each source FK component are retained. Let \(T_r,T_b\) be physical marked cut traces as in the read-only [shared-parity-routing construction](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/shared-parity-routing.md).

Let \(\mathcal C\) be a partition of the physical vertices whose choice depends only on the FK graphs and the sources. Assume that, for every allowed cycle pair, each cell of \(\mathcal C\) is contained in one connected component of \(\eta_r\cup\eta_b\). Define
\[
(Qx)(C)=\sum_{v\in C}x(v)\pmod2.
\]
Then
\[
QT_r\eta_r=QT_b\eta_b
\quad\Longrightarrow\quad
a,b,c,d\text{ are connected in }\eta_r\cup\eta_b.
                                                               \tag{SQ2}
\]

**Proof.** Every sampled union component is a union of whole cells. Sum the quotient-trace equality over the cells in one union component \(D\). Every occupied crossing edge and its physical mark lie in \(D\) together. Handshaking for the red cut gives a trace sum of one precisely when \(D\) contains the red source pair: the cut includes \(a\) and excludes \(b\). The analogous blue sum is one precisely when \(D\) contains the blue pair. Equality therefore prevents a union component from containing just one source pair. Each color has exactly one component carrying its two sources. Those two components must be joined. \(\square\)

Write
\[
U_i=T_i Z(K_i),\qquad d_i=T_i\gamma_i,
\qquad \bar U=Q(U_r+U_b).
\]
Uniformity of the cycle-space measure gives the exact probability of this new sufficient event:
\[
q_Q(K_r,K_b)=
\mathbf1_{\{Q(d_r+d_b)\in\bar U\}}\,2^{-\dim\bar U}.
                                                               \tag{SQ3}
\]
It is at least the probability of the original exact matching event, because that event is a subset of the quotient event. It can also be positive when the original offset was incompatible.

If all marked vertices use at most \(k\) cells, then the trace of every cycle has even total parity, so
\[
\dim\bar U\le k-1.
\]
Consequently, on compatible records,
\[
q_Q\ge 2^{1-k}.                                                \tag{SQ4}
\]
For one cell, compatibility is automatic: both affine source traces have total parity one. In that case the certificate has probability one.

This does not assert that quotienting distant vertices is a zero-price local tensor operation at their original Euclidean placements. Equation (SQ3) is a probability calculation justified by (SQ2). Any subsequent use of a spectral price must choose its grouped placement consistently.

## 4. A partition supplied by the source graph

For a connected finite graph \(K\) with source pair \(s,t\), define
\[
D(K;s,t)=\bigcap_{\gamma:s\leadsto t\text{ simple}}V(\gamma).
\]
These are the source-mandatory vertices. They are \(s,t\) together with the articulation vertices that separate \(s\) from \(t\), and can be read from the block-cut tree. This description also includes interior vertices of source-separating bridges after subdivision.

Every odd graph of boundary \(\{s,t\}\) contains a simple \(s\)-to-\(t\) path. Therefore all vertices in \(D(K;s,t)\) lie in its source component, for every affine cycle parameter.

For two colors, generate an equivalence relation by collapsing
\[
D_r=D(K_r;a,b),\qquad D_b=D(K_b;c,d)
\]
separately, and merging the two classes if they overlap. Leave all other vertices as singletons. These classes satisfy the hypothesis of (SQ2). No cycle sample is revealed, conditioned on, or reweighted.

If \(D_r\cap D_b\ne\varnothing\), connection is already deterministic. More generally, a cut of the blue source graph whose physical marks all lie in \(D_r\), together with a red cut marked in \(D_r\), has a rank-zero quotient certificate. The blue mandatory set itself need not meet \(D_r\): different blue paths can enter it at different vertices.

## 5. An arbitrarily large strict rank reduction

Fix \(m\ge2\). Let \(K_r\) be a simple lattice path from \(a\) through distinct vertices \(v_1,\ldots,v_m\) to \(b\). Let \(K_b\) consist of two trees, rooted at \(c\) and \(d\), joined by \(m\) connector edges \(v_iw_i\). The \(v_i\) are leaves of the first tree and the \(w_i\) are leaves of the second. Assume the only vertices shared with \(K_r\) are the \(v_i\).

This has a bounded-degree square-lattice realization, hence also a cubic-lattice realization. Put the red path along \(y=0,z=0\), with \(v_i=(3i,0,0)\). Put the two blue tree spines at \(y=2,z=0\) and \(y=-2,z=0\); attach their leaves by the disjoint vertical branches at \(x=3i\), with \(w_i=(3i,-1,0)\). The edge \(v_iw_i\) is the connector. Each blue spine is a tree, and all shared vertices have union degree four. Disjoint tree arms can move all four sources to fixed separated macroscopic locations without changing the cycle calculation.

Use the blue cut between its two trees, marking connector \(i\) at \(v_i\). Contracting each tree shows
\[
T_b Z(K_b)=
\left\{x\in\mathbb F_2^m:\sum_i x_i=0\right\}.
\]
The map is a bijection: a connector vector of even total parity extends uniquely through each tree to an even graph. Thus this image has dimension \(m-1\), while the actual blue source trace is uniform on the odd-parity coset.

The red graph has zero cycle space. Choose a prefix cut of its path, with its single crossing marked at \(v_1\). Its trace is deterministically \(e_{v_1}\). The fixed physical matching event consequently has probability
\[
q=2^{1-m}.                                                     \tag{SQ5}
\]
All \(v_i\) are source-mandatory for the red graph. In the quotient they become one guaranteed source-connected class. Both source traces then become its unit vector, so
\[
q_Q=1.                                                         \tag{SQ6}
\]
Every blue source path must cross a connector and hence visit the red forced path, agreeing with the probability calculation.

The gain does not prove that the strongest old cut-family union was small. In this example one can select a red cut realizing every odd trace pattern; their physical matching events partition the blue affine space. That exponential family already has union probability one. The quotient replaces it by one sound linear certificate. It shows how an actual rank reduction can be obtained after changing the event, and what geometric fact justifies that change.

## 6. Reveal one color and collapse its actual components

There is a stronger adaptive version. Keep the same fixed FK source components, and first reveal the complete red affine odd graph
\[
\eta_r=\gamma_r\mathbin\triangle\xi_r,
\qquad \xi_r\sim\operatorname{Unif}Z(K_r).
\]
Retain all its neutral components inside \(K_r\), as well as its source component \(S_r\). On the union of the two FK vertex sets, let \(Q_{\eta_r}\) aggregate vertices by the actual red odd components; every other vertex is a singleton. Denote the class \(S_r\) by \(o\). Every quotient cell is connected in the red graph itself, so it remains contained in a union component for every possible blue cycle sample. One may additionally merge cells connected by the blue source-mandatory set, but that refinement is not needed below.

For every actual red source-separating cut, with marks at physical endpoints,
\[
Q_{\eta_r}T_r\eta_r=e_o.                                     \tag{AR1}
\]
Indeed, sum its trace over each complete red component. On every neutral component, handshaking gives zero. On the source component, the cut contains \(a\) and excludes \(b\), so the sum is one. This identity is valid even if the cut was chosen after the red reveal. Consequently no optimization over red cuts is necessary.

Now choose any blue source-separating marked cut \(T_b\), depending on the FK graphs, sources, and revealed red graph, but before sampling \(\xi_b\). The blue parameter remains independent and uniform on \(Z(K_b)\). The event
\[
Q_{\eta_r}T_b(\gamma_b\mathbin\triangle\xi_b)=e_o
\]
forces four-source joining by the component proof of (SQ2). Its conditional probability is exactly
\[
\boxed{
q_{\rm ad}(\eta_r;T_b)=
\mathbf1_{\{e_o+Q_{\eta_r}T_b\gamma_b
                 \in Q_{\eta_r}T_b Z(K_b)\}}
\;2^{-\operatorname{rank}(Q_{\eta_r}T_b|_{Z(K_b)})}.
}                                                            \tag{AR2}
\]
This is a one-color rank, with the actual red component geometry already retained in the quotient and the affine offset. It is not the rank of an unconditional replacement law. Summing over every red cycle parameter with its original weight gives
\[
P(\text{four sources joined in the odd union}\mid K_r,K_b)
\ge
2^{-\dim Z(K_r)}
\sum_{\xi_r\in Z(K_r)}
q_{\rm ad}(\gamma_r\mathbin\triangle\xi_r;T_b(\eta_r)).         \tag{AR3}
\]
In particular, one may maximize over blue cuts pointwise after the red reveal. Alternatively, one may choose a family of blue cut events and a prior after that reveal, then apply the existing second-moment certificate or a valid common-core subtraction conditionally on this fixed red record. All these choices precede the blue draw. Averaging their conditional lower bounds over all red records is an ordinary tower expectation; no success event is conditioned on and no source mass is deleted.

If the blue trace uses at most \(k\) of the red-component classes, (SQ4) applies conditionally: on affine compatibility the certificate is at least \(2^{1-k}\). In the extreme case where all blue cut marks lie in \(S_r\), total source parity makes (AR2) equal to one. More generally, the full connected red component can cover many possible blue crossing locations even when few of those locations are mandatory in the red FK graph.

This extends the choices available in a cut family fixed before both parity draws. It has not proved that a useful low-rank blue cut, or a useful conditional family of cuts, occurs with enough original critical probability. That remaining statement concerns actual red component coverage of blue source-separating cuts, including affine compatibility. It does not follow from FK support overlap or a cycle-tensor price bound.

## 7. Return to the original source weight

For fixed sources in a finite free graph, let \(E\) be the event that the red FK graph connects \(a,b\) and the blue graph connects \(c,d\). The same coupling as in the original construction gives
\[
-\tfrac12 U_4(a,b,c,d)
\ge
\mathbb E_{\omega_r,\omega_b}
 [\mathbf1_E\,q_Q(K_r,K_b)].                                  \tag{SQ7}
\]
The FK marginal and \(P(E)=G_{ab}G_{cd}\) have not changed. In (SQ7) the quotient is selected before drawing the uniform cycle parameters. The adaptive version replaces \(q_Q\) by the complete red average on the right of (AR3), or by any stronger valid conditional blue-family lower bound averaged in the same way. Multiplying these inequalities by the original nonnegative source profiles therefore retains exactly the old source normalization. An optimal graph-dependent quotient, or an optimal red-record-dependent blue cut or family, can be used at its respective permitted stage.

What remains unproved is a scale-uniform lower bound for this actual expectation. In particular, no bound here shows that a blue source-separating cut is covered by a bounded number of red/blue mandatory classes with positive source-weighted probability at criticality. Ordinary FK support overlap is not that condition. The ladder obstruction in [ladder-obstruction.md](ladder-obstruction.md) shows why a small cycle-tensor price cannot supply it by itself.
