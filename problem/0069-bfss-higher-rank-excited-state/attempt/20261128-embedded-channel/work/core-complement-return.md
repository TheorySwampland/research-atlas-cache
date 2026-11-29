# Core complement return

Date: 2026-11-29. This note removes the finite well core from the
actual absorbing background, proves a uniform inverse on its
orthogonal complement without core damping, and derives the
complete finite-core dissipation and return relation. The
remaining return is an exact unitary Cayley relation. It cannot
in general be discarded by a strict-contraction argument.

The physical outgoing resolvent is not assumed. All identities
below use bounded auxiliary inverses on the original physical
Hilbert space, with a specified absorber at scaled infinity.
The final coupled kernel still contains the same field's entire
low-band exterior data.

## One complete physical core and its exact projection

Use the actual scaled operator and window of
[actual low boundary][boundary],
\[
 H_\epsilon=H_3/L,\quad L=\epsilon^{-2/3},\quad
 \epsilon k=\sqrt3/2,\quad \lambda_k=(k,k,0,0),\quad
 \mathcal Z_\epsilon=[9/2-C_-\epsilon,9/2+C_+\epsilon].
 \tag{Q.1}
\]
All physical discrete conditions, the full magnetic factor,
and the full Clifford space are kept. Fix an integer \(N>2\).
Choose the common finite-order well construction to sufficiently
high order for the following error to be \(O(\epsilon^N)\).
The complete auxiliary low projection has upper endpoint
\(9/2+(C_++\delta)\epsilon\), with fixed \(\delta>0\).
Let its entire range, including all degeneracies, be
\(\mathcal C_\epsilon\), and let \(K_\epsilon^{\rm aux,c}\)
be the auxiliary operator restricted to that range.

The actual finite differential column, the buffered well/phase
cutoffs, the physical fast cutoff, and the exact gauge/density
reconstruction define a linear map
\[
 I_\epsilon:\mathcal C_\epsilon\longrightarrow D(H_\epsilon),
\]
with
\[
 \boxed{
 \|I_\epsilon^*I_\epsilon-1\|\le C_N\epsilon^N,
 \qquad
 \|H_\epsilon I_\epsilon
         -I_\epsilon K_\epsilon^{\rm aux,c}\|
                          _{\mathcal C_\epsilon\to L^2}
                                      \le C_N\epsilon^N.}
 \tag{Q.2}
\]
Here is the operator-norm input, beyond a statement about one
selected auxiliary eigenvector. Equations (W.33)--(W.37) of
[occupied rotating well][well] apply to every vector in this
complete auxiliary low space. Every one of its eigenvalues
is \(9/2+O(\epsilon)\). The fixed-order slow graph bounds and
elliptic smallness away from the well are uniform over that
window. Its reduced rank is uniformly finite, while every
construction acts as the identity on the full magnetic factor.
Thus those estimates give (Q.2) on arbitrary coherent vectors
in \(\mathcal C_\epsilon\), with no factor growing with the
magnetic dimension. The fixed formal order and fixed fast
weights may depend on \(N\); no growing-order summation is used.

Take the physical cutoffs so that the range of \(I_\epsilon\)
is supported in a fixed scaled compact set. This is the compact
physical reconstruction in (W.37)--(W.38). The fast support
\(|t|\lesssim\epsilon^{-\beta}\), \(0<\beta<1\), stays in
that fixed set after multiplication by \(\epsilon\). Its
cutoff errors in (Q.2) are smaller than the prescribed power.
All cutoffs can preserve the physical symmetries.

The core observation can be chosen as
\(T_\epsilon=I_\epsilon^*\). Here is the compatibility with
(B.4), rather than an unproved equality of differently cut
columns. Make the same auxiliary and finite-column choices,
and let \(T_{0,\epsilon}\) denote the observation there.
Its adjoint differs from the compact physical reconstruction
\(I_\epsilon\) only by buffered well/phase cutoffs and the
fast tube cutoff. Acting on the complete auxiliary low space,
the changed cutoff regions have arbitrarily small fixed-order
graph norm by (W.36); the finite fast jets have arbitrarily
small weighted tails by (W.29a). Thus, choosing the finite
orders large enough, one has
\(\|I_\epsilon-T_{0,\epsilon}^*\|\le C_N\epsilon^N\).
Replacing \(-i\epsilon T_{0,\epsilon}^*T_{0,\epsilon}\)
by \(-i\epsilon I_\epsilon I_\epsilon^*\) changes the
background by \(O(\epsilon^{N+1})\) as an
\(L^2\)-bounded, and hence form-to-form-dual, operator.
The already proved \(C/\epsilon\) inverse and a Neumann
argument preserve (B.8)--(B.9). The common observation is
still uniformly equivalent on actual well data.

The map is not presumed to be a coisometry. Set instead
\[
 G_\epsilon=I_\epsilon^*I_\epsilon,
 \qquad U_\epsilon=I_\epsilon G_\epsilon^{-1/2},
 \qquad P=U_\epsilon U_\epsilon^*,\qquad Q=1-P.
 \tag{Q.3}
\]
For small \(\epsilon\), \(G_\epsilon\) is strictly positive
and its inverse and square root are uniformly bounded. Thus
\(U_\epsilon\) is an actual isometry and \(P\) is an actual
orthogonal projection. The core coordinates are related by
\(T_\epsilon\Psi=G_\epsilon^{1/2}U_\epsilon^*\Psi\), an
invertible change for the same field, not a new candidate.

Choose the invariant absorber \(W=w(X/L)^2\) of that note
so that \(w=0\) on the entire support of these columns and
\(w=1\) outside a larger fixed scaled ball. Then
\[
                    wU_\epsilon=0,
 \qquad WP=PW=0,\qquad W=QWQ .
 \tag{Q.4}
\]
The same holds with \(W\) replaced by \(w\).

## The actual small coupling to the orthogonal complement

Define the exact matrices and column
\[
 K=U_\epsilon^*H_\epsilon U_\epsilon,
 \qquad V=QH_\epsilon U_\epsilon.
 \tag{Q.5}
\]
The finite matrix \(K\) is self-adjoint. Equation (Q.2) gives
\[
 \boxed{\|K\|\le C,
 \qquad \|V\|_{\mathcal C_\epsilon\to L^2}
                                  \le C_N\epsilon^N.}
 \tag{Q.6}
\]
Indeed
\(V=Q(H_\epsilon I_\epsilon-
I_\epsilon K_\epsilon^{\rm aux,c})G_\epsilon^{-1/2}\),
since \(QI_\epsilon=0\). No commutation of the Gram matrix
with the auxiliary eigenvalue matrix is needed. Also
\(H_\epsilon U_\epsilon=U_\epsilon K+V\), so the core
columns have uniformly bounded physical operator and form
norms.

In the orthogonal splitting \(P\oplus Q\),
\[
 H_\epsilon=
 \begin{pmatrix}K&V^*\\V&H_Q\end{pmatrix},
 \qquad H_Q=QH_\epsilon Q\big|_{Q\mathcal H}.
 \tag{Q.7}
\]
This is an actual self-adjoint compression, not a formal
matrix of differential expressions. The off-diagonal operator
\(U_\epsilon V^*+VU_\epsilon^*\) is bounded. Subtracting
it from \(H_\epsilon\) gives a self-adjoint block-diagonal
operator. Consequently
\(D(H_Q)=QD(H_\epsilon)\), and its closed form domain is
\(Q\mathcal Y_\epsilon\). The projection \(Q\) preserves
\(\mathcal Y_\epsilon\), with a uniform bound, because the
columns of \(U_\epsilon\) have the just-proved uniform form
bound. The compressed form norm is the inherited norm.

## Complement inverse without core damping

Set
\[
 A_Q(z)=H_Q-z-iW,
 \qquad R_Q(z)=A_Q(z)^{-1} .
 \tag{Q.8}
\]
For \(z\in\mathcal Z_\epsilon\) real and sufficiently small
\(\epsilon\), this inverse exists and obeys
\[
 \boxed{
 \|R_Q(z)\|_{Q\mathcal H\to Q\mathcal H}
 +\|R_Q(z)\|_{(Q\mathcal Y_\epsilon)^*
                         \to Q\mathcal Y_\epsilon}
                                  \le C_N\epsilon^{-1}.}
 \tag{Q.9}
\]
There is no finite-core damping term in (Q.8).

To prove the estimate, use the already proved actual inverse
of
\(B=H_\epsilon-z-iW-i\epsilon I_\epsilon I_\epsilon^*\).
For \(u\in Q\mathcal Y_\epsilon\), its core observation
vanishes exactly and its form equation decomposes as
\[
                    Bu=A_Q(z)u+U_\epsilon V^*u .
 \tag{Q.10}
\]
The first source is extended to the full form dual by composing
its test with \(Q\); this extension has uniform norm. The
second is a genuine \(L^2\) source, of norm at most
\(C_N\epsilon^N\|u\|\). Applying (B.9) of
[actual low boundary][boundary] and absorbing
\(C_N\epsilon^{N-1}\|u\|\) proves the lower bound in (Q.9).
This use of the old inverse does not assert that \(Q\) commutes
with the Hamiltonian.

For completeness, \(H_Q-z-i\) is invertible and
\(A_Q(z)=H_Q-z-i+iQ(1-W)Q\) is a relatively compact
perturbation. The multiplier \(1-W\) has compact physical
support. The graph of \(H_Q\) controls the local physical
elliptic graph by (Q.7), and local Rellich compactness applies.
The remaining finite-core terms are compact for each fixed
\(k\). Thus \(A_Q(z)\) is Fredholm of index zero; the lower
bound proves that it is onto. Density of \(Q\mathcal H\)
in \((Q\mathcal Y_\epsilon)^*\) then gives the stated actual
form-source extension. This establishes both the domain and
the inverse, rather than assuming a boundary value at real energy.

The same Neumann argument as (B.24)--(B.26) gives a fixed smaller
scaled complex window with
\(|\operatorname{Im}z|<c_N\epsilon\). There \(R_Q\) is
holomorphic with the analogous \(C_N^{m+1}m!\epsilon^{-m-1}\)
derivative bound. The core and its Gram are held fixed throughout
this spectral window.

## Complete finite-core dissipation

The exact effective core matrix for the operator
\(H_\epsilon-z-iW\) is
\[
                F(z)=K-z-V^*R_Q(z)V .
 \tag{Q.11}
\]
Every mode in the orthogonal complement is in this return.
In particular no low occupation band or child continuum has
been deleted. The quantitative bounds are
\[
 \|V^*R_Q(z)V\|\le C_N\epsilon^{2N-1},
\]
\[
 \|\partial_z^m(V^*R_Q(z)V)\|
       \le C_N^{m+1}m!\epsilon^{2N-m-1}
 \tag{Q.12}
\]
on a fixed smaller complex window. The constants depend on the
chosen fixed core order; these are not estimates uniform in
\(N\to\infty\).

For real \(z\), the exact inverse identity gives
\[
 R_Q-R_Q^*=2iR_Q^*WR_Q=2iR_QWR_Q^* .
 \tag{Q.13}
\]
Writing
\[
                        \mathcal B=wR_QV,
 \tag{Q.14}
\]
one therefore obtains the full coherent dissipation identity
\[
 \boxed{
                  -\operatorname{Im}F(z)=\mathcal B^*\mathcal B,
 \qquad \|\mathcal B\|\le C_N\epsilon^{N-1/2}.}
 \tag{Q.15}
\]
The sharper power in this bound uses
\(\|wR_Qf\|^2=\operatorname{Im}\langle f,R_Qf\rangle
\le\|f\|\,\|R_Qf\|\), not the square of the rough inverse
norm. The Gram is a norm square of one complete amplitude,
with all coherent returns already included.

This is absorption into the specified \(w\)-region. It is not
the physical scattering-channel radiation Gram. Its positivity
alone does not determine a physical embedded-eigenstate kernel.

## The exact exterior return is a unitary Cayley relation

All following operators act on \(Q\mathcal H\). By (Q.4),
\(w\) preserves that space. Define
\[
                 C=wR_Qw,\qquad S=1+2iC .
 \tag{Q.16}
\]
They are bounded on the full \(Q\) space. Equation (Q.13)
gives
\[
 C-C^*=2iC^*C=2iCC^*,
 \qquad
 \boxed{S^*S=SS^*=1,\qquad \|C\|\le1.}
 \tag{Q.17}
\]
There is no finite-channel truncation in this unitary identity.
It is the Cayley relation of the absorbing auxiliary resolvent,
not an assumption of physical scattering completeness.
A second useful exact consequence is
\[
                 wR_Q^*V=S^*\mathcal B,
                 \qquad V^*R_Qw=\mathcal B^*S .
 \tag{Q.18}
\]

Let \(\Psi\in D(H_\epsilon)\) be an actual global same-energy
candidate, and set
\[
             c=U_\epsilon^*\Psi,\qquad
             v=Q\Psi,\qquad d=w\Psi=wv .
 \tag{Q.19}
\]
Its complete equations are equivalent to
\[
 \boxed{
 \begin{split}
 F(z)c-i\mathcal B^*S d&=0,\\
 \mathcal Bc+\tfrac12(1+S)d&=0,\\
 v&=-R_QVc-iR_Qw d .
 \end{split}}
 \tag{Q.20}
\]
The source \(d\) is the same actual field's exterior
observation. It is not independently set to zero or replaced
by a chosen incoming amplitude.

Conversely suppose \(c\in\mathcal C_\epsilon\) and
\(d\in Q\mathcal H\) satisfy the first two equations in
(Q.20), and define \(v\) by the third. The second equation
makes \(wv=d\); the first is the exact core row. Substituting
\(A_Qv=-Vc-iwd\) therefore gives
\((H_Q-z)v=-Vc\). Hence
\(\Psi=U_\epsilon c+v\in D(H_\epsilon)\) solves
\((H_\epsilon-z)\Psi=0\). Thus (Q.20) is an exact bounded
operator formulation of the same actual matching problem.
It preserves both the core and the complete low-band exterior
return, rather than using the absorbing problem as its replacement.

## Why a strict return contraction is unavailable at an open end

The required open-channel Weyl sequence can be checked in the
\(C=+\), even-fermion block of the present \(\lambda_k\)
family. The argument first states its exact hypothesis and then
pays it in that block. For another discrete block the same
operator conclusion remains conditional on an actual supported
open channel; no assertion about all signs is inferred here.

Suppose that at the fixed physical sector and fixed real
\(z\in\mathcal Z_\epsilon\) there are normalized physical vectors
\(\phi_n\), with support escaping every compact set, such that
\[
 \phi_n\rightharpoonup0,
 \qquad
             \|(H_\epsilon-z)\phi_n\|\longrightarrow0 .
 \tag{Q.21}
\]

For the stated plus/even block, the physical coefficient
space of the \(1+1+1\) channel is nonzero. The constructive
body-fiber calculation preceding (C.17a) of
[the regular crest][crest] gives an
\(\operatorname{Spin}(7)\)-singlet in
\(V_{(k,k,0,0)}\), with \(U(g_\pi)=+1\), and an even
Cartan singlet \(\Omega_C\subset44\otimes44\), with
compensated \(CU(g_\pi)=+1\). Use the same two singlets
with the canonical all-root fast vacuum, whose compensated
sign is positive. This constructs a nonzero plus/even
three-free coefficient. Start on a generic scalene shape
patch and saturate it under the actual Weyl action. The
patch translates are disjoint, so this operation cannot
cancel that coefficient. Rotation saturation preserves a
fixed positive regular-root angular margin.

Consequently there is a smooth nonzero physical angular
section \(a_k(\omega)\) on the free Jacobi sphere
\(S^{17}\), in the required ordinary type and discrete
block, supported in such regular angles. Normalize it to
unit norm. Fix \(k,\epsilon,z\), write the physical energy
as \(E=Lz>0\), and let \(p=\sqrt{2E}\). In the unscaled
free Jacobi variable \(q=r\omega\in\mathbb R^{18}\), set
\[
 f_R(q)=R^{-1/2}r^{-17/2}\chi(r/R)e^{ipr}a_k(\omega),
 \qquad \chi\in C_c^\infty((1,2)),\quad\|\chi\|_{L^2}=1.
 \tag{Q.21a}
\]
Then \(\|f_R\|=1\), its first two Cartesian derivative
norms are bounded at this fixed \(k,E\), and
\(\|(-\Delta_q/2-E)f_R\|=O_{k,E}(R^{-1})\).
This follows by differentiating the radial cutoff; the
fixed angular term contributes only \(O_k(R^{-2})\).

The actual vacuum embedding \(J\), including its normalized
fast cutoff and physical density, obeys the strong source
identity \(H_3J-J(-\Delta_q/2)=JD+K\).
[Qi][qi], Appendix A.3, (A.15)--(A.18), and Appendix B.2
give at zero retained background
\[
 \|(JD+K)f_R\|
 \le C\bigl(R^{-1/2}\|f_R\|
       +R^{-1}\|\nabla f_R\|
       +R^{-3}\|\nabla^2 f_R\|\bigr)=o(1).
 \tag{Q.21b}
\]
For the last form row in (A.17), integration by parts puts
the slow derivative on its smooth fiber column and on
\(f_R\); the differentiated column bounds and (B.2)--(B.3)
are the strong-domain justification. This is an operator
residual, rather than an inference from a charge Weyl
estimate without a squared-charge graph. The cutoff
Gaussian contributes only its stated Gaussian-small error.

The normalized physical lifts of \(f_R\) therefore have
operator residual tending to zero. Their support escapes
every compact physical set. Unitary scaling by \(L\) and
division of the residual by \(L\) give (Q.21) for
\(H_\epsilon\). This construction only takes \(R\to\infty\)
at each fixed \(k\); it makes no unsupported simultaneous
uniform estimate in \(R\) and \(k\).

Their supports can be chosen outside the fixed core and the
transition of \(w\), so \(Q\phi_n=\phi_n\),
\(w\phi_n=\phi_n\). Locality of the actual Hamiltonian and
compact support of its core columns also give
\(H_Q\phi_n=H_\epsilon\phi_n\). Put
\(f_n=(H_Q-z)\phi_n\). Then
\[
 A_Q\phi_n=f_n-i\phi_n,
 \qquad R_Q\phi_n=i\phi_n-iR_Qf_n,
\]
so, at this fixed \(\epsilon\),
\[
 \boxed{
 (C-i)\phi_n\longrightarrow0,\qquad
 (S+1)\phi_n\longrightarrow0,
 \qquad \tfrac12(1+S)\phi_n\longrightarrow0 .}
 \tag{Q.22}
\]
In particular \(\|C\|=1\), and the normal operator
\((1+S)/2\) has zero in its essential approximate spectrum.
There is no bounded inverse or strict operator-norm Neumann
contraction for this complete exterior return.

This is a diagnosis of the actual return operator, under its
stated physical Weyl-sequence hypothesis. It neither constructs
an eigenstate nor identifies an arbitrary source with the core
coupling \(V\). In particular (Q.22) does not say that the
specific finite-dimensional source \(\mathcal Bc\) has a nonzero
projection onto every such approximate direction.

## The exact range condition for the retained exterior datum

The unitary spectral theorem gives a useful precise replacement
for an invalid bounded inversion of \(1+S\). Let
\(P_-=\mathbf1_{\{-1\}}(S)\), and let
\(\mu_y\) be the spectral measure of a vector \(y\) for
\(S\), on the unit circle. The second row of (Q.20) has an
\(L^2\) solution exactly when
\[
 \boxed{
 P_-\mathcal Bc=0,
 \qquad
 \int_{|\zeta|=1,\,\zeta\ne-1}
       \frac{d\mu_{\mathcal Bc}(\zeta)}{|1+\zeta|^2}
                                                     <\infty .}
 \tag{Q.23}
\]
This is a condition on the actual complete-core column
\(\mathcal Bc\), not on arbitrary sources.

On \((1-P_-)Q\mathcal H\) define the self-adjoint operator
\[
 \mathcal K_S=i(1-S)(1+S)^{-1}
\]
by spectral calculus. Its domain is the set of vectors for
which the square of \(|(1-\zeta)/(1+\zeta)|\) is integrable
against their spectral measure. Once \(P_-y=0\), this is
equivalent to the integral condition in (Q.23). The scalar
multiplier is real on the unit circle away from \(-1\).
All solutions of the boundary row are therefore
\[
 d=-\mathcal Bc+i\mathcal K_S\mathcal Bc+d_- ,
 \qquad d_-\in\ker(1+S).
 \tag{Q.24}
\]
Substitution into the core row, using
\(2iS(1+S)^{-1}=i-\mathcal K_S\) and (Q.15), gives
\[
 \boxed{
 (\operatorname{Re}F)c
       -\mathcal B^*\mathcal K_S\mathcal Bc
       +i\mathcal B^*d_-=0 .}
 \tag{Q.25}
\]
Equation (Q.25) is defined only for the core vectors satisfying
(Q.23); it is not an everywhere-defined finite matrix unless
that domain condition is separately established. In particular
the absorbing imaginary Gram cancels against the same-field
exterior return. Its positivity by itself cannot decide the
actual embedded-state question.

The homogeneous datum also has an actual meaning. The maps
\[
 d_-\longmapsto v_-=-iR_Qw d_- ,
 \qquad v_-\longmapsto wv_-
 \tag{Q.26}
\]
are inverse linear maps between \(\ker(1+S)\) and
\(\ker(H_Q-z)\). Indeed \(w v_-=d_-\) and
\((H_Q-z)v_-=0\) follow directly from the boundary row;
the converse follows by applying \(R_Q\) to that equation.
This datum cannot be removed without checking the complementary
physical equation.

For the present sufficiently large \(k\),
\(\mathcal B^*\) is injective on \(\ker(1+S)\).
If it killed a nonzero \(d_-\), (Q.20) with \(c=0\)
would reconstruct a nonzero original eigenfield with zero
complete core. The already proved eigenfield core injection
(G.34), which is stable under the \(O(\epsilon^N)\)
observation change above, excludes this. Thus the reduced
dimension of this homogeneous datum is at most the complete
core rank. This conclusion is an injectivity statement at
the fixed real energy; it supplies no lower singular-value
bound and no physical limiting-absorption estimate.

There is now a stronger result using the separately paid
compact-source current argument. Equations (F.21)--(F.26) of
[compact-source exterior current][forced] apply to this same
high-order core and prove
\[
 \boxed{\ker(H_Q-z)=0,\qquad
        \ker(1+S(z))=0,\qquad P_-(z)=0,
                                  \quad z\in\mathcal Z_\epsilon.}
 \tag{Q.27}
\]
The second conclusion uses the exact bijection (Q.26).
Accordingly \(d_-=0\) in (Q.24)--(Q.25). The proof of
the first conclusion uses the compact strong source
\((H_\epsilon-z)v=U_\epsilon V^*v\) and its entire charge
orbit; it is not a direct application of the original
eigenfield injection to a compressed eigenvector.

The integral condition in (Q.23) still remains. In the
plus/even block, (Q.22) and (Q.27) say that \(-1\) is an
essential approximate spectral point of \(S\), without
being its eigenvalue. Injectivity does not make this return
inverse bounded. For an actual original eigenfield the same
compact-source argument gives the separate range estimate
\(\|Q\Psi\|_{\mathcal Y}\le C_N\epsilon^{N-1}\|c\|\);
this fixed-power estimate is not a relative tunnelling bound.

## Scope

The new estimate is (Q.9): the full orthogonal core complement
has a polynomial inverse with radial absorption and no core
damping. It supplies the complete analytic finite-core matrix,
its exact dissipation identity, and the bounded coupled return
system (Q.20). The weak-identity and orthogonal-projection domain
issues have been paid explicitly.

The compact-source extension proves (Q.27) and removes the
homogeneous exterior datum. With Qi's physical commutator
framework as an explicit input, [physical complement boundary][physical]
then proves actual weighted boundary values for \(H_Q\) on
each fixed threshold-free interval at fixed \(k\). That new
result does not follow merely from the holomorphy of the
absorbing inverse (Q.9), and it has no claimed uniform
polynomial bound in \(k\).

The remaining exact core kernel, its pointwise all-channel
amplitude identification, and an exponentially relative
nonzero-coupling estimate are still to be determined.

[boundary]: actual-low-boundary.md
[well]: occupied-rotating-well.md
[crest]: rotating-well-escape-crest.md
[qi]: https://arxiv.org/html/2611.31649v1
[forced]: forced-exterior-current.md
[physical]: physical-complement-boundary.md
