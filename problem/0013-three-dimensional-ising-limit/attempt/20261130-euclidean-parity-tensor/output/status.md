# Status

**State.** Open. For deterministic four-terminal geometry at scale \(R\) on the square-marginal branch, two original native backbones share a bond in a specified distant cube of radius \(s\) with probability \(s^3R^{-3+o(1)}\), \(1\le s\le cR\). All source partners, target location and path priorities may be specified in advance. At fixed macroscopic aspect ratio the resulting negative four-spin cumulant is \(R^{-3+o(1)}\); its ratio to the Wick products can still tend to zero. [Two-current measurement and exact-scale estimate](../work/remote-native-meeting.md#four-deterministic-sources-and-an-arbitrary-target-direction).

The derivative bound for a native traversal, a thermal Gram comparison at the source, and diagonal reflections yield a lower estimate matching the ordered two-leg upper bound to subpower accuracy. This gives the sharp excursion exponent \(-3(1-\alpha)/2\) for a bridge with fixed endpoints \(R^{\alpha+o(1)}\) apart returning from distance \(R\), and also matches the exponent of hitting a prescribed remote cube. [Energy and native occupation](../work/energy-native-excursion.md).

A single sourceless parity current with uniform local matchings supplies a closed trail across two macroscopic windows at cost \(R^{-o(1)}\) as a probability lower bound. The transfer to two original source currents gives a disjunction between direct native attachment and a four-terminal component containing a closed trail through both windows. For a return to a prescribed starting source with a far terminal there is also an exact formula in terms of the finitely many incident strands. [Paired vacuum](../work/paired-vacuum-loop.md) · [Macroscopic relay](../work/macroscopic-loop-relay.md) · [Source return](../work/source-rooted-return.md) · [Two switches](../work/return-switching.md).

## Earlier interlaced order estimate

**Earlier state.** Open. Two independent native backbones on the original critical sourced currents can realize the interlaced orders \(1234\) and \(2413\) at growing separations. The fixed-size construction gives a positive conditional probability per visited cube. After revealing red, the first approach by blue has probability at least \(e^{-Cg}\) of being routed through four actual red sites separated on scale \(g\), in the sense of the first-entry comparison (F1). Independently randomizing incident bond priorities at each vertex is part of this estimate. Both current endpoints in each pair retain their original two-point weight and normalization. [First-approach estimate](../work/first-approach-order.md) · [Physical subdivision](../work/local-interlaced-contact.md).

## The remaining two-scale question

In the same original experiment, one path visits \(x\), goes out to distance \(D\), then returns within \(t\) of \(x\). The other path only needs to come within \(t\) of \(x\) once. If \(t=R^{\alpha+o(1)}\), \(D=R^{\beta+o(1)}\) with \(0\le\alpha<\beta\le1\), the probability of this event on the square-marginal branch is at most \(R^{-3(\beta-\alpha)/2+o(1)}\). The corresponding finite-radius bound converts any measured probability into a lower bound for the physical Binder deficit at a fixed multiple of \(D\). A probability lower bound exceeding this exponent on an unbounded sequence would exclude the all-Gaussian alternative. When the excursion crosses a fresh coordinate plane, comparison to a reflected terminal removes the thermal factor at scale \(D\). [Native return](../work/native-excursion-return.md) · [Reflection at the first visit](../work/reflected-native-excursion.md).

At every sufficiently large \(R\) a subdivision of the complete graph on four vertices with branch sites separated by \(3g\) and at least \(g^4\) genuine interlaced quadruples has probability at least \(c e^{-Cg}/[b_R^4\ell_R^4(g+\ell_R)^2]\), \(1\le g\le c_0R\), \(b_R=1+B_{C_0R}\), \(\ell_R=\log(2+b_R)\). All four sites of each constructed tuple have comparable distances. Even summing every tuple of diameter bounded by any fixed power of \(b_R\) contributes at most \(b_R^{-3+o(1)}\) to the normalized four-visit test on the square-marginal branch. The lower bound for the mixed-scale excursion remains missing. [Construction (L3)–(L4)](../work/local-interlaced-contact.md) · [Scale cutoff (F4)](../work/first-approach-order.md).

A separate finite-scale obstruction gives an extra \((r/D)^3\) when the four interlaced near visits consist of two close pairs of diameter \(r\) separated by \(D\). The sharp-length comparison also improves the ordinary native meeting estimate and supplies unconditional radii with both fixed positive Wick weight and probability at least \(c\log R/[b_R^4\ell_R^4]\). [Packed visits (I5)–(I6)](../work/interlaced-approach.md) · [Thermal scale selection (S2)–(S5)](../work/thermal-shell-contact.md).

**Earlier state.** Open. At every sufficiently large radius in the critical three-dimensional nearest-neighbor free Ising model, the probability that two original sourced backbones meet in a fixed source-free slab obeys
\[
 \Pr(\Gamma_1\cap\Gamma_2\cap W_R\ne\varnothing)
     \ge c\, b_R^{-4}[\log(2+b_R)]^{-6},
 \qquad b_R=1+\sum_{|x|_\infty\le C_0R}G(x)^2 .
\]
Four fixed separated smooth profiles and their ordinary two-point pair normalizations are used at every radius. This bound can vanish with the critical bubble. On the square-marginal branch it gives an explicit form of the earlier subpower rate. [Finite-radius proof](../work/bubble-native-intersection.md).

## Visit order at four shared sites

When the red backbone first visits four distinct shared sites in order \(1234\) and the blue in order \(2413\) or \(3142\), their six magnetic legs form the complete graph \(K_4\). Its anchored magnetic sum at diameter \(D\) is comparable to the sum of the **cubes of individual shell weights**, \(\sum_j a_j^3\), for \(a_j=2^{3j}G(2^je_1)^2\) and \(a_0=1\). The expected number of such quadruples in the actual pair law is at most \(CJ\sum_j a_j^3\), with \(J=R^3h_1h_2\) from the two source factors. A positive limsup of this expectation divided by \(JB_D^3\) would certify non-Gaussianity on possibly smaller scales through the fixed broad Binder probe. The probability of a single exact intersection does not supply that input. [Four-point criterion](../work/native-order-affinity.md#four-common-sites-in-incompatible-visit-orders).

For general joint orders a ranked spanning tree determines which scale sums are independent. Equations (V1)–(V4) give a two-sided finite-radius formula and at least two powers of maximal normalized shell mass as suppression for any pair that admits no common recursive split. Under slow variation the pairwise normalized magnetic contraction tends to the probability that the orders agree on a random binary interval tree. Its row sum is \(2^k\), and coinciding orders retain an entire factor \(B_D^k\) in the unnormalized diagram. An auxiliary hierarchical site-set model also shows why local occupation bounds and order upper bounds alone allow the literal meeting probability to decay. [Finite-radius contraction](../work/primitive-visit-order.md) · [Limiting matrix](../work/hierarchical-chain-contraction.md) · [Hierarchical example](../work/native-order-affinity.md#a-normalized-hierarchy-that-attains-the-bubble-cost).

At polynomial gap \(g\asymp R^\gamma\), the square-marginal probability of \(R^\mu\) approaches packed at separation \(s\ge20(g+1)\) is at most \(\exp[-R^{\mu/2-o(1)}]\). A bubble-dependent tail holds without the exponent hypothesis. At each prescribed cell scale, truncating actual overlap counts from both ends also gives a lower bound for multiple separated cells with exact meetings when their mean is large enough. [Packing and multiplicity estimates, (P1)–(P5)](../work/packed-approach-tail.md).

**Earlier state.** Open. On the remaining square-marginal branch the physical probability of an exact meeting of the two original ordered backbones in a source-free slab is at least \(c_\varepsilon R^{-\varepsilon}\) for every \(\varepsilon>0\). There is still no scale-independent positive lower bound.

## Exact native intersection

Locally decrease the coupling in a box about a visited site. For a trajectory sparse in that box the change in its unnormalized weight costs at most an exponential in the number of distinct local sites times the temperature decrement. The two magnetic legs in the cooled box each decay on the homogeneous subcritical sharp length. With \(L(\beta_c e^{-v})=v^{-2/3+o(1)}\) on the square-marginal branch, this supplies \(R^{3/2-o(1)}\) expected occupied sites in the fixed source-free slab of the reflected experiment. Reflecting the second source law and summing the two-path occupation moment gives the stated exact intersection probability. Keeping one first station per layer in the earlier experiment had upper bound \(C/R\). [Thermal estimate](../work/thermally-filled-backbone.md) · [Moment and separated contacts](../work/native-backbone-overlap.md).

The original four profiles retain their inherited scale hypotheses and fixed positive Wick fraction. A separate symmetric set of four compact profiles forces a face visit with probability at least \(1/6\), so the resulting exact-intersection estimate holds at every sufficiently large integer radius on the branch. The conversion for that geometry to one broader Binder test can cost a subpower normalization factor. [Every-radius estimate](../work/symmetric-source-window.md).

If \(M=R^{o(1)}\) grows and \(\log(2+J_R)\le M^{\lambda+o(1)}\) with \(\lambda<1/7\), the earlier requirement on the exponent of the absolute gap can now be dropped for any fixed polynomial gap in \(M\). The argument requires at least \(\zeta M\) near approaches separated by \(cR/M\) with fixed positive original probability. For a general gap \(g\), the expected number of such packed approaches is at most \(C_\eta J_R(1+g)^\eta\) for each \(\eta>0\). The complementary two-resolution lower bound records explicitly the squared magnetic correlations between the observation scale and the outer scale. [Two-resolution estimate](../work/near-approach-count.md).

In particular (C2a) rules out the positive-probability input of (D3) below in the square-marginal regime. At a polynomial gap smaller than the polynomial separation scale, the probability of \(R^\mu\) packed approaches is at most \(R^{-\mu+o(1)}\) for every \(\mu>0\). The finite-volume block-diagonal estimate remains available.

**Earlier state.** Open. The new [block-diagonal connection witness](../work/block-diagonal-connection.md) sums actual within-cell connections in a single common deleted-domain double-vacuum sample. The intercell second-moment terms involve \(G^2\) and \(G^4\); the local numerator can be normalized by individual boundary potentials. If a positive original probability supplies \(R^\mu\) approaches within \(R^\gamma\) at separation \(R^\sigma\), then \(\mu>\gamma,\ \sigma>\gamma,\ \mu+6\sigma>8\gamma\) suffices for a positive Binder deficit on the square-marginal branch. The known common-cell theorem does not yet supply such rates.

**Previous state.** Open. In the remaining square-marginal regime the original four-source Binder deficit has a uniform positive lower bound under a weaker close-approach hypothesis. The required positive frequency of these reports on the actual critical lattice is still unknown.

## A near approach in the original four-source law

With probability \(\rho>0\) suppose the same two native magnetic backbones come within \(g\) sites of one another in \(\zeta M\) separated cells, where \(M\to\infty\) slowly as in the [gap estimate](../work/backbone-gap-transfer.md). Write \(L=\lceil C_\epsilon(1+g)^{1+\epsilon}\rceil\), \(\mathcal B=1+B_{C_1L}\), \(J_R=R^3\bar h_R^2\), and \(H=C\mathcal B[1+\log_+(J_R(1+L)^3/M)]\). The fourth cumulant obeys
\[
 d_R(F)\ge c\min\!\left\{1,\frac{M g^2q(C_2g)^2}
 {H^2\min\{H,g\mathcal B\}^{\,2}}\right\}.
\]
For \(g=M^{\alpha+o(1)}\) and \(\log(2+J_R)\le M^{\lambda+o(1)}\), this suffices when \(\alpha+2\lambda+2\min(\alpha,\lambda)<1\). For example \(\alpha=1/4,\lambda=1/8\) is covered. The two improvements come from an ordered native-backbone multivisit estimate and the two operator bounds for coordinate-level input sites. The original endpoint weights and the common-domain completion remain in the proof.

On a separate ordinary FK report, many marked contacts on opposite shores can belong to a single FK cluster with positive probability. Recovering any physical pair of marks in a single vacuum current on this event costs at most \(b^{-1+o(1)}\) for the two separated path lists and \(R^{-1/2+o(1)}\) for a path list opposite a full augmented component in a separated window. Exact local ranks give sufficient physical connections on geometries where an exterior parity constraint survives; their occurrence under critical sampling still needs a lower bound. [Marked-pair recovery](../work/fk-port-recovery.md) · [Local cycle quotient](../work/fk-local-cycle-quotient.md).

Suppose the relay may also use neutral components of the original red current outside its source component. For specified table sites, a path alternating through at most \(m\) connected pieces costs at most the sum of the odd convolution powers through \(m\) of the physical two-point bound \(G^2\). Estimating the longest step shows that even a slowly increasing \(m\) preserves both decay exponents above. A bilinear tensor gives an exact probability for the sufficient test that two parity legs reach the same actual connected set, including cases with independent parity traces at the two shores. [Alternating current and tensor proof](../work/relay-portal-tensor.md).

## Earlier native intersection estimate

### What one marked site per layer preserves

Let \(N\) count matched first visits in \(D\) layers. Orient the two paths from their original sources using reflected orders. The fixed lower source profiles preserve their normalizing fraction under the layer reflection and give \(E N=\mu\ge cD/R^2\). A pair of matches in layers \(s,t\) costs at most the smaller of the single-layer match probability \(p_s\) and \(Ch_RA_R(1+|s-t|)^{-3/2}\). The latter is the two-visit upper for the blue backbone evaluated at the unique selected red pair. It gives
\[
E N^2\le \mu+C(Dh_RA_R)^{2/3}\mu^{1/3}.
\]
In a slab with \(D\asymp R\) and bounded \(A_R\), \(cR^{-4/3}\le P(N>0)\le C/R\). This improves the lower estimate for actual native-backbone intersection visible to these sparse records. The previous unrestricted-current and broad-sector Binder rates quoted in the proof apply to different observables. [Layer intersection](../work/layer-backbone-intersection.md).

For \(k_r,k_b\) sites per layer selected independently from the respective source records by tangentially translation-covariant rules, tangential smoothing bounds each individual probability mass by \(C/R^2\). Using \(G_c(x-y)^2\) as an upper bound for a relay connection gives
\[
P(\text{a selected pair joins in the relay})\le
C k_r k_b\frac{b_R}{R}\,[1+\log_+(R/b_R)],\qquad b_R=1+A_R^2.
\]
If the endpoint displacement is at most \(\ell\le R\), the upper bound \(Ck_r k_b(1+\ell)/R\) holds at every SQ height, including for relay paths that leave the slab. Thus constant success at bounded height requires \(k_r k_b\gtrsim R/\log R\) in this construction. [Sparse backbone port](../work/sparse-backbone-port.md).

### Necessary spread of a boundary charge

An endpoint anchor retains its normalized first moment inside \(Q_{MR}\) at an original-source expected loss of \(O(1/M)\), but its reciprocal energy is at most \(Ch_R\) in expectation. Disjoint fixed cubes have a uniform positive conditional probability of isolating an interior vertex in native parity. This produces a nearby outside-boundary site and exposes the diagonal contribution of each anchor. For any mixture chosen from the entire backbone, its effective support is \(1/\sum_x\kappa_x^2\). The expected best reciprocal energy among mixtures with effective support at most \(K_R\) vanishes if
\[
K_R=o\!\left(\frac{\max\{h_R^{-1/2},h_R^{-3/4}/A_R\}}
                       {(\log R)^2}\right).
\]
This rules out \(o(R^{9/8}/(\log R)^2)\) effective anchors on a bounded-height subsequence. The complete path, the deletion branch, and the source normalizers remain in the comparison. [Localized backbone energy](../work/localized-backbone-energy.md).

### Cycle rank on successful routes

Given double-vacuum support, total parity and completion on the total-odd edges, contract every edge certain to survive in the one-parity relay. The remaining graph \(K\) is Eulerian and the remaining random support is its uniform even subgraph. A selected route \(P\) survives with probability \(2^{-(|P|+k(K)-k(K\setminus P))}\). A pair's lower attachment mass is now expressed by \(G_\Gamma(x,y)^2\) times the survival factor under two \(xy\)-sourced currents. An upper second moment uses ordinary two- and four-spin functions and includes coinciding sites. On the chain of squares the rank has an exact binomial law and gives the exact relay probability. A scale-uniform mass of successful routes with bounded projection rank remains unproved. [Relay path rank](../work/relay-path-rank.md).

### Attribution of the factor-two comparison

The fixed-endpoint avoidance argument in the older Ising repository already implies the previous round's factor-two bound, including its scalar deletion correction. Conditional on the blue backbone, weighted Cauchy–Schwarz in that argument gives \((1-p_\gamma)^2\le(1-u_\gamma)v_\gamma\), with \(v_\gamma\le r_\gamma\) retaining the original complete-component crossing-bond cost. The total-current identity from switching, the path-weight derivation, and the explicit comparison of both proofs are in [the source-transfer note, BP9](../work/backbone-source-transfer.md).

## Previous whole-domain estimate

### A whole-domain probe with a fixed transfer cost

For the original blue backbone \(\gamma\), let \(H=\Gamma\setminus\bar\gamma\),
\(r_\gamma=G_H(a,c)/G_\Gamma(a,c)\), and \(q_\gamma=1-r_\gamma\).
Mixed-domain switching gives
\[
p_\gamma=q_\gamma+r_\gamma\widetilde p_\gamma.
\]
The transferred branch uses \(\mathbf P_H^{ac}\otimes\mathbf P_\Gamma^\varnothing\), with the original explored-blue counts. Failure of the transfer already forces joining. Its exact total-current variation cost is \(q_\gamma\), not a new conditioning cost involving a discarded vacuum partition factor.

The random source domain can now be removed for a specific comparison probe. Draw the red and blue backbones independently from their original whole-\(\Gamma\) source laws; independently draw one whole-\(\Gamma\) sourceless native parity and the unchanged Bernoulli completion with \(\alpha=\tanh^2\beta_c\). Let \(\bar u_{\Gamma,R}\) be their joining probability under the original endpoint prior. Then
\[
\boxed{\bar p_{\Gamma,R}\ge
\tfrac12(\bar u_{\Gamma,R}+\mathfrak d_{\Gamma,R})
\ge\tfrac12\bar u_{\Gamma,R},\qquad
\mathfrak d_{\Gamma,R}=E_{\rm src}q_\gamma.}
\]
For red paths avoiding \(\bar\gamma\), unnormalized backbone monotonicity supplies the transfer; paths using a deleted edge already join the original blue backbone. The complete even-count completion is retained through the two existing currents. This comparison law does not insert an arbitrary third current into the target union.

At fixed scale, take the prescribed free exhaustion before the scale limit. In particular,
\[
\mathfrak B_R(\varphi)\ge
\frac{w_*}{2}\limsup_\Gamma\bar u_{\Gamma,R},\qquad
\frac{\mathcal D_R}{R}\ge
\frac{g_-}{8\ln2}
\bigl(\limsup_\Gamma\bar u_{\Gamma,R}\bigr)^2.
\]
All source normalizers and the original positive near/far ratio are retained. The whole-domain probe's positive critical lower bound is still missing. See [backbone-source-transfer.md](../work/backbone-source-transfer.md).

### A whole-domain boundary energy

For \(U=V(\gamma)\) and its entire outside vertex boundary \(B\), Simon–Lieb and mixed-domain switching give a mean-at-least-one attachment witness with weights
\[
\theta_y^{(x)}
=\frac{G_\Gamma(a,c)G_\Gamma(y,x)}
       {G_\Gamma(a,x)G_\Gamma(y,c)},\qquad x\in U,\ y\in B.
\]
Its upper second-moment kernel uses whole-domain two- and four-spin correlations, retaining the neutral term. Optimize the resulting energy over probability mixtures of the anchors \(x\in U\), obtaining \(\mathscr E_\gamma^*\ge1\). No positive-semidefinite or convexity claim about the entrywise upper kernel is needed.

Paying one actual boundary edge at probability \(\alpha\), and then accounting for the deletion branch without double counting, yields
\[
\boxed{p_\gamma\ge
(1-\alpha)q_\gamma+\alpha/\mathscr E_\gamma^*.}
\]
Source-overlap records use their certain-joining branch. Averaging retains the full original source/backbone law. It is enough to bound \(E_{\rm src}[1/\mathscr E_\gamma^*]\) below, or to establish a positive-mass bounded-energy quantile; bounded mean energy is stronger than necessary.

An exact finite-tree family has both earlier direct-domain and deletion-gap certificates zero, while this bound recovers the true probability \(\alpha^L\). Its energy grows as \(\alpha^{-(L-1)}\), so the improvement does not supply a free long-range lower bound. The full proof and finite-exhaustion prescription are in [backbone-boundary-activation.md](../work/backbone-boundary-activation.md).

### The relay's cycle-rank price is explicit

The improved relay law \(\mathsf Q_\Gamma\) is one sourceless native parity plus \(\operatorname{Ber}(\tanh^2\beta_c)\). Relative to double sourceless-current support \(\mathsf D_\Gamma\),
\[
\frac{d\mathsf Q_\Gamma}{d\mathsf D_\Gamma}
=R_\Gamma=Z_t2^{-c(\omega)},\qquad
E_{\mathsf D_\Gamma}R_\Gamma=1,\qquad
Z_t=\sum_{\partial\eta=\varnothing}t^{|\eta|}.
\]
Here \(t=\tanh\beta_c\) and \(c(\omega)\) is the support's cycle rank. For a nonnegative attachment witness \(X\), with the original endpoint/backbone law retained,
\[
\bar u_{\Gamma,R}\ge
\frac{(EX)^2}{E[X^2/R_\Gamma]}.
\]
For pair-connection witnesses, the mean is an explicit sum of ordinary \(G_\Gamma(x,y)^2\) terms. Its weighted second-moment price cannot be omitted. Integrating the density onto the endpoint/backbone record and the relevant relay port partition gives the stronger denominator \(E[X^2/E(R_\Gamma\mid\mathcal F)]\), and cancels independent unused components that this observation does not record. Arbitrary exterior connections remain part of the conditional law.

A chain of \(N\) articulation squares has relay/double-current connection ratio
\[
\left[1-\frac{(1-t^4)^2}{4}\right]^N.
\]
Thus even this strengthened relay has no graph-uniform lower comparison by a constant times \(G^2\). The example is a finite subgraph diagnostic, not a critical-lattice conclusion. See [backbone-relay-cycle-cost.md](../work/backbone-relay-cycle-cost.md).

## Previous result

### A quadratic global error under the original critical law

Retain the independent full-current completion, the complete exterior, and the two certain source-pair relations. Delete each eligible native physical edge in a fixed source-free window \(W_R\) with fresh independent probability \(\varepsilon\), using one deletion bit when both colors occupy the same edge. Logical restoration of the source pairs keeps the final terminal partition below the original partition and retains every physical source position.

A pair-respecting cut has an even number of edges in each native color. After contracting all certainly retained edges for connectivity, every nonempty editable cut has at least two distinct physical edges. Two edge-disjoint marked paths therefore give
\[
E(J-J^D\mid\mathcal F)
\le\mathbf1_J\min\{1,\varepsilon^2M^2/4\},
\]
where \(M\) counts editable native edges in the original joining component.

The original full-current pair envelope bounds its coefficient:
\[
E_{\rm src}[\mathbf1_J M^2]
\le C\sum_{x,y\in W_R}P_{\rm src}(x\leftrightarrow y)
\le CR^3A_R^2\mathcal L_R.
\]
After fixed-\(R\) free exhaustion, on the inherited SQ scales,
\[
\boxed{\delta_R(\varepsilon)
\le\min\{1,C\varepsilon^2R^3A_R^2\mathcal L_R\}
\le\min\{1,C'\varepsilon^2R^4\}.}
\]
The last inequality uses the already-paid infrared bound \(A_R^2\le CR\). No bounded-height branch is assumed. The quadratic independence concerns only the added deletion bits, not two arms sampled from the critical current law.

### A growing number of real edits with vanishing marked loss

Condition on the native parity outside a deterministic family of vertex-disjoint plaquettes. Their remaining affine cycle states are independent, and a designated edge has occupancy at least \(t_c^4/(1+t_c^4)\). Including the independent completion-off and deletion bits gives, for the explicit choice
\[
\varepsilon_R=(R^2\log R)^{-1},
\]
the original-law bounds
\[
\delta_R\le C/\log^2R,\qquad
P_{\rm src}(N_{\rm del}<cR/\log R)
\le e^{-c'R/\log R}.
\]
The marked Shannon deficit obeys
\[
\boxed{
0\le\frac{\mathcal D_R-\mathcal D_R^D}{R}
=O\!\left(\frac{\log\log R}{\log^2R}\right).
}
\]
Here the thinned deficit is a fixed-scale finite-volume liminf. The procedure retains the original source normalization and does not need whole-component convergence. The actual deletions have vanishing density; their count does not by itself imply tensor compression or positive retained joining.

The same note gives the exact leading coefficient
\(F_G(\varepsilon)=N_2(G;r,s)\varepsilon^2+O(m^3\varepsilon^3)\).
A long two-arc cycle shows why a fixed deletion density is not controlled by parity alone. The full proof is in [global-marked-compression.md](../work/global-marked-compression.md).

### Neutral relays and completion thinning

Conditioning on the entire native union leaves independent completion edges between its components, with physical multiplicity retained as
\(r_{CD}(s)=1-(1-s)^{m_{CD}}\).
The direct edge and all one-component relays have the exact normalized kernel
\[
q_2=1-(1-r_{AB})\prod_{C\ne A,B}(1-r_{AC}r_{CB}).
\]
This dominates the earlier direct-contact certificate and includes arbitrarily long paths inside neutral native components, while retaining the actual completion cost.

For the event \(q_L\) using at most \(L\) completion edges,
\[
q_L(\alpha(1-\varepsilon_c))
\ge(1-\varepsilon_c)^Lq_L(\alpha),
\qquad j(uv)\ge j(u)j(v).
\]
The corresponding relative deficit bound survives native averaging and composes with the quadratic native error. Completion-only bridges have genuine first-order loss; an exact pivotal integral records it. A fixed catalogue of \(M_R\) macroscopic relay templates has original mass at most \(C\alpha^2M_RA_R^2/R^3\); random component-adapted relays retain their actual selection law.

The kernel, source-weighted score moment bound, combined thinning theorem, and catalogue payment are in [completion-quotient.md](../work/completion-quotient.md). The required positive critical relay score remains unestimated.

### A residual vacuum from the actual blue current

The actual blue backbone reveal leaves a sourceless residual current on \(H_\gamma=\Gamma\setminus\bar\gamma\). It gives the exact sufficient attachment probability
\[
m_\gamma(x)=
\frac{G_{H_\gamma}(a,x)G_\Gamma(x,c)}{G_\Gamma(a,c)}
\]
and the deletion-gap certificate
\[
p_\gamma\ge1-G_{H_\gamma}(a,c)/G_\Gamma(a,c).
\]
A second mixed-domain switching supplies a joint-attachment upper kernel; its neutral term is retained in the resulting mass/energy lower certificate. The original source normalizers cancel before endpoint summation, and fixed-\(R\) limsup passage preserves every backbone weight.

This provides a legitimate source-plus-vacuum transfer without adding a new current. The remaining domain correlation cannot be replaced by a whole-space correlation in a lower bound. The precise construction and unestimated domain-mass target are in [backbone-domain-transfer.md](../work/backbone-domain-transfer.md).

## Previous result: marked information deficit



### A geometric deficit that retains the joining amplitude

For the full four-terminal component-color law with source pairs \(ac\mid bd\), define
\[
S=|a-c|+|b-d|,\qquad
g=S-W(\{a,b,c,d\}),\qquad
j(p)=1-h_2((1-p)/2).
\]
The hyperplane integral of Shannon mutual information satisfies
\[
\boxed{\mathcal W_1=S-g\,j(p),\qquad
\Delta=S-\mathcal W_1=g\,j(p).}
\]
The center rectangle has \(g/R=2\sqrt{1+\rho^2}-1-\rho>0\). The allowed profile perturbations alter this ratio by at most \(8\eta\), so \(g_-R\le g\le g_+R\) on the entire original endpoint prior. The positive geometry is paid by the existing compact source sector, without selecting a favorable sampled record.

Writing \(\mathcal D_R=E_{\pi_R}\Delta\) after fixed-\(R\) free exhaustion gives
\[
\frac{g_-}{2\ln2}\bar p_R^{\,2}
\le\frac{\mathcal D_R}{R}
\le g_+\bar p_R,\qquad
\mathfrak B_R(\varphi)\ge
\frac{w_*}{g_+}\frac{\mathcal D_R}{R}
\]
on the inherited SQ scales. Thus a positive order-\(R\) deficit would give the required Binder floor. Geometry alone does not supply this deficit: \(p=0\) is an admissible source-color channel at the same positions.

### The original marked compression error controls the geometric error

A physical refinement only retains true connections. Restore its two source-pair identifications as certified logical relations, retaining their physical positions and the baseline \(S\). If the full original average of the resulting marked loss is at most \(\delta_R\), then
\[
\boxed{0\le\mathcal D_R-\mathcal D'_R
\le g_+R\,h_2(\delta_R/2).}
\]
Here \(\mathcal D'_R\) can be defined using a fixed-\(R\) liminf of refined finite-volume deficits; no whole-record convergence is assumed. The previously proved one-box theorem supplies
\[
\delta_R\le\min\{1,C\ell^2A_R^2\mathcal L_R/R\}
\]
for its allowed fixed source-free support and original source law. Consequently vanishing paid marked loss preserves the deficit per unit scale, with no factorial interface-class factor. This does not justify macroscopic tilings or unpriced adaptive locations. The identity, geometry, source normalization, and entropy-modulus proof are in [marked-information-deficit.md](../work/marked-information-deficit.md).

### A reveal can be removed with a sharp nonlinear bound

For a legitimate pre-color record \(\mathcal H\),
\[
E\,j(p_{\mathcal H})-j(p)
=I(\mathcal H;X_a\oplus X_b)\in[0,p-j(p)].
\]
A full reveal gives \(E j(p_{\mathcal H})=p\), whereas \(j(p)\asymp p^2\). Conditional information therefore cannot be substituted for unrevealed information with a uniform linear comparison.

For the separate synthetic channel of a sound rooted certificate \(q_{\mathcal H}\le p_{\mathcal H}\), let
\(\mathcal A_R=E_{\pi_R}[g\,E(j(q_{\mathcal H})\mid a,b,c,d)]\) and
\(\bar g_R=E_{\pi_R}g\). Then
\[
\boxed{\mathcal D_R\ge
\bar g_R j(\mathcal A_R/\bar g_R)
\ge\frac{\mathcal A_R^2}{2\ln2\,\bar g_R}.}
\]
The finite-volume inequality passes with a \(\limsup\) for \(\mathcal A_R\) at fixed \(R\). Also \(\bar p_R\ge\mathcal A_R/(g_+R)\). These are exact conversion bounds under the original weights, not a lower estimate for \(\mathcal A_R\). See [source-reveal-information.md](../work/source-reveal-information.md).

### Corrected role of max-information width and rooted decoding

The two-anchor max-information width still equals \(d\log_2(1+p)\) and detects the desired amplitude. The complete four-terminal width instead contains both source wires already at \(p=0\) and has a rare-atom divergence when cuts split both pairs and \(p\uparrow1\). The independent-edge local-readout cut theorem gives only
\[
\mathcal W_\infty\le\sum_e |e|\log_2q_e.
\]
A minimum-budget lower bound cannot reverse this inequality; the noisy shared-bit channel is an exact counterexample. The restricted model, correct source averaging, and full cut calculation are in [probabilistic-euclidean-price.md](../work/probabilistic-euclidean-price.md).

The [rooted target-set decoder](../work/rooted-target-set-decoder.md) remains a unit-stable binary final readout when all non-root terminals are targets. Its actual Ising application is a finite-volume direct-hit lower certificate; it handles target/source overlap, keeps proper FK supplementation and original record weights, and claims only the target-width lower bound \(W\ge cR\). Logical root identification is not a free physical contraction, and marginalizing all nuisance vertices does not establish an efficient local tensor representation.

## Previous result

### High-color encoding is injective but factorially ill-conditioned

For an \(n\)-class partition interface, the raw equality-color tensor is the partition-lattice zeta transform. If \(q<n\), it is non-injective. If \(q\ge n\), Möbius inversion recovers the law, but the marked two-terminal connection probability has exact local Lipschitz constant
\[
L_n=\sum_{m=2}^{n}[S(n,m)-S(n-1,m)](m-2)!\ge(n-2)!,
\qquad
L_n\sim\frac{2n!}{n(n-1)(\log2)^{n-1}}.
\]
The exact derivation is in [partition-color-conditioning.md](../work/partition-color-conditioning.md); its integer checks through \(n=7\) are in [partition-conditioning-verification.json](partition-conditioning-verification.json). A large interface therefore cannot be made probabilistically stable merely by increasing the number of colors. After a valid background contraction, the relevant parameter is the number of remaining incident classes \(k\), and the decoder constant is \(L_k\). This is a finite encoding result, not a bound on the critical source-weighted distribution of \(k\).


### Positive crossing cannot retain the algebraic rank saving

For the normalized opposite-wire tensor \(P\) of alphabet sizes \(m,n\), let \(Q=\sum_k A_k\) be a probability tensor with every \(A_k\ge0\). Assign each summand either alternate crossing cut, and denote its ordinary flattening rank by \(r_k\). Then
\[
\|Q-P\|_{\rm TV}\le\varepsilon
\quad\Longrightarrow\quad
\sum_k r_k\ge(1-2\varepsilon)_+mn.
\]
The exact case follows because each positive summand stays on the diagonal target support. The robust case assigns the target labels to strictly diagonally dominant principal submatrices and pays the off-support probability. At any fixed error strictly below \(1/2\), the exponent remains \(t+u\), not the tensor paper's algebraic \(\sqrt{t^2+u^2}\). For the paper's shifted construction the obstruction applies when \(|\delta|<2tu\).

This concerns a positive replacement in the fixed color-wire basis. A deterministic pairing has only one partition state, so the theorem is not an impossibility result for all partition compression. A signed decomposition is not excluded; a rank sum \(o(mn)\) requires at least \(1/2-o(1)\) negative off-support mass in unit-total-mass normalization, a constant lower bound rather than a divergent sign problem. The source-pinned proof and improved square price bound are in [the price audit](../work/euclidean-price-audit.md).

### Even a complete binary color tensor can lose the marked event

Ordinary sewing of equality-color tensors multiplies each closed component by the color number \(q\). The probability partition join gives that component weight one. A two-terminal rank calculation rules out repairing every sewing by a local scalar normalization alone.

For three external terminals, a simple cycle and a three-path theta graph have different uniform even-parity partition laws but exactly the same entire raw binary color tensor. Their pair connection probabilities are \(1/2\) and \(1/4\). Series/parallel amplification produces equal raw terminal tensors with marked connection probabilities tending to \(1-e^{-1}\) and zero. These are finite conditional graph families, not critical-lattice or full-exterior upper bounds.

Normalizing colors separately on each component permits final pair readout but still loses compositional information: a three-cycle star and a theta graph have identical normalized binary color distributions, while the same later wiring produces marked connection probabilities \(3/8\) and \(1/2\). Retaining the partition basis, its source marks, and the stochastic join avoids this loss. See [stochastic partition sewing](../work/stochastic-partition-sewing.md).

### Original-law port cost and a weaker marked error norm

For four fixed source-free physical ports separated by distances comparable to \(R\), the event that a finite blue piece has precisely those four odd boundary vertices satisfies
\[
\alpha_R\le\tfrac12\sum_{i<j}
 P_{\rm src}(x_i\leftrightarrow x_j\text{ in the full union})
\le C A_R^2/R^3\le C/R^2.
\]
The source normalizers and the coarse row probability remain in \(\alpha_R\). The last bound uses \(h_R=G_c(n_Re_1)\), \(n_R\asymp R\), and the infrared bound, so a bounded-height branch is unnecessary. Thus a conditional \(C_4\) row of probability \(1/2\) cannot supply constant original mass at four fixed macroscopic sites.

Comparable deterministic port bundles require at least order \(R^{3/2}/A_R\gtrsim R\) physical candidates to support constant contribution through a cross-bundle connection. Adaptive selection from a catalogue of \(M_R\) fixed four-port sets costs at most \(CM_RA_R^2/R^3\); its necessary catalogue size is \(M_R\gtrsim R^3/A_R^2\gtrsim R^2\). These budgets count physical endpoints or decoded choices, not abstract tensor rank.

There is also a positive compression result. Couple each local partition to a refinement that only forgets physical connections. If all altered pieces lie in one fixed source-free physical box \(Q_\ell\), then
\[
0\le E_{\rm src}J-E_{\rm src}\widetilde J
\le \min\{1,C\ell^2A_R^2\mathcal L_R/R\}.
\]
The estimate allows arbitrarily many modified local kernels in that same box and worst-row total variation equal to one. A loss of the marked connection implies that an actual source-joining component enters the box and exits its macroscopic neighborhood. The original full-current arm estimate pays that event. Several fixed boxes give the sum of their arm bounds.

For adaptive box selection with selected arm probability \(\delta\), fixed-box bound \(p\), and location label \(X\), the paid bounds are \(\delta\le Mp\) for \(M\) possible decoded boxes, and
\[
I(\mathcal H;X)\ge\delta\log(1/p)-h_2(\delta).
\]
Selection after observing remaining blue cycles preserves this pathwise certificate bound but does not automatically preserve a product kernel. The selection state or its correct conditional law must be kept. See [the marked-interface estimate](../work/marked-partition-estimate.md).

## Result

### Composition inside a single source block

For a two-terminal network substitution \(K=\bigcup_eH_e\) with coarse graph \(M\), the uniform sourced parity is exactly parametrized by
\[
 \eta_e=\tau_e\gamma_e+\xi_e,\qquad
 \tau\in\gamma_M+Z(M),\qquad \xi_e\in Z(H_e).
\]
The coarse sourced parity and all local cycles are independent and uniform. After revealing \(\tau\), only the pieces corresponding to occupied coarse edges in its source component are automatically anchored to the original blue source component. Their valid local certificates combine as
\[
 p_R\ge E_{\rm src}E_{\tau\mid\mathcal H}
 \left[1-\prod_{e\in I(\tau)}(1-q_e)\right],
 \qquad q_e=2^{1-k_e}
\]
when a root-touched connected-shore bond is available; otherwise \(q_e=0\). Every coarse state and favorable-record fraction remains in the average. A decomposition into single physical edges can expose the entire original parity and is not a useful reduction by itself.

On a graph formed by two parallel chains of \(m\ge2\) diamonds, the graph is one two-connected source block, the best single global root-unit bond is \(1/2\), and the composition gives \(1-2^{-m}\). Two further anchored even end pieces recover the exact odd-union probability \(1-2^{-m-2}\). This identifies a genuine internal structure that the original articulation-block decomposition misses.

Independently reveal the blue cycle factors outside its source corridor before contracting the background. Their actual connectivity can only enlarge a fixed root-unit event, while the retained source-block law stays uniform. A simple-cycle core with dangling neutral contacts has old corridor-only certificate zero and improved averaged certificate equal to its exact odd joining probability \(1-2^{-m}\). These are finite conditional examples; their prevalence in the critical source law is unproved. See [within-block composition](../work/within-block-composition.md).

### Original-law cost of a dense background

The new estimate concerns the complete positive support of both original currents, including its exterior and neutral components. For the unchanged four-profile source law in a source-free macroscopic window,
\[
 P_{\rm src}(x\leftrightarrow y)
 \le [G_c(x-y)+\mathsf R_{13}(x,y)]
      [G_c(x-y)+\mathsf R_{24}(x,y)]
 \le [G_c(x-y)+Ch_R]^2,
\]
where \(\mathsf R_{ij}=[F_i(x)F_j(y)+F_i(y)F_j(x)]/C_{ij,R}\). Switching transfers the observation pair between the two currents; the original endpoint prior cancels the two source denominators before the Lebowitz upper bound is summed.

On the inherited SQ sequence, summing this envelope and using the length of an actual path gives
\[
 P_{\rm src}(Q_\ell\leftrightarrow\partial Q_{8L})
 \le \min\{1,C\ell^2A_R^2\mathcal L_R/R\},
 \qquad L\asymp R,\quad 1\le\ell\le L/4.
\]
Thus the dense boundary-cluster premise in the recent double-current sprinkling criterion has probability at most that quantity, even when evaluated in the full support. At bounded SQ height, every \(\ell=o(\log R)\) gives a vanishing bound. A fixed probability \(\delta\) for that dense premise would require \(\ell\ge c\sqrt{\delta R/(A_R^2\mathcal L_R)}\). A bounded-height subsequence is not assumed to exist; the general-height inequality is retained.

This is a paid failure of a particular attempted favorable family under the original measure. It neither bounds the actual four-source joining probability from above by the same vanishing quantity nor excludes sparse source-adapted certificates. See [critical bond cost](../work/critical-bond-cost.md).

### Ordinary capacity does not control the source event

For the tree prism \(K=T_{n,L}\square K_2\), with the blue sources at the two root copies and the red background at the leaf copies, the blue source component projects exactly to independent Bernoulli-\(1/2\) percolation on the subdivided tree. Its leaf-hit probability satisfies
\[
 q_{n+1}=1-(1-2^{-L}q_n)^2,\qquad
 q_n\le(2^{1-L})^n,
\]
while the effective resistance from the wired source pair to the target is \(\tfrac L2(1-2^{-n})\). For fixed \(L\ge2\), a uniformly bounded resistance therefore coexists with exponentially vanishing source survival. Every edge is in the two-terminal source core, and the graph is a single two-connected block.

The finite physical-graph version also survives the exact full-current completion after choosing \(L\) large enough. This is an abstract bounded-degree obstruction: arbitrary cubic-lattice subdivision need not preserve the resistance, and an infinite lattice exterior can add parity and completion relays. No annealed critical-lattice counterexample is claimed.

The same note supplies a complementary closed-cut certificate. A blue edge set \(F\) is entirely absent with probability
\[
 \mathbf1_{\{s,t\text{ connected in }K\setminus F\}}
 2^{-|F|+c(K\setminus F)-1}.
\]
The resulting sum over compatible separating bonds, with exact completion and source weights retained when used, is another explicit target. No critical cut-count estimate is supplied. See [source-marked capacity](../work/source-marked-capacity.md).

### Connected-shore rank and normalized composition

After the permitted background reveal, a blue source-separating bond whose physical endpoint marks occupy \(k\) connected background classes, including the red source class, has cycle trace image equal to the entire even code on those classes. Its sourced trace is the entire odd coset, so the root-unit event is automatically compatible and has exact probability \(2^{1-k}\). An arbitrary small cut with a disconnected shore can fail compatibility; an explicit four-edge ladder cut demonstrates the difference.

Normalize a local witness so \(Eg_i=Eg_i^2=p_i\). For conditionally independent local variables, the union witness \(1-\prod_i(1-g_i)\) has equal first and second moments \(1-\prod_i(1-p_i)\). The equality survives the original outer average. Applying it to the blue source-corridor blocks gives
\[
 p_R\ge E_{\rm src}\left[1-\prod_B(1-q_B)\right]
 \ge(1-e^{-1})E_{\rm src}\min\left\{\sum_Bq_B,1\right\},
 \qquad q_B=2^{1-k_B}.
\]
The local common-core certificate can be normalized and used in the same product. A non-forced matched-channel cycle example has true odd joining probability \(1/2\); \(m\) independent source-corridor encounters have probability \(1-2^{-m}\), recovered exactly by the composition.

### Full-current background and the paid failure test

Given the two native parities, the full positive support union equals their union plus independent Bernoulli-\(\tanh^2\beta_c\) completion. Generate the auxiliary FK supplements independently of that completion. Revealing the red parity and the completion then enlarges the sound component quotient while leaving the blue conditional cycle law uniform. This auxiliary FK is different from the positive-support FK used in the original ladder upper bound.

Direct native adjacency has exact activation \(1-(1-\tanh^2\beta_c)^J\). For the count \(Z\) of common vertices and nearest-neighbor contacts, it gives
\[
 p_R\ge\frac{(E Z)^2}{E Z^2+\tanh^{-2}\beta_c\,E Z}.
\]
Using the inherited TH source comparisons, selected SQ sequence, and proved containment for a Gaussian source profile, substitution gives only \(c/(R^2A_R^4\mathcal L_R)\), or \(c/(R^2\log R)\) on the bounded-height branch. This does not improve the older \(cR^{-2}\) certificate on that same sequence. No Gaussian field or scaling-limit assumption is involved: “Gaussian” labels the endpoint envelope in the containment theorem. Rich source-plus-vacuum bridge contacts are not native lower input.

### Affine core subtraction

For any valid finite affine witness family and a common affine event of probability \(q\), the old normalized witness \(X\) has \(\mathbb EX=1\), \(D=\mathbb EX^2\), and constant value \(a\) on the common event. Exact subtraction gives
\[
 P(\text{connection})\ge q+\frac{(1-aq)^2}{D-a^2q}.
\]
When the residual denominator is positive, the improvement over \(1/D\) is exactly
\[
 \frac{q(D-a)^2}{D(D-a^2q)}\ge0.
\]
The proof handles zero residual and an empty common event.

With a probability-proportional witness prior, this becomes
\[
 P(\text{connection})\ge q+\frac{t^2}{t+O},
\]
where \(t\) is the total residual witness mass and \(O\) is the ordered-pair residual overlap.

This strictly enlarges the available certificate. An abstract family of binary lines makes the best old bound exponentially small while the new bound is exact and constant. An actual FK-cut theta construction gives a strict finite gain; its \(k\)-block extension has best old bound \((3/4)^k\), while exact blockwise affine subtraction gives one. Those validation records already have a forced common source vertex; no new critical occurrence probability is inferred.

### Physical source quotient

A quotient preserving an affine matching event exactly cannot reduce its rank or any joint rank. A useful quotient must enlarge the event and prove that the enlarged event still forces physical connection.

Aggregation inside classes guaranteed connected in every remaining sample is sound. Source-mandatory vertices provide such classes before sampling either color.

More strongly, reveal the red odd graph under its original uniform law and contract all its actual connected components. Its compressed source-cut trace is always the unit vector of the red source component. The blue connection certificate becomes one compatible affine system on \(Z(K_b)\). Blue cuts and common-core choices may depend on the revealed red graph, before the blue sample. Averaging all red samples restores the original measure exactly.

As a concrete preliminary reduction, all cycle factors in blocks outside the two-terminal block-cut corridor can be integrated out with their original weights. The retained affine law is exactly uniform; no discarded cycle is conditioned to be zero. Connection of the retained graphs is a valid lower event for original connection. Deleted neutral blocks can help the original event, so equality of connection probabilities is not claimed. This removes independent tensor factors at consistent physical placements; it does not eliminate the ladder obstruction inside the retained corridor.

### Obstruction to raw spectral compression

The continuation establishes three distinct limitations:

1. Complete multiway relation tensors can be locally invertibly equivalent at all placements while their affine witness denominators are \(1\) and \(2^r\). Spectral prices alone lose the distinguished event.
2. A source-compatible ladder has raw cycle price \(O(R)\), odd joining probability \((3/4)^{cR}\), and an exponentially small upper bound for full integer-current joining. Thus a linear raw price budget is insufficient even if achieved.
3. Under the original source-conditioned FK law, raw source-code price is comparable to actual source-component vertex mass with an exponentially small lower-tail exception. Full-graph raw price is of ambient volume order. These are different masses; no source-cluster critical exponent is assumed.

## Correction

* The three-port triangle does not improve on the proved root-unit bond family. Its valid source-separating bond already recovers \(1/2\); the earlier comparison used a cut that did not separate the sources and marked both endpoints of each crossing edge. That comparison is withdrawn.
* The multi-terminal identity requires the conditional uniform affine law after the background reveal. Arbitrarily restricting the blue graph does not recreate that law. The common ground set, original syndrome weights, private-class marginalization, and root/source state in any effective interface are now explicit.
* The \(C_4\) raw color formula and square-price bound are valid, but neither is a stochastic crossing move. Probability normalization alone does not recover the information lost by the binary color representation.
* “Gaussian-containment hypothesis” in the previous continuation was inaccurate. The inspected CT/NMT theorem proves containment for the Gaussian source template in the original critical law. SQ comparisons transfer it to the fixed compact source sector used by TH. The bound \(EN_H\ge c/R\) remains valid on that selected sequence without assuming a Gaussian scaling limit.
* The three binary output maps \(x,y,x+y\) produce the XOR tensor equivalent over \(\mathbb C\) to \(\Delta_3(2)\). The initial factor-of-two error and invalid change-of-characteristic argument are corrected.
* The four-region scalar quotient has at most one independent cycle bit. An \(m\)-bit quotient requires additional vector outputs and a proven image statement.
* The macroscopic disjoint-cycle packing number is not a trace rank. The previous implication from its \(O(R^2)\) bound to the relevant matching modes is withdrawn.
* A finite graph contained in a source-scale box is an auxiliary calculation; the true thermodynamic source component is not assumed confined to that box.

## Remaining estimate

After the two-terminal and neutral-reveal refinements, the stronger explicit target is
\[
 E_{\rm src}E_{\tau\mid\mathcal H}
 \min\left\{\sum_{e\in I(\tau)}q_e,1\right\}\ge c>0,
\]
where \(q_e\) is a valid normalized local connection certificate and \(I(\tau)\) retains the actual coarse source-component test. A useful decomposition, neutral reveal, and coarse state must all keep their original probabilities. This remains unproved.

The earlier special-case target is
\[
 E_{\rm src}\min\left\{\sum_B2^{1-k_B^*},1\right\}\ge c>0
\]
along an unbounded critical sequence, with each \(k_B^*\) the optimized number of background classes covering a root-touched connected-shore bond. No such estimate is proved. A vanishing \(p_R\) would force every fixed-cost bond to disappear in probability: if \(N_k\) counts blocks with \(k_B^*\le k\), then
\[
 P_{\rm src}(N_k\ge m)
 \le p_R/[1-(1-2^{1-k})^m].
\]
This is a necessary geometry for the vanishing-deficit alternative, not a contradiction to it. The remaining difficulty can lie in source-corridor avoidance or inside large blocks whose relevant class covers remain costly.

Inside an individual block the earlier residual-overlap target remains available:

For the original source-weighted record law, including the red reveal and permitted independent completion when used, the exact averaged certificate is
\[
 p_R\ge
 \mathbb E_{\rm src}[\mathbf1_{F_R}q]
 +\frac{\mathbb E_{\rm src}[\mathbf1_{F_R}t]^2}
        {\mathbb E_{\rm src}[\mathbf1_{F_R}(t+O)]}.
\]
The favorable-record mass has not been divided out. No uniform positive lower numerator and finite upper denominator have been proved along an unbounded critical sequence.

A positive bound here would still be returned to the prescribed field probe through the original two-point source normalizer and its fixed positive comparison fraction. That step is stated explicitly in the work note; it is not inferred from an unweighted geometric event.

## Multi-terminal partition-tensor extension

For a decomposition into connected edge-disjoint pieces \(H_i\), the uniform sourced parity law factors exactly into a uniform affine code \(\mathcal C_A\) of compatible even boundary syndromes and independent local cycle variables \(Z(H_i)\). After a permitted background reveal, each piece induces a partition of the background-component classes meeting it. Its row-stochastic kernel \(K_i(b_i,\pi)\) records the full distribution of this partition.

The global connection probability is the exact contraction
\[
p(B_0,K)=
\frac1{|\mathcal C_A|}
\sum_{b\in\mathcal C_A}\sum_{\pi_1,\ldots,\pi_m}
J_o(\pi_1,\ldots,\pi_m)\prod_iK_i(b_i,\pi_i),
\]
where \(J_o\) tests whether the join of local partitions connects the red-root class to the blue-source class. This retains all represented connectivity information beyond the boundary syndromes, including neutral relays. It is an exact representation, not itself a new lower estimate.

A three-port triangle with boundary syndrome \(110\) has the two equally likely parities \(\{ab\}\) and \(\{ac,bc\}\). Its connection to root \(c\) has probability \(1/2\), which is not determined by boundary syndrome alone. The admissible bond \(\delta(\{a\})\), marked at \(b,c\), also recovers exactly \(1/2\). The previous claim that this example improves on root-unit bonds is withdrawn. The successful parity is a sourced path, not an occupied neutral cycle.

For any row-stochastic approximations \(\widetilde K_i\) with uniform row-wise total-variation errors at most \(\varepsilon_i\), the global connection probability changes by at most \(\sum_i\varepsilon_i\). This remains a sufficient probability criterion. The newer marked refinement bound above can be substantially weaker. Neither criterion follows from a spectral price alone.

The detailed factorization, partition kernel, triangle calculation, total-variation bound, and tree-decomposition state count are in [multi-terminal-partition-tensor.md](../work/multi-terminal-partition-tensor.md). The critical source-weighted average of this contraction remains unestimated.

## Next step

Estimate the mass of routes with bounded projection rank between the complete backbones under the double-current comparison. The forward construction places the local survival cost in the first moment and leaves an upper second moment of ordinary spin correlations. Alternatively, estimate the reciprocal boundary energy of a charge with effective support above the demonstrated obstruction. For fixed numbers of marked sites per layer, all submacroscopic endpoint displacements together already have vanishing success probability.

The earlier global native thinning theorem still supplies a paid approximation error across a macroscopic window, and bounded completion distance supplies relative stability. These error controls do not imply a positive retained deficit. The next advance toward non-Gaussianity must bound the actual source-weighted target, with the fixed temperature, source geometry, and full exterior retained.

## Verification

The original source smoothing, reflected first visits, fixed-volume passage, and the repeat-hit summation were independently checked against WC and TH. The path-rank coupling was checked by direct parity enumeration in the proof and by the exact square-block formula. The localized energy estimate received a separate check of the diagonal inequality, cube conditioning, exceptional source mass, and the \(4n\) cutoff in Duminil-Copin–Panis, Theorem 1.3. The earlier complete-component argument was reread at its pinned commit to correct the attribution of the previous comparison.

The exact source-mixture law, total-variation identity, whole-domain factor-two comparison, preservation of the full even-count completion, and source-normalizer cancellation received independent proof audits. The path-versus-explored-set hypothesis was checked directly in arXiv:2510.23423v2, Eq. (5.15). The boundary first-contact conditioning, Simon–Lieb mass bound, repeated-source convention, anchor-mixture optimization, overlap accounting, and exact tree family were independently checked. The relay density was checked against Klausen's Theorem 4.1 and by its finite support formula; its square-chain obstruction and weighted moment bounds were derived exactly. No numerical critical-scaling experiment was used.

The latest native cut-parity theorem, critical pair-envelope summation, conditional plaquette concentration, exact two-edge-cut coefficient, and finite-volume Shannon passage were independently cross-checked. The completion quotient, original-law relay moments, relative thinning, information inequality, and combined error bound were also checked. The backbone factorization and mixed-domain switching were verified against arXiv:2510.23423v2, Definition 5.6, Lemma 5.7, and Eq. (5.10); the new attachment second moment and source-normalizer cancellation received separate review. No new numerical experiment was used.

The new Shannon cut identity, positive-gap geometry, compression continuity, reveal chain rule, sharp nonlinear conversion, and max-information cut theorem were independently cross-checked. The mean-width primary source and the original compact source-profile/Wick formulas were reread at their pinned commits. The rooted application was checked for target overlap, FK dependence, retained source normalization, and fixed-scale free exhaustion. The high-color note now distinguishes a sharp local condition number from an unproved necessary precision for all fixed-tolerance recovery problems. These are proof audits; no new numerical experiment was needed.

The new two-terminal factorization, diamond and neutral examples, tree-prism survival/capacity calculation, and source-weighted connectivity estimate were checked directly and independently within this continuation. The source-input audit traced CT containment through NMT and TH, distinguishing a Gaussian profile from a Gaussian field. No numerical critical-scaling evidence is used. This is an internal mathematical check, not a claim of external peer review.

The latest positive-crossing rank proof, its TV and signed extensions, the realizable raw and normalized color collisions, the amplification, and the marked original-law error estimates were independently cross-checked. The original tensor paper's mean-width and shifted-crossing statements were inspected at the pinned source commit, and WC4 was reread to verify the height-to-infrared deduction. The triangle and effective-interface corrections were also checked. No numerical experiment was needed.


### Four-port crossing seed

For a four-cycle with boundary syndrome \(1111\), the uniform affine parity has exactly two configurations, the two alternating matchings \(\{12,34\}\) and \(\{23,41\}\), each with probability \(1/2\). After assigning an auxiliary color to each connected component, the local tensor is the positive sum
\[
\mathsf X_q=\tfrac12\bigl(E_{12}(q)\otimes E_{34}(q)
+E_{23}(q)\otimes E_{41}(q)\bigr).
\]
At square-corner placement of side \(\ell\), the Euclidean sum inequality gives
\[
H(\mathsf X_q)\le
\min\{2\ell\log_2q+2\ell,\;2\sqrt2\,\ell\log_2q\}.
\]
The first bound is the original ordinary-sum calculation; the second comes from four wires to the square center. This is a positive mixture of alternate pairings, a different target from the paper's opposite-wire tensor. Its color coefficient normalization differs from that target by TV \(1-1/q\). The raw color representation also loses stochastic sewing and marked information, as proved above. The full corrected calculation is in [multi-terminal-partition-tensor.md](../work/multi-terminal-partition-tensor.md); the generic positive crossing shortcut is ruled out by [the price audit](../work/euclidean-price-audit.md).
