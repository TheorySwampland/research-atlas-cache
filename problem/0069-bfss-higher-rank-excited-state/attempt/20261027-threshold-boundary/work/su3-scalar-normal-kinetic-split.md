# A scalar-normal chart retaining the complete child energy

Date: 2026-10-28. Energy-shifted fast-gap continuation after `af25b8c402fe12d8b5dd1e74718458ae5aa9d911`.

**Status:** a local form inequality for the original physical SU(3) operator, with an explicit scalar-center fast-ground orthogonality condition. It is not a global decomposition into reducing channels, an interacting fast-vacuum theorem, or a proof of a new eigenstate. The normal condition below is deliberately different from both the full slow-manifold true normal and the preceding top-covariance projector.

## Result

Put \(s=\sqrt{3/2}\), \(b_0=2^{-12}\), and choose a singleton flag \(p\). Write

\[
H_p=(3p-I)/\sqrt6,\qquad X_i=C_iH_p+B_i+Y_i,
\quad R=|C|,\quad n=C/R,\quad \omega=sR.
\tag{1}
\]

Here B is traceless in the two-dimensional block, Y is off-block, and

\[
\sum_i C_iY_i=0,\qquad R>2^{20},\quad |B|<b_0R,\quad |Y|<1.
\tag{2}
\]

All nine B rows are retained. There are 27 child coordinates and 32 transverse real Y coordinates. With the nine center and four flag coordinates, these account for all 72 bosonic coordinates.

The flat-measure pullback of a physical vector is denoted by \(\phi\); its density is specified exactly below. Let \(h_2^{\rm amb}\) be the original SU(2) differential Hamiltonian on **all** child color representations, including its full 48-Majorana module. Its closed form is the average of its sixteen squared charges, before imposing child gauge invariance. Let

\[
\mathcal H_f(C)=-\tfrac12\Delta_Y+\tfrac12\omega^2|Y|^2+V_{F,f}(CH_p)
=\omega\mathcal N_f(C)
\tag{3}
\]

be the scalar-center supersymmetric oscillator on the full fast 64-Majorana module. There are two real off-block color planes, hence 32 bosonic coordinates and 32 complex fermionic oscillators. Its unique zero line is \(\Pi_0(C)\). The center Clifford module is retained as a spectator.

For smooth physical fields compactly supported in (2), extend the flat pullback by zero in B and Y. Impose

\[
\Pi_0(C)\phi(C,B,\cdot)=0\quad\text{for almost every }(C,B).
\tag{4}
\]

Then the complete physical Hamiltonian form satisfies

\[
\boxed{
q_3[\Psi]\ge
\langle\phi,h_2^{\rm amb}\phi\rangle+
\frac34\int\omega(C)\langle\phi,\mathcal N_f(C)\phi\rangle\,dC
-2^{15}\int R^{-2}|\phi|^2.
}
\tag{5}
\]

Inner products in the integral include every child and fast variable. In particular **the coefficient of the full child energy is exactly one**. No error proportional to a chosen child eigenvalue or to its entire kinetic norm occurs. Every oscillator grade is retained; (4) is orthogonality to the complete scalar-center fast ground line, not exclusion of a spatial region.

Residual U(1) neutrality makes every nonzero fast grade even. Consequently \(\mathcal N_f\ge2\) on (4). The result also extends to the closure of these constrained test fields in the physical form domain whenever the right-hand forms are finite. It does not assert that projecting an arbitrary tube-supported form vector with \(1-\Pi_0\) preserves the tube or its boundary condition.

## 1. Why this scalar-normal chart is legitimate

At a fixed flag, all components in (1) are trace-orthogonal. The constraint in (2) is the scalar-center normal condition, not \(\sum_i[C_iH_p+B_i,Y_i]=0\). Its equivariance under SU(3) and spatial Spin(9) is exact.

For a candidate flag define

\[
C_i(p)=\operatorname{Tr}(H_pX_i),\qquad f_X(p)=\sum_i C_i(p)^2.
\]

The stationarity equation of f is precisely \(\sum_i C_iY_i=0\): infinitesimal off-block flag variations have \(\dot H=[W,H]\), and the first variation is \(2\sum_i C_i\operatorname{Tr}([W,H]Y_i)\).

This flag is unique among decompositions satisfying (2). Here are quantitative details rather than an assumption of uniqueness. Write \(x=C\otimes h+E\) in a trace-orthonormal color basis, with h representing H_p. Then \(Eh=0\) and

\[
\|E\|\le |B|+|Y|<\epsilon R,
\qquad \epsilon=2^{-12}+2^{-20}<1/2048.
\]

The top color-covariance eigenvector is unique. Its perpendicular eigenvector equation bounds its angle from the h line by \(\epsilon/(1-\epsilon^2)\); its distance from one of \(\pm h\) is therefore less than \(2\epsilon\). Two possible chart flags must have their H matrices within \(4\epsilon\), with the same sign: \(\operatorname{Tr}(H_pH_{p'})=(3\operatorname{Tr}(pp')-1)/2\ge-1/2\) excludes opposite near-unit vectors.

In a flag graph \(p(z)=(z,1)(z,1)^*/(1+|z|^2)\), \(z\in\mathbb C^2\), centered at one candidate, the pure scalar configuration has

\[
f_{CH_p}(z)=R^2\frac{(1-|z|^2/2)^2}{(1+|z|^2)^2}.
\]

For \(|z|\le1/8\) its real Hessian is at most \(-4R^2 I\). Indeed the radial eigenvalue divided by R squared is \((-6+39t-9t^2)/(1+t)^4\), \(t=|z|^2\le1/64\), and the other eigenvalue is \(-6(1-t/2)/(1+t)^3\). Both are below -4.

The bounds \(\|DH_p\|\le5\), \(\|D^2H_p\|\le10\) on this graph give \(\|D^2 f_X\|\le70|X|^2\). Polarization bounds the Hessian perturbation by \(70(2\epsilon+\epsilon^2)R^2<R^2\). Strict concavity thus gives at most one stationary flag in that ball; the covariance estimate puts every competing chart flag inside it. The Jacobian below is nonsingular, so addition is a local diffeomorphism and, modulo the residual block group, is injective on (2). The image is an invariant open tube.

This construction does not identify the flag with the previous intrinsic projector or with the source's true-normal foot. Those maps are retained unchanged. Only the new chart and its explicit normal equation are used here.

## 2. Exact density, including the moving center direction

Fix a flag frame with \(H_p=\operatorname{diag}(-1,-1,2)/\sqrt6\). Let \(\mathfrak n\) be its four-dimensional real off-block Hermitian space. Define the positive operator

\[
\mathcal Y=\sum_i |Y_i\rangle\langle Y_i|\quad\text{on }\mathfrak n,
\qquad B_n=\sum_i n_iB_i.
\]

Write \(\mathcal B_n\) for left multiplication by the upper two-by-two B_n on the complex off-block column, viewed as a self-adjoint real operator. Its norm is at most |B|. Up to a constant gauge-orbit volume, the **exact** density relative to dC dB dY is

\[
\boxed{
 j(C,B,Y)=\omega^4\det_{\mathbb R^4}M,
\qquad M=I-\frac{\mathcal B_n}{sR}-\frac{\mathcal Y}{R^2}.
}
\tag{6}
\]

In particular j depends on Y. Substituting the fixed-spatial-axis density from the source would miss its last term.

To verify (6), let \(D=[W,H_p]\) for an off-block anti-Hermitian gauge tangent W. This identification has determinant \(s^4\). For the normal constraint \(F=n\cdot Y\), its differential on an ambient variation is

\[
DF[\dot X]=n\cdot\dot Y+R^{-1}\sum_i\dot C_iY_i.
\]

On the gauge tangent \([W,X]\), \(\dot C_i=-\langle D,Y_i\rangle\), while \(n\cdot[W,CH_p+B]=RD-\mathcal B_nD/s\). Thus

\[
DF([W,X])=RMD.
\]

The induced slice-volume factor is \(\det(I+\mathcal Y/R^2)^{1/2}\). The determinant of the orthogonal normal gauge map divides \(|\det(RMs)|\) by that same factor, by the coarea identity for DF. Their product is (6). This proves the formula without treating the moving normal plane as constant. On (2), \(\|M-I\|<b_0/s+R^{-2}<1/2\), so the determinant is positive.

The unitary pullback is \(\phi=V^{1/2}j^{1/2}\Psi|_{\rm slice}\), with V the fixed orbit-volume constant and normalized gauge Haar measure. Local frames of n-perpendicular space are related by orthogonal changes and do not change (6).

## 3. The complete kinetic form loses no child derivative

Before gauge directions are added, the induced slice metric has the exact form

\[
 |dB|^2+|D Y|^2+|dC|^2+R^{-2}|Y\cdot dC|^2.
\tag{7}
\]

Here DY is the transverse metric connection; differentiating n dot Y=0 gives the last term. There is no cross term involving dB. In coordinates on the transverse bundle, inversion of (7) yields the B and Y Euclidean derivative norms plus a nonnegative horizontal center square.

Including gauge directions cannot subtract either of those norms. For a positive block metric \(\begin{psmallmatrix}A&B_g\\B_g^*&D_g\end{psmallmatrix}\), its inverse quadratic form is

\[
 \alpha^*A^{-1}\alpha+
 (\beta-B_g^*A^{-1}\alpha)^*
 (D_g-B_g^*A^{-1}B_g)^{-1}
 (\beta-B_g^*A^{-1}\alpha).
\tag{8}
\]

Gauge equivariance replaces beta by the actual fermionic infinitesimal gauge action. The second square remains nonnegative, with all fast and slow fermions included. Residual block equivariance causes no change in the inequality. Dropping this square and the horizontal center square is a lower estimate, not a gauge fixing of their values to zero.

After the flat pullback, the remaining derivative terms are

\[
\frac12\sum_{a\in(B,Y)}
\|\partial_a\phi-\tfrac12(\partial_a\log j)\phi\|^2.
\]

Integration by parts on compactly supported fields gives the scalar correction

\[
W_j=\tfrac18|\nabla_{B,Y}\log j|^2+
\tfrac14\Delta_{B,Y}\log j.
\tag{9}
\]

It obeys \(W_j\ge-512R^{-2}\). For an explicit budget, \(\|M^{-1}\|\le2\), \(\|D_BM[u]\|\le\|u\|/(sR)\), and \(D_B^2M=0\). The 27 child derivatives therefore contribute at most \(432/(s^2R^2)=288/R^2\) to \(|\Delta\log j|\). For the 32 Y derivatives,

\[
\|D_YM[v]\|\le2|Y|\|v\|/R^2,
\qquad \|D_Y^2M[u,v]\|\le2\|u\|\|v\|/R^2,
\]

so their total contribution is at most \(512/R^2+2048/R^4\). Already at R>=16 the combined bound is \(808/R^2\). The positive first term in (9) can be discarded; the stated 512 is a safe weaker constant. No center derivative of j needs a sign estimate, because the entire center square was retained as nonnegative before it was dropped.

Consequently the original kinetic form is bounded below by

\[
\boxed{\tfrac12\|\nabla_B\phi\|^2+
\tfrac12\|\nabla_Y\phi\|^2-512\int R^{-2}|\phi|^2.}
\tag{10}
\]

There is no multiplicative loss on the child kinetic energy and no requirement to differentiate an internal eigenvector.

## 4. Exact block expansion of the potential

The two-block grading has \([\mathfrak n,\mathfrak n]\subset\mathfrak k_0\), \([\mathfrak k_0,\mathfrak n]\subset\mathfrak n\). Set

\[
A_{ij}=C_i[H_p,Y_j]-C_j[H_p,Y_i],
\quad D_{ij}=[B_i,Y_j]-[B_j,Y_i].
\]

The original quartic potential, with its coefficient one-half on unordered pairs, is exactly

\[
V_B(X)=U(B)+V_B(Y)+
\sum_{i<j}\operatorname{Re}\langle[B_i,B_j],[Y_i,Y_j]\rangle+
\tfrac12\sum_{i<j}\|A_{ij}+D_{ij}\|^2.
\tag{11}
\]

There is no cubic off-block term. The scalar normal condition gives \(\sum\|A_{ij}\|^2=\omega^2|Y|^2\). The elementary bound \(\|[A,B]\|\le2\|A\|\|B\|\) gives

\[
\sum\|D_{ij}\|^2\le8|B|^2|Y|^2,
\quad
\left|\sum\langle[B_i,B_j],[Y_i,Y_j]\rangle\right|
\le2|B|^2|Y|^2.
\]

Keeping V_B(Y)>=0 and the D-square nonnegative yields

\[
V_B(X)\ge U(B)+
\left(\tfrac12\omega^2-2\sqrt2\omega|B|-2|B|^2\right)|Y|^2.
\tag{12}
\]

The full Yukawa operator decomposes exactly into the child term, scalar-center fast term, internal-background fast term, and the term linear in Y. There is no child-center coupling from B, since H_p commutes with its su(2) block. The last two terms obey

\[
\|V_{F,f}(B)\|\le8\sqrt2|B|,
\qquad \|V_F(Y)\|\le16\sqrt3|Y|.
\tag{13}
\]

For the first bound, the real off-block adjoint matrix has Hilbert--Schmidt square \(2|B|^2\). Tensoring its Clifford coefficient with the sixteen gamma components gives square \(32|B|^2\) in real dimension 64; the full Clifford bilinear norm is one-fourth of its trace norm. Cauchy--Schwarz gives (13). The second bound is the already established full SU(3) Yukawa estimate. Both include all parities and all occupations.

## 5. Absorb the error in the actual fast-excited sector

Use Young's inequality with \(\eta=1/64\):

\[
16\sqrt3|Y|\le\frac\eta2\omega^2|Y|^2+
\frac{384}{\eta\omega^2}.
\]

Since |B|/omega<b_0, put

\[
\alpha=4\sqrt2 b_0+4b_0^2+1/64<1/56.
\]

The scalar bosonic oscillator is \(H_{osc}=\omega(N_B+16)\), and \(\mathcal N_f=N_B+N_F\) relative to its filled fermionic ground state. Hence \(V_{osc}\le H_{osc}\le\omega(\mathcal N_f+16)\) as forms. Combining (10)--(13) gives, before imposing (4),

\[
q_3[\Psi]\ge\langle h_2^{amb}\rangle+
\int\omega\big[(1-\alpha)\mathcal N_f-16\alpha-8\sqrt2b_0\big]|\phi|^2
-(512+16384)\int R^{-2}|\phi|^2.
\tag{14}
\]

The negative scalar term in this formula is not discarded on a fast-ground input.

On the residual neutral space each bosonic creation or fermionic particle/hole creation has one of two opposite, equal-magnitude central charges. The vacuum is neutral. A neutral state therefore has even total occupation; grade one is absent. Thus on (4), \(\mathcal N_f\ge2\), and

\[
(1-\alpha)\mathcal N_f-16\alpha-8\sqrt2b_0
\ge(1-9\alpha-4\sqrt2b_0)\mathcal N_f
\ge\tfrac34\mathcal N_f.
\]

For the last inequality, \(9/56+6/4096<1/4\) suffices. Also 512+16384<2^15. This proves (5), with no assumption about an internal spectral gap.

## Domain and evidence boundary

The calculation starts with compactly supported smooth equivariant fields, so every density integration by parts is literal. Averages of the complete child supercharges define a nonnegative closed ambient child form; this is distinct from squaring a single child charge on a color-charged vector. No child singlet restriction may be inserted: a fast excitation can carry SU(2) color that is canceled by a charged child.

In a bounded Y tube, condition (4) is the zero moment against the restricted scalar vacuum, using zero extension. It can equivalently be formulated as orthogonality to its normalized restriction in the tube Hilbert space. The constrained form domain is dense in that constrained Hilbert space by smooth moment correction. This does not make it a reducing subspace of the physical Hamiltonian, and gives no license to neglect boundary currents in a global Feshbach construction.

The new inequality preserves internal energy rather than replacing it with zero. Its companion [angular fast-gap estimate](su3-angular-fast-gap.md) quantifies how much of that energy fast angular excitations may trade away. Neither note computes the signed interaction on the surviving fast-ground channel, controls regions outside (2), or proves an eigenstate. No numerical example, independent audit or subagent execution is claimed.

Canonical operator and oscillator input: the pinned source SU(2) manuscript, `lem:form` and its ambient calculation; the threshold manuscript, `fast:neutral-square` and `lem:fast-line`; and the cache [full Yukawa bound](charge-occupation-localization.md). The new scalar-normal density and kinetic split are proved above, not identified with the different fixed-axis or true-normal formulas.
