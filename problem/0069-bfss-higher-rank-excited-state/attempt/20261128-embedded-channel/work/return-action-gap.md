# Local return action gap

Date: 2026-11-29. This note constructs an isolating configuration
tube around a compact part of the actual one-switch connector.
Inside that tube, arbitrary scalene paths and arbitrary repeated
switches between \(T_{111}\) and \(P_{004}\) obey an exact action
defect identity. A fixed transverse detour, or a full return
between two separated phase sections, has a positive additional
action.

The tube begins a short distance before the first crest and ends
a fixed positive distance before the mandatory second crossing.
This is a local result for these two specified occupation sheets.
Vacuum and two-quantum sheets have lower potentials in parts of
this region and are not included in its calibration. No incoming
coefficient on those sheets, or from outside the tube, is set to
zero by the argument.

## Actual connector and regular metric

Use \(j^2=3/4\), \(E=9/2\), and the actual full-shape metric
of [the forbidden path][path]:
\[
 g=du^2+dv^2+
       \frac{(u^2-v^2)^2}{u^2+v^2}\,d\theta^2.
 \tag{G.1}
\]
All neighborhoods used below have \(0<u<v\), so this is a
positive analytic metric there. The potentials are the actual
triangle and selected-root four-quantum potentials
\[
 U_T=a+b+c+\frac{j^2}{2}\operatorname{tr}G^{-1},
 \qquad
 U_4=4c+\frac{j^2}{2}\operatorname{tr}G^{-1}.
 \tag{G.2}
\]
Let \(\Gamma\) be the proved mixed-branch connector, with
first crest point \(q_*\), followed in the direction from
the well toward the sea. Its first crossing is transverse,
its two momenta match, and its entire \(P_4\) segment before
the shore is an actual characteristic.

Choose a closed subsegment beginning slightly before \(q_*\)
and ending before the second crossing. On a sufficiently
small fixed neighborhood of this subsegment,
\[
 U_T-E\ge c_0,\qquad U_4-E\ge c_0,\qquad c_0>0 .
 \tag{G.3}
\]
The choice is possible because the first crest and the entire
segment up to the second crest are strictly forbidden; the
endpoint has been kept away from the eventual shore.
Set
\[
 n_i=\sqrt{2(U_i-E)},\qquad
 g_i=n_i^2g,\qquad i=T,4.
 \tag{G.4}
\]
Thus the corresponding Agmon lengths are ordinary Riemannian
lengths for \(g_i\).

The actual triangle phase \(S_T\) is analytic near the incoming
subsegment. The actual shore phase \(S_P\) has an analytic
eikonal branch near the outgoing subsegment. This last assertion
uses the radial positive Jacobi form and the transverse positive
form (P.37e) of the path note, with the natural shore boundary
condition; the same argument applies at each point of the
closed outgoing subsegment. Only this local branch is needed.
On the central outgoing ray,
\[
 |dS_P|_{g_4}=1,\qquad
 \Gamma'=-\nabla_{g_4}S_P
 \tag{G.5}
\]
when the ray is parameterized by its \(g_4\) arclength.

## The outgoing two-point action is nonconjugate

Smoothness of an eikonal branch alone is not being substituted
for a point-to-point nonconjugacy argument. Here is the
additional index calculation.

Put \(f=-S_P\) and \(X=\nabla_{g_4}f\), so \(|X|_{g_4}=1\).
The eikonal identity implies \(\nabla_X X=0\). For any
absolutely continuous curve \(\gamma\) in this eikonal
neighborhood, with unit tangent \(T\) and arclength \(s\),
\[
 {\rm length}_{g_4}(\gamma)-f(\gamma_{\rm end})
                       +f(\gamma_{\rm start})
       =\frac12\int |T-X|_{g_4}^2\,ds .
 \tag{G.6}
\]
At a central ray segment, differentiate this exact identity
twice under a fixed-endpoint normal variation \(V\).
Because the ray is geodesic and \(V\perp X\), both \(D_sV\)
and \(\nabla_VX\) are normal. Its fixed-endpoint index is
\[
 \boxed{\mathcal I(V,V)
       =\int|D_sV-\nabla_VX|_{g_4}^2\,ds.}
 \tag{G.7}
\]
A normal Jacobi field with both endpoint values zero has
zero index. Equation (G.7) then gives the linear first-order
equation \(D_sV=\nabla_VX\); its zero initial value forces
\(V=0\). A longitudinal double-zero Jacobi field also
vanishes, since its coefficient is affine in arclength.
There is therefore no nonzero double-zero Jacobi field.

Consequently the actual \(P_4\) two-point geodesic action
\(d_4(z,q)\) is analytic near the endpoints of every such
central segment. This is the locally minimizing branch.
For completeness, it is an actual local distance, not just
a stationary generating function: the distance here is taken
among paths in the chosen eikonal neighborhood. No assertion
about a competing path far outside that neighborhood is used.
The calibration (G.6)
gives global minimality among curves in a small eikonal
flow tube, and equality forces the unique \(X\)-orbit.
The positive index gives the unique nearby critical branch.
Curves meeting the outer boundary of a larger flow tube,
while remaining in the controlled eikonal neighborhood,
have a positive defect by (G.6) and the flow-coordinate
estimate proved below. Thus endpoints sufficiently close
to the central pair cannot acquire a different minimizer
through that boundary within this controlled comparison class.

## Transmitted phase with the actual crest datum

Let \(\Sigma\) be the first crest \(U_T=U_4\), restricted
to a small two-dimensional patch around \(q_*\).
For \(q\) on the outgoing ray away from \(q_*\), consider
\[
                  A_q(z)=S_T(z)+d_4(z,q),
                  \qquad z\in\Sigma .
 \tag{G.8}
\]
Calibration by \(-S_P\) gives
\[
 A_q(z)\ge S_T(z)+S_P(z)-S_P(q),
 \tag{G.9}
\]
with equality at \(z=q_*\). The two sides also have the
same first derivative there. The full-shape one-switch
calculation already proves
\[
 \operatorname{Hess}_{\Sigma}(S_T+S_P)(q_*)>0 .
 \tag{G.10}
\]
Indeed the scale direction is strictly positive, the
transverse form is (P.37e), the scale-angle entry vanishes
by reflection, and the total endpoint gradient vanishes.
Since the difference in (G.9) has a local minimum zero,
\[
 \operatorname{Hess}_{\Sigma} A_q(q_*)
     \ge \operatorname{Hess}_{\Sigma}(S_T+S_P)(q_*)>0 .
 \tag{G.11}
\]
The implicit-function theorem therefore gives a unique local
minimizer \(z(q)\) and an analytic transmitted phase
\[
                  \phi_4(q)=S_T(z(q))+d_4(z(q),q).
 \tag{G.12}
\]
Compactness makes the relevant bounds uniform along any
closed outgoing subsegment separated from \(q_*\).

Near \(q_*\), construct the same phase directly by the
analytic Hamilton--Jacobi Cauchy problem with boundary value
\(S_T|_\Sigma\). The normal characteristic velocity is
nonzero by the proved transverse crossing. Choose its
normal root to continue the actual incoming momentum.
Both sheet eikonal norms agree on \(\Sigma\), so this
normal root gives the full equality
\(d\phi_4=dS_T\) there. The Cauchy construction agrees with
(G.12) on their overlap, by uniqueness of the same local
characteristics. This also explains why (G.11) rules out a
new focal point before the chosen endpoint.

Define \(\phi=S_T\) on the triangle-lower side of the tube
and \(\phi=\phi_4\) on the \(P_4\)-lower side. It is \(C^1\)
across the crest and analytic on each side. Its gradient
is locally Lipschitz, and it satisfies
\[
 \boxed{|d\phi|_g
   =n:=\sqrt{2(\min\{U_T,U_4\}-E)}\ge n_0>0.}
 \tag{G.13}
\]
This is the minimum of the two specified sheets only.
The central connector is the forward gradient ray of
\(\phi\). On its outgoing part,
\(\phi=\mathcal S_*-S_P\), with the same additive
normalization as the original well action.

## Exact defect for any local repeated route

Choose a fixed flow tube \(\Omega\) for the vector field
\[
              X_\phi=\nabla_g\phi/n,\qquad |X_\phi|_g=1 .
 \tag{G.14}
\]
The field is locally Lipschitz and crosses the sole sheet
interface transversely. It has unique flow coordinates
\((\tau,y)\), where \(\tau=\phi\), \(y\) is constant along
its orbits, and the central connector is \(y=0\).
The coordinate maps and their inverses have bounded
derivatives on a smaller closed tube. This can also be
constructed separately on the two analytic sides and
matched using the transverse crossing time.

Take endpoints on the central ray at
\(\tau=\tau_a<\tau_b\), and put \(D=\tau_b-\tau_a>0\).
Let \(\gamma\) be any absolutely continuous path between
them that stays in \(\Omega\). Permit any finite sequence
of \(T/P_4\) sheet labels, with switches at the true crest.
The statement also holds if more switches are admitted
artificially; this only enlarges the comparison class.
Using \(g\)-arclength \(s\) and its unit tangent \(T\), one
has the exact identity
\[
\boxed{
\begin{split}
 \mathcal L(\gamma)-D
  ={}&\int_\gamma(n_{\rm sheet}-n)\,ds\\
    &+\frac12\int_\gamma n\,|T-X_\phi|_g^2\,ds
  \ge0 .
\end{split}}
 \tag{G.15}
\]
The first integral retains the cost of using the higher
of these two sheets. The second retains the directional
cost, including backwards motion. The identity follows
from \(n(1-\langle T,X_\phi\rangle)=
n|T-X_\phi|^2/2\) and the chain rule for the \(C^1\)
function \(\phi\).

Equality forces the forward \(X_\phi\)-orbit and the lower
sheet except where the potentials agree. Uniqueness of
that orbit leaves precisely the original connector,
up to reparameterization and zero-length switch pairs.
Neither the switching scales nor the spectral angle were
assumed monotone. In particular this includes scalene
and returning-scale comparisons inside this tube.

There is a quantitative transverse gap. Since
\(dy(X_\phi)=0\), for a fixed \(C_y\),
\[
 \max_\gamma |y|^2
 \le C_y^2\,{\rm length}_{g}(\gamma)
                   \int_\gamma|T-X_\phi|_g^2\,ds .
 \tag{G.16}
\]
If \(\mathcal L-D\le1\), its \(g\)-length is at most
\((D+1)/n_0\). Combining (G.15)--(G.16) gives
\[
 \mathcal L(\gamma)-D
   \ge \frac{n_0^2}{2C_y^2(D+1)}
                         \max_\gamma|y|^2 .
 \tag{G.17}
\]
When \(\mathcal L-D>1\), the same type of bound follows
by reducing the constant, since \(|y|\) is bounded on
the fixed tube. For example, with
\(M_y=\sup_\Omega|y|>0\), one may take
\[
 c_\Omega=\min\left\{
 \frac{n_0^2}{2C_y^2(D+1)},\frac1{M_y^2}\right\}>0.
\]
Thus there is a fixed \(c_\Omega>0\)
such that every path in this class reaching \(|y|\ge\delta\)
satisfies
\[
 \boxed{\mathcal L(\gamma)\ge D+c_\Omega\delta^2.}
 \tag{G.18}
\]
Flow coordinates are uniformly equivalent to transverse
configuration distance, so this is a geometric detour
bound. It is not a bound for paths allowed to leave
\(\Omega\) and return from an uncontrolled region.

## A separated return costs twice the phase distance

For the same two sheets,
\[
                    n_{\rm sheet}\,ds\ge |d\phi|.
 \tag{G.19}
\]
If a path from the first phase section to the last reaches
an intermediate section \(\tau_2\), returns to
\(\tau_1<\tau_2\), with
\(\tau_a\le\tau_1<\tau_2\le\tau_b\), and subsequently reaches its final
section, its total variation in \(\phi\) is at least
the net change plus \(2(\tau_2-\tau_1)\). Consequently
\[
 \boxed{\mathcal L(\gamma)
       \ge D+2(\tau_2-\tau_1).}
 \tag{G.20}
\]
In particular a complete round trip between the endpoint
sections and then a final exit costs at least \(3D\).
This concerns a real extra traversal of two separated
sections; an arbitrarily short switch pair has not been
assigned a fixed positive penalty.

The gaps are stable at the actual nearby energy
\(z=E+O(h)\). On the fixed strictly forbidden tube,
\[
 \sqrt{2(U_i-z)}
       =(1+O(h))\sqrt{2(U_i-E)}
 \tag{G.21}
\]
uniformly on both sheets. Compare a path with the central
segment at the same \(z\), meaning the same reference curve
\(\Gamma_E\) with its length evaluated using the densities
at \(z\). More explicitly,
\[
 \mathcal L_z(\gamma)-\mathcal L_z(\Gamma_E)
 \ge(1-Ch)\bigl(\mathcal L_E(\gamma)-D\bigr)-2ChD.
\]
For any fixed positive detour
\(\delta\), or any fixed positive return separation
\(\tau_2-\tau_1\), (G.18) or (G.20) retains at least
half its positive additional action for sufficiently
small \(h\). The constants depend on the fixed geometry,
not on a sampled trajectory or a numerical action value.

## Why there is no gap for every repeated switch

The restriction to a fixed detour or separated return is
necessary even for legitimate same-sheet excursions.
At the actual \(q_*\), the normal potential derivatives
in [repeated crossing action][repeat], (R.10), satisfy
\(g_T>0>g_4\). Indeed
\(c_m+1/30<c_*<3\sqrt6/8\) lies strictly in the interval
specified there by (R.12). Therefore short \(P_4\)
geodesics between neighboring isosceles crest points
bend into the \(P_4\)-lower side, and short triangle
geodesics bend into the triangle-lower side.

Insert, at \(q_*\), a \(P_4\) excursion to
\(q_{c_*+\delta}\), a triangle excursion back to \(q_*\),
and then the original outgoing \(P_4\) segment. It is a
valid three-switch Agmon path. Its action is exactly
\[
 \mathcal S_*+
 d_4(q_*,q_{c_*+\delta})+
 d_T(q_{c_*+\delta},q_*),
 \tag{G.22}
\]
and the two added distances are positive and tend to zero
linearly in \(|\delta|\). Thus the infimum of the excess
over this class is zero. This construction is not asserted
to be stationary at its switch points; it is a counterexample
to assigning a uniform action gap to every nontrivial
switching pattern without a fixed excursion condition.

## The remaining matching datum

Equations (G.15), (G.18), and (G.20) pay a local principal
geometry issue left open by the monotone-scale argument:
inside this isolating tube no alternative \(T/P_4\) route
has the same minimum unless it is the direct forward ray,
and fixed detours or returns have the stated action cost.

They do not estimate the incoming amplitude supplied on
the lateral or outgoing boundary. Even a path with extra
action can compete if that incoming coefficient is
uncontrolled in the same phase weight. Nor does the
calibration apply to a route leaving the tube, to another
low occupation sheet, or through the complete second
crossing \(P_{004}\oplus P_{200}\oplus P_{020}\).
The exact same-field low-band boundary term of
[actual low boundary][boundary] must retain those data.

Accordingly this note supplies action penalties that an
actual weighted propagation or Poisson estimate can use.
It does not turn those penalties into an operator-norm
bound on the full low-band feedback, and it does not
determine the coherent all-open-channel kernel.

[path]: forbidden-path.md
[repeat]: repeated-crossing-action.md
[boundary]: actual-low-boundary.md
