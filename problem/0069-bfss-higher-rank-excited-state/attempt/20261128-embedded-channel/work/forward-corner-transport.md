# Forward corner transport

Date: 2026-11-28. This note proves the leading forward external
observation for the same actual well-normalized triangle field.
It retains the nonzero breathing Cartan component and uses the
complete seven-component propagator. The result supplies the
forward factor of the paired crest invariant; the dual factor
requires its separate connection and remainder argument.

## Actual equation and result

Use the real basis of [endpoint transport](endpoint-transport.md),
with actual matrix \(H(u,v)\), well frequency
\(\mu=\sqrt3/2\), and old external vector \(w\). The actual field
\[
 V=Ow,\qquad \eta\cdot\nabla V=(H-\mu I)V
\tag{F.1}
\]
uses the prescribed analytic well normalization of \(O\).
Write \(V_F,V_C\) for its three fast and four Cartan components.

Put \(D=v^2-u^2\), \(d=\sqrt{u^2+3v^2}\). The explicit forward
angular profile \(V_F^{\rm ang}\), expressed in the moving
long-root frame \(n_+,n_-\), is
\[
 V_1^{\rm ang}=\sqrt{v/3},\qquad
 V_+^{\rm ang}=\frac{D}{2\sqrt{uvd}},\qquad
 V_-^{\rm ang}=\frac2{\sqrt3}\sqrt{\frac{uv}{d}}.
\tag{F.2}
\]
All vector operations below use its conversion to the fixed
three-dimensional fast basis. The profile obeys exactly
\[
 \left(-\frac ju\partial_u-\frac jv\partial_v\right)
          V_F^{\rm ang}=H_F V_F^{\rm ang},\qquad
 r^tV_F^{\rm ang}=\frac{d-2u}{2\sqrt v}.
\tag{F.3}
\]
These are the checked angular identities in
[corner response](corner-response.md).

Let \(K_b>0\) be the actual breathing normalization
\(U_f\sim-K_b\lambda^{-1/2}\) for the dual field, where
\(\lambda=\sqrt2u\). Then the actual forward field satisfies,
uniformly at the fixed-ratio small crest,
\[
 \boxed{
 V_F(u_c,v_c)=
       -\frac{2^{1/4}}{K_b}V_F^{\rm ang}(u_c,v_c)
           +O\!\left(c^{3/2}(1+|\log c|)\right).}
\tag{F.4}
\]
Here \(u_c=c/\sqrt2,\ v_c=2c/\sqrt3\).
In particular
\[
 \boxed{
 r^tV=-\frac{6^{1/4}}{4K_b}\sqrt c
       +O\!\left(c^{3/2}(1+|\log c|)\right)\ne0
 \quad\hbox{for all sufficiently small }c>0.}
\tag{F.5}
\]
The proof below obtains this for the actual field, rather than
only for the angular limiting equation.

## What the actual breathing solution permits

The exact reducing two-plane on the breathing line has basis
\(e_f,e_C\), with the vectors specified in (E.16) of
endpoint transport. On this plane
\[
 H_b=
 \begin{pmatrix}
 -\omega/(2\lambda^2)&-\sqrt{3/2}\,\lambda^{-1/2}\\
 -\sqrt{3/2}\,\lambda^{-1/2}&0
 \end{pmatrix},\qquad \omega=\sqrt3 .
\tag{F.6}
\]
The forward coefficients obey
\[
 \binom{V_{b,f}}{V_{b,C}}'
       =(H_b-\mu I)\binom{V_{b,f}}{V_{b,C}},
 \qquad
 \lambda'=-\omega/\lambda+O(\lambda).
\]
In the \(\lambda\) variable, their matrix has diagonal residue
\(\operatorname{diag}(1/2,0)/\lambda\), off-diagonal entries
\(O(\lambda^{1/2})\), and diagonal corrections \(O(\lambda)\).
With \(x=\sqrt\lambda\), the analytic Fuchs residue is
\(\operatorname{diag}(1,0)\), and the first nonzero matrix
correction has order \(x^3\). The only possible resonance
has difference one, whose coefficient vanishes. The convergent
Frobenius solutions therefore give
\[
 V_{b,f}=A_b\sqrt\lambda+O(\lambda^{3/2}),\qquad
 V_{b,C}=B_b+O(\lambda^2).
\tag{F.7}
\]
Derivatives of the remainders have the corresponding differentiated
orders. The actual constant \(B_b\) is retained. In particular
one cannot in general replace the first remainder in (F.7) by
\(O(\lambda^{5/2})\): the constant Cartan mode feeds a
\(\lambda^{3/2}\) fast term through Yukawa coupling.

The actual dual equations in the breathing response give
\[
 U_f=-K_b\lambda^{-1/2}(1+O(\lambda^2)),\qquad
 U_C=O(\lambda).
\]
The exact paired normalization \(U^tV=1\), together with (F.7),
then implies \(A_b=-1/K_b\). Since
\(V_F^{\rm ang}(u,u)=\sqrt u\,e_f\), put
\[
 A=-2^{1/4}/K_b,\qquad
 b_F(u)=V_{b,F}(u)-A\sqrt u\,e_f .
\tag{F.8}
\]
The actual breathing bounds used below are
\[
 b_F=O(u^{3/2}),\quad b_F'=O(u^{1/2}),\qquad
 V_{b,C}=O(1),\quad V_{b,C}'=O(u).
\tag{F.9}
\]

## An exact breathing splice

On the actual fixed-ratio corner graph define
\[
 \begin{split}
 V_{{\rm app},F}(u,D)&=
                  A V_F^{\rm ang}(u,D)+b_F(u),\\
 V_{{\rm app},C}(u,D)&=V_{b,C}(u).
 \end{split}
\tag{F.10}
\]
At \(D=0\) this is the **complete actual breathing field**.
The Cartan data have not been set to zero or replaced by an
angular seed.

Use the actual fixed-\(u\) equation
\[
 {\cal L}=\partial_u+{\cal F}(u,D)\partial_D,\qquad
 {\cal A}=(H-\mu I)/\eta_u,\qquad
 {\cal R}=({\cal L}-{\cal A})V_{\rm app}.
\tag{F.11}
\]
Here \({\cal F}=D_u\) is the actual coefficient (U.30) in
[uniform corner action](uniform-corner-action.md).
The exact breathing splice makes
\[
 {\cal R}(u,0)=0.
\tag{F.12}
\]
The uniform action bounds give
\[
 {\cal F}=O(uD),\quad {\cal F}_D=O(u),\qquad
 \eta_u^{-1}=-u/j+O(u^3),\quad
 \partial_D(\eta_u^{-1})=O(u^2).
\tag{F.13}
\]

We now estimate the derivative of the actual residual, without
linearizing the coefficient along the selected characteristic:
\[
 \boxed{
 |\partial_D{\cal R}_F|\le Cu^{-3/2},\qquad
 |\partial_D{\cal R}_C|\le Cu^{-3}.}
\tag{F.14}
\]
Here and below \(D\)-derivatives are at fixed \(u\).
For details, the angular identity implies
\[
 ({\cal L}-H_F/\eta_u)V_F^{\rm ang}
  =(-u/j-\eta_u^{-1})H_FV_F^{\rm ang}
                      +{\cal F}\partial_DV_F^{\rm ang}.
\tag{F.15}
\]
The profile and angular blocks have their exact homogeneous
bounds
\[
 \begin{gathered}
 |\partial_D^mV_F^{\rm ang}|\le Cu^{1/2-2m}
                                  \quad(m=0,1,2),\\
 H_F,H_C=O(u^{-2}),\quad
 \partial_DH_F,\partial_DH_C=O(u^{-4}),\\
 C_Y=O(u^{-1/2}),\quad \partial_DC_Y=O(u^{-5/2}),
 \end{gathered}
\tag{F.16}
\]
uniformly on the ratio cone. Differentiating (F.15) costs at
most \(O(u^{-1/2})\). The fast contribution involving \(b_F\)
costs at most
\[
 |\partial_D(H_F/\eta_u)b_F|
                       \le Cu^{-3}u^{3/2}=Cu^{-3/2}.
\]
The Cartan-to-fast Yukawa term has the same bound, since
\(\partial_D(C_Y/\eta_u)=O(u^{-3/2})\) and
\(V_{b,C}=O(1)\). The scalar \(\mu\) terms are smaller.
For the Cartan row, the largest derivative is
\(\partial_D(H_C/\eta_u)V_{b,C}=O(u^{-3})\);
the fast-to-Cartan Yukawa derivatives are \(O(u^{-1})\).
This proves (F.14) with every block present.

For the actual selected family, \(D(u)\le C\delta\) on the
whole interval from a fixed small \(u=\rho\) to the crest.
Equations (F.12)--(F.14) consequently give
\[
 |{\cal R}_F(u,D(u))|\le C\delta u^{-3/2},\qquad
 |{\cal R}_C(u,D(u))|\le C\delta u^{-3}.
\tag{F.17}
\]
This estimate resums the order-one inner ratio \(D/u^2\);
it is not a Taylor expansion of the angular profile at that
ratio.

## The necessary Cartan-to-fast gain

The complete weighted propagator estimate in
[corner matching](corner-matching.md) has a useful block form.
For any two radii \(u\le t\le\rho\), uniformly along the actual
family,
\[
 \boxed{
 \|\Phi_{FF}(u,t)\|\le C\sqrt{t/u},\qquad
 \|\Phi_{FC}(u,t)\|\le Ct^2/\sqrt u.}
\tag{F.18}
\]
The second bound retains the extra integral needed to turn a
Cartan datum into a fast datum.
To verify it, use \(F=\sqrt u\,\|V_F\|\) and
\(G=u\,\|V_C\|\) on \([u,t]\). The complete equations give
\[
 \sup F\le C F(t)+Ct\,\sup G,\qquad
 \sup G\le C G(t)+Ct^2\,\sup F .
\tag{F.19}
\]
The uncoupled angular estimates and the Yukawa powers are those
of (M.11)--(M.13). Reduce the fixed \(\rho\) once so that the
product \(Ct^3\) can be absorbed for every \(t\le\rho\).
With a pure Cartan datum, \(F(t)=0\) and
\(G(t)=t\|V_C(t)\|\); hence \(\sup F\le Ct^2\|V_C(t)\|\).
With a pure fast datum, \(\sup F\le C\sqrt t\|V_F(t)\|\).
This proves (F.18) for the full matrix. A bound only on the
total norm would lose precisely this gain.

## Uniform error on the actual crest family

At the fixed section \(\rho\), the actual well-normalized field
and the splice are analytic in \(D\), and agree at \(D=0\).
Their initial difference is therefore \(O_\rho(\delta)\).
Let \(E_V=V-V_{\rm app}\). It obeys the full actual homogeneous
coefficient with source \(-{\cal R}\), so (F.18) and (F.17)
give
\[
 \begin{split}
 \|E_{V,F}(u_c)\|
 &\le C_\rho\delta u_c^{-1/2}\\
 &\quad+C u_c^{-1/2}\int_{u_c}^{\rho}
       \left(\sqrt t\,\delta t^{-3/2}
                         +t^2\,\delta t^{-3}\right)\,dt\\
 &\le C_\rho\delta u_c^{-1/2}
                     (1+\log(\rho/u_c)).
 \end{split}
\tag{F.20}
\]
The parameter normalization in uniform corner action gives
\(\delta=5c^2/6+O(c^4)\). The splice correction
\(b_F(u_c)=O(c^{3/2})\) is of the same lower order. This
proves (F.4), and the exact angular row in (F.3) proves (F.5).

The section \(\rho\) stays fixed throughout. No error in a
vanishing leading coefficient is multiplied by a more singular
power and then removed by an unjustified second limit.
The estimate keeps the same actual coefficient and trajectory
when propagating the initial difference and the residual.

## Scope

The actual forward external observation is nonzero at all
sufficiently small points of the selected first-crest family.
Its normalization is the one inherited from the original
well field, and its nonzero breathing Cartan coefficient has
been included.

This proves only one factor of the paired invariant
\(\beta=(U^tr)(V^tr)\). The forward proof does not replace
the required dual two-term matching, the complete physical
endpoint-kernel theorem, or the exponentially accurate BFSS
core/exterior matching and outgoing-channel calculation.
