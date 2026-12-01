# Attempt: Euclidean parity tensor

**Target.** The non-Gaussian component of problem 0013 for the zero-field nearest-neighbor critical Ising model on \(\mathbb Z^3\). The full scaling-limit, OS, and conformal clauses remain outside the result of this attempt.

**Route.** Retain normalized probability tensors and distinguished source events alongside the Euclidean price. Reveal the red parity, exact independent current completion, and independent neutral blue factors, then contract their actual connected components. Inside a source block, first factor through two-terminal pieces, then use the multi-terminal boundary-syndrome factorization and its connectivity-partition kernels. Retain the stochastic local kernels and the distinguished root/source functional; use Euclidean price only to guide a compression whose probability error is controlled.

**Status.** Continuing. Exact normalized composition now works inside certain single two-connected blocks, and the multi-terminal partition tensor retains even-cycle relays missed by root-unit cuts. A four-port cycle gives a positive two-channel crossing seed with an explicit Euclidean-price bound. The stochastic-kernel contraction is exact, with a total-variation error bound for safe compression. The original-source-weighted dense-sprinkling obstruction and tree-prism capacity counterexample remain. No improved critical joining lower bound or non-Gaussian subsequence is proved.

**Conclusion.** The remaining target is a positive original-law average of the normalized partition-tensor contraction. Euclidean price may guide compression of boundary channels, but probability control requires row-stochastic kernels and a summable total-variation error. The critical average remains unproved.

## Current continuation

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

The inherited “Gaussian native containment” concerns a Gaussian source profile, not an assumed Gaussian field or scaling limit. NMT4 is a proved original-law containment theorem; TH transfers it to compact separated sources using SQ normalizer comparisons. The earlier description as an additional Gaussian-containment hypothesis is corrected. This changes the assumption statement, not the previously calculated lower-bound order.

The initial binary three-output example has one shared bit, \(\Delta_3(2)\), not \(\Delta_3(4)\). Binary indices do not require tensor coefficients in characteristic two; the Fourier calculation is over \(\mathbb C\), and no \(\mathbb F_2\)-to-\(\mathbb C\) field extension exists. The disjoint-cycle packing bound also does not identify the matching rank. Both points are corrected in their original notes.

## Boundary

* Write only this attempt directory; leave the problem statement and previous research units unchanged.
* Preserve exact critical coupling, the original free-volume prescription, affine offsets, and the original source weights.
* A favorable family must retain its original probability in every average.
* Distinguish finite algebra and conditional examples from an estimate for the critical lattice law.

