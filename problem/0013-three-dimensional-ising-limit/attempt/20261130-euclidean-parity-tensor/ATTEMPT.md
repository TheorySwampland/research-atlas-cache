# Attempt: Euclidean parity tensor

**Target.** The non-Gaussian component of problem 0013 for the zero-field nearest-neighbor critical Ising model on \(\mathbb Z^3\). The full scaling-limit, OS, and conformal clauses remain outside the result of this attempt.

**Route.** Retain normalized probability tensors and distinguished source events alongside Euclidean price. Reveal the red source component together with the exact independent full-current completion; use it as a macroscopic target bundle for the unrevealed blue source component. Encode the resulting rooted partition event with its marked binary color coefficient. In parallel, extend the deterministic mean-width price to a probability-sensitive max-information width, and seek a source-weighted lower bound on that stochastic price.

**Status.** A sharp rooted target-set decoder has been proved: its condition number depends only on the number of nuisance terminals, not the target-bundle size. The actual red source component plus the independent full-current completion gives a source-anchored target bundle on every record, with mean width at least \(cR\) and zero nuisance terminals; its conditional joining probability is read by one binary tensor coefficient with unit error constant. A new max-information width functional exactly recovers the tensor paper's deterministic partition price and assigns a noisy binary wire the value \(d\log_2(1+p)\), retaining its connection amplitude \(p\). The critical lower bound on this stochastic price remains open.

**Conclusion.** The relevant interface is a random macroscopic source component, not a prescribed finite port set. The algebraic price controls its geometric scale, while the marked coefficient and max-information width retain the missing probability amplitude. The next target is a source-weighted order-\(R\) lower bound on this probability-sensitive price. No non-Gaussian subsequence is proved.

## Latest continuation: source-component bundle and probabilistic price

The exact rooted target-set decoder is in [rooted-target-set-decoder.md](work/rooted-target-set-decoder.md). For a root \(r\), target set \(B\), and \(N\) nuisance terminals, its sharp color-decoder constant is
\[
L_N=\sum_{j=0}^{N}\binom Nj2^{N-j}F_j
\sim\frac{2N!}{(\log2)^{N+1}},
\qquad F_j=\sum_kS(j,k)k!.
\]
When \(N=0\), two colors read the root-to-\(B\) event from one coefficient with constant one, independent of \(|B|\).

For the actual source law, reveal the red native parity and the independent Bernoulli completion of the full two-current support. The component \(B_R\) containing the red source pair is then physically connected and satisfies \(W(B_R)\ge cR\) on every source record. Conditional on the independent blue auxiliary FK source component, its uniform blue affine parity induces a partition on the blue root pair and all of \(B_R\). Contract the always-connected blue source pair into one root. The event that this root block meets \(B_R\) is a sufficient four-source joining event, and its conditional probability is exactly one minus a single binary equality-color coefficient. No fixed four-port event or favorable-record reweighting is used.

The note [probabilistic-euclidean-price.md](work/probabilistic-euclidean-price.md) defines a probability-sensitive extension of the deterministic mean-width formula using order-\(\infty\) mutual information across hyperplane cuts. For a deterministic partition, it equals the sum of the tensor-paper prices of its diagonal blocks. For a binary noisy wire with connection probability \(p\), it is \(d\log_2(1+p)\), not the full rank price \(d\) for every \(p>0\). Applied to the two source components, this turns the non-Gaussianity target into an order-\(R\) lower bound on the source-weighted stochastic information price.

This max-information functional is not the tensor paper's algebraic spectral point and does not inherit shifted crossing automatically. The positive-crossing obstruction remains relevant. The missing result is a probability-preserving crossing or information-flow lower bound under the original critical source law.

## Previous continuation: high-color conditioning

For an \(n\)-class interface, the raw \(q\)-color tensor is non-injective when \(q<n\). Taking \(q\ge n\) restores the full partition law by Möbius inversion, but the exact Lipschitz constant for reading the marked two-terminal join probability is
\[
L_n=\sum_{m=2}^{n}[S(n,m)-S(n-1,m)](m-2)!,
\qquad L_n\ge(n-2)!.
\]
In fact \(L_n\sim 2n!/[n(n-1)(\log2)^{n-1}]\). Thus high color count trades exact information loss for factorial instability. The derivation and a finite exact verifier are in [partition-color-conditioning.md](work/partition-color-conditioning.md).

This sharpens the next route: contract a legitimately revealed background first and count the *effective* incident classes \(k\), not merely the physical ports. The same decoder constant is then \(L_k\). No scale-uniform source-weighted bound on \(k\) has been proved.

## Previous continuation

Let \(P\) be the normalized tensor of two opposite wires with alphabet sizes \(m,n\). If a probability tensor \(Q=\sum_kA_k\), with \(A_k\ge0\), approximates \(P\) within total variation \(\varepsilon\), and \(r_k\) is each summand's rank across one of the two alternate crossing cuts, then
\[
\boxed{\sum_k r_k\ge(1-2\varepsilon)_+mn.}
\]
Thus the paper's algebraic exponent \(\sqrt{t^2+u^2}\) cannot replace \(t+u\) in a universal positive implementation with small error. This is a statement about the fixed color-wire basis, not a lower bound for all partition encodings. The square seed's previous price upper bound was correct; a center-star construction improves the binary bound to \(2\sqrt2\,\ell\).

There is an earlier information loss even before taking a spectral price. The raw binary color tensors of a three-port cycle and a three-path theta graph agree exactly, while their marked connection probabilities are \(1/2\) and \(1/4\). Series and parallel composition gives equal entire raw terminal tensors with connection probabilities tending to \(1-e^{-1}\) and zero. Component-normalized color laws fix final pair readout, but a realizable three-cycle star and theta graph still have identical normalized color laws and different probabilities \(3/8,1/2\) after a future wiring. Full partition join, with closed components given weight one, remains faithful.

For the actual critical source law, the inherited full-current envelope yields a new cost for a fixed four-odd-port row:
\[
\alpha_R\le C A_R^2/R^3\le C/R^2.
\]
The bound includes the row's coarse-syndrome probability. A catalogue of \(M_R\) fixed macroscopic four-port sets costs at most \(CM_RA_R^2/R^3\), even when its member is selected adaptively. Constant contribution through this construction requires \(M_R\gtrsim R^3/A_R^2\gtrsim R^2\); fixed separated port bundles have a corresponding physical endpoint budget. These are not universal tensor-rank bounds.

A useful approximation theorem goes in the other direction. Replace any number of local partitions supported in one fixed source-free \(Q_\ell\) by stochastic refinements, so every retained connection remains physical. With the original source law and all exterior connections retained,
\[
\boxed{0\le E_{\rm src}J-E_{\rm src}\widetilde J
 \le \min\{1,C\ell^2A_R^2\mathcal L_R/R\}.}
\]
The worst row-wise total variation can be one. The error is small whenever the original probability of a macroscopic current arm from that box is small. Adaptive selection has a separate paid bound: if a selected box has arm probability \(\delta\) and each fixed box has probability at most \(p\), then
\[
I(\mathcal H;X)\ge\delta\log(1/p)-h_2(\delta).
\]
No low-information useful selector or scale-uniform retained connection lower bound has been constructed.

## Earlier composition

Suppose a blue graph is obtained by inserting connected two-terminal pieces \(H_e\) into a coarse graph \(M\). Its sourced affine law factors exactly as
\[
 \eta_e=\tau_e\gamma_e+\xi_e,\qquad
 \tau\sim\operatorname{Unif}(\gamma_M+Z(M)),\qquad
 \xi_e\sim\operatorname{Unif}Z(H_e),
\]
with independent local cycle variables and with the coarse parity averaged at its original weight. If \(I(\tau)\) consists of the occupied coarse edges in its source component, valid local root-unit certificates give
\[
 p_R\ge E_{\rm src}E_{\tau\mid\mathcal H}
 \left[1-\prod_{e\in I(\tau)}(1-2^{1-k_e})\right].
\]
Unusable local pieces contribute zero. This applies even when the original graph is a single two-connected block. On two parallel chains of \(m\) diamonds, the best single global root-unit bond has value \(1/2\), while the composition gives \(1-2^{-m}\); retaining the two anchored even end pieces recovers the exact odd-union value \(1-2^{-m-2}\). These are finite conditional examples.

The new physical-law estimate is complementary. In the fixed source-free macroscopic window, with the complete two-current support \(\mathcal H_{\rm cur}\), switching and the retained endpoint normalizers give
\[
 P_{\rm src}(x\leftrightarrow y\text{ in }\mathcal H_{\rm cur})
 \le [G_c(x-y)+Ch_R]^2.
\]
On the inherited SQ sequence this implies, for \(L\asymp R\),
\[
 P_{\rm src}(Q_\ell\leftrightarrow\partial Q_{8L})
 \le \min\{1,C\ell^2A_R^2\mathcal L_R/R\},
 \quad A_R=R^{3/2}h_R,\quad
 \mathcal L_R=1+\log_+(R/A_R^2).
\]
Consequently a background touching every box of radius \(\ell=o(\log R)\) has vanishing original mass on a bounded-height branch. This pays the failure of that proposed sprinkling route; it does not show that source joining itself vanishes.

## Current finite result

The full two-current support has the exact native representation
\[
 \operatorname{supp}(n_r+n_b)\stackrel{\rm law}{=}
 \eta_r\cup\eta_b\cup\zeta,
 \qquad \zeta\sim\operatorname{Ber}(\tanh^2\beta_c)
\]
on all physical edges, independently of the native parities. Build the auxiliary FK graphs by independent parity supplementation, then reveal \(\eta_r,\zeta\). This leaves the blue affine cycle law uniform. The auxiliary FK in this construction need not contain the full current.

In a blue source-corridor block, let a source-separating cut have two connected shores. If its endpoint marks use \(k_B\) revealed background-component classes, including the red source class, its cycle trace rank is exactly \(k_B-1\) and its root-unit probability is
\[
 q_B=2^{1-k_B}
\]
with automatic affine compatibility. Optimize the class count before drawing the blue cycle. Different source blocks have independent cycle variables, giving
\[
 \boxed{p_R\ge E_{\rm src}\left[1-\prod_B(1-q_B)\right].}
\]
The expectation retains every original source, red, and completion weight. This is a proved lower certificate. No constant lower estimate for its right side has been obtained at criticality.

## Local affine refinement

Let \(E_\alpha\) be valid affine connection witnesses in the remaining uniform binary space, let \(C\subseteq\bigcap_\alpha E_\alpha\), and write
\[
 q=P(C),\qquad
 t=\sum_\alpha\bigl(P(E_\alpha)-q\bigr),\qquad
 O=\sum_{\alpha\ne\gamma}\bigl(P(E_\alpha\cap E_\gamma)-q\bigr).
\]
Then
\[
 \boxed{P(\text{connection})\ge q+\frac{t^2}{t+O}.}
\]
The residual fraction is zero when its denominator is zero. All terms are exact compatible-affine-rank probabilities in the original conditional measure.

After a full red odd-graph reveal, aggregate its actual connected components by \(Q_{\eta_r}\), with source class \(o\). Every red source cut satisfies \(Q_{\eta_r}T_r\eta_r=e_o\). A blue cut therefore supplies the valid affine event
\[
 Q_{\eta_r}T_b(\gamma_b+\xi_b)=e_o,\qquad
 \xi_b\sim\operatorname{Unif} Z(K_b).
\]
The reveal is averaged over its entire original law. It does not condition on successful connection.

On a measurable family \(F_R\) of records, the sufficient quantitative target is
\[
 \mathbb E_{\rm src}[\mathbf1_{F_R}t]\ge c_0>0,\qquad
 \mathbb E_{\rm src}[\mathbf1_{F_R}(t+O)]\le C<\infty.
\]
Here the expectation includes the original source bias and, when used, the original red reveal. These estimates would give a constant connection floor. They remain unproved.

## Reading map

* [Positive crossing rank obstruction, stochastic error, and verified Euclidean price](work/euclidean-price-audit.md).
* [Probability-preserving partition sewing and realizable binary-color counterexamples](work/stochastic-partition-sewing.md).
* [High-color injectivity and the exact marked-decoder condition number](work/partition-color-conditioning.md).
* [Original-law port cost, marked compression error, and adaptive selection](work/marked-partition-estimate.md).
* [Two-terminal composition within one source block, and neutral reveal](work/within-block-composition.md).
* [Multi-terminal boundary syndromes, partition tensors, and safe stochastic compression](work/multi-terminal-partition-tensor.md).
* [Original-source-law bound and the cost of dense sprinkling](work/critical-bond-cost.md).
* [Exact source survival, closed cuts, and the ordinary-capacity obstruction](work/source-marked-capacity.md).
* [Connected-shore cut: exact rank and automatic compatibility](work/quotient-rank.md).
* [Normalized source-block composition and non-forced example](work/normalized-gluing.md).
* [Full-current activation, auxiliary FK coupling, and paid thick-window substitution](work/contact-activation.md).
* [Current target and source-weighted transfer](work/multiway-cut-family.md).
* [Affine core subtraction, exact improvement, and physical theta example](work/affine-core-subtraction.md).
* [Sound source quotient and the one-color reveal](work/source-quotient.md).
* [Exact marginalization outside the source block corridor](work/source-block-reduction.md).
* [Signed Fourier geometry and the witness Gram matrix](work/signed-affine-geometry.md).
* [Exact relation-tensor price, with the corrected coefficient convention](work/parity-relation-tensor.md).
* [Four-region finite calculation and its limits](work/four-region-cycle.md).
* [Linear-price ladder with exponentially small full-current connection](work/ladder-obstruction.md).
* [Microscopic price under the original source-conditioned FK law](work/microscopic-price.md).
* [Result and remaining gap](output/status.md).

## Correction in this continuation

The triangle example does not improve on the admissible root-unit family: the source-separating bond \(\delta(\{a\})\), with one physical endpoint marked per edge, already gives its exact probability \(1/2\). The earlier comparison used a non-source-separating cut and a two-endpoint trace. It is withdrawn. The multi-terminal note also now makes conditional uniformity, arbitrary-subgraph marginalization, the common partition ground set, and the marked effective interface explicit. Its raw color tensor is kept distinct from a stochastic partition state.

The inherited “Gaussian native containment” concerns a Gaussian source profile, not an assumed Gaussian field or scaling limit. NMT4 is a proved original-law containment theorem; TH transfers it to compact separated sources using SQ normalizer comparisons. The earlier description as an additional Gaussian-containment hypothesis is corrected. This changes the assumption statement, not the previously calculated lower-bound order.

The initial binary three-output example has one shared bit, \(\Delta_3(2)\), not \(\Delta_3(4)\). Binary indices do not require tensor coefficients in characteristic two; the Fourier calculation is over \(\mathbb C\), and no \(\mathbb F_2\)-to-\(\mathbb C\) field extension exists. The disjoint-cycle packing bound also does not identify the matching rank. Both points are corrected in their original notes.

## Boundary

* Write only this attempt directory; leave the problem statement and previous research units unchanged.
* Preserve exact critical coupling, the original free-volume prescription, affine offsets, and the original source weights.
* A favorable family must retain its original probability in every average.
* Distinguish finite algebra and conditional examples from an estimate for the critical lattice law.

