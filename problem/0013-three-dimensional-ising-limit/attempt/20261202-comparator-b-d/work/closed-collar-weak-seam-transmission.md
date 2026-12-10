# Uniform weak-seam transmission on the original reflected slabs

The [cubic expansion of the inverse covariance](closed-collar-weak-seam-cubic.md) is at fixed volume. A separate estimate in ordinary covariance is uniform in the slab size: until the seam strength times the **isolated port susceptibility norm** is small, the two slabs transmit the leading two-point signal with a controlled relative cubic error. For reflected probes the leading coefficient is a squared norm. The proof also bounds the connected four-spin insertion on this interval without replacing the port covariance by a bulk susceptibility.

## A positive comparison through the isolated port matrix

Take identical slabs in reflected coordinates, and join matched ports by the coupling matrix \(tB\), where \(B=E\Lambda E^{\mathsf T}\) is diagonal in slab coordinates. Here \(E\) includes the ports and \(\Lambda\) is their diagonal matrix of positive full-strength couplings. Write \(A\) for the isolated slab covariance and define
\[
 L=E\Lambda^{1/2},\qquad C=L^{\mathsf T} A L,\qquad H=\|C\|_{\rm op}.
\]
For slab probes \(f,g\) set \(x_f=L^{\mathsf T}Af,\ x_g=L^{\mathsf T}Ag\). Let \(A_t\) and \(Z_t\) be the same-side and cross blocks of the actual joined covariance. On the whole two-slab space write \(D=\left(\begin{smallmatrix}0&B\\ B&0\end{smallmatrix}\right)\) and \(\mathcal A=\operatorname{diag}(A,A)\).

GKS and the zero-field connected four-spin inequality give, entrywise,
\[
 0\le G_t'\le G_tD G_t .
\]
For \(0\le tH<1\), the solution of the equality with the same initial datum is \(\bar G_t=\mathcal A+\sum_{n\ge1}t^n\mathcal A(D\mathcal A)^n\). The series converges there: every repeated interior seam factor reduces to \(C\) on a port, and its entries are nonnegative. Entrywise comparison gives \(G_t\le \bar G_t\). To justify the comparison, on a compact time interval within \(tH<1\) compare the two integral equations using the maximum positive entry of \(G_t-\bar G_t\). The quadratic map \(G\mapsto GDG\) is coordinatewise monotone on nonnegative matrices and is Lipschitz on the compact bounded range of both solutions; Grönwall then makes the maximum positive part zero. This comparison is in entrywise order and does not claim Loewner monotonicity.

In particular the two needed cross blocks of the comparison solution are
\[
 f^{\mathsf T}\bar Z_tg=t x_f^{\mathsf T}(I-t^2C^2)^{-1}x_g,\qquad
 L^{\mathsf T}\bar Z_t f=t C(I-t^2C^2)^{-1}x_f.
\]

## Pay the mixed connected insertion with two crossings

For \(i\) in the upper slab and \(j\) in the lower slab, consider an inserted bond with endpoints \(u\) above and \(v\) below. The random-current switching identity, using pairs \((i,v)\) and \((j,u)\), gives
\[
 0\le -\kappa_4(i,j,u,v)\le2 G_t(i,v)G_t(j,u).
\]
This pairing puts **both** factors across the seam; a same-side pairing would not be small at weak coupling. The identity holds also with coincident indices by cancelling repeated spins, or directly by the repeated-spin cumulant formula. Write \(U_t^{UL}\) for the connected bond insertion summed with the coefficients of \(B\) as in the [precision transport identity](closed-collar-precision-transport.md). For nonnegative probes,
\[
 0\le -f^{\mathsf T} U_t^{UL} g\le
 2\langle L^{\mathsf T} Z_tf,L^{\mathsf T} Z_tg\rangle
 \le \frac{2t^2H^2}{(1-t^2H^2)^2}\,\|x_f\|\,\|x_g\|.
\]
For signed probes the upper bound holds for the absolute value with \(\|x_{|f|}\|\,\|x_{|g|}\|\). The last inequality uses the nonnegative comparison block before taking its Euclidean norm.

Now \(Z_t'=A_tBA_t+Z_tBZ_t+U_t^{UL}\). The first term dominates \(ABA\) entrywise by GKS, and the second is nonnegative entrywise. For nonnegative \(f,g\), integration and the explicit comparison block therefore give the two-sided estimate
\[
 -\frac{2t^3H^2}{3(1-t^2H^2)^2}\|x_f\|\|x_g\|
 \ \le\ f^{\mathsf T}Z_tg-t\langle x_f,x_g\rangle
 \ \le\ \frac{t^3H^2}{1-t^2H^2}\|x_f\|\|x_g\| .
\]
In the reflected test \(g=f\ge0\) with nonzero \(x_f\), the relative error is \(O((tH)^2)\) uniformly for \(tH\le1/2\); \(tH\le1/4\) already gives transmission within 7% of the leading term. The same estimate is useful for unequal windows with a lower bound on their port overlap \(\langle x_f,x_g\rangle/(\|x_f\|\|x_g\|)\). It gives an actual lower bound on transmission before strong coupling, not just a Taylor coefficient.

For the signed difference of the two periodic shears, the exact conjugacy moves the tangential difference onto the upper probe. Hence the connected-insertion bound also applies with \(f\) replaced by either translated difference of \(f\); the Ward factor \(R\) can be included in that differentiated probe. The statement here is about the **untransported** insertion. It neither bounds the inverse images \(K_tG_0 f\) nor extends past \(tH=1\), so it cannot on its own account for the full-strength signed Ward response.
