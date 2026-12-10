# Common bond deletions cost one less power of scale in the signed Ward test

A thin line of bond defects can be deleted on both branches of the closed-collar comparison without changing its limiting two-window Ward data. The defects must be matched **in the original coordinates**, before applying the two inverse rewirings. The normalized signed error is at most \(C N_R\chi_R/R^3\) for \(N_R\) deleted or weakened bonds. Bounding the two changes separately gives \(C N_R\chi_R/R^2\) instead. Thus a matched rim of length \(O(R)\) is negligible along any \(\chi_R=o(R^2)\) subsequence, while an unmatched rim is not covered.

## Compare one common defective law, then translate

Take a sufficiently large finite free host, original critical bond law \(J_0\), and \(J_*=J_0-D\) with \(0\le D_e\le (J_0)_e\), supported on \(N_R\) bonds. The defect need not be flat or invariant under any translation. Denote the corresponding covariances by \(G_0,G_*\). Use the inverse cubical or spherical permutations from the [exact closed-collar reference](closed-collar-rewire-ward.md). Write \(P_\pm\) for the corresponding orthogonal permutation operators and use endpoint covariances \(P_\pm G_*P_\pm^{\mathsf T}\), not identical coordinate masks on the two already rewired models.

For a buffered window pair, write \(f_\pm=P_\pm^{\mathsf T} f\) and \(g_\pm=P_\pm^{\mathsf T} g\). These are just the original profiles, each translated by a unit step in opposite directions if inside, or fixed if outside. For any common covariance \(G\) the signed test is
\[
 {\cal W}_R(G)=\frac R2\big[f_+^{\mathsf T}Gg_+-f_-^{\mathsf T}Gg_-\big].
\]
Taking \(G=G_*\) instead of \(G=G_0\), the difference is a sum of only two defective bilinear forms, each on one differentiated original window:
\[
 {\cal W}_R(G_*)-{\cal W}_R(G_0)
 =\tfrac12[R(f_+-f_-)]^{\mathsf T}(G_*-G_0)g_+
 +\tfrac12 f_-^{\mathsf T}(G_*-G_0)[R(g_+-g_-)].
\]
For an inside/outside test the second term is zero when \(g\) is outside. If both tests are inside, the same identity controls spurious same-side response from the loss of translation symmetry of the defective law. A uniform bound on \(R(f_+-f_-)\) after rescaling follows by differentiating the fixed smooth profile. No spatial derivatives of the defective correlation function are needed.

## Charge the defects without a Ward factor

Use the positive interpolation from \(J_*\) up to \(J_0\). Griffiths and the zero-field Lebowitz bound give, entrywise,
\[
 0\le G_0-G_* \le G_0 D G_0 .
\]
In fact \(G'_t=G_tDG_t+U_t\) with \(U_t\le0\) entrywise, and \(G_t\le G_0\). Thus for signed windows \(u,v\) the absolute difference is bounded by
\[
 \sum_{\{x,y\}}D_{xy}\big[(G_0|u|)_x (G_0|v|)_y
                            +(G_0|u|)_y (G_0|v|)_x\big].
\]
All windows in the identity, including the rescaled differences, have coefficients bounded by \(C/A_R\) on fixed macroscopic boxes, where \(A_R^2=R^3\chi_R\). Restrict defect endpoints to a fixed macroscopic enlargement of these boxes, as for a collar rim. The original convolution bound there is \(C\chi_R/A_R\). Summing over the defects gives
\[
 |{\cal W}_R(G_*)-{\cal W}_R(G_0)|
      \le C_{f,g}\,\frac{\chi_R}{R^3}\sum_e D_e .
\]
The estimates pass to free exhaustion with the same normalization taken from the original undeformed state. For a rim of area \(O(Rw)\), the sufficient condition is \(w\chi_R/R^2\to0\). The two opposite rewirings can therefore use a common defective reference that drops a line of problematic couplings, provided the line is carried by each branch's own permutation.

One can quantify imperfections in the match. If the two preimage defect masks are \(D_+,D_-\), first use the common component \(D_\cap=\min(D_+,D_-)\); for the two additional nonnegative disjoint masks apply the same monotone covariance comparison separately, **without** a probe derivative. The bound is then
\[
 C_{f,g}\frac{\chi_R}{R^3}
  \left(\sum_e(D_\cap)_e+R\sum_e|D_{+,e}-D_{-,e}|\right).
\]
When stitching two gauges, it is the unmatched coupling mass, not the total deleted rim mass, that carries the full Ward penalty. This is an endpoint estimate. It does not say that the connected response on two unrelated interpolating paths can be compared by this bound, and it does not localize the exact signed likelihood score.
