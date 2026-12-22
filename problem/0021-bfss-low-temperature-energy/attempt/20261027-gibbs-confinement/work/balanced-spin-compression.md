# Extreme fermion compression

## Result

Fix one complex adjoint fermion species, formed from any two orthonormal real spinor directions. The sectors in which all its color modes are empty or all are occupied have exactly the same compressed physical Hamiltonian: all nine bosonic matrices and the other fourteen real fermion species remain dynamic. The coupling from either extreme sector to its orthogonal complement satisfies the global operator-valued multiplication estimate

\[
B^*B\preceq2N|X|^2P.
\tag{1}
\]

At positive scalar mass, if \(A\) denotes the compressed Hamiltonian, this gives the relative form bound

\[
\|B\varphi\|^2\le\frac4{m^2}\,q_A[\varphi].
\tag{2}
\]

Both statements hold on the exact gauge-singlet space. They use no spatial cutoff, frozen background, or assumption on Gibbs weight. Equation (2) and the isospectral empty copy are the inputs for a separate pressure-deletion argument.

For a suitable choice of the deleted spin plane, there is additionally an exact positive-square identity

\[
A=\frac1{16}\sum_{\alpha=1}^{16}(Q^{\mathrm{ret}}_\alpha)^2
+\frac18H_{\mathrm{bos}}+V_m
\succeq\frac18H_{\mathrm{bos}}+V_m.
\tag{3}
\]

The simpler bound \(A\succeq V_m\), sufficient for (2), follows directly from physical supersymmetric positivity and does not depend on (3).

## Source and convention

The Hamiltonian and scalar mass are those of the original problem. Write

\[
T=-\frac1{2N}\Delta,
\qquad
V=\frac N2\sum_{I<J}\|[X_I,X_J]/i\|_{\mathrm{HS}}^2,
\qquad
H_{\mathrm{bos}}=T+V,
\qquad
V_m=\frac{Nm^2}{2}|X|^2.
\]

Here \(|X|^2=\sum_I\operatorname{Tr}X_I^2\), \(d=N^2-1\), and \(\{\psi_\alpha^a,\psi_\beta^b\}=\delta_{\alpha\beta}\delta_{ab}\). All source links are pinned to `104716666422a5bb310d009b335baf713fea58a5` in `TheorySwampland/bfss-matrix-model`:

- [Balanced supercharge split](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/balanced-supercharge-split.md), equations (1)–(3), fixes the original supercharge normalization and \(H_0=16^{-1}\sum_\alpha Q_\alpha^2\) on singlets.
- [Projected external supercharge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/projected-external-supercharge.md), equation (12), records the one-particle Yukawa identity \(\|h_X\|_{\mathrm{HS}}^2=32N|X|^2\).
- [Adjacent rank Gram comparison](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/adjacent-rank-gram.md), equations (19)–(25), supplies the top-exterior restriction witness that motivates this compression.

The compression, off-diagonal estimate, and balanced-plane identity below are deductions of this attempt. They do not assert a theorem for the whole adjacent-rank restriction kernel.

## Exact physical compression

Choose real orthonormal spinors \(u,v\), put \(P_{\mathrm{sp}}=uu^{\mathsf T}+vv^{\mathsf T}\), and define

\[
c_a=\frac{\psi_u^a+i\psi_v^a}{\sqrt2},\qquad 1\le a\le d.
\]

Their Fock space is \(\Lambda(\mathfrak{sl}_N\mathbb C)\). Its vacuum \(\Omega_-\) and its top exterior vector \(\Omega_+\) are both gauge singlets; for the latter, \(\det\operatorname{Ad}_{SU(N)}=1\). Therefore insertion of either vector gives an isometry

\[
J_\pm:\mathcal H_{14}:=
\left[L^2(\mathbb R^{9d})\otimes\mathcal F_{14}\right]^{SU(N)}
\longrightarrow\mathcal H_{16},
\qquad P_\pm=J_\pm J_\pm^*.
\tag{4}
\]

The Fock factorization is graded. A fixed parity sign can appear in the realization of a retained Majorana after insertion of \(\Omega_+\); every retained quadratic Yukawa term and every retained supercharge square is unchanged by this common sign.

Use the one-particle normalization

\[
F(X)=\frac12\psi^{\mathsf T}h_X\psi,
\qquad h_X^*=h_X,\quad h_X^{\mathsf T}=-h_X,
\quad \overline{h_X}=-h_X.
\tag{5}
\]

The deleted-real-spin block is denoted \(D\), and its fourteen-spin complement \(R\). The extreme-state covariances in \(D\) have symmetric part \(\delta_{ab}/2\), with the sole additional covariance
\(\langle\psi_u^a\psi_v^b\rangle=\pm i\delta_{ab}/2\).
Every same-color entry of the BFSS Yukawa matrix vanishes, by \(f^{aca}=0\). Consequently its deleted-block compression is zero. Mixed deleted-retained terms have zero expectation because the extreme states have zero odd moments. Hence, exactly,

\[
J_-^*H_{N,m}J_-=J_+^*H_{N,m}J_+=A,
\qquad
A=H_{\mathrm{bos}}+\frac12\eta^{\mathsf T}h_{RR}\eta+V_m,
\tag{6}
\]

where \(\eta\) are the retained Majoranas. This is an interacting fourteen-Majorana compression, not a replacement for the original sixteen-Majorana BFSS model.

The original Yukawa operator changes the occupation of the selected complex species by at most two. Since \(d\ge3\) for \(N\ge2\),

\[
J_-^*H_{N,m}J_+=0.
\tag{7}
\]

In particular, the compression to the direct sum of the two extreme sectors is \(A\oplus A\). Min–max gives \(Z_{N,m}(\beta)\ge2\operatorname{Tr}_{\mathcal H_{14}}e^{-\beta A}\), and the complementary compression to \(1-P_+\) contains an isometric copy of \(A\).

Equations (6)–(7) hold equally on any invariant bosonic Dirichlet domain. They identify compressed Hamiltonians, not inserted heat operators: generally \(P e^{-\beta H}P\ne e^{-\beta PHP}\). No upper bound on actual Gibbs probability follows from a bound on the compressed heat alone. A particle-hole transformation on the deleted species likewise need not be a symmetry of the full Hamiltonian.

## Off-diagonal CAR estimate

Take first \(P=P_-\), and put \(B=(1-P)H_{N,m}P=(1-P)FP\). Bosonic terms commute with \(P\). The one-deleted-particle part of \(FP\) is

\[
\sum_a c_a^\dagger L_a,
\qquad
L_a=\sum_r\ell_{ar}\eta_r,
\qquad
\ell_{ar}=\frac{(h_{DR})_{u_a r}+i(h_{DR})_{v_a r}}{\sqrt2}.
\tag{8}
\]

Because both rows of \(h_{DR}\) are purely imaginary,

\[
\sum_{a,r}|\ell_{ar}|^2=\frac12\|h_{DR}\|_{\mathrm{HS}}^2.
\]

The CAR imply \(L_a^*L_a\preceq\{L_a^*,L_a\}=\sum_r|\ell_{ar}|^2\). Orthogonality of the one-particle states therefore bounds their total squared norm by \(\|h_{DR}\|_{\mathrm{HS}}^2/2\).

For the two-deleted-particle part, let \(U_+\) have columns \((e_{u_a}+ie_{v_a})/\sqrt2\), and write

\[
\Delta=U_+^{\mathsf T}h_{DD}U_+,\qquad \Delta^{\mathsf T}=-\Delta.
\]

The pair creator is \(\frac12\sum_{a,b}\Delta_{ab}c_a^\dagger c_b^\dagger\). Its squared norm on the vacuum is \(\|\Delta\|_{\mathrm{HS}}^2/2\). In the unitary basis \([\overline{U_+},U_+]\), the two off-diagonal blocks of the Hermitian matrix \(h_{DD}\) are \(\Delta\) and \(\Delta^*\). Thus
\(2\|\Delta\|_{\mathrm{HS}}^2\le\|h_{DD}\|_{\mathrm{HS}}^2\).

The one- and two-particle outputs are orthogonal. At every bosonic point this proves the explicit operator estimate on the retained Fock space

\[
B^*B
=\sum_a L_a^*L_a+\frac12\|\Delta\|_{\mathrm{HS}}^2I
\preceq
\left(\frac12\|h_{DR}\|_{\mathrm{HS}}^2
+\frac14\|h_{DD}\|_{\mathrm{HS}}^2\right)I.
\tag{9}
\]

For the filled sector, use holes instead of particles. The corresponding real orthogonal change of Majorana coordinates preserves the two block Hilbert–Schmidt norms, so (9) holds unchanged for \(P=P_+\).

The full Hilbert–Schmidt identity immediately gives the weaker bound \(B^*B\preceq8N|X|^2P\). BFSS supplies a sharper contraction. The adjoint Casimir and Clifford anticommutation give

\[
\operatorname{Tr}_{\mathrm{color}}h_X^2
=2N\sum_{I,J}\operatorname{Tr}(X_IX_J)\Gamma^I\Gamma^J
=2N|X|^2I_{16}.
\]

Hence

\[
\|h_{DD}\|_{\mathrm{HS}}^2+\|h_{DR}\|_{\mathrm{HS}}^2
=\operatorname{Tr}(D h_X^2)=4N|X|^2.
\tag{10}
\]

Combining (9)–(10) proves (1). On a ball \(|X|\le R\sqrt N/m\), it also gives \(\|B\|\le\sqrt2 RN/m\).

## Relative bound and domain

The original physical form has \(H_{N,m}=H_N+V_m\succeq V_m\). The isometries (4) are physical and commute with the scalar mass. Thus (6) gives \(A\succeq V_m\) for every choice of \(u,v\). Integrating (1) now yields

\[
\|B\varphi\|^2
\le2N\int |X|^2|\varphi|^2
=\frac4{m^2}\langle\varphi,V_m\varphi\rangle
\le\frac4{m^2}q_A[\varphi],
\]

which is (2). This is stated directly on the form domain, without assuming an inverse for \(A\).

All identities first hold on invariant compactly supported smooth vectors. At \(m>0\), the linear matrix Yukawa term is infinitesimally form bounded against the scalar quadratic mass, so the form domain is the common bosonic domain of \(T+V+V_m\) tensored with the finite fermion module. Constant fermion projections preserve it. The identities therefore extend to the closed compressed forms. In particular \(B\) maps the form domain of \(A\) continuously into the complementary Hilbert space, and the off-diagonal pairing in the block form of \(H\) is the actual multiplication pairing. The same argument applies to invariant Dirichlet form closures.

## Additional balanced-plane identity

Choose unit real vectors \(u,v\) with \(\Gamma^9u=u\) and \(\Gamma^9v=-v\). The two eigenspaces have dimension eight. For \(I\ne9\), anticommutation with \(\Gamma^9\) makes both diagonal expectations of \(\Gamma^I\) vanish. Thus

\[
\operatorname{tr}_{16}(P_{\mathrm{sp}}\Gamma^I)=0
\quad\text{for every }I.
\tag{11}
\]

Write the source supercharge as

\[
Q_\alpha=\sum_{a,\gamma}D_{\alpha\gamma}^a\psi_\gamma^a,
\qquad
D_{\alpha\gamma}^a=
\frac1{\sqrt N}\Gamma^I_{\alpha\gamma}p_I^a
+\frac{\sqrt N}{2}\Gamma^{IJ}_{\alpha\gamma}C_{IJ}^a,
\qquad C_{IJ}^a=f_{abc}x_I^bx_J^c,
\tag{12}
\]

with repeated \(I,J\) summed over ordered indices. Split it into retained and deleted fermion parts. Mixed terms have zero extreme-state compression. The imaginary deleted covariance contributes only
\([D_{\alpha u}^a,D_{\alpha v}^a]\), which is zero: indeed
\([p_I^a,C_{JK}^a]=0\), because both possible derivatives contain a repeated index in \(f_{abc}\). Therefore the deleted contribution to the averaged square is

\[
\frac1{32}\sum_{\alpha,a,w\in\{u,v\}}(D_{\alpha w}^a)^2.
\tag{13}
\]

Its kinetic term is \(H_{\mathrm{bos}}\)'s kinetic term multiplied by \(1/8\), by the Clifford relation. Its potential term has the same factor. The only possible extra four-form contraction vanishes by

\[
\operatorname{Tr}[X_I,X_J][X_K,X_L]
+\operatorname{Tr}[X_I,X_K][X_L,X_J]
+\operatorname{Tr}[X_I,X_L][X_J,X_K]=0,
\]

which is trace invariance followed by the Jacobi identity. Finally, the kinetic–potential contraction is proportional to
\(\operatorname{tr}(P_{\mathrm{sp}}\Gamma^I\Gamma^{JK})\). Its three-gamma part is antisymmetric and has zero trace against the real symmetric projection; its remaining vector part vanishes by (11). Thus (13) equals \(H_{\mathrm{bos}}/8\) exactly.

The retained operators \(Q^{\mathrm{ret}}_\alpha\), defined by restricting \(\gamma\) in (12) to the fourteen-dimensional complement, are symmetric and gauge invariant on the retained physical core. Their square forms are nonnegative. Compressing \(H_0=16^{-1}\sum Q_\alpha^2\), then adding the unchanged scalar mass, proves (3), with the closed-form interpretation above.

At zero mass the same core identity gives a nonnegative Friedrichs form, namely the closure of the displayed sum of square forms and the bosonic form. Any massless heat comparison for this reduced operator refers to that realization.

This global identity explains the missing cancellation without relying on a frozen oscillator calculation. Neither it nor the pressure-deletion input treats the full restriction kernel, which contains many states outside the two extreme-species sectors.
