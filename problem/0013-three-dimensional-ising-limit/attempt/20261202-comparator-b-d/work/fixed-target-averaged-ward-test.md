# A magnetic Ward test with small two-wall subtraction and a fixed target

The [two-wall null test](two-wall-null-magnetic-test.md) removes the two single-wall marginals exactly, but its Poisson inverse can amplify slow modes. On the original critical Ising cylinder, a normal average of magnetically prepared inputs makes the required subtraction small **without a transfer gap**. The separation of the actual two-point target can be held fixed while taking this average.

Let \(A_j\) be the stationary slice process viewed every \(N\) lattice steps, with reversible kernel \(T=P^N\) and marginal \(\pi\). Take \(f\) to be the conditional wall prediction of a fixed smooth buffered magnetic probe and \(g=Df\) the same prediction for its tangential difference quotient. Here \(D=(U-U^{-1})/(2a)\) commutes with \(T\), as in the original endpoint shift. Set \(f_j=T^j f,\ g_j=T^j g\). Both are predictions of the same actual probes moved \(jN\) steps further away from their designated wall. For \(L\ge0\) measure
\[
 Y_L(A,B)=\frac{1}{L+1}\sum_{j=0}^L
  \big[f_j(A)g_{L-j}(B)-g_j(A)f_{L-j}(B)\big],\qquad (A,B)=(A_0,A_1).
\]
The sum is antisymmetric, although its terms at individual \(j\) need not be. Every term is the wall prediction of a pair of genuine buffered magnetic sources. There is no fitted wall observable in the test.

## The endpoint response is unchanged under the averaging

The shift on the \(B\) wall has score \(Z_{\rm end}\) and is already in the subspace of zero means at each wall. By commutation and self-adjointness, each term separately has endpoint response
\[
 \langle f_j,TDg_{L-j}\rangle_\pi
   -\langle g_j,TDf_{L-j}\rangle_\pi
       =-2\langle g,T^{L+1}g\rangle_\pi .
\]
Consequently both \(Y_L\) and its two-wall interaction projection have this same response. It is exactly the original reflected correlation of the derivative probes at total wall separation \((L+1)N\), with the two original positive buffers added. For a fixed target wall separation on the lattice, take a divisor \(L+1\) of that separation and \(N\) the quotient. In the continuum one can keep the target wall separation fixed up to integer rounding, taking the mesh to zero at each fixed \(L\). This keeps a nonzero Ward target on the same nonzero Yukawa covariance as the earlier test; it is not an \(L\)-dependent far-tail target.

## The two-wall subtraction has a uniform bound

The left conditional mean telescopes:
\[
 z_L=\mathbb E[Y_L\mid A]
 =\frac{f\,T^{L+1}g-g\,T^{L+1}f}{L+1}.
\]
Indeed the other terms pair with the opposite sign under \(j\mapsto L+1-j\). The numerator is the left conditional mean of the long wedge \(J=f(A_0)g(A_{L+1})-g(A_0)f(A_{L+1})\). For any \(h\) on a wall,
\[
  2(L+1)\langle h,z_L\rangle_\pi
      =\mathbb E[(h(A_0)-h(A_{L+1}))J].
\]
Since \(I-T^{L+1}\le (L+1)(I-T)\) on the positive reversible transfer space, Cauchy–Schwarz gives
\[
   2|\langle h,z_L\rangle_\pi|^2
       \le \frac{\|J\|_2^2}{L+1}\langle h,(I-T)h\rangle_\pi .
\]
Taking the energy dual norm proves
\[
 \boxed{\quad
   \|Y_L-\Pi_{\rm int}Y_L\|_2^2
       =2\langle z_L,(I-T)^{-1}z_L\rangle_\pi
       \le \frac{\|J\|_2^2}{L+1}.
 \quad}
\]
The long wedge norm is bounded by fourth moments of \(f,g\), and hence by fourth moments of the actual magnetic probes by conditional Jensen. No assumption about the spin-two scaling dimension, or even any gap in the even transfer sector, enters.

## Consequence for the native shear test

For a reflection-odd native sheet score \(S\), let \(z_S=\mathbb E[S\mid A]\). Using the unprojected, finitely averaged magnetic measurement instead of its interaction projection makes an error at most
\[
  \left|\mathbb E[S Y_L]-\langle\Pi_{\rm int}\mathbb E[S\mid A,B],Y_L\rangle\right|
  \le
     \|J\|_2\sqrt{\frac{2\langle z_S,(I-T)^{-1}z_S\rangle_\pi}{L+1}} .
\]
In particular, when comparing normalized scores with controlled one-wall subtraction, the Ward test can be made arbitrarily close to an interaction test while keeping the original Ward value. This is a test construction, not a bound on that normalized shear score. At fixed total physical separation the previous single-sheet bound for the removed variance is proportional to the area divided by \(N\); plugging \(N\asymp R/(L+1)\) into that bound cancels the gain \(1/(L+1)\) in the error squared. Thus that crude area estimate cannot close the signed Ward comparison, and a new estimate must use either the actual mixed covariance or stronger control of the native single-wall term at the chosen normalization. The construction applies first to the flat diagnostic, not to the full compact closed-surface law.
