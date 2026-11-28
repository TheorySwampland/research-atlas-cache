# Actual quantum source of the anisotropic shape correction

Date: 2026-11-28. This note identifies the first anisotropic normal
correction of the **same occupied-well candidate**. It includes the
actual high-weight angular reduction, the full fast-plus-Cartan
transport, and the kinetic connection needed to keep the compulsory
dark projector fixed. The resulting condition contains the full
internal resolvent. A nonzero uncorrected vertex is not substituted
for that condition.

The input matrices are the actual \(M_0,M_1,R,R_1\) of
[the shape jet](shape-transport-jet.md), with the signs fixed by
[the complete rotating transport](rotating-orbit-transport.md).
The full principal normal form and nonresonance are also checked in
[the quantum dark-kernel note](quantum-dark-kernel.md).
The corrected finite matrix is certified by
[quantum_shape_correction.py](quantum_shape_correction.py);
its physical restriction is proved in
[the quantum representation calculation](quantum-kernel-representation.md).

## Actual normal coordinate

Work first at unit equilateral side, so
\[
\rho=\frac1{\sqrt2},\qquad j=\frac{\sqrt3}{2},\qquad E_0=\frac92.
\]
In the positive-polar shape section write the two-column center matrix
as \(Q=E B\), with fixed orthonormal \(E=(e_1,e_2)\) and
\[
B=\rho I+\frac1{\sqrt2}
\begin{pmatrix}
q_b+q_a&q_s\\
q_s&q_b-q_a
\end{pmatrix}.
\tag{Q.1}
\]
The three entries are all the shape coordinates of the actual
rank-four angular reduction. The scalar principal Hamiltonian of
[the occupied well](occupied-rotating-well.md), (W.26), has expansion
\[
p_j=E_0+\frac12(p_b^2+p_a^2+p_s^2)
 +\frac92q_b^2+\frac{21}{4}(q_a^2+q_s^2)+O(3).
\tag{Q.2}
\]
Thus the full normal frequencies are
\[
3,\quad \nu,\quad \nu,\qquad \nu^2=\frac{21}{2}.
\tag{Q.3}
\]
There is no principal position-momentum cross term in these
canonical shape coordinates. In particular, \(q_a\) is an actual
mass-one normal coordinate; it has not been extracted by holding an
unpaid shear or coadjoint degree of freedom fixed.

On \(q_b=q_s=0\), put \(q=q_a\). Then
\[
u=\frac{1+q}{\sqrt2},\qquad v=\frac{1-q}{\sqrt2},\qquad
q=\frac{u-v}{\sqrt2}.
\]
The exact restriction of the amended potential is
\[
\begin{aligned}
\mathcal U_j(q)
={}&1+q+2\sqrt{1-q+q^2}\\
&+\frac34\left((1+q)^{-2}+(1-q)^{-2}\right)\\
={}&\frac92+\frac{21}{4}q^2+\frac38q^3+O(q^4).
\end{aligned}
\tag{Q.4}
\]
Its cubic term is scalar in the complete internal fiber. Other
scalar metric and mixed cubic terms of the full three-mode problem
are retained below as scalar sources; they are not claimed absent.

## Exact angular reduction at the required order

An order-\(\epsilon\) matrix not included in \(G_0\) would change the
quantum denominator. It is therefore necessary to audit the
high-weight angular reduction rather than infer it from a classical
trajectory.

Let \(H=\operatorname{Spin}(7)\) fix the position plane and take the
actual coherent vector
\[
v_k=[(e_1+i e_3)\wedge(e_2+i e_4)]^k
\in V_{(k,k,0,0)}.
\]
For real infinitesimal rotations with
\(M_{ij}e_i=e_j,\ M_{ij}e_j=-e_i\), direct differentiation of this
tensor gives the exact identities
\[
\begin{aligned}
M_{13}v_k=M_{24}v_k&=-ikv_k,\\
M_{12}v_k&=-M_{34}v_k,\\
M_{14}v_k&=-iM_{34}v_k,\qquad
M_{23}v_k=iM_{34}v_k,\\
M_{1\alpha}v_k&=-iM_{3\alpha}v_k,\qquad
M_{2\alpha}v_k=-iM_{4\alpha}v_k,\quad \alpha\ge5.
\end{aligned}
\tag{Q.5}
\]
Every nonscalar generator on the right belongs to \(\mathfrak h\).
For an actual body intertwiner
\(A\in\operatorname{Hom}_H(V_{(k,k,0,0)},\mathcal F)\), evaluation
therefore gives
\[
A(Mv_k)=\tau_H(M)A(v_k),\qquad M\in\mathfrak h.
\tag{Q.6}
\]
The right side is bounded on the complete fixed occupation fiber,
independently of \(k\). Thus only the two displayed scalar
\(-ik\) terms can contribute at order \(\epsilon\) to a kinetic
cross term between a parent angular derivative and an internal
angular generator.

For completeness, the pure-parent quadratic term is already
controlled by the exact Casimir calculation (W.23)--(W.25):
on every stable body component its transverse angular matrix is
\((k^2+6k)I+O(1)\). The \(O(1)\) remainder and its required shape
derivatives are uniformly bounded. With \(\epsilon k=j\), its
order-\(\epsilon\) contribution is consequently the scalar
\[
\sigma_{\mathrm{ang}}(G)I
=3j\,\operatorname{tr}(G^{-1})I.
\tag{Q.7}
\]
At the unit well it equals \(6\sqrt3\,I\), and its derivative in
\(q_a\) is zero.

The angular metric at \(Q=(u e_1,v e_2)\) has coefficients
\(u^2\) on the \(1\alpha\) rotations, \(v^2\) on the \(2\alpha\)
rotations, and \(u^2+v^2\) on the \(12\) rotation. Applying
(Q.5) to its parent-internal cross terms leaves exactly
\[
-\frac{j}{u^2}J_{13}^{\mathrm{int}}
-\frac{j}{v^2}J_{24}^{\mathrm{int}}
\tag{Q.8}
\]
at order \(\epsilon\). The internal generator contains both the
projected root rotation and the full Cartan rotation. The sign is
the same parent-minus-internal sign as in the independently
checked full-charge Ward identity. All other parent first
generators in these cross terms contribute at order
\(\epsilon^2\).

There is no hidden order-\(\epsilon^{3/2}\) matrix from a change of
the body evaluation model. In the fixed position plane the
in-plane root frame change commutes with \(H\), so its complete
\(H\)-module and the coherent evaluation map are independent of
shape. The angular integration factor depending on shape is
scalar. The normalized evaluation metric in the orbit note is
a scalar times \(I+O(k^{-1})\); its unitarization is also shape
independent. Conjugating the order-\(\epsilon\) matrix by it changes
that matrix only at order \(\epsilon^2\).

The shape-angular metric cross term deserves a separate check
because a first shape derivative scales as \(\epsilon^{-1/2}\).
In (Q.1) it is
\[
\langle E\,dB,\Omega E B\rangle
=\operatorname{tr}(dB^t\Omega_{EE}B).
\tag{Q.9}
\]
At \(B=\rho I\) this vanishes for every symmetric \(dB\).
For diagonal \(B,dB\) it vanishes identically, including throughout
the \(q_a\) direction. Rotations out of the position plane have
zero cross term as well. Shape derivatives of the other
mechanical cross coefficients start at order \(\epsilon^2\)
after normal scaling. They do not add a missing \(q_a\)-momentum
matrix to the order being considered.

Finally the actual root frames have
\(S_r^\dagger dS_r=0\) for their in-plane shape motion. The
corresponding derivative of the transverse in-plane boson is
longitudinal and has zero compressed matrix. Thus the intrinsic
root Berry connection in \(q_a\) is zero; the labeled Cartan
frame has none. The Yukawa and angular terms together are exactly
\[
G(u,v)=\frac i4\chi^tM(u,v)\chi,\qquad
G_q=\frac i4\chi^tM_q\chi,\qquad M_q=\frac{M_1}{\sqrt2}.
\tag{Q.10}
\]
Here all 56 real Majoranas are retained, with
\(\{\chi_I,\chi_J\}=2\delta_{IJ}\).
Equations (Q.5)--(Q.10) pay the nonscalar first coefficient and its
anisotropic derivative. They do not assume that every geometric
term of the quantum operator is scalar.

## Moving compulsory projector

For any complex antisymmetric matrix \(X\), use the linear spin lift
\[
\widehat X=\frac14\chi^tX\chi,\qquad
[\widehat X,\widehat Y]=\widehat{[X,Y]}.
\tag{Q.11}
\]
For real \(X\) this is anti-Hermitian. The actual compulsory
projector is \(P_{\mathcal D}(q)=(1-\Gamma_{R(q)})/2\).
At the well set
\[
R_q=\frac{R_1}{\sqrt2},\qquad
\mathsf K=R_qR^t-RR_q^t.
\tag{Q.12}
\]
Since \(R^tR_q=0\), one has \(\mathsf K R=R_q\).
In the original three-root flavor basis its only nonzero block is
\[
\mathsf K_{\mathrm f}
=\frac12
\begin{pmatrix}
0&1&1\\-1&0&0\\-1&0&0
\end{pmatrix}\otimes I_8;
\tag{Q.13}
\]
it acts trivially on the Cartan generators.

Choose the local spin rotation \(\mathscr U(q)\) with
\(\mathscr U(0)=I\) and
\(\mathscr U(0)^*\mathscr U'(0)=\widehat{\mathsf K}\) which
carries the fixed residual plane to \(R(q)\).
This root-flavor rotation is scalar in the eight spinor indices
and commutes with the actual \(\operatorname{Spin}(7)\) fixing
the position plane. It therefore transports the residual
\(1\oplus7\) split as well as chirality:
\(\mathscr U(q)^*P_7(q)\mathscr U(q)=P_7(0)\), and likewise for
\(P_1\). There is no independent missing derivative of \(P_7\)
when the corrected coefficient is subsequently tested in the
actual residual seven-dimensional channel.
Writing the same field as \(\Psi(q)=\mathscr U(q)\Phi(q)\)
fixes \(P_{\mathcal D}\) at its value \(P_-\) at zero.
It also changes the kinetic energy to
\[
-\frac{\epsilon^2}{2}
\left(\partial_q+\mathscr U^*\mathscr U'\right)^2.
\tag{Q.14}
\]
This derivative term cannot be omitted while changing the
projector.

Scale \(q=\sqrt\epsilon\,z\). The first internal matrix is
\(G_0=i\widehat{M_0}\), and put
\[
N=M_q+[M_0,\mathsf K].
\tag{Q.15}
\]
The complete order-\(\epsilon^{3/2}\) internal term in this
normal coordinate is
\[
\boxed{\quad z\,i\widehat N-\widehat{\mathsf K}\,\partial_z.\quad}
\tag{Q.16}
\]
The derivative of \(\mathscr U^*\mathscr U'\) and its square
enter at order \(\epsilon^2\), not at the displayed order.
The scalar cubic and scalar density terms remain in the scalar
normal operator.

For oscillator annihilation and creation operators
\[
z=\frac{a+a^\dagger}{\sqrt{2\nu}},\qquad
\partial_z=\sqrt{\frac\nu2}(a-a^\dagger),
\]
the exact internal coefficients are
\[
\boxed{
\mathscr V_+=\frac{i\widehat N+\nu\widehat{\mathsf K}}
{\sqrt{2\nu}},\qquad
\mathscr V_-=\frac{i\widehat N-\nu\widehat{\mathsf K}}
{\sqrt{2\nu}}.
}
\tag{Q.17}
\]
These two matrices are different. A classical real trajectory
does not determine their kernels separately.

## A direct check on the uncorrected source

The off-\(P_-\) part of \(N\) is fixed by its columns
\[
V=(I-RR^t)NR.
\]
In the same seven-block order as the shape certificate, these
columns are
\[
V=
\begin{pmatrix}
g_4\\
(g_4-\sqrt3g_3)/2\\
(g_4+\sqrt3g_3)/2\\
-\sqrt6 I_8/2\\
0\\0\\
-\sqrt6 I_8/2
\end{pmatrix}.
\tag{Q.18}
\]
The matrices \(g_3,g_4\) are the actual real antisymmetric
normal Clifford generators, not scalar phases. Exact products give
\[
V^tV=6I_8,\qquad
R_q^tR_q=\frac12I_8,\qquad
V^tR_q=-\frac{\sqrt3}{2}g_4.
\tag{Q.19}
\]
Consequently the complex column \(iV+\nu R_q\) in the raising
source has **complex-bilinear** Gram
\[
(iV+\nu R_q)^t(iV+\nu R_q)
=-\frac34I_8.
\tag{Q.20}
\]
The mixed symmetric term vanishes because \(g_4^t=-g_4\).
Thus the complete raw source is not a pure annihilator.
Equation (Q.20) does not, however, prove that the same corrected
well field leaves the compulsory projector. The internal
homological equation must be solved first.

## Correction of the same candidate

Let the leading normal field be the full three-mode ground
\(\phi_0\) times a coherent internal vector \(a\) satisfying
\[
G_0a=ga,\qquad a\in\mathcal K_{\mathrm{orbit}}.
\]
The zero-transport family previously constructed has \(g=0\).
This refers to the lowest **normal** state for that internal
eigenvalue, not necessarily the lowest eigenvalue of the whole
matrix well.

The projection of the order-\(\epsilon^{3/2}\) equation onto
one \(q_a\) quantum and no other normal quantum is
\[
(G_0-g+\nu)b_1
=-\mathscr V_+a-\sigma_+a.
\tag{Q.21}
\]
Here \(\sigma_+\) denotes any scalar normal source in this
projection. The scalar angular energy (Q.7), the other ground
oscillator energies, and the chosen internal energy cancel in
this shifted equation. Its denominator is the **full** internal
operator, including every degeneracy and Cartan state.
The companion nonresonance calculation proves that it is invertible.

Using \(G_0a=ga\) in (Q.17) gives the exact coherent identity
\[
\mathscr V_+a
=\frac{G_qa+(G_0-g+\nu)\widehat{\mathsf K}a}
{\sqrt{2\nu}}.
\tag{Q.22}
\]
Therefore the actual off-dark correction of this same candidate is
\[
\boxed{
P_+b_1=
-\frac1{\sqrt{2\nu}}\,
P_+\left[(G_0-g+\nu)^{-1}G_q+
\widehat{\mathsf K}\right]a,\qquad P_+=1-P_-.
}
\tag{Q.23}
\]
The scalar source in (Q.21) contributes
\(-(\sigma_+/\nu)a\), which \(P_+\) annihilates.
This is the precise reason that scalar terms cannot change
(Q.23); they have not been silently removed from the normal
equation.

The unprojected \(G_q\) must stay inside this resolvent. In
particular, replacing (Q.23) by a test of
\(P_+\mathscr V_+a\), or projecting the intermediate internal
states first, would solve a different problem.

The many-fermion resolvent on this source has an exact finite
matrix reduction. Let \(\mathsf J\) solve
\[
\nu\mathsf J+i[M_0,\mathsf J]=iM_q.
\tag{Q.24}
\]
The spin-lift identity (Q.11) yields
\[
(G_0-g+\nu)\widehat{\mathsf J}a=G_qa.
\]
Thus
\[
\boxed{
P_+b_1=-\frac1{\sqrt{2\nu}}\,
P_+\widehat{\mathsf J+\mathsf K}\,a.
}
\tag{Q.25}
\]
This formula includes the derivative of the actual compulsory
projector and all coherent virtual internal transitions.
The same \(\mathsf J\) works for each internal eigenvalue \(g\).

The Sylvester certificate finds
\[
\left[(I-P_{\mathrm{act}})
(\mathsf J+\mathsf K)R\right]^t
\left[(I-P_{\mathrm{act}})
(\mathsf J+\mathsf K)R\right]
=-\frac{675}{7664}I_8,
\tag{Q.26}
\]
where \(P_{\mathrm{act}}\) is the actual 32-generator orbit-active
space. The transpose is again complex bilinear. This corrected
coefficient, rather than (Q.20), is the input to the complete
physical kernel proof in the companion representation note.

## Consequence and scope

The required one-mode source has now been identified in the
**complete three-mode quantum well**. Its principal coordinate,
high-weight angular coefficient, intrinsic shape connection and
moving-projector connection have each been accounted for.
Another normal creator has an orthogonal oscillator output and
cannot cancel the particular coefficient in (Q.23). The two
degenerate anisotropic directions are retained in the full
equation; projection onto one of them is only a test of that
same equation.

The companion representation proof makes (Q.25) injective on
the entire physical orbit-dark module, including its
\(G_0=0\) subspace. Consequently a nonzero candidate of the
stated lowest-normal form cannot retain the undeformed
compulsory dark projector through this first correction.
The actual complete-band reconstruction begins with
\(I+O(\epsilon)\). It cannot cancel an
order-\(\sqrt\epsilon\) internal correction inside the triangle
band.

The unrestricted correction exists: it acquires a bright
component. No absence of an unrestricted well quasimode follows.
This calculation also does not identify that component with
an outgoing coefficient. Transport through the forbidden
region, the complete crest kernel, the child SU(2) spectral
decomposition and the coherent sum over all asymptotic channels
remain necessary for the original embedded-eigenstate question.
