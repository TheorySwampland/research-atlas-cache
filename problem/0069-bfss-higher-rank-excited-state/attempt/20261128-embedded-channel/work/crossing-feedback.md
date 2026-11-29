# Fixed channel energy at the forbidden crest

Date: 2026-11-29. This note supplies a new local action family
near the actual synchronized \(T_{111}\)-to-\(P_{004}\) connector.
It keeps the internal child energy fixed before taking the crest
stationary point. The result distinguishes two operations that
must not be interchanged when calculating an individual channel.

The geometry is the actual principal geometry of
[the forbidden path][path] and [the shore match][shore]. The
conclusions below are not yet amplitudes of the complete BFSS
matching problem. In particular, the already established
conditional local second-crossing estimate (F.34)--(F.39) is not
repeated or promoted to an actual outgoing theorem here.

## The unsynchronized action

Use the unit-side normalization
\[
 j^2=\frac34,\qquad E=\frac92,\qquad
 A(c)=4c+\frac{j^2}{c^2},\qquad
 c_m=(j^2/2)^{1/3},\qquad
 \Delta=E-A(c_m)>0 .
 \tag{F.1}
\]
The first crest is
\[
 q_c=(u,v)=(c/\sqrt2,2c/\sqrt3),\qquad R_c=2c/\sqrt3.
 \tag{F.2}
\]
Write \(r\) for the spectator energy and \(e=E-r\) for the
internal energy of the separated \(P_4\) symbol. They obey
\[
 p_4=p_c^2+A(c)+\frac12p_R^2+\frac{j^2}{2R^2},
 \qquad e+r=E .
 \tag{F.3}
\]
The variables \(r,e\) here are principal energy parameters. An
eventual exact child eigenvalue \(\mu\) would enter as
\(e=\mu/L\); an exact continuous child spectral fiber has the
same energy interpretation. Neither kind of exact spectrum is
identified with \(A(c)\).

Let \((c_*,r_*)\) be the actual synchronized minimum established
in (P.27)--(P.37) of [the forbidden path][path]. In particular
\[
 c_*>c_m+\frac1{30},\qquad
 0<r_*<\Delta,\qquad
 c_*>C_+(E-r_*),\qquad
 R_{c_*}<\frac j{\sqrt{2r_*}} ,
 \tag{F.4}
\]
where \(C_+(e)>c_m\) is the outer turning root \(A(C_+(e))=e\).
All inequalities are strict. Choose a sufficiently small fixed
rectangle around \((c_*,r_*)\) on which they remain strict.

Before synchronizing the two times, define
\[
\begin{split}
 I(c,r)&=\int_{C_+(E-r)}^c\sqrt{A(C)-E+r}\,dC,\\
 J_{\rm rel}(R,r)
   &=\int_R^{j/\sqrt{2r}}\sqrt{j^2/s^2-2r}\,ds,\\
 \Phi(c,r)&=S_T(q_c)+I(c,r)+J_{\rm rel}(R_c,r).
\end{split}
 \tag{F.5}
\]
The triangle action \(S_T\) is the same actual action used in
the previous transport calculation. Formula (F.5) retains the
separated child energy as a parameter. It is not the already
minimized action \(S_T(q_c)+S_P(q_c)\).

Every term in (F.5) is real analytic on this rectangle. For the
internal integral, the positive simple turning root permits the
substitution \(C=C_+(E-r)+t^2\), which removes its apparent
endpoint square-root singularity. The upper endpoint stays a
positive distance away. The spectator integral has the same
property, or its explicit artanh formula in the shore note
can be used. No differentiation of an unregularized singular
endpoint integral is required.

## Exact derivative and strict energy ordering

Put
\[
 p(c,r)=\sqrt{A(c)-E+r},\qquad
 v(c,r)=\sqrt{j^2/R_c^2-2r}.
 \tag{F.6}
\]
Both have a fixed positive lower bound on a smaller rectangle.
The actual flight times are
\[
 T_i(c,r)=\int_{C_+(E-r)}^c
                      \frac{dC}{2\sqrt{A(C)-E+r}},
 \qquad
 T_r(R,r)=\frac{\sqrt{j^2-2rR^2}}{2r}.
 \tag{F.7}
\]
Endpoint differentiation of the regularized actions gives
\[
 \Phi_r=T_i(c,r)-T_r(R_c,r),
 \qquad
 \boxed{\Phi_{cr}=\frac1{2p(c,r)}
                  +\frac{2}{\sqrt3\,v(c,r)}>0.}
 \tag{F.8}
\]
The sign includes the dependence of the actual crest radius
\(R_c\) on \(c\). Dropping that dependence would change the
fixed-channel stationary equation.

The internal flight time increases with \(r\). This follows
from the positive Jacobi variation of the strictly convex
potential \(A\), as in the proof of (F.9) in the shore note.
The spectator derivative is explicitly
\[
 \partial_r T_r(R,r)
   =-\frac{j^2-rR^2}{2r^2\sqrt{j^2-2rR^2}}<0 .
 \tag{F.9}
\]
Consequently \(\Phi_{rr}>0\), uniformly on a sufficiently small
fixed rectangle. There is also a direct positive expression
for the other diagonal Hessian entry:
\[
 \Phi_{cc}
  =\frac{d^2}{dc^2}S_T(q_c)
     +\frac{A'(c)}{2p(c,r)}
     +\frac43\,\frac{j^2}{R_c^3v(c,r)}>0 .
 \tag{F.10}
\]
Here \(A'(c)>0\) because \(c>c_m\), and the restricted triangle
action has positive Hessian.

Let \(r_P(c)\) be the unique synchronization value, defined by
\(\Phi_r(c,r_P(c))=0\). It is the energy split used when
computing the distance to the entire allowed sea. The implicit
function theorem now gives the precise ordering
\[
 \boxed{r_P'(c)=-\frac{\Phi_{cr}}{\Phi_{rr}}<0,\qquad
              (E-r_P(c))'>0.}
 \tag{F.11}
\]
Thus different nearby crest scales in this synchronized family
lead to different conserved internal energies.

## A positive joint Hessian

The previous minimized crest action is
\[
 F(c)=\Phi(c,r_P(c))=S_T(q_c)+S_P(q_c).
 \tag{F.12}
\]
The actual one-switch proof gives \(F''(c_*)>0\). Differentiating
(F.12) before setting \(c=c_*\) gives
\[
 F''(c)=\Phi_{cc}-\frac{\Phi_{cr}^2}{\Phi_{rr}}
             \quad\hbox{at }r=r_P(c).
 \tag{F.13}
\]
Therefore
\[
 \boxed{\operatorname{Hess}_{c,r}\Phi(c_*,r_*)>0.}
 \tag{F.14}
\]
This is a Schur-complement statement using the actual
synchronized action, not a new assumption of convexity of
the minimum of the two sheet potentials.

Shrink the rectangle once more so that, for fixed constants
\(0<a<A<\infty\),
\[
 a I\le\operatorname{Hess}\Phi(c,r)\le A I,\qquad
 a\le\Phi_{cr}(c,r)\le A .
 \tag{F.15}
\]
The constants depend only on the chosen fixed neighborhood of
the actual connector. They do not involve the semiclassical
parameter, a child level spacing, or a degeneracy index.
The upper bound follows from analyticity on the compact
rectangle; the lower bound follows from (F.14) and continuity.

## The stationary point for one fixed channel

For a fixed \(r\) near \(r_*\), the crest stationary point is
instead determined by
\[
                   \Phi_c(\widehat c(r),r)=0 .
 \tag{F.16}
\]
It exists uniquely near \(c_*\), since \(\Phi_{cc}>0\), and
\[
 \boxed{\widehat c'(r)=-\frac{\Phi_{cr}}{\Phi_{cc}}<0.}
 \tag{F.17}
\]
In particular \(-\widehat c'\) has fixed positive upper and
lower bounds after restricting the energy interval. The map
from this interval to its crest interval is a local analytic
diffeomorphism. With the internal energy \(e=E-r\), the map
\(e\mapsto\widehat c(E-e)\) is increasing.

The two maps (F.11) and (F.17) are not inverses. They solve
different stationary equations. At the synchronized point,
\[
 r_P'(c_*)\,\widehat c'(r_*)
       =\frac{\Phi_{cr}^2}{\Phi_{cc}\Phi_{rr}}\in(0,1).
 \tag{F.18}
\]
In particular, one must not assign the already optimized
shore action \(S_P(q_c)\) to every fixed child energy.

Define the local fixed-channel exponent
\[
                   \mathcal J(r)=\Phi(\widehat c(r),r).
 \tag{F.19}
\]
Then
\[
\begin{gathered}
 \mathcal J(r_*)=\mathcal S_*,
 \qquad\mathcal J'(r_*)=0,\\
 \boxed{\mathcal J''(r)
     =\Phi_{rr}-\frac{\Phi_{cr}^2}{\Phi_{cc}}>0.}
\end{gathered}
 \tag{F.20}
\]
On a fixed smaller interval there are constants \(a_1,A_1>0\)
such that
\[
 a_1(r-r_*)^2
 \le\mathcal J(r)-\mathcal S_*
 \le A_1(r-r_*)^2 .
 \tag{F.21}
\]
Likewise, uniformly in \(r\), Taylor's formula at
\(\widehat c(r)\) gives
\[
 \Phi(c,r)=\mathcal J(r)
       +\frac12 h(c,r)(c-\widehat c(r))^2,\qquad
                  0<a\le h(c,r)\le A .
 \tag{F.22}
\]
These are quantitative statements about the actual radial
channel action family. They exhibit a nondegenerate
\(O(\sqrt\epsilon)\) energy window at the least action, as
well as the crest stationary width at each fixed energy.

The fixed-energy phase has its own actual characteristic
interpretation. Put
\[
 \sigma_r(c,R)=I(c,r)+J_{\rm rel}(R,r).
 \tag{F.22a}
\]
It satisfies
\[
 (\partial_c\sigma_r)^2+
       \frac12(\partial_R\sigma_r)^2
       =A(c)+\frac{j^2}{2R^2}-E .
 \tag{F.22b}
\]
On the first crest, \(\Phi_c=0\) says that the tangential
components of \(\nabla_{u,v}S_T\) and
\(\nabla_{u,v}\sigma_r(\sqrt2u,v)\) sum to zero. Their
Euclidean norms agree by their two eikonal equations and
the equality of the sheet potentials. At \((c_*,r_*)\)
their normal components are opposite and nonzero, by the
proved transverse matching. Continuity preserves this
choice on the local family. Hence the entire momenta are
opposite at \(q_{\widehat c(r)}\), not just their tangential
components.

In particular, if \(r_T(c)\) denotes the spectator energy
inherited from the triangle Agmon momentum,
\[
 r_T(c)=\frac{j^2}{2R_c^2}
                -\frac12(\partial_v S_T(q_c))^2 ,
 \qquad
 \boxed{r_T(\widehat c(r))=r,\qquad
        r_T'(c_*)=1/\widehat c'(r_*)<0.}
 \tag{F.22c}
\]
Thus this is a local family of matched first-crest momenta
with different conserved channel energies, rather than an
independently prepared family on the \(P_4\) side.

Only the member \(r=r_*\) has simultaneous internal and
spectator turning times. At another fixed \(r\), the two
separated actions describe their respective forbidden
factors; the corresponding two turning continuations must
be matched as those factors. No single real shore reached
at one common imaginary time is asserted for every member.
That distinction is exactly why the unsynchronized phase
is required in a fixed-channel calculation.

## What this says about a coherent crest integral

There is a useful precise consequence if the later operator
matching produces the following channel representation.
Let \(V\) be a fixed finite-dimensional core space and let
\(M(c,r):V\to W\) be a smooth family retaining the complete
target multiplicity. Fix a cutoff supported in the rectangle,
equal to one near all the stationary points under consideration.
The coherent integral
\[
 \mathcal L_\epsilon(r)a
   =\int e^{-\Phi(c,r)/\epsilon}M(c,r)a\,\chi(c)\,dc
 \tag{F.23}
\]
is an integral of amplitudes before taking any norm.
Uniform Laplace expansion, justified by (F.15), (F.22), gives
\[
 \frac{e^{\mathcal J(r)/\epsilon}}{\sqrt{2\pi\epsilon}}\,
      \mathcal L_\epsilon(r)
  =\frac{M(\widehat c(r),r)}
         {\sqrt{\Phi_{cc}(\widehat c(r),r)}}+O(\epsilon)
 \tag{F.24}
\]
in operator norm, uniformly on a fixed smaller energy interval.
Only finitely many bounded derivatives are required for this
leading remainder. It is not inferred from a pointwise positive
Gram.

Suppose the matrix on the right has zero common kernel on
that interval. Its integrated Gram is then strictly positive:
for a fixed \(\gamma>0\),
\[
 \int
 \frac{M(\widehat c(r),r)^*M(\widehat c(r),r)}
      {\Phi_{cc}(\widehat c(r),r)}\,dr\ge\gamma I_V .
 \tag{F.25}
\]
Compactness of the unit sphere in \(V\) proves this assertion.
Equations (F.24)--(F.25) then prove, for small \(\epsilon\),
\[
 \int e^{2\mathcal J(r)/\epsilon}
       \|\mathcal L_\epsilon(r)a\|^2\,dr
                 \ge \pi\gamma\epsilon\,\|a\|^2 .
 \tag{F.26}
\]
One can instead select finitely many energies \(r_1,\ldots,r_N\)
for which the direct-sum matrix in (F.24) is injective. The same
conclusion about that finite sampling persists if each \(r_i\)
is replaced by an actual channel energy tending to \(r_i\),
provided that (F.24) is uniform for those exact channels.
No density of the actual child spectrum is asserted by this
finite-dimensional observation.

The point of (F.23)--(F.26) is its retained channel parameter.
A single crest integral at one energy could annihilate a
nonzero analytic observation. A family with nondegenerate
fixed-energy saddles can retain the whole observation germ.
It still has to be shown that the physical amplitudes have
this representation, with the same-field incoming terms and
all other routes included in its matrix and remainder.

## Scope of the channel interface

The actual first-crest observation theorem gives an injective
analytic germ for the complete finite source, including the
transverse normal variables. Equations (F.11)--(F.26) presently
pay the radial energy parameter of that interface. Restricting
an arbitrary finite normal state to the isosceles plane can
lose an odd transverse component. Thus no complete-normal-core
injection is inferred from radial sampling alone.

The full-shape one-switch action already has a positive
transverse crest Hessian, by (P.37c)--(P.37f) of [the forbidden
path][path]. To combine that statement with (F.23) for every
normal layer, the actual fixed-energy channel representation
must retain the transverse angular or momentum parameter and
its actual child angular decomposition. Appending a dummy
angle to (F.5) would not pay that construction.

The entire \(P_4\) branch is also not a pure discrete child
space. Its leading child fiber contains the full fast charge
module and the child Cartan module, as well as
\(\mathbb V_+\otimes\mathbb V_-\). The eventual decomposition
has both continuum-admitting types and potentially protected
types. A proof of spectral sampling in a compact child type
must establish that the same matched output has a nonzero
projection to that type and respect its physical finite
symmetry conditions. The principal turning energy alone
establishes none of those facts.

Finally, the fixed-channel action here follows the specified
one-switch \(T\)-to-\(P_4\) route. It does not remove the
mandatory complete second crossing, returning-scale sheet
patterns, or other contributions to the same spectral fiber.
Those contributions must enter coherently before (F.24) can be
claimed for the actual BFSS amplitude. The new result is the
unsynchronized energy action, its positive joint Hessian,
the two distinct monotone stationary maps, and the resulting
correctly parameterized local coherent-integral test.

[path]: forbidden-path.md
[shore]: forbidden-shore-match.md
