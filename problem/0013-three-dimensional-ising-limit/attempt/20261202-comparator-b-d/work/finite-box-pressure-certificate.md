# A free-box certificate for the bulk magnetization

**Status:** Rigorous finite-to-infinite comparison at the matched positive field. No matching-scale critical sequence is certified yet. This argument sidesteps the [uniform-cooling obstruction](thermal-product-obstruction.md): it fixes \(\beta_c\) and follows the field from large \(h\), rather than following temperature from below.

Write \(P(h)=p(h)-p(0)\), and \(P_L(h)=p_L^{\rm f}(h)-p_L^{\rm f}(0)\) for the free side-\(L\) pressure increment, both per site. Tile a large **free** cube by side-\(L\) free cubes, then interpolate their crossing bonds. On each intermediate graph GKS and GHS imply that the field shift of a pair expectation at a crossing bond is between zero and \(m_x(h)m_y(h)\): the truncated pair covariance decreases with the field. GKS in the nonnegative couplings gives the pointwise bound \(m_x(h)\le m_c(h)\) by enlarging this free graph into the infinite homogeneous system. The density of crossing bonds is at most \(3/L\); integrating and taking the free-cube thermodynamic limit proves
\[
 0\le P(h)-P_L(h)\le (3\beta_c/L)m_c(h)^2.
\]
The free outer boundary is used for pointwise domination. This avoids relying on a comparable finite-torus magnetization at positive field.

Let \(y(h)=P(h)/h^2\), \(y_L(h)=P_L(h)/h^2\), and \(a=12\beta_c/L\). Concavity of \(m_c\) gives \(m_c(h)\le2P(h)/h\). In the finite box \(m_L(0)=0\) and \(m_L(h)/h\) is nonincreasing by GHS, hence \(y_L(h)=\int_0^1 u\,m_L(hu)/(hu)\,du\) is nonincreasing. For fixed \(h_0>0\), let \(b=y_L(h_0)\); then for every \(h\ge h_0\),
\[
 y(h)-a y(h)^2\le b.
\]
If \(4ab<1\), there is a forbidden open interval between the two roots. The continuous function \(y(h)\) tends to zero at infinity by boundedness of the spin, so it remains in the smaller component down to \(h_0\). In particular,
\[
 b\le y(h_0)\le \frac{2b}{1+\sqrt{1-4ab}}\le2b,\qquad
 h_0 b\le m_c(h_0)\le\frac{4h_0 b}{1+\sqrt{1-4ab}} .
\]
The strict discriminant is needed; at equality the open forbidden interval disappears. One only needs a certified upper bound on \(b\) to apply the upper bound, and \(P_L(h_0)\le h_0 m_L(h_0)\) permits a single finite-box magnetization upper bound instead of a partition-function ratio.

## Matching the field and diagnosing the necessary box size

At \(h_R=\lambda/\sqrt{R^3\chi_R}\), set \(Q_R=P_L(h_R)/(h_R^2\chi_R)\). If \(48\beta_c Q_R\chi_R/L<1\), then \(m_c(h_R)/\sqrt{\chi_R/R^3}\le4\lambda Q_R\). Thus bounded \(Q_R\) on infinitely many scales of the [selected nonsummable OS sequence](nonsummable-tangent.md) supplies the remaining input for [B](bulk-response-certificate.md). Conversely a bounded bulk response bounds \(Q_R\) for every free \(L\) by \(P_L\le P\le h_R m_c(h_R)\). Choosing \(L=\lceil A\chi_R\rceil\) with one sufficiently large fixed \(A\) makes the strict test pass. This equivalence uses the original single field, not a proof of the upper bound on it.

There is also a field-by-field scale diagnostic without a guessed prefactor. For any \(h>0\) let \(L_*(h)\) be the first dyadic side passing \(48\beta_c y_L(h)<L\). Every \(L>48\beta_c y(h)\) passes because \(y_L\le y\), and any passing \(L\) satisfies \(L>48\beta_c y_L(h)\ge24\beta_c y(h)\) by the small-root bound. Consequently
\[
 24\beta_c y(h)<L_*(h)\le\max(1,96\beta_c y(h)).
\]
The stopping size measures \(m_c(h)/h\) up to constants, not just lattice correlation length. This gives a finite bound under any certified pressure computation, but the relevant box volume can be of order \(\chi_R^3\), and one size on its own does not certify an infinite subsequence. The crude small-field estimate \(P_L(h_R)\le h_R^2\chi_L/2\) still pays the growth from \(R\) to \(L\) and is not the required nonlinear finite-volume estimate.

## A lower bound that can rule out the test on a candidate sequence

Aizenman–Barsky–Fernández [Theorem 1(iii), equation (1.4)](https://webspace.science.uu.nl/~ferna107/papers/_87_ABF_JSP.pdf#page=4) gives the exact critical nearest-neighbor bound \(m_c(h)\ge c h^{1/3}\) at small positive \(h\). Consequently
\[
 \frac{m_c(h_R)}{\sqrt{\chi_R/R^3}}
 \ge c\lambda^{1/3}\left(\frac{R^{3/2}}{\chi_R}\right)^{2/3},
 \qquad
 \frac{L_*(h_R)}{\chi_R}
 \ge c'\lambda^{-2/3}\left(\frac{R^{3/2}}{\chi_R}\right)^{2/3}.
\]
The second bound uses \(P(h_R)\ge h_R m_c(h_R)/2\). In particular a sequence with \(\chi_R=o(R^{3/2})\) cannot certify B by this bulk-field test, and no fixed multiple of \(\chi_R\) passes the pressure test on that sequence. Either conclusion holds even if the sequence admits a nonsummable OS tangent. The check uses the original zero- and positive-field lattice laws, not a counterexample to non-Gaussianity.

A logarithmic exponent of \(3/2\) cannot replace this necessary amplitude bound. Even adding bubble divergence to an exponent-level argument does not recover the amplitude at the level of positive rotationally invariant covariances. For example, in three dimensions consider the positive Yukawa mixture
\[
 G(r)=\frac{1}{r}\int_0^1 e^{-tr}\frac{dt}{\sqrt{t\log(e/t)}}.
\]
For \(r\to\infty\), \(G(r)\asymp r^{-3/2}/\sqrt{\log r}\): after \(s=tr\), the interval \(1/2\le s\le1\) gives the lower bound, and splitting the upper bound at \(s=\sqrt r\) gives the same order (the second piece is exponentially small). Its mass in a radius-\(R\) ball is \(\asymp R^{3/2}/\sqrt{\log R}\), by integrating \(r^2G(r)\), while the large-distance bubble diverges as \(\int^infty dr/(r\log r)\). This is a covariance example only. It shows that the known slope and the bubble condition do not by themselves select a sequence eligible for the bulk-field or free-box tests.
