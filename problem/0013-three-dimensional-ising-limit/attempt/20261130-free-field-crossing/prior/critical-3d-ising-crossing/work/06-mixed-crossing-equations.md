# Mixed \(\sigma,\epsilon\) crossing equations and Gram positivity

## 1. Reduced-correlator convention

For four scalar primaries \(\phi_i\) of dimensions \(\Delta_i\), define
\[
\begin{aligned}
\langle\phi_1(x_1)\phi_2(x_2)\phi_3(x_3)\phi_4(x_4)\rangle
={}&
\frac{1}
{(x_{12}^2)^{(\Delta_1+\Delta_2)/2}
 (x_{34}^2)^{(\Delta_3+\Delta_4)/2}}\\
&\times
\left(\frac{x_{24}^2}{x_{14}^2}\right)^{(\Delta_1-\Delta_2)/2}
\left(\frac{x_{14}^2}{x_{13}^2}\right)^{(\Delta_3-\Delta_4)/2}
\mathcal G_{1234}(u,v),
\end{aligned}
\]
where
\[
u=\frac{x_{12}^2x_{34}^2}{x_{13}^2x_{24}^2},
\qquad
v=\frac{x_{14}^2x_{23}^2}{x_{13}^2x_{24}^2}.
\]

For the even-pair correlator,
\[
\mathcal G_{\sigma\sigma\epsilon\epsilon}(u,v)
=(x_{12}^2)^{\Delta_\sigma}
 (x_{34}^2)^{\Delta_\epsilon}
\langle\sigma_1\sigma_2\epsilon_3\epsilon_4\rangle.
\]
For the crossed ordering \((1,3,2,4)\), define
\(\mathcal G_{\sigma\epsilon\sigma\epsilon}\) using the same general convention, with
\[
\delta=\Delta_\sigma-\Delta_\epsilon,\qquad
\Sigma=\Delta_\sigma+\Delta_\epsilon.
\]

## 2. Exact permutation crossing

Exchange the middle insertions \(x_2\leftrightarrow x_3\). The cross ratios transform as
\[
(u,v)\longmapsto\left(\frac1u,\frac vu\right).
\]
Substituting the two reduced-correlator prefactors gives the exact relation
\[
\boxed{
\mathcal G_{\sigma\sigma\epsilon\epsilon}(u,v)
=u^{\Sigma/2}
\mathcal G_{\sigma\epsilon\sigma\epsilon}
\left(\frac1u,\frac vu\right).
}
\]
The power \(u^{\Sigma/2}\) is fixed by the stated prefactor convention. This is the crossing equation that relates the even-pair off-diagonal Gram entry to the odd-pair channel.

The even-pair diagonal entries obey the usual identical-scalar crossing equations
\[
\mathcal G_{aaaa}(u,v)
=\left(\frac uv\right)^{\Delta_a}
\mathcal G_{aaaa}(v,u),
\qquad a\in\{\sigma,\epsilon\},
\]
in the same reduced-correlator convention.

## 3. OPE decomposition and matrix positivity

In the \((12)(34)\) channel,
\[
\mathcal G_{\sigma\sigma\epsilon\epsilon}(u,v)
=\sum_{\mathcal O^+}
\lambda_{\sigma\sigma\mathcal O}
\lambda_{\epsilon\epsilon\mathcal O}
\,g_{\Delta,\ell}^{0,0}(u,v),
\]
where \(\mathcal O^+\) runs over even \(\mathbb Z_2\)-parity primaries appearing in both OPEs. The crossed \((13)(24)\) channel is
\[
\mathcal G_{\sigma\epsilon\sigma\epsilon}(u,v)
=\sum_{\mathcal O^-}
\lambda_{\sigma\epsilon\mathcal O}^{\,2}
\,g_{\Delta,\ell}^{\delta,\delta}(u,v),
\]
where \(\mathcal O^-\) runs over odd primaries in \(\sigma\times\epsilon\). The block superscripts refer to the external-dimension differences in the convention above.

The mixed correlator alone has signed coefficients
\(\lambda_{\sigma\sigma\mathcal O}\lambda_{\epsilon\epsilon\mathcal O}\). Positivity appears only after adjoining the two diagonal even correlators. For each even primary, the coefficient matrix is
\[
\boxed{
M_{\mathcal O}=
\begin{pmatrix}
\lambda_{\sigma\sigma\mathcal O}^2&
\lambda_{\sigma\sigma\mathcal O}\lambda_{\epsilon\epsilon\mathcal O}\\
\lambda_{\sigma\sigma\mathcal O}\lambda_{\epsilon\epsilon\mathcal O}&
\lambda_{\epsilon\epsilon\mathcal O}^2
\end{pmatrix}
\succeq0,
\qquad \operatorname{rank}M_{\mathcal O}=1
}
\]
for a non-degenerate primary and real OPE coefficients. A degenerate primary subspace gives a sum of such outer products and remains PSD.

This is exactly the species-space matrix obtained by projecting the pair-state Gram kernel onto one even primary. It explains why a mixed-correlator functional must control a \(2\times2\) PSD matrix (equivalently, its diagonal entries and determinant), not merely the sign of the mixed correlator.

## 4. Consequence for the crossing project

The minimal four-point system is:
- \(\langle\sigma\sigma\sigma\sigma\rangle\);
- \(\langle\sigma\sigma\epsilon\epsilon\rangle\);
- \(\langle\epsilon\epsilon\epsilon\epsilon\rangle\);
- the crossed representation \(\langle\sigma\epsilon\sigma\epsilon\rangle\).

The first three form the even-pair Gram block; the fourth is the odd-pair channel required by crossing. The non-collinear configuration map in 05-noncollinear-coverage.md supplies all Euclidean \((u,v)\) points for this relation.

Next, write the complete finite Gram matrix for a chosen set of \((\rho,c)\) configurations, including the exact kinematic prefactors above. Then compare its PSD constraints with the \(2\times2\) even-sector matrices in Reehorst's mixed-correlator certificate framework. This is the point where the Gram and certified-functional approaches can be made mathematically commensurate.
