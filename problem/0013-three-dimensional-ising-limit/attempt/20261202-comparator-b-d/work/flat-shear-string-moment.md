# Long strings of the improved shear score are exponentially small in native moments

The [range-improved current](flat-shear-range-improvement.md) has a genuine classical two-slice score for each hopping range. Its local density has an infinite-range limit with exponentially decaying approximation in \(L^{1+\epsilon}\) under the **original** Ising measure. This follows from the free-energy price of a straight row of frustrated plaquettes rather than an operator norm bound. It allows long ranges to be dropped even in normalized magnetic matrix elements with polynomially growing bounded probes. It does not bound the signed short-range response.

## The score changes the sign of the interior vertical bonds

For endpoints \(x,y=x+\ell e_1\), a convention for the normalized skew hop is
\[
 Q_{x,\ell}=\tfrac12 i(Y_xZ_y-Z_xY_y)\prod_{x<z<y}X_z .
\]
An overall sign can be chosen to match the slice translation orientation. The intermediate product is over the straight row. With vertical bond signs \(d_z=\sigma_z\tau_z\), the two-slice transfer ratio in the earlier construction is explicitly
\[
 W_{x,\ell}(\sigma,\tau)
   = \tfrac12\sinh(2\beta)\,\sigma_x\sigma_y(d_y-d_x)
             \exp\!\left(-2\beta\sum_{x<z<y} d_z\right).        \tag{1}
\]
Indeed the determinant of a one-site \(K\) is \(2\sinh(2\beta)\). Its square-root sandwich multiplies both \(Z\) and \(iY\) by the square root of this determinant, whereas the \(X\) sandwich is \(KX\). Each of the two endpoint terms is supported on one aligned and one opposed vertical pair, so the endpoint baseline denominator is one. Each intermediate ratio is \((KX)_{\sigma_z,\tau_z}/K_{\sigma_z,\tau_z}=e^{-2\beta d_z}\). The endpoint matrices also show explicit oddness under exchanging slices.

Drop the endpoint indicators in \(|W|^q\), \(q\ge1\), while retaining their bounded prefactor. Then its original expectation is at most \(C_\beta^q Z^-/Z_\beta\), where \(Z^-\) has couplings \(-(2q-1)\beta\) on the \(\ell-1\) interior vertical bonds and retains \(\beta\) elsewhere. Let \(Z^+\) replace these negative couplings with their absolute values. The logarithmic derivative of a partition function with respect to one bond is at most one, hence \(Z^+/Z_\beta\le e^{2(q-1)\beta(\ell-1)}\).

## An edge-disjoint plaquette bound for the sign-flipped partition function

For each interior site \(z\), use the vertical square from \(z\) to \(z+e_2\) between the same two slices. They are edge-disjoint as \(z\) moves along \(e_1\); each contains exactly one sign-flipped vertical bond. The graph must contain this one neighboring row, as in the original periodic slice or an interior row of a free-volume exhaustion. In the high-temperature expansion, divide \(Z^-\) by \(Z^+\). The ratio is the average parity sign of the selected negative bonds in an even subgraph with positive edge weights \(\tanh |J_e|\). The cosh prefactors agree.

Partition the even subgraphs into orbits under toggles of these plaquettes. Each orbit is a product of two-point choices, because the toggles act on disjoint edge sets; its positive weight factors across those choices. Each toggle reverses the parity sign. The ratio of the two positive weights for one toggle is in \([\tanh^4\beta,\tanh^{-4}\beta]\); all absolute couplings are at least \(\beta\). As a result the signed sum on each orbit is at most \(\kappa^{\ell-1}\) times its unsigned sum in absolute value, with
\[
                       \kappa=\frac{1-\tanh^4\beta}{1+\tanh^4\beta}<1.
\]
Summing over the orbits proves \(Z^-/Z^+\le\kappa^{\ell-1}\), uniformly in all remaining finite-volume dimensions. Choose \(q>1\) with \(2(q-1)\beta\le-\tfrac12\log\kappa\). Then
\[
                    \|W_{x,\ell}\|_{L^q(\mu_\beta)}\le C e^{-c\ell}.
                                                                    \tag{2}
\]
It holds unchanged in thermodynamic limits with these local marginals, in particular at \(\beta_c\). This is a small gain above \(L^1\); the argument does not assert \(q=2\).

## A local score limit and a tail estimate before Ward normalization

On the infinite lattice let \(w_x^{(m)}=\sum_{\ell=1}^m c_{m,\ell}W_{x,\ell}\), with the coefficients of the earlier dispersion polynomial. Since \(|c_{m,\ell}|\le1/\ell\), (2) gives a tail \(C e^{-cL}\) in \(L^q\) upon truncating at range \(L\), uniformly in \(m\). Moreover \(w_x^{(m)}\to w_x^\infty=\sum_{\ell\ge1}(-1)^{\ell+1}W_{x,\ell}/\ell\) in \(L^q\), with error \(O(1/m)\): the binomial ratio is \(\prod_{j=0}^{\ell-1}(m-j)/(m+j+1)\), and its difference from one is at most \(\ell^2/m\) by telescoping the product. The exponential tail makes this bound summable after division by \(\ell\). In a finite slice the uniform tail statement applies to ranges below the half-period without identifying the two ends of an interval.

For a planar sum over \(O(a^{-2})\) sites divided by \(a\), testing against an observable with \(\|O_a\|_{q/(q-1)}\le C a^{-b}\) costs at most \(C a^{-3-b}e^{-cL}\) for dropping all ranges above \(L\). Thus a sufficiently large logarithmic range pays this tail in true magnetic responses, not only as a formal operator on the row-wave basis. In particular any fixed product of standard finite-volume magnetic smears with polynomial normalizations satisfies the premise even by its deterministic bound. The \(O(1/m)\) per-site convergence cannot be used to replace the finite stencil by its limiting density after the same Ward rescaling. The signed wrapping contribution, a variance/tightness estimate for the local field, and the passage to folded closed surfaces remain separate estimates.
