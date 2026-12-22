# Exact superspin selection for the fixed positive threshold flux

Date: 2026-10-28. Cache batch: 003. **Status:** new representation-theoretic deduction from the fixed physical-column and complete-supercharge estimates. The source estimates are inherited, not re-established. No new-rank positive eigenstate is constructed.

## Precise object and evidence

Fix a parent energy \(e>0\), a single global physical binary column \(I_{R_*}\), and a finite **complete** positive child window containing the whole SU(2) energy-\(e\) eigenspace, both fermion parities and every center Clifford component. The actual parent energy eigenspace is \(\mathscr E_e=\ker(H_3-e)\). Let \(\mathscr K_e\) be the retained finite energy-\(e\) child/center fiber, and let

\[
\mathscr T_e:\mathscr E_e\longrightarrow\mathscr K_e,\qquad
\mathscr T_e\Psi=\int_{\mathbb R^9}F_\Psi(C)\,dC
\tag{1}
\]

be the full physical source-integral flux of [threshold-aperture](threshold-aperture.md). The finite child/center force matrix, the complementary physical defect, and the inner collar current are all retained in \(F_\Psi\).

The previous [complete-charge deduction](threshold-charge-flux.md) proves, under its stated inherited estimates,

\[
\mathscr T_eQ_{3,\alpha}=q_{e,\alpha}\mathscr T_e,
\qquad \alpha=1,\ldots,16.
\tag{2}
\]

Its proof included the matrix-principal second-jet contribution and the actual collar commutator. The source's [global exterior column](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-positive-exterior-column.md) establishes rotation-equivariance of the unique proper normal foot, the canonical fast line, the radial physical response, the proper cutoffs and exact Gram. The finite spectral projector is rotation invariant because the complete eigenspace is retained. The source's [superspin route](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/superspin-route.md), especially its global superspin action, fixes the normalization of the charge Clifford factor and the Spin(9) lift. These are substantive inherited hypotheses.

## Rotation intertwining

Let \(U_3(g)\) be the physical parent Spin(9) representation, and let \(U_e(g)\) act on the retained child/center fiber. The global column obeys

\[
U_3(g) I f=I\,\bigl(U_e(g) f(g^{-1}\cdot)\bigr).
\tag{3}
\]

This holds for the *same fixed* onset \(R_*\). The reference Hamiltonian and full physical defect \(D=H_3I-Ih\) satisfy the corresponding covariance, since their child force and all scalar radial factors are invariant. Choose the center momentum cap \(\theta(p_C)\) radial and equal to one near zero, and the inner collar \(\zeta(C)\) radial. Applying the exact weak extraction equation to \(U_3(g)\Psi\), then changing variables \(C\mapsto gC\) in its complete source, yields

\[
F_{U_3(g)\Psi}(C)=U_e(g)F_\Psi(g^{-1}C),\qquad
\boxed{\mathscr T_eU_3(g)=U_e(g)\mathscr T_e.}
\tag{4}
\]

The flux is already cap independent if a nonradial cap equal to one near zero is used; the radial choice merely makes covariance transparent. No equality between physical columns at different onsets is used.

For a radial spatial cutoff \(\chi_R\), the *finite shell* source integral

\[
\mathscr T_{e,R}\Psi=
\int_{\mathbb R^9}v_\Psi(C)(-\Delta\chi_R/2)(C)\,dC
\tag{5}
\]

also intertwines the **ordinary** Spin(9) actions exactly. The inherited fifth-weight source bound gives

\[
\|\mathscr T_{e,R}-\mathscr T_e\|_{\mathscr E_e\to\mathscr K_e}
\le C R^{-1/2}.
\tag{6}
\]

This uniform operator estimate follows because the fixed column's source bound is uniform on the entire parent energy-\(e\) eigenspace, not only on one vector.

## Remove the universal positive-energy Clifford factor

Normalize the sixteen charges by \(\sqrt e\):

\[
C_\alpha=e^{-1/2}Q_{3,\alpha}|_{\mathscr E_e},
\qquad
c_\alpha=e^{-1/2}q_{e,\alpha}|_{\mathscr K_e}.
\tag{7}
\]

On either Hilbert space, \(\{C_\alpha,C_\beta\}=\{c_\alpha,c_\beta\}=2\delta_{\alpha\beta}\). The full complex Clifford algebra is \(\mathrm{Cl}_{16}(\mathbb C)\cong M_{256}(\mathbb C)\). It follows, without an assumption of finite parent multiplicity, that

\[
\mathscr E_e\simeq F\otimes\mathcal M_{3,e},\qquad
\mathscr K_e\simeq F\otimes\mathcal M_{\mathrm{tar},e},\qquad
F\cong\mathbb C^{256}.
\tag{8}
\]

The charge action is on \(F\) only. Equation (2) and the matrix-unit commutant theorem yield

\[
\boxed{\mathscr T_e=1_F\otimes B_e}
\tag{9}
\]

for a bounded multiplicity map \(B_e\).

Let \(V_F(g)\) be the fixed spin lift of the sixteen-dimensional real Spin(9) action on normalized supercharges, as constructed in the source superspin route. Its commutant action \(W=V_F^{-1}U\) gives

\[
U_3=V_F\otimes W_{3,e},\qquad
U_e=V_F\otimes W_{\mathrm{tar},e}.
\tag{10}
\]

The two normalizations use the **same** Spin(16) implementer \(V_F\), not independent choices. Combining (4), (9) and (10) proves the new exact superspin intertwiner

\[
\boxed{B_eW_{3,e}(g)=W_{\mathrm{tar},e}(g)B_e.}
\tag{11}
\]

Equivalently \(\mathscr T_e\) intertwines each actual superspin projector of the source's Haar formula. In the infinitesimal notation of that formula, the generators are \(K(F)=J(F)-B(F)\), \(B(F)=(i/4)c^tS(F)c\). Formula (11) follows at the bounded group level and does not rely on taking commutators on an unverified unbounded domain.

## The finite target superspin set

Let \(F_{\rm cen}\) denote the full 256-dimensional center spectator, with its actual Spin(9) representation

\[
F_{\rm cen}\simeq 44\oplus84\oplus128.
\tag{12}
\]

Let \(\mathcal M_{2,e}\) be the child positive-energy superspin multiplicity representation after removing its active \(F\). For the full retained child/center coefficient, the superspin target is

\[
\mathcal M_{\mathrm{tar},e}\simeq
\mathcal M_{2,e}\otimes F_{\rm cen}.
\tag{13}
\]

If an additional exact finite discrete symmetry is imposed on the coefficient, the actual target is a reducing subrepresentation of this tensor product; all exclusion statements below remain valid. The child eigenspace is finite dimensional by the inherited positive-band count, so the tensor product contains only finitely many Spin(9) irreducibles.

Write its isotypic decomposition as

\[
\mathcal M_{\mathrm{tar},e}
=\bigoplus_{\lambda\in\Sigma_e}V_\lambda\otimes\mathbb C^{m_{\lambda,e}},
\qquad |\Sigma_e|<\infty.
\tag{14}
\]

Allow an arbitrary Hilbert multiplicity for the corresponding parent decomposition. The Peter–Weyl and compact-group Schur lemmas applied to (11) give

\[
\boxed{
B_e=\bigoplus_{\lambda\in\Sigma_e}
1_{V_\lambda}\otimes B_{\lambda,e},
\qquad B_e|_{\mathcal M_{3,e}[\lambda]}=0
\quad(\lambda\notin\Sigma_e).
}
\tag{15}
\]

Thus, for every forbidden parent superspin label \(\lambda\),

\[
\boxed{
\mathscr T_eP^{\rm sup}_{3,\lambda}=0,\qquad
\|\langle C\rangle^3v_{P^{\rm sup}_{3,\lambda}\Psi}\|_2
\le C\|\Psi\|_2.
}
\tag{16}
\]

The second assertion is precisely the weight-three conclusion of the first-batch Newtonian expansion once its monopole coefficient vanishes. It concerns the **fixed low-momentum channel extraction**, not the full parent eigenvector or all omitted channels.

The singular-value statement sharpens the preceding mere 256-divisibility: within each isotypic \(\lambda\) block, every nonzero singular value of \(\mathscr T_e\) is repeated \(256\dim V_\lambda\) times the multiplicity of the corresponding singular value of \(B_{\lambda,e}\). Coincident values across different labels add these multiplicities.

There is an explicit coarse highest-weight exclusion. Write dominant Spin(9) weights in orthogonal \(B_4\) coordinates \(\lambda_1\ge\lambda_2\ge\lambda_3\ge|\lambda_4|\). Every weight of \(44\), \(84\), and \(128\) has first coordinate of absolute value at most \(2\); the largest highest first coordinate is that of the \(44\), namely \(2\). If parent superspin \(V_\lambda\) appears in \(V_\mu\otimes F_{\rm cen}\) for a child superspin \(V_\mu\), then

\[
\boxed{|\lambda_1-\mu_1|\le2.}
\tag{17}
\]

For the upper inequality, a highest vector in the product is a tensor-product weight, so \(\lambda_1\le\mu_1+2\). For the lower inequality, tensor reciprocity gives \(V_\mu\subset V_\lambda\otimes F_{\rm cen}^*\), and every dual weight also has first coordinate at most \(2\), hence \(\mu_1\le\lambda_1+2\).

In particular, if \(m_e=\max\{\mu_1:\mathcal M_{2,e}[\mu]\ne0\}\), then

\[
\boxed{\lambda_1>m_e+2\ \Longrightarrow\
\mathscr T_eP^{\rm sup}_{3,\lambda}=0.}
\tag{18}
\]

No universal bound on \(m_e\) as the energy \(e\) changes is asserted.

## Quantitative shell consequence and a crucial distinction

From (6) and (16), a forbidden superspin input satisfies

\[
\|\mathscr T_{e,R}P^{\rm sup}_{3,\lambda}\|
\le CR^{-1/2}.
\tag{19}
\]

The finite shell operator need not exactly intertwine *the superspin action*, because its finite-radius charge commutator is not identically zero. By contrast, an **ordinary Spin(9)** irreducible absent from the entire target ordinary representation is annihilated by the radial shell map (5) at every radius, by exact rotation covariance. These are different selection statements; no exact finite-radius superspin annihilation is claimed.

Likewise (15) does not force the allowed blocks \(B_{\lambda,e}\) to vanish. The source's [low-rank superspin channel](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/low-rank-superspin-channel.md) explains why available binary channels cover high-rank rotation labels once excited children are included. The present conclusion applies to one **fixed energy and fixed complete positive child window** and cannot be promoted to an all-energy, all-channel absence theorem. Its genuinely unknown quantities are the allowed finite multiplicity maps \(B_{\lambda,e}\), which still require dynamics or compact-core matching.

## Verification boundary

This proof uses only (i) the previously established complete-charge intertwining (2), (ii) covariance of the *actual fixed* radial physical column, (iii) the standard compact-group and Clifford matrix-unit identities, and (iv) the previous ninth-dimensional weighted Newtonian remainder. It introduces no new BFSS differential regularity premise. The covariance and full-block requirements are explicit; deleting charge partners, omitting center Clifford states, or using a changing column would invalidate the conclusion.