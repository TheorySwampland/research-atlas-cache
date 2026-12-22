# A uniform variance bound for finitely many buffered magnetic tests

The [inverse-variance bound for the exact planar shift](two-wall-shift-inverse-information.md) concerns every observable of the two microscopic walls. A different bound is available for a fixed finite collection of original magnetic products, without controlling the full-wall shift variance. In the original Ising measure, if the reflected test window is sufficiently far away, the antisymmetric products have a uniformly nonsingular Gram matrix even after removing every one-sided function of the walls.

## A reflected conditional covariance estimate

Take two parallel site walls at equal depth about a middle site plane. In a reflection-symmetric nearest-neighbor Ising cylinder at zero field the halves are conditionally independent reflected copies given the middle spins \(\eta\). Let \(F=(F_i)_{i=1}^d\) be real linear magnetic tests on one wall and \(F'\) their exact reflections. Write \(F_i=\sum_x w_i(x)\sigma_x\) and, with \(G\) the original two-point function, set
\[
 \varepsilon=\max_{i,j}\sum_{x,y}|w_i(x)w_j(y)|\,G(x,\theta y),\qquad
 C_0=\mathbb E(FF^{\mathsf T}),\qquad v=\mathbb E[F\mid\eta].
\]
No absolute value is imposed on the actual tests. The absolute coefficients enter only the estimated error. Let \(C_\eta=\operatorname{Cov}(F\mid\eta)\). Then
\[
 \mathbb E\|v\|^2\le d\varepsilon,\qquad
 \mathbb E\left\|\mathbb E[FF^{\mathsf T}\mid\eta]-C_0\right\|_{\mathrm F}^2
 \le 2d^2\varepsilon^2.
 \tag{1}
\]
For the first inequality, conditional independence identifies each squared mean with the reflected two-point response. For the second it identifies the variance of the conditional second moment with \(\operatorname{Cov}(F_i F_j,F'_i F'_j)\). In the expansion in four spins, the covariance of two spin products is nonnegative by GKS and at most the two cross contractions by Lebowitz. After absolute weighting each contraction factors into two quantities bounded by \(\varepsilon\). In particular,
\[
 \mathbb E\|C_\eta-C_0\|_{\mathrm{op}}\le (1+\sqrt2)d\varepsilon .
 \tag{2}
\]
These estimates use the actual original nearest-neighbor plane and the original wall covariance, not a Gaussian law.

## Lower bound after both same-side nulls

For a real antisymmetric \(d\times d\) matrix \(A\), write \(Y_A=F^{\mathsf T} A F'\). Let \(\Pi\) be the orthogonal projection onto the subspace orthogonal to all one-sided functions of either wall. When both walls are complete, this is the same two-null projection as in [the planar magnetic test](two-wall-null-magnetic-test.md). The random variable \(W_A=(F-v)^{\mathsf T}A(F'-v)\) is orthogonal to all such functions: first condition on \(\eta\) and that wall, then use independence and the centered other vector. Moreover \(Y_A-W_A\) is a sum of terms measurable with respect to \(\eta\) and just one wall, so \(\langle W_A,Y_A\rangle=\|W_A\|_2^2\). Consequently
\[
 \|\Pi Y_A\|_2^2\ \ge\ \|W_A\|_2^2
 =\mathbb E\,\|C_\eta^{1/2} A C_\eta^{1/2}\|_{\mathrm F}^2.
 \tag{3}
\]
The auxiliary \(W_A\) need not itself be measurable on the two walls; (3) follows by comparing it to \(Y_A\) minus any sum of one-sided functions in the enlarged space. Equivalently it follows from Cauchy–Schwarz after noting that \(\Pi Y_A\) is the same in either space. If \(C_0\succeq \lambda_* I_d\) and \(\varepsilon\le\lambda_*/[4(1+\sqrt2)d]\), (2) and Markov give \(C_\eta\succeq(\lambda_*/2)I_d\) with probability at least \(1/2\). Thus \(\|\Pi Y_A\|_2^2\ge\lambda_*^2\|A\|_{\mathrm F}^2/8\). This lower bound pays the Gram matrix for all alternating combinations at once.

The hypotheses have a direct numerical or analytic check using only original two points. For example, fix \(d\) nonnegative smooth plane windows of width \(R\), with centers separated tangentially by \(M R\), and normalize each by its actual standard deviation. On a square where the profile is bounded below, the sum of pairs is at least \(cR^4q(c_0R)\) by the coordinate and diagonal correlation comparison (a pair displacement can be reflected successively to the coordinate axis at its Manhattan distance). Every off-diagonal covariance and every reflected weighted sum is at most \(Cq(c_1MR)/q(c_0R)\), when the walls have depth at least \(M R\) and the finite cylinder is taken to full transverse space at fixed \(R,M\). Using the [recorded uniform axis comparison and sliding infrared bound](https://github.com/TheorySwampland/research-atlas-cache/blob/1b4ac4d46ae0a5ee36a56b4b91fa7e7e79571464/problem/0013-three-dimensional-ising-limit/attempt/20261209-axial-chord-error/short-interval.md), this ratio is \(O(M^{-1})\). Choose \(M\) large enough for fixed \(d\) to give \(C_0\succeq I_d/2\) and (2)'s smallness. The finite-cylinder inequalities then use a sufficiently large transverse circumference at each fixed \(R\); no estimate uniform at a prescribed circumference-to-\(R\) ratio is asserted here.

## What variance this buys

For the span of \(\Pi Y_A\), the minimum-norm score matching the exact shift is the Riesz representative of the finitely many original signed pairings. Its squared norm is bounded by \(8/\lambda_*^2\) times the squared Euclidean norm of the pairing vector in a Frobenius-orthonormal basis of antisymmetric \(A\)'s. In the smooth-window example the pairings are uniformly bounded at \(a=R^{-1}\): the difference quotients act on the smooth profile, with uniformly bounded pointwise weights relative to the same pre-normalization coefficient scale, and the same reflected two-point upper bound applies. This gives an exact bounded-variance restricted score, with both one-sided nulls, without using a thinning of the original spins. It is an observable of the two walls, fitted to this finite collection; no claim is made for a growing family, a compact closed collar, or the trace-free local shear response on these probes. The gain is a finite original-model test on which the full-wall noise budget is not needed.
