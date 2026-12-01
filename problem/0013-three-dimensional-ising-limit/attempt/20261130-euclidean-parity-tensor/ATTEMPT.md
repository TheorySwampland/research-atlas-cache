# Attempt: Euclidean parity tensor

**Target.** The non-Gaussian component of problem 0013 for the zero-field nearest-neighbor critical Ising model on \(\mathbb Z^3\). The full scaling-limit, OS, and conformal clauses remain outside the result of this attempt.

**Route.** Use the Euclidean tensor theorem to audit the linear cost of FK parity witnesses, then retain the missing affine event data. First marginalize independent blocks outside the two-terminal source corridor when useful. Reveal one color under its original law, collapse its actual connected components, and estimate a family of remaining-color witnesses after subtracting their common affine event.

**Status.** Continuing; exact finite certificates and quantitative obstructions are proved in this attempt. The affine core subtraction can strictly outperform every old nonnegative prior on a fixed witness family, including an exponentially separated physical example. No scale-uniform critical connection estimate or non-Gaussian subsequence has been proved.

**Conclusion.** The raw-price compression proposed initially is insufficient. The usable continuation is a sound source-component quotient combined with affine core subtraction. The remaining target is a positive source-weighted residual witness mass with controlled residual overlap.

## Main finite result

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

