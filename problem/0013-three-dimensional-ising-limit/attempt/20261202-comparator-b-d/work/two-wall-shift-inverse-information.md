# Inverse variance accumulates along an exact planar shift

In the original stationary Ising cylinder, project a signed translation seam onto two complete slice configurations at distance \(L\). The resulting score has the exact buffered planar Ward response. Its reciprocal variance is superadditive in \(L\), with no pointwise comparison of Ising transfer probabilities. The same calculation gives a way to combine actual approximate slab scores: after the one-sided marginal subtraction, their mean-square errors add with *squared* weights.

## The exact two-wall score at any thickness

Use the reversible Perron kernel \(P\) and stationary slice law \(\pi\) in the [native planar calculation](flat-shear-transfer-current.md). The tangential lattice translation \(U\) preserves \(\pi\) and commutes with \(P\). Write \(D_a=(U-U^{-1})/(2a)\) for the choice of orientation in the [two-wall test](two-wall-null-magnetic-test.md). For \(L\ge1\), define the real score
\[
 Z_L(x,y)=\frac{(P^L D_a)(x,y)}{P^L(x,y)},\qquad
 I_L=\sum_{x,y}\pi(x)P^L(x,y)|Z_L(x,y)|^2 .
\]
Here \(P^L D_a\) denotes its matrix in ordinary transition entries, not its kernel relative to \(\pi\). All denominator entries are strictly positive in the finite transverse cylinder. The row mean of \(Z_L\) is zero since \(D_a1=0\), and the column mean is zero since \(\pi D_a=0\). Equivalently this is the antisymmetric score of the signed difference between the two physical shifts. No one-sided score needs to be subtracted from \(Z_L\).

Take a decomposition \(L=\ell_1+\cdots+\ell_k\), and denote the consecutive slice states at its cuts by \(X_0,\ldots,X_k\). Starting from \(\pi\), their joint law uses the original kernels \(P^{\ell_i}\). Put \(B_i=Z_{\ell_i}(X_{i-1},X_i)\). These random variables are martingale differences in the filtration of the successive slice states. In particular, their variances are \(I_{\ell_i}\), with no covariance between distinct blocks. Inserting the score at the \(i\)-th block and summing out the intermediate states gives the matrix
\[
 P^{\ell_1+\cdots+\ell_i}D_aP^{\ell_{i+1}+\cdots+\ell_k}
 =P^L D_a .
\]
Thus \(\mathbb E[B_i\mid X_0,X_k]=Z_L\) for **every** \(i\). This does not require a probabilistic identity between the translated microscopic bonds at different cuts. It is an identity after projecting each signed insertion onto the same two walls.

For real \(w_i\) of sum one, orthogonal projection and the martingale difference identity give
\[
 I_L=
 \sum_i w_i^2 I_{\ell_i}
 -\mathbb E\!\left[\operatorname{Var}\!\left(
                  \sum_i w_i B_i\,\middle|\,X_0,X_k
                \right)\right].
 \tag{1}
\]
Minimizing the first term yields
\[
 \frac{1}{I_L}\ \ge\ \sum_i\frac{1}{I_{\ell_i}} .
 \tag{2}
\]
If some \(I_{\ell_i}=0\), then \(I_L=0\) directly by projection. The equal-block case gives \(I_{k\ell}\le I_\ell/k\). On a fixed transverse cylinder this also implies monotonicity in \(L\). For the lattice difference without the factor \(1/a\), the same inequality holds with \(\overline I_L=a^2 I_L\). At a macroscopic separation \(L\asymp a^{-1}\), an estimate \(\overline I_\ell=O(a/\ell)\) at just one smaller slab scale \(\ell\le L/2\) would already suffice for bounded \(I_L\). This follows by using \(\lfloor L/\ell\rfloor\) full blocks and discarding the remaining contribution in (2).

## Combining approximate scores without absolute summation

In the same original cylinder, let \(S_i\) be an observable on the entire physical block from \(X_{i-1}\) through \(X_i\) (both ends allowed), with \(\mathbb E[S_i\mid X_{i-1}]=0\). An arbitrary candidate can be made to satisfy this by subtracting its left marginal; the exact benchmark already does. The errors \(S_i-B_i\) are martingale differences in the filtration that now reveals the full spin configuration of each successive block. Hence their projection on the two walls satisfies
\[
 \left\|\mathbb E\!\left[\sum_iw_i S_i
                  \,\middle|\,X_0,X_k\right]-Z_L\right\|_2^2
 \le\sum_i w_i^2
             \,\mathbb E[(S_i-B_i)^2] .
 \tag{3}
\]
This remains true if the left side is further projected onto the two-null subspace: \(Z_L\) already lies there. For identical block errors, the upper bound is \(\mathbb E[(S_1-B_1)^2]/k\) with equal weights. In particular a block replacement can be assessed in original mean square before combining it with the other replacements. No signs are discarded in the final cross-wall pairing. For all observables in the union of the two buffered exteriors, the score pairings depend only on the conditional expectation of the observable on the walls, by the Markov property. Therefore (3) controls every such test of bounded original \(L^2\) norm, not only the particular derivative probe in the benchmark.

Neither (2) nor (3) asserts the needed smaller-slab estimate. Applying (2) to a single microscopic rewire with an area-exponential cost only gives a factor \(1/L\); it cannot on its own overcome that cost. The useful open quantity is the *two-wall* variance at a thicker slab, after integrating out its interiors, or the block error in (3) for a native approximate score. These estimates are for complete periodic transverse slices. They do not allow promoting the projected wall score to a bounded-range tensor density in a compact collar.
