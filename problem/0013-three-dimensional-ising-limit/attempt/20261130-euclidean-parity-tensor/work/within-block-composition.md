# Two-terminal composition inside one source block

## Result

The direct sum over articulation blocks is not the last available factorization. If a source graph is obtained by substituting connected two-terminal pieces into the edges of a coarse graph, its uniform sourced parity law factors exactly into one coarse sourced parity and independent cycle variables in the pieces. Conditional on the coarse parity, every occupied coarse edge in its source component identifies a local source component that is guaranteed to belong to the original blue source component. The normalized union formula can then be applied inside a single two-connected block.

A bounded-degree example makes this distinction quantitative. Take two parallel chains, each containing \(m\ge2\) diamonds, and let the revealed red root meet the upper midpoint of every diamond. The graph is one two-connected block. Its best single root-unit bond certificate is exactly \(1/2\), whereas the new factorization gives \(1-2^{-m}\). Including two even end pieces gives the exact odd-union joining probability \(1-2^{-m-2}\), conditional on the stated finite FK and red-background records. These odd probabilities are lower bounds for the full current union after completion is included.

This is a finite improvement of the physically sufficient certificate. It does not prove that the critical FK source graph admits such useful decompositions with positive original source-weighted probability. The coarse source-component selection remains part of the average, and a three-connected region may have no useful small-interface decomposition.

## 1. A permitted revealed record

Condition on a record \(\mathcal H\) under which a connected blue source graph \(K\) has remaining law
\[
 \eta=\gamma+\xi,\qquad
 \partial\gamma=e_c+e_d,\qquad
 \xi\sim\operatorname{Unif}Z(K).
 \tag{WC1}
\]
All linear algebra in this note is over \(\mathbb F_2\). Probability tensors have real or complex coefficients.

Let \(B_0\) be a known physical background, with a root component \(S\) containing the two red sources. The record may include the red odd graph, the independent full-current completion, and any further revealed blue cycle factors whose independence from the remaining law has been established. Actual components of that background may be contracted when evaluating a physical endpoint marking. The conditional uniform law (WC1), rather than a drawing of disjoint regions, is the required input.

Inside a larger source-block corridor, \(c,d\) may instead be the entry and exit of the block under consideration. Its local sourced component then lies in the global blue sourced component by the established corridor argument. Every connection certificate below remains a sufficient global connection event.

## 2. Exact factorization under two-terminal substitution

Suppose \(K\) is a union of connected pieces \(H_e\), indexed by the edges of a connected coarse multigraph \(M\). The edge sets of the pieces partition \(E(K)\). Each piece has two distinct ports \(u_e,v_e\), identified with the endpoints of the corresponding coarse edge. Interiors of different pieces are disjoint, and different pieces may meet only at their ports. The blue sources \(c,d\) are coarse vertices. Parallel coarse edges are permitted; loops are not needed here.

For each piece choose one fixed port-to-port chain \(\gamma_e\). A restriction \(\eta_e=\eta|_{E(H_e)}\) has zero boundary at every interior vertex, so its port boundary is either zero or \(e_{u_e}+e_{v_e}\). Write its common port parity as \(\tau_e\). The global source equation becomes
\[
 \partial_M\tau=e_c+e_d.
\]
The correspondence
\[
 \boxed{
 \eta_e=\tau_e\gamma_e+\xi_e,
 \qquad
 \tau\in\gamma_M+Z(M),
 \qquad
 \xi_e\in Z(H_e)
 }
 \tag{WC2}
\]
is a bijection. Indeed, restriction of \(\eta\) determines \(\tau\) and then \(\xi_e\); conversely the displayed formula satisfies the required internal and coarse boundaries and constructs a unique global edge vector. In particular,
\[
 \dim Z(K)=\dim Z(M)+\sum_e\dim Z(H_e).
\]
Every coarse source parity has exactly \(\prod_e 2^{\dim Z(H_e)}\) lifts. Thus (WC1) gives the exact product law
\[
 \boxed{
 \tau\sim\operatorname{Unif}(\gamma_M+Z(M)),
 \quad
 (\xi_e)_e\sim\bigotimes_e\operatorname{Unif}Z(H_e),
 \quad
 \tau\ \hbox{independent of all }\xi_e.
 }
 \tag{WC3}
\]
No coarse parity has been conditioned to a preferred value. Revealing \(\tau\) and subsequently averaging it retains its complete normalized law. Formula (WC3) is also valid when \(K\) is two-connected and has no articulation separating the pieces.

## 3. Which local source components are anchored globally

Let \(C_M(\tau)\) be the connected component of the occupied coarse graph \(\{e:\tau_e=1\}\) containing \(c\). It also contains \(d\), because these are the only odd vertices of that graph. Write
\[
 I(\tau)=\{e:\tau_e=1,\ e\hbox{ lies in }C_M(\tau)\}.
\]
For \(e\in I(\tau)\), the local parity \(\eta_e\) has exactly the two sources \(u_e,v_e\). Its component containing one port contains the other. Concatenating such local port connections along a coarse occupied path shows that this entire local source component belongs to the global blue source component.

This is the needed physical implication. An occupied coarse edge in a different, sourceless coarse component does not have this guarantee. Nor does a piece with \(\tau_e=0\), whose even subgraph can be empty or consist of several cycles. Such pieces may still help, but require a separate anchoring argument or a permitted reveal into the background.

## 4. Compose the local physical events

After \((\mathcal H,\tau)\) is revealed, choose in each piece \(e\in I(\tau)\) a port-separating bond with connected shores and a physical endpoint marking. Suppose its marked endpoints use \(k_e\) background classes, including the root class \(S\). The connected-shore theorem gives a sufficient local joining event \(E_e\) with
\[
 q_e=P(E_e\mid\mathcal H,\tau)=2^{1-k_e}.
\]
If no such selected bond is available, put \(q_e=0\). Different choices may depend on the complete coarse parity, but not on the unrevealed internal cycle variables. More generally, \(q_e\) may be the equal first and second moment of any normalized local physical witness from the common-core or Gram construction.

For \(e\in I(\tau)\), occurrence of \(E_e\) connects the root to the original blue source component. The local variables are independent by (WC3). Therefore the normalized union formula gives
\[
 \boxed{
 P(\text{four-source joining}\mid\mathcal H,\tau)
 \ge 1-\prod_{e\in I(\tau)}(1-q_e).
 }
 \tag{WC4}
\]
Empty products are one. Averaging the coarse parity and then the original record gives
\[
 \boxed{
 p_R\ge
 E_{\rm src}\,E_{\tau\mid\mathcal H}
 \left[1-\prod_{e\in I(\tau)}(1-q_e)\right]
 \ge (1-e^{-1})
 E_{\rm src}\,E_{\tau\mid\mathcal H}
 \min\left\{\sum_{e\in I(\tau)}q_e,1\right\}.
 }
 \tag{WC5}
\]
The outer measure is the unchanged source-weighted FK/parity law. A favorable decomposition or coarse record must retain its indicator in (WC5). In particular, if under that full law the event of having at least \(m\) selected anchored pieces with \(k_e\le k_0\) has probability \(\rho\), then
\[
 p_R\ge \rho\left[1-(1-2^{1-k_0})^m\right].
 \tag{WC6}
\]
Neither \(\rho\) nor the number of useful pieces has been estimated below in the critical model.

For a blue source corridor containing several original blocks, apply (WC2)--(WC4) separately inside each block. Conditional on all coarse parities, all remaining local cycle factors are independent. The same union product then runs over the anchored pieces of every corridor block. The two-terminal decomposition is consequently compatible with, and can refine, the earlier articulation-block formula.

## 5. A single two-connected block with an exponential improvement in the failure bound

### The graph and the background

For each sign \(\sigma\in\{+,-\}\), take a chain of \(m\ge2\) diamonds. Its junctions are
\[
 v_0^\sigma=c,\quad v_m^\sigma=d,
 \quad v_1^\sigma,\ldots,v_{m-1}^\sigma.
\]
Diamond \(i\) has two new midpoints \(a_i^\sigma,b_i^\sigma\) and the four edges
\[
 v_{i-1}^\sigma a_i^\sigma,\quad a_i^\sigma v_i^\sigma,
 \quad
 v_{i-1}^\sigma b_i^\sigma,\quad b_i^\sigma v_i^\sigma.
\]
The two chains share only \(c,d\). Let the known background root component \(S\) contain every \(a_i^\sigma\), contain no junction or \(b_i^\sigma\), and join these root vertices outside the blue graph. All other blue vertices are separate background classes. In this example the background is only a fixed red odd source path, and every displayed exact probability refers to the odd union conditional on this red record and the fixed finite blue FK graph. Independent full-current completion can increase the joining probability.

The blue graph is two-connected. Removing a midpoint leaves its diamond connected through the opposite branch. Removing an interior junction leaves the portions on its two sides connected through the other entire chain and the two sources. Removing either source leaves both chains connected at the other source. Thus the previous source-block decomposition supplies just one block.

The graph has maximum blue degree four. A finite three-dimensional lattice subdivision realizes its incidences and an external red source path through the \(a\)-vertices, with no other blue/red vertex intersection. The two initial diamonds may be kept as local lattice gadgets around \(c\), so that their upper and lower midpoints remain adjacent to \(c\); the remaining finite connections can be routed at separated lattice heights. Subdivision leaves all cycle-parity and source-connection calculations unchanged. This is a finite source-compatible example, not a lower bound for its occurrence under a critical FK law.

### The best single global bond

There is a root-avoiding \(c\)-to-\(d\) path using the \(b\)-midpoint in each diamond of either chain. Every source-separating cut therefore contains an edge of that path, both of whose endpoints are outside \(S\). Any root-touched physical marking uses at least two classes. Hence every global root-unit bond certificate is at most \(1/2\).

Equality is attained by \(A=\{c\}\). Its complement is connected. Mark the two edges to \(a_1^+,a_1^-\) at their root endpoints, and mark the two edges to \(b_1^+,b_1^-\) at \(c\). Exactly two classes are used, so
\[
 \max_{\text{one root-unit bond}}q=\frac12.
 \tag{WC7}
\]
The equality refers specifically to the selected root-unit affine event for a single bond. It does not upper-bound all possible witnesses supported on a whole cut output.

### Coarse parity and local cycles

Replace each diamond by one coarse edge. The coarse graph is a cycle made from two parallel \(m\)-edge chains. Its sourced parity has exactly two equally likely configurations: one entire chain is occupied and the other is unoccupied.

On the occupied chain, each diamond independently chooses its upper or lower port-to-port path, each with probability \(1/2\). Each upper choice hits \(S\). Formula (WC4) applied to these \(m\) anchored pieces gives
\[
 P(\text{odd joining}\mid\text{stated records})\ge 1-2^{-m}.
 \tag{WC8}
\]
This tends to one despite the best single global bond value remaining \(1/2\), and despite the whole graph remaining one original source block.

On the unoccupied coarse chain, each diamond independently contains either its entire four-cycle or no edge. The first diamond is anchored at \(c\), and the last is anchored at \(d\). If either four-cycle is present, it hits \(S\) and joins the sources. These are two distinct independent cycle bits because \(m\ge2\). Together with the \(m\) upper-path tests on the occupied chain, they give \(m+2\) independent success tests of probability \(1/2\).

Conversely, if all occupied-chain choices are lower paths and both end diamonds of the unoccupied chain are empty, the blue source component avoids \(S\). The unoccupied chain's interior cycles cannot reach either source through its empty end diamonds. The background has no other contact with the blue graph, so they cannot attach the source component indirectly. Consequently
\[
 \boxed{P(\text{odd joining}\mid\text{stated records})=1-2^{-m-2}.}
 \tag{WC9}
\]
The same expression follows from revealing those two even endpoint cycle bits as background data and then applying the sourced-piece product on the unrevealed occupied chain. The original probability of every reveal outcome is retained. This realizes the principle that an even piece must be physically anchored before it can be used as an independent opportunity.

## 6. What the tensor composition retains

The normalized conditional probability tensor in (WC3) is
\[
 P_K=P_M\otimes\bigotimes_e P_{Z(H_e)}
\]
after the explicit affine parametrization (WC2). The formula is a probability factorization with a fixed normalization and fixed source boundary. It is not an assertion that the physical tensors at every spatial placement have equal Euclidean spectral prices.

The coarse source-component test selects which local event covectors are physically sufficient. Those covectors depend on \(\tau\), so they must be contracted after the coarse state has been exposed, then averaged with \(P_M\). Contracting them before this selection, or retaining only a homogeneous spectral price, loses the very information used in (WC4). In the diamond example, the one global coarse bit determines which chain carries a sourced path and which carries an even subgraph. Treating both chains as independently sourced would change the law.

The elementary two-terminal pieces in this note give a place where the tensor-inspired organization produces a stronger connection certificate without changing the original source weights. The unresolved part remains the geometry of useful pieces under those weights.

## 7. A limit of arbitrary adaptive gluing

Partial linear exposure also preserves a uniform residual affine law, but does not by itself authorize the independent product formula. For a general adaptive sequence of exposed affine tests, let \(h_i\) be the conditional success probability before test \(i\). A naive bound using \(1-E\prod_i(1-h_i)\) is false: take a first test of probability \(1/2\), then repeat the same test. The second conditional hazard is one following success and zero following failure. The actual union probability is \(1/2\), while the naive expression is \(3/4\).

For completeness, let \(T\) be the first successful test and let \(\mathcal F_i\) contain the full observations through step \(i\). Define \(h_i=P(E_i\mid\mathcal F_{i-1})\). The process
\[
 M_n=\mathbf1_{\{T>n\}}
       \exp\left(\sum_{i=1}^n h_i\right)
\]
is a nonnegative supermartingale: conditionally on a surviving history its one-step expectation is multiplied by \(e^{h_i}(1-h_i)\le1\), and after success it is zero. Thus, for \(\Lambda_n=\sum_{i=1}^n h_i\),
\[
 P(T>n,\Lambda_n\ge L)\le e^{-L},
 \qquad
 P(T\le n)\ge P(\Lambda_n\ge L)-e^{-L}.
 \tag{WC10}
\]
For affine tests the hazard can be computed from the residual innovation rank and compatibility indicator. This still requires an estimate of the original-law distribution of the accumulated hazards. The factorization (WC3) is stronger in its domain: it supplies actual independent local variables after a fixed coarse reveal, making (WC4) valid with no adaptive-survival correction.

## 8. Reveal the neutral factors before contracting the background

There is a complementary exact improvement before applying either the original block formula or (WC5). Conditional on the full blue auxiliary FK graph, decompose its cycle space over its graph blocks and connected components. Choose the source chain inside the original two-terminal block-cut corridor. Every factor outside that corridor, including every factor in a different FK component, is then sourceless and independent of all retained source-block factors.

Reveal all these neutral cycle variables and denote their actual odd union by \(\eta_{b,\mathrm{neutral}}\). Replace the known background by
\[
 B_0^+=B_0\cup\eta_{b,\mathrm{neutral}}.
 \tag{WC11}
\]
The retained blue affine law is unchanged. The physical joining calculation now uses the complete revealed neutral union rather than discarding it. Every neutral record must subsequently be averaged with its original product-uniform probability; there is no condition that a selected neutral cycle be occupied.

For any fixed retained cut and endpoint marking, let \(Q\) and \(Q^+\) be the old and new component quotients. There is a merging map \(R\) with \(Q^+=RQ\). Thus the old root-unit event implies the new one:
\[
 QT\eta=e_o
 \quad\Longrightarrow\quad
 Q^+T\eta=Re_o=e_{o^+}.
 \tag{WC12}
\]
This proves pointwise monotonicity of the sufficient event under the neutral reveal. For a root-touched bond the number of used classes can only decrease. Optimization over bonds can further create a certificate where none existed before. If the enlarged root already contains a blue source or a mandatory vertex of the retained source corridor, joining is forced and the local value is one. These statements also apply to the full-current background from the independent auxiliary-FK coupling; the reveal concerns actual independent blue parity factors, not an added current.

### A sharp improvement from zero to an almost-certain event

Let the retained blue core be a simple cycle with sources \(c,d\), hence two possible source arcs. At \(m\) distinct internal vertices of each arc attach one dangling blue cycle, sharing only its attachment vertex with the core. Let each dangling cycle have a different vertex on a single known red source component \(S\), while \(S\) avoids the entire core. Use no other background identifications. As in the diamond example, the exact calculation conditions on the stated finite FK graph and a red odd source path, and concerns their odd union before full-current completion. It therefore supplies a lower bound, rather than an equality, for full-current joining with unconditioned completion.

The source core chooses either arc with probability \(1/2\). Every dangling cycle independently is either empty or fully occupied, with probability \(1/2\) each. The blue source component meets \(S\) exactly when at least one of the \(m\) dangling cycles attached to its chosen arc is occupied. Therefore its exact odd joining probability is
\[
                 1-2^{-m}.
 \tag{WC13}
\]
Before the neutral reveal, \(S\) misses the two-terminal core, so the root-touched bond family on the retained graph is empty and its certificate is zero. After the reveal, the enlarged root meets both core arcs, exactly one arc, or neither. The optimized core bond value is respectively \(1\), \(1/2\), or \(0\): a cycle source cut crosses the two arcs once each, so marks in the root can cover both edges exactly when both arcs were acquired. Each arc is acquired independently with probability \(u=1-2^{-m}\). The original neutral average is consequently
\[
 u^2+\tfrac12\,2u(1-u)=u=1-2^{-m},
\]
recovering the exact odd-union probability conditional on these records without sacrificing any neutral-reveal mass. The graph has bounded degree and admits a three-dimensional lattice subdivision together with an external red source path through the specified contact vertices. As with the diamond example, no critical probability for this graph record is asserted.

The original removal of off-corridor factors was a valid lower-bound reduction. This example shows why revealing and retaining their physical connectivity can be strictly stronger than merely integrating them out of the retained tensor.

## 9. Remaining critical estimate

The new target inside a large source block is the explicitly weighted quantity
\[
 E_{\rm src}\,E_{\tau\mid\mathcal H}
 \min\left\{
   \sum_{e\in I(\tau)}2^{1-k_e^*},1
 \right\},
 \tag{WC14}
\]
possibly after sound neutral-cycle reveals have enlarged the background. A positive lower bound along an unbounded critical sequence would supply a positive connection floor through the original switching and source-normalization factor.

No such lower bound is obtained here. If a large region has no nontrivial two-terminal separators, the decomposition into single edges merely exposes the original entire blue parity as its coarse state, and (WC14) may be as difficult as the initial connection problem. The finite diamond family demonstrates an actual gain where internal interface structure exists; it gives no comparison of its probability with that of the difficult three-dimensional critical records. An application must estimate the useful decomposition and the anchored coarse component jointly under their original mass.

## Reference

* [Connected-shore rank and root-unit probability](quotient-rank.md), QR6--QR7.
* [Normalized union composition](normalized-gluing.md), Sections 1--3.
* [Full-current background coupling](contact-activation.md), Sections 1--4.
* [Source-block reduction](source-block-reduction.md).
