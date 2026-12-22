# An intrinsic SU(3) four-plane quantum trial with evaluated leading energy

Date: 2026-10-28. Batch 016. Status: a noncircular variational family for the original full physical Hamiltonian, with an evaluated leading coefficient. The family does **not** bind below the sharp ordinary-sector threshold. No BFSS eigenvalue or global absence theorem is claimed.

## Result and distinction from an unevaluated certificate

There are explicit gauge-singlet trial spaces for the actual SU(3) operator, with ordinary Spin(9) labels \(\rho^{(J)}=J(1,1,1,1)+O(1)\), for even positive integers J, whose full physical energy form is scalar and satisfies

\[
\boxed{\mathcal E_J=3\,2^{1/3}J^{4/3}(1+o(1)).}
\tag{1}
\]

Every nonzero ordinary-label component of the trial space has this same Rayleigh quotient. The construction uses a harmonic highest-weight polynomial and a gauge/rotation-invariant angular factor, not the high-order superspin filter \(H^8\mathcal E\). It gives actual nonzero physical vectors rather than assuming a subthreshold spectral component.

Under the pinned source's sharp ordinary-sector exterior asymptotic, the corresponding essential bottoms satisfy

\[
\tau_{\rho^{(J)}}=9\,2^{-4/3}J^{4/3}(1+o(1)).
\tag{2}
\]

Consequently the trial/threshold ratio tends to \(2^{5/3}/3>1\). No ordinary-label projection inside this trial space repairs that leading gap. This is a result about this specified quantum family, not a lower bound on the whole quantum sector.

## 1. The physical wavefunction

Use 72 real Cartesian coordinates for nine traceless Hermitian 3 by 3 matrices. Let \(r^2=\sum_I\operatorname{Tr}X_I^2\) and define

\[
Z_i=X_{2i-1}+iX_{2i}\quad(1\le i\le4),\qquad
P(X)=\det\bigl[\operatorname{Tr}(Z_iZ_j)\bigr]_{i,j=1}^4.
\tag{3}
\]

P is a nonzero gauge-invariant homogeneous polynomial of degree eight. It is a highest-weight vector for the ordinary orbital Spin(9) representation of weight \((2,2,2,2)\). Indeed a complex change of the four isotropic spatial rows multiplies it by the square of the determinant. The raising operators of type \(e_i-e_j\) act by determinant-preserving row/column replacements; the other positive roots annihilate a polynomial depending only on the four holomorphic isotropic coordinates. Thus \(P^k\) has exact orbital weight \((2k,2k,2k,2k)\), with homogeneous degree \(L=8k\). Also

\[
\Delta_{\mathbb R^{72}}P^k=0,
\tag{4}
\]

since the polynomial is holomorphic in the 32 complex color coordinates of the Z_i and independent of the ninth spatial row. Nonzero values occur by taking the four Z_i to be the real orthonormal matrices in the companion's two-Cartan construction.

For r>0 put

\[
A(X/r)=\operatorname{Tr}\left(\frac{\sum_I X_I^2}{r^2}-\frac13I_3\right)^2\ge0.
\tag{5}
\]

This is a smooth bounded function on the unit sphere S^71, invariant under gauge transformations and ordinary Spin(9). Fix \(t_k=\sqrt k\), \(\beta_k=(4k)^{1/3}\), and define

\[
\psi_k(X)=\mathcal N_k P(X)^k
\exp(-\beta_kr^2/2)\exp[-t_k A(X/r)],
\qquad \|\psi_k\|_2=1.
\tag{6}
\]

The norm is finite and nonzero. The possible nonsmoothness of the angular factor at X=0 does not invalidate the charge form domain: the factor P^k has degree 8k, all first derivatives are square integrable in dimension 72, and radial cutoffs at zero and infinity approximate (6) in both the kinetic and polynomial-potential forms. Hence it belongs to the specified physical closed form domain. No claim that it lies in every Hamiltonian-power domain is needed.

Choose a normalized gauge-invariant vector s in the **full** 128-Majorana Clifford module. One explicit choice is the vacuum of the 64 complex fermions obtained by pairing the sixteen spinor indices, separately in each of the eight adjoint color coordinates. Real adjoint color rotations preserve this complex polarization and act by a traceless number-preserving generator, so the vacuum is gauge invariant. It need not be a Spin(9) singlet. Define the actual physical trial \(\Psi_k=\psi_k\otimes s\).

A chosen trial spinor does not truncate the Hamiltonian: the energy form is evaluated with its entire Yukawa operator and all supercharge outputs. Its Yukawa expectation is exactly zero, because the bosonic trial is even under X -> -X whereas \(V_F(X)\) is linear in X. This is an expectation identity for the trial, not a deletion of odd-position states from the physical Hilbert space.

## 2. Why the angular distribution selects the optimal core covariance

On the unit sphere define \(p(\omega)=|P(\omega)|\). Its maximum is

\[
p_{\max}=4^{-4}.
\tag{7}
\]

To prove this, write the four complex rows as a matrix W of size 4 by 8. Cauchy--Binet and the triangle inequality give

\[
|\det(WW^t)|\le\det(WW^*)
\le\left(\frac{\operatorname{Tr}WW^*}{4}\right)^4\le4^{-4}.
\]

The first inequality follows directly by comparing \(|\sum_I(\det W_I)^2|\) with \(\sum_I|\det W_I|^2\); it does not require a positivity claim for the complex symmetric matrix WW^t.

Equality requires the ninth row to vanish, \(WW^*=I_4/4\), and all nonzero Pluecker coordinates of the row space to have a common phase up to sign. The last condition makes the row space the complexification of a real four-plane: row-reducing at a nonzero minor expresses all its relative coordinates by real ratios of minors. Thus a maximum has

\[
W=\tfrac12 U B,\qquad U\in U(4),\quad BB^t=I_4,
\]

with B real. Conversely every such W attains the maximum. The associated real 9 by 8 position matrix has four nonzero covariance eigenvalues, all equal to 1/4. In particular

\[
\operatorname{Tr}G^2=1/4
\quad\text{on}\quad\mathcal M=\{\omega:p(\omega)=p_{\max}\}.
\tag{8}
\]

The two-Cartan construction in [quartic covariance](su3-quartic-core-geometry.md) gives a point of \(\mathcal M\) for which A=0. By the exact SU(3) identity from that note,

\[
V_B(\omega)=\tfrac14-\tfrac12\operatorname{Tr}G(\omega)^2+\tfrac32 A(\omega).
\]

It follows that \(V_B=1/8\) on \(\mathcal M\cap\{A=0\}\).

The normalized angular measure of (6) is

\[
d\mu_k(\omega)=
\frac{p(\omega)^{2k}e^{-2\sqrt k A(\omega)}\,d\omega}
{\int p^{2k}e^{-2\sqrt k A}\,d\omega}.
\tag{9}
\]

This measure concentrates on \(\mathcal M\cap\{A=0\}\). A short estimate suffices; no nondegenerate stationary-phase assumption is made. At one point of that intersection, both the loss from the maximum of p and A are O(distance^2). A sphere ball of radius \(k^{-1/2}\) therefore gives the denominator lower bound

\[
\int p^{2k}e^{-2\sqrt k A}\,d\omega
\ge c k^{-71/2}p_{\max}^{2k}
\tag{10}
\]

for all large k. On a closed set away from \(\mathcal M\), p is at most \((1-\epsilon)p_{\max}\), giving exponential suppression in k relative to (10). On \(\{A\ge\epsilon\}\), the bound p<=p_max gives suppression \(e^{-2\epsilon\sqrt k}\) relative to the same polynomial denominator. Compactness of the sphere and continuity of V_B now prove

\[
\boxed{v_k:=\int V_B(\omega)\,d\mu_k(\omega)\longrightarrow\frac18.}
\tag{11}
\]

This explicitly controls the angular/color part of the quantum trial. It does not assume that an unknown eigenvector concentrates there.

## 3. Exact full energy formula

For any harmonic polynomial P^k and a real scalar factor f with the necessary integrability, integration by parts gives

\[
\int|\nabla(P^k f)|^2=\int|P|^{2k}|\nabla f|^2.
\tag{12}
\]

The cross term is included: the difference of the two sides is the integrated divergence of \(f^2\operatorname{Re}(\overline{P^k}\nabla P^k)\), minus the term containing \(\Delta P^k=0\). Gaussian decay and the behavior at zero justify the boundary limits here.

For \(f=e^{-\beta r^2/2}e^{-t_kA(\omega)}\), radial and angular derivatives are orthogonal. Set

\[
m=L+36=8k+36,\qquad
D_k=\int|\nabla_{S^{71}}A|^2\,d\mu_k\le C_A,
\]

where \(C_A=\max_{S^{71}}|\nabla A|^2<\infty\) is a fixed constant. The radial gamma integrals give

\[
\langle r^2\rangle=m/\beta,\quad
\langle r^4\rangle=m(m+1)/\beta^2,\quad
\langle r^{-2}\rangle=\beta/(m-1).
\]

Combining these identities, (11), (12), and the exact vanishing Yukawa expectation gives the **full BFSS** form value

\[
\boxed{q_3[\Psi_k]=
\frac{\beta_k m}{2}
+\frac{\beta_k t_k^2D_k}{2(m-1)}
+\frac{m(m+1)}{\beta_k^2}v_k.}
\tag{13}
\]

The angular-envelope kinetic term is O(k^(1/3)), because t_k^2=k and beta_k=O(k^(1/3)). It is subleading, not set to zero. Let J=2k. Then \(\beta_k=(2J)^{1/3}\), \(m=4J+36\), and (11)--(13) imply

\[
\frac{q_3[\Psi_k]}{J^{4/3}}
\longrightarrow2\,2^{1/3}+2^{-2/3}\cdot2
=3\,2^{1/3}.
\]

This proves (1), with all physical contributions retained. It is not a claim of a finite-J error rate or a numerical evaluation of the angular integrals. In particular no definite finite J is asserted to satisfy an estimated spectral inequality.

## 4. Exact ordinary labels, without a false fermion singlet assumption

Let \(W_k\) be the bosonic rotation orbit span of \(\psi_k\). Because the scalar factor in (6) is rotation invariant and P^k is a highest vector, \(W_k\) is one irreducible orbital copy of highest weight \(\mu_J=(J,J,J,J)\). Let \(F_s\) be the finite Spin(9) orbit span of s. Every vector in \(W_k\otimes F_s\) is gauge invariant, since spatial rotations commute with gauge transformations.

The full bosonic Hamiltonian form commutes with Spin(9); its compression to the single irreducible \(W_k\) is scalar by Schur's lemma. Every vector of \(W_k\) has even position parity. Thus **all** matrix elements of the Yukawa term vanish between vectors of \(W_k\otimes F_s\), even though its output outside that trial space generally does not vanish. Consequently

\[
\boxed{q_3[u]=\mathcal E_J\|u\|^2
\quad\text{for all }u\in W_k\otimes F_s,}
\tag{14}
\]

with \(\mathcal E_J\) from (13).

Decompose this finite space under the ordinary physical action. Every occurring label rho belongs to \(V_{\mu_J}\otimes F_s\). Tensoring with a fixed finite representation changes the highest weight by a bounded amount. More explicitly, the Weyl-numerator product places every possible constituent at the dominant straightening of \(\mu_J+\rho_{Weyl}+\beta\), with beta a weight of the fixed fermion representation; after subtracting \(\rho_{Weyl}\), all four coordinates differ from J by a constant independent of J. Therefore

\[
\rho/J\longrightarrow(1,1,1,1)
\tag{15}
\]

uniformly over the occurring labels. For each nonzero such label, its actual physical projector applied within the finite trial space supplies a nonzero exact-sector vector. Equation (14) says its Rayleigh quotient is still \(\mathcal E_J\). This step does not label a chosen fermionic vacuum as a rotation singlet and does not replace ordinary rotation with superspin.

The scalar-compression statement (14) is only a variational identity. The trial space is not claimed to reduce H, and \(\mathcal E_J\) is not claimed to be an eigenvalue.

## 5. The sharp threshold comparison and its boundary

The substantive inherited input for comparison is equation (4) of [SU(2) semiclassical trial and sharp SU(3) threshold](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-semiclassical-trial.md), together with its companion lower bound and full-operator exterior equality. For ordinary labels with the limit (15), it yields (2), since \(F(1,1,1)=9\,2^{-4/3}\). This source research chain is inherited, not independently re-audited in this batch.

For every sequence of labels occurring in the trial spaces, therefore,

\[
\boxed{\frac{\mathcal E_J}{\inf\sigma_{ess}(H_{3,\rho})}
\longrightarrow\frac{2^{5/3}}3>1.}
\tag{16}
\]

Uniformity over the bounded set of possible label offsets follows by a subsequence argument: any failure would produce a label sequence contradicting the source limit. Thus for all sufficiently large J, no ordinary-label component inside this specified trial family supplies a strict subthreshold Rayleigh inequality.

This is stronger than merely failing the nonsharp explicit threshold of batch 015. It is weaker than nonexistence of bound states in these sectors. Other spatial covariance profiles, position rank at least five, strongly anisotropic rank-four shapes, and quantum mechanisms outside this trial family are not excluded. In particular the full operator still couples these even-position trials to other states.

## Research consequence

The explicit family closes an actual trial-construction obligation: nonzero gauge-singlet vectors, exact ordinary labels, full energy, and leading energy coefficient are all obtained without assuming a subthreshold state. It also gives a definitive negative comparison for this natural compact core family. The companion's all-color identity shows that the isotropic coefficient is already optimal at classical position rank four, rather than an accident of a poorly chosen embedding.

The next dynamical search should not repeat isotropic four-plane rotators or tune angular weights in the two-Cartan family, which the companion treats completely. Strong covariance anisotropy, higher position rank, or binding near an escape-degenerate classical minimum remain distinct possibilities. No example eigenvalue, finite-matrix diagonalization, independent proof audit, or new BFSS bound state is part of this result.
