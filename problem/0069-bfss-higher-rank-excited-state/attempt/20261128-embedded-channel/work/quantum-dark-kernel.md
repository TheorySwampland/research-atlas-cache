# Quantum correction to the canonical dark constraint

Date: 2026-11-28. This note passes from the actual rotating-well
transport to its full transverse harmonic space. It includes
the breathing and shear directions, proves the required internal
nonresonance exactly, and identifies the first correction of the
same candidate. The correction necessarily leaves the canonical
compulsory dark bundle on every nonzero physical coefficient in
any fixed finite normal level, including its complete shear
degeneracy. More precisely, it has a nonzero component of the actual
residual vector type \(\mathbf7\) at the well; the correction
cannot be confined to the residual scalar.
This is a statement about that bundle constraint, not an empty kernel
of the complete outgoing map.

The scalar principal reduction is (W.21)--(W.26) of
[the occupied well](occupied-rotating-well.md). The complete internal
matrix and its spectrum are in [rotating-orbit transport](rotating-orbit-transport.md)
and [its dark kernel](rotating-orbit-dark-kernel.md).
The actual shape derivative is [the shape jet](shape-transport-jet.md).
The angular and moving-frame source is derived in
[quantum shape source](quantum-shape-source.md).
The finite corrected Clifford calculation and its physical kernel are
[quantum kernel representation](quantum-kernel-representation.md), with
the exact certificate [quantum_shape_correction.py](quantum_shape_correction.py).
All Cartan generators and coherent internal multiplicities are retained.

## The complete normal Hessian

Work at unit equilateral root length, with
\[
\rho=1/\sqrt2,\qquad j=\sqrt3/2.
\]
Use the positive polar section of the two-column center matrix,
\[
Q=E B,\qquad B=\rho I_2+S,\qquad
S=\frac1{\sqrt2}
\begin{pmatrix}
q_b+q_a&q_s\\
q_s&q_b-q_a
\end{pmatrix}.
\tag{Q.1}
\]
Here \(q_b\) is breathing, \(q_a\) is the previously used anisotropy
\((u-v)/\sqrt2\), and \(q_s\) is shear. Thus no transverse Gram
direction has been suppressed.

The exact fixed-parent principal symbol is
\[
p_j(G,\Xi)=2\operatorname{tr}(G\Xi^2)
+\frac{j^2}{2}\operatorname{tr}G^{-1}
+W_\triangle(G),\qquad G=B^2.
\tag{Q.2}
\]
Its canonical convention is
\(\operatorname{tr}(\Xi\,dG)=\sum_\ell p_\ell\,dq_\ell\).
At \(B=\rho I\), \(dG=2\rho\,dS\), so its quadratic kinetic
part is exactly
\[
\frac12(p_b^2+p_a^2+p_s^2).
\tag{Q.3}
\]
There is no principal magnetic or mixed position-momentum term in
the actual symbol (Q.2).

For the three unit root directions \(n_r\) at angles
\(0,2\pi/3,4\pi/3\), the root lengths are
\(\sqrt2\,|Bn_r|\). Expanding their sum and the centrifugal term gives
\[
\begin{aligned}
W_\triangle(B^2)
&=3+3q_b+\frac34(q_a^2+q_s^2)+O(|q|^3),\\
\frac{j^2}{2}\operatorname{tr}B^{-2}
&=\frac32-3q_b+\frac92(q_b^2+q_a^2+q_s^2)
+O(|q|^3).
\end{aligned}
\tag{Q.4}
\]
For example the quadratic perimeter term is
\(\sum_r(|Sn_r|^2-(n_r^tSn_r)^2)\); the three root directions
give the equal coefficients of \(q_a^2\) and \(q_s^2\).
Consequently the full normal oscillator is
\[
H_{\rm osc}
=3(N_b+\tfrac12)+\nu(N_a+N_s+1),
\qquad \nu^2=\frac{21}{2}.
\tag{Q.5}
\]
Its ground is unique in the normal coordinate space; the two
anisotropic frequencies are equal, but their first creators produce
orthogonal states.

The shape-angular cross term can also be checked directly before
quantization. In the polar section it is
\[
\langle E\,dB,\Omega E B\rangle
=\operatorname{tr}(dB^t\Omega_{EE}B).
\tag{Q.6}
\]
It vanishes at \(B=\rho I\) for every symmetric \(dB\), and it
vanishes identically along diagonal \(B\) for diagonal \(dB\).
Rotations out of the center plane have zero cross term as well.
Thus the \(q_a\) row has no omitted radial angular connection.
Derivatives of a shear-dependent connection start one order later
in the normal expansion.

The exact coherent-parent identities in the source note identify
the nonscalar first angular term with the actual co-moving
\[
G_0=Y_T-\omega(J_{\rm fast}+J_C),\qquad \omega=\sqrt3.
\tag{Q.7}
\]
All other parent generators appearing in its first cross term reduce
on the coherent vector to bounded stabilizer actions; their remainder
is \(O(\epsilon^2)\) in the original band Hamiltonian. The pure
parent term \((k^2+6k)I+O(1)\) contributes a scalar subprincipal
term. These facts pay the use of \(G_0\) in the full fixed-parent
normal operator, rather than in a separately quantized invariant
classical submanifold.

## Exact internal nonresonance

The complete real fundamental matrix \(M_0\) has positive frequencies
\[
\alpha,\quad\beta,\quad\omega,\quad\omega/2,
\qquad
\alpha^2=\frac{33+3\sqrt{73}}8,\quad
\beta^2=\frac{33-3\sqrt{73}}8,\quad \omega=\sqrt3,
\tag{Q.8}
\]
with the zero modes and multiplicities specified in the orbit note.
Its complete Clifford spin lift therefore has energies and energy
differences in
\[
\mathcal L=\mathbb Q\alpha+\mathbb Q\beta+\mathbb Q\sqrt3.
\tag{Q.9}
\]
Using rational coefficients here only enlarges the actual finite set;
no fermionic sector is discarded.

The following two exact facts are useful:
\[
\mathcal L\cap\mathbb Q=\{0\},\qquad
\nu\notin\mathbb Q+\mathcal L.
\tag{Q.10}
\]
Here is a short algebraic proof. Put \(F=\mathbb Q(\sqrt{73})\).
Then
\[
\alpha\beta=\frac{3\sqrt3}{2},\qquad
N_{F/\mathbb Q}(\alpha^2)=\frac{27}{4},\qquad
N_{F/\mathbb Q}(\alpha^2/3)=\frac34.
\]
Neither displayed norm is a rational square. Thus \(\alpha\)
belongs neither to \(F\) nor to \(\sqrt3 F\), and it does not
belong to \(F(\sqrt3)\): the square of \(u+v\sqrt3\), with
\(u,v\in F\), can lie in \(F\) only if \(uv=0\).
The field \(F(\sqrt3,\alpha)\) consequently has an involution
\[
\tau:\quad \alpha\mapsto-\alpha,\quad
\beta\mapsto-\beta,\quad \sqrt3\mapsto\sqrt3.
\tag{Q.11}
\]
Also \(\alpha/\beta\notin\mathbb Q\).

If \(m\alpha+n\beta+q\sqrt3\) is rational, applying \(\tau\)
forces \(m=n=0\), and then \(q=0\). This proves the first
claim. Suppose instead
\[
\nu=r+m\alpha+n\beta+q\sqrt3,\qquad r,m,n,q\in\mathbb Q.
\]
Since \(\nu^2=21/2\), \(\tau\nu\) is either \(\nu\) or
\(-\nu\). In the first case \(m=n=0\), so
\(\nu=r+q\sqrt3\). Rationality of its square forces \(rq=0\),
and neither \(r^2=21/2\) nor \(q^2=7/2\) has a rational
solution. In the second case \(r=q=0\), while
\[
(m\alpha+n\beta)^2
=\frac{33}{8}(m^2+n^2)
+\frac{3}{8}(m^2-n^2)\sqrt{73}
+3mn\sqrt3.
\]
Independence of \(1,\sqrt{73},\sqrt3\) forces both
\(m^2=n^2\) and \(mn=0\), again a contradiction.
This proves (Q.10) without numerical frequency comparisons.

It follows that, for every internal eigenvalue \(g\),
\[
G_0-g+\nu\quad\hbox{is invertible on the complete internal module}.
\tag{Q.12}
\]
More generally no excited normal state has the same leading energy
as the normal ground with internal energy \(g\):
\[
g'-g+3n_b+\nu(n_a+n_s)\ne0
\quad\text{if }n_b+n_a+n_s>0.
\tag{Q.13}
\]
For \(n_a+n_s>0\) this is the second part of (Q.10); otherwise
it is the first. Thus the full ground cluster is
\(\phi_0\otimes\ker(G_0-g)\). Degeneracy inside that internal
eigenspace is retained, while an unnoticed mixture with excited
normal states cannot cancel its first creation coefficient.
The same argument shows that equality between any two normal
energies forces
\[
\Delta n_b=0,\qquad
\Delta(n_a+n_s)=0,\qquad g'=g.
\tag{Q.13a}
\]
Only the two-dimensional anisotropic degeneracy at fixed
\(n_a+n_s\) remains.

## The same candidate's first correction

Let \(P_-=P_{\mathcal D}(q_0)\), \(P_+=1-P_-\). The source
calculation uses the actual fundamental matrices
\[
M_q=M_1/\sqrt2,\qquad R_q=R_1/\sqrt2,\qquad
\mathcal K=R_qR_0^t-R_0R_q^t,
\qquad
\widehat{\mathcal K}=\frac14\chi^t\mathcal K\chi.
\tag{Q.14}
\]
The last operator is anti-Hermitian. Its spin lift adapts the
moving projector to \(P_-\). In this adapted frame set
\[
G_q=\frac i4\chi^tM_q\chi,\qquad
N=M_q+[M_0,\mathcal K].
\]
After \(q=\sqrt\epsilon\,z\), the \(q_a\)-dependent matrix part
of the order-\(\epsilon^{3/2}\) Hamiltonian is exactly
\[
z_a\frac i4\chi^tN\chi
-\widehat{\mathcal K}\,\partial_{z_a}.
\tag{Q.15}
\]
The complete normal expansion also contains scalar cubic metric and
potential terms, scalar density and angular corrections, and the
other normal rows. The latter have distinct first creators.
Scalar terms act on the same internal coefficient, and will not
be dropped from the solvability discussion.

Take any coherent internal coefficient
\[
a\in\mathcal F^K,\qquad
P_-a=a,\qquad G_0a=g\,a.
\tag{Q.16}
\]
Because it is an internal eigenvector, it stays in \(P_-\) along the
rigid orbit. Hence it belongs to the complete invariant orbit kernel
\(\mathcal K_{\rm orbit}\); no smaller prepared polarization has
been chosen.

Write a formal normal-ground candidate as
\[
\Psi=\phi_0 a+\sqrt\epsilon\,\Psi_1+O(\epsilon).
\]
For the normalized first \(q_a\) oscillator state \(\phi_{1a}\),
the creation source of (Q.15) is
\[
\frac{\phi_{1a}}{\sqrt{2\nu}}
\left(G_q+[G_0,\widehat{\mathcal K}]
+\nu\widehat{\mathcal K}\right)a
=\frac{\phi_{1a}}{\sqrt{2\nu}}
\left(G_q+(G_0-g+\nu)\widehat{\mathcal K}\right)a.
\tag{Q.17}
\]
By (Q.12) the first-excited coefficient of the same candidate is
uniquely fixed, apart from internal scalar-source contributions:
\[
b_{1a}
=-\frac1{\sqrt{2\nu}}
\left((G_0-g+\nu)^{-1}G_q
+\widehat{\mathcal K}\right)a
+b_{\rm scalar}.
\tag{Q.18}
\]
Here \(b_{\rm scalar}\) is proportional to \(a\), because the
resolvent on a scalar source with this internal coefficient is
just multiplication by the corresponding nonzero oscillator
energy denominator. Thus \(P_+b_{\rm scalar}=0\).
The scalar cubic terms cannot cancel the matrix leakage in
(Q.18). A free correction in the degenerate normal-ground cluster
has no \(\phi_{1a}\) component and cannot cancel it either.

Consequently the actual first corrected condition for a section
remaining in the canonical dark bundle is
\[
\boxed{
P_+\left((G_0-g+\nu)^{-1}G_q
+\widehat{\mathcal K}\right)a=0.
}
\tag{Q.19}
\]
The un-inverted creation source \(P_+(Q.17)\) is not this condition.
Since \(G_0\) does not preserve the entire range of \(P_-\), a
\(P_-\)-valued correction could cancel a nonzero projected source.
Equation (Q.19) includes that possibility and is the required
same-candidate test.

## The finite corrected matrix

On an internal eigenvector of energy \(g\), the resolvent in (Q.19)
can be moved to the quadratic operator algebra:
\[
(G_0-g+\nu)^{-1}G_q a
=\left((\nu+\operatorname{ad}_{G_0})^{-1}G_q\right)a.
\tag{Q.20}
\]
It is independent of \(g\) as an operator on the appropriate
eigenvector. With \(\widehat J=\frac14\chi^tJ\chi\), the exact
matrix equation is
\[
(\nu+i\,\operatorname{ad}_{M_0})J=iM_q.
\tag{Q.21}
\]
The actual corrected operator is therefore
\[
\boxed{\mathcal D=P_+(\widehat J+\widehat{\mathcal K})
|_{\mathcal K_{\rm orbit}\cap\mathcal F^K}.}
\tag{Q.22}
\]
The exact certificate solves (Q.21); it does not replace the
oscillator denominator by a classical velocity.

Let \(P_{\rm sp}\) be the orthogonal complement of the rigid
thirty-two-generator active space. The certificate gives
\[
D_{\rm sp}=P_{\rm sp}(J+\mathcal K)R_0,\qquad
\boxed{D_{\rm sp}^{\,t}D_{\rm sp}
=-\frac{675}{7664}I_8.}
\tag{Q.23}
\]
The transpose is the complex-bilinear extension of the real
Clifford transpose. In the faithful fourteen-dimensional
quaternionic representation it is the symplectic transpose
\(\sharp\), not conjugate transpose: the quantum scalar \(i\)
must not be conjugated. The nonzero negative value is not a
positivity assertion.

The representation note proves that (Q.23) makes \(\mathcal D\)
injective on the entire physical orbit kernel. Briefly, a source
in that kernel has all four active flavor chiralities equal to
\(-1\). Active off-diagonal terms change another active chirality,
while the external term preserves the last three. Their targets
cannot cancel. The nondegenerate complex Gram in (Q.23) normalizes
the external generators to a fifth Clifford flavor. Covariance
under the original flavor \(\operatorname{SO}(4)\) then supplies
the four additional rotations and forces flavor
\(\mathfrak{so}(5,\mathbb C)\)-invariance. Its negative residual
module is the complete \(672\) with physical first highest
weight \(5/2\), whereas the remaining sixteen Clifford generators
give \(W_5^{\otimes2}\) with first highest weight at most two.
This complement is identified by its physical \(K\)-module;
it need not equal the original sixteen leading-charge directions
after the complex external normalization.
No physical \(K\)-singlet remains.

Therefore
\[
\boxed{
\ker\mathcal D=\{0\}.
}
\tag{Q.24}
\]
This holds for every internal energy \(g\) in (Q.16), including
its full degeneracy and the complete Cartan module. It also
holds after either actual circulation is combined with the
physical Weyl and conjugation constraints.

## Every fixed finite normal level

The shear degeneracy does not invalidate the conclusion. Equation
(Q.13a) shows that a leading eigenvector at a fixed normal energy
has the form
\[
\Psi_0
=\phi_{n_b}(z_b)
\sum_{r+s=N}\phi_r(z_a)\phi_s(z_s)a_{rs},
\qquad
G_0a_{rs}=g\,a_{rs}.
\tag{Q.25}
\]
If it is a section of the canonical dark bundle, the orthogonality
of the oscillator states gives \(P_-a_{rs}=a_{rs}\) separately.
Thus every \(a_{rs}\) belongs to the same complete physical
orbit kernel used in (Q.22), with all internal degeneracies
retained.

Project the first corrected equation to outputs with the same
breathing index \(n_b\) and total anisotropic degree \(N+1\).
The internal denominator is again \(G_0-g+\nu\). The anisotropic
creation row is therefore the same \(\mathcal D_a=\mathcal D\)
as in (Q.22), multiplied by the oscillator factor
\(\sqrt{r+1}\). Denote the actual shear row by \(\mathcal D_s\).
No assumption about its kernel or relative phase is needed.

For clarity, scalar cubic and scalar subprincipal terms are still
present. In the selected output sector their resolvent acts on
each internal coefficient as \(1/\nu\), so their off-\(P_-\)
projection is zero. Breathing matrix terms have a different
breathing index and cannot enter this output. There are no
other matrix terms at this order that change two normal
directions simultaneously: the first matrix Taylor coefficient
is linear in normal position and momentum.

The required off-dark equations for the same coherent
coefficients in (Q.25) are
\[
\sqrt{N+1-j}\,\mathcal D_a a_{N-j,j}
+\sqrt j\,\mathcal D_s a_{N+1-j,j-1}=0,
\qquad j=0,\ldots,N,
\tag{Q.26}
\]
where the second term is absent at \(j=0\).
The highest \(z_a\) coefficient gives
\(\mathcal D_a a_{N,0}=0\), hence \(a_{N,0}=0\) by (Q.24).
The next equation then gives
\(\mathcal D_a a_{N-1,1}=0\), and so on. Induction yields
\[
\boxed{a_{rs}=0\quad\text{for every }r+s=N.}
\tag{Q.27}
\]
Equivalently, the coherent polynomial map
\((z_a\mathcal D_a+z_s\mathcal D_s)A_N(z_a,z_s)\)
is injective because its \(z_a\) row is injective. This argument
keeps interference between the two equal-frequency creators;
it does not replace their amplitudes by separate probabilities.
Any physical Weyl relation among the coefficients only restricts
the domain and cannot restore a kernel.

Thus the first corrected canonical-bundle constraint is empty
for every fixed finite \(n_b,N\), at every admitted internal
energy \(g\). No estimate uniform for normal quantum numbers
growing with \(\epsilon^{-1}\) is asserted.

## Formal statement for one candidate

The conclusion can be stated directly at the level of the same
rescaled well vector. In an exact local frame adapting
\(P_{\mathcal D}(q)\) to \(P_-\), write the actual normal
Hamiltonian and a candidate as
\[
\begin{aligned}
\mathscr P_\epsilon
&=E_{\rm cl}+\epsilon H_0
+\epsilon^{3/2}H_1+O(\epsilon^2),\\
E_\epsilon
&=E_{\rm cl}+\epsilon e+\epsilon^{3/2}e_{3/2}
+O(\epsilon^2),\\
u_\epsilon
&=u_0+\sqrt\epsilon\,u_1+O(\epsilon).
\end{aligned}
\tag{Q.28}
\]
The remainders are controlled in the fixed local normal graph
norm needed to compare these operator coefficients, rather than
only pointwise in the normal coordinates.
Here \(H_0=H_{\rm osc}+G_0+c_0\), with its scalar angular
constant included. Suppose
\[
(\mathscr P_\epsilon-E_\epsilon)u_\epsilon=O(\epsilon^2),
\qquad
u_0\ne0,\qquad P_+u_0=0,
\tag{Q.29}
\]
and \(u_0\) belongs to a fixed finite normal eigenlayer.
The coefficients of \(\epsilon\) and \(\epsilon^{3/2}\) give
\[
(H_0-e)u_0=0,\qquad
(H_0-e)u_1=-(H_1-e_{3/2})u_0.
\tag{Q.30}
\]
By (Q.13a), the leading eigenlayer has unique labels
\((n_b,N,g)\), apart from the retained shear and internal
multiplicities. Projecting the second equation to
\((n_b,N+1)\) fixes its off-dark coefficient in \(u_1\):
it is the combination on the left of (Q.26), multiplied by
\(-1/\sqrt{2\nu}\). Its vanishing is precisely (Q.26).

Neither freedom in \(u_1\) nor the next energy coefficient can
remove this output. Every homogeneous solution of
\((H_0-e)u_1=0\) lies in the original \((n_b,N,g)\) layer
by (Q.13a), and \(e_{3/2}u_0\) also lies there. Both are
orthogonal to the selected \((n_b,N+1)\) output.
Consequently (Q.27) proves
\[
\boxed{
P_+u_1\ne0.
}
\tag{Q.31}
\]
This is a constraint on the first correction of the very vector
in (Q.29), not on an independently chosen test source.

For fixed \(n_b,N,g\), the raised coefficient map is an
injective map between fixed finite-dimensional spaces.
It therefore has a positive smallest singular value. In a
chart where the remainders in (Q.28) are controlled in the
Hilbert norm, undoing the unitary projector-adapted frame
gives constants \(c_{n_b,N,g}>0\) and \(C\) such that
\[
\boxed{
\|(1-P_{\mathcal D}(q))u_\epsilon^{\rm original}\|
\ge c_{n_b,N,g}\sqrt\epsilon\,\|u_0\|-C\epsilon.
}
\tag{Q.32}
\]
The constants are for the specified finite normal layer.
This is a local well-space estimate, not an outgoing flux
bound or a statement uniform over increasing normal
excitation.

## The actual residual vector component

There is a stronger conclusion for the same corrected operator.
Let \(P_7\) be the actual residual \(\operatorname{Spin}(7)\)
vector projector, so that \(P_+=P_1+P_7\). The complete calculation
in the representation note, (V.1)--(V.8), proves
\[
\boxed{
\ker\!\left(
P_7(\widehat J+\widehat{\mathcal K})
\big|_{\mathcal K_{\rm orbit}\cap\mathcal F^K}
\right)=\{0\}.
}
\tag{Q.33}
\]
Its proof isolates the same external coefficient (Q.23) by
the other three active chiralities. On the complete active
\(\operatorname{Sym}^4_0 S_8\), the vector-projected external
operator has exactly the \(672\)-dimensional kernel
\(\nabla\operatorname{Sym}^5_0 S_8\); its other external
chirality has zero kernel. The same full physical spectator
weight obstruction eliminates that \(672\).
Thus (Q.33) is not inferred merely from the previous
\(P_+\) injectivity.

The projection in (Q.33) is the actual moving one.
In the fixed-position-plane shape chart, \(R(q)=h(q)\otimes I_8\).
A smooth root-flavor \(\operatorname{SO}(3)\) rotation taking
\(h(0)\) to \(h(q)\) commutes with the physical
\(\operatorname{Spin}(7)\) index action. Its spin lift therefore
carries all three residual projectors \(P_1,P_7,P_8\) together.
It is an allowed choice of the exact adapted frame in (Q.28),
and its \(q_a\) derivative is precisely
\(\widehat{\mathcal K}\). There is no missing independent
\(P_7'\) term.

Replace \(\mathcal D_a,\mathcal D_s\) in the coherent recursion
(Q.26) by their actual \(P_7\)-projected versions. The first
one is injective by (Q.33), so the same triangular argument
retains every shear interference term and gives, under
(Q.28)--(Q.29),
\[
\boxed{P_7u_1\ne0.}
\tag{Q.34}
\]
For each fixed finite normal layer, the graph-norm version of
the estimate consequently strengthens to
\[
\boxed{
\|P_7(q)u_\epsilon^{\rm original}\|
\ge c^{(7)}_{n_b,N,g}\sqrt\epsilon\,\|u_0\|-C\epsilon,
\qquad c^{(7)}_{n_b,N,g}>0.
}
\tag{Q.35}
\]
This local statement does not depend on the unresolved scalar
multiplicity of the crest vertex. It supplies a nonzero vector
component of the same corrected well candidate, without
asserting that this component reaches the crest in its vector
subspace.

## What this quantum result changes

The full transverse candidate in any fixed finite normal level
cannot remain a section of the canonical compulsory dark bundle
through its first \(\sqrt\epsilon\) correction unless its leading
coefficient vanishes. This conclusion uses the actual normal Hessian,
the corrected oscillator resolvent, the actual derivative
matrix, and the complete physical fiber. It does not follow
by substituting \(\delta=\sqrt\epsilon\) in the classical
transport estimate.

An unrestricted eigenvector correction is nevertheless solvable
by (Q.18). It develops the nonzero actual vector component
identified in (Q.34). Thus a deformed projector may absorb the same virtual
admixture; its mere existence is not forbidden by (Q.24).
At the next order, the degenerate effective operator involves
both the actual second normal coefficient and the term
\(-P V_1(H_{\rm osc}+G_0-e)^{-1}(1-P)V_1P\).
Those terms cannot be inferred from classical observability.

The canonical bundle was identified as a compulsory kernel of
the leading third-order vertex on the distant regular crest.
It is not the full exact kernel of the radiation operator
throughout the well. Accordingly (Q.24) does not yet prove a
nonzero outgoing amplitude, an embedded eigenstate, or absence
of high-energy positive point spectrum. The actual remaining
test includes propagation of this same well vector component
to the actual crest vector subspace through the forbidden
region. That transfer has not been paid by (Q.33)--(Q.35).
The next canonical vertex and all open excited dimer channels
must then be retained coherently on the same matched candidate.
The complete crest kernel, including its scalar multiplicity,
and the final outgoing kernel remain unresolved.
