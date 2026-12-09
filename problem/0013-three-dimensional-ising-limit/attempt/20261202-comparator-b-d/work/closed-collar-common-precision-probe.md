# Common original covariance probes in the signed precision test

For the closed cubical rewire, the precision test can use **the same two covariance images from the original law** on the plus and minus paths. For a mixed pair, its exact error relative to the magnetic Ward numerator is a difference of quadratic endpoint costs. The inverse pairing and the area-order count of turn sites reduce this error to \(O(\chi_R/R^{3/2})\) in Ward units, improving the separate cost bound \(O(\chi_R/R)\).

## The quadratic remainder from a common choice of images

Use the two inverse permutations \(P,P^{-1}\) on site coordinates and write \(K_\pm=P^{\pm1}K_0 P^{\mp1}\) for the endpoint precisions. Let \(v=G_0 f,\ w=G_0g\), where \(f\) is on the translated side and \(g\) on the fixed side. Set \(d_\pm(z)=(P^{\pm1}-I)z\). In the finite free host, expanding the conjugations gives
\[
 v^{\mathsf T}(K_+-K_-)w
 =-f^{\mathsf T}(G_+-G_-)g
  + d_-(v)^{\mathsf T}K_0\,d_-(w)
  - d_+(v)^{\mathsf T}K_0\,d_+(w).
\]
Indeed \(g\) is supported entirely on fixed sites, so the linear term pairing it with \(d_-(v)-d_+(v)\) is zero. The other linear term is \(-f^{\mathsf T}(G_+-G_-)g\), since \(P^{\pm1}g=g\). Thus the common-image endpoint test differs from the original magnetic test only by a *signed quadratic* remainder.

## Size of the signed quadratic cost

Take free exhaustion at fixed \(R\). On the support of the permutation, each original covariance image and its first two finite differences are bounded by \(C\chi_R/A_R\), \(C\chi_R/(R A_R)\) and \(C\chi_R/(R^2 A_R)\), respectively, where \(A_R=\sqrt{R^3\chi_R}\). Move the differences onto the smooth sampled source, and apply the original two-point row sum. The permutation moves by at most a single step, within \(O(R^3)\) sites, so \(\|d_\pm(z)\|_2\le C\sqrt{\chi_R}/R\) for either image. Except at the loop turns, the forward and backward displacements at a site are opposite. There are \(O(R^2)\) turns: four per rectangle, \(O(R)\) rectangles per layer and \(O(R)\) layers. Thus \(d_-(z)+d_+(z)\) is a second difference off the turns and a sum of two first differences at the turns. Its norm is at most
\[
 C\left(R^{3/2}\frac{\chi_R}{R^2 A_R}
         +R\frac{\chi_R}{R A_R}\right)
 \le C\frac{\sqrt{\chi_R}}{R^{3/2}}.
\]
Rewrite the signed cost as the two terms with one factor \(d_-(z)+d_+(z)\):
\[
 [d_-(v)+d_+(v)]^{\mathsf T}K_0\,d_-(w)
   -d_+(v)^{\mathsf T}K_0[d_-(w)+d_+(w)].
\]
The uniform raw-unit bound on \(K_0\) from the [coloring argument](closed-collar-precision-transport.md) gives \(O(\chi_R/R^{5/2})\) before division by \(2a\). No infinite-volume precision operator is needed: at fixed \(R\) the displaced vectors are finitely supported, converge in free exhaustion, and the bounds hold for the finite-host forms in the limit superior.

On an actual subsequence with \(\chi_R=o(R^{3/2})\), the signed quadratic error vanishes in Ward units. The two [connected precision integrals](closed-collar-precision-transport.md) can then both be tested on \(K_{t,\pm}G_0 f,\ K_{t,\pm}G_0g\), with the same original covariance images and with no endpoint redefinition of the probes. Indeed the bare contribution is \(O(\chi_R/R^2)\) by the earlier degree estimate. For more general \(\chi_R\) the stated error still improves the unsigned estimate, but does not reach \(o(1)\) in Ward units. Replacing the remaining path-dependent factors \(K_{t,\pm}G_0\) by the identity in the signed insertion is a separate problem not controlled here.
