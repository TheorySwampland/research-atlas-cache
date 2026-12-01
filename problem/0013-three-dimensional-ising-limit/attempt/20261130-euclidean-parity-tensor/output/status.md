# Status

**State:** open. The latest continuation extends exact normalized composition inside a single two-connected block to arbitrary multi-terminal pieces, retaining their full connectivity partitions and neutral-cycle relays. A probability-safe stochastic-kernel contraction is now exact on every finite graph. The earlier source-weighted dense-sprinkling obstruction and ordinary-capacity counterexample remain in force. No improved critical joining lower bound or non-Gaussianity is proved.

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
where \(J_o\) tests whether the join of local partitions connects the red-root class to the blue-source class. This retains even-cycle relays that are invisible to a single root-unit cut.

A three-port triangle gives a strict finite example. With boundary syndrome \(110\), the two equally likely local parities are \(\{ab\}\) and \(\{ac,bc\}\). If \(a,b\) are blue-anchored and \(c\) is the red root, the partition kernel gives exact connection probability \(1/2\). The local root-unit trace target on \(\delta(\{c\})\) has affine trace set \(\{000,110\}\), so its root unit \(001\) is incompatible. This cut is not asserted to be a global source-separating bond; the example only shows that the local trace test misses a connection carried by an even cycle.

For any row-stochastic approximations \(\widetilde K_i\) with uniform row-wise total-variation errors at most \(\varepsilon_i\), the global connection probability changes by at most \(\sum_i\varepsilon_i\). This is the safe probability norm for any Euclidean-price-guided tensor compression. The spectral price can guide boundary-channel compression, but cannot replace stochastic normalization.

The detailed factorization, partition kernel, triangle calculation, total-variation bound, and tree-decomposition state count are in [multi-terminal-partition-tensor.md](../work/multi-terminal-partition-tensor.md). The critical source-weighted average of this contraction remains unestimated.

## Next step

Estimate the joint original-source law of useful two-terminal pieces and the coarse component that anchors them, or control the compatible closed-cut mass inside a region with no useful such decomposition. Retain the actual neutral parity relays in the known background when independent of the remaining variables. The next lower-bound argument must tolerate a sparse physical background: on the stated low-height branch, a sublogarithmically dense one is too rare, and ordinary capacity cannot replace source survival even graphwise.

The next claimed advance toward non-Gaussianity must be a new source-weighted estimate for those actual families. The finite identities and examples above are tools and route tests; they are not that estimate.

## Verification

The new two-terminal factorization, diamond and neutral examples, tree-prism survival/capacity calculation, and source-weighted connectivity estimate were checked directly and independently within this continuation. The source-input audit traced CT containment through NMT and TH, distinguishing a Gaussian profile from a Gaussian field. No numerical critical-scaling evidence is used. This is an internal mathematical check, not a claim of external peer review.


### Four-port crossing seed

For a four-cycle with boundary syndrome \(1111\), the uniform affine parity has exactly two configurations, the two alternating matchings \(\{12,34\}\) and \(\{23,41\}\), each with probability \(1/2\). After assigning an auxiliary color to each connected component, the local tensor is the positive sum
\[
\mathsf X_q=\tfrac12\bigl(E_{12}(q)\otimes E_{34}(q)
+E_{23}(q)\otimes E_{41}(q)\bigr).
\]
At square-corner placement of side \(\ell\), the Euclidean sum inequality gives
\[
H(\mathsf X_q)\le 2\ell\log_2q+2\ell.
\]
This is a positive local two-channel crossing seed, structurally analogous to the shifted-crossing theorem but not its exact identity. The general algebraic crossing decomposition does not automatically preserve nonnegative stochastic kernels. A probability-level transfer must retain normalization or pay a row-wise total-variation error. The full calculation and caveat are in [multi-terminal-partition-tensor.md](../work/multi-terminal-partition-tensor.md).
