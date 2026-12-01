# Attempt: Euclidean parity tensor

**Target.** The non-Gaussian component of problem 0013 for the zero-field nearest-neighbor critical Ising model on \(\mathbb Z^3\). The full scaling-limit, OS, and conformal clauses remain outside the result of this attempt.

**Route.** Retain normalized probability tensors and distinguished source events alongside the Euclidean price. Marginalize off-corridor cycle factors when useful; reveal the red parity and an independent exact completion of the full current union; collapse their actual connected components. Connected-shore blue cuts then give automatically compatible local probabilities. Compose independent source blocks with a normalized product witness, using affine core subtraction inside a block when useful.

**Status.** Continuing. The connected-shore rank, full-current quotient, and normalized block composition are proved as finite-volume statements. A genuine non-forced FK encounter example checks the composition. Substitution of the inherited thick-window inputs, with their Gaussian-containment and SQ hypotheses retained, does not improve the old vanishing scale floor. No scale-uniform critical connection estimate or non-Gaussian subsequence has been proved.

**Conclusion.** The current concrete target is the original-law expectation of the normalized success probabilities of root-touched bonds in the blue source corridor. The linear algebra now supplies their exact rank and automatic compatibility; their critical occurrence probability remains the missing input.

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

The initial binary three-output example has one shared bit, \(\Delta_3(2)\), not \(\Delta_3(4)\). Binary indices do not require tensor coefficients in characteristic two; the Fourier calculation is over \(\mathbb C\), and no \(\mathbb F_2\)-to-\(\mathbb C\) field extension exists. The disjoint-cycle packing bound also does not identify the matching rank. Both points are corrected in their original notes.

## Boundary

* Write only this attempt directory; leave the problem statement and previous research units unchanged.
* Preserve exact critical coupling, the original free-volume prescription, affine offsets, and the original source weights.
* A favorable family must retain its original probability in every average.
* Distinguish finite algebra and conditional examples from an estimate for the critical lattice law.

