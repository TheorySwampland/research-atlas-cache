# Exact mixed-Yukawa energy transfer and a source-image physical gap

Date: 2026-10-28. Sharp-shifted-gap continuation after `8898a329c499c8f92636f2f8083da94c92b058f3`.

**Status:** an evaluated transition theorem for an actual coupling of the original SU(3) Hamiltonian, including every charged child output. It gives exact first and second child-energy transfer moments, uniform higher transfer moments, and a local full-physical-form gap on its properly supported source image. It is not an inverse on the entire physical complement and does not determine the total binding correction.

## 1. The actual vertex and its full source Gram

Use the scalar-normal coordinates of [the complete child-energy comparison](su3-scalar-normal-kinetic-split.md). Fix C!=0, n=C/|C| and omega=sqrt(3/2)|C|. The fast variable Y lies in n-perpendicular tensor the four-real-dimensional off-block color space. Thus Y has 32 real coordinates. Keep the full 64-Majorana fast fiber and the slow fiber F_48 tensor F_16, consisting of the SU(2) child and the center.

In a trace-orthonormal color basis let t_0=diag(-1,-1,2)/sqrt(6), t_b=(sigma_b/sqrt(2)) direct-sum 0 for b=1,2,3, and let a,c denote off-block colors. The structure constants are defined by [t_A,t_B]=i f_(ABC)t_C. The part of the **original Yukawa operator** linear in Y is

\[
V_Y=i\sum_{I,a,b,c,\alpha,\beta}
 f_{abc}Y_I^a\Gamma^I_{\alpha\beta}
 \theta_s^{b\alpha}\theta_f^{c\beta},\qquad b=0,1,2,3.
\tag{1}
\]

The two possible placements of the slow color in the original i/2 bilinear have been combined in (1); the factor i is therefore important. Overall Yukawa sign conventions change the sign of this vertex but not any Gram or energy-transfer statement below. All Majoranas satisfy {theta_A,theta_B}=delta_(AB).

Let chi_0(C) be the normalized scalar-center fast vacuum. In a fast-first graded tensor convention, define the source map

\[
S_C\psi=V_Y(\chi_0(C)\otimes\psi),\qquad
J_C=\sqrt{\omega/192}\,S_C.
\tag{2}
\]

The fixed grading sign can be included in the fast vectors; no slow parity is omitted. We prove the exact identities

\[
\boxed{S_C^*S_C=\frac{192}{\omega}I,\qquad
J_C^*J_C=I,\qquad \mathcal N_f(C)J_C=2J_C.}
\tag{3}
\]

These hold on the entire slow coefficient space, not just a selected fermionic polarization. The child-color part and the center-color part of the source are orthogonal, and each contributes 96/omega to S_C^*S_C. In particular this actual vertex has a nonzero scalar Gram with no unknown smallest singular value.

### Full contraction

Let K_b=ad(t_b) on the real off-block space, with the real skew convention, and let J=K_0/sqrt(3/2). Then J^2=-I and J commutes with every K_b. Directly in the complex doublet realization,

\[
T_{bd}:=\operatorname{Tr}_{\mathbb R^4}(K_b^tK_d)=
\begin{cases}2\delta_{bd},&b,d\in\{1,2,3\},\\6,&b=d=0,\\0,&\text{otherwise}.\end{cases}
\tag{4}
\]

The child formula is twice the complex trace metric on a doublet; the center has four real frequencies of magnitude sqrt(3/2). Also

\[
\sum_{a,c,e}f_{abc}f_{ade}J_{ce}=0\quad\text{for all }b,d\in\{0,1,2,3\}.
\tag{5}
\]

Indeed its symmetric part in b,d is the trace of a skew matrix against a symmetric one. Its antisymmetric part is proportional to Tr(J[K_b,K_d]). The bracket lies in the child su(2), which is trace-orthogonal to the central J; brackets involving b=0 vanish.

The scalar fast vacuum has covariances

\[
\langle Y_I^aY_J^{a'}\rangle_0=
\frac{\delta_{aa'}}{2\omega}(\delta_{IJ}-n_In_J),
\qquad
\langle\theta_f^{c\alpha}\theta_f^{d\beta}\rangle_0
=\tfrac12\delta_{cd}\delta_{\alpha\beta}
+\tfrac{i\epsilon}{2}J_{cd}\Gamma(n)_{\alpha\beta},
\tag{6}
\]

where epsilon=+1 or -1 depends only on the sign convention for the filled spin vacuum. The second term contributes zero to the source Gram by (5). Summing all eight transverse gamma directions gives 8I. Hence the fast vectors multiplying the slow generators have inner products

\[
\langle F_{b\alpha},F_{d\beta}\rangle
=\frac2\omega T_{bd}\delta_{\alpha\beta}.
\tag{7}
\]

They are mutually orthogonal: squared norm 4/omega on the 48 child indices and 12/omega on the 16 center indices. Since every theta squared is 1/2, their total is

\[
48\cdot\tfrac12\cdot\frac4\omega+
16\cdot\tfrac12\cdot\frac{12}\omega=\frac{192}\omega.
\]

One bosonic coordinate and one fast Majorana acting on the vacuum each create one excitation relative to that vacuum. This proves the grade-two statement in (3). Residual neutrality and gauge covariance hold because (1) is the original gauge-invariant vertex and the vacuum is a residual-gauge singlet. In particular the child-adjoint output is accompanied by its compensating fast color; it is not projected away.

## 2. Exact child-energy transfer

Write h=h_2^amb tensor I_center and V=V_(F,2)(B). It is essential that the output operator h includes all child colors. The child kinetic and quartic terms commute with each individual Majorana. In the child fiber,

\[
V=\tfrac i2\theta^tM_B\theta,\quad
M_B=\sum_I\operatorname{ad}(B_I)\otimes\Gamma^I,
\quad \operatorname{Tr}(M_B^tM_B)=64|B|^2.
\]

Clifford anticommutation gives the exact identities

\[
\begin{aligned}
[h,\theta_l]&=-i\sum_m(M_B)_{lm}\theta_m,\\
\sum_{l=1}^{48}\theta_lh\theta_l&=24h-2V,\\
\sum_{l=1}^{48}[h,\theta_l]^*[h,\theta_l]&=32|B|^2I.
\end{aligned}
\tag{8}
\]

For the last identity, M_B^t M_B is real symmetric, so only the Clifford anticommutator survives. The trace factor uses the actual normalized SU(2) adjoint Casimir 4 and the spinor gamma trace 16. Center Majoranas commute with h and sum to 8I when squared.

Combining (7)--(8) proves on the common form core

\[
\boxed{J_C^*hJ_C=h-\frac1{24}V.}
\tag{9}
\]

If h psi=e psi and psi is normalized, then

\[
\boxed{
\langle J_C\psi,(h-e)J_C\psi\rangle=-\frac1{24}\langle\psi,V\psi\rangle,
\qquad
\|(h-e)J_C\psi\|^2=\frac23\langle\psi,|B|^2\psi\rangle.
}
\tag{10}
\]

No sum over only discrete output levels is used. The spectral measure of h on J_C psi includes every allowed charged eigenstate and any continuous component. These are concrete Clifford/source identities, not a claim of novelty for the general commutator sum-rule method. For that background see Harrell--Stubbe, [Trace identities for commutators, arXiv:0903.0563](https://arxiv.org/abs/0903.0563), Section 2 and Proposition 3.1. Here (8)--(10) are derived directly for the original normalization.

## 3. A uniform, explicit second-radius budget for the source eigenstate

Suppose the input psi belongs to a child ordinary type mu with

\[
\mu_2>16\sqrt2-2,\qquad
\beta_\mu=\sqrt{3/8}(\mu_2-16\sqrt2+2)>0.
\]

The proved ambient coercivity applies in particular to this physical input:

\[
q_2[\psi]\ge\tfrac14\|\nabla_B\psi\|^2+
\beta_\mu\langle |B|\rangle_\psi.
\tag{11}
\]

For h psi=e psi it gives <|B|><=e/beta_mu. There is also the explicit higher bound

\[
\boxed{
\langle1+|B|^2\rangle_\psi\le
\mathfrak M(e,\mu):=(1+e/\beta_\mu)^2+\frac1{8\beta_\mu}.
}
\tag{12}
\]

To prove it put rho=(1+|B|^2)^(1/2). For a bounded radial Lipschitz F, the exact eigenfunction localization identity is

\[
q_2[F\psi]=e\|F\psi\|^2+\tfrac12\int |\nabla F|^2|\psi|^2.
\tag{13}
\]

Use bounded increasing approximations to F=rho^(1/2), with derivative square at most 1/(4rho). Equation (11) and monotone convergence give

\[
\beta_\mu\langle |B|\rho\rangle\le e\langle\rho\rangle+1/8.
\]

Since rho<=|B|+1 and rho^2<=|B|rho+rho, (12) follows. The approximants preserve the exact angular and gauge types; no moment of the unknown state has been assigned an unevaluated constant. The resulting |B|psi in L2 also justifies the first commutator domain in (10). Higher domains follow from the argument in Section 5.

For the exact full child spectral projector, (10)--(12) now give

\[
\boxed{
\|\mathbf1_{\{h\le e-\Delta\}}J_C\psi\|^2
\le\frac{2\mathfrak M(e,\mu)}{3\Delta^2},\qquad\Delta>0.
}
\tag{14}
\]

This is a downward **transition weight**, not a gap assertion for the entire charged spectrum. Its square-root energy width is O(e/mu_2+1), rather than O(e). Along mu_2>=c_0 k, e<=E_0 k^(4/3), it is O(k^(1/3)). The signed first moment in (10) is different from the expectation of (e-h)_+; the latter is bounded by sqrt(2 mathfrak M/3), not set equal to the signed expression.

## 4. A full physical source-image gap at the actual eigenenergy

This section puts the source into the original physical chart rather than treating the frozen fiber as the full parent operator.

First make the fast source properly supported. Choose a real radial smooth cutoff zeta(|Y|), equal to one near zero, supported in |Y|<1 and not identically zero. Rotational invariance of the 32-dimensional Gaussian implies that inserting zeta squared in the bosonic contraction (6) multiplies every Gram entry (7) by the same scalar

\[
g_\zeta(C)=2\omega\int\zeta(|Y|)^2Y_1^2|g_\omega(Y)|^2\,dY>0.
\]

Here Y_1 is any unit real fast coordinate and g_omega is the normalized bosonic Gaussian. Define

\[
J_C^\zeta=g_\zeta(C)^{-1/2}\zeta(|Y|)J_C.
\tag{15}
\]

Then J_C^zeta remains exactly isometric and satisfies (9) and the child identities (10): h does not differentiate C or Y, and the entire slow Gram is unchanged after normalization. It no longer has one exact bosonic occupation grade. Instead its fast fermion occupation is exactly one and its bosonic wavefunction is odd, so the full untruncated occupation satisfies

\[
\langle J_C^\zeta v,\mathcal N_fJ_C^\zeta v\rangle\ge2\|v\|^2.
\tag{16}
\]

In particular Pi_0 J_C^zeta=0 exactly. This is an exact properly supported source, not a small Gaussian tail declared to vanish. All higher odd bosonic grades created by the cutoff are retained.

Let u(C) be a smooth, compactly center-supported coefficient field taking values in the actual energy-e child eigenspace of type mu, tensored with the full center Clifford module. Choose 0<=eta<=1, eta(t)=1 for t<=1/2 and eta(t)=0 for t>=3/4. Put

\[
v_C(B)=\eta(|B|/(b_0R))u(C,B),\qquad
\phi(C,B,Y)=J_C^\zeta v_C,
\quad b_0=2^{-12}.
\tag{17}
\]

Use the exact unitary inverse pullback of the previous scalar-normal chart to obtain the physical parent field Psi. Its support has strict margins from the child and fast boundaries. The construction is gauge equivariant; all components of u are child singlets, while the source creates compensated charged child/fast pairs. A partition in angular charts, or the covariant fast-vacuum section, makes the same construction on the full center bundle.

Assume R>=R_0 on the support, where

\[
\boxed{R_0\ge\max\{2^{20},\ 4e/(b_0\beta_\mu)\}.}
\tag{18}
\]

Then the **original full physical form** satisfies

\[
\boxed{q_3[\Psi]\ge(e+\sqrt{3/2}\,R_0)\|\Psi\|^2.}
\tag{19}
\]

Here e is the actual source child eigenenergy, not the nonsharp envelope E_rho from the preceding continuation. In the high-angular regime e=O(k^(4/3)), mu_2 bounded below by a positive multiple of k, the sufficient radius in (18) is O(k^(1/3)), with its displayed fixed geometric constants.

For the proof, (11) and the support plateau imply, fiberwise in C,

\[
\|v_C\|^2\ge(1-2e/(\beta_\mu b_0R))\|u(C)\|^2\ge\tfrac12\|u(C)\|^2,
\qquad
\langle v_C,|B|v_C\rangle\le\frac{2e}{\beta_\mu}\|v_C\|^2.
\tag{20}
\]

The exact scalar cutoff identity (13), now with F=eta, gives q_2[v_C]>=e||v_C||^2; its cutoff current is nonnegative and is not omitted with an incorrect sign. Using (9), the full Yukawa norm bound 8sqrt(3)|B|, and (20),

\[
\langle J_C^\zeta v_C,hJ_C^\zeta v_C\rangle
\ge\left(e-\frac{2e}{\sqrt3\beta_\mu}\right)\|v_C\|^2.
\tag{21}
\]

Apply the previous full physical comparison to phi in (17). Equations (16) and (21) give

\[
q_3[\Psi]-e\|\Psi\|^2\ge
\int\left(\tfrac32sR-\frac{2e}{\sqrt3\beta_\mu}-2^{15}R^{-2}\right)\|v_C\|^2\,dC,
\quad s=\sqrt{3/2}.
\tag{22}
\]

Condition (18) bounds each of the two negative terms by sR_0/4. This proves (19). Center and gauge derivative squares, including derivatives of the source, its radial normalization and the moving chart, were retained as nonnegative in the inherited comparison before being dropped. They are not replaced by a putative small operator-domain residual.

The source image is not a reducing subspace of H_3. Thus (19) does not claim that all fast-excited vectors have a natural-scale gap at e, nor that the inverse on this variational source space equals the full Feshbach inverse. It is a real physical-form conclusion for this explicitly constructed family. Covariance allows ordinary rotation projection within the family; no nonlocal superspin preservation is asserted.

## 5. Arbitrary fixed power of downward-transition suppression

There is a stronger uniform version of (14). For a family of normalized source eigenvectors with

\[
\mu_2\ge c_0k,\quad 0<e\le E_0k^{4/3},\quad k\to\infty,
\tag{23}
\]

and any fixed positive integer N,

\[
\boxed{
\|(h-e)^N J_C\psi\|\le C_N k^{N/3},\qquad
\|\mathbf1_{\{h\le e-\Delta\}}J_C\psi\|^2
\le C_N^2\left(\frac{k^{1/3}}{\Delta}\right)^{2N}.
}
\tag{24}
\]

The constants depend on c_0,E_0,N, but not on k, the source magnetic component or C. The same child statement holds for J_C^zeta before a child spatial cutoff. There is no assertion that the constants remain bounded as N tends to infinity, and no exponential estimate is inferred.

Here is a proof including the uniform graph-domain input. Scale B=k^(1/3)Y, hbar=1/k. The child operator becomes

\[
P_{\hbar}=-\tfrac12\hbar^2\Delta_Y+U(Y)+\hbar V_{F,2}(Y),\qquad
P_{\hbar}u=\mathcal E u,\quad\mathcal E=e/k^{4/3}\le E_0.
\tag{25}
\]

Equation (11) becomes q_(P_hbar)>=||hbar grad||^2/4+b<|Y|>, with a positive b depending only on c_0, for all sufficiently large k. For rho=(1+|Y|^2)^(1/2), bounded approximations to rho^(p/2) in the eigenfunction identity give

\[
M_{p+1}\le(1+E_0/b)M_p+\frac{\hbar^2p^2}{8b}M_{p-2},
\qquad M_p=\int\rho^p|u|^2.
\tag{26}
\]

For negative exponents use M_p<=1. Induction proves uniform bounds for every fixed position moment. Only radial multipliers were used, so the angular coercivity remains available at every step.

Every fixed polynomially weighted semiclassical derivative is uniformly bounded as well:

\[
\|\rho^s(\hbar\partial_Y)^\alpha u\|\le C_{s,\alpha}.
\tag{27}
\]

For detail, first obtain weighted first derivatives from the eigenfunction energy identity and the bound on the linear negative Yukawa term. From (25), hbar squared Delta u is a polynomial of degree at most four times u, with uniformly bounded coefficients depending on mathcal E and hbar<=1. The Fourier inequality controlling second derivatives by the Laplacian, applied to rho^s u with smooth truncation, gives weighted second derivatives. Its weight-gradient term is absorbed by the standard Fourier interpolation ||hbar grad w||<=epsilon||hbar squared D squared w||+C_epsilon||w||. Differentiate (25) by (hbar partial)^alpha. Its right side contains derivatives of u of order at most |alpha| with polynomial weights, because U and V_F are polynomial. The same second-derivative estimate advances the order by two; the intervening first derivative follows by interpolation. Induct simultaneously over all fixed weights. Cutoffs are removed using (26) and weak lower semicontinuity. This proves (27) without a fixed-window Schwartz constant being assumed uniform in k.

Normal order differential words in Y and hbar D_Y. A commutator of P_hbar with any such polynomial matrix word introduces at least one factor of hbar. This is immediate for its kinetic and scalar quartic terms; the matrix commutator with V_F also has the explicit prefactor hbar. Therefore, for each child Majorana,

\[
\operatorname{ad}_{P_\hbar}^{N}(\theta_l)
=\hbar^N A_{N,l}(Y,\hbar D_Y;\hbar),
\tag{28}
\]

where A_(N,l) is a finite polynomial differential word with coefficients uniformly bounded for 0<hbar<=1. Equations (27)--(28), the source Gram (7), and h psi=e psi give

\[
(h-e)^N\theta_l\psi=\operatorname{ad}_{h}^{N}(\theta_l)\psi,
\qquad
\|\operatorname{ad}_{h}^{N}(\theta_l)\psi\|\le C_N k^{N/3}.
\]

This proves the first part of (24). The second is the spectral theorem, including continuous output spectrum. The argument also supplies the required repeated domains for these identities.

## 6. A source response without assuming a positive full inverse

For the coefficient reference A_C=h+omega N_f(C), define on an exact source eigenvector

\[
v_L=\sum_{r=0}^{L-1}\frac{(-1)^r(h-e)^r}{(2\omega)^{r+1}}J_C\psi.
\]

Its exact residual is

\[
\boxed{(A_C-e)v_L-J_C\psi
=\frac{(-1)^{L-1}(h-e)^L}{(2\omega)^L}J_C\psi.}
\tag{29}
\]

Equation (24) bounds its norm by C_L[k^(1/3)/(2omega)]^L. The first step has the explicit bound sqrt(2 mathfrak M/3)/(2omega). No small child denominator, spectral gap between child eigenvalues, projection onto a singlet output, or positive resolvent assumption is used. The response retains all child output and is constructed from the original vertex rather than an illustrative oscillator coupling.

Equation (29) is a source approximation for h+omega N_f, not the full parent Hamiltonian. It does not compute the complete energy correction after adding the other original quartic, fast-background Yukawa, gauge-metric, density and derivative terms. A small transition tail, even to every fixed power, does not exclude a small spectral denominator; this is why (24) alone is not advertised as a Feshbach inverse theorem.

## Conclusion and evidence boundary

The actual mixed-Yukawa coupling now has an exact scalar Gram and an evaluated downward-energy budget. Its properly supported physical source image has a gap above the actual child energy already at the natural high-angular radius, while the companion [charged-threshold bridge](su2-charged-threshold-bridge.md) handles the entire local fast complement at a larger, subenergy radius.

Neither result determines the total signed ground-channel interaction, controls every repeated return through all other vertices, or supplies a global reducing complementary inverse. No new higher-rank eigenstate or original all-rank point-spectrum resolution is claimed. All calculations here are analytic identities and uniform estimates; no numerical example, new diagonalization, independent audit or machine verification was used.
