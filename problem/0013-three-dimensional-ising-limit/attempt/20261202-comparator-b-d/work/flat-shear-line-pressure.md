# Reflection positivity gives a line-pressure test for the shear-score variance

For the [two-slice string score](flat-shear-string-moment.md), disjoint ranges are exponentially small in the absolute mixed second moment. The diagonal can be tested by a single pressure of the original critical state, with a particularly inexpensive sufficient rejection using just the nearest-neighbor energy. No assumption on a transfer-energy gap is needed.

## The actual second moment and the overlap

Write \(I,J\) for the sets of strictly interior vertical bonds in the two scores, \(k=|I\cap J|\), \(u=|I\cup J|\). For an absolute product the tilt replaces \(\beta\) by \(-\beta\) on the symmetric difference and by \(-3\beta\) on the intersection. The comparison with the positive absolute couplings costs at most \(e^{2\beta k}\). In the absolute-coupling graph use one frustrated vertical square per occupied axial column for a pair in the same row, joining the negative vertical bond to the corresponding bond of a spare neighboring row. For two different rows use their distinct outward unoccupied neighbor rows (a transverse periodic width at least four, or interior rows in the free host). In the latter case one can use one square for each interior negative bond, even at the same axial coordinate. These squares are edge-disjoint, so the earlier orbit argument gives
\[
 \mathbb E|W_I W_J|\le C\kappa^{u} e^{2\beta k},\qquad
 \kappa=(1-\tanh^4\beta)/(1+\tanh^4\beta).
\]
In particular different rows and disjoint intervals have \(k=0\) and give an absolutely summable exponential range tail, up to the number of positions. The same estimate works when \(2\beta k\le -\tfrac12 u\log\kappa\).

For the identical term set \(d_j=\sigma_{(j,0,0)}\sigma_{(j,0,1)}\) and
\[
 Z_n(q)=\mathbb E_\beta\exp\!\left(-2q\beta\sum_{j=1}^n d_j\right),
 \qquad Z_0(q)=1 .
\]
For \(n=\ell-1\), the \(\ell\)-hop score satisfies
\[
                  c_{\beta,q}Z_n(q)
        \le \mathbb E_\beta|W_{x,\ell}|^q
        \le C_{\beta,q}Z_n(q).                                   \tag{1}
\]
Indeed its bounded endpoint factor is a nonzero fixed magnitude exactly when one vertical endpoint pair is aligned and the other opposed. After the tilt, none of those four endpoint spins carries a modified edge. Conditional on the other spins, every endpoint configuration has probability uniformly bounded below by finite energy. This also holds for the infinite-volume tilted law, which is only a finite local change. The lower bound in (1) shows that keeping the endpoint factor cannot change the diagonal exponential rate.

## A finite-length certificate for the sign of the pressure

The sequence \(Z_n(q)\) is log-convex in \(n\) on the original zero-field lattice. For the odd center \(n=2r+1\), reflect across the bond plane orthogonal to \(e_1\); put \(r\) factors on one side and \(r+1\) on the other. Reflection-positive Cauchy–Schwarz gives \(Z_{2r+1}^2\le Z_{2r}Z_{2r+2}\). For even \(n=2r\ge2\), reflect across a lattice plane and split the factor at its center into equal square roots in the two tests. The two outer strings have \(r-1\) and \(r\) factors and the reflected squares have lengths \(2r-1,2r+1\). This gives the missing \(Z_{2r}^2\le Z_{2r-1}Z_{2r+1}\). Both use original reflection positivity with bounded real test functions; reflection is along the string, not across its two-slice interface. These local inequalities survive the free critical limit, or can be obtained by positive axial transfer in growing periodic hosts before taking the bulk limit.

Thus \(r_n=Z_{n+1}(q)/Z_n(q)\) increases and is bounded by \(e^{2q\beta}\). Its limit gives the bulk line pressure \(P(q)=\lim_n n^{-1}\log Z_n(q)=\log\lim_n r_n\). In particular:
* A single ratio \(r_n>1\) certifies \(P(q)>0\), and exponential growth of the native string moment in (1).
* If \(P(2)<0\), all individual strings decay exponentially in \(L^2\), and local stencil tails are summable in that norm. If \(P(2)=0\), every diagonal moment is bounded, but this does not give summability with the \(1/\ell\) limiting weights.
* In the cheapest test \(r_0=Z_1(2)=\cosh(4\beta)-\sinh(4\beta)\mathbb E_\beta d_0\). Hence the exact criterion \(\mathbb E_{\beta_c}d_0<\tanh(2\beta_c)\) already forces exponential diagonal growth. Alternatively use any rigorously bounded consecutive pair of partition ratios in the original model. The required energy bound has not been established here.

Positive pressure would disallow a proof that separately sums all the diagonal magnitudes with the limiting \(1/\ell\) coefficients, not by itself rule out signed cancellations in the finite interpolating stencil or an improved local score. Negative pressure would control the range tail at one site, not the variance of the normalized planar sum. Neither outcome supplies the signed mixed Ward response.
