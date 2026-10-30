# Original Bockstein: valuation gate for the quartic exchange remainder

Continuation note (2026-10-30). This is a necessary-condition calculation, not a proof of the physical cap or the Lin–Pei conjecture.

Retain the exact exchange identity from exchange-trace.md:
[
C_\Phi=\tfrac12 Z_n(\Xi_4)+\frac{nD(d_2-d_1)}{12}+d_1A_n-\frac{d_1D}{24},
\qquad A_n=\sum_{m=1}^n\sigma_1(m)d_{n-m}.
]
On the odd-n, D=2d with d odd branch, the selected condition is C_\Phi-3s in 4R, s=nD^2/12. Substitution gives the *exact* equivalent target
[
Z_n(\Xi_4)+\frac{nD(d_2-d_1)}6+2d_1A_n-\frac{d_1D}{12}-\frac{nD^2}{2}\in8R.
]
The multiplication by two here is only an equivalence of fractional congruences in K, not a replacement of the original cap or a permission to enlarge its clearing factor. In particular, knowledge of Z_n(\Xi_4) merely modulo 2R is insufficient for this 8R test.

For any specified integral scalar \delta clearing the *original* weight-two coevaluation, \delta\Xi_4 is integral by the original-mode expression. Consequently \delta Z_n(\Xi_4) lies in R. This gives only a denominator bound and **does not** imply the required residue modulo 8\delta R. Any proposed primary decomposition must preserve its descendant contacts and recover the same unscaled 8R congruence.

A second independent gate remains the full matrix congruence Y-\mathsf K(Y) in 2\mathfrak o for each actual Y in the skew creator kernel. Its trace-even quadratic companion is automatic once this linear condition holds, but no scalar trace congruence proves this matrix condition. Nor does either condition construct the incoming cochain or compare its value with the original secondary cap.

The previously established source relation W_n=\beta_n q_\omega+d_2\mathcal B_n^{sel} continues to force every genuine physically graded ordinary-sphere character to vanish on W_n. Thus the sought nonzero half-value can only be obtained through a separately justified physical comparison that contradicts that source relation, not by assigning the value to a candidate.

Next input: compute Z_n(\Xi_4) modulo 8R at its original conductor and the complete operator \mathsf K on the current-moment kernel; then verify all incoming, unit, and merge faces. No new result on universal T_2 integrality is claimed.
