# Interior restriction kernel

## Claim and scope

Exponential localization of the actual Gibbs state to a fixed normalized-radius ball does not remove the extensive fermionic obstruction to adjacent-rank restriction. A localized physical trial subspace inside that ball still has dimension at least \(\exp[(3/2-o(1))N^2]\) and energy of order \(N^2\). Its first fermion factor is annihilated by color restriction. A separate finite-occupation witness has the same dimension and lies in the precise polynomial domain of the existing Fock restriction map.

This is an obstruction to discarding the restriction kernel by spatial localization or dimension counting. It is not a lower bound on the kernel's actual Gibbs weight, a failure of planar convergence, or a claim that localization and occupation projection preserve each other's support properties.

**Continuation, 2026-10-28:** the witness below remains valid, but its concrete top-species sector is now controlled by its interaction. [Extreme-sector pressure deletion](extreme-sector-pressure-deletion.md) proves vanishing normalized pressure cost for removing that entire sector at fixed positive mass. With balanced spin pairing, [low-temperature extreme weight](low-temperature-extreme-weight.md) further proves vanishing actual Gibbs probability in the prescribed rank-first, small-mass, sufficiently-low-temperature regime, conditional on the stated source heat and positive-pressure bounds. Spatial localization alone did not provide either result. The other parts of the adjacent-rank restriction kernel remain unresolved.

## Provenance

All source statements below refer to `TheorySwampland/bfss-matrix-model` at commit `104716666422a5bb310d009b335baf713fea58a5`:

- [Adjacent rank Gram comparison](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/adjacent-rank-gram.md), equations (17), (20)–(25): the surviving-space Gram bound, the top-wedge restriction kernel, its seven-species entropy bound, and the frequency-one Gaussian Hamiltonian compression.
- [Planar variational route](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/planar-variational-route.md), equations (1)–(9): the gauge-invariant occupation cutoff and its uniform pressure approximation.
- [Specified Hamiltonian](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/input/21-bfss-low-temperature-energy.md): ordinary full-singlet trace, coupling \(g_M^2=1/M\), positive scalar mass, and no energy subtraction.

The localized extension and its domain distinction are deductions in this attempt. No source file is modified.

## Localized witness

Put \(M=N+1\), \(d_M=M^2-1\), and \(D_M=9d_M\). Let

\[
\phi_M(X)=\left(\frac M\pi\right)^{D_M/4}
\exp(-M|X|^2/2)
\]

be the normalized invariant bosonic Gaussian. Fix a smooth function \(0\le\chi\le1\), equal to one on \([0,1/2]\) and zero on \([1,\infty)\), and set

\[
\chi_M(X)=\chi\!\left(\frac{|X|}{6\sqrt M}\right),
\qquad
\widehat\phi_M=\frac{\chi_M\phi_M}{\|\chi_M\phi_M\|}.
\tag{1}
\]

The cutoff is smooth at the origin because it is constant there. In the first complex adjoint fermion species choose its normalized top exterior vector

\[
\Omega_M^{\mathrm{top},1}\in\Lambda^{d_M}\mathfrak{sl}_M\mathbb C.
\]

It is a singlet: the determinant of the adjoint representation of the connected group \(SU(M)\) is one. Define

\[
\mathscr S_M^{(7)}=
\left[\Lambda(\mathbb C^7\otimes\mathfrak{sl}_M\mathbb C)\right]^{SU(M)},
\qquad
\mathcal K_M^{\mathrm{loc}}=
\widehat\phi_M\otimes\Omega_M^{\mathrm{top},1}\otimes\mathscr S_M^{(7)}.
\tag{2}
\]

Every vector in (2) is a genuine singlet supported in \(|X|<6\sqrt M\), and belongs to the Dirichlet form domain of that ball.

**Proposition.** There are constants \(c,C>0\) and a fixed polynomial \(P\), independent of \(M\ge3\) and \(0<m\le1\), such that

\[
\log\dim\mathcal K_M^{\mathrm{loc}}
\ge\frac32M^2-CM\log M,
\tag{3}
\]

and the Hamiltonian compression is scalar:

\[
P_{\mathcal K}H_{M,m}P_{\mathcal K}
=\left[\frac{45+9m^2}{4}d_M+\epsilon_{M,m}\right]P_{\mathcal K},
\qquad |\epsilon_{M,m}|\le P(M)e^{-cM^2}.
\tag{4}
\]

Here compression means equality of the quadratic form matrix on the finite-dimensional trial subspace; it does not assert that this subspace is invariant under the Hamiltonian.

### Entropy proof

The source Weyl formula writes the seven-species singlet dimension as

\[
\dim\mathscr S_M^{(7)}=
\frac{2^{7(M-1)}}{M!}
\int_{\mathbb T^M}
\exp\!\left[\sum_{i\ne j}K_7(\theta_i-\theta_j)\right]d\lambda^{\otimes M},
\]

where \(\lambda\) is probability Lebesgue measure and
\(K_7(u)=\log|1-e^{iu}|+7\log|1+e^{iu}|\).
Change to the product probability density \(\rho(\theta)=1+\cos\theta\), then apply Jensen. Its only nonconstant Fourier coefficients are \(\widehat\rho(\pm1)=1/2\); the first cosine coefficient of \(K_7\) is six. Thus the pair integral is \(3/2\), giving

\[
\log\dim\mathscr S_M^{(7)}
\ge\frac32M(M-1)+7(M-1)\log2-\log M!
-M\int\rho\log\rho\,d\lambda.
\]

All logarithmic singularities are integrable. This proves (3). Replacing one normalized bosonic vector by another leaves the dimension unchanged.

### Energy proof

Under \(|\phi_M|^2dX\), the variable \(2M|X|^2\) has the \(\chi^2_{D_M}\) distribution. The cutoff transition starts at \(|X|^2=9M\), whereas the mean is \(D_M/(2M)\). A Chernoff bound therefore gives

\[
1-\|\chi_M\phi_M\|^2\le Ce^{-cM^2}.
\tag{5}
\]

The same estimate, with polynomial prefactors, holds for every fixed polynomial radius moment on the transition and exterior region. For \(T=-\Delta/(2M)\), the exact cutoff identity is

\[
q_T(\chi_M\phi_M)=
\int\chi_M^2\phi_M T\phi_M\,dX
+\frac1{2M}\int|\nabla\chi_M|^2|\phi_M|^2dX.
\]

Here \(T\phi_M=(D_M/2-M|X|^2/2)\phi_M\), and
\(|\nabla\chi_M|\le C/\sqrt M\). The kinetic change is exponentially small. The mass and quartic changes obey the same bound using \(m\le1\) and the elementary quartic bound \(V_4(X)\le CM|X|^4\).

The Yukawa operator is linear in the bosonic coordinates. Both bosonic densities are even, so its complete compression between any two fermion vectors is exactly zero. The uncut Gaussian has kinetic expectation \(9d_M/4\), quartic expectation \(9d_M\), and scalar-mass expectation \(9m^2d_M/4\). Equations (5) and these identities prove (4).

The uniform density on (2) consequently has variational free entropy

\[
S-\beta\langle H_{M,m}\rangle
\ge \frac32M^2-\beta\frac{45+9m^2}{4}d_M
-O_{\beta}(M\log M),
\tag{6}
\]

uniformly for \(0<m\le1\) and bounded positive \(\beta\). For that mass range the support also lies in \(|X|<6\sqrt M/m\). This connects the witness to the radius scale of the Gibbs confinement result.

## Restriction domain

Fermionic color restriction maps the first species to a space of dimension \(d_N<d_M\), hence annihilates \(\Omega_M^{\mathrm{top},1}\). This statement does not require any bosonic restriction operator on arbitrary \(L^2\) functions.

The original finite-Fock witness is obtained by replacing \(\widehat\phi_M\) in (2) by \(\phi_M\). Its bosonic occupation is zero, its dimension is (3), and it belongs to the exact polynomial domain of the source map \(R_N^{\mathrm{sl}}\). That map annihilates it, with the uncut energy in (4) exactly.

Alternatively, apply a finite bosonic occupation projection to \(\widehat\phi_M\). The projection preserves the fermion factor and gives another polynomial-domain kernel vector whenever the projected bosonic vector is nonzero. Such a projection generally loses compact spatial support. Accordingly the localized witness and the finite-occupation witness are separate constructions, sharing the same fermionic obstruction; no simultaneous exact support assertion is needed.

## Remaining rank task

The established Galerkin theorem already gives

\[
0\le p_{N,m}(\beta)-p_{N,m}^{(K)}(\beta)
\le C_{m,I}(1+\log K)/K
\]

for the physical cutoff \(Q_N\le KN^2\), uniformly in rank at fixed positive mass and \(\beta\in I\Subset(0,\infty)\). Position localization does not by itself improve this to exponential occupation control.

The new confinement result makes the exterior contribution negligible. Equations (2)–(6) show why the subsequent rank argument must still control interior fermionic multiplicity and Hamiltonian transport. The surviving-space Gram estimate alone controls neither the energy under its polar lift nor the thermal importance of the restriction kernel. A comparison that forces a unique full rank sequence remains necessary; the localized witness neither proves nor refutes that comparison.
