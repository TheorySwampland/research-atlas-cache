# An explicit color-averaged SU(2) lower bound and SU(3) sector threshold

Date: 2026-10-28. Cache batch: 015. Status: analytic lower estimates for the specified full physical operator. The SU(2) estimate below has explicit constants and uses no eigenstate moment premise. Its transfer to the SU(3) essential spectrum is conditional on the pinned source's full-operator exterior comparison, not on a channel-model identification made here. No positive SU(3) eigenvalue or successful binding trial is constructed.

## Result

Use the undeformed normalization in the problem. For SU(2), let e_2(mu) be the bottom of the complete physical ordinary Spin(9) isotypic restriction. We retain both fermion parities and the entire Clifford fiber. The weight convention is mu_1 >= mu_2 >= mu_3 >= mu_4 >= 0, with the vector representation having Casimir 8.

The following function is entirely explicit. For a real number t>14, put

\[
\begin{gathered}
c=8\sqrt3,\qquad \ell(t)=\max\{0,\lceil t-6\rceil\},\qquad L_t=\ell(t)+8,\\
z_t=\frac{c+\sqrt{c^2+6L_t^2}}{4L_t},\qquad
A_t=\frac12-\frac23z_t^2,\qquad B_t=L_tz_t-c,\\
D_t=\frac{625}{4}+\left(\sqrt{2t^2+12t}-\sqrt{78}\right)_+^2,\\
\boxed{\mathcal T(t)=\left(\frac{27}{4}A_tD_tB_t^2\right)^{1/3}.}
\end{gathered}
\tag{1}
\]

Here A_t and B_t are strictly positive, since L_t>16. For any nonzero physical SU(2) sector with mu_2>=t,

\[
\boxed{e_2(\mu)\ge\mathcal T(t)>0.}
\tag{2}
\]

The bound is valid at finite angular weight; it is not an asymptotic formula with an unspecified remainder. In fact the stronger bound (18) below retains the complete Casimir of mu. The corresponding SU(2) sector has compact resolvent when mu_2>14.

Let rho denote an ordinary SU(3) rotation label, and lambda a positive-energy physical superspin label. Under the source exterior comparison specified in Section 6,

\[
\boxed{
\begin{aligned}
\inf\sigma_{\rm ess}(H_{3,\rho})&\ge\mathcal T(\rho_3-2),&&\rho_3>16,\\
\inf\sigma_{\rm ess}(h_{3,\lambda})&\ge\mathcal T(\lambda_3-4),&&\lambda_3>18.
\end{aligned}}
\tag{3}
\]

The second operator is the actual positive superspin multiplicity operator; adding a reducing color-conjugation restriction cannot weaken the lower bound. The constants in (1) contain neither the earlier unknown confinement constant C nor an eigenstate moment C_M. The exterior comparison remains a substantive inherited premise.

## 1. Fixed input and normalization

Write a physical SU(2) configuration as a real 9 by 3 matrix X with columns x^1,x^2,x^3. Set r=|X|. The closed physical Hamiltonian form is

\[
q_2[\psi]=\frac12\|\nabla\psi\|^2+
\int V_B(X)|\psi(X)|^2\,dX+
\int\langle\psi,V_F(X)\psi\rangle\,dX,
\quad
V_B=\sum_{a<b}|x^a\wedge x^b|^2.
\tag{4}
\]

The trace-orthonormal basis is sigma_a/sqrt(2). The canonical form, compact-group form core, and transverse-slice branching are those proved in the pinned [SU(2) source](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex), especially `eq:form`, `lem:slice`, and `lem:oscillator`. We reuse that slice argument with a variable kinetic coefficient and then average all color directions. No existence theorem for a bound state is used.

The basis-independent Yukawa estimate in [charge occupation localization](charge-occupation-localization.md), Section 2, gives

\[
\|V_F(X)\|\le4\sqrt{2N(N^2-1)}\,r,
\qquad \|V_F(X)\|\le8\sqrt3\,r\quad(N=2).
\tag{5}
\]

This is the full Clifford operator bound, not an expectation in a chosen fermionic state. It follows by writing V_F=-i gamma^t M_X gamma/4, using norm(V_F)=Tr|M_X|/4, dimension(M_X)=16(N^2-1), and norm(M_X)_HS^2=32N r^2.

The other algebraic input is

\[
F_{48}\cong F_{16}^{\widehat\otimes3},\qquad
F_{16}=44\oplus84\oplus128.
\tag{6}
\]

A primary reference is Hoppe--Lundholm--Trzetrzelewski, [arXiv:0809.5270v2, Introduction](https://arxiv.org/html/0809.5270v2#S1). Only the finite-dimensional representation decomposition is used, not a ground-state assertion. The three highest weights in orthogonal B_4 coordinates are

\[
w_v=(2,0,0,0),\quad w_a=(1,1,1,0),\quad
w_s=(3/2,1/2,1/2,1/2).
\tag{7}
\]

All have Casimir 18 and squared norm at most 4. Every orthogonal weight coordinate of F_16 has absolute value at most 2. Thus every first coordinate of a Spin(8) weight in the full F_48 is at most 6. This fixes the previously unspecified slice-fermion constant to M_F=6.

There is also an explicit complete fermion Casimir bound. Every constituent of a tensor product of three choices in (7) is dominated by w_1+w_2+w_3. The quadratic Casimir is monotone under this dominance order: for dominant nu below eta, C_2(eta)-C_2(nu)=(eta-nu,eta+nu+2rho)>=0. Consequently

\[
C_2(\nu)\le\sum_{j=1}^3 C_2(w_j)+2\sum_{i<j}(w_i,w_j)
\le54+24=78.
\]

Hence, for the complete physical fermionic rotation matrices S_ij,

\[
\boxed{\left\|\sum_{i<j}S_{ij}^2\right\|\le78.}
\tag{8}
\]

This ambient-fiber bound is valid after gauge restriction; no particular gauge or spin constituent is selected.

## 2. The transverse oscillator in an arbitrary color direction

Take a smooth compactly supported physical vector of exact ordinary type mu. Fix a unit vector n in the three-dimensional color space and write u=Xn. Complete n to an orthonormal color frame, and split the other two spatial columns into their components parallel and perpendicular to u. Their two perpendicular vectors form z in R^16. For each fixed u and the two longitudinal components, the potential obeys

\[
V_B\ge|u|^2|z|^2.
\]

The Spin(8) stabilizer of u acts on the transverse variables and on the full fermion fiber. Its constituents on the restricted slice have first highest-weight coordinate nu_1>=mu_2. At oscillator level j, the polynomial degree is at most j, so the largest possible first coordinate after tensoring the entire fermion fiber is j+6. Thus all levels j<ell(mu_2) are absent. This uses the exact slice intertwining on the finite span of rotations of the original smooth vector; it is not a pointwise claim about an arbitrary representative of an L2 function.

For every alpha>0, the sixteen-dimensional scalar oscillator

\[
-\alpha\Delta_z+|u|^2|z|^2
\]

has levels 2 sqrt(alpha)|u|(j+8). Therefore, after integrating the fixed-slice inequality,

\[
\alpha\|D_n\psi\|^2+\int V_B|\psi|^2
\ge2\sqrt\alpha\,[\ell(\mu_2)+8]
\int |Xn||\psi(X)|^2\,dX.
\tag{9}
\]

Here D_n differentiates only in the two transverse columns. No derivative of the moving spatial frame with respect to u is taken. The choice of color basis is constant for each n, so its Clifford lift introduces no derivative term. Rotating the color basis commutes with spatial Spin(9), preserving mu and the entire physical gauge condition.

## 3. Averaging the whole color sphere

Let dn be probability surface measure on S^2. Two pointwise geometric estimates avoid selecting a largest color component.

First, the transverse derivative projection is dominated by the projection onto the two color directions perpendicular to n. Since the average of I-n n^t is (2/3)I,

\[
\int_{S^2}\|D_n\psi\|^2\,dn\le\frac23\|\nabla\psi\|^2.
\tag{10}
\]

This retains all color directions and uses no derivative of n. The spatial projection perpendicular to Xn can only decrease each derivative norm.

Second,

\[
\boxed{\int_{S^2}|Xn|\,dn\ge\frac12|X|.}
\tag{11}
\]

To prove (11), diagonalize X^tX with eigenvalues r^2 w_i, where w_i>=0 and sum w_i=1. The weighted root-mean-square inequality gives

\[
\sqrt{\sum_iw_i n_i^2}\ge\sum_iw_i|n_i|.
\]

Each integral of |n_i| over the unit two-sphere is 1/2. Multiplying by r proves (11); the statement is also immediate at X=0. The constant is the uniform geometric minimum, attained for rank-one X. No restriction to configurations of that rank is made.

Average (9) in n and use (10)--(11). With L=ell(mu_2)+8,

\[
\frac{2\alpha}{3}\|\nabla\psi\|^2+\int V_B|\psi|^2
\ge\sqrt\alpha L\int r|\psi|^2.
\]

Combining with the full Yukawa lower bound (5), and writing z=sqrt(alpha), gives the new explicit confinement estimate

\[
\boxed{
q_2[\psi]\ge A(z)\|\nabla\psi\|^2+B_L(z)\int r|\psi|^2,
\quad
A(z)=\frac12-\frac23z^2,
\quad B_L(z)=Lz-c.
}
\tag{12}
\]

The useful range is c/L<z<sqrt(3)/2. It is nonempty exactly when L>16. In particular mu_2>14 suffices, including half-integral labels with the stated ceiling convention. Both coefficients are then positive.

This is stronger than substituting numerical constants into the source's three-axis average: the kinetic resource is averaged with coefficient 2/3, and the complete sphere supplies r/2 rather than the elementary three-axis lower estimate r/3. We have not changed the physical kinetic coefficient 1/2.

The closed-form domain causes no extra premise. The source's isotypic compact core is form dense. Applying (12) to differences of its approximants makes their gradients and r^(1/2)-weighted norms Cauchy when A,B>0. The estimate extends to the closed physical form domain. The resulting derivative bound on bounded balls and the r-weight tail give compactness of the form inclusion. Thus the corresponding complete SU(2) sector has compact resolvent, without assuming an eigenstate moment first.

## 4. A radial and angular inverse-square budget

Let

\[
C_2(\mu)=\sum_{i=1}^4\mu_i(\mu_i+9-2i),\qquad
D_\mu=\frac{625}{4}+
\left(\sqrt{C_2(\mu)}-\sqrt{78}\right)_+^2.
\tag{13}
\]

On the exact ordinary type mu,

\[
\boxed{\|\nabla\psi\|^2\ge D_\mu\int r^{-2}|\psi|^2.}
\tag{14}
\]

The radial part is the twenty-seven-dimensional radial Hardy inequality, with constant (27-2)^2/4=625/4. It uses only the radial derivative and therefore can be added to a separate angular estimate; it is not added to a Hardy bound already using the whole gradient.

For that angular estimate, at each r write J_ij=L_ij+S_ij. The radial restriction remains in the same total Spin(9) type. In the Hilbert direct sum of the 36 angular-generator outputs, the triangle inequality and (8) give

\[
\left(\sum_{i<j}\|L_{ij}\psi_r\|^2\right)^{1/2}
\ge\left(\sqrt{C_2(\mu)}-\sqrt{78}\right)_+\|\psi_r\|.
\tag{15}
\]

The simultaneous orbital rotation fields are tangent to S^26. Their pointwise coefficient map has norm at most r: for a skew spatial matrix Omega with squared norm sum_{i<j}Omega_ij^2, one has |Omega X|^2<=r^2 sum_{i<j}Omega_ij^2. By duality, the summed squares of the orbital angular derivatives are bounded by r^2 times the tangential gradient squared. At unit radius (15) is therefore bounded by the spherical gradient form. Integrating in r and adding radial Hardy proves (14). One can first use radial cutoffs away from zero and then pass to the limit. All these cutoffs preserve the exact ordinary type.

In particular, if mu_2>=t>=0, then mu_1>=mu_2 and

\[
C_2(\mu)\ge2t^2+12t,\qquad D_\mu\ge D_t.
\tag{16}
\]

No moment information about an unknown eigenvector is used in this angular estimate.

## 5. Optimize the explicit scalar comparison

For fixed z in the useful range, (12)--(14) give

\[
e_2(\mu)\ge\inf_{r>0}\left\{\frac{A(z)D_\mu}{r^2}+B_L(z)r\right\}
=\left(\frac{27}{4}A(z)D_\mu B_L(z)^2\right)^{1/3}.
\tag{17}
\]

The maximizing z for A(z)(Lz-c)^2 is the positive root of

\[
8Lz^2-4cz-3L=0.
\]

It equals (c+sqrt(c^2+6L^2))/(4L). For L>16 it lies strictly between c/L and sqrt(3)/2. Both endpoints give zero, and this is the only interior positive critical point in the useful interval, so it is the maximum for this scalar estimate. This is not a claim that the actual BFSS energy bound is optimal.

Consequently the more detailed finite-weight estimate is

\[
\boxed{
e_2(\mu)\ge
\left(\frac{27}{4}A_{\mu_2}D_\mu B_{\mu_2}^2\right)^{1/3},
\qquad \mu_2>14.
}
\tag{18}
\]

For every mu_2>=t>14, using the same z_t in (12) and L_mu>=L_t instead proves (2) directly. Thus (2) is uniform over all child types satisfying the lower angular constraint, including unbounded mu_1. It is legitimate to take an infimum over those types.

The explicit leading behavior is

\[
\boxed{\mathcal T(t)=\frac{3^{4/3}}4\,t^{4/3}(1+o(1)),\qquad t\to\infty.}
\tag{19}
\]

Indeed L_t/t tends to one, z_t tends to sqrt(3/8), A_t tends to 1/4, B_t/t tends to sqrt(3/8), and D_t/t^2 tends to two. Equation (1), not (19), is the finite-weight certified expression. The earlier [source semiclassical result](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-semiclassical-lower.md) has a sharper direction-dependent asymptotic coefficient, but does not supply its finite-weight error rate. These two types of estimate are not interchangeable.

There is also a finite child-label consequence useful for threshold optimization. Fix t>14 and an energy ceiling E>0. If mu_2>=t and e_2(mu)<=E, define

\[
D_{E,t}^{\max}=\frac{4E^3}{27A_tB_t^2}.
\]

If D_{E,t}^{max}<625/4, no such type exists. Otherwise (17) implies

\[
\boxed{
\mu_1\le\frac{\sqrt{49+4(\sqrt{78}+\sqrt{D_{E,t}^{\max}-625/4})^2}-7}{2}.}
\tag{20}
\]

This follows from D_mu<=D_{E,t}^{max} and C_2(mu)>=mu_1(mu_1+7). Since the other weight coordinates are ordered below mu_1 on the integral or half-integral lattice, (20) gives an explicit finite list of possible internal angular labels below E. It does not compute their energies or assert that every listed label occurs physically.

## 6. Transfer to the actual SU(3) essential threshold

The following two source statements, including their research-proof status, are inherited rather than independently audited in this batch.

First, the pinned [SU(3) exterior threshold](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-exterior-threshold.md), equation (1), identifies the actual ordinary-sector essential bottom for rho_3>4 as the infimum of e_2(mu) over its complete physical 2+1 channel set. The channel's finite relative Clifford factor and orthogonal branching give mu_2>=rho_3-2; the latter is recorded in [channel analysis](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/channel-analysis.md). Applying (2) to every allowed child with t=rho_3-2 proves the first line of (3). Internal scales, parities and actual channel couplings remain in the inherited exterior theorem; our estimate does not discard them.

Second, the canonical positive Clifford factorization makes the ordinary representation of a superspin lambda sector equal to F_16 tensor V_lambda. Every ordinary constituent rho obeys rho_3>=lambda_3-2. There are finitely many such rho. A spectral subspace below the minimum of their essential thresholds is finite dimensional, so passing to the reducing superspin sector cannot create essential spectrum there. This is the source [low-rank superspin channel](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/low-rank-superspin-channel.md), equation (11a), but now with the explicit child lower bound rather than its unspecified constants.

For lambda_3>18, every allowed child has mu_2>=lambda_3-4>14. Use the same lower estimate (2) with t=lambda_3-4, uniformly over the finite ordinary constituents and all their child labels. This proves the second line of (3). It does not replace the ordinary exterior theorem by the sharper but only channel-model superspin threshold formula (9) of that source.

Thus an explicit usable lower threshold for the [exact filtered trial construction](filtered-binding-form.md) is

\[
T_\lambda^{\rm explicit}=\mathcal T(\lambda_3-4)>0,
\qquad \lambda_3>18.
\tag{21}
\]

The remaining strict trial inequality is genuinely dynamical: its nonzero normalization Gram G and complete energy Gram E must satisfy E< T_lambda^{explicit} G on a nonzero coefficient subspace. Neither (21), the form-core theorem, nor Clifford matching proves that inequality. Since this lower threshold is deliberately nonsharp, failure of a trial to lie below it does not rule out binding below the larger true threshold.

## Evidence boundary and research use

The new work is the all-direction color average, explicit fermionic weight/Casimir constants, optimized finite-weight SU(2) form bound, and the resulting quantitative threshold input. It is not another numerical example, an optimization over a scalar compression, or a new symmetry-only existence argument. No script or simulation was run. Only the new analytical steps were checked for normalization, derivative allocation, radial/angular double counting, and the two separate finite Clifford shifts.

The source's asymptotic principal-embedding and four-color obstructions in [anisotropic binding](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/anisotropic-binding.md) remain relevant; those already-excluded leading trial families are not rerun here. The next step should supply an actual compact-core energy upper bound or another dynamical improvement, not infer binding from the improved lower threshold alone.

No independent audit of the full exterior research chain, whole-band SU(3) moment bound, actual local resolvent matrix, positive SU(3) eigenstate, or all-rank solution is claimed. All source and prior-batch files remain unchanged.
