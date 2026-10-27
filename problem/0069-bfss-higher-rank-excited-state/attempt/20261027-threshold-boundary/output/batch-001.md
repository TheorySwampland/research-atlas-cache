# Batch 001: threshold flux, core coefficient, and gauge capture

Date: 2026-10-27, Asia/Shanghai. This is the first batch of the cache attempt, continuing source batch 108 at `104716666422a5bb310d009b335baf713fea58a5`. The original assertion remains unresolved: no positive eigenvalue at a new rank, and no higher-rank absence theorem, is established.

## Main advance

Four new deductions address concrete unresolved quantities in the inherited work. The principal analytic changes are the actual fixed-column endpoint profile and an evaluated coefficient in the expanding-core spectral asymptotic. A complete gauge projection improves finite-band counting, and an explicit free-space counterestimate prevents pursuing an unattainable radiation-component bound with unchanged parameters.

The notes identify their inherited hypotheses individually. The new deductions are not an independent validation of all prior BFSS research claims. In particular the supplied ground-state and SU(2) positive-eigenvalue manuscripts are used only within the source unit's stated input authority and scope.

## Actual threshold flux

Fix the full normalized positive binary column \(I=I_{R_*}\) and one exact retained child energy equal to the parent eigenvalue. For

\[
v=\theta(p_C)\zeta P_eI^*\Psi,
\]

the complete stationary equation becomes

\[
-\tfrac12\Delta_Cv=F,\qquad
\|\langle C\rangle^5F\|\le C\|\Psi\|.
\]

The source includes the full adjoint physical defect, every entry of the finite child force matrix, and the actual collar current. Compact momentum smoothing is applied only after this complete source is formed. A Riesz representation of the inherited weak graph estimate supplies the weighted source without assuming derivatives of the extracted unknown.

The new nine-dimensional weighted Newtonian lemma gives

\[
v(C)=\frac{2}{7|S^8|}\kappa(|C|)|C|^{-7}Q+\mathcal R(C),
\qquad Q=\int F,\qquad
\|\langle C\rangle^3\mathcal R\|\le C\|\Psi\|.
\]

For the fixed column, \(Q\) is independent of the collar and the smooth cap equal to one near zero. It is not asserted invariant under changing the physical column itself. Its three new quantitative consequences are

\[
\begin{aligned}
\|R^7v(R\cdot)-\tfrac{2}{7|S^8|}|\cdot|^{-7}Q\|_{H^2(\mathcal A)}
&\le C_\mathcal A R^{-1/2}\|\Psi\|,\\
\int_{r_0<|C|<L}|C|^5|v(C)|^2dC
&=\frac4{49|S^8|}\|Q\|^2\log L+O(1),\\
Q_R=\int v(-\tfrac12\Delta\chi_R),\qquad
\|Q_R-Q\|&\le C_\chi R^{-1/2}\|F\|_{L^2_5}.
\end{aligned}
\]

Thus \(Q=0\) is exactly equivalent to the critical weight \(\langle C\rangle^{5/2}v\in L^2\), and in that case weight three is available. An approximate shell coefficient with certified \(L^2\) error \(\epsilon_R\) adds the explicit error \(R^{5/2}\|(-\Delta/2)\chi\|_2\epsilon_R\) to the flux estimate.

This differs from the older high-superspin full-eigenvector multipole classification: it applies to the later actual finite column without requiring \(\kappa_3>6\) or a reconstruction theorem for the parent. It does not evaluate the flux, remove the high-frequency coefficient, or control the physical complementary component. See [threshold-aperture.md](../work/threshold-aperture.md).

## Exact core spectral coefficient

Let \(G\) project onto the complete SU(2) ground space, \(d=\dim\operatorname{Ran}G>0\), and let \(\mathsf A\) be its actual scalar \(r^{-9}\) amplitude, with the inherited unit angular normalization. For the full proper-radius Dirichlet core \(\Omega_L\), the new asymptotic is

\[
\boxed{
L^{11}\lambda_d(L)=\frac{11}{2}\|\mathsf A\|^2
+O_\delta(L^{-\delta}),\qquad0<\delta<\tfrac12.
}
\]

The proof combines a trial vector \((1-(\varrho/L)^{11})_+g\) with the actual global growing field \(\widehat\Phi\), whose full source is \(H\widehat\Phi=-(11/2)\mathsf A^*1\). Truncating this growing field by one inside the core and \((L/\varrho)^{11}\) outside produces a genuine global form vector of energy \((11/2)L^{11}+O_\delta(L^{11-\delta})\). Its exact source pairing with every Dirichlet vector yields the matching lower coefficient. Both fast remainders and the physical radial density are retained.

Under the source-authorized unique-ground-state theorem, \(d=1\), and the exact compact source \(T\) from the inherited growing-field construction gives

\[
\boxed{
\lim_{L\to\infty}L^{11}\lambda_1(L)
=\frac{11}{2}|\mathsf Ag|^2
=\frac2{11}\|GT\|^2.
}
\]

The theorem includes \(\mathsf A=0\); in that case the earlier rapid-cluster result is stronger. Neither uniqueness nor the positivity of each finite-core eigenvalue proves a nonzero limiting amplitude. A separate endpoint argument supplies a bounded critical weighted reduced inverse, without claiming norm continuity at zero, and hence \(\lambda_{d+1}(L)\ge cL^{-2}\) and \(\|P_d(L)-G\|=O(L^{-9/2})\).

This advances the earlier two-sided scale bounds to an exact observable coefficient. The amplitude itself remains unevaluated. See [core-incidence.md](../work/core-incidence.md).

## Exact gauge capture and point count

For nine adjoint coordinate copies of any fixed SU(\(N\)), radial position cutoff and Gaussian momentum capture satisfy

\[
\boxed{
\operatorname{Tr}_{\rm phys}\!\left(\chi_R e^{\Delta/K^2}\chi_R\right)
\le C_N\dim F\,(RK)^{8(N^2-1)},\qquad RK\ge1.
}
\]

The proof uses the exact Haar projector. In the SU(2) case a rotation leaves nine coordinate directions fixed and moves eighteen transversely; its angle integral gains three powers. For arbitrary fixed rank, the Weyl density and the Gaussian root-plane integral factor off two powers for every positive root. Keeping a spanning tree of root differences and pushing Haar measure through its finite torus covering gives one further power for each rank direction. This treats all singular stabilizer configurations directly.

Combining the SU(2) case with the inherited all-order positive-eigenvector moment estimate yields

\[
N_2^+(M)\le C_\eta(1+M)^{36+\eta},\qquad \eta>0,
\]

with complete physical eigenvector multiplicity. The closed scalar-channel complement has exponent 36 itself by its inherited stronger coercivity. The unrestricted endpoint is not claimed.

| Quantity | Earlier available bound | New bound |
| --- | --- | --- |
| SU(2) full positive point multiplicity | \(M^{81/2+\eta}\) | \(M^{36+\eta}\) |
| Full SU(3) threshold-free window width in \([M,2M]\) | \(M^{-79/2-\eta}\) | \(M^{-35-\eta}\) |
| Associated scalar current margin | \(M^{-80-2\eta}\) | \(M^{-71-2\eta}\) |
| Complete positive-band \(3/2\)-moment/current norm | \(M^{59/2}\) | \(M^{41/2+\varepsilon}\) |

There are also Schatten and high-child truncation consequences. No higher-rank spatial moment estimate is inferred from the all-rank gauge lemma, and no numerical threshold location or complete physical limiting-absorption constant is supplied. See [symmetry-route.md](../work/symmetry-route.md).

## Radiation-component obstruction

At the unchanged source parameters, take the first zero-extended Dirichlet sine profile in each of the eighteen cube coordinates, with a unit positive free-charge spinor, and perform the actual six-copy Weyl reconstruction. It is a unit vector in the existing admitted coefficient space.

A direct Fourier estimate on six disjoint curved energy-shell tubes proves

\[
\|\zeta(K-E-i\zeta)^{-1}Ta\|^2
\ge\frac25\frac{\zeta b}{\sqrt{2E}}
\ge\frac{2\sqrt2}{5}\kappa_*
>\frac9{16}\kappa_*.
\]

The proof retains Weyl interference. It uses the exact Fourier transform of the first sine mode and does not assign an unavailable second derivative to its zero extension. Crucially, off-carrier error is integrated on the same narrow spectral tube rather than paid by a height-independent contraction estimate.

The inherited isometric intertwiner transfers the inequality to the full physical radiation component \(B_zW_{\rm C}Ta\). Thus the proposed squared target \(\kappa_*/2\) for that component is false at the unchanged geometry and parameters. This is stronger information than the previous failure of an upper estimate.

For the complete physical response, the original exact decomposition retains \(D=U-W_{\rm C}T\). If its squared target \(\|B_z\mathcal C_{\rm weak}U\|^2\le\kappa_*/2\) holds, then this selected input necessarily has

\[
\|B_zDa\|
\ge\left(\frac34-\frac1{\sqrt2}\right)\sqrt{\kappa_*}
-\kappa_*/256.
\]

The comparison cannot simultaneously be treated as negligible at that scale. The result does not rule out coherent cancellation, and it does not establish a lower bound for the original compact physical response. See [radiation-response-floor.md](../work/radiation-response-floor.md) and its [exact arithmetic certificate](radiation-floor-certificate.json).

## Validation and remaining work

New formulas were checked against their stated normalizations and domains. The weighted Newtonian argument keeps the full weak source; the core capacity proof keeps the nonzero growing-field source; the gauge capture proof keeps singular orbits; and the radiation proof keeps all six cross terms. The exact constant script passes using only standard-library rational arithmetic. This batch contains no numerical BFSS eigenstate computation and no full independent audit of inherited research notes.

The immediate open quantities are the actual threshold flux, the ground-tail incidence, and the coherent physical comparison. The new formulas give explicit observables and error budgets for those quantities, while the all-rank unbounded positive-point-spectrum assertion remains open within this work.
