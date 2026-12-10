# A nonlinear endpoint bound for bounded-total cap asymmetry

Pairing the exact asymmetric endpoint measures around a reflected reference retains the single odd window gradient at every order, provided the sum of the asymmetric coupling strengths is bounded. This controls the actual endpoint comparison for finitely many fixed-strength plaquettes, or a bounded-strength total spread over a growing mask. It also shows that this regime cannot carry a nonzero macroscopic Ward target.

## Endpoint comparison on one reflected law

Work on the [compensated cap reference](closed-collar-compensated-cap-fold.md), with an even window \(F\) in the folded \(U\) spins and an odd window \(G\) in the folded \(V\) spins. Permit either the original law or any compensated profile for which the even convolution remains \(O(\chi_R/A_R)\), for example the weak-path criterion in that note. Write \(Y=FG\). In each term below the \(U\) and \(V\) insertion sites are on the two-layer cap, viewed in the representative half.

Let \(Q=\sum_{a,b} c_{ab} U_a V_b\) be a finite signed sum of odd cap insertions and \(L=\sum_{a,b}|c_{ab}|\). Each diagonal contrast is of this form with two terms. If the induced two physical diagonal profiles are nonnegative, the law tilted by \(\exp(Q)\) is an actual ferromagnetic asymmetric deformation, and \(\exp(-Q)\) is its reflected mate. The calculation only uses the reference law and also holds without that restriction. The two normalizing factors are identical and equal to \(Z_Q=\mathbb E[\cosh Q]\ge1\). Their signed endpoint difference is exactly
\[
 \mathbb E_{+Q}[Y]-\mathbb E_{-Q}[Y]
 = \frac{2\mathbb E[Y\sinh Q]}{Z_Q}.
\]

For an odd integer \(m\), condition on the folded label set \(A\) in a term of \(YQ^m\). In the \(U\) graph the conditional correlation with \(F\) has one external spin and \(m\) local spins. In the zero-field FK coloring, its conditional expectation at a fixed external site is nonnegative before multiplying by the window coefficient. It can be nonzero only if the cluster of the external site contains at least one local insertion: otherwise that cluster has odd total multiplicity. The correlation is therefore bounded by the sum of the \(m\) conditional pair functions between that site and the local sites. The same argument holds in the \(V\) graph, and repeated sites are allowed. Take absolute window coefficients on representatives, and apply conditional independence to multiply the two bounds. Each pair function summed against the absolute even coefficients is nonnegative and increasing in \(A\); for the odd coefficients it is nonnegative and decreasing. The label FKG bound on the expectation of their product is the product of their separate expectations.

Let \(B\) and \(D\) be the maximum absolute-weight even and odd pair convolutions at insertion sites in the reference. This proves \(|\mathbb E[YQ^m]|\le m^2 L^m BD\) for all odd \(m\). Here \(B\lesssim\chi_R/A_R\) by the stipulated even bound, and \(D\lesssim\chi_R/(R A_R)\) by domination of the odd kernel by the original and the Lipschitz odd extension. In particular the higher-order bound does not need a sign rule for mixed higher cumulants.

Using \(|Q|\le L\), the exact endpoint difference is at most \(2BD(L\cosh L+L^2\sinh L)\). The error from replacing it by \(2\mathbb E[YQ]\) is \(O(BD L^3 e^{2L})\): subtract the linear term in the odd series and use \(0\le Z_Q-1\le\cosh L-1\). The same argument for a general pair of windows uses its two mixed parity components; the same-parity components cancel identically.

## Ward consequence and scale of use

At geometric Ward normalization this bounds the endpoint difference by \(C_L\chi_R/R^3\) for bounded \(L\), and the normalized nonlinear correction by \(C L^3 e^{2L}\chi_R/R^3\). Thus an asymmetric cap deviation of bounded total mass cannot by itself create a fixed positive Ward response. On a fixed-strength ribbon \(L\) grows with its length and this estimate no longer controls the endpoint difference, even if the compensated reference still satisfies its even bound. Extending the comparison to that case requires estimates that use the signed interaction between many local asymmetries, not a bound on each term of their exponential expansion.
