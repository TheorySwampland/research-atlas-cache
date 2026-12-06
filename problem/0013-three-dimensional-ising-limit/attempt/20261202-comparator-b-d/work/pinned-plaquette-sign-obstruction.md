# The pinned plaquette covariance has no general ferromagnetic sign

The remaining [strictly buffered signed term](four-buffered-pinned-covariance.md), \(\operatorname{Cov}(S,k_{\rm pin})\), can have either sign at every \(\beta>0\) on induced nearest-neighbor cubic subgraphs with free boundary. It can have either sign **even at exact diagonal balance** on weighted reflection-factorizing ferromagnetic graphs. Thus the full-box geometry or cancellation among plaquettes must enter a sign proof.

## Two induced cubic examples

Use \(A=(0,0,0),B=(1,0,0),C=(0,1,0),D=(1,1,0)\), the base square, reflection interchanging coordinates one and two, and \(S=\sigma_B\sigma_C-\sigma_A\sigma_D\). Add a path lying in the \(B\)-half except for its endpoints on the square, its reflected copy, and a leaf \(Z\) at an internal vertex \(Y\) of the path (with the reflected leaf as well). Take all induced edges with coupling \(\beta\). In the notation of the four-window test, \(k_{\rm pin}\) here is the covariance of \(\sigma_Y,\sigma_Z\) conditional on the fixed plane and \(\sigma_B\).

With \(t=\tanh\beta\), decimating a chain of length \(\ell\) gives \(\operatorname{arctanh}(t^\ell)\), by the two-state high-temperature expansion. Given the endpoint spins \(\sigma_U,\sigma_V\), the effective field at \(Y\) is \(J_U\sigma_U+J_V\sigma_V\) with both \(J\)'s strictly positive. Because \(Z\) is a leaf, its conditional mean given \(Y\) is \(t\sigma_Y\). The conditional covariance is therefore \(t\,\operatorname{sech}^2(J_U\sigma_U+J_V\sigma_V)\), strictly decreasing as a function of the endpoint product.

**Positive.** Add the path
\[
 A,\ (0,-1,0),\ (0,-1,1),\ (1,-1,1),\ Y=(2,-1,1),\
 (2,0,1),\ (2,1,1),\ (2,1,0),\ D
\]
and the leaf \(Z=(2,-2,1)\). The square and this path and its mirror have no other induced edge except the leaf edges. Here the conditional covariance is strictly decreasing in \(d=\sigma_A\sigma_D\). For \(d=-1\), \(S\ge0\); for \(d=+1\), \(S\le0\). Both strict alternatives have positive probability at finite \(\beta\). Since the conditional covariance only depends on \(d\), its covariance with \(S\) is strictly positive.

**Negative.** Add the path
\[
 A,\ (0,-1,0),\ (0,-1,1),\ Y=(1,-1,1),\ (1,0,1),\ B
\]
and leaf \(Z=(1,-2,1)\). Again there are no unintended induced edges. The pinned covariance strictly decreases in \(\sigma_A\sigma_B\). Decimating the paths strengthens \(AB\) and \(AC\) to \(J=\beta+\operatorname{arctanh}(t^5)\), with the other two edge couplings unchanged. Put \(r=\tanh J>t\). Then for the collapsed square
\[
 \begin{split}
 G_{AB}=G_{AC}&=\frac{r(1+t^2)}{1+r^2t^2},\qquad
 G_{BD}=\frac{t(1+r^2)}{1+r^2t^2},\\
 \mathbb E S&=\frac{(r-t)^2}{1+r^2t^2},\\
 \operatorname{Cov}(S,\sigma_A\sigma_B)
 &=G_{AC}-G_{BD}-(\mathbb E S)G_{AB}\\
 &=\frac{(r-t)(1-r^2)(1+rt^3)}{(1+r^2t^2)^2}>0 .
 \end{split}
\]
The first lines follow by enumerating even edge sets and two-source paths on the square. A strictly decreasing affine function of the binary \(\sigma_A\sigma_B\) therefore has strictly negative covariance with \(S\), proving the negative case.

## Exact balance is possible in both weighted examples

These modifications preserve conditional half-graph factorization but are not claimed to have equal couplings or to be induced cubic graphs.

In the **positive** example, the two bypasses decimate to an in-plane \(AD\) coupling \(2\operatorname{arctanh}(t^8)\). Add a source-free two-edge connection \(B\!-\!E\!-\!C\) through an auxiliary **fixed** plane spin. Choose its two equal ferromagnetic couplings \(J_E\) so that \(\operatorname{arctanh}(\tanh^2 J_E)=2\operatorname{arctanh}(t^8)\). The decimated square then has equal diagonal couplings and uniform original edge couplings, so symmetry gives \(\mathbb E S=0\). The added plane spin does not change the pinned source covariance once \(A,D\) are given. Its sign remains positive by the same binary argument.

In the **negative** example, add an in-plane \(AD\) coupling \(u\). Given \(d=\sigma_A\sigma_D\), the spins \(B,C\) are conditionally independent in the decimated square, with product expectation \(m_\pm^2\), \(m_\pm=\tanh(J\pm\beta)\), for \(d=\pm1\). The odds for \(d=+1\) relative to \(d=-1\) are
\[
 e^{2u}\frac{\cosh^2(J+\beta)}{\cosh^2(J-\beta)}.
\]
Balance requires those odds to equal \((1+m_-^2)/(1-m_+^2)\). Thus the unique balancing coupling is
\[
 u_*=\tfrac12\log\cosh[2(J-\beta)]>0.
\]
At balance the covariance with \(\sigma_A\sigma_B\) reduces to \(\mathbb E[(\sigma_A-\sigma_D)\sigma_B]=2\mathbb P(d=-1)\tanh(J-\beta)>0\). The pinned susceptibility therefore still has strictly negative covariance with the original \(S\).

In particular, in a balanced box the mixed term is exactly \(2p(\mathbb E[k_{\rm pin}\mid B=C,A\ne D]-\mathbb E[k_{\rm pin}\mid B\ne C,A=D])\), where \(p\) is the common probability of those two events. This is the native motif comparison a sign proof would have to exploit. Reflection, ferromagnetism, and the two equally weighted diagonal marginals do not order the pinned remote covariances. The examples do not determine the sign in growing homogeneous boxes with fixed macroscopic source buffers or after geometric flux summation.
