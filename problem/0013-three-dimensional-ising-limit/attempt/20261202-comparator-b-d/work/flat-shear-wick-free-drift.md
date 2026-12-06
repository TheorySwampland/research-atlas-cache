# Exact Wick-free cut drift on the original Ising cylinder

The [three-site transfer defect](flat-shear-conservation-defect.md) can be measured in the classical nearest-neighbor Gibbs law with the original weights. For the difference of two consecutive planar current insertions, the single-site conditional law eliminates the off-diagonal spin flip. All microscopic quadratic terms, **including the internal Wick contractions**, are proportional to the very same cut difference and can be moved to its left-hand side. The result is an exact signed formula with only a normal-ordered quartic defect. For two magnetic probes it uses the original four- and six-point cumulants, with no fully Wick term and no density rewire.

## Convert the spin flip to a classical six-neighbor test

Use the stationary zero-field cylinder, periodic in the two spatial directions and infinite in transfer time, at the original coupling \(\beta=\beta_c\). For the slice at time \(z\), label the six neighbors of \((x,z)\) as
\[
 L=\sigma_{x-e_1,z},\quad R=\sigma_{x+e_1,z},\quad
 U=\sigma_{x+e_2,z},\quad D=\sigma_{x-e_2,z},\quad
 \tau=\sigma_{x,z+1},\quad \eta=\sigma_{x,z-1}.
\]
Use a cylinder wide enough for the neighbors to be distinct. Set \(d=L-R\), \(b=U+D\), and \({\cal C}=\{U,D,\tau,\eta\}\). The previous formula \(F=T^{-1/2}[Q,T]T^{-1/2}=(\beta/2)\sum_x X_x d b\) gives the exact difference of the earlier and later planar insertions: two surrounding half steps become integer powers at the slice \(z\). In that slice insert \(F\) just before the original next transfer \(T\). Entrywise, \(FT\) is the original one-step weight multiplied by the sum over \(x\) of
\[
 \frac{\beta}{2} d b\,
 \exp[-\beta \sigma_{x,z}(L+R+U+D+2\tau)].
\]
Indeed \(X_x\) flips just \(\sigma_{x,z}\); the half in-slice coupling and full next transfer give the displayed ratio. This identity preserves the original law.

For a source product \(A\) independent of the spins on slice \(z\), integrate \(\sigma_{x,z}\) using the one-site conditional law. On \(d\ne0\), \(L+R=0\). The ratio after conditioning is \(\cosh[\beta(\eta-\tau)]/\cosh[\beta(b+\tau+\eta)]\). On \(b\ne0\) it is one except when all four members of \(\mathcal C\) agree, where it equals \(\operatorname{sech}(4\beta)\). Write \(k=1-\operatorname{sech}(4\beta)\). The full classical local factor is therefore
\[
 \frac{\beta}{2}d b\,\big(1-k\,\mathbf 1_{\{\mathcal C\text{ all agree}\}}\big).
\]
The sum of \(d b\) over \(x\) is identically zero by summation by parts in \(e_1\) and symmetry of the two \(e_2\) shifts. Also
\[
 b\,\mathbf 1_{\{\mathcal C\text{ all agree}\}}
   =\tfrac14\left(\sum_{c\in{\cal C}} c+
           \sum_{\substack{I\subset{\cal C}\\ |I|=3}}\prod_{c\in I}c\right).
\]
The sum of \(d(\eta+\tau)\) equals \(D_z-D_{z-1}\), where \(D_z=\sum_x d_{x,z}\sigma_{x,z+1}\). This follows by moving the spatial difference onto the other time slice in the \(\eta\) term. The original unscaled linear shear on the link from \(z\) to \(z+1\) is exactly \((\beta/2)D_z\).

## Absorb the internal Wick contractions, too

For a quartic monomial use normal ordering with the **actual** stationary two-point function \(G\):
\[
 :s_1s_2s_3s_4:_G
  =s_1s_2s_3s_4-\sum_{i<j}G_{ij}s_ks_l
    +\sum_{\text{three pairings}}G_{ij}G_{kl}.
\]
Let \({\cal V}_z\) be the sum over \(x,I\) of \(:L\prod_{c\in I}c:_G-:R\prod_{c\in I}c:_G\), with the same triples \(I\subset{\cal C}\). Every contraction of \(L\) or \(R\) with \(c\in{\cal C}\) cancels because the two correlations agree by \(e_1\) reflection; the constant term cancels for the same reason. For each surviving \(c\in{\cal C}\), the internal contraction coefficient is the sum of the three correlations between pairs of neighbors in \({\cal C}\setminus\{c\}\). The coefficients for \(U,D\) are identical by spatial reflection and sum to zero against \(d\) on the plane. The coefficients for \(\tau,\eta\) are also identical, call the common value \(g_3\in[0,3]\). This uses only reflection symmetry, not a rotation exchanging the finite transverse direction with infinite transfer time. Consequently the sum of the four-spin polynomial above differs from \({\cal V}_z\) by precisely \(g_3(D_z-D_{z-1})\).

Combining with the earlier-minus-later transfer identity, one obtains the following equality for every such source product:
\[
 \left[1-\frac{k}{4}(1+g_3)\right]
 \frac{\beta}{2}\,\langle(D_{z-1}-D_z)A\rangle
       = -\frac{\beta k}{8}\,\langle{\cal V}_z A\rangle.
 \tag{1}
\]
The coefficient on the left is at least \(1-k=\operatorname{sech}(4\beta)>0\), independent of cylinder size. Both scores have mean zero by \(e_1\) reflection. In particular the absorption is exact, well conditioned and requires no additional quadratic counterterm. It even works for a finite fixed change of cut in the buffer by summing (1) over slices.

## Exact surviving connected terms for two probes

For any four distinct local sites \(s_1,\ldots,s_4\) and two linear magnetic probes \(f,g\) supported outside the buffer, centering the four-site operator and expanding joint cumulants gives
\[
 \operatorname{Cov}(:s_1s_2s_3s_4:_G,fg)
 =\kappa_6(s_1,s_2,s_3,s_4,f,g)
 +\sum_{i=1}^4\left[
    G(s_i,f)\,\kappa_4((s_j)_{j\ne i},g)
   +G(s_i,g)\,\kappa_4((s_j)_{j\ne i},f)\right].
\]
Pairings entirely within the four sites are removed by normal ordering, and terms with \(f,g\) paired together are removed by centering. Odd cumulants vanish at zero field. In a Gaussian law this expression is exactly zero, irrespective of the two-point function. In the Ising law it is a signed combination at microscopic separation, not a separated continuum four- or six-point witness. The next useful estimate is on its **signed sum** in (1) between two cuts at fixed physical distance, divided by \(a\), for the same magnetic probes. An absolute bound on each individual microscopic cluster is not interchangeable with this sum. Vanishing cut drift still requires one common Ward amplitude, and the formula does not yet close the compact collar.
