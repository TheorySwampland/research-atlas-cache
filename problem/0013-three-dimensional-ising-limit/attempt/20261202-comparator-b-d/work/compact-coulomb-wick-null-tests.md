# Two closed null tests rule out the Wick-only compact candidate

On a Coulomb two-point limit, the [symmetric trace-free compact lattice candidate](compact-symmetric-shear.md) has **two independent anisotropic Wick terms**. Two disjoint, strictly buffered magnetic probe pairs detect those terms separately. The translation Ward target is zero in both tests, and no value of the one-site coefficient \(b\) makes the Wick response vanish in both. Thus even on the Coulomb branch, the original microscopic-split connected response cannot be discarded for this particular candidate.

## The full leading Wick form on a compact closed strain

Write \(U=K*f,\ V=K*g\) for the two smooth magnetic covariances and \(P=UV,\ B_{iq}=\partial_i U\,\partial_q V+\partial_i V\,\partial_q U\). Let \(v\) be a smooth compact solenoidal test field and contract against the symmetric compact tensor \(\widehat M_i^q\) at the centered lattice curl, with the overall minus sign in the flux convention. The continuum geometric factor for the Wick contribution, after dividing it by \(-\chi_R/R^2\), is
\[
 2b\int\sum_{i,q}\partial_i v_q B_{iq}
 +\left(\tfrac12-3b\right)\int\sum_i \partial_i v_i B_{ii}
 +\left(2b-\tfrac12\right)\int\sum_i\partial_i v_i\,\partial_i^2P .
 \tag{1}
\]
This formula holds whenever the original normalized two-point function converges on the subsequence. To see it, use the normalized smooth convolutions \(\chi_R^{-1}\sum_y G(y)f(z-ay)\) and the corresponding \(g\) convolution. Their derivatives converge on fixed compact sets by the original row-sum bound and the two-point distributional limit. The bond Wick response uses the two products of these convolutions, times \(\chi_R/R^3\). Central differences \(\delta_i\) give \(a\partial_i+O(a^3)\) on them. The exact off-diagonal expression gives
\[
 a^{-2}\mathrm{Wick}_{iq}\ \longrightarrow\
 b(2B_{iq}-\partial_i\partial_q P)\qquad(i\ne q),
\]
where here the common factor \(\chi_R/R^3\) is not included.

For the diagonal, let \(A_j\sigma(x)=(\sigma_{x+e_j}+\sigma_{x-e_j})/2\). The compact construction's midpoint reflection and site average give exactly
\[
 M_q^q=-\sigma A_q\sigma
     +b\sum_{j\ne q}\left[\sigma A_q A_j\sigma+(A_q\sigma)(A_j\sigma)\right].
\]
This follows by averaging each of the two diagonal bonds \(C_j\) first at the two faces and then at the site. Expanding \(A_j=1+\tfrac12a^2\partial_j^2+O(a^4)\), the translation-independent term and the isotropic sum cancel under the trace subtraction. The remaining diagonal order-\(a^2\) term, modulo a common trace, is
\[
 (b-\tfrac12)(U\partial_q^2V+V\partial_q^2U)
      =(b-\tfrac12)(\partial_q^2 P-B_{qq}).
\]
Insert both expansions and use \(\int\sum_{i,q}\partial_i v_q\,\partial_i\partial_q P=0\), from integration by parts and \(\operatorname{div}v=0\). This gives (1). The centered discrete curl is exactly divergence-free, so removal of the common trace incurs no error; the smooth weights converge in derivatives and are uniformly bounded. Compact summation and uniform Taylor errors prove that the actual Wick response equals \(-(\chi_R/R^2)[(1)+o(1)]\).

## Two explicit tests with zero continuum Ward response

Let \(K=c(-\Delta)^{-1}\) with \(c>0\). On a ball containing the support of \(v\), prescribe two harmonic polynomials for \(U,V\). Multiply them by smooth cutoffs equal to one near that ball and going to zero in two **disjoint nested exterior annuli**. Take \(f=-c^{-1}\Delta U\), \(g=-c^{-1}\Delta V\) of these cut-off potentials. They are fixed compact smooth magnetic weights with separated supports, both outside the flux, and \(K*f=U,\ K*g=V\) exactly. The Ward target is therefore zero for both probes. A genuine matching tensor must also give zero for such a compact velocity perturbation supported away from its sources: one can add this perturbation to any fixed localized translation without changing the action on the sources. The whole first integral in (1) is zero here. On the support of the velocity, \(U,V\) are harmonic, so \(\sum_i\partial_i B_{iq}=\partial_q(\nabla U\cdot\nabla V)\); solenoidality kills the gradient in the integrated contraction.

Take a nonnegative smooth bump \(w\not\equiv0\) supported in the ball and \(v=\nabla\times(w e_3)=(\partial_2w,-\partial_1w,0)\).

* **Null test 1.** Take \(V=1\) and \(U=4x_1^3x_2-4x_1x_2^3\) on the ball. Then \(B=0\) there and \((\partial_q^3P)_q=(24x_2,-24x_1,0)\), whose curl has third component \(-48\). By integration by parts \(\int\sum_i\partial_i v_i\partial_i^2P=48\int w\ne0\). Vanishing of (1) requires \(b=1/4\).
* **Null test 2.** Take \(U=x_1\) and \(V=3x_1^2x_2-x_2^3\). The diagonal product has just \(B_{11}=12x_1x_2\), so \(\int\sum_i\partial_i v_i B_{ii}=12\int w\ne0\). The first test has already set \(2b-1/2=0\), while vanishing of this test then requires \(b=1/6\).

No \(b\) passes both nulls. In the actual Ising law on a subsequence with Coulomb \(K\) and \(\liminf\chi_R/R^2>0\), these formulas concern its **Wick part** only. If this particular normalized candidate is to satisfy Ward, at least one of the two explicitly separated external-source tests must receive a nonvanishing connected cancellation at the original microscopic bond separation. A single scalar calibration cannot repair the Wick-only candidate. This does not obstruct a different local improvement or the exact density rewire (whose lattice Gaussian normalization was established separately), and does not prove a separated four-magnetic-point witness. It supplies a signed native comparison with target zero, avoiding an independent fit to the translation amplitude.
