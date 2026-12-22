# The original precision kernel is summable with a first moment when \(p_*>1\)

For the exact critical nearest-neighbor model, the known all-angle comparison with the original magnetic transfer measure yields a lattice-space decay bound on the **unperturbed** inverse covariance. If \(p_*>1\), for every \(1<p<p_*\) its convolution kernel satisfies
\[
             |K_0(x)|\le C_p(1+|x|)^{-3-p}.                     \tag{1}
\]
In particular its first absolute moment is finite. This removes the logarithm from the [single-collar signed endpoint estimate](closed-collar-precision-frequency.md) in that regime. It also separates two notions of locality: a fixed lattice first moment does not imply that a strip of vanishing physical width captures the *rescaled* precision response.

## Use the original magnetic reference to control the reciprocal

Use the notation of the [lattice magnetic reference](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md). Write \(F(v)=\int(v+\tau)^{-1}\nu_0(d\tau)\) and \(G_{\rm ref}(r)=(4\pi r)^{-1}\int e^{-r\sqrt{\tau}}\nu_0(d\tau)\). The inputs are the all-angle bound
\[
 \widehat G(k)=F(|k|^2)+E(k),\qquad |E(k)|\le C|k|^{-1},
\]
the annular fixed-order derivative bounds \(O_j(|k|^{-2-j})\) for \(\widehat G\) and \(F(|k|^2)\), and smoothness away from the Brillouin origin, all from that reference. Its pointwise comparison and lower bound give \(G_{\rm ref}(R)\ge c_p R^{-3+p}\) for every \(1<p<p_*\). They use the original pointwise magnetic budget and do not assume a pure power. For positive \(u\), \((1+u^2)^{-1}\ge c e^{-u}\). It follows that
\[
        F(R^{-2})\ge c R^3 G_{\rm ref}(R)\ge c_p R^p .
\]
Thus the all-angle error at small \(k\) is strictly lower order and \(\widehat G(k)\asymp F(|k|^2)\) there, in particular \(\widehat G(k)\ge c |k|^{-p}\).

The smallness of \(E\) can be differentiated with an arbitrarily small loss, using only the coarser derivative bounds just stated. On an annulus \(|k|\asymp h\), rescale by \(h\) and work inside a slightly larger fixed annulus. The rescaled supremum is \(O(h^{-1})\), while its derivatives of any fixed order \(N\) are \(O_N(h^{-2})\). For a derivative of order \(j<N\), a Taylor finite-difference stencil on this larger annulus bounds it by
\[
 C_{j,N}\left(\delta^{-j}h^{-1}+\delta^{N-j}h^{-2}\right)
\]
in rescaled coordinates. Such a stencil is obtained by matching the Taylor polynomial of degree \(N-1\) along a fixed direction and polarizing for mixed derivatives. With \(\delta\) a fixed small constant times \(h^{1/N}\) and \(N\) large, this gives \(|\partial^j E(k)|\le C_{j,\epsilon}h^{-1-j-\epsilon}\) for any fixed \(\epsilon>0\). For the positive Stieltjes term one directly differentiates the resolvent to get \(|\partial^j F(|k|^2)|\le C_j h^{-j}F(|k|^2)\). Taking \(\epsilon<p-1\) gives, at each fixed order, \(|\partial^j\widehat G(k)|\le C_j h^{-j}\widehat G(k)\). Differentiating the reciprocal gives
\[
             |\partial^j(1/\widehat G)(k)|\le C_{p,j}h^{p-j}.
\]
Away from the origin the reciprocal is smooth and bounded because the original finite-energy lower form bound is \(G\succeq cI\).

For a smooth dyadic shell of radius \(h\), the Fourier coefficient of the reciprocal times the shell cutoff is bounded by \(C_{p,N}h^{3+p}(1+h|x|)^{-N}\), by integration by parts. Summing the shells with \(N>3+p\), and treating the smooth periodic high-frequency part separately, gives (1). Quantitatively, \(\sum_{|x|>L}|K_0(x)|=O(L^{-p})\) and \(\sum_{|x|>L}|x||K_0(x)|=O(L^{1-p})\). Since \(1/\widehat G\to0\) at the origin, absolute summability also gives \(\sum_x K_0(x)=0\).

## Recover the area-order endpoint estimate directly

Use the same cubical permutation and normalized covariance images \(v,w\) as in the [frequency estimate](closed-collar-precision-frequency.md). For either image \(z\), write \(b=d_++d_-\), \(s=C\chi_R/(R A_R)\), \(A_R^2=R^3\chi_R\). The geometry gives \(\|b z\|_1\le CsR^2\): the bulk has size \(O(R^3)\) and second difference \(O(s/R)\), while corners have size \(O(R^2)\) and amplitude \(O(s)\). Also \(\|d_\pm z\|_\infty\le Cs\). By (1), \(\|K_0 d_\pm z\|_\infty\le Cs\), so each of the two terms of the signed endpoint error is bounded by \(Cs^2R^2\). No dyadic loss remains:
\[
 \left|\langle bv,K_0d_-w\rangle-\langle d_+v,K_0bw\rangle\right|
                 \le C \chi_R R^{-3}.
\]
These pairings can be taken directly in infinite volume: both differenced vectors have finite support, and the endpoint covariance identity involving an undifferenced image follows from the Fourier product of the original covariance and precision symbols being one. No rate of torus exhaustion is required. After division by \(2a\), the cost is \(O(\chi_R/R^2)\). Truncating the original precision convolution to lattice distance \(L\) makes an additional error at most \(C L^{-p}\chi_R/R^2\) in these same endpoint pairings.

Thus on \(p_*>1\) and \(\chi_R/R^2\to0\) the common-image endpoint error is small even if the deficit is slower than \(1/\log R\). The estimate concerns the original multiplier only. It does not localize \(K_{t,\pm}G_0\) inside the rewire interpolation, and gives no signed estimate of the remaining connected response. The [fixed cross-wall precision tail in scaling units](closed-collar-native-precision-tail.md) concerns a different normalization and remains in force.
