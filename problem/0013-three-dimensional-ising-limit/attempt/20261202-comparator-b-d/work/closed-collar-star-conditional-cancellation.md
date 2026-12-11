# Paired cap contacts after one-site elimination

The [absolute mass obstruction](closed-collar-absolute-mass-obstruction.md) rules out pointwise matching of the two window masses. There is a different local cancellation that works in the physical Gibbs law before sampling native FK bonds: after eliminating the shared cap site, its two opposite contacts contribute a signed covariance with an explicit local field. The rest of the cap may already have nonzero contrast.

## Exact local contrast

Work in a finite reflected free host with the physical two-layer law behind the [signed cluster representation](closed-collar-signed-cluster-link.md). Fix a cap site \(v\) with consecutive in-row sites \(x_-,v,x_+\), and use the orientation
\[
    a V_v d,\qquad d=U_{x_-}-U_{x_+}.
\]
Compare the endpoint with that term to the one with its sign reversed, leaving all other cap terms unchanged. One may also use this as an algebraic interpolation when only the complete endpoint arrays are known to be ferromagnetic; the one-site identity needs positive Boltzmann weights, not correlation inequalities. When the pair is contained in a uniform cap, all the other asymmetric terms coupling \(U_v\) to \(V\) sites are part of the unchanged law.

Condition on every physical folded spin off \(v\). Write the unchanged exponent for the local state \(U_v=u=\pm1\) as \(b_U+H_Uu\), and for \(V_v=s=\pm1\) as \(b_V+Bs\), removing a common additive term. This includes any on-site label bias in \(b_U,b_V\). The branch partition weights are
\[
   Z_U=2e^{b_U}\cosh H_U,\qquad
   Z_{V,\pm}=2e^{b_V}\cosh(B\pm ad).
\]
In the usual oriented cap, \(B\) contains only the unchanged native \(V\) field when both oriented contacts of \(V_v\) are in the removed term. Define an exterior law \(\lambda\) by using the averaged local weight \(Z_* = Z_U + 2e^{b_V}\cosh B\cosh(ad)\) under the same exterior Boltzmann factor. Set
\[
  w=\frac{2e^{b_V}\cosh B\cosh(ad)}{Z_*},
  \qquad L=w\,\tanh B\,\tanh(ad).
\]
The two exterior laws have densities \((1\pm L)/(1\pm \mathbb E_\lambda L)\) with respect to \(\lambda\). In particular for every buffered test \(Y\), which depends only on spins off \(v\),
\[
 \langle Y\rangle_+-\langle Y\rangle_-
     =\frac{2\,\operatorname{Cov}_\lambda(Y,L)}
                  {1-(\mathbb E_\lambda L)^2}.
\]
This follows by multiplying the two normalized fractions by their opposite denominators and subtracting. Here \(|L|\le\tanh(2|a|)<1\), so the denominator costs only a bounded factor independent of the host and of the other stars. The law \(\lambda\) is obtained by averaging the **unnormalized local weights**, not by averaging the two normalized endpoint expectations.

## Which cancellation survives

When \(B=0\) on an exterior configuration, changing the sign of the local contrast does not change its marginal weight at all, irrespective of the size of either magnetic mass. The same holds for \(d=0\). Thus the local odd branch must export a signed field before the port contrast can affect a buffered mixed probe. Merely finding two large but unmatched \(U\) cluster masses is not sufficient for this effect. Conversely for \(B\ne0\) and \(d\ne0\), the local ratio is genuinely tilted. For example, choose opposite \(U\) signs at \(x_\pm\) and a single aligned \(V\) neighbor of \(v\) in the undeformed layer, with all other native \(V\) neighbors absent. Then \(|d|=2\), \(|B|=2\beta_c\), and a fixed nonzero \(a\) gives \(|L|\) bounded below on that bounded local configuration by finite coupling bounds. Such local configurations have uniformly positive probability by physical finite energy. There is no general pointwise tangential gain in the exterior likelihood.

The identity can be telescoped over the V-centered terms of a flat cap, using a different \(\lambda_v\) for each flip and the same \(Y\) if both probes are buffered off the cap. In Ward units the remaining test is
\[
 R\sum_v \frac{2\,\operatorname{Cov}_{\lambda_v}(Y,L_v)}
                  {1-(\mathbb E_{\lambda_v}L_v)^2},
\]
with the orientation of the flips fixed throughout. The local step has retained the signed \(V\)-field factor and the \(U\) difference, and avoided any absolute comparison of native cluster masses. It does not yet give the smallness of the aggregate residual after matching the prescribed Ward response. The next estimate must control the covariance of the buffered odd probe with the native field factor *while retaining* the sign of the neighboring \(U\) difference. The weights \(w_v\) and the laws \(\lambda_v\) vary with the configuration and the step, so summation by parts on the bare window weights does not pay that estimate.
