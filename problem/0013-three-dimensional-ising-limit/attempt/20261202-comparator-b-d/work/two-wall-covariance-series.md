# Signed two-wall covariance and a finite-lag error bound

Use the original stationary nearest-neighbor Ising cylinder at \(\beta_c\), its positive reversible slice kernel \(P\), and two walls \(N\) steps apart. This gives a finite-cylinder test of the mixed signed response in [the fixed magnetic test](two-wall-null-magnetic-test.md). In particular, the inverse in [the one-wall cost](plaquette-one-wall-inverse-cost.md) need not be evaluated on the exponential wall state space.

Repeat the same native reflection-odd score \(S\) in consecutive cells, writing \(S_j\). Repeat the fixed antisymmetric magnetic wall wedge \(Y\) in those same cells, writing \(Y_j\). For either observable \(F\), let \(z_F\) be its left-wall conditional mean. Its right-wall conditional mean is \(-z_F\). With \(T=P^N\), the exact lag identity for \(m\ge 1\) is
\[
  \mathbb E[F_0G_m]=-\langle z_F,T^{m-1}z_G\rangle_\pi.
\]
Condition on the right wall of cell 0 and left wall of cell \(m\), which are the same wall if \(m=1\). The intervening cylinder contributes \(T^{m-1}\). All observables here are centered by reflection.

Write \(\Pi\) for projection of a two-wall function to zero conditional mean at each wall, and \(Z=\mathbb E[S_0\mid\text{both walls}]\). The removed component for \(F\) is the wall difference of the potential \((I-T)^{-1}z_F\), on centered wall functions. Its mixed inner product with the removed component for \(G\) is \(2\langle z_F,(I-T)^{-1}z_G\rangle_\pi\). Hence
\[
  \langle\Pi Z,\Pi Y\rangle
  =\mathbb E[S_0Y_0]+\sum_{m\ge1}\big(\mathbb E[S_0Y_m]+\mathbb E[Y_0S_m]\big).
\]
For \(M\ge1\), truncating the sum at \(M\) makes an absolute error at most \(\sqrt{D_S(M)D_Y(M)}\), with
\[
  D_F(M)=2\langle z_F,T^M(I-T)^{-1}z_F\rangle_\pi
  =-2\sum_{m>M}\mathbb E[F_0F_m].
\]
This is Cauchy–Schwarz in the positive operator \(T^M(I-T)^{-1}\). In particular \(D_Y(M)\le D_Y(0)\le\mathbb E[Y_0^2]\).

## Microscopic single sheet

For \(S=X_H(f)\) a single sheet, \(N=2H+1\) and \(z_S=P^H u_f\), where \(u_f=\mathbb E[X_0(f)\mid \xi_0]\). Use the finite measure \(d\nu=(1-\lambda)^{-1}d\langle u_f,E_P(\lambda)u_f\rangle\). The exact discarded tail is
\[
  D_S(M)=2\int\frac{(1-\lambda)\lambda^{(M+1)N-1}}{1-\lambda^N}\,d\nu(\lambda).
\]
The spectral density \(\mathcal S_f(k)\) of the original sheet covariance obeys
\[
  \mathcal S_f(k)-\mathcal S_f(0)
  =2\int\frac{(1+\lambda)(1-\cos k)}
    {(1-\lambda)^2+2\lambda(1-\cos k)}\,d\nu(\lambda).
\]
Indeed the covariance at lag \(h\ge1\) is \(-\langle u_f,P^{h-1}u_f\rangle\), so the formula follows by summing \(\sum_{h\ge1}\lambda^{h-1}(1-\cos hk)\). In the tail integrand the geometric average bounds \((1-\lambda)\lambda^{N-1}/(1-\lambda^N)\) by \(1/N\). The rest is \(\lambda^{MN}\le e^{-MN(1-\lambda)}\). At \(k=1/(MN)\), the displayed spectral increment kernel dominates \(c/[1+(MN)^2(1-\lambda)^2]\), which in turn dominates \(c\,e^{-MN(1-\lambda)}\) with a universal positive \(c\). Thus
\[
 D_S(M)\le\frac{C}{N}\big[\mathcal S_f(1/(MN))-\mathcal S_f(0)\big].
\]
For example, a bound \(\mathcal S_f(k)-\mathcal S_f(0)\le C|k|\|f\|_2^2\) uniform in the geometry would give an \(O(M^{-1/2})\) mixed truncation error for \(N\asymp R\), \(\|f\|_2=O(R)\), and bounded \(\|Y\|_2\). The bound on total mass of \(\nu\) alone does not imply this rate: mass at \(1-\lambda\ll 1/(MN)\) contributes nearly its full \(2/N\) weight in the tail. This is the specific extra spectral estimate needed to use a bounded number of lags uniformly in scale. The sign and size of the native pairing still need to be compared to the original endpoint target \(-2\mathbb E[G_+G_-]\).
