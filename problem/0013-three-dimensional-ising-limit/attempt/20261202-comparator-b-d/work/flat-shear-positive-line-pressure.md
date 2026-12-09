# Positive critical line pressure and the diagonal rate of the actual shear stencil

The [line-pressure test](flat-shear-line-pressure.md) is strictly positive at the original critical point. Moreover, the binomial weights in the [finite shear stencil](flat-shear-range-improvement.md) do not eliminate its exponentially growing diagonal contribution.

## Critical energy certificate

Use the even periodic tori and the Fourier conventions of [Qiu, Proposition 6.1](https://arxiv.org/html/2611.31872v1#S6.SS1). Write \(g_L=G_L(e_1)\), \(q_L=L^{-3}\widehat G_L(0)\), \(\lambda(k)=2\sum_i(1-\cos k_i)\), \(r=e^{2\beta_c}\), and \(c_0=2(r^2+1)/(r^2-1)\). For nonzero modes,
\[
 \widehat G_L(k)\le (c_0-2g_L)/\lambda(k).
\]
The multiplier \(1-\lambda/12=(1+\frac13\sum_i\cos k_i)/2\) is nonnegative. After multiplication and normalized summation over nonzero modes,
\[
 \frac{1+g_L}{2}-q_L \le
  (c_0-2g_L)L^{-3}\sum_{k\ne0}\left(\lambda(k)^{-1}-1/12\right).
\]
The left side uses Fourier inversion and cubic symmetry. [Qiu's order criterion](https://arxiv.org/html/2611.31872v1#S2.SS3) bounds each subsequential limit of \(q_L\) by \(m_+(\beta_c)^2=0\), using [critical magnetization continuity](https://doi.org/10.1007/s00220-014-2093-y). Plus/minus equality at the critical point follows by the monotone coupling with identical one-site marginals; thus the torus local limit is the original infinite-volume state. The spectral sum tends to \(A=\mathsf W/6-1/12\), with \(\mathsf W\) the Watson integral in Qiu's Section 6.

By Qiu's [critical interval](https://arxiv.org/html/2611.31872v1#S1.SS3), \(r>77/50\). The Watson enclosure \(\mathsf W/6<253/1000\) and \(c_0<16858/3429\) give
\[
 g_c\le \frac{2Ac_0-1}{1+4A}<\frac{1718611}{4317111},
 \qquad \tanh(2\beta_c)>\frac{3429}{8429}.
\]
The rational upper bound increases in both parameters. Inserting the lower bound \(\sinh(4\beta_c)>[(77/50)^2-(50/77)^2]/2\) yields
\[
 Z_1(2)=1+\sinh(4\beta_c)(\tanh(2\beta_c)-g_c)>126/125.
\]
The line-pressure lemma now gives \(P=P(2)\ge\log(126/125)>0\) and \(\mathbb E|W_{x,\ell}|^2\ge c(126/125)^{\ell-1}\). In particular the ordinary partial sums with limiting coefficients \((-1)^{\ell+1}/\ell\) cannot converge in \(L^2\), because their consecutive differences do not tend to zero there.

## How much the finite stencil must cancel

Consider the diagonal contribution at one fixed base point,
\[
 D_m=\sum_{\ell=1}^m c_{m,\ell}^2\mathbb E|W_{x,\ell}|^2,\qquad
 |c_{m,\ell}|=\frac{1}{\ell}\frac{\binom{2m}{m-\ell}}{\binom{2m}{m}} .
\]
For \(s=\ell/m\), Stirling bounds, uniform to the endpoints with \(0\log0=0\), give
\[
 \log |c_{m,\ell}|=-m I(s)+O(\log(m+1)),\qquad
 I(s)=(1-s)\log(1-s)+(1+s)\log(1+s).
\]
The two-sided endpoint bound for the line pressure gives \(\log\mathbb E|W_{x,\ell}|^2=P\ell+o(\ell)\). The error is \(o(m)\) uniformly over \(1\le\ell\le m\), by separately bounding finitely many short lengths. Taking the maximum and bounding the sum by \(m\) times its maximum therefore gives the rate exactly:
\[
 \lim_{m\to\infty}\frac{\log D_m}{m}
  =\max_{0\le s\le1}[Ps-2I(s)]
  =4\log\cosh(P/4)>0.
\]
The maximizer is \(s=\tanh(P/4)\). This concerns the original-state diagonal of the finite stencil, not a limit obtained by replacing the weights by \(1/\ell\).

Let \(C_m\) be the signed sum of the ordered off-diagonal second moments with their actual coefficients at that base point. The score is odd under slice exchange and has mean zero. Hence a uniformly bounded one-site variance would force \(C_m/D_m=-1+O(D_m^{-1})\). The same calculation does not bound the variance of the spatially smeared sum, and divergence of \(D_m\) does not establish divergence of either signed variance. The next test is the signed overlap, or a replacement local score, rather than an absolute sum over ranges. The wrapping and closed-collar mixed Ward tests are still open.
