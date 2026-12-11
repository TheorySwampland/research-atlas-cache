# A native detour can absorb the even part of a cap dipole

The [free-field bound](closed-collar-free-odd-field-transfer.md) is pointwise in the odd source and cannot be substituted into a signed gradient. For a restricted local geometry the contrast can instead be eliminated while keeping a ferromagnetic two-port midpoint. One can then compute exactly when the response to the **sum** of the two terminal spins cancels.

## Eliminate the center and the detour

Condition on the physical labels and on the spins outside a bounded patch. Assume an even cap center has spin \(u\) and local field \(H\) from the conditioned spins. The part being reversed is \(a u(s-t)\), with \(s,t\) its two opposite odd contacts. All other interactions of \(u\) with sites not conditioned have to be absent; they can also be held fixed by enlarging the conditioned set. Suppose \(s,t\) have an induced native odd path of length \(\ell\) whose internal sites are in the patch and off the active cap, so their remaining neighbors contribute fixed fields. For a flat row there is such a four-edge geometric detour one layer inward if those three internal labels are odd. Any native direct coupling between \(s,t\), if present, is nonnegative. Arbitrary unchanged interactions with the conditioned spins are allowed.

All internal path fields have an absolute bound \(B\), and path couplings lie between \(j>0\) and \(J_{\max}\). Summing path spins gives an effective weight
\[
   P_{s,t}=\text{const}\times \exp(h_s s+h_t t+J_{\mathrm{path}}st).
\]
For each ordered edge use the positive \(2\times2\) matrix \(T_i(r,q)=\exp(J_i rq+b_{i-1}r)\), with \(b_0=0\) and \(b_1,\ldots,b_{\ell-1}\) the internal fields. The product has entries \(P_{s,t}\) and determinant \(\prod_i 2\sinh(2J_i)\). Consequently
\[
 J_{\mathrm{path}}
   =\tfrac14\log\!\left(1+\frac{\det P}{P_{+,-}P_{-,+}}\right)
   \ge \tfrac14\log\!\left(
      1+\frac{[2\sinh(2j)]^\ell}
              {2^{2(\ell-1)}\exp[2\ell(J_{\max}+B)]}
   \right).
\]
The last inequality bounds each matrix-product entry by its number of summands times the maximum weight. It is uniform over exterior configurations satisfying the motif, even with mixed-sign fields. External terminal fields can be added to \(h_s,h_t\); they do not affect the cross ratio.

Summing \(u\) in the two endpoint weights gives \(2\cosh(H\pm a(s-t))\). The average of these local unnormalized weights is \(2\cosh H\cosh(a(s-t))\). The second factor decreases the terminal coupling by
\[
 c_a=\tfrac12\log\cosh(2a).
\]
Thus when \(c_a\) is below the displayed positive lower bound, the normalized common midpoint \(\lambda\) on \(s,t\) is still ferromagnetic, with the same terminal fields \(h_s,h_t\) and net coupling \(J_{\mathrm{path}}+J_{\mathrm{direct}}-c_a\ge0\). The two conditional endpoint laws have normalized densities proportional to \(1\pm L\), where
\[
    L=k(s-t),\qquad k=\tfrac12\tanh H\,\tanh(2a).
\]
This is an exact conditional statement at a fixed nonzero strength, uniform in the host size. Without a direct edge or detour, the same local midpoint has coupling \(-c_a\); positivity cannot be assumed for every label configuration.

## The transmitted even and odd terminal weights

For \(Y=A_s s+A_t t\) one obtains
\[
 \langle Y\rangle_+-\langle Y\rangle_-
 =\frac{k}{1-(\mathbb E_\lambda L)^2}
 \left[(A_s-A_t)\operatorname{Var}_\lambda(s-t)
       +(A_s+A_t)(\operatorname{Var}_\lambda s-\operatorname{Var}_\lambda t)\right].
\]
In particular the coefficient multiplying the *sum* of the readout weights is the difference of terminal variances, not the sum of their native cluster masses. It vanishes exactly if the terminal fields agree, by exchange, or are opposite, by exchange followed by simultaneous spin flip. Quantitatively
\[
 |\operatorname{Var}_\lambda s-\operatorname{Var}_\lambda t|
 \le 4\min\{|h_s-h_t|,|h_s+h_t|\}.
\]
To see this, use \(\operatorname{Var}s-\operatorname{Var}t=m_t^2-m_s^2\), and change only \(h_t\) to either \(h_s\) or \(-h_s\). Each spin mean changes by at most the size of the field change, since its derivative is a covariance of two spins with absolute value at most one. At the respective symmetric reference the difference or sum of the means vanishes. The same regression calculation retains the signed response in the remaining antisymmetric readout.

For the actual Ward windows the terminal coefficients would have to come from propagating the buffered probes through the exterior. The local computation neither bounds the exterior terminal field imbalance nor compares the exterior normalizers of multiple patches. It supplies a precise test for a proposed short detour: keep a positive effective coupling after the even subtraction, and compare **terminal fields**, in addition to matching readout weights. A detour on its own pays only the first part.
