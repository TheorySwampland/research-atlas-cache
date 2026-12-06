# The compact Coulomb correction requires a local Hessian term

The [two compact null tests](compact-coulomb-wick-null-tests.md) cannot be repaired even by **independently** renormalizing the diagonal and off-diagonal cubic stress sectors. One additional local diagonal Hessian of a scalar bond observable repairs the Wick benchmark, with its exact coefficient determined by the nulls. Its change to the **full** original mixed response is bounded by \(O(\chi_R/R^2)\). This separates lattice improvement effects from the dynamical question about the two shear amplitudes.

## Two shear coefficients are not enough

Let \(\widehat M\) be the symmetric trace-free lattice candidate, write \(d=1/2-b\), and multiply its diagonal components by \(u\), its off-diagonal ones by \(s\). Here \(b=A_1+A_3g_\perp\) from the one-site identity has \(0<b<1/2\): \(0\le g_\perp\le3\), \(A_3<0\), \(A_1<3/8\), and \(A_1+3A_3=(\tanh4\beta_c-\tanh2\beta_c)/2>0\). In the notation of the compact null tests, after the common factor \(-\chi_R/R^2\) the new Wick form is
\[
 2sb\int \partial v:B
 + (ud-2sb)\int\sum_i\partial_i v_i B_{ii}
 + (sb-ud)\int\sum_i\partial_i v_i\,\partial_i^2P.
 \tag{1}
\]
This follows by using the separate diagonal and off-diagonal expansions before the Hessian integration by parts. The two explicit exterior tests force \(sb-ud=0\) and \(ud-2sb=0\), respectively. Hence \(u=s=0\). Independent cubic-sector scalars with no other local term cannot match a nonzero Ward response.

## A bounded-range lattice correction

Define the scalar bond average \(E(x)=\tfrac16\sum_{|e|=1}\sigma_x\sigma_{x+e}\), and the lattice second difference \(L_i E(x)=E(x+e_i)+E(x-e_i)-2E(x)\). Relative to the same smooth probe convolutions, the leading Wick part of \(E(x)\) is \(2P\). Therefore the local symmetric trace-free diagonal operator
\[
 I_{ii}(x)=\tfrac14\left[L_i E(x)-\tfrac13\sum_j L_j E(x)\right],
 \qquad I_{iq}=0\quad (i\ne q)
\]
contributes \(+\tfrac12\int\sum_i\partial_i v_i\,\partial_i^2 P\) to the bracket of (1) when contracted with the exact discrete solenoidal strain. This follows either from the second differences of the smooth Wick form or by summing \(L_i\) by parts twice. Take
\[
 u=(1/2-b)^{-1},\qquad s=(2b)^{-1},\qquad \widetilde M=u\,\widehat M_{\rm diag}+s\,\widehat M_{\rm off}+I .
\]
Then the two anisotropic brackets cancel and the remaining form is precisely \(\int\partial v:B\). Within the family of independent sector rescalings and a common multiple of \(I\), the two nulls and a choice of the nonzero isotropic normalization determine all three coefficients: in (1) put \(ud=2sb\) equal to the chosen amplitude, and choose the Hessian coefficient to cancel \(sb-ud\).

For \(K=c(-\Delta)^{-1}\) and a compact \(v\) that is constant near each magnetic source (possibly zero), integration by parts and \(\operatorname{div} v=0\) turn the improved Wick form, with its flux sign, into \(c\) times the exact buffered continuum two-point translation response. This uses \(\Delta U=-cf,\ \Delta V=-cg\), and \(\nabla U\cdot\nabla V\) drops out as a gradient upon taking \(\operatorname{div}B\). Thus the geometric coefficient in the original normalization is \(c\chi_R/R^2\), not a fitted parameter for individual source shapes. The construction addresses the compact Coulomb Wick benchmark only.

## Full effect of the Hessian counterterm in the native law

In the original two-source covariance with the Hessian part of the geometric flux, move \(L_i\) onto the smooth strain coefficients. The trace part sums to zero exactly under the centered discrete curl; the remaining strain after move is \(O(a^2)\) uniformly on a fixed region (start with \(\delta_i(v_a)_q/a\), whose derivatives are uniformly bounded). Each centered bond response is bounded by \(C\chi_R/R^3\) by the original GKS and Lebowitz inequalities. Therefore
\[
 \left|\operatorname{Cov}(\mathcal F_a(I),X_R(f)X_R(g))\right|
 \le C\,\frac{\chi_R}{R^2}.
\]
This is a bound on the complete response, including all the microscopic connected terms. The Hessian change alone is invisible to this mixed test on \(\chi_R/R^2\to0\), whereas the two independent sector rescalings need not be: the latter can modify the signed connected signal at leading order. Consequently the corrected tensor is not a replacement for the original one-site divergence identity without separately controlling the two sector responses. On a Coulomb subsequence it cleanly distinguishes a removable scalar Hessian defect from a genuine missing connected amplitude. No local stress construction, sub-Coulomb Ward proof, or separated four-point gain is asserted.
