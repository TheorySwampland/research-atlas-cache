# Endpoint Fock kernel

Date: 2026-11-28. This note proves a sufficient injectivity criterion
for the actual residual-seven observation at a finite endpoint.
It applies to the paired five-vector frame of
[the actual forbidden transport](forbidden-transport.md),
(G.1)--(G.10), on the complete fixed-energy physical source.
It does not assume that those vectors coincide or that the endpoint
is a rotation in one scalar flavor plane.

The proof successively enlarges its sufficient parameter set.
Its strongest short conclusion, (E.31), requires only that the
actual external product \(t=z_4^+z_4^-\) avoid
\(0,1/2,1\). In particular every negative real \(t\) satisfies
the complete fixed-energy physical injectivity theorem.

The criterion is algebraic in the actual endpoint frame. Its
nonvanishing conditions have not yet been proved at the constructed
first crest. Thus the result solves the finite kernel on a specified
explicit parameter set; it does not assert that the actual crest
parameters belong to that set.

## Statement in the original flavor frame

Use the original bilinearly orthogonal frame
\((F_0,F_1,F_2,F_3,W_0)\) and write
\[
z^+=(x,a),\qquad z^-=(y,b),\qquad
x,y\in\mathbb C^4,\qquad
x^ty+ab=1.
\tag{E.1}
\]
All pairings here are complex bilinear. The real cooperative basis
in (G.5) of the cited transport calculation must first be changed
back to this frame. Set
\[
A=x^tx,\qquad B=y^ty,\qquad
C=x^ty=1-ab,\qquad \Delta=AB-C^2.
\tag{E.2}
\]
Consider the following checkable condition:
\[
\boxed{
abAB\ne0,\qquad
\Delta\ne0\ \ \text{or}\ \ x\wedge y=0.
}
\tag{E.3}
\]
The second alternative, together with \(AB\ne0\), is a
nonisotropic one-dimensional active span. The first is a
nondegenerate two-dimensional active span.

Let \(K=\operatorname{Spin}(5)\), let \(W=\mathbb C^4\) be its
fundamental spinor, and retain the full charge module
\(\mathcal S_Q\), \(\dim\mathcal S_Q=256\). The source is
\[
\mathcal A_g=
\left[
 \mathcal I_{294}\widehat\otimes\Lambda W
       \widehat\otimes\mathcal S_Q
\right]^K\cap\ker(G_0-g).
\tag{E.4}
\]
Ordinary total parity and the actual color-conjugation/Weyl
conditions may be imposed on this whole space.
The projector \(P_7(Z)\) is the actual endpoint projector with
the fixed scalar line described in
[the observation calculation](crest-observation-kernel.md),
(O.14)--(O.18).

**Theorem.** If (E.3) holds, then, for every internal eigenvalue
\(g\),
\[
\boxed{\ker\bigl(P_7(Z)|_{\mathcal A_g}\bigr)=\{0\}.}
\tag{E.5}
\]
The proof is on the larger connected-\(K\) space in (E.4), so it
also proves (E.5) after the actual parity, conjugation, and Weyl
projections. No assertion about the size of an observed amplitude
or a uniform singular-value bound near the exceptional set is
included.

## Physical and fixed-energy reduction

The exact four-flavor source is the \(O(4)\)-determinant
isotypic component in \(\Lambda(\mathbb C^4\otimes W)\).
Let \(\mathcal I_p\) be its active fermion-number \(4+2p\)
piece. Its complete \(K\) decomposition is
\[
\begin{array}{c|c|c}
p&N_{\rm act}&\mathcal I_p|_K\\ \hline
0&4&(2,2)\\
1&6&(2,2)\oplus(2,1)\\
2&8&(2,2)\oplus(2,1)\oplus(2,0)\\
3&10&(2,2)\oplus(2,1)\\
4&12&(2,2).
\end{array}
\tag{E.6}
\]
Here the orthogonal \(B_2\) labels have dimensions \(35,35,14\)
for \((2,2),(2,1),(2,0)\), respectively. Equivalently,
\[
\mathcal I_{294}|_{K\times\operatorname{Sp}(1)}
=(2,0)\otimes\mathbf1
 \oplus(2,1)\otimes\mathbf3
 \oplus(2,2)\otimes\mathbf5,
\]
and the \(\operatorname{Sp}(1)\) weights are
\(N_{\rm act}-8=-4,-2,0,2,4\).
This agrees with the five exhaustive Cauchy components
\(S_{(4,p,p)}W\).

Each of the three complete spectator eight-generator modules
restricts to
\[
\Lambda W=(3\mathbf1\oplus\mathbf5)_{\bar0}
                 \oplus(2\mathbf4)_{\bar1}.
\]
The largest value of the dominant-weight functional
\(\lambda_1+\lambda_2\) on each is one. Its value on any highest
weight in their triple tensor product is therefore at most three.
The type \((2,2)\), whose value is four, cannot pair to a
\(K\)-singlet. Thus every vector in (E.4) has only
\[
p=1,2,3
\tag{E.7}
\]
active components, with the \((2,2)\) type removed also from
those components. This bound keeps the entire Cartan/charge
module; it does not select a spectator polarization.

The [actual well matrix](rotating-orbit-dark-kernel.md)
annihilates \(\mathcal I_{294}\).
Its spectator part, in the already paid three-flavor
decomposition, is
\[
G_0=\omega(N_c-2)+\frac{\omega}{2}(N_5-2),
\qquad \omega=\sqrt3.
\tag{E.8}
\]
One of the two charge-module flavors has zero frequency and
the other has occupation \(N_c\); \(N_5\) is the old external
flavor. The endpoint projector is the identity on the
**whole** \(\mathcal S_Q\). Consequently the kernel equation
may be taken coefficientwise in its full occupation basis.
For fixed \(g\) and \(N_c\), (E.8) fixes a single
\[
N_5=n\in\{0,1,2,3,4\}.
\tag{E.9}
\]
All components with the same values remain coherent. This is
not an assumption of independent probabilities. After using
the physical bound (E.7), the rest of the proof may be made
coefficientwise in the charge factor; those individual
coefficients need not themselves be \(K\)-singlets.

## A source-preserving two-plane reduction

Condition (E.3) allows an \(SO(4,\mathbb C)\) transformation
of the four active flavors that places both \(x\) and \(y\)
in the first two flavor coordinates. If their span is a
nonisotropic line, complete that line to a nondegenerate
two-plane. If \(\Delta\ne0\), their span already is such a
two-plane.

This is a genuine source-preserving operation:
\(\mathcal I_{294}\) is invariant under the complexified
active flavor group, total active number is preserved,
and the operation acts neither on the fifth occupation
nor on the charge module. It therefore preserves the
fixed-\(g\) condition and commutes with physical \(K\).
The endpoint Clifford frame and projector are conjugated
with it. No source-index rotation of the scalar
\(\omega\) is made.

Call these first two active flavors the used flavors.
The endpoint Clifford algebra acts on them and the fifth
flavor, and is the identity on the remaining two active
flavors. Those remaining flavors will be called the
unused flavors. The corresponding used algebra is
\[
\Lambda(\mathbb C^3_{\rm flavor}\otimes W).
\tag{E.10}
\]
This reduction preserves both paired vectors in (E.1);
it does not make them proportional.

Every active flavor has odd occupation on
\(\mathcal I_{294}\). Therefore on \(\mathcal I_p\)
exactly \(p\) flavors have occupation three and the
other \(4-p\) flavors have occupation one.
The following occupation projections are injective
on the indicated invariant source:
\[
\begin{array}{c|c|c}
\text{source}&\text{two unused occupations}&
                \text{sum of two used active occupations}\\ \hline
\mathcal I_1&(1,1)&4\\
\mathcal I_2&(1,1)&6\\
\mathcal I_2&(3,3)&2\\
\mathcal I_3&(3,3)&4.
\end{array}
\tag{E.11}
\]
Here injective means restriction of the occupation
projector to the invariant subspace, with
the full unused spinor coefficients retained.
After a complex flavor change this is the algebraic
occupation projector in the dual CAR frame; no
Hermitian orthogonality is used.
For example on \(\mathcal I_1\), the first projection
keeps the components in which the unique occupation-three
flavor is one of the used flavors. If the projection
vanishes, those components vanish separately. Even
permutations in \(SO(4)\) move them to every other
placement, so invariance forces all components to vanish.
The same argument applies to all four rows: even
permutations act transitively on the subsets of one,
two, or three occupation-three flavors.

## The three-flavor reflection lemma

In a complex eigenbasis of rotations of the used active
two-plane, write the paired vectors as
\[
z=(z_1,z_2,a)^t,\qquad
w=(w_1,w_2,b)^t,\qquad w^tz=1.
\]
The dual basis is used for \(w\), so
\[
2z_1z_2=A,\qquad2w_1w_2=B.
\tag{E.12}
\]
In particular \(a,b,z_1,z_2,w_1,w_2\) are all nonzero.
Put
\[
D_1=\operatorname{diag}(1,-1,0),\qquad
D_2=\operatorname{diag}(0,0,1),\qquad
s=I-2zw^t.
\tag{E.13}
\]
The first is the complexified used \(SO(2)\) generator,
up to a nonzero scalar; \(D_2\) is the fifth-flavor number
generator. The matrix \(s\) has eigenvalues \(-1,1,1\).
Its canonical Fock action is the residual chirality
\(\Gamma_Z=(-1)^{N_b}\). There is no additional scalar
sign: for four spinor modes the determinant factor in
the Clifford lift is \((\det s)^{-2}=1\), and the
coordinate reflection gives the same occupied-mode
parity directly.

Suppose a vector \(v\) in (E.10), with arbitrary untouched
spectator coefficients, satisfies
\[
d\rho(D_1)v=0,\qquad N_5v=nv,\qquad
\Gamma_Zv=-v.
\tag{E.14}
\]
Conjugating the first two equations by \(\Gamma_Z\)
shows that \(d\rho(sD_1s)\) and \(d\rho(sD_2s)\) have
the same respective eigenvalues on \(v\).
All commutators of these four operators consequently
annihilate \(v\).

They contain the whole \(\mathfrak{sl}_3\) action.
Here is an explicit proof, retaining the exceptional
value that could otherwise be missed. Set \(t=ab\).
If \(t\ne1/2\), then
\[
(sD_2s)_{i3}=2(2t-1)z_i b,\qquad
(sD_2s)_{3i}=2(2t-1)a w_i,\quad i=1,2,
\tag{E.15}
\]
and all four entries are nonzero. If \(t=1/2\), put
\(d=z_1w_1-z_2w_2\) and \(d_1=1,d_2=-1\).
Then
\[
(sD_1s)_{i3}=2(2d-d_i)z_i b,\qquad
(sD_1s)_{3i}=2(2d-d_i)a w_i.
\tag{E.16}
\]
Since \(z_1w_1+z_2w_2=1/2\) and both summands are
nonzero, \(d\ne\pm1/2\); these four entries are
again nonzero.

The matrix units \(E_{13},E_{31},E_{23},E_{32}\)
have distinct nonzero joint weights under
\(\operatorname{ad}D_1,\operatorname{ad}D_2\).
Polynomial weight projection, implemented by
commutators with \(D_1,D_2\), therefore isolates all
four units from (E.15) or (E.16). These projection
polynomials vanish at the zero joint weight, so
the eigenvalue \(n\) of \(d\rho(sD_2s)\) leaves
no undifferentiated scalar term. Each isolated
operator annihilates \(v\). Their brackets give the
other off-diagonal units and the traceless diagonal
matrices. Hence
\[
\boxed{\mathfrak{sl}_3\,v=0.}
\tag{E.17}
\]
No genericity argument or Lie-algebra classification
is used.

The exterior Cauchy decomposition in (E.10) now
determines the remaining degrees exactly. An
\(\mathfrak{sl}_3\)-invariant flavor factor must be
\(S_{(m,m,m)}\mathbb C^3=\det^m\), with \(0\le m\le4\).
Its total used fermion number is \(3m\), and the
reflection \(s\) acts by \((-1)^m\). The last
condition in (E.14) therefore leaves only
\[
\boxed{N_{\rm used}=3\quad\text{or}\quad N_{\rm used}=9.}
\tag{E.18}
\]
This conclusion holds with every unused and charge
coefficient retained.

## Resolving the coherent zero/four pairing

In the fixed actual scalar convention, \(P_7(Z)v=0\)
means that its residual occupation-two component
vanishes and its occupation-zero and occupation-four
coefficients are equal as vectors in the same
complementary fiber. This is precisely (O.17) of
the observation calculation. In particular zero/four
cancellation can couple only source components whose
total fermion numbers differ by four.

Apply the unused occupation projection \((1,1)\) to
a putative kernel vector in (E.4), after the
coefficientwise fixed-\(n\) reduction (E.9).
The \(p=3\) source vanishes under this projection:
it would require three occupation-three flavors
among only two used flavors. The remaining \(p=1,2\)
components have total used numbers
\[
4+n,\qquad6+n,
\tag{E.19}
\]
which differ by two. They cannot cancel in the
zero/four equation. Thus the complete positive
residual part of each component vanishes separately:
each satisfies \(\Gamma_Z=-1\). Both components
also satisfy the used \(SO(2)\) invariance and the
fixed fifth-occupation condition in (E.14).

For \(p=1\), \(4+n\) lies between four and eight,
so (E.18) forces its projection to vanish.
Injectivity in (E.11) gives \(p=1=0\).
For \(p=2\), \(6+n\) is neither three nor nine
unless \(n=3\), so this also kills \(p=2\) for
every \(n\ne3\).

Now use the unused projection \((3,3)\).
It kills the \(p=1\) source, and the \(p=2,3\)
components have total used numbers
\[
2+n,\qquad4+n.
\tag{E.20}
\]
Again they differ by two, so each separately has
negative residual chirality. Equation (E.18)
kills \(p=3\) for every \(n\). It also kills
the remaining \(p=2,n=3\) component, since then
\(2+n=5\). The corresponding injectivity statements
in (E.11) remove the original components.
All allowed physical pieces (E.7) therefore vanish,
proving (E.5).

This argument is specifically a coherent-kernel
calculation. It uses an invariant occupation
projection to separate the possible \(p=1/p=3\)
zero/four pairing; it does not omit that pairing
or replace it by independent squared amplitudes.
The fixed phase of the actual scalar is preserved
throughout.

## Exceptional set and present scope

The first criterion (E.3) leaves the explicit parameter set
\[
\{abAB=0\}
\ \cup\
\{\Delta=0,\ x\wedge y\ne0\}
\tag{E.21}
\]
unresolved at this stage of the proof. The second part is a degenerate
two-plane, for which the source-preserving used/unused
orthogonal split in this proof is unavailable.
No claim that its kernel is nonzero is inferred
from the failure of that sufficient condition.
The extensions below resolve additional parts
of this set.

Actual endpoint data must be inserted into (E.2)
in the original flavor frame. The known complex
charge normalization alone does not prove (E.3).
Nor has a cooperative-coordinate sign argument
been substituted for those tests.

The result concerns the specified internal source
at fixed \(g\). In a finite excited normal layer
the full coherent normal polynomial still multiplies
the transported internal coefficients. Its
evaluation can vanish on a chosen isosceles ray;
one internal endpoint theorem does not remove that
normal-polynomial observation question.
Finally, injectivity of this finite endpoint
observation is not yet an exact outgoing-amplitude
theorem. The actual crest parameters, crossing
normal form, complete incoming coefficients, and
binary spectral/outgoing observation remain the
same-field matching requirements.

## A second criterion allowing isotropic active vectors

The individual conditions \(A\ne0\), \(B\ne0\) can be
removed on a larger explicit part of the nondegenerate
two-plane stratum. The following is a second sufficient
criterion for the same conclusion (E.5):
\[
\boxed{ab\ne0,\qquad \Delta\ne0,\qquad ab\ne\frac12.}
\tag{E.22}
\]
Thus one or both active vectors may be isotropic.
The theorem under (E.3) remains available at
\(ab=1/2\) when \(AB\ne0\), and on its stated
nonisotropic collinear stratum. No change to the
fixed-\(g\), physical, or scalar-phase conditions is
made.

To prove (E.22), use the same source-preserving
two-plane reduction and notation (E.12)--(E.14),
but allow some of \(z_1,z_2,w_1,w_2\) to vanish.
Put \(r_i=z_iw_i\). Then
\[
\Delta=4r_1r_2-(r_1+r_2)^2
      =-(r_1-r_2)^2.
\tag{E.23}
\]
At least one \(r_i\) is therefore nonzero; relabel
the two used coordinates so that \(r_1\ne0\).
Since \(a,b,2ab-1\) are nonzero, (E.15) and the
same joint-weight extraction give
\[
d\rho(E_{13})v=d\rho(E_{31})v=0.
\]
Their bracket forces \(N_1=N_3\) on \(v\).
The original \(D_1\) equation forces \(N_1=N_2\),
and \(N_3=N_5=n\) was already fixed. Consequently
\[
\boxed{N_1v=N_2v=N_3v=nv.}
\tag{E.24}
\]
This conclusion uses an actual opposite-root pair,
so no diagonal entry of a matrix with unremoved
off-diagonal terms has been treated as a number
eigencondition.

If at least one of \(z_2,w_2\) is nonzero, (E.15)
also gives at least one of
\(d\rho(E_{23})v=0\), \(d\rho(E_{32})v=0\).
Equation (E.24) supplies weight zero for the
corresponding \(\mathfrak{sl}_2\) Cartan generator.
In a finite-dimensional \(\mathfrak{sl}_2\) module,
a weight-zero vector killed by one root operator
is also killed by the opposite root operator:
in an irreducible summand of positive highest
weight the root map from weight zero is injective,
and only trivial summands remain. This is an
algebraic complete-reducibility fact, not a
Hermitian estimate. Thus both \(E_{23}\) and
\(E_{32}\) kill \(v\), and the whole
\(\mathfrak{sl}_3\) conclusion (E.17) follows.
Its allowed degrees are again (E.18).

There is one remaining case:
\[
z_2=w_2=0.
\]
Then the reflection \(s\) is the identity on the
second used coordinate and acts only on flavors
one and three. Those two flavors form the full
\(\mathfrak{sl}_2\)-invariant module already
established above. Its exterior Cauchy
decomposition has flavor factors
\(\det^m\), \(0\le m\le4\). Equation (E.24)
fixes \(m=n\). The two-flavor restriction of
\(s\) has determinant \(-1\), so its canonical
Fock action on this invariant part is
\((-1)^n\). The required \(\Gamma_Zv=-v\)
therefore forces \(n\) odd. Together with
(E.24), this gives
\[
N_{\rm used}=3n\in\{3,9\}
\tag{E.25}
\]
also in this case. Thus the complete conclusion
of the three-flavor reflection lemma is unchanged,
even though its full \(\mathfrak{sl}_3\) intermediate
statement need not hold on this subcase.

The coherent occupation argument (E.19)--(E.20)
now applies verbatim and proves (E.5) under (E.22).
In particular the sufficient set already proved
on the nondegenerate two-plane stratum includes
\[
ab\ne0,\quad\Delta\ne0,\quad
\bigl((A,B)\ne(0,0)\ \text{or}\ ab\ne1/2\bigr).
\tag{E.26}
\]
For clarity, the additional singly isotropic
case at \(ab=1/2\) in this formula is paid as
follows. Suppose \(A=0,B\ne0\). Relabel so that
\(z_2=0\), \(z_1\ne0\); then \(w_1,w_2\ne0\)
and \(z_1w_1=1/2\). Direct multiplication gives
\[
sD_2s=E_{11}+2z_1w_2E_{12},\qquad
(sD_1s)_{32}=4aw_2\ne0.
\tag{E.26a}
\]
Weight extraction first gives \(E_{12}v=0\).
The eigencondition \(d\rho(sD_2s)v=nv\) then
gives \(N_1v=nv\), with no unremoved off-diagonal
term. Together with \(D_1v=0\) and \(N_3v=nv\),
all three occupations are \(n\). The other
displayed entry gives \(E_{32}v=0\).
The weight-zero \(\mathfrak{sl}_2\) argument
supplies \(E_{21}v=E_{23}v=0\), and brackets
give the full \(\mathfrak{sl}_3\) action.
The case \(B=0,A\ne0\) is the transpose argument.
This proves the singly isotropic part of (E.26).
The doubly isotropic value \(A=B=0,\ ab=1/2\)
has not been decided by this extension.
Failure of (E.26) is not asserted to produce a
kernel.

## Actual mixed-germ corollary

The coefficient calculation in
[the endpoint transport](endpoint-transport.md),
(E.23)--(E.28), establishes the following actual
identities in the two-variable analytic Agmon germ:
\[
\begin{split}
ab&=z_a^2\,\gamma(z_b,z_a),
&\gamma(0,0)&=-\frac{675}{7664},\\
\Delta&=z_a^2\,\delta(z_b,z_a),
&\delta(0,0)&=-\frac{99692}{427063}.
\end{split}
\tag{E.27}
\]
On the entire local breathing line,
\(a=b=0\), \(x=y\), and \(A=B=1\).
These are actual transport identities with the
fixed original flavor phases, not choices of a
test source.

It follows that on a sufficiently small fixed
mixed-germ neighborhood, every endpoint with
\(z_a\ne0\) satisfies (E.3), and also (E.22).
Therefore the complete internal endpoint
observation is injective on every physical
fixed-\(g\) source at each of those endpoints.
This is a finite-endpoint statement, with both
paired vectors and the actual scalar line kept.
It does not extend the nonvanishing factors in
(E.27) to the first crest. Proving that continuation
is the remaining dynamical parameter gate.

## Degenerate-plane continuation without a genericity assumption

There is also a direct exact argument for the
independent degenerate two-plane when \(AB\ne0\).
Together with (E.3), it proves
\[
\boxed{abAB\ne0\quad\Longrightarrow\quad
       \ker(P_7(Z)|_{\mathcal A_g})=\{0\}.}
\tag{E.28}
\]
Only \(\Delta=0\), \(x\wedge y\ne0\) needs an
additional proof. Then \(C^2=AB\ne0\), and
\[
y=\frac CAx+u,\qquad
u\ne0,\quad u^tu=0,\quad u^tx=0.
\tag{E.29}
\]
The complement \(x^\perp\) is a nondegenerate
three-dimensional complex orthogonal space.
Choose an isotropic partner \(u'\in x^\perp\)
with \(u^tu'=1\). There is an explicit
\(g_s\in SO(4,\mathbb C)\), \(s\ne0\), fixing
\(x\) and the orthogonal remaining line, with
\[
g_su=su,\qquad g_su'=s^{-1}u'.
\]
Thus \(g_sx=x\) and
\(g_sy=(C/A)x+su\), with \(a,b\) unchanged.
The endpoint pairs converge as \(s\to0\) to
the nonisotropic collinear pair
\((x,(C/A)x,a,b)\).

This limit proves the kernel statement directly.
If \(\psi\in\mathcal A_g\) were in the original
kernel, its active factor is fixed by every
\(g_s\). Clifford covariance, with the original
fixed scalar index line, gives
\[
P_7(g_sZ)\psi
=\rho(g_s)P_7(Z)\rho(g_s)^{-1}\psi=0.
\tag{E.30}
\]
The actual \(P_7(Z)\) is a finite Clifford
polynomial in the normalized residual frame.
The finite limiting pair therefore gives
\(P_7(Z_0)\psi=0\) by continuity. The collinear
case of (E.3) is injective, forcing \(\psi=0\).
The flavor boosts act neither on the fifth
occupation nor on the charge module; they
commute with physical \(K\) and preserve the
fixed energy. No scalar index rotation, rank
genericity, or nonzero-minor assumption enters
this argument.

## A single scalar sufficient condition

The preceding criteria have a concise useful
consequence. With \(t=ab\), the normalization
in (E.1) gives \(C=1-t\). If \(AB\ne0\),
(E.28) applies for every \(t\ne0\). If
\(AB=0\) and \(t\ne1\), then
\(\Delta=-(1-t)^2\ne0\), so (E.22) applies
provided \(t\ne0,1/2\). Hence, without any
condition on the individual active vectors,
\[
\boxed{
t=ab\notin\{0,\tfrac12,1\}
\quad\Longrightarrow\quad
\ker(P_7(Z)|_{\mathcal A_g})=\{0\}
\quad\text{for every }g.
}
\tag{E.31}
\]
This is a sufficient criterion, not a claim
that all three exceptional values have a
nonzero kernel. Many points at \(t=1/2\)
or \(t=1\) are already covered by (E.26)
or (E.28).

One actual exceptional family has an exact
kernel description. On the breathing line
in the transport calculation,
\(a=b=0\), \(x=y\), and \(x^tx=1\).
An active \(SO(4,\mathbb C)\) rotation carries
the original residual flavor to this line.
It fixes the entire \(\mathcal I_{294}\)
source, whose residual volume is negative.
Thus the pulled-back endpoint chirality is
negative on every source vector, and
\[
\boxed{
\ker(P_7(Z_{\rm breathing})|_{\mathcal A_g})
=\mathcal A_g.
}
\tag{E.32}
\]
This remains true after the actual parity,
color-conjugation, and Weyl filters. It does
not assert nonemptiness of every filtered
energy layer. It identifies the kernel on
the actual breathing transport family, not
on a separately prepared source. This
family does not supply the mixed
crest-to-shore characteristic.

In particular \(t<0\) is sufficient for the
actual real Agmon path. The original-frame
reality and the negative initial coefficient
in (E.27) have been proved in the endpoint
transport calculation. Proving that this
external product does not return to zero
before the actual first crest would therefore
pay every algebraic parameter condition in
this finite observation theorem. That
non-return assertion is still a dynamical
requirement, not a consequence of the theorem.
