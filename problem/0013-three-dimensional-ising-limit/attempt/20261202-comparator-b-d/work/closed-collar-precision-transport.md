# Carry the two-point Ward response using only the connected insertion along the path

For an area-order closed collar, the full endpoint response can be expressed as a path integral of an actual connected four-spin insertion, with a bare term of size \(O(\chi_R/R^2)\) in Ward units. This is an all-order cancellation of the Wick insertions, not a small-curvature expansion. The price is that the magnetic tests in the integral depend on the actual interpolating covariance.

## An exact transport of the two magnetic tests

Work first in a finite free host. Let \(G_t=\langle\sigma\sigma^{\mathsf T}\rangle_t\), \(K_t=G_t^{-1}\), and \(J_t=J_0+tB\), with symmetric matrices of zero diagonal and action \(\frac12\sigma^{\mathsf T}J_t\sigma\). Take \(B\) from either branch of the [closed cubical rewire](area-optimal-closed-collar.md). The normalization below uses the same original test vectors \(f,g\) at both endpoints. Define the matrix
\[
 U_t(i,j)=\sum_{\{x,y\}} B_{xy}\,
               \kappa_t(\sigma_i,\sigma_j,\sigma_x,\sigma_y).
\]
Differentiating the Gibbs expectation gives \(G_t'=G_t B G_t+U_t\); the centered within-bond product has canceled. Consequently,
\[
 K_t'=-B-K_t U_t K_t.
\]
There is no problem of invertibility along the finite path. In fact \(G_t\ge c_\beta I\) uniformly in the host and in \(t\). Color the union of the two endpoint bond graphs with at most thirteen colors (its maximum degree is twelve). For any linear statistic choose a color carrying at least a thirteenth of its squared coefficients. Conditional on the complement of that color the spins are independent, with variances bounded below because the total incident coupling is bounded. Total variance gives the claim. This bound is in the original spin units, not the rescaled continuum units.

Set \(v=G_0 f\) and \(w=G_1 g\), using opposite endpoints for the two vectors. Then \(v^{\mathsf T}(K_1-K_0)w=f^{\mathsf T}(G_0-G_1)g\) exactly. Integrating the precision equation therefore gives
\[
 \boxed{\quad f^{\mathsf T}(G_1-G_0)g
     = v^{\mathsf T}B w+\int_0^1
                 (K_t v)^{\mathsf T}U_t(K_t w)\,dt .\quad}
\]
In a direct expansion of \(G_1-G_0\), each differentiation generates new disconnected magnetic contractions on the interpolating measure. They have all been absorbed here into the two transported tests \(K_t v,K_t w\). In particular, the connected insertions along the path retain their original signed bond coefficients.

## Size of the bare term on the original normalized probes

Let \(f,g\) be fixed smooth buffered test profiles sampled with the original \(A_R=\sqrt{R^3\chi_R}\) normalization. The vector \(v\) is an original convolution. The vector \(w\) is the original convolution against a rigidly shifted buffered test, evaluated at permuted vertices. On every changed edge, the gradient of each vector is bounded by \(C\chi_R/(R A_R)\) in the free exhaustion limit. For \(w\) this follows because both the rewire and its inverse have bounded bond range: the two endpoints of an original bond have bounded-distance preimages, and the preimages of a rewired bond are original neighbors. The support assumption keeps the pulled-back magnetic profile uniformly smooth even across the collar. These assertions use only endpoint covariances, not covariance regularity on the intermediate model.

The signed array \(B\) has row sums zero by degree preservation. Thus \(v^{\mathsf T}Bw=-\sum_{\{x,y\}}B_{xy}(v_x-v_y)(w_x-w_y)\). There are \(O(R^2)\) changed edges in the cubical construction, so the bare term divided by \(a=1/R\) is \(O(\chi_R/R^2)\). For a fixed-range spherical collar of width \(w_{\rm col}\), the same calculation instead gives \(O(w_{\rm col}\chi_R/R^2)\); the area-order construction is important here. These conclusions pass to free exhaustion at each \(R\) for the **value** of the integrated connected form: the identity evaluates it by finite sums of endpoint measures, without needing a separate infinite-volume inverse along the path.

On any original subsequence with \(\chi_R/R^2\to0\), the signed difference of the plus and minus connected path integrals divided by \(2a\) therefore has exactly the buffered two-point Ward limit. That limit is nonzero for a nonzero original Ward test. This controls the combined, path-transported connected contribution, but not the candidate local stress: for that one must compare the integral to the original-time connected insertion with untransported tests, or construct a local representative of the transport. The uniform bound on \(K_t\) alone does not supply such a comparison or locality. The formula concerns the two-point Ward test, not higher magnetic insertions.
