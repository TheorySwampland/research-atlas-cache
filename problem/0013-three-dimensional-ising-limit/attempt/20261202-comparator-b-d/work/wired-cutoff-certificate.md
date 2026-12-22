# A one-cutoff wired certificate for B

**Status:** Exact finite-size inequality under the original infinite-volume source law. It needs no critical exponent and no bulk-field asymptotic. It identifies a specific matching-scale wired estimate sufficient for B; that estimate is open. The [upstream Lee–Yang argument](https://github.com/TheorySwampland/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/lee-yang-route.md) supplies the product representation, homogeneous-field comparison, and finite-wired-box GHS bound.

Let $w\ge0$ have finite support, $W=\sum w_x$, $A=\max w_x$, $V=\operatorname{Var}(\sum w_x\sigma_x)$, and $Y=V^{-1/2}\sum w_x\sigma_x$. Put $K=3-\mathbb E Y^4>0$ and $F(t)=\log\mathbb E e^{tY}$. The expectation and Binder deficit are for the original free, infinite-volume critical state, not for a wired magnetization. Let $b(L)$ denote the central zero-field magnetization in a wired/plus box of radius $L$ at the same coupling, and $\chi_L$ the partial infinite free susceptibility.

The exact product has positive zero parameters $\alpha_i$ with $\sum 2\alpha_i^{-2}=1$ and $\sum 12\alpha_i^{-4}=K$. For real $t>0$:
\[
 \frac{F'(t)}{t}=\sum_i\frac{2\alpha_i^{-2}}{1+t^2\alpha_i^{-2}}
 \ge \frac{1}{1+Kt^2/6}
\]
by Jensen applied to the probability weights $2\alpha_i^{-2}$ and the convex function $x\mapsto(1+t^2x)^{-1}$. This lower bound lets the chosen real tilt increase as the putative Gaussian error decreases; it involves no uniform convergence at a diverging complex argument.

On the other hand, monotonicity raises the exact finite-support tilt to a homogeneous field $tA/\sqrt V$. Then plus-boundary domination in a box centered at the measured site and GHS give $m_c(h)\le b(L)+h\chi_L$. Explicitly, the derivative in homogeneous field inside the plus box is the sum of connected covariances, each bounded above by its zero-field free counterpart by GHS; the latter is bounded by $G$ by volume monotonicity. Thus for every integer $L$ and every $t>0$,
\[
 F'(t)\le \frac{Wb(L)}{\sqrt V}+q_Lt,\qquad q_L=\frac{AW\chi_L}{V}.
\]
For any $q_L<1$, choose $t^2=6(1-q_L)/[K(1+q_L)]$ and combine the two estimates. This gives
\[
 \boxed{\displaystyle
 K\left(\frac{W b(L)}{\sqrt V}\right)^2
 \ \ge\ \frac{3}{2}\frac{(1-q_L)^3}{1+q_L}.}
\]
The first zero is not an input, and there is no cancellation between different boundary conditions on the left. The finite-source bound holds all temperatures at which the comparison applies, so the critical content must enter the relative-scale input below.

## Matching-scale target

Use $w_x=f(x/R)$ with fixed nonnegative compact smooth $f$ positive on some cube. Then $W\asymp R^3$ and $V\asymp R^3\chi_R$. On a susceptibility-normalized contact-free subsequence supplied by the [Euclidean tangent construction](https://github.com/TheorySwampland/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md), $\chi_{\lfloor\rho R\rfloor}/\chi_R$ converges at fixed $\rho>0$ to the covariance mass of a cube of radius $\rho$. It tends to zero as $\rho\downarrow0$ because there is no contact atom. Choose one sufficiently small fixed $\rho$; then $q_{\lfloor\rho R\rfloor}\le1/4$ eventually on this subsequence. It suffices to prove
\[
 b(\lfloor\rho R\rfloor)\le C_\rho\,\sqrt{\chi_R/R^3}
\]
on infinitely many of those $R$. In that case $K$ stays positive by the displayed inequality and the [finite separated-probe certificate](finite-probe-certificate.md) gives a separated fourth cumulant. This uses the same selected OS tangent and the same variance normalization. Conversely, if $K\to0$ along a contact-free tangent sequence, the true normalized wired quantity $b(\lfloor\rho R\rfloor)/\sqrt{\chi_R/R^3}$ must diverge at least at rate $K^{-1/2}$ for each sufficiently small fixed $\rho$.

No power law, slowly varying amplitude, uniform matching over all $R$, or interchange of the fixed-$\rho$ and lattice limits is required. The remaining obstacle is an upper wired arm comparison along a suitable actual sequence, not merely that the wired probability goes to zero. A lower free-arm estimate cannot discharge it. For fixed subcritical coupling and fixed sufficiently large $L$, $q_L$ need not be small, but choosing a microscopic $L$ with $q_L<1$ when available gives only an $O(R^{-3})$ lower Binder scale; the comparison does not automatically generate the critical fixed-order gap.
