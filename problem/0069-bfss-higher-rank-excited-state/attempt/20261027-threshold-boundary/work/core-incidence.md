# Exact core spectral coefficient for the SU(2) ground tail

Date: 2026-10-27. Status: a new analytic deduction from the specified inherited physical estimates, with no new numerical evaluation. The deduction has not undergone a separate independent review. It does not establish a positive eigenvalue of the full higher-rank Hamiltonian.

The new result evaluates the coefficient of the nonrapid ground-derived expanding-core Dirichlet level. In the inherited normalization, with normalized slow angular contraction, it is exactly

\[
\boxed{\quad
L^{11}\lambda_d(L)=\frac{11}{2}\|\mathsf A\|^2+O_\delta(L^{-\delta}),
\qquad 0<\delta<\tfrac12,\quad d=\dim\ker H_2>0.
\quad}
\tag{1}
\]

Here \(\mathsf A:\ker H_2\to\mathbb C\) is the actual scalar \(r^{-9}\) tail map and \(\lambda_d(L)\) is the last of the \(d\) ground-derived physical Dirichlet levels. Under the supplied unique-threshold-state theorem, \(d=1\), so (1) concerns the lowest Dirichlet eigenvalue. No assumption that \(\mathsf A\ne0\) is made. When \(\mathsf A=0\), the inherited rapid-cluster theorem gives a stronger superpolynomial upper bound.

The constant follows from two actual physical trial fields: a truncated ground state and a truncated global growing solution with its exact nonzero source retained. It does not follow by replacing the physical Hamiltonian with a scalar radial model.

## Source and precise inherited input

All source links in this note are pinned to `TheorySwampland/bfss-matrix-model` commit `104716666422a5bb310d009b335baf713fea58a5`. The relevant unit is `research/bfss-higher-rank-excited-states`.

1. [Ground force valley response](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-ground-force-valley-response.md), (VR13)–(VR14), gives the actual ground amplitude and the rapid bootstrap when it vanishes.
2. [Ground tail core obstruction](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-ground-tail-core-obstruction.md), (CO5)–(CO8), (CO11), (CO13), and (CO15)–(CO17), gives the full growing field, its compact-source correction, and the exact physical multiplier normalization.
3. [Rapid ground Dirichlet cluster](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-rapid-ground-dirichlet-cluster.md), (DC4), (DC7)–(DC8), and (DC15), gives weighted coercivity, uniform ground tails, and the expanding-core spectral cluster.
4. The optional critical-endpoint refinement at the end uses [zero free resolvent](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-zero-free-resolvent.md), (2), [physical zero resolvent](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-zero-resolvent.md), (8), (10), (12), and (18), and [zero core inversion](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-zero-core-inversion.md), (19)–(25).

These are substantive inherited hypotheses about the actual BFSS maps. This note derives a new consequence of those hypotheses; it does not independently reprove their complete earlier construction. The main result (1) does not depend on the optional critical-endpoint refinement.

Write \(H=H_2\), \(G=\mathbf1_{\{0\}}(H)\), \(\mathscr G=\operatorname{Ran}G\), and use the actual gauge-singlet physical charge form

\[
q[u,v]=\frac1{16}\sum_{\alpha=1}^{16}
\langle Q_\alpha u,Q_\alpha v\rangle,
\qquad q[u]=q[u,u].
\tag{2}
\]

Inner products are antilinear in the first entry. No fast-occupation or boundary-angular truncation is made.

Let \(\varrho=r_{\rm ext}\) be the same smooth proper physical radius as in the cited core construction. It is comparable to \(\langle X\rangle\), has bounded gradient, and agrees with the principal slow radius \(r\) on the entire support of the compact physical scalar-section kernel. The actual core and its eigenvalues are

\[
\Omega_L=\{\varrho<L\},\qquad
H_{L,D}=H\text{ with its physical Dirichlet charge form on }\Omega_L,
\qquad
0<\lambda_1(L)\le\lambda_2(L)\le\cdots.
\tag{3}
\]

The boundary is the full proper-radius interface in the unreduced Cartesian configuration space, with gauge invariance imposed. It is not a side wall of a selected valley tube. Dirichlet vectors and spectral projections are extended by zero when viewed in the global Hilbert space.

The actual isometry \(J\) includes the physical density, fast vacuum, and compact fast cutoff. It commutes with multiplication by proper radial functions. Fix the inherited angular normalization

\[
\|\Xi\|_{L^2(S^8)}=1,\qquad -\Delta_{S^8}\Xi=18\Xi,
\qquad K=-\tfrac12\Delta_{\mathbb R^9}.
\tag{4}
\]

For every \(0<\delta<1/2\), the full ground vector has an exterior decomposition

\[
g=J\bigl((\mathsf Ag)r^{-9}\Xi\bigr)+e_g,
\qquad
\|\varrho^{9/2+\delta}e_g\|\le C_\delta\|g\|,
\quad g\in\mathscr G.
\tag{5}
\]

A fixed exterior cutoff is understood on the displayed leading term. The remainder in (5) contains the retained error and the entire fast complementary field. The estimate is uniform on the finite-dimensional ground space. Its ingredients are retained remainder weights below five and complementary weights below six, rather than an assertion about the Gaussian coefficient alone.

The inherited global growing field is

\[
\widehat\Phi=\Phi-H_{\rm red}^{-1}(1-G)T,
\qquad T=H\Phi\in C_c^\infty\text{ in the physical singlet sector},
\tag{6}
\]

and obeys, distributionally on the whole physical space,

\[
\boxed{
H\widehat\Phi=-\frac{11}{2}a,\qquad
a=\mathsf A^*1=-\frac2{11}GT.
}
\tag{7}
\]

Its exterior leading coefficient is one:

\[
\widehat\Phi=J(r^2\Xi)+e_+,
\qquad
\|\varrho^{-13/2+\delta}e_+\|<\infty,
\qquad 0<\delta<\tfrac12.
\tag{8}
\]

The complete complementary reconstruction is in this remainder. The correction in (6) is in ordinary \(L^2\), so it preserves (8). The source in (7) is generally nonzero; dropping it would erase the quantity being computed.

The exact scalar radial normalization used below follows from (CO11):

\[
J^*[H,\theta(\varrho)]J=[K,\theta(r)].
\tag{9}
\]

Taking a second commutator with the same multiplier gives

\[
J^*|\nabla\theta(\varrho)|^2J=|\theta'(r)|^2I.
\tag{10}
\]

Thus the leading scalar contribution has radial measure \(r^8dr\) and the kinetic coefficient \(1/2\), without an unaccounted density, gauge-volume, or fermionic multiplicity. Equation (10) extends to the piecewise smooth radial multipliers below by Lipschitz approximation. Mixed terms with the full complementary field are estimated, not set to zero.

## Ground trial and the upper coefficient

Put

\[
m_L(\varrho)=\bigl(1-(\varrho/L)^{11}\bigr)_+.
\tag{11}
\]

The product \(m_Lg\) has zero trace on the full \(\partial\Omega_L\) and belongs to its Dirichlet form domain. The multiplier is continuous and Lipschitz at \(\varrho=L\); no second derivative or surface delta is used. Since every global ground vector is killed by all charges, the exact charge product rule gives

\[
q[m_Lg]=\frac12\|\,|\nabla m_L|g\|^2.
\tag{12}
\]

By (10), the leading term in (5) contributes

\[
\frac{121}{2}L^{-22}|\mathsf Ag|^2
\int^{L}r^{20}r^{-18}r^8\,dr
=\frac{11}{2}|\mathsf Ag|^2L^{-11}+O(L^{-22})\|g\|^2.
\tag{13}
\]

Changing the fixed lower integration limit changes only the displayed lower-order error. Boundedness of \(\nabla\varrho\) and (5) imply

\[
\|\,|\nabla m_L|e_g\|^2
\le C_\delta L^{-22}L^{20-(9+2\delta)}\|g\|^2
=C_\delta L^{-11-2\delta}\|g\|^2.
\tag{14}
\]

Cauchy–Schwarz bounds both mixed terms by \(C_\delta L^{-11-\delta}\|g\|^2\). Consequently, uniformly on \(\mathscr G\),

\[
q[m_Lg]=\frac{11}{2}|\mathsf Ag|^2L^{-11}
 +O_\delta(L^{-11-\delta})\|g\|^2.
\tag{15}
\]

The inherited ground tail bound \(\|\mathbf1_{\{\varrho>t\}}g\|^2\le Ct^{-9}\|g\|^2\) gives the cutoff Gram estimate

\[
\big|\|m_Lg\|^2-\|g\|^2\big|\le CL^{-9}\|g\|^2.
\tag{16}
\]

For example, integrate the tail bound to obtain \(\int_{\varrho<L}\varrho^{11}|g|^2\le C L^2\|g\|^2\), and use \(1-m_L^2\le2(\varrho/L)^{11}\) inside the core. Thus \(m_L\mathscr G\) is a \(d\)-dimensional trial space for large \(L\), and min–max gives

\[
\lambda_d(L)\le\frac{11}{2}\|\mathsf A\|^2L^{-11}
 +C_\delta L^{-11-\delta}.
\tag{17}
\]

This variational upper bound alone would not identify the coefficient. The lower bound uses the actual growing field with its source.

## Growing test and its form domain

Define the continuous Lipschitz multiplier

\[
\chi_L(\varrho)=
\begin{cases}
1,&\varrho\le L,\\
(L/\varrho)^{11},&\varrho>L,
\end{cases}
\qquad w_L=\chi_L\widehat\Phi.
\tag{18}
\]

The exterior leading term of \(w_L\) is \(L^{11}J(r^{-9}\Xi)\). Equations (8) and (18) therefore imply \(w_L\in L^2\), as well as \(|\nabla\chi_L|\widehat\Phi\in L^2\). The source pairing \(\langle\chi_L^2\widehat\Phi,H\widehat\Phi\rangle\) is finite. In fact (8) implies \(\varrho^{-7}\widehat\Phi\in L^2\), and

\[
\|\chi_L^2\widehat\Phi\|\le C L^7,
\qquad
\left|\langle\chi_L^2\widehat\Phi,H\widehat\Phi\rangle\right|
\le C L^7.
\tag{19}
\]

The physical form-domain assertion follows without assuming it. Apply the exact local charge IMS identity to \(\theta_M\chi_L\widehat\Phi\), where \(\theta_M\) is a smooth outer compact cutoff. The right side consists of the source pairing in (19) and \(\frac12\|\nabla(\theta_M\chi_L)\widehat\Phi\|^2\). Terms containing \(\nabla\theta_M\) vanish as \(M\to\infty\), since \(w_L\in L^2\) and \(|\nabla\theta_M|\le C/M\). Applying the same identity to differences of outer cutoffs proves convergence in the closed physical charge form. Hence

\[
w_L\in D(q),\qquad
q[w_L]=\operatorname{Re}\langle\chi_L^2\widehat\Phi,H\widehat\Phi\rangle
 +\frac12\|\,|\nabla\chi_L|\widehat\Phi\|^2.
\tag{20}
\]

The Lipschitz join at \(L\) is legitimate in this first-order form argument. It is not an assertion that \(w_L\in D(H)\), and no unaccounted normal derivative jump is discarded.

The leading scalar contribution to the derivative term is, by (10),

\[
121L^{22}\int_L^\infty r^{-24}r^4r^8\,dr
=11L^{11}.
\tag{21}
\]

The entire remainder in (8) satisfies

\[
\|\,|\nabla\chi_L|e_+\|^2
\le C_\delta L^{22}L^{-24+(13-2\delta)}
=C_\delta L^{11-2\delta}.
\tag{22}
\]

Both mixed terms are consequently \(O_\delta(L^{11-\delta})\). Combining (19)–(22), including the source term from (7), proves

\[
\boxed{
q[w_L]=\frac{11}{2}L^{11}+O_\delta(L^{11-\delta}),
\qquad0<\delta<\tfrac12.
}
\tag{23}
\]

This is a norm estimate on the full physical charge vector. The growing field's fast remainder and its compact-core correction have both been retained. Its leading coefficient was fixed to one before the cutoff.

## Source identity and the lower coefficient

For every zero-extended \(u\in D(q_{L,D})\), locality gives

\[
\boxed{
q[u,w_L]=\langle u,H\widehat\Phi\rangle
=-\frac{11}{2}\langle u,a\rangle.
}
\tag{24}
\]

First prove (24) for physical smooth compactly supported tests in \(\Omega_L\), where \(\chi_L=1\) and \(\nabla\chi_L=0\). It then extends by Dirichlet form approximation, using \(w_L\in D(q)\) and \(a\in L^2\). This argument includes vectors whose normal derivative does not vanish on the boundary; their Dirichlet trace is the required condition. No conormal matching of \(w_L\) is imposed.

Cauchy–Schwarz for the nonnegative physical form now gives

\[
\boxed{
q[u]\ge\frac{121}{4q[w_L]}|\langle u,a\rangle|^2
=\frac{11}{2}L^{-11}\bigl(1+O_\delta(L^{-\delta})\bigr)
|\mathsf AGu|^2.
}
\tag{25}
\]

The coefficient on the right can be written as a lower bound with \(1-C_\delta L^{-\delta}\) for all sufficiently large \(L\). In particular this is a rank-one lower form estimate on the full actual Dirichlet domain, not only on the selected low spectral cluster.

## Recovering the ground component of the low cluster

This step needs only the previously proved noncritical weighted coercivity. Let \(P_d(L)\) be the projection onto the first \(d\) Dirichlet levels, extended by zero. The inherited bounds \(\lambda_d(L)\le CL^{-11}\) and \(\lambda_{d+1}(L)\ge c_sL^{-2s}\), with for example \(s=2\), separate this cluster for large \(L\).

For \(u\in\operatorname{Ran}P_d(L)\), write \(v=(1-G)u\). The inherited estimate (DC4), used at \(s=2\), yields

\[
\|\mathbf1_{\Omega_L}v\|\le C L^2q[u]^{1/2}
\le C L^{-7/2}\|u\|.
\tag{26}
\]

Outside \(\Omega_L\), \(u=0\), so \(v=-Gu\); the uniform ground tail bounds that part by \(CL^{-9/2}\|u\|\). Therefore

\[
\|(1-G)P_d(L)\|\le CL^{-7/2},\qquad
\|P_d(L)-G\|\le CL^{-7/2}.
\tag{27}
\]

The second statement uses that both projections have the same finite rank. In particular \(G:\operatorname{Ran}P_d(L)\to\mathscr G\) is bijective for large \(L\).

If \(\mathsf A\ne0\), choose the unit vector \(g_1=a/\|a\|\in\mathscr G\). Let \(\widetilde u_L\in\operatorname{Ran}P_d(L)\) be defined by \(G\widetilde u_L=g_1\). Equation (27) gives

\[
\|\widetilde u_L\|^2=1+O(L^{-7}),\qquad
|\mathsf AG(\widetilde u_L/\|\widetilde u_L\|)|^2
=\|\mathsf A\|^2\bigl(1+O(L^{-7})\bigr).
\tag{28}
\]

Since the normalized vector lies in the first \(d\) spectral levels, its form energy is at most \(\lambda_d(L)\). Equations (25) and (28) give the lower bound matching (17). This proves (1).

When \(\mathsf A=0\), every ground vector has every polynomial moment. The inherited rapid-cluster construction then gives \(\lambda_j(L)=O_M(L^{-M})\) for all \(1\le j\le d\) and every \(M>0\), so (1) also holds. When \(\mathsf A\ne0\), its scalar target gives \(\dim\ker\mathsf A=d-1\); the first \(d-1\) levels are rapid, and (1) identifies the single nonrapid level. When \(d=0\), there is no ground-derived level and formula (1) is omitted.

## Consequence under the supplied unique ground state

The supplied [threshold manuscript, Theorem 1.1](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/input/openai/threshold-bound-state/sections/01-introduction.tex) states that \(\dim\ker H_N=1\) for every fixed \(N\ge2\), with even Spin(9)-invariant kernel. The unit's [input authority rule](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/input/README.md) permits direct use of this theorem. Applying it at \(N=2\), let \(g\) be its normalized ground vector. Then

\[
\boxed{
L^{11}\lambda_1(L)
=\frac{11}{2}|\mathsf Ag|^2+O_\delta(L^{-\delta})
=\frac2{11}\|GT\|^2+O_\delta(L^{-\delta}).
}
\tag{29}
\]

The equality on the right uses the exact compact-source incidence in (7). It is an evaluated proportionality constant, not an evaluated tail amplitude. Ground uniqueness alone does not decide whether that amplitude vanishes.

If the error constant \(C_\delta\) has been made explicit, a certified finite-core eigenvalue enclosure would produce the interval

\[
\max\!\left\{0,\frac2{11}
\bigl(L^{11}\lambda_1(L)-C_\delta L^{-\delta}\bigr)\right\}
\le |\mathsf Ag|^2
\le\frac2{11}
\bigl(L^{11}\lambda_1(L)+C_\delta L^{-\delta}\bigr).
\tag{30}
\]

A strictly positive lower endpoint would certify nonzero amplitude and exclude matching of any global rapid ground tail. No such numerical enclosure or explicit remainder constant has been computed in this batch. Conversely, a small numerical value at finitely many radii does not certify \(\mathsf A=0\).

The levels in (3) are eigenvalues of expanding Dirichlet cores. Their positivity does not make them positive eigenvalues of the full unbounded BFSS Hamiltonian. Formula (29) addresses an actual remaining core observable, while the higher-rank positive-point-spectrum assertion remains unresolved.

## Separate critical endpoint refinement

The same source inputs give a useful improvement independent of the capacity argument. There is \(\epsilon_0>0\) such that

\[
\boxed{
\sup_{\substack{0<|z|<\epsilon_0\\\operatorname{Im}z\ne0}}
\|\rho^{-1}(H-z)^{-1}(1-G)\rho^{-1}\|<\infty,
\qquad\rho=\langle X\rangle.
}
\tag{31}
\]

No operator-norm continuity at zero is asserted at this critical weight. The difference between boundedness and continuity is essential.

Here are the endpoint details. In the source's slow form notation, the actual Schur remainder maps \(\mathcal X_{-1}\to\mathcal Y_{3/2}\), uniformly for the small complex energy disk; its energy difference has still stronger source weight. Embedding \(\mathcal Y_{3/2}\) into \(\mathcal Y_1\) on \(r>R\) costs \(R^{-1/2}\). The source's free estimate explicitly includes \(s=1\), so

\[
\|G_D(z)V(z)\|_{\mathcal X_{-1}\to\mathcal X_{-1}}
\le C R^{-1/2}<1.
\tag{32}
\]

Its actual fast reconstruction therefore gives the exterior physical Dirichlet inverse uniformly from \(L^2_1\) to \(L^2_{-1}\). All fast form endpoints are retained as in (10) and (18) of the source zero-resolvent note. Compact-collar ellipticity gives uniformly bounded local conormal maps for \(L^2_1\) forcing.

The compact boundary system \(\mathcal B(z)\) from (19) of the zero-core note is already norm-continuous and invertible in a disk, proved using any one fixed \(1<s_0<5/4\). The matrix \(\mathcal B(z)\) itself is unchanged when the *forcing* space is enlarged to \(L^2_1\). Its entries involve compact boundary lifts and the finite ground columns \(\Phi\), not arbitrary critical-weight source tails. Its right side \((-j_zf,\Phi^*p_zf)\) stays uniformly bounded for \(f\in L^2_1\): use the critical exterior inverse, collar ellipticity, and \(\Phi\in L^2_1\). The reconstructed solution of the shifted operator \(H+\mu G-z\) is consequently uniformly in \(L^2_{-1}\). Subtracting its explicit finite shifted-ground term proves (31). This step uses the previously established continuity of the *compact boundary system*, not a false critical-weight continuity of the full exterior inverse.

Taking \(z=-\eta\), equivalently the same negative-real resolvent family, and factoring its positive weighted bound gives

\[
\boxed{
\|\rho^{-1}(1-G)u\|^2\le Cq[u],\qquad u\in D(q).
}
\tag{33}
\]

Indeed apply the shifted positive resolvent to the ground-orthogonal component and let \(\eta\downarrow0\). This is weighted coercivity and is compatible with continuous spectrum starting at zero.

Repeating the actual-core argument with (33) replaces the previous \(s>1\) by \(s=1\). It yields

\[
\lambda_{d+1}(L)\ge cL^{-2},\qquad
\|P_d(L)-G\|\le CL^{-9/2}.
\tag{34}
\]

If \(k=\dim\ker\mathsf A<d\), the annular ground-tail lower bound in (DC9) likewise gives \(\lambda_{k+1}(L)\ge cL^{-11}\). This last exponent is also implied by (1) when the scalar amplitude has nonzero rank. The endpoint estimate does not evaluate \(k\), assert a spectral gap of the full Hamiltonian, or remove any higher-rank channel coupling.

## Remaining step

The new quantity with exact normalization is the physical finite-core number \(L^{11}\lambda_1(L)\), under the supplied uniqueness theorem. Its limit measures the actual compact-source incidence by (29), with a derived strict half-power error range. The meaningful next step is an analytic lower bound or a certified computation of this quantity with an explicit remainder budget. Another reformulation of the unknown intersection of boundary kernels would not supply that missing value.
