# Explicit finite mixed Gram matrix

## 1. Pair-state overlap as a reduced correlator

Normalize the two-point functions by
\[
\langle a(x)a(0)\rangle=|x|^{-2\Delta_a},
\qquad a\in\{\sigma,\epsilon\}.
\]
For an antipodal pair state
\[
|\Psi_{aa}(r,\hat n)\rangle
=(2r)^{2\Delta_a}a(r\hat n)a(-r\hat n)|0\rangle-|0\rangle,
\]
radial reflection sends the bra insertions to \(\pm\hat n/r\), with the scalar-primary inversion factors. These factors cancel the pair-state normalizations against the standard \(x_{12}^{-2\Delta_a}x_{34}^{-2\Delta_b}\) four-point prefactor. Thus, for the reduced-correlator convention in 06-mixed-crossing-equations.md,

\[
\boxed{
\langle\Psi_{aa}(r_i,\hat n_i)|
\Psi_{bb}(r_j,\hat n_j)\rangle
=\mathcal G_{aabb}(u_{ij},v_{ij})-1.
}
\]

Here \((u_{ij},v_{ij})\) are obtained from
\[
\rho_{ij}=r_i r_j,\qquad
c_{ij}=\hat n_i\cdot\hat n_j,
\]
\[
u_{ij}=\frac{16\rho_{ij}^2}
{(1+\rho_{ij}^2-2\rho_{ij}c_{ij})^2},
\qquad
v_{ij}=\left(
\frac{1+\rho_{ij}^2+2\rho_{ij}c_{ij}}
{1+\rho_{ij}^2-2\rho_{ij}c_{ij}}
\right)^2.
\]
The subtraction by \(1\) is the vacuum subtraction in each pair state.

## 2. Block Gram matrix

Choose \(N\) configurations \(p_i=(r_i,\hat n_i)\), with \(0<r_i<1\). Index rows and columns by \((a,i)\), where \(a\in\{\sigma\sigma,\epsilon\epsilon\}\). Define
\[
\mathbb K_{(a,i),(b,j)}
=\mathcal G_{aabb}(u_{ij},v_{ij})-1.
\]
Reflection positivity gives the exact finite-dimensional constraint
\[
\boxed{\mathbb K\succeq0.}
\]

For clarity, its \(N\times N\) species blocks are
\[
\mathbb K=
\begin{pmatrix}
K_{\sigma\sigma,\sigma\sigma}&K_{\sigma\sigma,\epsilon\epsilon}\\
K_{\epsilon\epsilon,\sigma\sigma}&K_{\epsilon\epsilon,\epsilon\epsilon}
\end{pmatrix},
\]
with
\[
(K_{ab})_{ij}=\mathcal G_{aabb}(u_{ij},v_{ij})-1.
\]
Hermiticity is
\[
(K_{ab})_{ij}=\overline{(K_{ba})_{ji}}.
\]
For a real, parity-invariant CFT with real scalar OPE coefficients, these entries can be taken real.

The mixed block is not positive by itself. Positivity applies to the full \(2N\times2N\) matrix, which includes both diagonal correlators and the mixed correlator.

## 3. Crossing closure

For each \(i,j\), the mixed entry obeys
\[
\mathcal G_{\sigma\sigma\epsilon\epsilon}(u_{ij},v_{ij})
=(u_{ij})^{(\Delta_\sigma+\Delta_\epsilon)/2}
\mathcal G_{\sigma\epsilon\sigma\epsilon}
\left(u_{ij}^{-1},v_{ij}/u_{ij}\right).
\]
The diagonal species blocks obey their identical-scalar crossing equations. Thus \(\mathbb K\succeq0\) is a finite matrix inequality whose entries are linked by the exact even/odd crossing permutations.

## 4. OPE-side form

In the even OPE sector, every primary contributes a positive rank-one species matrix
\[
M_{\mathcal O}=
\begin{pmatrix}
\lambda_{\sigma\sigma\mathcal O}^2&
\lambda_{\sigma\sigma\mathcal O}\lambda_{\epsilon\epsilon\mathcal O}\\
\lambda_{\sigma\sigma\mathcal O}\lambda_{\epsilon\epsilon\mathcal O}&
\lambda_{\epsilon\epsilon\mathcal O}^2
\end{pmatrix}.
\]
The descendant radial kernels multiply this species matrix by the appropriate conformal-block/descendant Gram kernel. The odd \(\sigma\times\epsilon\) channel enters through the crossed mixed correlator and has coefficients \(\lambda_{\sigma\epsilon\mathcal O}^2\).

For a finite configuration set, the contribution of one non-degenerate even primary factorizes as
\[
\mathbb K_{\mathcal O}^{(N)}
=(\lambda_{\mathcal O}\lambda_{\mathcal O}^{T})
\otimes \mathbb K_{\mathcal O,\mathrm{conf}}^{(N)},
\qquad
\lambda_{\mathcal O}=
\begin{pmatrix}
\lambda_{\sigma\sigma\mathcal O}\\
\lambda_{\epsilon\epsilon\mathcal O}
\end{pmatrix},
\]
where \(\mathbb K_{\mathcal O,\mathrm{conf}}^{(N)}\succeq0\) is the Gram matrix of the descendant states in that conformal multiplet. Hence
\[
\mathbb K_N=\sum_{\mathcal O^+}
(\lambda_{\mathcal O}\lambda_{\mathcal O}^{T})
\otimes\mathbb K_{\mathcal O,\mathrm{conf}}^{(N)}
\]
with the sum understood in the convergent OPE sense. This is the kernel-level counterpart of the usual mixed-correlator OPE matrix decomposition.

For an isolated spin-2 primary, the \(A_2\) filter from 02-spin2-primary.md removes all descendants and leaves only the species atom
\[
M_{\mathcal O_*}=c_*
\begin{pmatrix}
\lambda_{\sigma\sigma\mathcal O_*}^2&
\lambda_{\sigma\sigma\mathcal O_*}\lambda_{\epsilon\epsilon\mathcal O_*}\\
\lambda_{\sigma\sigma\mathcal O_*}\lambda_{\epsilon\epsilon\mathcal O_*}&
\lambda_{\epsilon\epsilon\mathcal O_*}^2
\end{pmatrix}.
\]
Thus a channel-specific decoupling \(\lambda_{\sigma\sigma\mathcal O_*}=0\) appears as an atom supported only in the \(\epsilon\epsilon\) species direction. The mixed correlator alone cannot reveal this distinction; the full matrix can.

This makes the comparison with mixed-correlator functional bootstrap exact at the level of species-space positivity: both constrain the same even-sector \(2\times2\) PSD OPE matrices. The difference is the probe space:
- block/functional bootstrap uses conformal-block vectors and linear functionals;
- Gram bootstrap uses pair-state vectors at finitely many non-collinear configurations, optionally enlarged by conformal-generator descendants.

## 5. Generator-enlarged Gram matrix

Let \(p_\alpha(D,A_2)\) be a finite list of real polynomials and let \(p_i=(r_i,\hat n_i)\) be a finite configuration set. Define probe vectors
\[
|V_{a,i,\alpha}\rangle
=p_\alpha(D,A_2)|\Psi_{aa}(p_i)\rangle.
\]
Their Gram matrix
\[
\boxed{
\mathbb K^{(L)}_{(a,i,\alpha),(b,j,\beta)}
=\langle V_{a,i,\alpha}|V_{b,j,\beta}\rangle
\succeq0
}
\]
is a finite PSD constraint. Since \(D,A_2\) are built from conformal generators and Casimirs, Ward identities express each entry as a finite differential operator acting on the reduced correlator at \((u_{ij},v_{ij})\), with the kinematic prefactors fixed in 06-mixed-crossing-equations.md.

The polynomial approximants \(p_n(D,A_2)\) from 08-probe-density.md are special choices of these probes. Their \(2\times2\) species Gram submatrix approximates the isolated spin-2 OPE atom. Thus the configuration index samples the two-dimensional cross-ratio domain, while the generator index resolves conformal multiplets.

## 6. Immediate finite-dimensional experiment

The first nontrivial test should use a small configuration set with:
- at least two distinct radii, to vary \(\rho_{ij}\);
- at least three relative angles, to vary \(c_{ij}\) independently;
- both pair species \(\sigma\sigma\) and \(\epsilon\epsilon\).

Construct the full \(2N\times2N\) Gram matrix symbolically in terms of the four reduced correlators. Then add the exact crossing substitutions from 06-mixed-crossing-equations.md. Do not interpret positivity of the mixed block alone as a valid constraint.

The mathematical question is whether these non-collinear Gram constraints give a strictly stronger finite cone than the one generated by the same number of collinear configurations and the standard mixed-correlator crossing vectors. A strict cone separation would be the first concrete evidence that the Gram formulation adds usable crossing information rather than merely repackaging the usual mixed bootstrap.
