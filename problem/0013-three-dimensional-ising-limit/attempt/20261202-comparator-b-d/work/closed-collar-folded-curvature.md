# Inverse rewiring cancels the common second-order term

The [closed-collar linear score](closed-collar-rewire-ward.md) leaves a difference of two curvature integrals. If the two rewires are inverse permutations, their straight ferromagnetic interpolation paths are the same path in reversed order, after a change of coordinates. Folding them together eliminates the unshifted second-order contribution with an explicit kernel. The remaining second-order term contains a one-step translation difference of the magnetic probe.

Work in a finite free host containing the support of the permutation \(\pi\). Write \(\mu_0\) for the original law, \(A_\pm=\log(d\mu_\pm/d\mu_0)\) for the two endpoint log densities, and
\[
 d\mu_{t,\pm}=Z_\pm(t)^{-1}e^{tA_\pm}\,d\mu_0,\qquad 0\le t\le1,
\]
where \(\mu_+=\pi_*\mu_0\) and \(\mu_-=(\pi^{-1})_*\mu_0\). This is interpolation of the coupling arrays, not mixing endpoint measures. Since \((\pi^{-1})_*\) takes the two endpoints of the plus path into \(\mu_-\) and \(\mu_0\), respectively, it takes \(\mu_{1-t,+}\) into \(\mu_{t,-}\) exactly, with no pressure factor left in the normalized expectation.

For the original separated probe \(Q\), put \(Q^- = Q\circ\pi^{-1}\) on configurations, and \(F_J(t)=\langle J\rangle_{\mu_{t,+}}\). On the support of the magnetic tests, \(Q^-\) is the same \(Q\) with only the interior sources shifted by one lattice step. Set \(H=F_{Q+Q^-}\) and \(K=F_{Q-Q^-}\). The exact endpoint numerator and the native linear numerator are, respectively,
\[
 D=H(1)-H(0),\qquad S=F_Q'(0)+F_{Q^-}'(1).
\]
For the first identity use \(F_{Q^-}(1)=F_Q(0)\); the plus sign in the second identity comes from differentiating the reversed minus path. Integrating by parts twice gives the exact signed remainder
\[
 \boxed{\quad
 D-S
  =-\frac12\int_0^1 t(1-t)\,
       \kappa_{t,+}(Q+Q^-,A_+,A_+,A_+)\,dt
     +\frac12\int_0^1
       \kappa_{t,+}(Q-Q^-,A_+,A_+)\,dt .
 \quad}
\]
Indeed \(S=\tfrac12(H'(0)+H'(1))+\tfrac12(K'(0)-K'(1))\), and the trapezoidal error for \(H'\) is \(-\tfrac12\int t(1-t)H'''dt\). The cumulants are all on the same actual ferromagnetic path and all constants in \(A_+\) drop out. Divide by \(2a\) in Ward units. This replaces *two signed second-order integrals with unshifted \(Q\)* by *one third-order integral plus one second-order integral on a differentiated probe*. It does not bound the third-order integral.

A precise useful specialization is a full flat cut with a transverse Fourier source of lattice phase \(\theta=ak\) on the shifted side and a conjugate one on the fixed side. Up to the choice of translation sign, \(Q^-=e^{\mathrm i\theta}Q\) pointwise. The second-order term thus has the exact scalar prefactor \(1-e^{\mathrm i\theta}=O(a)\), uniformly for a fixed physical momentum. For compact supported smoothly smeared products, \((Q-Q^-)/a\) is instead the same product with the interior source replaced by its discrete directional derivative (or the ordinary product-difference expansion if several inner sources are present). In this form a sufficient compact estimate is an \(o(a)\) weighted third-order cumulant integral for \(Q+Q^-\), and an \(o(1)\) second-order cumulant integral for the differentiated probe. The derivative gain is exact, but the large support of \(A_+\) precludes reading either estimate from the gain alone.

If only the endpoint second derivatives are available, on the Fourier plane the second integral is exactly \((1-e^{\mathrm i\theta})(F_Q'(1)-F_Q'(0))/2\) before division by \(2a\). Thus any proof of \(F_Q'(1)-F_Q'(0)=o(1)\) would pay that term directly, leaving the single weighted third derivative as the critical test. This folded formula does not replace the fixed compact mixed probes or establish stress normalization.
