# The split magnetic sector vanishes in the folded second-order term

For the [folded inverse-pair remainder](closed-collar-folded-curvature.md), the entire second-order term in which the two local spins attach to different cumulant blocks is \(O(w\chi_R/R^3)\) in Ward units. This holds for every fixed product of smooth buffered magnetic probes, on the original nearest-neighbor model, for any collar width \(w=o(R)\) and fixed bond range in both directions. At the [minimum spherical width](closed-collar-displacement.md) this is \(O(R^{-1/2})\) from the infrared bound. The improvement comes from controlling the **integral** without bounding any correlation on the interpolating graph.

## Return the integral to the original law

Use the notation of the folded formula with \(a=1/R\), and set \(J=(Q-Q^-)/a\). This is a finite sum of magnetic products with one differentiated interior test, by the product difference formula. The shifted tests and their first discrete derivatives are uniformly smooth and compact; a fixed positive buffer keeps each translated source on its original side. After division by \(2a\) the second-order contribution is exactly
\[
 \frac14\int_0^1\kappa_{t,+}(J,A_+,A_+)\,dt
  =\frac14\big[F_J'(1)-F_J'(0)\big]
  =-\frac14\big[\operatorname{Cov}_0(J\circ\pi,A_-)
                         +\operatorname{Cov}_0(J,A_+)\big].
\]
The last sign comes from reversal of the inverse interpolation, \(\mu_{t,+}=\pi_*\mu_{1-t,-}\). Both covariances on the right are on the actual original lattice. This identity does not use any estimate on the interpolating Gibbs states.

## Two probe derivatives from degree balance

For either sign write \(A_\pm=\beta_c\sum_{\{x,y\}}b_{xy}^{\pm}\sigma_x\sigma_y+\mathrm{const}\). Each \(b^\pm\) is a symmetric signed edge difference with \(\sum_y b_{xy}^\pm=0\): it is the difference of two graphs of equal degree at every vertex. At fixed \(R\) these differences are local, so the same statement holds in all sufficiently large finite free hosts.

Expand the covariance with a product of \(k\) probes by the moment-cumulant formula. In the sector with distinct blocks for \(\sigma_x\) and \(\sigma_y\), a term has the form \(U_x V_y C\), where \(U\) and \(V\) are cumulants of one local spin with disjoint nonempty sets of probes, and \(C\) is a product of external-only cumulants. The companion term \(U_y V_x C\) is present with the same coefficient. Using the degree equality gives
\[
 \sum_{\{x,y\}} b^\pm_{xy}(U_xV_y+U_yV_x)
 =-\sum_{\{x,y\}} b^\pm_{xy}(U_x-U_y)(V_x-V_y).
\]
For \(X_R(f)=(R^3\chi_R)^{-1/2}\sum_z f(z/R)\sigma_z\), the [original-model moment-pairing bound](native-ward-multipole.md) gives bounded \(C\) and a bound \(C_k\chi_R/(R^3\chi_R)^{1/2}\) for \(U,V\). On an edge of bounded length, each difference gains \(R^{-1}\): translate the local spin back to the first endpoint by translation invariance, then telescope the resulting translations of its external tests. The moment-pairing estimate applies to each term with a differenced test; a difference of a previously differentiated test still gains \(R^{-1}\) by its uniform second-derivative bound. There are \(O(R^2w)\) altered edges. Hence the split contribution to each endpoint covariance is bounded by
\[
 C_k R^2w\left(\frac{\chi_R}{R\sqrt{R^3\chi_R}}\right)^2
  = C_k\frac{w\chi_R}{R^3}.
\]
The original infrared bound yields \(\chi_R\le CR^2\), so this is \(o(1)\) at submacroscopic width. No smallness assumption on \(\chi_R/R^2\) is needed. With two sources the sector just paid is the **entire Wick part** of the integrated second-order term. With more sources it includes non-Wick blocks in which just one local spin appears alongside several external spins.

What remains in the second-order term is exactly the signed original-law sum of endpoint covariances in which **both** local spins are in one connected block (with two sources, an actual four-point cumulant). The third-order integral remains separate. The degree argument controls the piece where derivatives can be moved independently onto the two source groups; it does not split a connected block at a microscopic distance.
