# Actual crest transport

Date: 2026-11-28. This note closes the finite-dimensional transport
gate left in [corner matching](corner-matching.md). It concerns the
same analytically well-normalized seven-component field on the
actual triangle Agmon graph. The result is an actual nonzero
first-crest observation, followed by injectivity on the complete
same-energy physical orbit-dark source. It is not an outgoing
BFSS amplitude theorem.

The new estimates are proved in
[uniform corner action](uniform-corner-action.md),
[uniform corner transport](uniform-corner-transport.md),
[the independent connection audit](uniform-connection-audit.md),
and [forward corner transport](forward-corner-transport.md).
The previously established finite Fock kernel and physical
definition of its domain are retained without alteration.

## Statement for the actual external pair

Use the fixed real coefficient convention of
[endpoint transport](endpoint-transport.md):
\[
 U'=(\mu-H)U,\qquad V'=(H-\mu)V,\qquad
 U^tV=1,\qquad \mu=\sqrt3/2.
\tag{C.1}
\]
The analytic germ of the actual well gauge specifies both fields.
In particular no independently chosen homogeneous solution is
added at the well or at a corner section.

On the first-crest line set
\[
 u=c/\sqrt2,\qquad v=2c/\sqrt3,\qquad
 d=\sqrt{u^2+3v^2}=3u,\qquad c>0.
\tag{C.2}
\]
Let \(r\) be the actual residual row and
\(\beta=(r^tU)(r^tV)\). In the original complex flavor frame,
this is exactly the product of the two external coefficients,
not a Hermitian absolute square.

Let \(C_0,C_1\) be the *actual* breathing connection coefficients
of [the connection theorem](breathing-connection.md), normalized
by \(\lim_{\lambda\downarrow0}(-2\lambda a)=1\).
Then the small-crest asymptotics are
\[
 \boxed{\beta(c)=\frac5{16}C_0c^2+o(c^2),}
\tag{C.3}
\]
and, if \(C_0=0\),
\[
 \boxed{\beta(c)=\frac{35}{96}C_1c^3+o(c^3).}
\tag{C.4}
\]
Here the zero in the premise of (C.4) is exact. It is not the
value of a coefficient truncated at a fixed matching section.
The proved connection theorem gives
\[
 (C_0,C_1)\ne(0,0),\qquad C_0=0\Longrightarrow C_1>0.
\tag{C.5}
\]
Consequently there is \(c_0>0\) such that
\[
 \boxed{0<c<c_0\quad\Longrightarrow\quad
              \beta(c)\notin\{0,\tfrac12,1\}.}
\tag{C.6}
\]
This proves the needed actual-crest condition. It does not
require deciding whether \(C_0\) itself vanishes.

## Why the matching is now uniform

The issue in the preceding checkpoint was the regime
\(D/u^2=O(1)\), where \(D=v^2-u^2\). Analyticity at a fixed
positive section does not by itself control that regime. The
new action argument differentiates the *actual*
Hamilton--Jacobi root in squared-radius coordinates. Its
second-derivative Riccati equation has an integrable forcing;
the small coefficient of its quadratic term controls data of
size \(O(t_0^{-1})\) on one fixed section. This proves the
required spatial derivatives through order three and yields
\[
 D(u;\delta)=\delta D_1(u)+O(\delta^2),\qquad
 \delta=\frac56c^2+O(c^4)
\tag{C.7}
\]
uniformly along the actual fixed-ratio family.

The transport comparison uses a precisely specified null
background \(B\). Its fast part is a scalar multiple of
\[
 B_{F,1}^{\rm ang}=\frac1{\sqrt{3v}},\qquad
 B_{F,+}^{\rm ang}=0,\qquad
 B_{F,-}^{\rm ang}=\sqrt{\frac d{3uv}}.
\tag{C.8}
\]
Its regular Cartan part, the actual charge constraint and a
scalar equation are chosen together. They give exactly
\[
 r^tB=0,\qquad
 \bigl[B'-(\mu-H)B\bigr]_F=0,
\tag{C.9}
\]
with only one regular Cartan residual remaining. The identity
that makes both transverse fast equations compatible is
\[
 Y_T-Y_- = \tan\theta\,Y_+,
 \qquad \cos\theta=u/d.
\tag{C.10}
\]
It holds for every regular Cartan vector \((A,A,B,-B)\);
it is not merely the cancellation of its leading corner term.

The background is normalized at the fixed section using the
same actual field. On the breathing line it equals that field.
After differentiating in \(\delta\), the difference
\(E_1=\partial_\delta(U-B)|_{\delta=0}\) is exactly the
previous charge-free four-state response, including its two
observation-preserving shifts. Thus its four connection
coefficients remain \(C_0,C_1,d_1,d_4\). No coefficient is
renormalized by discarding an upper-limit Green contribution.

Write \(I(u,D)A\) for the four complete leading inner modes
with those actual coefficients, and put
\[
 R_1(u)=E_1(u)-I(u,0)A.
\]
The comparison field is
\[
 U_{\rm app}(u;\delta)=B(u;\delta)
       +\delta I\bigl(u,D(u;\delta)\bigr)A
       +\delta R_1(u).
\tag{C.11}
\]
The last term is the entire remaining *actual* linear
response, not an asymptotic truncation of it. As a result,
\(U_{\rm app}\) has exactly the correct first parameter
derivative at every positive \(u\). Its fixed-section error
is quadratic in \(\delta\), and so is its complete equation
residual. The retained remainder satisfies
\[
 (R_1)_F=O(u^{3/2}),\qquad (R_1)_C=O(u).
\tag{C.12}
\]

Keeping the full \(B(u;\delta)\) is essential. Its scalar
factor can have a second parameter derivative of order
\(u^{-1}\). Its quadratic fast remainder can therefore
have norm \(O(\delta^2u^{-3/2})=O(c^{5/2})\), at the
very order being tested. It disappears from the observation
by the *exact* identity \(r^tB=0\), not by a smaller-norm
estimate. Replacing this background by its first parameter
jet would lose that cancellation.

The full seven-state Green estimate retains the feedback from
all four Cartan components. For a source measured in actual
trajectory time, its fast output obeys
\[
 \sqrt u\,\|e_F(u)\|
 \le C\int_u^\rho
      \bigl[t^{3/2}\|R_F(t)\|
                     +t^3\|R_C(t)\|\bigr]\,dt
\tag{C.13}
\]
in addition to the fixed-section datum. The residual of
(C.11), expressed instead in the parameter \(u\), is bounded
by
\[
 C\delta^2u^{-3/2}\quad\hbox{in the fast block},\qquad
 C\delta^2u^{-3}\quad\hbox{in the Cartan block}.
\tag{C.14}
\]
Since \(|ds/du|=O(u)\), (C.13) gives
\[
 \|(U-U_{\rm app})_F\|
       \le C\delta^2u^{-1/2}(1+|\log u|).
\tag{C.15}
\]
At the crest this is \(O(c^{7/2}(1+|\log c|))\), below
the second observed fast order \(c^{5/2}\). This is the
estimate that preserves the exact \(C_0=0\) case.

## The coherent observations

The two fast inner modes have the exact residual rows
\[
 r^tU^{(0)}=\sqrt{\frac32}\frac{r_A}{\sqrt v},\qquad
 r^tU^{(1)}=
       \frac{\sqrt2\sqrt v(d+4u)}{4(d+u)},\qquad
 r_A=\sqrt{\frac{d-u}{d+u}}.
\tag{C.16}
\]
Their coefficients are respectively
\(-K2^{1/4}C_0\) and \(-K2^{3/4}C_1\), where
\(U_f\sim-K\lambda^{-1/2}\), \(K>0\), and
\(\lambda=\sqrt2u\). The Cartan mode with coefficient
\(d_4\) has a fast Yukawa feed of the same degree as
\(U^{(1)}\). Its *complete* angular/Yukawa mode has
\(r^tU^{(R)}=0\). The \(d_1\) mode first contributes one
power later. Both remain in the comparison and Green estimate.

Equations (C.9), (C.11)--(C.16) therefore give
\[
 \begin{split}
 r^tU={}&\delta\left[
       -K2^{1/4}C_0\,r^tU^{(0)}
       -K2^{3/4}C_1\,r^tU^{(1)}\right]\\
       &+O\bigl(c^{7/2}(1+|\log c|)\bigr)
 \end{split}
\tag{C.17}
\]
on (C.2). The independent forward comparison proves
\[
 r^tV=-\frac{2^{1/4}}K
             \frac{d-2u}{2\sqrt v}+o(c^{1/2}).
\tag{C.18}
\]
It retains the nonzero constant Cartan limit of the actual
breathing forward field; that limit can induce an
\(O(u^{3/2})\) fast correction and is not set to zero.

Insert (C.2) and (C.7) into these two equations. Their
reciprocal factors of \(K\) cancel. The resulting constants
are exactly \(5/16\) and \(35/96\), as calculated in
[the full mode observation](corner-mode-observation.md).
The error in (C.15) is sufficiently small even when the first
coefficient vanishes. This proves (C.3)--(C.4).

## Consequence for the complete physical kernel

For each allowed internal energy \(g\), let
\(\mathcal A_g\) be the complete physical orbit-dark source
defined in [the endpoint energy kernel](endpoint-energy-kernel.md).
It includes both active endpoint layers and their permitted
vacuum/top coherent cancellation, the fifth flavor, and the
entire charge module. The published endpoint theorem states
\[
 \beta\notin\{0,\tfrac12,1\}
 \Longrightarrow
 \ker\bigl(P_{\mathbf7}(Z)|_{\mathcal A_g}\bigr)=\{0\}.
\tag{C.19}
\]
Combining it with (C.6) proves actual first-crest injectivity
for every such \(g\) at all sufficiently small positive
\(c\). The conclusion passes to the physical Weyl and color
subspaces because restricting an injective map preserves
injectivity.

Actual analytic continuation along the connected regular
crest now has a proved starting value. A maximal minor cannot
vanish identically there, so every neighborhood of the actual
single-switch minimum contains an injective crest point.
The complete transverse Jacobi map and coherent normal
polynomial argument already given in
[the endpoint energy kernel](endpoint-energy-kernel.md), together
with [the actual transverse Jacobi construction](forbidden-path.md), consequently
apply. For every fixed finite normal layer the analytic
crest-observation germ has zero kernel. A finite jet supplies
its local weighted Gram lower bound with a finite power of
the semiclassical parameter.

The minimum itself need not have a pointwise injective value;
the conclusion used there is injectivity of the complete
germ. It also does not treat a positive Gram as a coherent
Laplace integral or as the norm of an outgoing state.

## Remaining step toward the spectral question

The unproved finite-dimensional condition “find one actual
nonexceptional crest value” is now removed. The next issue is
the reconstruction of the same full BFSS field with error
small relative to its tunneling scale, through the complete
first and second crossing and into the complete excited
\(SU(2)\) channel expansion. Other contributions to the same
outgoing channel must still be combined coherently.

The infinite high-occupation part has since acquired the exact
weighted inverse and Schur estimate in
[full fast remainder](full-fast-remainder.md). This preserves
an already controlled Agmon-weighted source, and also controls
separated high-block boundary responses, while retaining the
actual collar source. The complete retained low-band system
and its boundary normalization are still required; the
second-order Schur norm bound is not a relative error estimate
for the first third-order crossing vertex.

[Repeated crossing action](repeated-crossing-action.md) also
excludes improvement of the one-switch minimum for the
isosceles monotone-scale switching subclass. It proves that
a proposed uniform same-sheet distance ordering is false.
Returning-scale patterns and general scalene switching
points remain among the coherent geometries to be treated.

This result concerns the stated rotating-well obstruction
family and each fixed finite normal layer. It neither
substitutes for the original fixed diagnostic sector nor
controls growing normal occupation, every high-energy
configuration, or higher child thresholds. No new \(SU(3)\)
positive eigenstate, complete point-spectrum-free window, or
uniform positive-point upper bound is asserted.
