# Physical complement boundary

Date: 2026-11-29. This note proves actual limiting-absorption
boundary values for the orthogonal complement of the complete
finite well core. The proof uses the compact-source point-spectrum
exclusion, then transfers Qi's physical Mourre framework through
the finite-rank core separation. The resulting self-energy is an
actual physical boundary value, with the same core column and all
complementary modes retained.

The estimates here are at each fixed sufficiently large angular
type, on a fixed compact interval separated from all proper
thresholds. No uniform bound in the angular parameter or in the
threshold distance is asserted. The result does not yet identify
every physical channel amplitude at every individual energy or
decide the finite-core kernel.

## Fixed space and the input being used

Use the scaled notation of [core complement return][return],
with \(h=j/k\), \(j=\sqrt3/2\), \(L=h^{-2/3}\),
\(H=H_3/L\), and \(\lambda_k=(k,k,0,0)\). Work on one
fixed compatible physical discrete block of this full isotypic
space. Its magnetic factor is retained. All operators below
act in this same space. Let
\[
 I_h=[9/2-C_-h,9/2+C_+h],\qquad
 U^*U=1,\quad P=UU^*,\quad Q=1-P,
\]
\[
 K=U^*HU,\qquad V=QHU,\qquad H_Q=QHQ|_{Q\mathcal H}.
 \tag{M.1}
\]
The high but fixed core order is common to the whole window.
The actual columns of \(U\) and \(V\) are smooth and compactly
supported, including their finite magnetic copies. Their fixed
Hamiltonian graphs are paid in (F.21)--(F.23) of
[compact-source exterior current][forced]. Its (F.26) gives
\[
                    \ker(H_Q-z)=0,
                    \qquad z\in I_h,
 \tag{M.2}
\]
for all sufficiently small \(h\). This is the new input which
allows the compact Mourre error to be removed for the complement.

The external analytic input is [Qi][qi], Sections 4.3--4.4,
Appendices C, D and F. We use the actual physical first-order
conjugate field, its form first commutator and operator-graph
second commutator, its resolvent \(C^2\) regularity, the
Mourre estimate (4.20) modulo compact operators, and the ordered
radius bound (4.22). Scattering completeness is not used for
this boundary-value proof.

Write \(\mathcal T_3\) for Qi's proper threshold set (4.21)
in physical energy units, and
\(\mathcal T_{3,h}=L^{-1}\mathcal T_3\). Choose
\[
              J\Subset\operatorname{int}(I_h)
                                  \setminus\mathcal T_{3,h}.
 \tag{M.3}
\]
A smaller open neighborhood of \(J\) is also separated from
that closed set. Constants may depend on this choice and on
\(h\). The arguments below do not discard thresholds from
excited SU(2) point states.

## A conjugate field preserving the physical block

The symmetry condition on the conjugate field needs a
construction, rather than an assumption that an arbitrary
average of \(C^2\) pairs remains \(C^2\).

In the center Jacobi variables, every collision subspace is
\(\mathbb R^9\) tensored with a fixed label subspace. Its
orthogonal projection commutes with spatial rotations. The
collision strata, their distance functions and their protected
product neighborhoods can therefore be chosen rotation
invariant; finite color symmetries permute the same arrangement.
The cutoffs may be taken from invariant trace norms and these
distances. An adapted radius with the exact cylindrical
restriction on a finer face can also be averaged: rotation
commutes with that face projection, so the restriction identity
is preserved term by term. Homogeneity and the fixed derivative
bounds survive the compact-group integral.

Proceed by rank, with the lower-rank fields already invariant.
On a protected product core the prescribed field is the outer
dilation plus the fixed scalar multiples of the child fields.
This prescription is then invariant. In Qi's logarithmic
interpolation, all fields agree on the deeper retained face.
Averaging an admissible interpolated center field over
\(\operatorname{Spin}(9)\) and the finite discrete group
preserves that agreement and the protected-core value. The
free positive symmetric-gradient inequality is convex and is
preserved with its same positive lower bound. The cylindrical
restriction and the coherent child-rate identities are linear
conditions and are preserved as well. The fixed homogeneous
coefficient jets have uniform bounds over this compact group.

Perform the actual Gaussian and occupied-line lift after
this choice. The precision transport equation and the Fock
Kato connection in Qi's Appendix C.1 are linear in the slow
velocity and equivariant under these symmetries. Their density
and frame terms give an invariant physical first-order
operator, including the full fermion action. The invariant
compact interpolation and coercive exterior extension are
made before the strict charts, as in that construction.
Fermion parity is preserved by these even Clifford transports.

Call the resulting self-adjoint operator \(A\). Its smooth
field has linear growth and the controlled jets required in
Qi's Appendix C. It preserves the physical Schwartz core.
The commutator proof in that appendix applies to this
admissible invariant field: its common retained restrictions,
normal lift and overlap identities are unchanged. This is
where the second-commutator estimate is justified. It is not
inferred by averaging separate \(C^2(A_g)\) statements, which
would leave mixed commutators unchecked.

More explicitly, two rotated local fields on an overlap
have the same finest retained section, because the child
fields and protected prescriptions were already made
invariant. The mixed commutator-ideal estimate (C.6) and
the corresponding normal-lift discrepancy estimates in
that proof therefore apply to this pair. Their constants
are controlled by the fixed normalized chart margins and
the compact group, so are uniform over the two rotations.
Integrating these mixed estimates pays the double group
integral in the second derivative of the averaged field.

There is also a direct check that symmetrization does not lose
the first Mourre lower bound. Since \(H\) and its spectral
projections commute with the compact symmetry group, averaging
the first commutator estimate preserves its strict constant.
The averaged remainder is compact: conjugation of a compact
operator by this strongly continuous group is norm continuous,
and its group integral is a norm limit of compact operators.
The form bound and the radius bound average in the same way.
Thus the resulting estimates restrict to the fixed physical
block, even if another block has a point eigenvalue at the
energy under consideration.

In this space let \(\mathcal Y=D(q_H)\) and
\(\mathcal G=D(H)\), with their natural graph norms. The
paid input is
\[
 B_1=i[H,A]:\mathcal Y\longrightarrow\mathcal Y^*,
 \qquad
 B_2=i[B_1,A]:\mathcal G\longrightarrow\mathcal G^*,
 \tag{M.4}
\]
with the actual core identities and form-domain flow. In the
scaled representation the physical radius is
\(\sigma(x)=(1+L^2|x|^2)^{1/2}\); its multiplication
commutes with the physical symmetries. The ordered estimate is
\[
                    \sigma^{-1}A:\mathcal Y\longrightarrow
                    \mathcal H\quad\hbox{bounded}.
 \tag{M.5}
\]
Here and below the bound is allowed to depend on the fixed
scaling \(L\).

## Exact diagonalization with finite-rank changes

Set
\[
 F_H=UV^*+VU^*,\qquad H^d=H-F_H=K\oplus H_Q,
\]
\[
 F_A=PAQ+QAP,\qquad A^d=A-F_A,
 \qquad \mathbb A_Q=QAQ|_{Q\mathcal H}.
 \tag{M.6}
\]
These are genuine bounded finite-rank changes of the full
operators. For example, with \(B_A=QAU\),
\(F_A=UB_A^*+B_AU^*\). The columns \(U,V,B_A\), and
any fixed further application of \(H\) or \(A\), are
smooth and compactly supported. Locality of both physical
differential operators is used here.

Consequently \(H^d\) and \(A^d\) are self-adjoint on
\(D(H)\) and \(D(A)\). Their \(P/Q\) splittings reduce
them, and
\[
 D(H_Q)=QD(H),\qquad D(\mathbb A_Q)=QD(A),
 \qquad D(q_{H_Q})=Q\mathcal Y.
 \tag{M.7}
\]
The physical and diagonal Hamiltonian graph norms are
equivalent, as are their form norms. The latter also follows
from positivity of both diagonal compressions and the bounded
perturbation. The Schwartz core remains a graph core.

On that core, direct expansion gives
\[
 B_1^d=i[H^d,A^d]=B_1+E_1,
 \qquad
 B_2^d=i[B_1^d,A^d]=B_2+E_2,
 \tag{M.8}
\]
where \(E_1,E_2\) are bounded finite-rank operators. For the
first identity the added terms are
\(-i[H,F_A]-i[F_H,A]+i[F_H,F_A]\). In the second, the
potentially delicate term is \([B_1,F_A]\). The expression
\(B_1\) is an actual smooth differential operator on compact
smooth columns, so \(B_1U\) and \(B_1B_A\) belong to
\(L^2\). Its symmetric form moves it onto the row column
on the other side. That term is therefore a bounded
finite-rank operator, not an unbounded form hidden in \(E_2\).
All the other added commutators have the same elementary
column justification.

The nonreal resolvent of \(H^d\) preserves Schwartz
functions: the resolvent identity reduces its difference
from the physical resolvent to finitely many physical
resolvents applied to smooth compact columns. The actual
resolvent commutator identities from Appendix D can now be
repeated with (M.8). The first uses the equivalent form
norms, and the second the equivalent operator graphs. They
prove
\[
                  H^d\in C^2(A^d),
                  \qquad H_Q\in C^2(\mathbb A_Q)
 \tag{M.9}
\]
in the resolvent sense. The bounded-energy regularization
argument likewise proves form invariance for the new flow.
No assertion about arbitrary changes of conjugate operator
is needed.

## Compact Mourre transfer and removal of its error

Fix a threshold-free energy neighborhood on which the
original block has Qi's estimate, and take a real smooth
energy cutoff \(f\) supported there. The resolvent identity
and almost-analytic functional calculus give
\[
             f(H^d)-f(H):\mathcal H\longrightarrow
                                  \mathcal Y
             \quad\hbox{compact}.
 \tag{M.10}
\]
Indeed the resolvent difference has a finite-rank middle
factor \(F_H\) and maps into the form graph. Its norm is
bounded by a fixed polynomial in the inverse imaginary
part. Choose the almost-analytic order larger than that
polynomial. The integral converges in the form-graph
operator norm and is a norm limit of compact operators.
This proves the needed stronger compactness, rather than
just compactness as an unweighted Hilbert-space map.

Using (M.4), (M.8), and (M.10) on the two sides of the
localized commutator transfers the estimate to
\[
 f(H^d)B_1^df(H^d)\ge c f(H^d)^2+K_f^d,
                       \qquad K_f^d\hbox{ compact}.
 \tag{M.11}
\]
For example, a difference term is the adjoint of (M.10),
followed by \(B_1:\mathcal Y\to\mathcal Y^*\), followed
by a bounded map into \(\mathcal Y\); it is compact on
\(\mathcal H\). This pays the unbounded form commutator.
Restricting (M.11) to \(Q\) gives the same estimate for
\(H_Q,\mathbb A_Q\).

Take \(z_0\in J\), with \(f=1\) on a neighborhood of
\(z_0\). By (M.2), the projections
\(E_{(z_0-\delta,z_0+\delta)}(H_Q)\) tend strongly to
zero as \(\delta\downarrow0\). Multiplying a compact
operator on both sides by these projections makes its
norm tend to zero. Thus, on a sufficiently small interval,
\[
 E(H_Q)i[H_Q,\mathbb A_Q]E(H_Q)
                            \ge(c/2)E(H_Q).
 \tag{M.12}
\]
The finite core eigenvalues in the \(P\) block of \(H^d\)
do not enter this step. A finite cover of \(J\) supplies
the required local estimates throughout the chosen interval.

## Boundary values in the actual physical radius space

The strict \(C^2\) Mourre boundary-value theorem now applies.
One may use [Golénia--Jecko][mourre], Theorem 1.2 and the
boundary-value discussion in Remark 4.6, with the local point
projection zero. For \(1/2<s<1\), the operators
\[
 \langle\mathbb A_Q\rangle^{-s}
          (H_Q-z\mp i\eta)^{-1}
                  \langle\mathbb A_Q\rangle^{-s}
 \tag{M.13}
\]
are uniformly bounded for \(z\in J\), \(0<\eta\le1\),
and have locally norm-continuous boundary values as
\(\eta\downarrow0\). No energy derivative, larger spatial
weight, or higher commutator regularity is asserted here.

The radius conversion must retain the order of its factors
because \(Q\) need not commute with \(\sigma\). By (M.5)
and the compact-column bound for \(F_A\),
\[
                  \sigma^{-1}A^d:\mathcal Y\to\mathcal H
                  \quad\hbox{is bounded}.
 \tag{M.14}
\]
Choose a real cutoff \(f\) equal to one near \(J\), and
write \(f_Q=Qf(H^d)\). Since \(Q\) reduces \(A^d\),
\([A^d,f_Q]\) is bounded by (M.9). Taking the adjoint of
\(\sigma^{-1}A^df_Q\) first gives the ordered bound for
\(f_QA^d\sigma^{-1}\). Commuting \(f_Q\) past \(A^d\)
then proves \(A^df_Q\sigma^{-1}\) bounded. Interpolation
between exponents zero and one gives
\[
      \langle\mathbb A_Q\rangle^s
                  f(H_Q)Q\sigma^{-s}:
                      \mathcal H\longrightarrow Q\mathcal H
      \quad\hbox{bounded},\qquad 0\le s\le1.
 \tag{M.15}
\]
The interpolation uses \(\langle A^d\rangle^w
f_Q\sigma^{-w}\) and its adjoint; it does not move a
radius multiplier through \(Q\).

Place (M.15) and its adjoint on opposite sides of (M.13).
The complementary energy cutoff of the resolvent is
uniformly bounded and continuous by its spectral distance
from \(J\). Therefore
\[
\boxed{
 \sup_{z\in J,\ 0<\eta\le1}
 \|\sigma^{-s}Q(H_Q-z\mp i\eta)^{-1}Q\sigma^{-s}\|
                         <\infty,\qquad \tfrac12<s<1 .}
 \tag{M.16}
\]
The same sandwiches have locally norm-continuous limits at
every \(z\in J\).

Put \(\mathcal H_s=\{u:\sigma^su\in\mathcal H\}\).
The projection \(Q\) is bounded on \(\mathcal H_s\) and
\(\mathcal H_{-s}\), because its omitted columns are
compact. Equation (M.16) defines actual boundary operators
\[
 \mathcal R_Q^\pm(z)Q=
       \lim_{\eta\downarrow0}(H_Q-z\mp i\eta)^{-1}Q:
                  \mathcal H_s\longrightarrow\mathcal H_{-s}.
 \tag{M.17}
\]
They solve the compressed weak equation: test the nonreal
resolvent equation against a compact smooth physical vector
and pass to the limit. Local elliptic regularity applies
away from, and also on, the compact finite-rank columns.
These are boundaries of the actual self-adjoint compression,
with no absorber remaining.

## The actual same-core self-energy

Since \(V\) has smooth compact columns, (M.17) proves the
existence and local continuity of
\[
 \Sigma_Q^\pm(z)=V^*\mathcal R_Q^\pm(z)V,
 \qquad
 F_Q^\pm(z)=K-z-\Sigma_Q^\pm(z).
 \tag{M.18}
\]
Every occupation band, complete internal child state and
coherent return in \(Q\) remains in these expressions.
The adjoint relation is \(\Sigma_Q^-=(\Sigma_Q^+)^*\),
and \(\operatorname{Im}\Sigma_Q^+(z)\ge0\).
The bound depends on the fixed \(h,J,s\) LAP constant;
the small column norm alone does not turn it into a uniform
polynomial or exponentially relative estimate.

Stone's formula now gives a matrix-valued spectral identity
at this same compact column. For Borel \(\Delta\subset J\),
\[
 \boxed{
 V^*E_\Delta(H_Q)V
    =\frac1\pi\int_\Delta
                    \operatorname{Im}\Sigma_Q^+(z)\,dz .}
 \tag{M.19}
\]
The matrix density on the right is continuous. This conclusion
uses the proved boundary space (M.17), not a formal insertion
of an unresolved real resolvent.

Let \(\Psi=Uc+v\) be an actual original \(L^2\) eigenfield
at \(z\in J\). Its exact complement row is
\((H_Q-z)v=-Vc\). For \(\eta>0\),
\[
 (H_Q-z-i\eta)^{-1}Vc
                    =-v-i\eta(H_Q-z-i\eta)^{-1}v .
 \tag{M.20}
\]
By the spectral theorem and (M.2), the last term tends to
zero in \(L^2\). The same holds for the other sign. Thus
the actual same field, not an independently chosen source
solution, satisfies
\[
 \boxed{
 v=-\mathcal R_Q^+(z)Vc=-\mathcal R_Q^-(z)Vc,\qquad
 F_Q^+(z)c=0,\qquad
 (\operatorname{Im}\Sigma_Q^+(z))c=0 .}
 \tag{M.21}
\]
Here \(c\ne0\) for a nonzero eigenfield. The positive matrix
in the last equation retains cross terms between all core
polarizations. Its kernel has not been computed.

## An exact existence criterion at a fixed energy

There is a converse at the level of existence which does not
assert that a vanishing imaginary density alone produces an
\(L^2\) field. For nonreal \(\zeta\), exact block inversion
gives
\[
 U^*(H-\zeta)^{-1}U
        =\bigl[K-\zeta-V^*(H_Q-\zeta)^{-1}V\bigr]^{-1}.
 \tag{M.22}
\]
Suppose \(z\in J\) is not an eigenvalue of the original
Hamiltonian in this fixed physical block. Its own compact
Mourre estimate, with the invariant \(A\) constructed above,
then shrinks to a strict estimate. The original-block LAP
exists there, even if another physical block has an eigenvalue
at \(z\). In particular the left side of (M.22) has a finite
boundary value on the compact column \(U\).

Both the matrix in brackets and its inverse therefore have
finite limits. Passing to their two finite-dimensional
inverse identities shows that \(F_Q^+(z)\) is invertible.
Combining the contrapositive with (M.21) proves
\[
 \boxed{
 F_Q^+(z)\text{ is singular}
       \quad\Longleftrightarrow\quad
 z\in\sigma_{\rm pp}(H\text{ in the fixed physical block}),
                        \qquad z\in J .}
 \tag{M.23}
\]
This uses Qi's original-block LAP at its non-point energies
as an explicit input. It does not settle which side occurs.
It also does not claim, without a reduced-resolvent argument,
that every vector in the displayed matrix kernel has already
been reconstructed as an \(L^2\) eigenvector.

## What the channel theorem supplies, and its pointwise limit

For this paragraph only, take Qi's complete atomic scattering
theorem 3.1 as an additional input. The finite-rank difference
\(H-H^d=F_H\) is trace class at each fixed \(k\). The
[Kato trace-class theorem][kato], Theorem 1, gives complete
wave operators between their absolutely continuous subspaces.
The chain rule with Qi's channel wave operators identifies
\(\mathcal H_{\rm ac}(H_Q)\) with the same complete atomic
channel space. The finite \(K\) block has no absolutely
continuous part. The channels therefore retain every excited
SU(2) atom, the three-singleton channel, all degeneracies,
and the full exchange and Clifford conditions.

Let \(\Omega_{Q,+}\) be this outgoing identification, and
let \(\mathcal F_{{\rm as},h}\) diagonalize the full scaled
atomic channel Hamiltonian. On \(J\) define, as an
energy-measurable family,
\[
 g_+(z)c=
    \bigl(\mathcal F_{{\rm as},h}
                   \Omega_{Q,+}^*E_J(H_Q)Vc\bigr)(z).
 \tag{M.24}
\]
For all \(c,d\) and all Borel \(\Delta\subset J\),
\[
 \boxed{
 \int_\Delta\langle g_+(z)c,g_+(z)d\rangle_{\rm all\ channel}\,dz
       =\frac1\pi\int_\Delta
           \langle c,\operatorname{Im}\Sigma_Q^+(z)d\rangle\,dz .}
 \tag{M.25}
\]
This is the complete coherent channel measure identity. It
identifies the continuous total matrix density in (M.19)
with the channel Gram almost everywhere in energy.

The cited time-dependent scattering theorem does not provide
a pointwise stationary trace for each channel on the space
(M.17). A direct integral defines (M.24) only almost
everywhere. Continuity of its total Gram does not give
continuity or a specified representative for every individual
channel vector. In particular an actual point eigenvalue
is not covered by an almost-everywhere identification merely
because it lies in the regular interval.

The missing stationary step is to construct the actual
channel trace of \(\mathcal R_Q^+(z)Vc\) at every such
energy and identify its norm with (M.19), while preserving
the full child spectral decomposition and the matching necks.
No assumption of additional spatial weights or higher energy
regularity has been inserted to obtain it. Thus (M.21)--(M.23)
are paid same-field spectral statements; a pointwise
all-channel amplitude interpretation and the nonzero-coupling
kernel test remain separate tasks.

[return]: core-complement-return.md
[forced]: forced-exterior-current.md
[qi]: https://arxiv.org/html/2611.31649v1
[mourre]: https://arxiv.org/pdf/math/0607275
[kato]: https://www.jstage.jst.go.jp/article/pjab1945/33/5/33_5_260/_pdf/-char/en
