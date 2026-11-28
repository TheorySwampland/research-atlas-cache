# Actual forbidden path

Date: 2026-11-28. This note constructs an actual principal forbidden
characteristic from the occupied triangle well, through the regular
\(T_{111}/P_{004}\) crest, to a simultaneous turning point on the
\(P_{004}\) sea. Its real continuation escapes in the spectator coordinate.
The scale varies along the characteristic. No prescribed configuration
curve is substituted for Hamilton's equations.

There are two results that change the route. The pure strong-anisotropy
unstable branch does cross the first crest, but its inherited internal
energy is below the minimum of the occupied \(P_{004}\) principal symbol;
it cannot be the desired connector. A mixed breathing/anisotropy branch
does connect, and is uniquely selected by equal internal and relative
imaginary flight times. The two pieces minimize their respective actions;
the joined curve is the unique minimum among full shape paths with one
switch at this crest. An unrestricted minimum among paths allowed to switch sheets
repeatedly is not identified here.

All statements concern the scalar principal dynamics of the complete
occupation branches. A new unavoidable fast crossing at \(a=b=2c\)
requires the full \(P_{004}\oplus P_{200}\oplus P_{020}\) cluster before
the shore is reached. The transport of the same quantum field through
that cluster, the first crest's complete matrix, and the actual outgoing
channel amplitudes remain separate requirements.

## Actual metric and an isospectral contraction

Use the unit-side normalization of
[the quantum well](quantum-dark-kernel.md):
\[
 j^2=\frac34,\qquad E=\frac92,\qquad
 \rho=\frac1{\sqrt2}.
\tag{P.1}
\]
The principal shape symbol from
[the occupied well](occupied-rotating-well.md), (W.26), is
\[
 p_j(G,\Xi)=2\operatorname{tr}(G\Xi^2)+U_j(G),
 \qquad df=\operatorname{tr}(\Xi\,dG).
\tag{P.2}
\]
Write
\(G=R_\theta\operatorname{diag}(u^2,v^2)R_\theta^t\), with
\(0<u\le v\). The associated configuration metric is exactly
\[
 ds^2=du^2+dv^2+
 \frac{(u^2-v^2)^2}{u^2+v^2}\,d\theta^2.
\tag{P.3}
\]
For example, the off-diagonal cotangent pairing gives
\(p_\theta=2(u^2-v^2)\Xi_{12}\); inserting this in (P.2) gives
the inverse of the last coefficient in (P.3).

There is a useful contraction stronger than merely invoking reflection
symmetry. Map \(G\) to
\(\operatorname{diag}(u^2,v^2)\), aligning the selected root \(c\)
with the short eigenaxis. This does not increase kinetic length and
preserves \(\operatorname{tr}G^{-1}\). It also decreases the triangle
perimeter and the selected-root length. Here is an exact proof of the
perimeter assertion.

The squared side lengths have the form
\[
 t_r=A+B\cos(2\theta-2\theta_r),\qquad
 A=u^2+v^2,\quad B=u^2-v^2\le0,
\]
where the three doubled root angles differ by \(2\pi/3\). Their
elementary symmetric functions are
\[
 e_1=3A,\quad e_2=3A^2-\frac34B^2,\quad
 e_3=A^3-\frac34AB^2+\frac14B^3\cos6\theta.
\tag{P.4}
\]
For \(P=a+b+c\), \(q=ab+bc+ca\), and \(p=abc=\sqrt{e_3}\),
\[
 q=\frac{P^2-e_1}{2},\qquad q^2=e_2+2pP,
 \qquad \frac{dp}{dP}=q-\frac pP>0.
\tag{P.5}
\]
At fixed \(e_1,e_2\), the perimeter therefore increases with \(e_3\).
Since \(B\le0\), (P.4) is minimized at \(\theta=0\) modulo
\(\pi/3\). Also \(\sqrt2u\le\sqrt{2G_{11}}=c\). Hence this same
contraction decreases both
\[
 U_T=a+b+c+\frac{j^2}{2}\operatorname{tr}G^{-1},
 \qquad U_4=4c+\frac{j^2}{2}\operatorname{tr}G^{-1}.
\tag{P.6}
\]
It consequently decreases the Agmon length for either potential, and
for their pointwise minimum, after taking the positive part above \(E\).
The sorted-eigenvalue map is locally Lipschitz; (P.3) gives the assertion
almost everywhere, including paths through eigenvalue coincidence by
continuity. This is an actual variational reduction, not an assumption
that a symmetric endpoint has a symmetric minimizer.

For a fixed isosceles endpoint, the contraction fixes both endpoints.
Thus the full shape action minimum to such an endpoint is attained in
the isosceles plane. It also sends the \(P_4\) sea into itself. If an
arbitrary endpoint is on the first crest \(a+b=3c\), its contraction
is on or beyond the isosceles crest, since
\[
 \frac{(a+b)^2}{c^2}
 \le 2\left(\frac{3\operatorname{tr}G}{c^2}-1\right)
 \le 1+3\frac{v^2}{u^2}.
\tag{P.7}
\]
A contracted path may then be stopped at its first crest crossing.
These facts reduce a putative unrestricted least-action connector to
the isosceles plane, but do not by themselves prove that it switches
sheets only once.

## The triangle action and its true unstable graph

On the invariant diagonal plane, set
\[
 c=\sqrt2u,\qquad a=b=\frac{\sqrt{u^2+3v^2}}{\sqrt2},
 \qquad \kappa=\sqrt{\frac83}.
\tag{P.8}
\]
The first crest is \(v=\kappa u\). The exact triangle potential is
\[
 U_T(u,v)=\sqrt2u+\sqrt2\sqrt{u^2+3v^2}
       +\frac{j^2}{2}(u^{-2}+v^{-2}).
\tag{P.9}
\]
Its Hessian is positive definite throughout the positive quadrant:
the norm term is convex and the inverse powers have strictly positive
diagonal Hessian. Its unique minimum is \(q_0=(\rho,\rho)\), with
value \(E\). For each positive endpoint \(q\), define
\[
 S_T(q)=\inf_{x(-\infty)=q_0,\ x(0)=q}
 \int_{-\infty}^0
 \left(\frac12|\dot x|^2+U_T(x)-E\right)ds.
\tag{P.10}
\]
This infimum is attained uniquely. A direct-method proof is short:

* An exponential tail from the well followed by a compact segment has
  finite action.
* The arithmetic-geometric inequality bounds the Agmon length by this
  action. The linear growth of \(U_T\) at infinity and its inverse-square
  divergence at either axis keep every action-bounded curve in a common
  compact subset of the positive quadrant. Approaching an axis costs
  a logarithmically divergent length; approaching infinity costs a
  length of order at least the radius to the power \(3/2\).
* Local \(H^1\) compactness and lower semicontinuity give a minimizer.
  Its finite kinetic action gives uniform continuity on the past
  half-line. The integrability of \(U_T-E\), together with its unique
  zero, then forces \(x(s)\to q_0\) as \(s\to-\infty\).
* Strict convexity of the integrand on this convex domain gives
  uniqueness.

The minimizer satisfies the actual Euclidean Hamilton equations and
zero-energy identity
\[
 q''=\nabla U_T(q),\qquad
 \frac12|q'|^2=U_T(q)-E,\qquad
 q'(0)=\nabla S_T(q).
\tag{P.11}
\]
Thus \(p=i\nabla S_T\) lies on the complex characteristic
\(p_T=E\). Equality in the length/action inequality identifies
\(S_T\) with the triangle Agmon distance. By (P.3)--(P.6), this is
also the full shape minimum for a fixed isosceles endpoint.

The second variation is
\[
 \int_{-\infty}^0
 \left(|\zeta'|^2+\zeta^t\nabla^2U_T(q)\zeta\right)ds>0
 \quad(\zeta\ne0).
\tag{P.12}
\]
Consequently the unstable endpoint map has no conjugate point, and
\(S_T\) is analytic with positive Hessian. This can be seen by starting
on the local analytic unstable manifold and applying the invertible
Jacobi endpoint map along the unique solution. In the full shape
direction transverse to the diagonal plane, (P.3) has positive kinetic
coefficient away from \(u=v\), while (P.4)--(P.5) give
\(\partial_\theta^2U_T>0\) when \(u<v\). Its Jacobi form is the
sum of these positive kinetic and potential terms. Together with the
positive regular normal Hessian near the well, this excludes a
transverse conjugate point on these triangle segments as well. More
explicitly, on a nonisotropic trajectory \(u-v\) has leading order
\(e^{\nu s}\), and an unstable physical shear Jacobi field has the
same decay. Its spectral-angle variation is bounded in the past, so
the boundary term from the coefficient in (P.3) vanishes there. The
degenerate eigenvalue coordinates at the well create no extra Jacobi
zero mode.

For ordered endpoints \(u\le v\), the minimizer is ordered at every
time. Indeed sorting \((u,v)\) preserves its Euclidean speed and
decreases (P.9); uniqueness then forces \(u(s)\le v(s)\). One direct
form of the required potential inequality is
\[
 \sqrt{v^2+3u^2}+\sqrt{u^2+3v^2}\ge2(u+v),
\]
whose squared verification reduces to \(3(u^2-v^2)^2\ge0\).
For a nonisotropic endpoint the inequality \(u(s)<v(s)\) is strict
at every finite time, by uniqueness of the invariant \(u=v\) ODE.

Write \(W=U_T-j^2(u^{-2}+v^{-2})/2\). On \(u\le v\),
\[
 W_u\le\frac3{\sqrt2},\qquad
 \frac3{\sqrt2}\le W_v<\sqrt6.
\tag{P.13}
\]
Therefore \(u''<0\) whenever \(u<\rho\), and \(v''>0\)
whenever \(v>\rho\). After the last downward crossing of \(u=\rho\)
one has \(u'<0\); after the last upward crossing of \(v=\rho\)
one has \(v'>0\). Also
\[
 v(s)\le\max\{\rho,v(0)\},
\tag{P.14}
\]
since a larger interior maximum would contradict \(v''>0\).

The local analytic unstable chart has positive exponents
\(3,\nu\), with \(\nu^2=21/2\), on this plane. In the full shape
chart they are \(3,\nu,\nu\). There are no nonlinear resonances:
the largest exponent is smaller than twice the smallest. The analytic
homological construction therefore gives local coordinates with
\[
 z_b'=3z_b,\qquad z_a'=\nu z_a,
 \qquad q=Q(z_b,z_a),\quad \eta=\nabla S_T(Q(z_b,z_a)).
\tag{P.15}
\]
The usual majorant construction converges here because the degree-\(m\)
divisors \(n\cdot(3,\nu)-\lambda_i\) are bounded below by
\(3m-\nu>0\) for \(m\ge2\). A mixed escaping trajectory must
retain both variables. It cannot in general be written as a convergent
power series in the single variable \(e^{\nu s}\).

## A real failure of the strong-anisotropy route

In the mass-one normal coordinates
\(q_b=(u+v-2\rho)/\sqrt2\), \(q_a=(u-v)/\sqrt2\),
\[
 U_T-E=\frac92q_b^2+\frac{21}{4}q_a^2
 -6q_b^3-\frac{75}{4}q_bq_a^2+\frac38q_a^3+O(|q|^4).
\tag{P.16}
\]
The strong unstable branch directed toward the selected crest has
\[
 q_a=-A e^{\nu s}+O(e^{2\nu s}),\qquad
 q_b=-\frac{25}{44}A^2e^{2\nu s}+O(e^{3\nu s}),\quad A>0.
\tag{P.17}
\]
It initially has \(u<\rho<v\), \(u+v<\sqrt2\), and
\((u+v)'<0\). This region persists, since
\[
 W_u+W_v\le3\sqrt2,\qquad
 j^2(u^{-3}+v^{-3})\ge\frac{12}{(u+v)^3}
 \ge3\sqrt2.
\tag{P.18}
\]
Thus \((u+v)''\le0\), while \(u\) decreases and \(v\) increases.
It meets \(v=\kappa u\) in finite time and transversely. If it did
not, it would remain in a compact positive region with \(u'\) bounded
strictly away from zero in the negative direction. At its crossing,
\[
 v\le\frac{8\sqrt2-4\sqrt3}{5},\qquad
 c\le\frac{4\sqrt6-6}{5}.
\tag{P.19}
\]

The separated \(P_4\) energies inherited from the same imaginary
momentum would be
\[
 r=\frac{j^2}{2v^2}-\frac{v'^2}{2},\qquad
 i=4\sqrt2u+\frac{j^2}{2u^2}-\frac{u'^2}{2},
 \qquad r+i=E\quad\hbox{at the crest}.
\tag{P.20}
\]
Along the triangle segment, \(dr/dv=-W_v\). Equations
(P.13), (P.19) therefore give
\[
 r>\frac{15-44\sqrt3+48\sqrt2}{20}>\frac14.
\tag{P.21}
\]
For the last strict inequality, it suffices to check
\(5+24\sqrt2>22\sqrt3\); squaring reduces it to
\(48\sqrt2>55\).

But the occupied \(P_4\) internal principal potential is
\[
 A(c)=4c+\frac{j^2}{c^2},\qquad
 c_m=\left(\frac38\right)^{1/3}=\frac{\sqrt[3]3}{2},
 \qquad e_m=\min A=6c_m=3\sqrt[3]3.
\tag{P.22}
\]
Hence the inherited internal energy satisfies
\[
 i=E-r<\frac{17}{4}<e_m,
 \qquad (17/4)^3=4913/64<81=e_m^3.
\tag{P.23}
\]
There is no real internal \(P_4\) energy curve at this value. Positive
relative energy alone did not pay the shore condition. This rejects
this particular characteristic as the \(P_4\) escape route; it is not
a statement about the exact SU(2) spectrum or a new binding estimate.

## Mixed-branch shooting with the same momentum

Parameterize the complete isosceles first crest by
\[
 q_c=(c/\sqrt2,\ 2c/\sqrt3),\qquad
 \eta(c)=\nabla S_T(q_c).
\tag{P.24}
\]
The entire crest is forbidden: its potential is
\(4c+11j^2/(8c^2)\), with minimum \(6(33/64)^{1/3}\), and the cube
of the ratio of this minimum to \(E\) is \(11/9>1\).
Each endpoint has its own unique actual triangle minimizer. The
functions \(r(c),i(c)\) defined from (P.20) are continuous and
analytic, with \(i(c)=E-r(c)\). Let \(c_s\) denote the strong-branch
crossing. It obeys (P.19), (P.21).

Integrating \(dr/dv=-W_v\) from the last upward crossing of
\(v=\rho\) gives, whenever the endpoint is above that line,
\[
 r(c)\le\frac34-\frac3{\sqrt2}(v_c-\rho).
\tag{P.25}
\]
The inequality is strict for a nonisotropic endpoint. At
\[
 \bar c=\frac{3\sqrt6}{8}<1,\qquad
 v_{\bar c}=\frac{3\sqrt2}{4},
\tag{P.26}
\]
its right side is zero. Thus \(r(\bar c)<0\). The bound in (P.19)
also gives \(c_s<\bar c\).

Put \(d=E-e_m\). By (P.23), \(0<d<1/4\). Choose \(c_R\) as the
first zero of \(r\) after \(c_s\), and \(c_L\) as its last value
\(d\) before \(c_R\). No monotonicity of \(r\) is assumed. Then
\[
 c_s<c_L<c_R<\bar c<1,
 \quad r(c_L)=d,\quad r(c_R)=0,
 \quad 0<r(c)<d\quad(c_L<c<c_R).
\tag{P.27}
\]
All these endpoints have \(u_c<\rho<v_c\), so
\(\eta_u(c)<0<\eta_v(c)\).

A second exact bound locates the internal branch. From
\(di/du=4\sqrt2-W_u\ge5/\sqrt2\), integrated after the last
downward \(u=\rho\) crossing,
\[
 i(c)\le\frac{19}{4}-\frac5{\sqrt2}(\rho-u_c)
       =\frac94+\frac52c.
\tag{P.28}
\]
Since \(i\ge e_m\) on the closed shooting interval,
\[
 c\ge\frac25(e_m-9/4)>c_m+\frac1{30}.
\tag{P.29}
\]
The strict last bound follows from \(c_m>2/3\). For
\(c\in(c_L,c_R)\), let \(C_+(i)>c_m\) be the outer root of
\(A(C_+)=i\). Equation (P.20) and \(\eta_u<0\) now imply
\(c>C_+(i)\). Both inherited velocities therefore point toward
the appropriate \(P_4\) turning points.

Switch to the actual \(P_4\) Euclidean equations at \(q_c\), retaining
exactly the same \(q_c,\eta(c)\). The potentials coincide at the crest,
so the zero-energy identity is preserved. Separation gives
\[
 c'=-2\sqrt{A(c)-i},\qquad
 v'=\sqrt{j^2/v^2-2r}.
\tag{P.30}
\]
The respective times to zero momentum are
\[
 \tau_u(c)=\frac12\int_{C_+(i(c))}^{c}
               \frac{dC}{\sqrt{A(C)-i(c)}},\qquad
 \tau_v(c)=\frac{\sqrt{j^2-2r(c)v_c^2}}{2r(c)}.
\tag{P.31}
\]
At \(c\downarrow c_L\), the internal turning roots coalesce at
\(c_m\), while (P.29) keeps the starting point a fixed positive
distance away. Thus \(\tau_u\to\infty\) logarithmically and
\(\tau_v\) stays finite. At \(c\uparrow c_R\),
\(\tau_v\to\infty\), whereas \(i\to E>e_m\) leaves a simple
internal turning root and \(\tau_u\) finite. By continuity there is
\[
 c_*\in(c_L,c_R),\qquad \tau_u(c_*)=\tau_v(c_*).
\tag{P.32}
\]
This is an actual matched characteristic. Its \(P_4\) end reaches
\[
 c=C_+(i_*),\qquad v=\frac{j}{\sqrt{2r_*}},\qquad
 \eta_u=\eta_v=0,
 \quad r_*>0,\quad e_m<i_*=E-r_*<E.
\tag{P.33}
\]
The internal and relative turning conditions are simultaneous.

## Correct sheet, transversality, and minimum within the one-switch class

The incoming triangle segment reaches this crest for the first time.
To prove this, put \(D=v-\kappa u\). By (P.14), any earlier point
with \(D\ge0\) would have
\(u\le v/\kappa\le v_c/\kappa=u_c<\rho\). In that region,
\[
 D''\ge\kappa\left[-\sqrt2+
  \frac{j^2}{u^3}(1-\kappa^{-4})\right]
 \ge\frac{37\kappa}{64\sqrt2}>0.
\tag{P.34}
\]
A first crossing with nonnegative velocity would then be unable to
return to \(D=0\). Thus the endpoint is the first crossing, and
\(D<0\) on the incoming segment. Its velocity obeys
\[
 D'(0)=\eta_v-\kappa\eta_u>0.
\tag{P.35}
\]
After switching, \(u\) decreases and \(v\) increases until their
common turn, so \(D\) increases strictly. The entire outgoing
imaginary segment lies on the \(P_4\)-lower side. These are actual
transversality and sheet statements for this characteristic.

For comparison, transversality also follows for any \(C^1\) minimizing
crossing of the lower envelope: on the crest,
\[
 \nabla(U_T-U_4)=\sqrt2\kappa\,\nabla D,
 \qquad D_T''-D_4''=\sqrt2\kappa|\nabla D|^2>0.
\tag{P.36}
\]
A tangent crossing from \(D<0\) to \(D>0\) would require
\(D_T''\le0\) and \(D_4''\ge0\), contradicting this jump.
This is not a genericity assumption.

The \(P_4\) connector is itself the unique minimizing characteristic
from its crest endpoint to the sea. A complete proof and its exact
Dirichlet-to-Neumann action are in
[the forbidden shore match](forbidden-shore-match.md), (F.7)--(F.16).
The essential variational fact is that
\((U_4-E)_+\) is convex: extend the sea-to-endpoint zero-energy
characteristic constantly before its departure from the sea, and use
the convex action inequality. In the present metric coordinates define
\(S_P^{uv}(u,v)=S_P^{cR}(\sqrt2u,v)\), where \(S_P^{cR}\) is the
action in that note. Write \(S_P=S_P^{uv}\) below, and extend it by
zero on the sea. It is convex in \((u,v)\).

It follows that
\[
 F(c)=S_T(c/\sqrt2,2c/\sqrt3)
      +S_P(c/\sqrt2,2c/\sqrt3)
\tag{P.37}
\]
is strictly convex and tends to infinity at both ends of \((0,\infty)\).
At the synchronized point (P.32), the two actual endpoint momenta are
opposites as gradients of the two actions. Thus \(F'(c_*)=0\).
Consequently \(c_*\) is unique and is the global minimum of (P.37).
In fact the full vector identity holds:
\[
 \nabla S_T(q_*)+\nabla S_P(q_*)=0.
\tag{P.37a}
\]
Therefore \(q_*\) is the unique global minimum of the strictly convex
function \(\mathcal F(u,v)=S_T(u,v)+S_P(u,v)\) on the entire positive
quadrant, not only of its restriction to the crest.

This pays the full shape, one-switch minimum. Let \(X\) be any full
shape crest endpoint and \(\pi X\) its isospectral contraction.
Applying (P.3)--(P.6) separately to each action gives
\[
 S_T^{\rm full}(X)+S_P^{\rm full}(X)
 \ge\mathcal F(\pi X)\ge\mathcal F(q_*).
\tag{P.37b}
\]
The contraction sends every possible sea endpoint into the sea, so it
is valid for the second action as well. Our actual path attains both
bounds. It thus minimizes the complete action among full shape paths
having one \(T\to P_4\) switch on the selected crest. This conclusion
does not require \(\pi X\) to remain on the crest.

No assertion is made that a path allowed arbitrarily many switches of
the lower envelope has the same global minimum. Proving that would
require a no-recross result for its minimizer. The present construction
already supplies a stationary broken characteristic with matched
momentum, a transverse first crossing, no triangle caustic, and a
nondegenerate scale minimum; it does not use an arbitrary finite-action
configuration path as a replacement for any of these properties.

## Transverse nondegeneracy of this connector

The full crest is two-dimensional. Its remaining tangent direction at
the isosceles point is the spectral angle \(\theta\), while its scale
direction is already controlled by \(F''(c_*)>0\). Let
\[
 a_\theta(u,v)=\frac{(u^2-v^2)^2}{u^2+v^2}.
\tag{P.37c}
\]
Along either nonisotropic piece this coefficient is positive. The
triangle angular potential Hessian is positive by (P.4)--(P.5). For
the outgoing sheet it is explicitly
\[
 (U_4)_{\theta\theta}(u,v,0)
       =4\sqrt2\,\frac{v^2-u^2}{u}>0.
\tag{P.37d}
\]
The transverse second variation of the sum of the two actions is
therefore the minimum, for prescribed crest-angle variation, of
\[
 \int_{-\infty}^{s_*}
   [a_\theta\vartheta'^2+(U_T)_{\theta\theta}\vartheta^2]ds
 +\int_{s_*}^{s_t}
   [a_\theta\vartheta'^2+(U_4)_{\theta\theta}\vartheta^2]ds.
\tag{P.37e}
\]
At the crest the angle and its conjugate momentum are matched. At the
shore the angle is free and the natural condition is
\(a_\theta\vartheta'=0\). The well boundary term vanishes as
explained after (P.12). The form (P.37e) is strictly positive for a
nonzero crest-angle variation; a trace estimate on any fixed compact
interval adjacent to the crest gives a positive quadratic lower bound.
It also excludes a transverse Jacobi field with zero endpoint at the
crest and the natural shore condition, so the outgoing action has no
transverse focal degeneracy there.

No interface or constraint-curvature term was discarded. The first
crest is even in \(\theta\), so a pure angular variation is tangent
to first order. Its second-order displacement needed to stay on the
crest contributes the gradient of the total action times that
displacement, and this vanishes by (P.37a). The same endpoint term
at the sea vanishes because its physical and Euclidean momenta are
zero. The exact matched momenta also cancel the interface term from
the two action pieces. Reflection \(\theta\mapsto-\theta\) makes
the scale-angle Hessian entry zero. Thus the restriction of the full
action sum to the two-dimensional crest has a positive definite
Hessian at the constructed crossing.

The shoreline is a simple turn of the actual trajectory:
\[
 q(s)=q_t+\frac12\nabla U_4(q_t)(s-s_t)^2
                +O((s-s_t)^4),\qquad
 \nabla U_4(q_t)\ne0,
\tag{P.37f}
\]
since \(\partial_vU_4=-j^2/v^3\ne0\). In the radial coordinates,
the positive Hessian of \(U_4(u,v)\) controls its Jacobi endpoint map.
For a possible focal field, its initial value is tangent to the sea,
while the initial derivative introduced by varying the departure time
is parallel to \(\nabla U_4\). Their boundary pairing is zero. A zero
terminal value would therefore make the strictly positive radial
Jacobi form vanish, which is impossible for a nonzero field.
Equation (P.37e) pays the additional transverse direction.
These statements establish local nonfocality of this connector. They
do not assert a global caustic theorem for every branch of the
multisheet forbidden fan or eliminate interference with other paths.

## The same shore has a real outgoing continuation

At the common turn (P.33), the Euclidean solution is analytic and even
in the time measured from the turn. Substituting that time by \(it\)
therefore gives a real Hamilton trajectory. Its initial physical
momentum is zero. The internal radius begins at its outer turning
point and remains between \(C_-(i_*)\) and \(C_+(i_*)\); the spectator
radius starts at \(j/\sqrt{2r_*}\) and obeys
\[
 \dot v>0\quad(t>0),\qquad
 \ddot v=\frac{j^2}{v^3}>0,\qquad
 v(t)\longrightarrow\infty.
\tag{P.38}
\]
This is the real continuation of the synchronized forbidden trajectory,
with the same separated energies. It is not a separately selected
outgoing ray.

At the shore put \(C=C_+(i_*)\). Its ratio satisfies
\[
 r_*C^2=\frac92C^2-4C^3-\frac34\le\frac3{32},
 \qquad
 \eta_{\rm shore}^2=\frac14+
       \frac{3j^2}{4r_*C^2}\ge\frac{25}{4}.
\tag{P.39}
\]
The polynomial attains its upper bound at \(C=3/4\).
Thus \(\eta_{\rm shore}\ge5/2\), and this ratio can only increase
in the bound needed for the forward ray: \(v(t)\ge v_{\rm shore}\)
and \(c(t)\le C\).

The complete neutral fast \(P_4\) branch is isolated along that real
ray. Pure selected-root neighbors have gap \(2c\), while every
long-root pair costs at least \(2a=\sqrt{c^2+6v^2}\). In particular
\[
 2c\ge\frac{2j}{\sqrt E}=\sqrt{\frac23}>c_m,
 \qquad
 2a-4c\ge
 \sqrt{C^2+6v_{\rm shore}^2}-4C\ge C>c_m.
\tag{P.40}
\]
The second bound uses that its left expression decreases with \(c\)
and increases with \(v\). Odd circulation levels lie still higher.
Hence the full neutral fast complement has gap at least \(c_m\).
The bound does not assume that the oscillating internal radius remains
above \(c_m\). It is a fast-symbol gap, not a full spectral gap, and
does not make the regular three-center Born--Oppenheimer remainder
uniform as \(v\to\infty\). The same field must eventually be moved
to the hierarchical binary chart with its complete child spectrum.

Before this shore, an additional crossing cannot be avoided. The
imaginary segment has strictly increasing \(\eta\) from \(3/2\)
to at least \(5/2\), and therefore crosses \(\eta=2\) exactly once.
There
\[
 a=b=2c,\qquad 4c=2a=2b,
 \qquad \mathcal P=P_{004}\oplus P_{200}\oplus P_{020}.
\tag{P.41}
\]
This is the complete neutral eigenspace at that energy: in the
all-even occupation class the equation
\(2N_a+2N_b+N_c=4\) has precisely these three neutral solutions;
the all-odd class starts at \(a+b+c=5c\). All polarizations and
Cartan factors belong in the cluster. The scalar branch remains a
well-defined characteristic, but its amplitude cannot be propagated
through this point using an isolated \(P_4\) projector.

## What this pays for the spectral route

The geometry now supplies a genuine mixed unstable branch and its
actual complex momentum, a transverse first crest crossing, a unique
one-switch action minimum, a synchronized shore, and a real outgoing
continuation. The analytic transport on the same two-variable Agmon
germ is addressed in [forbidden transport](forbidden-transport.md).
The local quantum calculation in
[the quantum dark kernel](quantum-dark-kernel.md) remains the input
that the same finite-normal-layer well candidate has a forced nonzero
residual-vector component; it is not replaced by a freely chosen
source on the new curve.

Still required are the coherent propagation of that same component to
the first crest, the complete crossing matrices there and at (P.41),
and the exact binary outgoing observation retaining every open excited
dimer and its degeneracy. In particular, neither the existence of this
characteristic nor its occupied-symbol internal energy proves that an
actual matched core state radiates. The global positive-point-spectrum
question is not decided by this note.
