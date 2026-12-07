# Exact magnetic contacts and the remaining native bulk term

The [compact shear identity](compact-shear-source-contact.md) contains both a dressed source contact and a remaining bulk response. Normalize the one-spin integration-by-parts factor by its **conditional** variance instead of a fitted constant. This pays the source contact in every magnetic order on the original critical field, including overlapping windows. The cost is an explicit bulk polynomial. A highest-degree coefficient shows why the resulting exact lattice contact cannot itself be a pointwise lattice divergence.

## Pay the contact before constructing the flux

Put \(d_x=\sigma_{x-e_1}-\sigma_{x+e_1}\), \(m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)\), and
\[
 L_x=d_x\frac{\sigma_x-m_x}{1-m_x^2}.
\]
For any observable written as \(A+\sigma_x B\) with \(A,B\) independent of the coordinate \(\sigma_x\),
\[
 \mathbb E[L_x(A+\sigma_x B)\mid \sigma_{\ne x}]=d_x B.                 \tag{1}
\]
This uses the exact original one-site conditional law and bounded positive \(1-m_x^2\), not Gaussian factorization. Let \(X_a(f)=A_R^{-1}\sum_x f(ax)\sigma_x\) with \(R=a^{-1}\) and \(A_R^2=R^3\chi_R\). For any fixed compact smooth \(h\) and any fixed magnetic probes \(f_i\), write \(F_i=X_a(f_i)\). Expansion with respect to \(\sigma_x\) and (1) give
\[
 \frac1{2a}\sum_x h(ax)\mathbb E[L_x\prod_i F_i]
   =\sum_i\mathbb E\!\left[X_a\!\left(D_a(h f_i)\right)
                          \prod_{j\ne i}F_j\right]+O(R/\chi_R),       \tag{2}
\]
where \(D_a q(z)=[q(z+ae_1)-q(z-ae_1)]/(2a)\). Indeed the term using exactly the \(i\)-th spin at \(x\) gives \(f_i(ax)d_x/A_R\) times the other probes with \(x\) omitted. In the full spin expansion only odd numbers of spin insertions at \(x\) survive (1). The difference between the single insertions with omissions and the single insertions with unmodified other probes, plus the higher odd terms, has at least two factors \(A_R^{-1}\). Uniform fixed-order moments for \(F_j\) and their one-site omissions bound its expectation by \(C A_R^{-2}\) per site. The compact sum and the factor \(a^{-1}\) cost \(O(R^4)\). Finally, shifting the two lattice terms of \(d_x\) onto \(h f_i\) gives exactly \(D_a\) with the displayed sign. For pairwise disjoint probes the collision error is identically zero.

The critical bound \(\chi_R\gtrsim R^{4/3}\) (cited with its use in the [susceptibility constraint](susceptibility-exponent-constraint.md)) makes the error tend to zero. Thus (2) converges on any actual magnetic moment tangent to \(\sum_i\mathbb E[\Phi(\partial_1(h f_i))\prod_{j\ne i}\Phi(f_j)]\). Taking \(h\) constant on each buffered source support gives precisely the relative translation contact. This proves the contact using only the magnetic field and does not require any stress-tensor limit.

## Which bulk polynomial still has to disappear

When \(d_x\ne0\), the two longitudinal neighbors cancel in the local field. Write \(c_1,\ldots,c_4\) for the transverse spin values, \(C=\cosh(2\beta_c)\), \(S=\sinh(2\beta_c)\), and \(e_j(c)\) for the elementary square-free polynomial of degree \(j\). Expanding the products \(\prod_i(C\pm S c_i)\) gives the exact identity
\[
\begin{split}
 L_x &= \tfrac12(1+C^4)d_x\sigma_x-\tfrac12 C^3 S\,d_x e_1(c)+B_x,\\
 B_x &= \tfrac12 C^2 S^2\, d_x\sigma_x e_2(c)
        -\tfrac12 C S^3\,d_x e_3(c)
        +\tfrac12 S^4\,d_x\sigma_x e_4(c).                            \tag{3}
\end{split}
\]
It also holds on \(d_x=0\). The calculation is \(L_x=d_x[\sigma_x\cosh^2(\beta_c\sum c_i)-\tfrac12\sinh(2\beta_c\sum c_i)]\). Both bilinear terms are the exact lattice divergences already identified in the compact shear identity. They can be supplemented by the bilinear contractions of \(B_x\): Wick-expand the remaining transverse and central slots in the actual zero-field law, leaving the longitudinal difference as a separate slot. Every contraction of \(d_x\) with the central or a transverse spin vanishes by the longitudinal reflection. The surviving bilinear terms have the form \(d_x\sigma_x\) and \(d_x\sum_i c_i\), the latter with common coefficient by the transverse symmetries. They too can be absorbed into the same explicit bond flux. This yields an improved bounded-range flux with **no additional source-contact cumulants**. The only still needed estimate at this point is the signed mixed response of the remaining Wick degrees four and six, summed against \(h/(2a)\). If it is \(o(1)\), the improved closed flux matches the continuum magnetic Ward value with the normalization in (2).

## Why the normalized contact is not an exact lattice divergence

On any periodic torus with side lengths at least seven, the total \(\sum_x L_x\) is not identically zero as a polynomial in the spins. Only the last term of (3) contributes a degree-six Walsh coefficient. Its two shapes each have a center, all four transverse neighbors, and precisely one longitudinal neighbor. As ordered along the first axis, one shape has layer occupations \((5,1)\), the other \((1,5)\). They cannot be horizontal translates: the two occupied first-axis layers are adjacent and their order along a positive unit step is fixed by translation on such a torus. Therefore their coefficients cannot cancel in the full sum, and \(S^4/2>0\). Every pointwise periodic divergence has identically zero total. This rules out an exact finite-lattice divergence with the exact all-polynomial spin contact (1). It does not show a nonvanishing continuum defect; that is a question about the signed response of these local shapes in the original critical measure.
