# A quantitative sharp threshold and a power-law radius for the complete fast gap

Date: 2026-10-28. Quantitative charged-gap continuation after `597cef09ec054bf2f4c512d5fc1894035082e8be`.

**Status:** analytic continuation. The unspecified charged spectral deficit in the earlier sharp shifted gap is replaced by a uniform power-law bound. The theorem concerns the original physical Hamiltonian on its specified constrained local tube, not a reducing global fast complement. It neither proves a parent bound state nor completes a global remainder comparison.

## 1. Main result

Fix constants 0<c<=A<infinity and ordinary parent labels rho satisfying

\[
\rho_3\ge ck,\qquad \rho_1\le Ak,
\qquad k\longrightarrow\infty.
\tag{1}
\]

No convergence to one prescribed ray is required. Write

\[
f_\rho=F(\rho_2/k,\rho_3/k,\rho_4/k),\qquad
s=\sqrt{3/2},\qquad w_k=k^{5/6}\sqrt{\log(k+2)}.
\tag{2}
\]

Let tau_rho be the lowest allowed physical SU(2)+1 ordinary channel energy. The new quantitative estimate is

\[
\boxed{\left|\tau_\rho-k^{4/3}f_\rho\right|
\le C(c,A)w_k.}
\tag{3}
\]

The lower side in fact has error O(k^(5/6)) without the logarithm. Under the pinned full-operator ordinary-sector exterior theorem, tau_rho equals inf sigma_ess(H_(3,rho)) for these sufficiently large labels. That identification remains an explicit inherited premise; the channel estimate (3) itself does not need it.

There are constants C_0(c,A), V(c,A), independent of every fast grade, for which the complete compatible child/fast coefficient space obeys

\[
\boxed{h_2^{amb}\ge k^{4/3}f_\rho-C_0k^{5/6}
-Vk^{1/3}\mathcal N_f.}
\tag{4}
\]

This retains all child color representations, all child energies and all fast occupation numbers. It is not a cutoff at a fixed or slowly growing occupation.

In the scalar-normal tube and scalar-fast-ground orthogonality domain of [the complete child-energy comparison](su3-scalar-normal-kinetic-split.md), there is an effective constant C_*(c,A) such that

\[
\boxed{R_0\ge\max\{2^{20},C_*w_k\}
\quad\Longrightarrow\quad
q_3[\Psi]\ge(\tau_\rho+sR_0)\|\Psi\|^2.}
\tag{5}
\]

Here the support is R>=R_0, |B|<2^(-12)R, |Y|<1, with C dot Y=0, and the zero-extended flat pullback is fiberwise orthogonal to the full scalar fast vacuum. Under the exterior identification, (5) is centered at the **actual** ordinary-sector essential threshold.

Unlike the previous existence statement R_k=o(k^(4/3)), this gives the sufficient power law

\[
R_0=O_{c,A}(k^{5/6}\sqrt{\log(k+2)}),\qquad
R_0/\tau_\rho=O_{c,A}(k^{-1/2}\sqrt{\log(k+2)}).
\tag{6}
\]

The constants are obtained from finite inequalities in this note and its companion. They are not optimized, and no numerical value for a particular sector is computed. This still does **not** give a whole-complement sharp-threshold gap at the natural k^(1/3) radius.

## 2. A rate for the exact physical SU(2) variational trial

The pinned [SU(2) semiclassical trial](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-semiclassical-trial.md) supplies a globally defined gauge-invariant harmonic polynomial of exact ordinary type (m_1,m_2,m_3,0):

\[
P_m=\Delta_1^{(m_1-m_2)/2}\Delta_2^{(m_2-m_3)/2}D^{m_3},
\qquad m_1\ge m_2\ge m_3\ge0,
\quad m_1\equiv m_2\equiv m_3\pmod2.
\tag{7}
\]

Here z_i^a=Y_(2i-1)^a+iY_(2i)^a, Delta_1=z_1 dot z_1, Delta_2=(z_1 dot z_1)(z_2 dot z_2)-(z_1 dot z_2)^2 and D=det(z_i^a). If q_1>=q_2>=q_3 are the eigenvalues of Y^tY, then

\[
\Delta P_m=0,\qquad |P_m(Y)|^2\le\prod_iq_i^{m_i},
\tag{8}
\]

with equality at the paired real frame Y_*^i=sqrt(q_i)e_(2i-1). These algebraic facts and the existence of a fixed normalized Spin(9) times SU(2) invariant vector s_0 in F_48 are inherited with their explicit constructions. No asymptotic group projection is introduced here.

We now give a rate uniform through repeated target radii and a zero third weight. Suppose m_2>=ck and m_1<=Ak. Put u_i=m_i/k and choose a minimizing ordered q^0 for F(u), allowing q_3^0=0 when u_3=0. Let

\[
\overline E=9(A+1)^{4/3},\qquad Q=2\overline E^2/c^2,
\quad \delta_k=2^{10}\sqrt{\log(k+2)/k}.
\tag{9}
\]

For sufficiently large k, delta_k<=1. The minimizer has

\[
q_2^0\ge c^2/(2\overline E),\qquad q_1^0\le Q,
\qquad u_i/q_i^0\le2\sqrt Q
\]

for positive u_i. The last ratio is defined as zero when u_i=q_i^0=0. These follow from the kinetic and pair terms at the minimizer and its stationary equation.

Set

\[
q_i^*=q_i^0+(4-i)\delta_k,\qquad
\alpha_i=u_i/q_i^*,\qquad 0\le\alpha_i\le2\sqrt Q.
\tag{10}
\]

All three q_i^* are positive, their consecutive gaps are at least delta_k, and their departure from the possibly degenerate optimum has cost

\[
\frac12\sum_i u_i^2/q_i^*+\sum_{i<j}q_i^*q_j^*
\le F(u)+16(Q+1)\delta_k.
\tag{11}
\]

Indeed the kinetic part only decreases when the radii increase; the quartic increase is bounded directly by the six linear increments and three quadratic increments. In particular no inverse small third weight is used.

Choose a real C-infinity function vartheta, equal to one on [-1/16,1/16], zero outside (-1/8,1/8), with 0<=vartheta<=1 and |vartheta'|<=32. Put

\[
\chi_k(q)=\prod_i\vartheta((q_i-q_i^*)/\delta_k),\qquad
A_k(Y)=\chi_k(q(Y))\exp\left[-\frac k2\sum_i\alpha_iq_i(Y)
-\frac k2\sum_i(q_i(Y)-q_i^*)^2\right],
\quad f_k=A_kP_m.
\tag{12}
\]

The support is strictly inside positive distinct shapes, so A_k extends to a smooth compactly supported invariant function. Its support remains in |Y| squared<=S:=3(Q+4). This moving shape cutoff replaces the two successive, unquantified limits of the old trial. It is permitted to use a localization exponent k rather than k^rho with rho<1, because on this shrinking support q-q^* tends to zero; the resulting derivative term is evaluated explicitly below.

### Normalization with only polynomial loss

Let Z_k=||f_k|| squared and H_* =sum_i m_i(log q_i^*-1). Equations (8) and log t-t+1<=0 give

\[
|P_m|^2\exp[-k\sum_i\alpha_iq_i-k|q-q^*|^2]
\le e^{H_*}e^{-k|q-q^*|^2}.
\tag{13}
\]

There is also the explicit lower bound

\[
\boxed{Z_k\ge v_{27}e^{-4}\kappa^{27}\delta_k^{81}k^{-27}e^{H_*},
\qquad \kappa=2^{-30}(1+A)^{-1}(1+Q)^{-10},}
\tag{14}
\]

where v_27 is the volume of the unit ball in R^27.

For detail, use the ball |Y-Y_*|<=kappa delta_k cubed/k. At its center, |Delta_1|>=delta_k, |Delta_2|>=delta_k squared and |D|>=delta_k^(3/2). On a unit neighborhood let M_Y=1+sqrt(S). Direct differentiation bounds the gradients of these three polynomials by 4M_Y, 32M_Y cubed and 24M_Y squared, respectively. On the stated smaller ball each factor remains at least half its center magnitude. The logarithmic derivative of |P_m| squared is bounded by

\[
Ak(8M_Y+64M_Y^3+96M_Y^2)\delta_k^{-2}.
\]

The choice of kappa makes its variation at most one. The linear exponential and quadratic shape exponential each change by at most one as well. The eigenvalue perturbation bound |q(Y)-q^*|<=2sqrt(S)|Y-Y_*|+|Y-Y_*| squared places the ball inside chi_k=1. Thus the integrand is at least exp(H_*-4), and integrating that ball proves (14). This elementary normalization does not require a nondegenerate angular stationary-phase Hessian.

### Full kinetic budget

For a harmonic polynomial P and real compact A,

\[
\int|\nabla(AP)|^2=\int|P|^2|\nabla A|^2.
\tag{15}
\]

It follows by integrating the divergence of A squared Re(conjugate(P) grad P). Thus no angular kinetic term is omitted. At a regular shape, grad q_i dot grad q_j=4q_i delta_ij. For A_(0,k), the exponential factor of (12),

\[
\frac1{2k^2}|\nabla\log A_{0,k}|^2
=\frac12\sum_iq_i[\alpha_i+2(q_i-q_i^*)]^2.
\tag{16}
\]

On the support, |q_i-q_i^*|<=delta_k/8 and alpha_i<=2sqrt(Q). Consequently (16), together with the original quartic U=sum_(i<j)q_iq_j, differs from the target expression in (11) by at most

\[
[16(Q+4)^{3/2}+(Q+4)]\delta_k.
\tag{17}
\]

Cutoff derivatives have a stronger bound than is needed. They are supported where |q-q^*|>=delta_k/16, and

\[
|\nabla\chi_k|\le64\sqrt S/\delta_k,
\qquad e^{-k\delta_k^2/256}=(k+2)^{-4096}.
\]

Let G_0=sqrt(S)(2sqrt(Q)+1). Equations (13)--(14), the support volume at most v_27 S^(27/2), and expansion of |grad(chi_k A_(0,k))| squared bound the absolute contribution of both cutoff terms to the normalized kinetic energy divided by 2k squared by

\[
C_{cut}\delta_k^{-83}k^{27}(k+2)^{-4096}
\le C_{cut}k^{-4000},
\quad C_{cut}=e^4S^{27/2}\kappa^{-27}(64G_0\sqrt S+2048S).
\tag{18}
\]

The last inequality uses delta_k>=k^(-1/2). It is intentionally very coarse; no asymptotic remainder of unknown sign is left in it.

Multiply the normalized f_k by the fixed invariant fermion s_0 and return to B=k^(1/3)Y. These are actual smooth physical vectors of exact type (m_1,m_2,m_3,0). Their Yukawa expectation is zero pointwise: each coefficient is a color-adjoint expectation in a gauge singlet. Combining (11), (15)--(18) yields

\[
\boxed{e_2(m,0)\le k^{4/3}F(m/k)+C_U(c,A)w_k,}
\tag{19}
\]

where one sufficient fully defined constant is

\[
C_U=2^{10}[16(Q+4)^{3/2}+17(Q+4)]+C_{cut}.
\tag{20}
\]

The notation e_2(m,0) here uses the ordinary triple m, fourth ordinary coordinate zero, and color spin zero. The rate is uniform through repeated weights and m_3=0. It is not claimed sharp. The formula gives a large analytic constant, not a numerical eigenvalue enclosure.

## 3. The actual lowest ordinary channel has a quantitative threshold

The source's ordinary channel criterion permits an exact physical polynomial type m whose first three coordinates differ from (rho_2,rho_3,rho_4) by at most two, while meeting the parity condition in (7). For integral labels, round rho_2 and rho_4 upward to the parity of rho_3; for half-integral labels first subtract one-half and use the relative Clifford 8_s constituent. The bounded-shift construction and Spin(8) interlacing are proved in the pinned trial note, Section “Optimal ordinary channel”.

For sufficiently large k these types lie in m_2>=ck/2 and m_1<=(A+1)k. Apply (19) with c/2,A+1. The elementary Lipschitz bound for F on a positive-second-weight cone changes k^(4/3)F by only O(k^(1/3)) under the bounded label shifts. This proves the upper side of (3), with a constant C_T depending only on c,A.

For its lower side, every allowed child ordinary type satisfies mu_i>=rho_(i+1)-2 for i=1,2,3. Choose an energy ceiling E_cap=9(A+1)^(4/3)+1. Sectors above E_cap k^(4/3) already exceed the desired lower bound. Below that ceiling, the companion [quantitative charged estimate](su2-quantitative-charged-threshold.md), Section 6, bounds mu_1/k explicitly from the energy and mu_2>=ck/2. Its estimate (4) with tau=0 is therefore uniform over the **whole** channel infimum. Monotonicity and the same Lipschitz control of F prove

\[
\tau_\rho\ge k^{4/3}f_\rho-C_T'k^{5/6}.
\tag{21}
\]

Together (19)--(21) prove (3), without sampling child spectra or assuming that only finitely many labels matter a priori.

Only the further substitution

\[
\tau_\rho=\inf\sigma_{ess}(H_{3,\rho})
\tag{22}
\]

uses the previously identified full-parent exterior theorem at rho_3>4, as recorded in the pinned [ordinary threshold proof](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-semiclassical-trial.md). It is not deduced from the model alone in this continuation. All subsequent references to the actual parent threshold are conditional on (22).

## 4. A uniform slope after summing every fast grade

The previously established full gauge and rotation constraints on grade j give

\[
\mu_i\ge\rho_{i+1}-j-2\quad(i=1,2,3),\qquad \tau\le j/2.
\tag{23}
\]

We now use the **quantitative** charge dependence, rather than fixing j before a limit. For j<=ck/4 and k>=8/c, the child has mu_2>=ck/2. In every sector below E_cap k^(4/3), Section 6 of the companion provides a common upper bound on mu_1/k. Let C_L,C_G be its constants (22) with this bound and the energy ceiling. Sectors above the ceiling again need no further estimate.

Define v_i=max(0,(rho_(i+1)-j-2)/k). This is an ordered triple with v_2>=c/2. A Lipschitz constant L_p for F on first coordinate <=A+1 and second coordinate >=c/2 can be chosen as in the companion, Section 5. Then

\[
F(\mu_1/k,\mu_2/k,\mu_3/k)
\ge F(v)\ge f_\rho-\sqrt3L_p(j+2)/k.
\]

The charge term is bounded, on these grades, by

\[
\tau(\tau+1)k^{-2/3}
\le(c/16+1/2)j k^{1/3}.
\tag{24}
\]

Consequently (4) holds on all low grades with

\[
C_0=C_L+2\sqrt3L_p,
\quad V\ge\sqrt3L_p+C_G(c/16+1/2).
\]

For j>ck/4, exact ambient nonnegativity is enough. Increase V once so that

\[
V\ge4F_p/c,\qquad F_p=9(A+1)^{4/3}\ge f_\rho.
\tag{25}
\]

Then the right side of (4) is nonpositive on every such grade. This proves (4) **for all j**, with no finite-grade truncation. The subdivision is only a proof of an operator-form lower bound. It is not a projection of the physical theory.

## 5. Return to the original physical local form

The inherited scalar-normal comparison, with the exact physical density and all child and transverse kinetic derivatives retained, is

\[
q_3[\Psi]\ge\langle h_2^{amb}\rangle+
\tfrac34s\langle R\mathcal N_f\rangle-2^{15}\langle R^{-2}\rangle.
\tag{26}
\]

Apply it to the original supported field first. Only its commuting right-hand forms are then decomposed into child color/type and fast grade on the zero-extended coefficient space. Thus the fact that a spectral projection can create out-of-tube tails does not lead to an unaccounted integration by parts. This is exactly the existing constrained-form convention.

Equations (4) and (26) give

\[
q_3[\Psi]\ge(k^{4/3}f_\rho-C_0k^{5/6})\|\Psi\|^2+
\langle(3sR/4-Vk^{1/3})\mathcal N_f\rangle
-2^{15}\langle R^{-2}\rangle.
\tag{27}
\]

Let C_T be the upper-threshold constant of Section 3 and choose

\[
\boxed{C_* =4(C_0+C_T+2V)/s.}
\tag{28}
\]

At R>=R_0 as in (5), the coefficient of N_f in (27) is positive. Residual central neutrality and exact vacuum orthogonality imply N_f>=2. Since log(k+2)>1 and k>=1, the three losses C_0k^(5/6), C_T w_k and 2V k^(1/3) sum to at most (C_0+C_T+2V)w_k, which is at most sR_0/4. At the fixed entrance radius, 2^15/R_0 squared is at most sR_0/4 as well. Using (3) in (27) now proves

\[
q_3[\Psi]-\tau_\rho\|\Psi\|^2
\ge sR_0\|\Psi\|^2.
\]

This is (5). It extends to the same closed constrained local Dirichlet form as (26). The whole fermionic carrier and every charged compensating channel remain present.

## 6. Consequence for the research route

The preceding sharp shifted gap contained D_k=(E_k-L_k)_+ and proved only D_k=o(k^(4/3)). The finite Gauss-error inequality, explicit Husimi variance, and quantitative invariant trial now remove that unevaluated convergence modulus. They give a uniform threshold error and a sufficient radius with the concrete exponent 5/6 and square-root logarithm. The all-grade estimate (4) also avoids introducing a separate occupation cutoff in the final bound.

This advances one necessary ingredient for comparing the physical remainder with the established k squared R^(-5) repulsion. It does not itself estimate that remainder or change the sign theorem for the complete fifth-order coefficient model. In particular a constrained local gap is still not a global Feshbach inverse. The interacting fast-ground graph, projection and chart currents, other configuration regions and the actual relative higher-order form error remain open.

The natural-radius theorem already obtained on the specific mixed-Yukawa source image has a different scope and is unchanged. Neither it nor (5) proves that the whole complement has a natural-radius gap. No positive parent eigenstate, global point-spectrum exclusion or original all-rank resolution is claimed.

This continuation uses analytic inequalities and an exact physical trial construction, not numerical examples or a new diagonalization. Only necessary internal coefficient, domain, normalization and uniformity checks were performed. No independent review, formal verification or unavailable subagent execution is claimed.
