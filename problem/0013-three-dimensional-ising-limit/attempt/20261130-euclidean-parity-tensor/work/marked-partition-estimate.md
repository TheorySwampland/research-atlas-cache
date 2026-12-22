# Original-law cost and error for a marked partition interface

Date: 2026-12-01. Status: proved consequences of the original-source-weighted full-current envelope from [critical-bond-cost.md](critical-bond-cost.md). The new conclusions are an annealed cost for fixed macroscopic crossing seeds, a one-sided compression bound that can be much smaller than worst-row total variation, and a quantitative cost for selecting an interface adaptively. They do not give a positive scale-uniform connection lower bound.

The distinction is between a conditional finite kernel and the original mass on which that kernel is used. A four-port cycle has a normalized alternating-pairing row of weight one, with two channels of probability one half. If its four physical ports are fixed, source-free, and mutually separated on scale \(R\), the original probability of obtaining that four-odd-port row is at most \(C A_R^2/R^3\le C/R^2\). This vanishes without a bounded-height assumption. Larger port bundles or a genuinely adaptive choice can avoid this particular bound, but their size or information must remain in the calculation.

## 1. Original law and inherited input

Keep the exact critical coupling, the two original source-current laws with pairing \(ac\mid bd\), the four fixed nonnegative profiles, their positive near/far ratio, and the unchanged two-point source normalizers. Let \(\mathbf P_R\) be this original probability law and let
\[
 \mathcal H=\operatorname{supp}(n_1+n_2)
\]
be the complete physical support, including its exterior and every neutral component. The independent auxiliary FK construction is used only to expose the correct conditional uniform parity laws; its FK edges need not themselves belong to \(\mathcal H\).

Work in the fixed source-free window and on the inherited SQ sequence. Write
\[
 h_R=R^{-3/2}A_R,\qquad
 \mathcal L_R=1+\log_+(R/A_R^2),\qquad A_R\ge c>0.
\]
The input [CB4--CB6](critical-bond-cost.md) is
\[
 \mathbf P_R(x\leftrightarrow y\text{ in }\mathcal H)
 \le [G_c(x-y)+C h_R]^2.                    \tag{MP1}
\]
For source-free points at mutual distance between \(c_0R\) and \(C_0R\), the same SQ envelope gives \(G_c(x-y)\le C h_R\), and therefore
\[
 \boxed{\mathbf P_R(x\leftrightarrow y\text{ in }\mathcal H)
       \le C h_R^2=C A_R^2/R^3\le C/R^2.} \tag{MP2}
\]
For the last inequality, the actual definition in [WC4][WC] is
\(h_R=G_c(n_Re_1)\) with \(n_R\asymp16R\). The inherited three-dimensional infrared bound \(G_c(x)\le C/(1+|x|)\) therefore gives \(h_R\le C/R\), equivalently \(A_R^2\le CR\). This uses the physical two-point height, not a free choice of a comparison envelope.
All geometric constants below are fixed before sampling. In particular, they cannot depend on a successful blue cycle draw.

For a small box \(Q_\ell(z)\) whose fixed macroscopic neighborhood remains in the same source-free window, [CB9](critical-bond-cost.md) gives
\[
 \mathbf P_R\bigl(Q_\ell(z)\leftrightarrow
                       \partial Q_{8L}(z)\text{ in }\mathcal H\bigr)
 \le p_{R,\ell}:=
       \min\{1,C\ell^2A_R^2\mathcal L_R/R\},
 \quad L=\lfloor\kappa R\rfloor,
 \quad1\le\ell\le L/4.                    \tag{MP3}
\]
The estimate is uniform over centers in a fixed smaller source-free window. For example, centers in \(Q_L\) are permissible when \(Q_{16L}\) has the source margin used in that note. The sources then lie outside every \(Q_{8L}(z)\). No bounded-height subsequence is asserted to exist.

## 2. A fixed four-port crossing row has a paid original mass

Fix four distinct physical vertices \(T=\{x_1,x_2,x_3,x_4\}\) in the source-free region, all mutually separated by distances comparable to \(R\). On any allowed revealed record, choose a finite blue parity piece \(D\), and let \(F\) be any event on which the occupied blue edge set in this piece has boundary exactly \(T\):
\[
 F\subseteq\{\partial(\eta_b|_D)=T\}.
\]
The piece and the eligibility event may depend on the revealed FK/background record. What remains fixed here is the physical four-point set \(T\). Even adaptive selection of \(D\) cannot evade the following pathwise implication.

Every connected component of an edge set contains an even number of its odd-degree vertices. Hence, on \(F\), either the four ports lie in one occupied local component or they lie in two components each containing two ports. In either case
\[
 2\mathbf1_F
 \le \sum_{1\le i<j\le4}
       \mathbf1_{\{x_i\leftrightarrow x_j\text{ in }\mathcal H\}}.
                                                        \tag{MP4}
\]
The occupied native blue edges are physical current edges, so passing to the full union only enlarges these connection events. Taking the original expectation proves
\[
 \boxed{
 \mathbf P_R(F)\le\frac12\sum_{i<j}
      \mathbf P_R(x_i\leftrightarrow x_j\text{ in }\mathcal H)
      \le C A_R^2/R^3.
 }                                                      \tag{MP5}
\]

For a multi-terminal factorization, let \(\mathscr R\) denote the permitted record, let \(\mathcal C_A(\mathscr R)\) be its coarse affine syndrome space, and let \(E\) be the record event where the selected piece is eligible. Its four-port row weight is exactly
\[
 \alpha_R=
 E_{\mathbf P_R}\left[
  \mathbf1_E\frac1{|\mathcal C_A(\mathscr R)|}
  \sum_{b\in\mathcal C_A(\mathscr R)}
        \mathbf1_{\{b_D=\mathbf1_T\}}
 \right],                                               \tag{MP6}
\]
where the boundary indicator in the sum is read from the local syndrome coordinate of \(b\). If there are additional local ports, their boundary coordinates must be zero. By the exact factorization, (MP6) equals the probability of the corresponding event \(F\), so \(\alpha_R\le C A_R^2/R^3\). There is no division by \(\mathbf P_R(E)\).

Every stochastic connection certificate supported on this row has unconditional value at most \(\alpha_R\), irrespective of how useful the conditional alternating pairing is. In particular, a conditional \(1/2\) in a cycle kernel cannot be treated as a critical-scale \(1/2\) lower bound. This is a cost for transferring one fixed spatial seed; it does not bound the contribution of all random four-port pieces at once.

If the conditional syndrome-row weight is at least \(w_0>0\) throughout \(E\), then (MP6) also yields \(\mathbf P_R(E)\le C A_R^2/(w_0R^3)\). A finite spatial catalogue can be paid explicitly: if an adaptive selector chooses among \(M_R\) predetermined four-point sets of the same geometry, its selected four-odd-port event is contained in the union of their events. Its original mass is at most \(CM_RA_R^2/R^3\). A fixed positive contribution therefore requires \(M_R\ge cR^3/A_R^2\ge c'R^2\), and at bounded height at least order \(R^3\) possible four-point sets. This counts a decoded catalogue of physical locations, not a general algebraic tensor rank.

The factor two in (MP4) generalizes. If an edge set has exactly \(k\) distinct odd ports, with even \(k\), its components contain at least \(k/2\) connected unordered port pairs. Thus, for a fixed port set \(T\) of size \(k\),
\[
 \mathbf P_R(\partial(\eta_b|_D)=T)
 \le\frac2k\sum_{\{x,y\}\subset T}
        [G_c(x-y)+Ch_R]^2.                              \tag{MP7}
\]
The geometry only enters through the displayed pair distances. The statement does not require a cycle-shaped piece or independent local channels.

## 3. Port bundles retain a physical interface budget

Let \(V_1,\ldots,V_4\) be deterministic finite vertex sets in the source-free region, mutually separated by at least \(c_0R\), and contained in a region of diameter \(C_0R\). A certificate that requires any physical connection between two different port bundles is supported on
\[
 \mathcal E_V=
 \bigcup_{i<j}\bigcup_{x\in V_i,y\in V_j}
                  \{x\leftrightarrow y\text{ in }\mathcal H\}.
\]
Equation (MP2) and the union bound yield
\[
 \boxed{
 \mathbf P_R(\mathcal E_V)
 \le\min\left\{1,
 C\frac{A_R^2}{R^3}\sum_{i<j}|V_i||V_j|\right\}.
 }                                                      \tag{MP8}
\]
No conditional independence is used. The same upper bound applies to the expectation of any \([0,1]\)-valued lower certificate supported on \(\mathcal E_V\).

If all four bundles have size at most \(M_R\), obtaining a contribution at least a fixed \(\delta>0\) through this particular certificate requires
\[
 M_R\ge c\sqrt\delta\,R^{3/2}/A_R
       \ge c'\sqrt\delta\,R.                         \tag{MP9}
\]
Thus replacing a physical port bundle by one abstract color leg does not make its original mass free. On a bounded-height branch, comparable fixed bundles need at least order \(R^{3/2}\) physical sites for this necessary condition. The condition is not sufficient, and it is not a lower bound on a tensor rank: it counts physical candidate endpoints in this fixed-interface construction.

Random background-component labels are not deterministic port sets. A component contracted to one label can have many possible contact sites, and those sites depend on the same graph whose connection is being tested. In that case (MP8) cannot be applied after conditioning and forgetting the selection law. Sections 4--5 provide a separate way to keep that dependence visible.

## 4. A marked compression error can be smaller than row-wise total variation

Consider a valid partition contraction of the original remaining blue parity, conditional on its allowed record. It may be exact for the full remaining graph, or it may be an existing lower certificate obtained by keeping only a valid subset of its connections. Write \(J\) for its source-connection indicator in the resulting joint original probability space.

For each chosen local piece, replace its partition \(\pi\) by a random refinement \(\rho\preceq\pi\), meaning that every block of \(\rho\) is contained in a block of \(\pi\). Use a stochastic refinement kernel and keep the original syndrome distribution. The replacement is a certificate operation: every asserted connection is still a true physical connection, but some true connections may be forgotten. It need not be the parity law of a new graph and is not asserted to be a new Ising model. Conditional independent refinement randomizations preserve the product form of the local kernels if that form is desired.

The join operation is monotone in the partition order. Consequently the refined indicator \(\widetilde J\) obeys
\[
 0\le\widetilde J\le J\le1
 \quad\text{pointwise}.                               \tag{MP10}
\]
Assume that all altered pieces lie inside one fixed \(Q_\ell(z)\) from (MP3). Here containment means the physical support and endpoints of their edges lie in that box; placing abstract contracted labels in a small box does not suffice, because a background class can extend far away. If \(J=1\) and \(\widetilde J=0\), a physical source-joining component must meet at least one altered piece. Otherwise an original source-joining path avoids every altered local relation and remains certified. This component contains a physical source outside \(Q_{8L}(z)\), so
\[
 \{J=1,\widetilde J=0\}
 \subseteq
 \{Q_\ell(z)\leftrightarrow\partial Q_{8L}(z)
                               \text{ in }\mathcal H\}.
\]
Therefore
\[
 \boxed{
 0\le E_{\mathbf P_R}J-E_{\mathbf P_R}\widetilde J
 \le p_{R,\ell}.
 }                                                      \tag{MP11}
\]
The bound does not count the number of modified cycle variables or local kernels inside the same box. They may all be replaced by their discrete partition. Worst-row total variation can then be one, while their combined error for the marked source event is at most (MP3).

For deterministic boxes \(Q_{\ell_j}(z_j)\), the same pathwise argument gives
\[
 \boxed{
 0\le E J-E\widetilde J
 \le\min\left\{1,\sum_j
           C\ell_j^2A_R^2\mathcal L_R/R\right\}.
 }                                                      \tag{MP12}
\]
Overlaps do not invalidate this upper bound. No local-source normalizer is replaced, and no favorable-record probability is omitted. If \(J\) was already a lower certificate for full joining, the refined contraction is a further lower certificate; (MP11)--(MP12) compare the two certificates, not the complete current law to a different current model.

On a bounded-height branch, modifying \(m_R\) fixed-radius regions has vanishing marked error when \(m_R=o(R/\log R)\). This permits a genuinely weaker norm than uniform row-wise total variation for a sparse collection of physical edits. It does not justify deleting a tiling of the whole scale-\(R\) region: the displayed bound is then generally trivial. Nor does it permit splitting a large-diameter piece into artificial small boxes without the exact syndrome and partition gluing laws.

## 5. Adaptive selection must retain its information

Suppose a selector chooses a box from a fixed family \(\{Q_\ell(z_j)\}_{j\in\mathcal J}\) satisfying the uniform margin in (MP3). Let \(X\) be its chosen label, possibly depending on the observed physical support and auxiliary FK/background data. Define
\[
 \delta=P\bigl(Q_\ell(z_X)\leftrightarrow
                     \partial Q_{8L}(z_X)\text{ in }\mathcal H\bigr).
\]
The naive inequality \(\delta\le p_{R,\ell}\) is false for adaptive selection. Two paid replacements are available.

### A finite label budget

If the label has at most \(M\) possible decoded boxes, then the selected-arm event is contained in the union of those \(M\) fixed arm events. Hence
\[
 \boxed{\delta\le\min\{1,Mp_{R,\ell}\}.}              \tag{MP13}
\]
The result also holds if the decoding uses a random seed \(U\) independent of the original graph, with at most \(M\) boxes for each fixed seed. It follows by conditioning on \(U\), applying the deterministic union bound, then averaging.

In the nontrivial regime, an adaptive selected box carrying a macroscopic arm with probability at least \(\delta_0>0\) therefore needs
\[
 M\ge c\delta_0 R/(\ell^2A_R^2\mathcal L_R).         \tag{MP14}
\]
On a bounded-height branch at fixed \(\ell\), this is at least order \(R/\log R\) distinct possible locations. It is a budget for an explicitly decoded physical location, not a claim that every tensor network needs this bond dimension. Encoding an arbitrary location in the already revealed record simply retains this positional information outside the tensor; it does not remove it from the construction.

### An information budget

For a countable label set, write \(I(\mathcal H;X)\) for mutual information, with natural logarithms. Under the product reference law \(P_{\mathcal H}\otimes P_X\), the selected-arm event has probability
\[
 q=\sum_jP(X=j)P(E_j)\le p_{R,\ell},
 \quad E_j=\{Q_\ell(z_j)\leftrightarrow\partial Q_{8L}(z_j)}.
\]
Apply the log-sum inequality to the event and its complement. This is the elementary two-cell form of relative-entropy monotonicity, and gives
\[
 I(\mathcal H;X)
 \ge \delta\log\frac\delta q
       +(1-\delta)\log\frac{1-\delta}{1-q}
 \ge \delta\log\frac1{p_{R,\ell}}-h_2(\delta),        \tag{MP15}
\]
where \(h_2(t)=-t\log t-(1-t)\log(1-t)\). The second inequality is valid for every \(\delta\), including \(\delta<p_{R,\ell}\), since the omitted term \(-(1-\delta)\log(1-q)\) is nonnegative. When \(q=0\), a positive \(\delta\) gives infinite relative entropy and the inequality has its usual extended meaning.

Thus, for \(0<p_{R,\ell}<1\),
\[
 \boxed{
 \delta\le
 \min\left\{1,
 \frac{I(\mathcal H;X)+\log2}{\log(1/p_{R,\ell})}\right\}.
 }                                                      \tag{MP16}
\]
With an independent decoding seed \(U\), the same proof uses the reference law \(P_{\mathcal H}P_{X\mid U}P_U\), and replaces \(I(\mathcal H;X)\) by \(I(\mathcal H;X\mid U)\). The graph is independent of \(U\), so each fixed decoded location still obeys (MP3).

Equations (MP15)--(MP16) apply even if the selector observes more than the physical support. They bound the information about \(\mathcal H\) that remains in its location label. Data processing also bounds this information above by the information retained from a larger revealed record. At bounded height and fixed radius, a selected arm with fixed positive probability requires information of order \(\log R\). A zero-information choice obeys the sharper original bound \(\delta\le p_{R,\ell}\).

For the adaptive version of Section 4, the compression loss is at most this \(\delta\). Hence a selector carrying \(o(\log(1/p_{R,\ell}))\) mutual information has vanishing marked compression loss whenever \(p_{R,\ell}\to0\). This is a sufficient error criterion, with its original-law dependence explicit; it is not a construction of a useful low-information selector or a lower estimate for connection. If the selector observes the remaining blue cycle itself, the refinement and error bound remain valid as pathwise lower certificates, but the former conditional product form of the local kernels need not survive. A compressed tensor contraction must retain the selector state or restrict the choice to an allowed pre-reveal record; the information estimate does not create conditional independence.

## 6. Consequence for the tensor-inspired route

The fixed \(C_4\) row is an exact finite positive kernel. Equations (MP5)--(MP9) identify the missing cost when its ports are interpreted as fixed macroscopic physical sites or bundles. Equations (MP11)--(MP12) show that positivity-preserving refinement can use a marked, source-averaged error estimate substantially weaker than worst-row total variation. Equations (MP13)--(MP16) state precisely what changes if the location is selected from the current geometry.

These results leave a specific viable task: construct a normalized stochastic partition approximation that retains the random large physical port bundles, or accounts for the information used to find them, and then prove that its retained source-joining mass stays positive. A homogeneous Euclidean-price estimate, a conditional finite seed, or a discarded coordinate record does not provide that mass. No assumption about a Gaussian field is used here, and no bounded-height SQ branch is postulated.

All statements use the original full exterior. The finite partition identities are applied before free-volume exhaustion at each fixed \(R\); the local support events in (MP3) and the pair envelope in (MP1) already have the required infinite-free interpretation. The source weights and their normalizers are unchanged throughout.

## Source

* [Critical source-law cost](critical-bond-cost.md), CB4--CB9: the proved full-union envelope and small-box arm estimate used as inputs.
* [Native window experiment][WC], WC4: the definition \(h_R=G_c(n_Re_1)\), \(n_R\asymp16R\), and the inherited SQ comparisons.
* [Multi-terminal partition factorization](multi-terminal-partition-tensor.md), Sections 1--2 and 6: the exact syndrome law, partition join, and finite four-port kernel.
* [Normalized gluing](normalized-gluing.md), Sections 1 and 8: retain the original favorable-record mass when averaging a conditional certificate.

All bounds and the relative-entropy calculation in this note are proved directly from those stated inputs. No numerical experiment or additional critical exponent is used.

[WC]: https://github.com/TheorySwampland/ising-model-cache/blob/768da88023e158f48f0911797915bda126b4b060/research/critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md
