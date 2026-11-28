# Corner response

Date: 2026-11-28. This note records exact identities for the angular limit of the actual
triangle transport and one regular local particular solution near the
small-scale end of the isosceles crest. They explain cancellations in
that particular solution. They do not determine the outer connection
coefficients of the same well-normalized field.

## Angular limit and its exact cancellation

Set \(d=\sqrt{u^2+3v^2}\), \(c=\sqrt2u\),
\(a=d/\sqrt2\), and
\[
 \cos\theta=u/d,\quad\sin\theta=\sqrt3v/d,
 \quad p=\sin(\theta/2),\quad q=\cos(\theta/2).
\tag{C.1}
\]
In the actual real seven-dimensional basis, the fast angular block
is the short-root scalar \(-\omega_2/2\) and
\[
 F=\frac12(\omega_2\cos\theta\,\sigma_3
                       +\omega_1\sin\theta\,\sigma_1),
 \qquad\omega_1=j/u^2,\quad\omega_2=j/v^2.
\tag{C.2}
\]
For the leading corner flow
\(u'=-j/u\), \(v'=-j/v\), the quantity
\(D=v^2-u^2\) is constant. Let
\(n_+=(q,p)^t\), \(n_-=(-p,q)^t\).
In this moving frame put
\[
 h=\frac12(\omega_2\cos^2\theta+
                       \omega_1\sin^2\theta),\qquad
 g=\frac12(\omega_1-\omega_2)\sin\theta\cos\theta.
\]
Then \(\theta'=2g\), so the forward and dual angular systems are
\[
 \binom{V_+}{V_-}'=
 \begin{pmatrix}h&2g\\0&-h\end{pmatrix}
 \binom{V_+}{V_-},\qquad
 \binom{U_+}{U_-}'=
 \begin{pmatrix}-h&0\\-2g&h\end{pmatrix}
 \binom{U_+}{U_-}.
\tag{C.3}
\]
One can normalize the incoming fast external pair so that its
product on the breathing line is one. The exact solutions selected
by their breathing asymptotics then have
\[
 U_1=\frac1{\sqrt{3v}},\quad U_+=0,
 \quad U_-=\sqrt{\frac d{3uv}},
\tag{C.4}
\]
\[
 V_1=\sqrt{\frac v3},\quad
 V_-=\frac2{\sqrt3}\sqrt{\frac{uv}{d}},
 \quad V_+=\frac{D}{2\sqrt{uvd}}.
\tag{C.5}
\]
The fast residual vector is
\[
 r=\left(\sqrt{\frac{d-u}{d+u}},
               \sqrt{\frac{2u}{d+u}},0\right)^t.
\]
Direct substitution gives the two complete overlaps
\[
 \boxed{r^tU=0,\qquad r^tV=\frac{d-2u}{2\sqrt v}.}
\tag{C.6}
\]
The forward overlap is nonzero for every ordered anisotropic
configuration, but the dual one cancels identically. Thus this
leading angular calculation cannot prove a nonzero limit for the
actual paired external invariant \(\beta\).

## Common finite-energy drift cancels as well

Write the actual radial velocities as
\[
 \frac{u'}u=-\omega_1+\kappa_u,\qquad
 \frac{v'}v=-\omega_2+\kappa_v.
\tag{C.7}
\]
If \(\kappa_u=\kappa_v=\kappa\), the angle still obeys
\(\theta'=2g\). Both functions in (C.4) have logarithmic
derivative equal to the required diagonal dual coefficient minus
the same \(\kappa/2\). A common scalar integrating factor
therefore restores the exact dual solution and leaves its
residual overlap zero. In particular the common first correction
\(\kappa_u=\kappa_v=E/(2j)\) does not produce the previously
possible order-\(c^2\) paired observation.

For the actual triangle gradient graph,
[the corner action](corner-action.md) pays the first unequal drift:
\[
 \kappa_v-\kappa_u
 =-\frac{d-2u}{\sqrt2j}+O(u^2+v^2).
\tag{C.8}
\]
The following computation keeps its leading part coherent with the
Yukawa-induced Cartan field.

## The regular local shape and Yukawa terms cancel coherently

Let \(T=U_1\sqrt{d/u}\), and set
\(W=U_--T\). Thus
\[
 r^tU=\sqrt{u/d}\left(U_+-\tan(\theta/2)W\right).
\tag{C.9}
\]
The exact fast equations, including their Cartan sources, are
\[
\begin{split}
 U_+'&=-hU_++\tfrac12\sin\theta\cos\theta\,
                   (\kappa_v-\kappa_u)(W+T)-Y_+,\\
 W'&=hW-
  \left[2g+\tfrac12\sin\theta\cos\theta
                    (\kappa_v-\kappa_u)\right]U_+
  -\tfrac12\sin^2\theta(\kappa_v-\kappa_u)T
  -Y_-+Y_T.
\end{split}
\tag{C.10}
\]
For the regular local Cartan particular solution driven by (C.4),
write \((C_1,C_2,C_3,C_4)=(A_C,A_C,B_C,-B_C)\), where
\[
 A_C=\frac{2^{1/4}}{2\sqrt3j}\sqrt{\frac uv}
                    \left(u+\frac d4\right),\qquad
 B_C=\frac{2^{1/4}\sqrt3}{8j}\sqrt{\frac vu}\,d.
\tag{C.11}
\]
These solve the leading Cartan equations exactly:
\[
 A_C'=-\tfrac12(\omega_1-\omega_2)A_C
           -\frac{2^{1/4}}{\sqrt{3uv}}q^2,
 \quad
 B_C'=\tfrac12(\omega_1-\omega_2)B_C
           -\frac{2^{1/4}}{\sqrt{3uv}}\sqrt3pq.
\tag{C.12}
\]
The full fast sources of this particular solution are
\[
\begin{split}
 Y_+&=a^{-1/2}(2pqA_C-\sqrt3\cos\theta B_C),\\
 Y_-&=a^{-1/2}(\cos\theta A_C+2\sqrt3pqB_C),\\
 Y_T&=\sqrt{2/(c\cos\theta)}A_C.
\end{split}
\tag{C.13}
\]
With \(\delta\kappa=-(d-2u)/(\sqrt2j)\), direct exact algebra gives
\[
 \boxed{
 Y_+=\tfrac12\sin\theta\cos\theta\,\delta\kappa\,T,
 \qquad
 Y_T-Y_-=\tfrac12\sin^2\theta\,\delta\kappa\,T.
 }
\tag{C.14}
\]
Thus the two regular forced terms in (C.10) cancel, rather than
providing a nonzero order-\(c^3\) paired observation.

This does **not** set the complete order-\(c^2\) or order-\(c^3\)
coefficient to zero. Homogeneous components inherited from the outer
region are not specified by the local particular solution
(C.11)--(C.14). They may contribute at the same or an earlier order
than the displayed regular forced terms.

## The actual connection gate

The exact inward breathing variation, its full Cartan and charge
Ward reduction, the corrected residual observation, and the
four-state Jacobi connection are recorded in
[the breathing response](breathing-response.md). Its actual charge
constraint is homogeneous; no unknown charge particular solution
has been left in that reduction.

The homogeneous four-state equation has corner indicial exponents
\[
 0,\qquad \frac12,\qquad \frac12,\qquad1.
\tag{C.15}
\]
In particular its exponent-zero vector is proportional to
\((0,1,1,0)^t\), and the corrected observation is the second
coordinate. This mode is already charge-free and is observed.
It cannot be removed by the cancellation in (C.14). The local
regular calculation therefore does not justify declaring
\(c^3\) to be the first possible full paired observation.

Its leading fast direction has a useful exact observation. In the
fixed breathing basis it is proportional to
\[
 g_0=\frac{r_0-k_1}{\sqrt2}
   =\left(\sqrt{2/3},1/\sqrt{12},-1/2\right)^t.
\tag{C.16}
\]
The corresponding dual angular solution, with the same convention
as (C.4), has
\[
 (U_g)_1=\sqrt{\frac2{3v}},\qquad
 (U_g)_+=0,\qquad
 (U_g)_-=-\sqrt{\frac d{6uv}}.
\]
Its exact residual overlap is
\[
 \boxed{
 r^tU_g=\sqrt{\frac32}\,
        \sqrt{\frac{d-u}{d+u}}\,\frac1{\sqrt v}>0.
 }
\tag{C.17}
\]
Thus the exponent-zero mode has no angular-observation zero at
the actual fixed crest ratio. This does not supply its unknown
outer connection coefficient. A nonzero value of that coefficient,
with the matching remainder controlled, would make this mode a
usable small-crest observation. No such nonzero connection value
has been proved here.

A possible next argument would use the regular-singular response
to identify its earliest nonzero actual corner coefficient and
then show that the complete angular continuation observes that
coefficient on the fixed-ratio crest. This still requires control
of every admissible homogeneous mode and of coherent collisions
between anisotropy orders. Nonzero well response alone does not
pay that endpoint claim.

Exact angular, coherent-source and moving-frame identities are
checked in [corner_response_check.py](corner_response_check.py).
The same certificate checks the breathing reduction linked above.
