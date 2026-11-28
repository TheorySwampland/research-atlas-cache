# Corner mode observation

Date: 2026-11-28. This note evaluates the corner modes selected by
the actual breathing connection, retaining the Cartan mode whose
Yukawa feed has the same size as the second fast mode. It supplies
exact inner equations and their observations. Passing from these
equations to the complete actual mixed characteristic still requires
the uniform outer/inner matching stated at the end.

## Fixed convention

Use the real seven-dimensional coefficient basis and the actual
dual external vector \(U\) of
[endpoint transport](endpoint-transport.md). Its fast part has one
short-root coordinate \(U_1\) and two long-root coordinates. Put
\[
 d=\sqrt{u^2+3v^2},\quad D=v^2-u^2,\quad
 \cos\theta=u/d,\quad\sin\theta=\sqrt3v/d,
 \quad j=\sqrt3/2.
\tag{M.1}
\]
Resolve the long-root pair in
\(n_+=(\cos(\theta/2),\sin(\theta/2))^t\),
\(n_-=(-\sin(\theta/2),\cos(\theta/2))^t\), with
coefficients \(U_+,U_-\). The actual residual row is
\[
 r^tU=r_A\bigl(U_1-\sqrt{u/d}\,U_-\bigr)
                       +\sqrt{u/d}\,U_+,
 \qquad r_A=\sqrt{\frac{d-u}{d+u}}.
\tag{M.2}
\]
The leading inner derivative is
\[
 \mathcal D_0=-\frac ju\partial_u-\frac jv\partial_v,
 \qquad\mathcal D_0D=0.
\tag{M.3}
\]
This is the leading part of the actual contracting gradient graph,
as established in [the corner action](corner-action.md). It is not
an independently chosen configuration path.

All formulas below are in this one fixed convention. The complex
phases converting the two real external observations to the
original paired flavor coordinates remain those of (E.6), so
\(\beta=(U^tr)(V^tr)\).

## The two fast modes

The first fast mode is the negative angular direction
\[
 g_-=(r_0-k_1)/\sqrt2
       =(\sqrt{2/3},1/\sqrt{12},-1/2)^t.
\]
Normalize it to \(u^{-1/2}g_-\) on the breathing line. Its exact
dual angular continuation is
\[
 U^{(0)}_1=\sqrt{\frac2{3v}},\qquad
 U^{(0)}_+=0,\qquad
 U^{(0)}_-=-\sqrt{\frac d{6uv}}.
\tag{M.4}
\]
Consequently
\[
 r^tU^{(0)}=\sqrt{\frac32}\frac{r_A}{\sqrt v}>0.
\tag{M.5}
\]

The second fast mode is
\(g_+=(r_0+k_1)/\sqrt2=(0,\sqrt3/2,1/2)^t\),
normalized to \(\sqrt u\,g_+\) at isotropy. Its exact
continuation is
\[
 U^{(1)}_1=0,\qquad
 U^{(1)}_+=\sqrt2\sqrt{\frac{uv}{d}},\qquad
 U^{(1)}_-=-\frac{\sqrt6D}{4\sqrt{uvd}}.
\tag{M.6}
\]
The lower component includes the coherent contribution from the
moving angular frame. It gives
\[
 \boxed{
 r^tU^{(1)}=\frac{\sqrt2\sqrt v\,(d+4u)}{4(d+u)}>0.
 }
\tag{M.7}
\]
Both statements follow by direct differentiation in (M.3) and
substitution in (M.2). In particular neither fast mode has an
angular-observation zero at the fixed first-crest ratio \(d=3u\).

## The dangerous half-integer mode

The fourth coordinate of the actual four-state frame carries a
Cartan component of degree \(-1\) at the corner. Its Yukawa feed
has fast degree \(1/2\), exactly the degree in (M.6), so it must
be retained in the same leading observation.

Normalize its leading Cartan vector to
\[
 U_C^{(R)}=\frac1{\sqrt{uv}}(1,-1,0,0)^t.
\tag{M.8}
\]
It solves the complete leading dual Cartan angular equation. The
fast field fixed by the actual breathing-frame matching is
\[
 \boxed{
 U^{(R)}_1=\frac{2^{5/4}u}{\sqrt{3v}},\qquad
 U^{(R)}_+=-2^{5/4}\sqrt{\frac{uv}{d}},\qquad
 U^{(R)}_-=-\frac{2^{5/4}u^2}{\sqrt{3duv}}.
 }
\tag{M.9}
\]
These formulas solve the dual fast equation with the **full**
Yukawa source of (M.8). For example the source in the \(U_+\)
row vanishes because \(C_1+C_2=0\), while the short-root and
\(U_-\) sources are respectively
\(2^{1/4}/(u\sqrt v)\) and
\(-2^{1/4}/\sqrt{uvd}\). Both appear in the checked equations.

At \(u=v\), the fast part of (M.9) is
\(-2^{5/4}\sqrt u\,k_1\). This relative coefficient between
the fast and Cartan components is fixed by the moving frame
\(-e_+\) in [the breathing response](breathing-response.md);
it is not a chosen polarization that removes an observation.
Specifically, if
\(U_f\sim-K\lambda^{-1/2}\), \(K>0\), and the fourth
four-state coefficient is \(d_4\sqrt\lambda\), then the
multiplier of (M.8)--(M.9) is
\[
 \frac{Kd_4}{\sqrt3\sqrt2}.
\tag{M.10}
\]
Here \(\lambda=\sqrt2u\), as throughout the breathing analysis.

The resulting residual observation cancels identically:
\[
 \boxed{r^tU^{(R)}=0.}
\tag{M.11}
\]
For a short verification, put
\(T=U^{(R)}_1\sqrt{d/u}\) and
\(W=U^{(R)}_--T\). Then
\(W=-(d+u)T/d\) and
\(\tan(\theta/2)W=U^{(R)}_+\), which proves (M.11)
using (M.2). Discarding the Cartan component would miss this
exact coherent cancellation and give the wrong leading map.

No extra homogeneous fast mode has been added in (M.9). Such a
mode changes the independently specified fast coefficients of the
breathing connection. In particular a term proportional to
\(\sqrt D\) times (M.4) is not part of this matched mode: it
has a different small-anisotropy expansion at the outer edge of
the inner region. The uniform matching must preserve these
coefficient distinctions.

The other half-integer mode has Cartan profile proportional to
\[
 \frac12\left(\sqrt{u/v},\sqrt{u/v},
                        -\sqrt{v/u},\sqrt{v/u}\right)^t.
\tag{M.12}
\]
It has degree zero; its first fast Yukawa feed has degree \(3/2\).
It therefore occurs below (M.6) in the weighted inner expansion,
provided that the independent lower fast coefficients are kept
separate rather than absorbed into this mode.

## Compatibility with the actual breathing coefficients

Let \(C_0,C_1\) denote the two central fast coefficients in
[the actual connection](breathing-connection.md), with Jacobi
normalization \(\lim_{\lambda\downarrow0}(-2\lambda a)=1\).
With \(U_f\sim-K\lambda^{-1/2}\), the corresponding
multipliers of (M.4) and (M.6) are respectively
\[
 -K2^{1/4}C_0,\qquad -K2^{3/4}C_1.
\tag{M.13}
\]
The actual forward external field has the reciprocal multiplier
\(-2^{1/4}/K\) on the forward angular profile
\[
 r^tV^{\rm ext}=\frac{d-2u}{2\sqrt v}.
\tag{M.14}
\]
The unknown breathing normalization therefore cancels from their
paired products. In the original fixed flavor convention there
is no further complex conjugation in these products.

On the first crest,
\[
 u=c/\sqrt2,\qquad v=2c/\sqrt3,\qquad
 d=3u,\qquad D_e=5c^2/6.
\tag{M.15}
\]
If the uniform outer/inner matching identifies the actual corner
anisotropy parameter with \(D_e(1+o(1))\), and gives the
remainder orders required below, the exact mode algebra yields
\[
 \boxed{
 \beta(c)=\frac5{16}C_0c^2+o(c^2),
 }
\tag{M.16}
\]
or, when \(C_0=0\),
\[
 \boxed{
 \beta(c)=\frac{35}{96}C_1c^3+o(c^3).
 }
\tag{M.17}
\]
Equations (M.16)--(M.17) are **conditional matching formulas**
here, not consequences of algebra alone. The cancellation (M.11)
is the reason the fourth half-integer coefficient does not appear
in the second leading observation. Its sign is not needed for
this cancellation.

## The required uniform remainder

The actual corner action controls the velocity and the change of
\(D\). To use (M.16)--(M.17), the transport matching must also
control the regular breathing background through the cancelling
orders, the separate homogeneous coefficients, and the nonlinear
outer data uniformly while \(D/u^2\) becomes order one.
The regular background cancellations are paid in
[the corner response](corner-response.md), including the
unequal shape drift and the full Cartan particular solution.

A fixed regular matching section has analytic outer dependence on
\(D\), so its nonlinear remainder is \(O(D^2)\). A full
fundamental bound of order \(c^{-1}\) would make that initial
remainder smaller than the second displayed observation after
pairing with a forward fast field of order \(c^{1/2}\).
However, moving the matching section toward the corner requires
compatible parameter-derivative or regular-singular remainder
bounds. A fixed-section estimate cannot silently be used as a
uniform shrinking-section estimate.

The precise remaining gate is the uniform remainder in this
actual coefficient problem. Even after that gate, this note does
not itself provide the exponentially accurate full BFSS matching
map, the complete second crossing, or the final binary outgoing
amplitude.

Exact mode equations, their fixed matching coefficients and both
conditional leading constants are checked in
[corner_mode_observation_check.py](corner_mode_observation_check.py).
