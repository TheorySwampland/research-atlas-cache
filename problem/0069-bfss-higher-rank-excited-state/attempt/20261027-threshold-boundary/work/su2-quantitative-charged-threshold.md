# A finite-Gauss-defect inequality and a quantitative charged SU(2) threshold

Date: 2026-10-28. Quantitative charged-gap continuation after `597cef09ec054bf2f4c512d5fc1894035082e8be`.

**Status:** new analytic estimates in the original normalization. The charged-child lower limit previously obtained by a semiclassical measure is replaced by a finite-scale estimate. No large-rank limit, child singlet substitution, independent audit, or parent eigenstate is claimed. The local parent consequence is in [the quantitative fast gap](su3-quantitative-sharp-fast-gap.md).

## 1. Result with a finite charge budget

Write the full ambient child Hamiltonian, including all child color representations, as

\[
h=-\tfrac12\Delta_B+U(B)+V_F(B),\qquad
U(B)=\sum_{i<j}|B_i\times B_j|^2,
\qquad \|V_F(B)\|\le8\sqrt3|B|.
\tag{1}
\]

The ambient closed nonnegative form is the average of all sixteen squared child supercharges. It is not an individual charged-supercharge square. Let e_2(mu,tau) be its bottom in a nonempty ordinary Spin(9) type mu and color spin tau, with the trace-metric gauge Casimir 2 tau(tau+1). Define

\[
F(u_1,u_2,u_3)=\inf_{q_i>0}
\left\{\frac12\sum_{i=1}^3u_i^2/q_i+\sum_{i<j}q_iq_j\right\},
\tag{2}
\]

with its natural zero-weight boundary convention.

Fix c>0, M>=c and E_0>0. For k sufficiently large, suppose

\[
\mu_2\ge ck,\qquad \mu_1\le Mk,
\qquad e=e_2(\mu,\tau)\le E_0k^{4/3}.
\tag{3}
\]

Then there are the explicit constants C and C_G below, independent of k, tau, multiplicity and magnetic component, for which

\[
\boxed{e\ge k^{4/3}F(\mu_1/k,\mu_2/k,\mu_3/k)
-Ck^{5/6}-C_G\tau(\tau+1)k^{-2/3}.}
\tag{4}
\]

The fourth ordinary weight is not set to zero at finite k. It remains in the full angular variance calculation. Equation (4) is uniform on a compact positive-second-weight cone and includes arbitrary charged output. If its last term is large, it remains a valid but weaker bound.

This result has two ingredients not supplied by the qualitative limiting argument: a classical inequality with the **actual Gauss error retained**, and exact Gaussian phase-space moment identities. No unknown convergence modulus of a defect measure occurs.

## 2. A robust classical angular minimum, without imposing Gauss law

Let X,P be real 9 by 3 matrices, write Q=X^tX, S=X^tP and L=XP^t-PX^t, and let l_1>=l_2>=l_3>=0 be the skew singular parameters of L. Set

\[
A=(S-S^t)/2,\qquad g^2=\|A\|_F^2,
\qquad \mathcal G_a=\sqrt2\sum_i\varepsilon_{abc}X_i^bP_i^c.
\]

Thus \(|\mathcal G|^2=4g^2\) in the original trace normalization. For l_2>0,

\[
\boxed{\tfrac12|P|^2+U(X)
\ge\left(1-\frac{|\mathcal G|^2}{4(l_2^2+l_3^2)}\right)_+^{2/3}
F(l_1,l_2,l_3).}
\tag{5}
\]

If l_2=0, the right side is defined to be zero, since F(l_1,0,0)=0. This is an all-configuration estimate, not an estimate in a chosen rotating ansatz.

To prove it, diagonalize Q with q_1>=q_2>=q_3>=0 and write the columns as x_i,p_i. For I_a={a,...,3}, the rank-two approximation of each x_i wedge p_i gives

\[
\sum_{i=a}^3l_i^2\le
\tfrac12\left\|\sum_{i=a}^3x_i\wedge p_i\right\|_F^2
=\sum_{i=a}^3q_i|p_i|^2-\operatorname{Tr}S_{I_a,I_a}^2
\le\sum_{i=a}^3q_i|p_i|^2+\|A_{I_a,I_a}\|_F^2.
\tag{6}
\]

The error at a=3 is exactly zero, because an antisymmetric one by one matrix is zero. Multiply (6) by q_1^{-1}, q_2^{-1}-q_1^{-1}, q_3^{-1}-q_2^{-1}, respectively. Telescoping and \(\|A_{I_2,I_2}\|\le\|A\|\) give

\[
|P|^2\ge\sum_i l_i^2/q_i-g^2/q_2.
\tag{7}
\]

Independently the a=2 inequality gives

\[
l_2^2+l_3^2\le q_2|P|^2+g^2.
\tag{8}
\]

When g^2<l_2^2+l_3^2, substitute (8) into (7) to obtain

\[
|P|^2\ge\left(1-\frac{g^2}{l_2^2+l_3^2}\right)
\sum_i l_i^2/q_i.
\]

Minimizing the resulting kinetic-plus-quartic expression over q proves (5): multiplying all kinetic coefficients by theta multiplies the minimum by theta^(2/3). If g^2 is larger, nonnegativity proves (5).

For rank two, l_3=0 and the same telescoping is applied only to active columns; discarded momentum components have nonnegative norm. Their possible contributions to A are kept in the upper error budget. Rank one has l_2=0. Thus no inverse of q_3 or hidden full-rank assumption remains in (5). In particular, the dangerous small third covariance eigenvalue has **not** been used to divide the color error.

The exact zero-Gauss minimum F and its attainment by paired columns are established in the pinned [SU(2) classical note](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-classical-minimum.md). The new content of (5) is quantitative stability away from Gauss zero.

## 3. Uniform eigenfunction moments at the semiclassical scale

Put a_0=16 sqrt(2)-2. The established [ambient angular coercivity](su3-angular-fast-gap.md), equation (8) and its preceding form estimate, gives

\[
q_h[v]\ge\tfrac14\|\nabla_Bv\|^2+
\sqrt{3/8}(\mu_2-a_0)\int|B||v|^2.
\tag{9}
\]

For mu_2>a_0 this also makes each ordinary isotypic part compact, and its reducing color sector compact. Consequently a lowest eigenvector used in (3) exists. Choose it to be an ordinary highest-weight vector, without changing its energy or color Casimir.

Set hbar=1/k and B=k^(1/3)Y. The scaled operator is

\[
P_{\hbar}=-\tfrac12\hbar^2\Delta_Y+U(Y)+\hbar V_F(Y),
\qquad P_{\hbar}u=\mathcal E u,
\quad \mathcal E=e/k^{4/3}\le E_0.
\tag{10}
\]

For k>=max(1,2a_0/c), define

\[
b=\tfrac12\sqrt{3/8}\,c,\quad
M_1=E_0/b,\quad
M_2=(1+E_0/b)^2+(8b)^{-1},\quad P_2=4E_0.
\tag{11}
\]

Then

\[
\langle|Y|\rangle\le M_1,\qquad
\langle|Y|^2\rangle\le M_2,\qquad
\|\hbar\nabla u\|^2\le P_2.
\tag{12}
\]

The first and third statements are (9) after scaling. For the second, use the exact eigenfunction localization identity with bounded increasing approximations to (1+|Y|^2)^(1/4). Its scalar current is hbar squared times the gradient square divided by two. The argument of [mixed-Yukawa transfer](su3-mixed-yukawa-energy-transfer.md), Section 3, gives

\[
\langle1+|Y|^2\rangle\le(1+E_0/b)^2+\hbar^2/(8b),
\]

which implies (12). These are evaluated moment bounds on the actual eigenvector, not unevaluated Schwartz constants. Higher polynomial domains needed for intermediate identities follow from radial localization and the polynomial eigen-equation, as in Section 5 of that same note. Alternatively all identities below can be passed from radial core approximants using their closed quadratic forms.

## 4. Positive phase-space probability and exact moment formula

Use standard normalized coherent states in dimension D=27,

\[
\varphi_{y,p}^{\hbar}(z)=(\pi\hbar)^{-D/4}
\exp[-|z-y|^2/(2\hbar)+ip\cdot(z-y)/\hbar],
\]

and let dH_u(y,p)=(2 pi hbar)^(-D) times the squared norm of their inner product with u, summed over the complete finite fermionic fiber. The coherent-state resolution of identity makes H_u a probability measure. No compact cutoff or limiting extraction is used.

For a polynomial a of degree at most four, Gaussian convolution gives exactly

\[
\int a\,dH_u=
\langle u,\operatorname{Op}_{\hbar}^{W}
(a+\hbar\Delta_{y,p}a/4+\hbar^2\Delta_{y,p}^2a/32)u\rangle.
\tag{13}
\]

This follows directly by integrating the Gaussian kernel of the coherent projector; the heat series terminates. The general Weyl/anti-Wick background is Keller--Lasser, [arXiv:1207.7211v2, Section 2.2](https://arxiv.org/html/1207.7211#S2.SS2). Only the polynomial identity (13), derived here, is required; no dynamical Egorov theorem or numerical approximation is imported.

A useful exact special case is a real skew D by D matrix A, g_A=y^t A p, and a real scalar t. Write G_A=Op^W(g_A). Then

\[
\boxed{\int(g_A-t)^2dH_u
=\|(G_A-t)u\|^2+
\frac\hbar2\bigl(\|Ay\,u\|^2+\|A\hbar D_Yu\|^2\bigr)
+\frac{\hbar^2}{2}\|A\|_F^2.}
\tag{14}
\]

Indeed, Delta g_A=0, Delta g_A squared=2(|Ay| squared+|Ap| squared), and Delta squared g_A squared=8||A||_F squared. The quadratic Weyl product gives Op^W(g_A squared)=G_A squared+hbar squared||A||_F squared/4. These two contributions to the constant in (14) are both retained.

Let L(y,p)=yp^t-py^t and let L_mu have the four canonical angular blocks mu_i/k. Use the component norm |L|_a squared=sum_(i<j)L_ij squared, which is half its Frobenius square. The highest-weight and Casimir identities give

\[
\sum_{i<j}\|(\hbar J_{ij}-(L_\mu)_{ij})u\|^2
=\hbar^2(7\mu_1+5\mu_2+3\mu_3+\mu_4).
\]

The fixed full fermionic rotation Casimir is at most 78, as in the inherited angular estimate. Removing it by the two-term square inequality bounds the orbital expression by 32M hbar+156 hbar squared. For the 36 spatial rotation matrices on three color copies,

\[
\sum A^tA=8I_{27},\qquad \sum\|A\|_F^2=216.
\]

Thus (14) proves

\[
\boxed{\int|L-L_\mu|_a^2dH_u\le A_L/k,
\quad A_L=32M+4(P_2+M_2)+264.}
\tag{15}
\]

For gauge rotations, the trace-metric color matrices on nine spatial copies satisfy sum A^tA=4I and sum||A||_F squared=108. A convenient nonsharp fermionic gauge-Casimir bound is 384I: each of the sixteen color-Clifford triples contributes 3/2, and the square inequality for their sum costs a factor sixteen. Removing this finite matrix part from the actual gauge Casimir 2 tau(tau+1), then applying (14), gives

\[
\boxed{\int|\mathcal G|^2dH_u\le
\frac{A_G}{k}+\frac{4\tau(\tau+1)}{k^2},
\quad A_G=2(P_2+M_2)+822.}
\tag{16}
\]

The finite color error is not set to zero and no charge sector is deleted.

Finally Delta U=32|Y| squared and Delta squared U=1728. Equation (13) gives the exact bosonic energy relation

\[
\int H_B\,dH_u=
\mathcal E-\hbar\langle V_F(Y)\rangle+
\hbar(27/4+8\langle|Y|^2\rangle)+54\hbar^2.
\]

Consequently

\[
\boxed{\mathcal E\ge\int H_B\,dH_u-A_E/k,
\quad A_E=8\sqrt3 M_1+27/4+8M_2+54.}
\tag{17}
\]

All 48 child Majoranas and any spectator remain in these identities.

## 5. Convert moment control into the finite energy estimate

Let u_i=mu_i/k for i=1,2,3, eta=min(1,c/2), and

\[
\overline F=9(M+1)^{4/3},\qquad L_F=12\overline F/c.
\tag{18}
\]

The deliberately loose constant overline F bounds F whenever its largest coordinate is at most M+1. On the region with second coordinate at least c/2, F is L_F-Lipschitz in Euclidean norm, including a zero third coordinate and repeated weights.

Here is an elementary justification. At its minimizing radii, q_2>=c squared/(8 overline F), q_1q_2<=overline F and hence q_1<=8 overline F squared/c squared. For a positive angular coordinate, the stationary equation gives partial_i F=sqrt(2 sum_(j!=i)q_j), bounded uniformly by 2 sqrt(q_1). The same finite one-sided limit holds when the third coordinate vanishes. Sorting is unnecessary along a segment between two ordered triples. These bounds prove (18), with room in its constant. Existence and the boundary optimizer follow directly from the convex problem (2).

At a phase point put d_L=|L-L_mu|_a. The Hermitian eigenvalue inequality applied to iL implies

\[
\sum_{i=1}^3(l_i-u_i)^2\le d_L^2.
\tag{19}
\]

It follows, for example, by expanding the Frobenius distance in eigenbases and using the doubly stochastic squared-overlap matrix; ordering maximizes the trace pairing. Both skew singular signs occur, canceling the factor two. The possible fourth target coordinate only increases the right side.

On d_L<=eta, l_2>=c/2 and l_1<=M+1. Since (1-z)_+^(2/3)>=1-z for z>=0, the robust classical bound (5) gives

\[
H_B\ge F(u)-L_Fd_L-\frac{\overline F}{c^2}|\mathcal G|^2.
\tag{20}
\]

On the complement use H_B>=0 and its probability at most A_L/(k eta squared). Integrating (20), using Cauchy--Schwarz, (15)--(17), proves

\[
\mathcal E\ge F(u)-L_F\sqrt{A_L/k}
-\frac1k\left(\frac{\overline F A_L}{\eta^2}
+\frac{\overline F A_G}{c^2}+A_E\right)
-\frac{4\overline F}{c^2}\frac{\tau(\tau+1)}{k^2}.
\tag{21}
\]

In particular (4) holds with

\[
\boxed{C=L_F\sqrt{A_L}+\overline F A_L/\eta^2
+\overline F A_G/c^2+A_E,
\qquad C_G=4\overline F/c^2.}
\tag{22}
\]

This gives actual finite constants, rather than a compactness contradiction. The exponent 5/6 is not claimed optimal: it comes from the square root of the finite angular variance.

## 6. Uniformity when the child labels are not bounded in advance

For an energy ceiling E_0 k^(4/3) and mu_2>=ck, the angular kinetic inequality and (12) imply

\[
\frac{(\sqrt{C_2(\mu)}-\sqrt{78})_+^2}{k^2}
\le P_2 M_1^2.
\]

Here Jensen gives <|Y|^(-2)>>>=(<|Y|>)^(-2). Since C_2(mu)>=mu_1 squared, every relevant sector satisfies

\[
\boxed{\mu_1/k\le2E_0^{3/2}/b+\sqrt{78}.}
\tag{23}
\]

Thus the companion can choose this explicit M before taking an infimum over all child types. Sectors above the chosen energy ceiling need no semiclassical estimate; their energy is already higher than the comparator. This is how (4) controls the complete collection of low-energy charged channels, not a finite preselected list.

## Boundary

The result improves the preceding charged lower limit to an effective algebraic error and retains finite gauge charge quantitatively. It does not compare individual neighboring eigenvalues, bound a small spectral denominator, or prove a parent eigenstate. The input ambient coercivity and finite Clifford rotation bound are inherited and stated explicitly. The new classical estimate, Gaussian moment identities, finite-error integration and charge scaling are derived in full here. No numerical example, new spectral diagonalization, independent audit, machine verification, or unavailable subagent execution was performed.
