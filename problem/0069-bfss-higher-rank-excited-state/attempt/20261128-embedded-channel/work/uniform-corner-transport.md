# Uniform corner transport

Date: 2026-11-28. This note treats the same actual seven-component
transport and the same normalized well field as
[endpoint transport](endpoint-transport.md). It constructs an exact
charge-compatible background with zero residual observation, then
compares the remaining field with a composite which keeps its
**complete actual first variation**. In particular the upper-limit
connection terms are retained when the actual coefficient \(C_0\)
vanishes.

The action estimates used below are proved in
[uniform corner action](uniform-corner-action.md). The four actual
connection coefficients and their first-variation interpretation are
those of [breathing response](breathing-response.md),
[breathing connection](breathing-connection.md), and
[the connection audit](uniform-connection-audit.md).
All matrices act on the complete three-fast/four-Cartan coefficient
space; neither Cartan half mode is discarded.

## Actual equation and parameter

Fix a finite ratio cone \(0<u\le v\le K_{\rm rat}u\), containing
the first crest. Write
\[
 d=(u^2+3v^2)^{1/2},\quad D=v^2-u^2,\quad
 j=\sqrt3/2,\quad \mu=\sqrt3/2,
 \quad P=j/u-\eta_u,\quad Q=j/v-\eta_v.
\tag{T.1}
\]
Here \((\eta_u,\eta_v)=\nabla S_T\) is the actual contracting
gradient graph, not an independent momentum. Its equations are
\[
 u'=\eta_u,\quad v'=\eta_v,\qquad
 \eta_u'={\cal W}_u-j^2/u^3,\quad
 \eta_v'={\cal W}_v-j^2/v^3,\quad
 {\cal W}=\sqrt2(u+d).
\tag{T.2}
\]
The complete dual field obeys
\[
 U'=(\mu-H(u,v))U.
\tag{T.3}
\]
The matrix \(H\), including all Yukawa and Cartan entries, is
(G.6)--(G.7) of
[the forbidden transport](forbidden-transport.md).

At a fixed small regular section \(u=\rho\), use the actual analytic
anisotropy parameter
\(\delta=D(\rho)/D_1(\rho)\), where \(D_1\) is the normalized
breathing Jacobi variation. The strengthened characteristic estimate
is
\[
 D(u;\delta)=\delta D_1(u)+O(\delta^2),\qquad
 |\partial_\delta D|+|\partial_\delta^2D|\le C,
 \qquad D_1(0)=1.
\tag{T.4}
\]
All constants are uniform down the fixed cone. On the first crest,
\[
 u_c=c/\sqrt2,\quad v_c=2c/\sqrt3,\qquad
 \delta=\frac56c^2+O(c^4).
\tag{T.5}
\]
These are actual parameter estimates from the action, and do not
freeze the radial scale.

## An exact null background

Put
\[
 \kappa_u=\eta_u/u+j/u^2,\quad
 \kappa_v=\eta_v/v+j/v^2,\quad
 \Delta\kappa=\kappa_v-\kappa_u,
 \quad X=uP,\quad Y=vQ,\quad \Sigma=X+Y.
\]
The denominator
\(\Sigma=2j-u\eta_u-v\eta_v\) is positive on the inward corner
and tends to \(4j\). Define the algebraic scalar
\[
 \tau=
 \frac{\sqrt2(d+u)+(Y/2)\Delta\kappa}{\Sigma},
 \qquad
 a=\frac{\sqrt{u/v}}{2^{1/4}\sqrt3}\tau,\quad
 b=\frac{\sqrt{v/u}}{2^{1/4}\sqrt3}
                         \left(\tau-\frac{\Delta\kappa}{2}\right).
\tag{T.6}
\]
Use the exact null angular fast vector
\[
 e_F=\left(\frac1{\sqrt{3v}},
                    \sqrt{\frac d{3uv}}\,n_-\right)^t,\qquad
 n_-=\left(-\sin\frac\theta2,\cos\frac\theta2\right)^t,
 \quad \cos\theta=u/d.
\tag{T.7}
\]
Thus \(r^te_F=0\) at every shape. The full background is
\[
 {\cal B}=\chi\bigl(e_F,a,a,b,-b\bigr)^t,\qquad
 \frac{\chi'}{\chi}
       =\mu+\frac{\kappa_v}{2}-\tau.
\tag{T.8}
\]
The scalar \(\chi\) is specified below from the same actual field.

For clarity, the two actual charge columns, up to irrelevant fixed
nonzero column factors, are
\[
 \begin{split}
 q_1={}&
 \left(-\sqrt{2c},\,2\sqrt{a_{\rm root}}\sin\frac\theta2,\,0,\,
       -\eta_u/\sqrt2,\,j/(\sqrt2u),\,0,\,
                         (\eta_v-j/v)/\sqrt2\right)^t,\\
 q_2={}&
 \left(0,\,0,\,2\sqrt{a_{\rm root}}\cos\frac\theta2,\,
       -j/(\sqrt2u),\,\eta_u/\sqrt2,\,
                         (\eta_v-j/v)/\sqrt2,\,0\right)^t,
 \end{split}
\tag{T.9}
\]
where \(c=\sqrt2u,\ a_{\rm root}=d/\sqrt2\).
Their restriction to the regular Cartan plane
\((A,A,B,-B)\) has rank one, not two. For the fast vector (T.7),
both charge equations reduce to
\[
 Pa+Qb
     =2\sqrt{2a_{\rm root}}\cos^2(\theta/2)
                                      \sqrt{\frac d{3uv}}.
\tag{T.10}
\]
Equation (T.6) satisfies this identity and also the independent
fast-null relation
\[
 b=\frac vu a-
       \frac{v}{2d}\Delta\kappa
                         \sqrt{\frac d{3uv}}\sqrt{a_{\rm root}}.
\tag{T.11}
\]
Their determinant is proportional to
\(P+(v/u)Q=\Sigma/u>0\).

The short-root fast equation holds exactly by the scalar equation
in (T.8). The other two fast equations hold exactly by (T.11):
on the regular Cartan plane the Yukawa sources satisfy
\[
 Y_T-Y_-=\tan\theta\,Y_+.
\]
Consequently the one condition
\(Y_+=(\Delta\kappa\sin\theta\cos\theta/2)
                 \chi\sqrt{d/(3uv)}\)
simultaneously pays both remaining fast equations. Thus
\[
 r^t{\cal B}=0,\qquad q_1^t{\cal B}=q_2^t{\cal B}=0,\qquad
 {\cal R}:={\cal B}'-(\mu-H){\cal B},\qquad
 {\cal R}_F=0
\tag{T.12}
\]
are exact identities on the actual graph.

## Complete residual and its uniform derivatives

The remaining residual has a particularly simple scalar form.
Let
\[
 g_0=\frac{\sqrt{u/v}}{2^{1/4}\sqrt3},\qquad
 {\mathfrak r}
   =\tau'+\frac{\kappa_u\tau}{2}-\tau^2
                      +\frac{d+u}{\sqrt2ud}.
\tag{T.13}
\]
Then
\[
 \boxed{{\cal R}_C
     =\chi g_0{\mathfrak r}
                    (1,1,-P/Q,P/Q)^t.}
\tag{T.14}
\]
Here \(\tau'\) is an explicit phase-space derivative: (T.2)
determines it from \(u,v,\eta_u,\eta_v\). No unproved higher
spatial derivative of the action is hidden in this notation.
Equivalently, one can use
\[
 \kappa_i'={\cal W}_i/q_i-\kappa_i^2,\qquad (q_1,q_2)=(u,v).
\tag{T.15}
\]
Direct substitution gives
\({\mathfrak r}=0\) when \(u=v,\eta_u=\eta_v\).
The two Cartan residual rows satisfy
\(P{\cal R}_{C,1}+Q{\cal R}_{C,3}=0\), as also required
by the full charge identity.

Here is a cancellation before any remainder is estimated. On the
actual cone, \(\kappa_i=E/(2j)+O(u)\), and
\[
 \tau=L_0+\frac{\Delta\kappa}{4}+O_{\rm con}(u^3),
 \qquad L_0=\frac{\sqrt2(d+u)}{4j}.
\tag{T.16}
\]
In the explicit phase-space algebra, all degree \(-1\) terms in
(T.13) cancel by
\[
 {\cal D}_0L_0+
   \frac14\left(\frac{{\cal W}_v}{v}
                    -\frac{{\cal W}_u}{u}\right)
       =-\frac{d+u}{\sqrt2ud},
 \qquad {\cal D}_0=-\frac ju\partial_u-\frac jv\partial_v.
\tag{T.17}
\]
The remaining terms are \(O(u)\). The actual action estimates
through three spatial derivatives give, at fixed \(u\),
\[
 |\partial_D^m{\mathfrak r}|\le C u^{1-2m},
                 \qquad m=0,1,2.
\tag{T.18}
\]
For example, the remainder in (T.16) has explicit phase-space
derivatives \(O(u^2)\) in both \(q\) and \(\kappa\);
(T.2),(T.15) cost at most \(u^{-1}\). Terms containing
\(\kappa_v^2-\kappa_u^2\), the common drift, and
\(\kappa_u\tau/2-\tau^2\) are retained. Each fixed-\(u\)
\(D\)-derivative of these explicit expressions costs at most two
powers, with the stronger actual bounds of the action applying to
the momentum remainder. Thus (T.18) follows without a uniform
complex analytic radius at the corner.

The scalar normalization is also uniform. In fixed-\(u\)
coordinates let \(F=D_u\) and \(h=\log|\chi|\). Then
\[
 h_u+Fh_D=L,\qquad
 L=\frac{\mu+\kappa_v/2-\tau}{\eta_u}.
\tag{T.19}
\]
The action bounds give
\[
 F_D=O(u),\quad F_{DD}=O(1),\qquad
 L=O(u),\quad L_D=O(1),\quad L_{DD}=O(u^{-2}).
\]
The first two actual variational equations for \(h\), from a fixed
analytic section, therefore imply
\[
 |\chi|+|\chi^{-1}|+|\chi_D|\le C,\qquad
 |\chi_{DD}|\le C/u.
\tag{T.20}
\]
Combining these facts with (T.14) gives
\[
 |\partial_D^m{\cal R}_C|\le C u^{1-2m},
                   \qquad m=0,1,2,
\tag{T.21}
\]
and \({\cal R}_C(u,0)=0\).
The weaker second-derivative bound \(Cu^{-4}\) would already
suffice below.

## Normalization and the exact four connections

At the regular section choose the scalar of the background by
the **same actual** field:
\[
 \chi_\rho(\delta)
       =\frac{e_f^tU_F(\rho;\delta)}
                         {e_f^te_F(\rho,D(\rho;\delta))}.
\tag{T.22}
\]
The denominator is nonzero near \(\delta=0\). This is an analytic
normalization, not a newly selected test source.
On the breathing line, the charge condition and (T.8) give
\({\cal B}=U_b\) exactly. Put
\[
 w=U-{\cal B},\qquad
 E_1(u)=\left.\partial_\delta w(u;\delta)\right|_{\delta=0}.
\tag{T.23}
\]
Then \(w(u;0)=0\).

The source derivative of (T.14) on that line is along
\((1,1,-1,1)=2k_4\), entirely in the old five-dimensional
block. Equation (T.22) removes the first-variation fast component
on the old two-dimensional block; charge orthogonality removes
its Cartan component. The block remains unforced, so it vanishes
throughout. The remaining charge direction in the five-block
vanishes as well. Thus \(E_1\) is the complete actual four-state
response, with no unrecorded charge or null component.

More explicitly, the background first variation supplies exactly
the two previously paid shifts \(a/(2\lambda)\) and
\(p=-S_2/b_1\), where \(\lambda=\sqrt2u\).
The connection audit proves
\[
 E_1=U_f S_5E_4W .
\tag{T.24}
\]
Here \(W\) is the same full four-state solution in
[breathing connection](breathing-connection.md).
Consequently \(C_0,C_1,d_1,d_4\) are unchanged.

Let \({\cal I}(u,D)\) have the four complete inner-mode columns
from [corner mode observation](corner-mode-observation.md), with
their actual multipliers:
\[
 {\cal I}_0=-K2^{1/4}U^{(0)},\quad
 {\cal I}_1=-K2^{3/4}U^{(1)},\quad
 {\cal I}_L=K U^{(L)},\quad
 {\cal I}_R=(K/\sqrt6)U^{(R)}.
\tag{T.25}
\]
The last column includes its full same-order Cartan/Yukawa fast
field. The left half-mode \(U^{(L)}\) has the Cartan profile
(M.12) and zero leading fast part. Write
\({\bf a}=(C_0,C_1,d_1,d_4)^t\).
The complete Fuchs expansion and the actual moving frame give
\[
 E_1(u)={\cal I}(u,0){\bf a}+R_1(u),\qquad
 |R_{1,F}|\le Cu^{3/2},\quad |R_{1,C}|\le Cu.
\tag{T.26}
\]
This is a vector remainder, not just the observed scalar.

## Composite which retains the upper-limit connection

In fixed-\(u\) coordinates set
\[
 M(u,D)=\frac{\mu I-H(u,\sqrt{u^2+D})}{\eta_u(u,D)},
 \qquad g(u,D)=\frac{{\cal R}(u,D)}{\eta_u(u,D)} .
\]
The actual difference obeys
\[
 w_u=M(u,D)w-g(u,D).
\tag{T.27}
\]
The derivative is along the same trajectory \(D(u;\delta)\).
The source has zero fast block, vanishes at \(D=0\), and obeys
\[
 |g_{C,D}|\le C,\qquad |g_{C,DD}|\le Cu^{-2}.
\tag{T.28}
\]
We may weaken these bounds to \(Cu^{-1}\) and \(Cu^{-3}\).

Use the composite
\[
 \boxed{
 w_{\rm app}(u;\delta)
       =\delta{\cal I}(u,D(u;\delta)){\bf a}
          +\delta\bigl[E_1(u)-{\cal I}(u,0){\bf a}\bigr].
 }
\tag{T.29}
\]
The background \({\cal B}(u,D)\) in \(U={\cal B}+w\) is
retained in its **complete** parameter-dependent form. Its nonlinear
norm need not be below the second observed order. It is removed
from the observation only by the exact identity
\(r(u,D)^t{\cal B}(u,D)=0\), not by truncating a Taylor series
for the background.

Its first derivative in \(\delta\), at zero, is **exactly**
\(E_1(u)\) for every positive \(u\). No approximation to \(C_0\)
has occurred. In particular its zero remains exact if \(C_0=0\).
All upper-limit contributions are still in \(E_1\).

For a direct residual calculation define
\[
 {\cal P}=M{\cal I}-(\partial_u+F\partial_D){\cal I},
 \qquad F=D_u.
\tag{T.30}
\]
The angular and dangerous-half-mode equations imply the bounds
\[
 \begin{array}{c|cc}
 &|\partial_D{\cal P}_F|&|\partial_D{\cal P}_C|\\ \hline
 {\cal I}_0&Cu^{-3/2}&Cu^{-2}\\
 {\cal I}_1&Cu^{-1/2}&Cu^{-1}\\
 {\cal I}_L&Cu^{-3/2}&Cu^{-1}\\
 {\cal I}_R&Cu^{-1/2}&Cu^{-2}
 \end{array}
\tag{T.31}
\]
These follow from the homogeneities of the displayed exact modes,
the full Yukawa block \(O(u^{-1/2})\), and
\(\kappa_i=O(1)\). In the last row the leading Cartan-to-fast
source is canceled by the fast part of \(U^{(R)}\), not dropped.
Each actual coefficient derivative is controlled by the action
bounds. Also
\[
 |\partial_DM_{FF}|+|\partial_DM_{CC}|\le Cu^{-3},\qquad
 |\partial_DM_{FC}|+|\partial_DM_{CF}|\le Cu^{-3/2}.
\tag{T.32}
\]

Writing a subscript zero for \(D=0\), the complete composite
residual is
\[
 \begin{split}
 {\cal E}
 &:=(w_{\rm app})_u-Mw_{\rm app}+g\\
 &=\delta(M_0-M)R_1
        +\delta({\cal P}_0-{\cal P}){\bf a}
        +g(u,D)-\delta D_1(u)g_D(u,0).
 \end{split}
\tag{T.33}
\]
This identity follows from
\(E_1'=M_0E_1-D_1g_D(u,0)\).
For the last term use the exact split
\[
 g(u,D)-Dg_D(u,0)
       +\bigl(D-\delta D_1(u)\bigr)g_D(u,0).
\]
Equations (T.4), (T.26), and (T.28)--(T.32) prove uniformly
\[
 |{\cal E}_F|\le C\delta^2u^{-3/2},\qquad
 |{\cal E}_C|\le C\delta^2u^{-3}.
\tag{T.34}
\]
Every linear upper-limit term has canceled by the exact equation
for \(E_1\); none has been thrown away as a small particular
solution.

## Complete weighted Green estimate

The full seven-component propagator estimate from
[corner matching](corner-matching.md), retaining feedback in both
directions, gives for an inhomogeneous \(u\)-equation
\[
 |e_F(u)|\le C_\rho u^{-1/2}|e(\rho)|
   +Cu^{-1/2}\int_u^\rho
       \left[t^{1/2}|f_F(t)|+t^2|f_C(t)|\right]dt .
\tag{T.35}
\]
For example the Cartan-to-fast block is bounded by
\(Ct(t-u)/\sqrt u\), obtained by one off-diagonal insertion
and the same small-section absorption as for the homogeneous
weighted inequalities. Further alternating insertions remain in
that bound; the four Cartan components have not been replaced by
independent sources.

At the fixed regular section, analyticity and (T.29) give
\(|w-w_{\rm app}|=O_\rho(\delta^2)\).
Apply (T.35) with the complete residual (T.34):
\[
 \boxed{
 |(w-w_{\rm app})_F(u)|
     \le C_\rho\delta^2u^{-1/2}
                          \bigl(1+|\log(u/\rho)|\bigr).
 }
\tag{T.36}
\]
At \(u=u_c\), this is \(O(c^{7/2}|\log c|)\).
The untransported remainder in (T.29) is
\(\delta R_{1,F}(u_c)=O(c^{7/2})\).
Since \(r^t{\cal B}=0\) exactly, the resulting actual observation
is
\[
 r^tU(u_c,v_c)
     =\delta\,r^t{\cal I}(u_c,D_c){\bf a}
                          +O(c^{7/2}|\log c|).
\tag{T.37}
\]
The \(d_1\) column has no leading fast component, and the entire
\(d_4\) column has exactly zero residual observation. Thus the two
fast connection coefficients, with their fixed relative
normalizations, supply the complete displayed orders.

## Consequence and scope

The independent forward estimate in
[forward corner transport](forward-corner-transport.md) identifies
the actual forward overlap with its angular profile up to
\(O(c^{3/2}|\log c|)\). Combining it with (T.5),(T.37) and the
exact products in [corner mode observation](corner-mode-observation.md)
gives
\[
 \boxed{\beta(c)=\frac5{16}C_0c^2+o(c^2).}
\tag{T.38}
\]
If the **actual** \(C_0\) is zero, all first-mode terms in the
composite are exactly absent, and the stronger conclusion is
\[
 \boxed{\beta(c)=\frac{35}{96}C_1c^3+o(c^3).}
\tag{T.39}
\]
The actual connection theorem proves that \(C_0,C_1\) cannot both
vanish, and that \(C_1>0\) in the latter case. Hence sufficiently
small positive points of the actual first-crest line have
\(\beta\ne0\), while \(\beta\to0\), so they also avoid
\(\beta=1/2,1\).

This is an actual leading-transport endpoint statement for the same
well-normalized field. The finite physical \(P_7\) kernel theorem
can consequently be applied at such crest points. It does not
identify this finite-dimensional transport with the complete
BFSS core-to-outgoing map, prove an exponentially accurate
intermediate matching theorem, or settle the full second crossing
and binary spectral amplitude. Those further obligations remain.

The exact charge, scalar normalization, Cartan residual, and
leading cancellation identities are checked without parameter
sampling in
[uniform_corner_transport_check.py](uniform_corner_transport_check.py).
