# Uniform corner action

Date: 2026-11-28. This note proves the uniform anisotropy derivatives
left open in [corner matching](corner-matching.md). It concerns the
same actual triangle gradient graph. The input is the proved
uniform action/gradient expansion and logarithm-subtracted Hessian
bound in [corner action](corner-action.md). Interior analyticity is
used only on a fixed positive section, not as a uniform estimate at
the corner.

## Result and existing input

Fix a finite ratio bound \(K>1\), with the first crest included
when \(K\ge\sqrt{8/3}\). Put
\[
 r=(u^2+v^2)^{1/2},\qquad
 D=v^2-u^2,\qquad 0<u\le v\le Ku.
\tag{U.1}
\]
Use \(j=\sqrt3/2\), \(E=9/2\), and
\[
 \begin{split}
 S_0&=-j\log(uv),\\
 S_2&=\frac{E}{4j}(u^2+v^2),\\
 S_3&=-\frac{\sqrt2}{3j}u^3
       -\frac{\sqrt2}{12j}(u^2+3v^2)^{3/2},\\
 Z&=S_T-S_0-S_2-S_3-C_* .
 \end{split}
\tag{U.2}
\]
Here \(C_*\) is the actual corner constant. The preceding proof
already establishes
\[
 |Z|\le Cr^4,\qquad |\nabla_q Z|\le Cr^3,\qquad
 \|\nabla_q^2(S_T-S_0)\|\le C .
\tag{U.3}
\]
All constants below are uniform on a sufficiently small fixed cone
(U.1), and can depend on \(K\) and the actual regular outer graph.

The new estimate is
\[
 \boxed{|\partial_q^\alpha Z|
             \le C_\alpha r^{4-|\alpha|},
                     \qquad |\alpha|\le3.}
\tag{U.4}
\]
In particular, with derivatives in \(D\) taken at fixed \(u\),
\[
 \boxed{\left|\partial_D^m\nabla_q Z\right|
          \le C_m u^{3-2m},\qquad m=0,1,2.}
\tag{U.5}
\]
If \(\kappa_u^{(4)}=Z_u/u\) and
\(\kappa_v^{(4)}=Z_v/v\), the proof gives the slightly stronger
second-derivative bounds
\[
 \begin{array}{c|ccc}
 m&0&1&2\\ \hline
 |\partial_D^m\kappa_i^{(4)}|
       &Cu^2&C&Cu^{-1}
 \end{array}
 \qquad (i=u,v).
\tag{U.6}
\]
Thus the requested degree-four conormal bound
\(Cu^{2-2m}\) also holds. The remaining proof derives these
estimates from the actual characteristic equations.

## A nonsingular Hamilton--Jacobi root

Use squared-radius coordinates
\[
 t=\frac{u^2+v^2}{2},\qquad D=v^2-u^2,\qquad
 R=S_T+j\log(uv)-C_* .
\tag{U.7}
\]
On the cone, \(D/t\) lies in a fixed compact subinterval of
\([0,2)\). In these coordinates
\[
 {\cal W}(t,D)
   =\sqrt2\left(\sqrt{t-D/2}+\sqrt{4t+D}\right).
\]
The actual eikonal equation is exactly
\[
 -2jR_t+tR_t^2+2D R_tR_D+4tR_D^2={\cal W}-E.
\tag{U.8}
\]
The already selected contracting branch has
\(R_t=E/(2j)+O(\sqrt t)\), \(R_D=O(\sqrt t)\).
It is therefore the following root, whose denominator stays
bounded away from zero:
\[
 \begin{split}
 R_t&=F(t,D,R_D),\\
 F(t,D,P)&=
 \frac{E-{\cal W}+4tP^2}
 {j-DP+
   \sqrt{(j-DP)^2-t(E-{\cal W}+4tP^2)}} .
 \end{split}
\tag{U.9}
\]
No analytic continuation of the unknown graph is needed to
choose this root.

Set \(A=E/(2j)\), and write
\[
 R_{\rm app}=At+S_3,\qquad
 P_3=(S_3)_D=\frac{\sqrt2}{8j}
                \left(2\sqrt{t-D/2}-\sqrt{4t+D}\right).
\tag{U.10}
\]
The cubic identity is
\((S_3)_t=-{\cal W}/(2j)\). Consequently the *actual* remainder
satisfies
\[
 Z_t=G(t,D,p),\qquad p=Z_D,\qquad
 G(t,D,p)=F(t,D,P_3+p)
                  -\left(A-\frac{\cal W}{2j}\right).
\tag{U.11}
\]
The input (U.3) implies
\[
 |p|\le Ct,\qquad |Z_t|\le Ct.
\tag{U.12}
\]

## Explicit coefficient bounds

Every partial derivative in this section is a derivative of the
explicit function \(G\), with its other arguments held fixed.
For \(|p|\le C_0t\), its bounds are
\[
 \begin{aligned}
 |G_t|&\le C,& |G_D|&\le C\sqrt t,& |G_p|&\le Ct,\\
 |G_{tt}|+|G_{tD}|+|G_{DD}|&\le Ct^{-1/2},&
 |G_{tp}|+|G_{Dp}|&\le C,& |G_{pp}|&\le Ct,\\
 |G_{DDD}|&\le Ct^{-3/2},&
 |G_{DDp}|&\le Ct^{-1/2},&
 |G_{Dpp}|+|G_{ppp}|&\le C .
 \end{aligned}
\tag{U.13}
\]
Here the integrable bound for \(G_{DD}\), rather than a generic
\(O(t^{-1})\) bound, is decisive.

These assertions can be checked without a series for the actual
action. For an explicit verification, the root (U.9) gives
\[
 \begin{split}
 G(t,D,0)&=\mathfrak a\,t+
                  O_{\rm con}(t^{3/2}),
       &\mathfrak a&=\frac{E^2}{8j^3},\\
 G_p(t,D,0)&=\frac A j D+
                  O_{\rm con}(t^{3/2}),\\
 G_{pp}(t,D,0)&=\frac{4t}{j}+O_{\rm con}(t^2).
 \end{split}
\tag{U.14}
\]
In this display, \(O_{\rm con}(t^\gamma)\) means that each
\((t,D)\) derivative used in (U.13) costs one power of \(t\).
It is a bound on explicit algebraic coefficient functions:
putting \(t=x^2,\ D=x^2z\) makes their normalized remainders
analytic in \(x\) and \(z\) on a fixed compact ratio set.
The square-root denominator in (U.9) is uniformly nonzero.

For example, let \(B=j-tF-DP\), so \(B\ge j/2\) after
reducing the corner. Implicit differentiation gives
\[
 F_P=\frac{DF+4tP}{B},\qquad
 F_{PP}=\frac{4t+2DF_P+tF_P^2}{B},\qquad
 F_{PPP}=\frac{3(D+tF_P)F_{PP}}{B}.
\tag{U.15}
\]
Together with \(P_3=O(\sqrt t)\) and its explicit derivatives,
these identities give the \(p\)-derivative bounds and their
mixed versions in (U.13).
The first line of (U.14) follows by substituting
\(A-{\cal W}/(2j)\) into the quadratic equation for \(F\):
its residual is \(tA^2+O_{\rm con}(t^{3/2})\), and the
coefficient of the correction is \(2j+O(t)\).
In particular its leading term \(\mathfrak a t\) is independent
of \(D\). Twice differentiating this leading term in \(D\)
gives zero. The next term gives precisely \(O(t^{-1/2})\).
Taylor expansion in \(|p|\le C_0t\), using (U.15), completes
the displayed bounds.

## These are the actual characteristics

The characteristic equation of (U.11) in \(t\)-time is
\[
 \frac{dD}{dt}=-G_p.
\tag{U.16}
\]
It agrees exactly with the original gradient trajectory. Indeed
\[
 \begin{split}
 t_s&=-2j+2tR_t+2D R_D=-2B,\\
 D_s&=2D R_t+8tR_D ,
 \end{split}
\]
so \(D_s/t_s=-F_P=-G_p\).
In the small corner \(t_s<0\). The inward trajectory from a
fixed section \(t=t_0\) to an endpoint in (U.1) stays in the
same fixed ratio cone, by the actual ratio monotonicity proved
in the corner action. Thus every coefficient estimate above is
valid throughout the following integration. The argument is
not performed on an auxiliary family of characteristics.

## Bounded second derivative

Let
\[
 Q=Z_{DD}.
\]
Differentiate (U.11) twice and follow (U.16). The exact scalar
Riccati equation is
\[
 \frac{dQ}{dt}
      =G_{DD}+2G_{Dp}Q+G_{pp}Q^2 .
\tag{U.17}
\]
At a fixed positive section its initial value is that of the
actual analytic graph. The previous logarithm-subtracted
Hessian bound gives, more specifically,
\[
 |Q(t_0,D)|\le C_1/t_0 .
\tag{U.18}
\]
To see this, at fixed \(t\)
\[
 \partial_D=-\frac1{4u}\partial_u+\frac1{4v}\partial_v .
\]
Applying it twice to \(Z\) uses the old bounded spatial Hessian
of \(Z\), with coefficient \(O(t_0^{-1})\), and the already
proved \(O(r^3)\) gradient, with coefficient \(O(r^{-3})\).
The old Hessian bound therefore suffices for (U.18); the new
claim is not being used in its own initial condition.

Integrating (U.17) toward decreasing \(t\) and using (U.13),
\[
 |Q(t)|\le |Q(t_0)|+
 C\sqrt{t_0}+C\int_t^{t_0}|Q(\tau)|\,d\tau
                  +C\int_t^{t_0}\tau |Q(\tau)|^2\,d\tau .
\tag{U.19}
\]
Choose a fixed \(t_0\) sufficiently small, and
\(M=2(C_1/t_0+C\sqrt{t_0}+1)\).
Under a first-contact bootstrap \(|Q|\le M\), the last two
terms divided by \(M\) are bounded by
\(Ct_0+Ct_0^2M\). This tends to zero with \(t_0\), because
\(M=O(t_0^{-1})\). Choosing it below \(1/4\) excludes a first
contact with \(M\). Consequently
\[
 \boxed{|Z_{DD}|\le C}
\tag{U.20}
\]
uniformly down the actual cone. The constant can depend on the
one fixed section; it does not depend on the endpoint scale.
This argument uses the integrability of \(G_{DD}\) and the
small coefficient \(G_{pp}=O(t)\), not a presumed uniform
analytic radius.

## Third derivative and mixed derivatives

Let \(T=Z_{DDD}\). Differentiating (U.17), including the
derivative of its characteristic velocity, gives
\[
 \begin{split}
 \frac{dT}{dt}
   ={}&G_{DDD}+3G_{DDp}Q+3G_{Dpp}Q^2+G_{ppp}Q^3\\
      &+3(G_{Dp}+G_{pp}Q)T .
 \end{split}
\tag{U.21}
\]
The coefficient of \(T\) is uniformly bounded, while the
inhomogeneous term is \(O(t^{-3/2})\), by (U.13) and (U.20).
The initial third derivative is bounded on the fixed regular
section by actual analyticity there. Ordinary linear Gronwall
therefore proves
\[
 |Z_{DDD}|\le Ct^{-1/2}.
\tag{U.22}
\]

The mixed derivatives follow directly from the same equation
\(Z_t=G(t,D,Z_D)\). For instance
\[
 Z_{tD}=G_D+G_pQ=O(\sqrt t),\qquad
 Z_{tt}=G_t+G_pZ_{tD}=O(1).
\tag{U.23}
\]
One more derivative, using (U.13), (U.20), and (U.22), yields
\[
 |Z_{ttt}|+|Z_{ttD}|+|Z_{tDD}|+|Z_{DDD}|
       \le Ct^{-1/2}.
\tag{U.24}
\]
For example
\(Z_{tDD}=G_{DD}+2G_{Dp}Q+G_{pp}Q^2+G_pT\).
The other two mixed identities use only \(G_{tt},G_{tD},G_{tp}\)
and the derivatives already bounded in (U.23)--(U.24).
There is no appeal to uniform complex analyticity of \(S_T\).

The map \((u,v)\mapsto(t,D)\) is quadratic. Its first
derivatives are \(O(r)\), its second derivatives are constant,
and its higher derivatives vanish. Combining (U.12),
(U.20), and (U.23)--(U.24) proves
\[
 |\nabla_q^2Z|\le Cr^2,\qquad
 |\nabla_q^3Z|\le Cr .
\tag{U.25}
\]
Together with (U.3), this is (U.4).

At fixed \(u\), the anisotropy derivative is
\(\mathscr D=\partial_D+\tfrac12\partial_t\), while
\[
 Z_u=u(Z_t-2Z_D),\qquad
 Z_v=v(Z_t+2Z_D).
\tag{U.26}
\]
Equations (U.20), (U.23), and (U.24), including the derivatives
of \(v=(u^2+D)^{1/2}\), give (U.5).
Dividing first as in (U.26) removes this square-root factor
and gives (U.6).

## A finite quartic connection coefficient

The proof also makes the next free action coefficient precise.
On the actual breathing line \(D=0\), both \(R_D\) and
\((S_3)_D\) vanish, hence \(Z_D=0\).
Equation (U.17) then has an integrable right-hand side at
\(t=0\), so there is a finite, actual constant
\[
 b_*=\lim_{t\downarrow0}Z_{DD}(t,0),\qquad
 Z_{DD}(t,0)=b_*+O(\sqrt t).
\tag{U.27}
\]
The value is determined by the prescribed outer action; it is
not set to zero or selected as free matching data.
Using (U.22) across \(0\le D\le C_Kt\) gives
\(Z_{DD}(t,D)=b_*+O(\sqrt t)\). Equations (U.11) and (U.14)
on the breathing line give
\(Z(t,0)=\mathfrak a t^2/2+O(t^{5/2})\).
Integrating twice in \(D\) therefore yields
\[
 \boxed{
 Z(t,D)=\frac{E^2}{16j^3}t^2+\frac{b_*}{2}D^2
                       +O(t^{5/2}).}
\tag{U.28}
\]
The same estimates prove that, after subtracting the two
displayed quartic terms, the spatial derivatives through order
three are \(O(r^{5-|\alpha|})\). More explicitly, uniformly on
the cone,
\[
 \begin{gathered}
 Z_{DD}-b_*=O(\sqrt t),\qquad
 Z_t-\mathfrak a t=O(t^{3/2}),\qquad
 Z_D-b_*D=O(t^{3/2}),\\
 Z_{tD}=O(\sqrt t),\qquad
 Z_{tt}-\mathfrak a=O(\sqrt t).
 \end{gathered}
\tag{U.29}
\]
The first line follows from (U.22), (U.27), and (U.11);
the last line follows from the explicit leading terms in
(U.14) and (U.23). The third derivatives in squared-radius
coordinates remain \(O(t^{-1/2})\). Applying the quadratic
coordinate map now gives the stated improved spatial orders.
This refinement follows from (U.20)--(U.24), rather than from
assuming a formal action series. In particular a hidden
nonuniform \(D^{3/2}\) or quartic logarithm is not being used
to supply the transport remainder.

## Uniform second variation of the actual trajectory

The new derivative bounds also sharpen the parameter
normalization in [corner matching](corner-matching.md).
Use \(u\) as the actual inward trajectory parameter, and write
\[
 \kappa_i=\frac{\eta_i+j/q_i}{q_i},\qquad
 \Delta\kappa=\kappa_v-\kappa_u .
\]
The exact equation for \(D\) is
\[
 \frac{dD}{du}={\cal F}(u,D),\qquad
 {\cal F}
 =-\frac{2u\,[D\kappa_u+(u^2+D)\Delta\kappa]}
                  {j-u^2\kappa_u}.
\tag{U.30}
\]
Its denominator is bounded away from zero in the fixed corner.
The known cubic term and the new remainder bounds give
\[
 \Delta\kappa_3=-\frac{3D}{\sqrt2j(d+2u)},\qquad
 \Delta\kappa_4=4Z_D=O(D),
 \quad d=\sqrt{4u^2+3D}.
\]
Here \(Z_D\) in the middle expression is at fixed \(t\);
it vanishes on the breathing line and has uniformly bounded
derivative \(Z_{DD}\). The derivatives of (U.30), now all
taken at fixed \(u\), satisfy
\[
 \boxed{|{\cal F}_D|\le Cu,\qquad
                  |{\cal F}_{DD}|\le C.}
\tag{U.31}
\]
For clarity, the numerator \(N=D\kappa_u+(u^2+D)\Delta\kappa\)
has \(N=O(D)\), \(N_D=O(1)\), and \(N_{DD}=O(u^{-1})\).
The denominator has first and second \(D\)-derivatives
\(O(u)\) and \(O(u^{-1})\). These estimates follow directly
from the explicit cubic terms and (U.6), and prove (U.31).

At a fixed section \(u=\rho\), choose the same exact linear
parameter normalization
\(D(\rho;\delta)=\delta D_1(\rho)\) as in (M.4).
For \(J_1=\partial_\delta D\) and
\(J_2=\partial_\delta^2D\), the actual variational equations are
\[
 \begin{split}
 J_1'&={\cal F}_D J_1,\\
 J_2'&={\cal F}_D J_2+{\cal F}_{DD}J_1^2,\qquad
 J_2(\rho)=0 .
 \end{split}
\tag{U.32}
\]
Their coefficients have the uniform integrable bounds
(U.31). Hence \(J_1,J_2\) are uniformly bounded down the
fixed-ratio family. Also \(J_1>0\); intermediate parameters
between zero and the selected positive \(\delta\) remain
inside the same cone. Taylor's formula therefore gives the
uniform, actual estimate
\[
 \boxed{D(u;\delta)=\delta D_1(u)+O(\delta^2).}
\tag{U.33}
\]
The actual Jacobi expansion in the breathing connection has
\(D_1(u)=1+O(u^2)\). At the first crest this strengthens
(M.7) to
\[
 \boxed{\delta=\frac56c^2+O(c^4).}
\tag{U.34}
\]
The \(O(\delta^2)\) bound in (U.33) holds with a fixed
constant as the endpoint tends to the corner. It is not
obtained by evaluating a fixed-section Taylor constant at
a moving section.

## Scope for the transport calculation

The estimates here pay actual first and second anisotropy
derivatives of the cubic-subtracted velocity, uniformly when
\(D/u^2\) is order one. They are suitable for differentiating
explicit finite-dimensional transport coefficients or a
specified null background: a factor of \(D\)-differentiation
costs at most two powers of \(u\) in (U.5), with the stronger
rate bound (U.6).

They do not alone establish the renormalized transport
expansion. That calculation must still use the same actual
field, retain its homogeneous connection coefficients, and
combine the Cartan, shape, and angular terms before estimating
the residual source. No first-crest injection, outgoing
amplitude, or exponentially accurate full BFSS matching theorem
is asserted by this action estimate.
