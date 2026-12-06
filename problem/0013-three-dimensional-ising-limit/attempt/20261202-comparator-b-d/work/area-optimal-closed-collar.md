# Area-optimal closed rewire and its native connected Ward test

The smooth-flow matching gives an exact spherical reference but only a volume-order upper budget on the set of changed bonds. A closed **cubical** reference needs only area-order bonds, with bounded displacement and no seam anywhere in the whole interior. At the geometric \(1/a\) normalization the entire Wick part of its linear two-probe response is \(O(\chi_R/R^2)\). This extends the flat-patch estimate to an actual closed collar, without assuming a stress tensor or choosing a fit to a particular pair of probes.

## Disjoint nested lattice loops

Take \(R\) a positive integer and use macroscopic coordinates \(x/R\). In each plane with \(|x_3|\le R\), for each \(j=1,\ldots,2R+1\), take the unit-step lattice perimeter of
\[
 [-R-j,R+j]\ \times\ [-R-j,-R+j-1].
\]
Move every vertex on this loop by one step clockwise (top edge moving in \(+e_1\)); fix every vertex not on a loop. This is a bijection \(\pi\): in a given plane successive rectangles strictly enclose their predecessors on all four sides and hence have disjoint perimeters. For each \((x_1,x_2,x_3)\in[-R,R]^3\), exactly one top edge contains the vertex, with \(j=x_2+R+1\), and the vertex is strictly between its corners. Thus the permutation translates the entire inner cube by \(e_1\) and fixes the exterior of \([-3R-2,3R+2]^3\). Its inverse translates the inner cube by \(-e_1\), also fixes that exterior, and both permutations have displacement at most one. Source probes can be taken in the buffered inner region or in the buffered exterior of the broad cubical collar.

There are only \(O(R^2)\) nearest-neighbor edges on which \(d(x)=\pi(x)-x\) changes. Here is the count. In each active plane, top vertices away from corners lie in the integer polygon defined by \(-R\le y\le R\), \(|x|<2R+y+1\); bottom vertices away from corners obey \(-3R-1\le y\le -R-1\), \(|x|<-y\). Right-side vertices have \(R+1\le x\le3R+1\), \(-x<y<x-2R-1\), and the left-side polygon is its reflection. The displacement is constant on each polygon and on their complement except at the \(O(R)\) corners. Each polygon has \(O(R)\) edges crossing its boundary on the mesh (count the \(O(1)\)-neighborhood of its fixed number of straight sides). Along \(x_3\), only the two caps contribute, each with \(O(R^2)\) vertices. An edge with equal displacement at both endpoints maps to a nearest-neighbor edge. Hence \(E\triangle\pi E\) has \(O(R^2)\) bonds by cardinality conservation. For the inverse the same count follows from \(|E\triangle\pi^{-1}E|=|E\triangle\pi E|\). All altered bonds have length at most three and lie in the collar with \(O(a)\) enlargement. This reaches the area-order lower bound of the closed-collar rigidity argument for this cubical geometry (use columns in \(e_3\) meeting inner translation and exterior identity).

As in [the spherical construction](closed-collar-rewire-ward.md), let \(P\) be the original infinite-volume free critical law, let \(\rho_\pm\) be the two rewire densities, let \(L_\pm=\log\rho_\pm\), and put
\[
 T_R=\frac{L_+-L_--\mathbb E_P(L_+-L_-)}{2a},\qquad a=1/R.
\]
The signed **density** difference still gives the exact centered source translation on every buffered source product, by change of variables. Its linear **log-density** analogue above is now an area-order sum. The original two-spin covariance bound gives \(\|T_R\|_2^2\le C R^4 B_{CR}\) with \(B_L=\sum_{|x|\le L}G(x)^2\): for each changed edge the covariance bound is a sum of two products of \(G\)'s, whose absolute row sum over bounded-degree altered edges is \(O(B_{CR})\) by Cauchy–Schwarz. The variance bound alone does not give a limiting observable.

## The whole closed-collar Wick contribution

For fixed smooth probes \(f,g\) write \(u_x=\langle\sigma_x X_R(f)\rangle\), \(v_x=\langle\sigma_x X_R(g)\rangle\) with \(X_R(f)=A_R^{-1}\sum_x f(x/R)\sigma_x\), \(A_R^2=R^3\chi_R\). Write the signed coefficients on unordered bonds as \(b_{xy}=\mathbf1_{\pi E}(\{x,y\})-\mathbf1_{\pi^{-1}E}(\{x,y\})\). Both rewired graphs are exactly 6-regular, so \(\sum_y b_{xy}=0\) pointwise, not just after summing around a face. The Wick expression in the covariance with \(T_R\) is exactly
\[
 \frac{\beta_c}{2a}\sum_{\{x,y\}} b_{xy}(u_xv_y+u_yv_x)
 =-\frac{\beta_c}{2a}\sum_{\{x,y\}} b_{xy}(u_x-u_y)(v_x-v_y).
\]
The within-bond Wick pairing was removed by centering. The surviving two contractions admit two probe gradients by the exact degree equality. In particular no edge-of-patch term remains at the corners or caps.

Each gradient on an altered edge of length at most three is at most \(C_{f,g}\chi_{CR}/(R A_R)\), by translating the lattice convolution so the difference falls on the smooth probe and then applying the original two-point row sum. Fixed-factor comparability \(\chi_{CR}\lesssim_C\chi_R\) also follows directly: bound the variance of the sum on a cube of side \(O(CR)\) by covering with \(O_C(1)\) blocks of diameter \(\le R\) and using \(L^2\) triangle inequality, and bound that same variance below by \(c_C R^3\chi_{CR}\) using a big enough cube and the overlap of the cube with each translate of length \(\le CR\). Combining the two gradient factors, \(O(R^2)\) affected bonds and \(a^{-1}=R\) gives \(C_{f,g}\chi_R/R^2\). Everything here is on the original model at its original probe normalization; the algebra does not use Gaussianity.

## A signed test for the remaining path error

For a pair with nonzero limiting exact Ward value \(W(f,g)\) on a branch where \(\chi_R/R^2\to0\), the signed curvature error of [the reciprocal bond paths](closed-collar-rewire-ward.md) tends to zero **if and only if** the fully connected part of \(\mathbb E_P[T_R X_R(f)X_R(g)]\) tends to \(W(f,g)\). The same test fixes zero for same-side pairs on a translation-invariant tangent. Thus even on a closed geometry there is no disconnected magnetic term to calibrate on that branch; an estimate of the signed, microscopic-split even response is necessary. The construction changes the actual graph only on area-order seams but does not replace the endpoints of each seam bond by probes at positive separation. The connected test therefore neither proves B nor constructs a local stress tensor. The next analytic task is to control this connected response (or show its mismatch with the exact density response), not to optimize a scalar Wick normalization.
