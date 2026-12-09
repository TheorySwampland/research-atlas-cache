# Endpoint fluctuations prevent variance cancellation in the flat shear stencil

The [positive diagonal rate](flat-shear-positive-line-pressure.md) also forces growth of the **signed** variance, including after spatial smearing in the original two-slice plane. Conditioning on the rung signs makes each long term a coefficient times a product of two endpoint spins. An independent subset of columns separates those products orthogonally.

## A bound for arbitrary deterministic weights

Write the [exact score](flat-shear-string-moment.md) as
\[
 W_{x,\ell}=B_{x,\ell}(d)\sigma_x\sigma_{x+\ell e_1},
 \qquad d_z=\sigma_z\tau_z .
\]
For a finitely supported array \(a_{x,\ell}\), define \(F=\sum_{x,\ell}a_{x,\ell}W_{x,\ell}\). Work first on a finite host (on a torus use only \(\ell<N/2\), and take the transverse period at least four). The infinite-volume argument is identical by the local Gibbs specification. We claim
\[
 \operatorname{Var}(F)
 \ \ge\ c_\beta\sum_{x,\ell\ge2}|a_{x,\ell}|^2\mathbb E|W_{x,\ell}|^2 .
 \tag{1}
\]
Here and below the variance and second moments use the same host and Gibbs law.

Choose a subset \(J\) of the slice columns with no nearest-neighbor pairs. Condition on all rung signs \(d\) in the support and on both spins outside the selected columns, as well as all spins off the two slices. It suffices to select columns in the finite union of endpoints, conditioning on all remaining spins; one can equivalently condition on every rung sign. At a selected column the remaining spin is \(\sigma_z\), with \(\tau_z=d_z\sigma_z\). Conditional on this information, these spins are independent because different selected columns have no physical bonds between them. Each has conditional variance at least \(v_\beta=\operatorname{sech}^2(10\beta)>0\): each spin in the two-spin column has at most five outside edges, and the internal rung energy is fixed. This bound uses the exact native Gibbs interaction, even after conditioning on an arbitrary outside configuration.

Expand \(F\) in the centered selected spins and their products. The degree-two coefficient for a selected pair \(\{x,y=x+\ell e_1\}\) is exactly \(a_{x,\ell}B_{x,\ell}(d)\). A different string cannot contribute to this pair: at fixed rung signs only its own endpoints remain, and the positive direction lists any unordered pair once. Independence makes these degree-two products orthogonal to each other, to the constants, and to the degree-one terms. Conditional variance is therefore at least \(v_\beta^2\) times the sum of the squared coefficients of pairs both in \(J\).

To average this bound without losing a factor depending on the support, independently mark columns with probability \(1/2\) and select each marked column having no marked nearest neighbor. For any two nonadjacent columns, both are selected with probability at least \(2^{-10}\): mark both and leave the union of their at most eight neighbors unmarked. The choice is independent of the spins. Average the conditional variance bound and use \(|B_{x,\ell}(d)|^2=|W_{x,\ell}|^2\). This proves (1) with \(c_\beta=2^{-10}v_\beta^2\), uniformly in the support and all coefficient signs.

The same bound on ranges \(\ell>L\), with \(\ell\ge2\), survives adding any sum of two-slice local counterterms whose supports have column diameter at most \(L\). After conditioning, no individual such term can contribute to the orthogonal coefficient for a pair at larger separation, regardless of its coefficients or higher-degree terms.

## Consequence for the native finite stencil

For \(a_{x,\ell}=w_x c_{m,\ell}\), translation invariance of the original infinite-volume law gives
\[
 \operatorname{Var}(F_m)\ge c_{\beta_c}\|w\|_{\ell^2}^2
 \sum_{\ell=2}^{m}c_{m,\ell}^2\mathbb E_{\beta_c}|W_{0,\ell}|^2 .
\]
The missing \(\ell=1\) term is bounded and does not affect the positive exponential rate \(4\log\cosh(P(2)/4)\). In particular, the signed variance per squared norm of the weights grows exponentially with stencil order. This rules out using cancellation between ranges, between base points, or with counterterms of fixed lattice range to obtain a uniform quadratic bound in that norm. The bound scales with the squared norm of the chosen weights; it does not by itself show divergence for every continuum averaging convention. It applies to two adjacent slices and does not exclude different local scores, sums across more slices, or Ward limits defined through mixed matrix elements without this quadratic estimate. The original buffered magnetic response and its folding into a closed surface remain unproved.
