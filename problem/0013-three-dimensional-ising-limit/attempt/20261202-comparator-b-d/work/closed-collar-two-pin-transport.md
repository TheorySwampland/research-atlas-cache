# Two pinned spins remove one sector of the middle precision transport

The previous port budget uses \(G_t|r_f|\). On the actual [monotone deletion paths](closed-collar-monotone-precision-path.md), one can avoid absolute inverse images in the entire conditional-mean sector of the connected insertion by fixing the two spins on each inserted bond. In Ward units the antisymmetric two-pin mode of the transported field is \(O(\chi_R/R^2)\) along the whole path. The symmetric two-pin term is explicit in the original covariance images and in one intermediate bond correlation. The remaining conditional covariance difference is the genuinely unmeasured sector.

## Exact conditional decomposition on an inserted edge

At one path time write \(X=\sum_i F_i\sigma_i,\ Y=\sum_i H_i\sigma_i\) for arbitrary signed spin tests. Fix an edge \(e=\{x,y\}\) and put
\[
 q=\langle\sigma_x\sigma_y\rangle,\quad
 A_\pm=\langle X(\sigma_x\pm\sigma_y)\rangle,\quad
 B_\pm=\langle Y(\sigma_x\pm\sigma_y)\rangle .
\]
Define \(C_\pm(X,Y)=\operatorname{Cov}(X,Y\mid\sigma_x=1,\sigma_y=\pm1)\). Spin-flip symmetry gives probability \((1\pm q)/2\) for the product sector and
\[
 \mathbb E[X\mid\sigma_x=1,\ \sigma_y=\pm1]=\frac{A_\pm}{1\pm q}.
\]
For example \(\mathbb E[X\mathbf 1_{\{\sigma_x=1,\sigma_y=\pm1\}}]=A_\pm/4\) by expanding the indicator; the even terms vanish. The other sign of \(\sigma_x\) changes both means by a minus sign and leaves the covariance invariant. Expanding the two product sectors and subtracting the two crossed pairings now yields the **single bond** connected bilinear form
\[
 \kappa(X,Y,\sigma_x,\sigma_y)
 =\frac{1-q^2}{2}(C_+(X,Y)-C_-(X,Y))
  -\frac{q}{1+q}A_+B_+-\frac{q}{1-q}A_-B_- .
\]
The within-bond pairing is already canceled in the product covariance before subtracting the crossed pairings. The formula works also if a coefficient of \(X\) or \(Y\) is at \(x\) or \(y\).

## Apply it to the actual transported probes

Use \(F=K_tv,\ H=K_tw\) with the fixed original images \(v=G_0f,\ w=G_0g\). Then \(A_\pm=v_x\pm v_y,\ B_\pm=w_x\pm w_y\) **exactly at every path time**. Thus no part of either conditional mean requires a bound on \(|K_tG_0 f|\). Finite energy gives \(1-q\ge c>0\) uniformly for these paths: conditional on all spins other than \(\sigma_y\), each value of \(\sigma_y\) has probability at least a fixed positive number since its total coupling is bounded. Also \(q\ge0\) by ferromagnetism.

All changed edges have bounded length. Original covariance gradients give \(|v_x-v_y|, |w_x-w_y|\le C\chi_R/(R A_R)\). Summing the antisymmetric term over \(O(R^2)\) edges with the actual bounded bond increments, integrating either branch, and multiplying by \(R\), therefore costs \(O(\chi_R/R^2)\); it does not require cancellation between the branches. For the remaining symmetric term all probe dependence is the original product \((v_x+v_y)(w_x+w_y)\), multiplied by the scalar \(-q_e(t)/(1+q_e(t))\). Together with the existing endpoint and bare-term bounds, this leaves only that explicit scalar sum and the signed difference of the \(C_+-C_-\) sums as potential carriers of the connected mixed Ward response.

For any linear statistic of the two pinned spins, adding it to either argument leaves \(C_\pm\) unchanged. The unmeasured piece is precisely the conditional covariance of the transported probe after projecting off its two-pin conditional mean, a projection that is linear in the two spins at zero field. Entrywise correlation comparisons on the deletion branches do not give a signed bound for this piece. In particular a bound for \(\langle X\sigma_x\rangle,\langle X\sigma_y\rangle\) alone cannot control it; the next test must estimate the conditioned fluctuations rather than improve the transport of the mean.
