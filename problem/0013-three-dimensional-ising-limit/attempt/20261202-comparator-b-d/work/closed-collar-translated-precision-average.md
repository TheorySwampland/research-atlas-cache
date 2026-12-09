# Averaging translated cubical collars improves the common-image endpoint error

Use the [area-optimal rectangular-loop permutation](area-optimal-closed-collar.md) and the [common original covariance images](closed-collar-common-precision-probe.md). A submacroscopic average of translated collars cancels more of the quadratic endpoint cost. The estimate uses only the original raw precision norm, with no locality assumption on that precision.

Fix a buffered mixed pair \(f,g\) and put \(v=G_0 f,\ w=G_0 g\) in the normalized-source convention of the common-image calculation. Write \(P_j\) for the permutation translated by \(j e_1\), \(0\le j<L\), and \(d_{j,\pm}z=(P_j^{\pm1}-I)z\), \(b_jz=d_{j,+}z+d_{j,-}z\). Take \(1\le L=o(R)\). Each permutation and its inverse act on the supports of the two probes exactly as before: on the inner probe by the same unit translation and on the exterior probe as identity. Thus all \(L\) of the exact magnetic Ward numerators coincide. The signed quadratic error for each is
\[
 E_j=(b_jv)^{\mathsf T}K_0d_{j,-}w-(d_{j,+}v)^{\mathsf T}K_0 b_jw .
\]
All estimates below are in free exhaustion at fixed \(R,L\), so the finite-host raw bound \(\|K_0\|\le C\) is sufficient.

For either image \(z\), a first difference costs at most \(s=C\chi_R/(R A_R)\) and a second at most \(s/R\), with \(A_R^2=R^3\chi_R\). The union of the translated supports has \(O(R^3)\) sites. The forward and backward steps are opposite except at loop corners, so \(b_j z\) is bounded pointwise by \(C s/R\) plus a term of size \(C s\) supported on the \(O(R^2)\) corners. Each original corner family lies on a plane \(x_1+x_2=\mathrm{const}\) or \(x_1-x_2=\mathrm{const}\). Translation by \(j e_1\) makes these level sets distinct for each family. Thus every site is a corner for at most four values of \(j\) and the total corner support is \(O(LR^2)\). Consequently
\[
 \left\|L^{-1}\sum_j b_j z\right\|_2
 \le C\left(\frac{\sqrt{\chi_R}}{R^2}
          +\frac{\sqrt{\chi_R}}{R^{3/2}\sqrt L}\right),
 \qquad \sup_j\|b_jz\|_2\le C\frac{\sqrt{\chi_R}}{R^{3/2}}.
\]
Also \(d_{j,\pm}z-d_{0,\pm}z\) vanishes wherever the translated and original displacement fields agree. Their discrepancy is in an \(O(L)\)-neighborhood of the finitely many planar boundaries of the constant-displacement polygons in each layer (including the polygon boundaries for the inverse), with \(O(LR^2)\) lattice sites in total. The vertical extrusion is unaltered by the translation. The difference is bounded by \(C s\) there. Therefore
\[
 \sup_j\|d_{j,\pm}z-d_{0,\pm}z\|_2
    \le C\frac{\sqrt{\chi_R}\sqrt L}{R^{3/2}},
 \qquad \|d_{0,\pm}z\|_2\le C\frac{\sqrt{\chi_R}}R .
\]
In the average of \(E_j\), first pair the averaged \(b_j\) against \(d_{0,\pm}\), then use the last bound for the difference. Multiplying by the Ward factor \(1/(2a)\), \(a=R^{-1}\), gives
\[
 \frac{1}{2a}\left|L^{-1}\sum_j E_j\right|
 \le C\chi_R\left(R^{-2}+R^{-3/2}L^{-1/2}+R^{-2}L^{1/2}\right).
\]
With \(L=\lfloor\sqrt R\rfloor\) this is \(O(\chi_R/R^{7/4})\), versus \(O(\chi_R/R^{3/2})\) for the single collar. The average stays within the original buffered collar up to \(o(1)\) enlargement, and each bare bond contribution still has the same uniform \(O(\chi_R/R^2)\) bound after division by \(2a\). Thus if \(\chi_R=o(R^{7/4})\), the signed average of the path-dependent connected precision integrals on common original covariance images has the exact mixed Ward limit. This estimate does not control the middle-path transport \(K_{t,\pm}G_0\), assume that susceptibility bound holds for the original model, or construct a local Ward observable.
