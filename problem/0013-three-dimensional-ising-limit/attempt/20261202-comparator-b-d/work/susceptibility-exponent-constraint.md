# Susceptibility exponents constrain the Coulomb branch

**Status:** Exact critical two-point estimate, with conditional implications for comparator D and E. No exponent is determined.

Set \(\ell=\liminf_{R\to\infty}\log\chi_R/\log R\), \(u=\limsup_{R\to\infty}\log\chi_R/\log R\). Then
\[
 \tfrac32\le u\le 2,\qquad \ell\ge \frac{2u}{2u-1}.
\]
In particular, if the uniform \(4/3\) floor is logarithmically sharp, the upper exponent equals 2. If the upper exponent equals \(3/2\), the logarithmic exponent exists.

## Proof

Use the [critical axial inequality (1.13)](https://arxiv.org/html/2404.05700v2#S1.SS1) and the MMS estimates from the [nonsummable tangent selector](nonsummable-tangent.md). Write \(g(k)=G(ke_1)\). If \(\chi_s\le A s^b\) for all \(s\ge1\) with \(b>1\), then
\[
 g(k)\lesssim \min\{A k^{b-3},\chi_R k^{-3}\},\qquad 1\le k\le 4R.
\]
Here \(\chi_{4R}\lesssim\chi_R\). Take \(s=(\chi_R/A)^{1/b}\). For large \(R\) it is at least 1 by the every-scale floor, and \(s\le R\). The weighted axial sum for \(1\le k\le s\) costs \(O_b(A s^{b-1})\); its tail up to \(4R\) costs \(O(\chi_R/s)\). Thus the sum including \(k=0\) is at most \(C_b A^{1/b}\chi_R^{1-1/b}\). Since \(s\le R\), this also bounds \(\chi_{4R}/R\) up to constants. Substituting the bracket bound and \(g(R)\lesssim\chi_R/R^3\) in (1.13) proves
\[
 1\lesssim_b A^{1/b}\chi_R^{2-1/b}/R^2.
\]
Use every \(b>u\), increasing \(A\) over the finite early range and taking \(b\downarrow u\). The bounds on \(u\) are the retained susceptibility amplitude and the infrared estimate.

## Where the axial weight is paid at a low-amplitude scale

Set \(q_R=\chi_R/R^{3/2}\). If \(q_R\) is below a sufficiently small fixed constant, the term \(g(R)\chi_{4R}\lesssim q_R^2\) cannot supply the positive lower bound in (1.13). Since \(g(R)\lesssim\chi_R/R^3\), the axial sum must be at least \(cR^2/\chi_R\). The part below \(aR^2/\chi_R\) costs at most \(C(1+aR^2/\chi_R)\) by infrared. For this deduction the constants can be chosen uniformly: first take \(a\) small, then require \(q_R\) small and \(R\) large so the fixed constant is negligible. The part above \(B\chi_R^2/R^2\), if nonempty, costs at most \(C R^2/(B\chi_R)\) by MMS. Taking \(B\) large leaves a positive fraction in the intermediate window. On a shell \([s/2,s]\) in the window, the weighted sum costs at most \(C\sqrt{s}q_s\) by MMS, where \(q_s=\chi_s/s^{3/2}\) with integer radii. Partition the window starting from its upper end, rounding dyadic radii; the sum of the square roots of the shell radii is at most \(C\chi_R/R\). Therefore some shell scale, within constant factors of both cutoffs, has
\[
 a'R^2/\chi_R\le s\le B'\chi_R^2/R^2,qquad q_s\gtrsim q_R^{-2}.
\]
In particular, along radii with \(\chi_R=R^{4/3+o(1)}\), this finds earlier radii \(s=R^{2/3+o(1)}\) with \(\chi_s=s^{2+o(1)}\). It localizes the same endpoint mechanism rather than just forcing a limsup.

## Implication for the comparator

If \(\ell=4/3\), the [saturation criterion](certificates.md#d-two-ways-to-qualify-for-coulomb-saturation) at \(u=2\) produces an actual Coulomb Gaussian OS tangent, giving D with \(\Delta=1/2\). It gives E as well: each separated Wick kernel is a sum of products in which each insertion appears exactly once. For inversion \(I(x)=x/|x|^2\), each covariance pair acquires the factor \(|x||y|\), precisely \(\Omega_I(x)^{-1/2}\Omega_I(y)^{-1/2}\). The same transformation law holds for similarities. This uses the comparator's weaker wording, which permits a Gaussian tangent at \(\Delta=1/2\), not the original interacting Ising target. Conversely, excluding this Coulomb route by a uniform upper exponent strictly below 2 would automatically force a strict improvement of the lower logarithmic exponent above \(4/3\).

No endpoint equality is known here. The estimate does not prove scale covariance in the interior or provide the missing non-Gaussian witness for B.
