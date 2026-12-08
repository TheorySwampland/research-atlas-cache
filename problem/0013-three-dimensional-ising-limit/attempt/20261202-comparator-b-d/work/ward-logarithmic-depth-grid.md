# Buffered transfer tests on a logarithmic lattice grid

The [native flat current](flat-shear-transfer-current.md) and the endpoint rewire can be compared on a finite exact grid of physical cut depths. A fixed finite-mode closure can miss the nonlinear separator contact; that does not require checking an unstructured continuum of depths. The estimate below controls the error of interpolation uniformly for **the actual, untruncated transfer matrix**.

Let \(a\) be the spacing, \(N=O(a^{-1})\) the transverse size, \(H_a=-a^{-1}\log(T/\lambda_{\max})\ge0\), and \(D_a\) the difference between the native and endpoint insertions in the normalized transfer space, at a proposed fixed geometric normalization. Suppose \(\|D_a\|\|u_a\|\|v_a\|\le C a^{-P}\) for two fixed original source states. The operator bound in the flat current calculation gives \(\|D_a\|=O(a^{-3})\) for bounded calibration; polynomial losses of the unbuffered source norms can be absorbed into \(P\). For \(s,t\in[\delta,M]\), with \(0<\delta<M\) fixed, put
\[
 F_a(s,t)=\langle u_a,e^{-sH_a}D_a e^{-tH_a}v_a\rangle.
\]
At \(s,t\in a\mathbb Z\) this is the difference of the two physical buffered responses, with source states fixed. There are \(O(\log(1/a))\) lattice depths \(s_j\) in this interval and constants \(C',c>0\) such that for \(m\) depths, \(m\ge2\) and \(am^2(\log m)^2\ll1\),
\[
 \sup_{[\delta,M]^2}|F_a|
 \le C'(1+\log m)^2\max_{i,j}|F_a(s_i,s_j)|
     + C'(1+\log m)^2 a^{-P}e^{-cm}.
 \tag{1}
\]
In particular \(m=C_0\log(1/a)\) pays any prescribed power in the interpolation remainder by increasing \(C_0\). Grid tests uniformly \(o((\log\log(1/a))^{-2})\) would suffice for the flat depth band. This does not require low-energy mass bins or a rate of convergence of the source state.

## Proof

Fix a Bernstein ellipse of parameter \(\rho>1\) for \([\delta,M]\) so small that its real part is at least \(\delta/2\). By the spectral theorem \(F_a\) is analytic in each variable on the product ellipse, bounded by \(Ca^{-P}\) there. The usual Chebyshev expansion follows by replacing the rescaled interval coordinate by \((z+z^{-1})/2\) and using Cauchy's coefficient estimate in each complex variable. Thus its tensor truncation \(Q\) of degrees at most \(m-1\) has sup error \(Ca^{-P}\rho^{-m}\) on the real rectangle, by summing the two geometric tails.

Let \(x_j\) be the \(m\) Chebyshev nodes, and round each to the closest lattice depth inside \([\delta,M]\). Then \(|s_j-x_j|\le a\), and nodes stay distinct since their minimum separation is at least \(c_{\delta,M}/m^2\). One-variable interpolation at the original nodes has Lebesgue constant \(\Lambda_m\le C(1+\log m)\). For any polynomial \(q\) of degree at most \(m-1\), the Markov bound on this interval gives
\[
 \|q\|_\infty
 \le \Lambda_m\max_j|q(s_j)|
      + C_{\delta,M}\Lambda_m am^2\|q\|_\infty .
\]
Absorb the last term. Apply the resulting norming inequality separately in each variable to \(Q\); its continuum norm is bounded by \(4\Lambda_m^2\) times the maximum on the rounded product grid. Replacing \(Q\) by \(F_a\) on both sides gives (1).

The two independent depth shifts matter: checking only \(s=t\) does not see the antisymmetric part of a defect kernel in the two depths. A calibrated native candidate must pass the grid with one coefficient for all pairs, not fitted coefficients per depth. This reduction controls interpolation only; it neither supplies the signed checks on the grid nor treats the return faces of a compact collar.
