# Actual internal transport on the forbidden Lagrangian

Date: 2026-11-28. This note connects the previously determined
normal-well coefficient to the **actual leading Agmon transport**.
It constructs its convergent analytic germ, including the full
coherent internal eigenspace, and derives its complete complex
charge identity. The first residual-seven coefficient is exactly
the corrected quantum coefficient already computed.

The continuation used here is the Euclidean Hamilton flow of the
actual triangle branch. A real-time unitary evolution, an arbitrary
complex path, and a Hermitian Gram continued to complex arguments
are not substituted for that flow. The actual mixed-breathing path
and its outgoing-shore test are treated in
[the forbidden path](forbidden-path.md).

This pays a local leading-transport bridge. It does not yet pay
the exponentially accurate injection of the complete matched
quantum field into this transport, nor the common kernel of
the observations on all crest patches.

## Actual Hamiltonian and imaginary time

At unit equilateral side put
\[
\rho=1/\sqrt2,\qquad j=\sqrt3/2,\qquad E_0=9/2.
\]
The isosceles invariant shape plane has the exact amended potential
\[
\mathcal U_j(u,v)
=\sqrt2u+\sqrt2\sqrt{u^2+3v^2}
 +\frac{j^2}{2u^2}+\frac{j^2}{2v^2}.
\tag{F.1}
\]
An actual forbidden characteristic on the well-energy unstable
Lagrangian obeys
\[
\begin{aligned}
u'&=\eta_u,&v'&=\eta_v,\\
\eta_u'&=\partial_u\mathcal U_j,&
\eta_v'&=\partial_v\mathcal U_j,\\
-\tfrac12(\eta_u^2+\eta_v^2)+\mathcal U_j&=E_0.
\end{aligned}
\tag{F.2}
\]
Primes mean Euclidean time \(s\). These are the Hamilton equations
with \(p_u=i\eta_u,p_v=i\eta_v\) and \(t=-is\), with the
unstable well boundary condition as \(s\to-\infty\).

In particular, independent values of \((u,v,\eta_u,\eta_v)\)
cannot be selected at a convenient crossing. A general actual
isosceles branch has both near-well rates
\[
q_b\sim B e^{3s},\qquad q_a\sim A e^{\nu s},
\qquad \nu^2=21/2.
\tag{F.3}
\]
The pure strong-unstable choice \(B=0\) must not be promoted to
an outgoing route merely because it reaches the \(P_4\) crest.
The path note tests the actual child and spectator imaginary
momenta and selects the appropriate mixed branch instead.

The angular velocities in physical Hamilton time are
\(j/u^2,j/v^2\). In Euclidean time their angles are complex:
\[
\theta_1'=-i\,j/u^2,\qquad \theta_2'=-i\,j/v^2.
\tag{F.4}
\]
Thus the co-moving angular frame is a complex Spin(9) frame.
The fixed angular momentum is still the original real \(j\).

## Analytic unstable graph and its coordinates

This local construction uses all three shape directions,
including shear. In the mass-one coordinates of
[the full normal calculation](quantum-dark-kernel.md), the
Euclidean Hamilton vector field is analytic and has linear
eigenvalues
\[
\pm3,\quad\pm\nu,\quad\pm\nu.
\]
Write \(\Omega=\operatorname{diag}(3,\nu,\nu)\).
There is a real analytic parameterization
\[
(q,\eta)=\mathcal X(z),\qquad
\mathcal X(z)=(z,\Omega z)+O(|z|^2),
\qquad
D_\Omega\mathcal X=F_E(\mathcal X),
\tag{F.5}
\]
where
\[
D_\Omega=3z_b\partial_{z_b}
+\nu z_a\partial_{z_a}+\nu z_s\partial_{z_s}.
\]
Here \(F_E\) is the actual Euclidean Hamilton vector field,
including the shape metric.

For completeness this analytic assertion has a direct
coefficient proof. At total degree \(n\ge2\), the
parameterization equation has denominators
\(\alpha\cdot\Omega-\lambda\), where
\(\lambda\in\{\pm3,\pm\nu\}\). They are bounded below by
\[
3n-\nu>0.
\tag{F.6}
\]
After a fixed diagonalization of the linear vector field, the
inverse coefficient operator is uniformly bounded, and in fact
is \(O(n^{-1})\). If \(F_{\ge2}^{\rm maj}\) majorizes the
analytic nonlinear coefficients and \(c|z|\) majorizes the
linear parameterization, the remaining coefficients are
majorized by the analytic solution of
\[
w=C F_{\ge2}^{\rm maj}(ct+w),\qquad w(0)=w'(0)=0.
\]
The analytic implicit-function theorem applies because the
right side is of order two. This proves convergence of (F.5),
not just formal existence of its Taylor series.

The image is Lagrangian. The Hamilton flow preserves the
symplectic form, while its backward action on tangent vectors
of (F.5) contracts them to zero; the restricted form must
therefore vanish. The configuration projection has derivative
the identity at zero. It follows that
\[
\eta=dS(q),\qquad S(0)=0,\qquad
\operatorname{Hess}S(0)=\Omega,
\tag{F.7}
\]
with analytic \(S\). Conservation of energy and the well
limit give the exact local eikonal equation
\[
\tfrac12\,dS^t g(q)dS=\mathcal U_j(q)-E_0.
\tag{F.8}
\]
This is the actual positive Agmon germ.
The construction is equivariant under the shape symmetries.
Its isosceles restriction is \(z_s=0\); no artificial
single-rate parameterization is imposed on a mixed branch.

The global continuation of a particular path and the possible
caustics of a complete three-dimensional fan are separate from
this local graph construction. Along an actual path the
phase-space characteristic and its internal transport remain
the relevant objects even when a configuration projection
requires another phase chart.

## Complete internal coefficient

Let \(\chi\) comprise all 56 real Majoranas of one triangle
circulation, including both Cartan colors, with
\(\{\chi_I,\chi_J\}=2\delta_{IJ}\). Put
\[
\widehat X=\tfrac14\chi^tX\chi.
\]
All transposes below are complex bilinear. In the faithful
quaternionic coefficient realization this is the
\(\sharp\) transpose, which leaves the physical scalar \(i\)
unchanged.

The leading matrix transport coefficient on the actual
Agmon graph is denoted by \(\mathcal G(z)\). It is the full
triangle subprincipal coefficient with its actual slow
momentum substituted, including angular and shape connections.
Its scalar part is separated below. The nonscalar part is a
quadratic Clifford operator and is analytic near the well.
This follows from the actual first-band formula in
[the quantum source](quantum-shape-source.md), not from
selecting a fermion polarization.

On the isosceles graph the intrinsic in-plane shape connection
vanishes, and the coefficient is explicitly
\[
\mathcal G(u,v)=i\widehat{M(u,v)}.
\tag{F.9}
\]
Here \(M(u,v)\) is exactly (J.5)--(J.7) of
[the actual shape calculation](shape-transport-jet.md):
\[
\begin{aligned}
T(u,v)&=\tfrac12\left[
\frac{j}{v^2}\sigma_3\otimes g_4
-\frac{j}{u^2}\sigma_1\otimes g_3\right],\\
M(u,v)&=
\begin{pmatrix}
-\operatorname{diag}(S_r^\sharp T S_r)&\sqrt2 B^\sharp\\
-\sqrt2 B&-I_2\otimes T
\end{pmatrix},\\
B_r&=\frac{\alpha_r\otimes S_r}{\sqrt{2r}}.
\end{aligned}
\tag{F.10}
\]
All three root blocks, both charge orientations where
appropriate, and the full Cartan block are retained.
The other circulation is obtained by the actual conjugation
symmetry; it is included as a second block, not discarded.

After removing the common scalar focusing, the internal
amplitude on (F.2) satisfies
\[
a'=-\mathcal G(u,v)a=-i\widehat{M(u,v)}a.
\tag{F.11}
\]
Its fundamental coefficient matrix is consequently
\[
A_F(u,v)=-iM(u,v).
\tag{F.12}
\]
The real-time equation has matrix \(M\); (F.12) has the
additional \(-i\). Its evolution is complex orthogonal,
not unitary. No positive Hermitian norm or real-time
observability estimate is carried over to it.

## Convergent matrix gauge for the actual transport

Let \(A_F(z)\) be the complete fundamental coefficient on
the local graph, so that
\(\widehat{A_F(z)}=-\mathcal G(z)\), and set
\(A_0=-iM_0\). There is a unique analytic matrix
\[
\mathcal O(0)=I,\qquad
D_\Omega\mathcal O
=A_F(z)\mathcal O-\mathcal O A_0.
\tag{F.13}
\]
This is a gauge for the actual transport on the unstable
Lagrangian. It is not the result of choosing independent
controls along a path.

Here is an explicit convergence argument. The eigenvalues
of \(A_0\), and hence all its differences, belong to the
number-field span
\[
\mathcal L=\mathbb Q\alpha+\mathbb Q\beta+\mathbb Q\sqrt3,
\qquad
\alpha^2=\frac{33+3\sqrt{73}}8,\quad
\beta^2=\frac{33-3\sqrt{73}}8.
\]
The exact nonresonance proved in the quantum note is
\[
\mathcal L\cap\mathbb Q=\{0\},\qquad
\nu\notin\mathbb Q+\mathcal L.
\tag{F.14}
\]
Thus for every nonzero multi-index the operator
\[
\alpha_{\rm multi}\cdot\Omega-\operatorname{ad}_{A_0}
\]
is invertible. Since \(A_0\) is Hermitian in the original
complexified real coefficient space, its adjoint action
has a fixed finite real spectrum. For degree \(n\), the
inverse has norm at most \(C/(n+1)\): this follows from
linear growth for large \(n\), and from the finite
nonzero gaps for the remaining degrees.

Write \(A_F=A_0+\sum_{m\ge1}A_m\), and let \(b_n\) be
the sum of coefficient norms of the degree-\(n\) part
of \(\mathcal O\). Its recurrence gives
\[
b_n\le\frac C{n+1}
\sum_{m=1}^n a_m b_{n-m}
\le C\sum_{m=1}^n a_m b_{n-m},
\qquad a_m=\|A_m\|_{\rm coeff}.
\tag{F.15}
\]
Consequently the coefficients are majorized by
\[
\frac{b_0}{1-C\sum_{m\ge1}a_m t^m}.
\tag{F.16}
\]
The denominator is nonzero on a sufficiently small
fixed disk. This proves analytic convergence and the
usual Taylor remainder bounds there. For every fixed
truncation degree \(N\) and derivative order \(r\),
the remainder is bounded by
\(C_{N,r}|z|^{N+1-r}\) on a smaller ball.
These are coordinate Taylor bounds, not claims of
exponentially small semiclassical remainders.

The gauge preserves the bilinear Clifford form exactly.
Indeed \(D=\mathcal O^\sharp\mathcal O\) satisfies
\[
D_\Omega D=[A_0,D],\qquad D(0)=I.
\]
The same nonresonance and analytic uniqueness imply
\[
\mathcal O^\sharp\mathcal O=I.
\tag{F.17}
\]
It commutes with the actual physical Spin(5), by
equivariance and uniqueness. Its analytic spin lift
\(\mathscr V(z)\), normalized to the identity, satisfies
\[
D_\Omega\mathscr V
=-\mathcal G(z)\mathscr V+\mathscr V G_0,
\qquad G_0=i\widehat{M_0}.
\tag{F.18}
\]
Thus the internal connection has been reduced to the
actual constant well matrix by a convergent analytic
gauge, with every Cartan and coherent multiplicity kept.

## Complete analytic leading-transport germ

In a shape density convention let \(\kappa(z)\) denote
the scalar focusing and scalar subprincipal coefficient.
At the unit well,
\[
\kappa(0)=\frac32+\nu+6\sqrt3.
\]
The last term is the already audited scalar angular
correction. For a fixed finite normal layer with
breathing occupation \(n_b\), total anisotropic
occupation \(N\), and internal energy \(g\), put
\[
E_1=\kappa(0)+3n_b+\nu N+g.
\]
The leading stationary transport equation is
\[
\left(D_\Omega+\mathcal G(z)+\kappa(z)-E_1\right)a(z)=0.
\tag{F.19}
\]
All scalar terms remain in this equation.

The scalar analytic function \(f(0)=1\) determined by
\[
D_\Omega\log f=\kappa(0)-\kappa(z)
\tag{F.20}
\]
converges directly by division by the positive
weights \(\alpha_{\rm multi}\cdot\Omega\).
Equations (F.18)--(F.20) now give the exact local
classification
\[
\boxed{
a(z)=f(z)\mathscr V(z)\,
z_b^{\,n_b}P_N(z_a,z_s),\qquad
P_N=\sum_{r+s=N}z_a^rz_s^s a_{rs},\quad
G_0a_{rs}=g\,a_{rs}.
}
\tag{F.21}
\]
Every analytic germ of (F.19) has this form. To see
completeness, apply \(f^{-1}\mathscr V^{-1}\):
the equation becomes
\[
\left(D_\Omega+G_0-g-3n_b-\nu N\right)P=0.
\]
The same number-field argument fixes the breathing
degree, total anisotropic degree, and internal
eigenvalue separately. All other Taylor coefficients
vanish in this gauge. The shear degeneracy and the
entire internal eigenspace remain in \(P_N\).

In particular each ground coefficient
\(a_0\in\ker(G_0-g)\) determines one analytic leading
transport germ. For excited normal data, all
coefficients of the same homogeneous polynomial
are transported together. A polynomial can vanish
on an individual isosceles ray. Such a ray cannot
test the complete physical normal layer.

The physical Spin(5), Weyl, parity and conjugation
conditions are imposed on this whole coherent germ.
The analytic construction is equivariant; it does
not replace those conditions by separate local
polarizations.

## The actual first residual-seven coefficient

At zero, the analytic coordinates have the same
linear part as the mass-one normal coordinates.
Hence differentiation of (F.13) in the anisotropic
direction gives
\[
\nu\mathcal O_a+i[M_0,\mathcal O_a]=-iM_q,
\qquad M_q=M_1/\sqrt2.
\]
The previously certified Sylvester matrix therefore
satisfies
\[
\mathcal O_a=-\mathsf J,\qquad
\nu\mathsf J+i[M_0,\mathsf J]=iM_q.
\tag{F.22}
\]
The spin lift has derivative
\(\partial_a\mathscr V(0)=-\widehat{\mathsf J}\).

Adapt the actual moving residual projector by the
same root-flavor rotation as in the quantum source.
Its derivative is \(\widehat{\mathsf K}\), where
\[
\mathsf K=R_qR^t-RR_q^t,\qquad R_q=R_1/\sqrt2.
\]
It transports the actual \(1,7,8\) residual
projectors together. In this adapted frame the
first internal derivative of (F.21) is consequently
\[
\boxed{
-\widehat{\mathsf J+\mathsf K}\,a_0
}
\tag{F.23}
\]
modulo a scalar multiple of \(a_0\). This is exactly
the same-candidate quantum correction, with the
normal creator normalization removed. Its internal
energy denominators have not been replaced by a
classical velocity.

The complete physical calculation in
[the vector-projected kernel proof](quantum-kernel-representation.md)
gives
\[
\ker\!\left(
P_7\widehat{\mathsf J+\mathsf K}
\big|_{\mathcal K_{\rm orbit}^{\operatorname{Spin}(5)}}
\right)=0.
\tag{F.24}
\]
For a fixed finite normal polynomial, the selected
degree-\(N+1\) anisotropic component of the actual
Agmon germ is therefore
\[
-z_b^{\,n_b}(z_aD_{a,7}+z_sD_{s,7})P_N.
\tag{F.25}
\]
The highest \(z_a\) coefficient and descending
recursion prove injectivity exactly as in the
quantum calculation. Scalar focusing, coordinate
changes of order two, and scalar normal terms
cannot cancel this selected internal component.
Breathing rows have a different breathing degree.

Thus every nonzero physical seed in such a finite
layer produces a nonzero residual-seven analytic
germ on the actual near-well Agmon Lagrangian.
The convergence proof supplies an actual remainder
for this statement. On a sufficiently small real
parameter sphere, finite-dimensional polynomial
norm equivalence gives constants \(c,C>0\) with
\[
\|P_7a(r\,\cdot)\|_{L^2}
\ge c\,r^{n_b+N+1}\|P_N\|
-C\,r^{n_b+N+2}\|P_N\|,
\tag{F.26}
\]
with the appropriate adapted projection understood.
The constants concern the specified finite layer
and the local leading transport, not the global
quantum radiation problem.

## Full complex charge and the fixed complement

The complete leading charge on the actual isosceles
Agmon graph has coefficient
\[
L=(A,C),\qquad
A_r=\sqrt{2r}\,S_r,\qquad
C_a=\Gamma(\xi_a)/\sqrt2,
\]
\[
\xi_1=i\eta_u e_1+\frac j u e_3,\qquad
\xi_2=i\eta_v e_2+\frac j v e_4.
\tag{F.27}
\]
All Cartan momenta are present. In particular their
radial components are imaginary and cannot be
set to zero while moving away from the well.
Let \(T_F=-iT(u,v)\). Directly continuing the
already paid body-frame Ward calculation, or
substituting (F.2), gives
\[
\boxed{
A_F L^\sharp=(L^\sharp)'-L^\sharp T_F.
}
\tag{F.28}
\]
For example the body momentum equation is
\[
\xi'+\Omega_F\xi=i\nabla F,\qquad
\Omega_F=-i\Omega,
\]
which follows exactly from (F.2). The fast block
uses the Kato derivative of the active root
spinor frame with the same complex body velocity.
No Hermitian-adjoint identity is used.

The energy and residual identities are
\[
LL^\sharp=E_0I,\qquad LR=0.
\tag{F.29}
\]
The first equality is the complex-bilinear charge
square
\[
F+\tfrac12\left(
-\eta_u^2-\eta_v^2+j^2/u^2+j^2/v^2
\right)=E_0,
\]
not positivity of the continued Hamiltonian.

There is also an analytic external-spinor gauge
\[
D_\Omega S=S T_F(z)-T_{F,0}S,\qquad S(0)=I.
\tag{F.30}
\]
On the isosceles graph \(D_\Omega\) has the two
actual rates \(3,\nu\). Its coefficient equations
are nonresonant by the same argument as (F.14);
the relevant external frequencies are \(0,\pm\sqrt3\).
The same majorant proves convergence.

The matrix
\(\mathcal O L_0^\sharp S\) satisfies (F.28) and
has the same value at zero as the actual \(L^\sharp\).
The rectangular coefficient equation is likewise
nonresonant: its finite frequency sums belong
to \(\mathcal L\). Analytic uniqueness gives
\[
\boxed{L(z)^\sharp=\mathcal O(z)L_0^\sharp S(z).}
\tag{F.31}
\]
Consequently the transported residual frame
\[
Z(z)=\mathcal O(z)^{-1}R(z)
\]
satisfies
\[
\boxed{
L_0Z(z)=0,\qquad Z(z)^\sharp Z(z)=I.
}
\tag{F.32}
\]
It remains in the same forty-dimensional complex
complement of the sixteen well charge generators.
That conclusion holds along continuation of the
actual regular mixed isosceles branch, by uniqueness
of its matrix ODEs. The nondegenerate charge space
has not been deleted from the physical fiber.

At first order, (F.32) predicts the exact identity
\[
L_0(I-RR^\sharp)(\mathsf J+\mathsf K)R=0.
\tag{F.33}
\]
The [finite certificate](forbidden_transport_check.py)
checks it using the complete quantum matrices.
It also checks the linearized imaginary-time Ward
identity with the actual momentum \(i\nu q_a\).
Thus the old eight-dimensional non-charge spectator
space, rather than an arbitrary new test fiber,
contains the corrected external direction.

## Exact isosceles commutant and a seven-dimensional equation

There is an additional structure along the **entire actual
isosceles graph**, not merely in its well jet. Let \(P_{23}\)
exchange the second and third fast root factors. In the
original coefficient order define
\[
\mathcal J=
\operatorname{diag}\left(
P_{23}\otimes g_4,\,
\sigma_{3,\mathrm{color}}\otimes
\sigma_{3,\mathrm{plane}}\otimes g_4
\right).
\tag{G.1}
\]
Then, for every \(u,v>0\),
\[
\boxed{
[\mathcal J,M(u,v)]=0,\qquad
\mathcal J R(u,v)=R(u,v)g_4,\qquad
\mathcal J^2=-I.
}
\tag{G.2}
\]
Indeed \(S_3=\sigma_3S_2\), \(\alpha_3=\sigma_3\alpha_2\),
and the two long-root frequencies are equal. These identities
give the required intertwining of \(B\). For the angular
block, \(\sigma_3\otimes g_4\) commutes with both
\(\sigma_3\otimes g_4\) and \(\sigma_1\otimes g_3\), since
the two anticommutations in the second product cancel.
The fast blocks satisfy the same root-exchange identity.

Analytic uniqueness in (F.13) gives
\([\mathcal J,\mathcal O]=0\). Every actual well Lanczos
frame and the normalized old non-charge frame intertwine
\(\mathcal J\) with \(g_4\). Consequently, in the fixed
forty-dimensional frame
\((F_0,F_1,F_2,F_3,W_0)\), the transported residual blocks
have the exact form
\[
Z_j=a_jI_8+b_jg_4,\qquad j=0,\ldots,4.
\tag{G.3}
\]
The coefficients are complex analytic. Equation (F.32)
becomes
\[
\sum_{j=0}^4(a_j^2+b_j^2)=1,\qquad
\sum_{j=0}^4 z_j^+z_j^-=1,\qquad
z_j^\pm=a_j\pm i b_j.
\tag{G.4}
\]
There are two paired five-vectors, not a single scalar
flavor line. Neither complex conjugation nor equality
between them is implied by (G.4).

The actual coefficient ODE can be reduced further by
a fixed change of basis. In the faithful fourteen-dimensional
realization let \(\uparrow,\downarrow\) denote the two
eigenvalues \(+i,-i\) of \(g_4\). These are coefficient
indices, not a selection of physical fermion states or
of one of the gauge circulations. A basis of the
\(\mathcal J=+i\) coefficient sector is
\[
\begin{gathered}
-r_{1,\uparrow},\quad
\frac{r_{2,\uparrow}+r_{3,\uparrow}}{\sqrt2},\quad
\frac{r_{2,\downarrow}-r_{3,\downarrow}}{\sqrt2},\\
-iC_{1,1,\uparrow},\quad -iC_{1,2,\downarrow},\quad
iC_{2,1,\downarrow},\quad iC_{2,2,\uparrow}.
\end{gathered}
\tag{G.5}
\]
The first two Cartan subscripts are color and plane-spinor.
The dual \(\mathcal J=-i\) sector is retained by the
complex-bilinear pairing.

Put
\[
d=\sqrt{u^2+3v^2},\quad c=\sqrt2u,\quad a=d/\sqrt2,\quad
p_h=\sqrt{\frac{1-u/d}{2}},\quad
q_h=\sqrt{\frac{1+u/d}{2}},\quad
\omega_1=j/u^2,\quad\omega_2=j/v^2.
\]
In (G.5), the actual forbidden matrix \(A_F=-iM\) is
the real symmetric matrix
\[
\boxed{
H(u,v)=
\begin{pmatrix}F&C^t\\ C&T\end{pmatrix},
}
\tag{G.6}
\]
where
\[
F=
\begin{pmatrix}
-\omega_2/2&0&0\\
0&\omega_2(q_h^2-p_h^2)/2&\omega_1p_hq_h\\
0&\omega_1p_hq_h&-\omega_2(q_h^2-p_h^2)/2
\end{pmatrix},
\]
\[
T=\frac12\operatorname{diag}\left(
\begin{pmatrix}-\omega_2&\omega_1\\
\omega_1&-\omega_2\end{pmatrix},
\begin{pmatrix}\omega_2&\omega_1\\
\omega_1&\omega_2\end{pmatrix}
\right),
\]
\[
C=
\begin{pmatrix}
\sqrt{2/c}&p_h/\sqrt a&0\\
0&0&q_h/\sqrt a\\
0&0&\sqrt3p_h/\sqrt a\\
0&\sqrt3q_h/\sqrt a&0
\end{pmatrix}.
\tag{G.7}
\]
All off-diagonal entries are nonnegative, and their
graph is connected for positive \(u,v\). The residual
vector in this coefficient sector is exactly
\[
r(u,v)=
\left(
\sqrt{\frac{2a-c}{2a+c}},
\sqrt{\frac{2c}{2a+c}},
0,0,0,0,0
\right)^t.
\tag{G.8}
\]
The certificate verifies (G.1)--(G.8) as parameter
identities, without sampling a path.

Let \(H_0=H(\rho,\rho)\). The real seven-dimensional
well-normalized gauge obeys
\[
\boxed{
D_\Omega O_+=H(u,v)O_+-O_+H_0,\qquad O_+(0)=I.
}
\tag{G.9}
\]
In particular the actual mixed path satisfies
\(O_+'=H(u(s),v(s))O_+-O_+H_0\).
The dual block is \(O_-=(O_+^{-1})^t\). In these paired
bases the residual vectors are
\[
\boxed{
v_+=O_+^{-1}r,\qquad v_-=O_+^t r,\qquad
v_+^tv_-=1.
}
\tag{G.10}
\]
They are real along the real isosceles Agmon graph.
The charge identity places both in the fixed
five-dimensional complement of the \(H_0\) charge
eigenvectors with eigenvalues \(0,-\sqrt3\).
The four orbit-active eigenvalues there are
\(\pm\alpha,\pm\beta\), and the old non-charge
spectator has eigenvalue \(+\sqrt3/2\).

This is a genuine small coefficient equation for the
actual endpoint data. Its cooperative unnormalized
propagator has positive entries for positive elapsed
time. That fact does **not** make the required
endpoint observation positive: (G.9) has a second,
right-hand \(H_0\) term, (G.10) uses inverse and
transpose evolutions, and the non-charge spectator
is a signed eigenvector of \(H_0\), not its Perron
eigenvector. No sign or nonvanishing assertion for
its terminal component is inferred from cooperation.

The obstruction to a uniform positive Volterra
representation is already exact at the well. Put
\(\omega=\sqrt3\). In the external row, whose
eigenvalue is \(\omega/2\), the anisotropy
Frobenius divisor for the active eigenvalue
\(-\alpha\) is
\(\nu-(\alpha+\omega/2)<0\). Indeed,
\[
\alpha^2-(\nu-\omega/2)^2
=\frac{-57+3\sqrt{73}+12\sqrt{14}}8>0,
\]
where \(\sqrt{73}>8\) and \(\sqrt{14}>3\)
already give a strict positive lower bound.
The other three external-row anisotropy divisors
are positive: the smallest of them is
\(\nu-\omega/2-\beta>0\), since
\(\beta<3/(2\sqrt2)\),
\(\nu>3\), and \(\omega/2<1\).
Thus the actual well-normalized response combines
both Frobenius signs. Positivity of the
unnormalized seven-dimensional evolution does
not supply a single positive integral formula
for the required endpoint component.

## The endpoint obstacle remains concrete

The complete amplitude is transported by an
invertible complex spin evolution along a regular
characteristic. A projection of that amplitude can
nevertheless vanish at an endpoint. Invertibility
of the full transport does not prove injectivity
of its crest observation.

Even a simple scalar flavor-rotation reduction of
the endpoint is not currently justified. The actual
first derivative of the transported residual frame
already has active components
\[
\begin{aligned}
F_1^\sharp D&=-\frac{193\sqrt5}{2470}g_4,\\
F_2^\sharp D&=-i\,\frac{87\sqrt7}{3458}g_4,\\
F_3^\sharp D&=\frac{81\sqrt{30}}{2470}g_4,
\end{aligned}
\qquad
D=(I-RR^\sharp)(\mathsf J+\mathsf K)R.
\tag{F.34}
\]
These are not scalar multiples of \(I_8\).
With the actual normalized non-charge frame
\(W_0=\mathcal W/\sqrt{72}\), its external component is
\[
W_0^\sharp D
=i\,\frac{48\sqrt{42}}{479}I_8
-\frac{639\sqrt3}{1916}g_4.
\tag{F.35}
\]
The same finite certificate checks these formulas.
An auxiliary index rotation that changes the
residual scalar line would change the actual
\(P_7\) observation; it cannot be used silently
to remove the \(g_4\) components.

The actual all-patch crest question therefore still
requires the finite complex transport with its
residual framing, or an equivalent proved
observation estimate for that same transport.
The local nonzero coefficient (F.24) and its
convergent germ do not by themselves settle it.

More precisely, let \(q_*\) be the first crest point
of the actual unique one-switch minimum constructed
in the path note, with its inherited imaginary
momentum. For the same normal polynomial in (F.21)
the local leading observation is
\[
E_*(P_N)=
P_7(q_*)\,f(q_*)\mathscr V(q_*)\,
z_b(q_*)^{n_b}P_N(z_a(q_*),z_s(q_*)).
\tag{G.11}
\]
This uses the continued actual germ, not freely
chosen data at \(q_*\). A polynomial may vanish
on this one isosceles direction. The required
all-patch version also includes the neighboring
actual transverse characteristics and all their
coherent observations. Neither injectivity of
(G.11) nor the empty common kernel of that
family has been proved in this note.

Finally, identifying the convergent leading
transport germ with the complete
\(\epsilon\)-dependent matched core candidate
requires a well-to-forbidden construction with
the appropriate relative error at the tunneling
scale. The coordinate Taylor remainder in
(F.16) is not that estimate. Even a nonzero
crest \(P_7\) amplitude would still have to be
passed through the actual \(P_4\) continuation
and complete SU(2) child spectral decomposition,
with all coherent outgoing routes retained.
No conclusion about an embedded eigenvalue or
an upper bound on positive point spectrum is
claimed here.
