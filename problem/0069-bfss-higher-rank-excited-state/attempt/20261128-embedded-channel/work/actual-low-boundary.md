# Actual low boundary

Date: 2026-11-29. This note proves a polynomial inverse for a
specific auxiliary absorbing background of the complete physical
SU(3) operator. The absorber contains the complete finite well core
and is positive at scaled infinity. Every low occupation band,
excited or continuous child state, and fast complement remains in
the operator. No physical outgoing resolvent is asserted.

The estimate supplies an actual bounded background in which the
same-field low-boundary return can be retained exactly. Its boundary
term is not yet small relative to tunnelling. The proof does not
replace that term by a freely selected source.

## Physical domain and the common core

Work with the unitarily scaled complete physical Hamiltonian
\[
 \mathscr H_\epsilon=H_3/L,
 \qquad L=\epsilon^{-2/3},\qquad
 \epsilon k=j=\frac{\sqrt3}{2},\qquad
 \lambda_k=(k,k,0,0),\qquad E_0=\frac92.
 \tag{B.1}
\]
Keep the full ordinary isotypic space and the same compatible
physical discrete conditions. In Cartesian coordinates \(x=X/L\),
its actual differential expression is
\[
 \mathscr H_\epsilon
 =-\frac{\epsilon^2}{2}\Delta_x
       +\epsilon^{-2}V_4(x)+V_F(x),
 \quad V_4\ge0,\quad \|V_F(x)\|\le C|x|.
 \tag{B.2}
\]
The physical self-adjoint operator and its charge form are the
ones used in [compact core concentration][compact]. There is no
slow Dirichlet boundary, fixed-axis type restriction, or finite
fast truncation in this construction.

Fix constants \(C_-,C_+>0\) and \(\delta>0\), and the window
\[
 I_\epsilon=
 [E_0-C_-\epsilon,E_0+C_+\epsilon].
 \tag{B.3}
\]
Choose the actual finite column, compact phase and well cutoffs,
and auxiliary well operator at one sufficiently high fixed order,
common to this entire window. Let \(f_\epsilon[u]\) be that linear
well-coefficient map, and set
\[
 \mathcal T_\epsilon u=P_{\rm low}f_\epsilon[u],
 \qquad
 P_{\rm low}=
 \mathbf1_{(-\infty,E_0+(C_++\delta)\epsilon]}
                  (K_\epsilon^{\rm aux}).
 \tag{B.4}
\]
These are the same common choices permitted in (G.33)--(G.34)
of [assembled escape][assembled]. Their compact phase cutoffs
are essential: an arbitrary uncut high-order differential
adjoint is not being declared bounded on \(L^2\).

The map is uniformly bounded,
\[
                       \|\mathcal T_\epsilon\|\le C.
 \tag{B.5}
\]
Indeed its adjoint consists of a fixed finite-order actual column,
compact semiclassical momentum cutoffs, and the auxiliary low
normal space. On each complete finite Hermite jet the actual
column is uniformly bounded at compact momentum. On the low
normal space, every fixed semiclassical differential graph is
bounded by the auxiliary well localization. The finite angular
multiplicity metric is uniformly equivalent to its leading
metric, as in the construction of (C.15)--(C.17). This proves
(B.5) without a magnetic-state choice. The range has uniformly
finite dimension only after removing the full magnetic factor;
for each fixed \(k\) its full dimension is still finite.

Choose a nonnegative smooth radial physical function \(w(x)\),
zero on a fixed ball containing the well cutoffs and all regular
propagation patches one wishes to retain, and equal to one outside
a larger fixed ball. Put
\[
 W_\epsilon=w(X/L)^2,
 \qquad
 D_\epsilon=W_\epsilon+
                 \epsilon\mathcal T_\epsilon^*\mathcal T_\epsilon.
 \tag{B.6}
\]
All factors preserve gauge invariance, ordinary rotation type and
the chosen compatible discrete conditions. They are bounded
self-adjoint positive operators. In the scaled representation
\(W_\epsilon\) is simply multiplication by \(w(x)^2\).
The actual whole-space background is
\[
                  B_\epsilon(z)=
          \mathscr H_\epsilon-z-iD_\epsilon,
 \qquad D(B_\epsilon(z))=D(\mathscr H_\epsilon).
 \tag{B.7}
\]
It absorbs the finite well core at order \(\epsilon\) and the
region at scaled infinity at order one. It is not the previously
excluded absorber which vanished on the rotating-well quasimodes.

## Estimate

There exist \(C,\epsilon_0>0\), depending on the fixed window,
cutoffs, core order and absorber but not on \(k,z\), such that
\[
 \boxed{
 \|u\|\le \frac C\epsilon\|B_\epsilon(z)u\|,
 \qquad z\in I_\epsilon,\quad 0<\epsilon<\epsilon_0 .
 }
 \tag{B.8}
\]
The inverse exists and obeys the corresponding norm bound. With
\[
 \mathcal Y_\epsilon=D(\mathfrak q_\epsilon),\qquad
 \|u\|_{\mathcal Y_\epsilon}^2
                    =\mathfrak q_\epsilon[u]+\|u\|^2,
\]
it also satisfies
\[
 \boxed{
 \|B_\epsilon(z)^{-1}\|_{
       \mathcal Y_\epsilon^*\to\mathcal Y_\epsilon}
                          \le C\epsilon^{-1}.}
 \tag{B.9}
\]
The source space in (B.9) is the full actual physical form dual,
not an unweighted slow source norm or an outgoing boundary space.

## The absorbing quasimode contradiction

If (B.8) failed along \(\epsilon\to0\), there would be fields
\(u_\epsilon\in D(\mathscr H_\epsilon)\), with norm one, and
\(z_\epsilon\in I_\epsilon\), such that
\[
 g_\epsilon=B_\epsilon(z_\epsilon)u_\epsilon,
                         \qquad \|g_\epsilon\|=o(\epsilon).
 \tag{B.10}
\]
Taking real and imaginary parts of its scalar product with
\(u_\epsilon\) gives
\[
 \begin{split}
 \mathfrak q_\epsilon[u_\epsilon]&=z_\epsilon+o(\epsilon),\\
 \|w u_\epsilon\|^2+
         \epsilon\|\mathcal T_\epsilon u_\epsilon\|^2
                                                   &=o(\epsilon).
 \end{split}
 \tag{B.11}
\]
In particular
\[
 \|w u_\epsilon\|=o(\epsilon^{1/2}),\qquad
 \|\mathcal T_\epsilon u_\epsilon\|=o(1).
 \tag{B.12}
\]
The first estimate already makes this family tight in the scaled
configuration, since \(w=1\) outside a fixed ball. Compact
Cartesian kinetic control, the quartic constraint, and the
quadratic/quartic central characters of the original type apply
as in (C.4)--(C.7). They force every compact principal measure
onto the regular rank-two commuting set with angular singular
parameters \(j,j\). These steps use (B.11), not an exact
eigen-equation for \(u_\epsilon\).

There is one source issue that must be handled more carefully.
The full residual
\[
 (\mathscr H_\epsilon-z_\epsilon)u_\epsilon
 =g_\epsilon+iw^2u_\epsilon
           +i\epsilon\mathcal T_\epsilon^*
                                      \mathcal T_\epsilon u_\epsilon
 \tag{B.13}
\]
is only \(o(\epsilon^{1/2})\) in norm because of its middle term.
That would not by itself prove a current identity divided by
\(\epsilon\).

The compact-phase, complete-band test operators \(A_\epsilon\)
used for the trace currents in (C.16)--(C.20) are uniformly
bounded and obey
\[
                 \|[w,A_\epsilon]\|\le C_A\epsilon.
 \tag{B.14}
\]
Here is an actual-coordinate justification. At fixed finite
occupation and compact slow momentum, the columns and their
adjoints are finite sums of uniformly bounded finite Hermite
jet maps and semiclassical slow operators. In an actual regular
normal chart, physical multiplication by \(w(x)\) differs from
multiplication by its value on the commuting base by an operator
of norm \(O(\epsilon)\) on each such finite jet; the bound follows
from the bounded derivative of \(w\) and the uniformly bounded
first fast moment of that jet. The physical tube cutoff only
adds a Gaussian tail smaller than any prescribed fixed power.
Slow semiclassical commutators have the factor \(\epsilon\).
A compact phase cutoff makes all remaining derivatives bounded.
These facts prove (B.14), including the actual finite-order
column corrections and the uniform angular multiplicity metric.
No fast-moment bound on the arbitrary input is used to estimate
this commutator: the finite-jet factors carry that moment.

Consequently
\[
 \begin{split}
 |\langle w^2u_\epsilon,A_\epsilon u_\epsilon\rangle|
 &\le \|w u_\epsilon\|
      \bigl(C_A\|w u_\epsilon\|
                       +C_A\epsilon\|u_\epsilon\|\bigr)\\
 &=o(\epsilon).
 \end{split}
 \tag{B.15}
\]
The first and last sources in (B.13) also contribute
\(o(\epsilon)\), by (B.5), (B.10), (B.12).
Thus the exact commutator equation has the same limiting trace
current as (C.20), even for tests crossing the edge of the
absorbing region. It is not necessary to assume invariance only
inside \(w=0\) and then invent a boundary condition at that edge.

The full high-occupation and slow-momentum tails are controlled
by the all-form estimates (C.8)--(C.12). The characteristic
condition only needs (B.13) to be \(o(1)\), which it is.
The complete sheet classification, vanishing first-order
cross-root block, and retained coherent trace measure are
therefore exactly the ones in [compact core concentration][compact].
All pair and vacuum measures vanish by the complete-flow finite
residence estimate (C.22)--(C.23); every other nontriangle sheet
has the strict principal gap. Tightness from (B.11) then proves
\[
 \text{all norm of }u_\epsilon\text{ concentrates at the complete}
                 \ T_{111}\text{ well orbit.}
 \tag{B.16}
\]
The complete slow phase measure is supported at
\((G,\Xi)=(I/2,0)\), not merely at the well configuration.
No internal polarization or off-diagonal coherence has been
removed in this conclusion.

## The inhomogeneous finite-core step

It remains to convert (B.16) into the contradiction with
\(\mathcal T_\epsilon u_\epsilon=o(1)\). Mere concentration at
the well point does not bound the normal excitation number.

Use the same buffered actual finite-order column and compact
phase cutoffs chosen in (B.4). Its well coefficient
\(f_\epsilon=f_\epsilon[u_\epsilon]\) satisfies
\[
       \|f_\epsilon\|\longrightarrow1,
 \qquad
       (K_\epsilon^{\rm aux}-z_\epsilon)f_\epsilon
                                                   =o(\epsilon).
 \tag{B.17}
\]
The first statement follows from the leading actual isometry,
(B.16), and the full fast/momentum tail bounds. For the second,
one only needs the following finite-order version of the
same-field construction (C.27).

* After the compact phase cutoff, the column adjoint applied to
  \(g_\epsilon\) is uniformly bounded \(L^2\to L^2\), and hence
  gives \(o(\epsilon)\). This does not assert boundedness of an
  uncut differential adjoint.
* The finite-core source in (B.13) is \(o(\epsilon)\) by (B.5),
  (B.12), with the same bounded compact-phase adjoint.
* The well and phase cutoffs have buffers inside the ball where
  \(w=0\). On their actual finite Hermite columns, multiplication
  by \(w\) is smaller than every prescribed fixed power of
  \(\epsilon\): reaching its physical support from that slow
  base requires a fast coordinate of size \(c/\epsilon\).
  Fixed finite-order Hermite jets have Gaussian tails. Compact
  phase pseudolocality handles the separate slow cutoff buffer.
  Therefore the \(iw^2u_\epsilon\) term contributes
  \(O(\epsilon^N)\) for any prescribed fixed \(N\), by moving
  the column onto the test side; no exponential decay of the
  unknown full field is assumed.
* A well or momentum cutoff commutator of the retained
  operator after its fixed compact-phase realization has a
  factor \(\epsilon\). Its
  remaining compact-phase coefficient acts on a fixed annulus
  disjoint from \((G,\Xi)=(I/2,0)\). Its output is \(o(1)\)
  by (B.16) and the same bounded compact-phase construction,
  so this source is \(o(\epsilon)\). The fixed finite-order
  actual-column residual can be taken \(O(\epsilon^N)\)
  after those cutoffs, with \(N>1\), by the actual adjoint
  construction used in (C.16), (C.27).

This proves (B.17). Only an \(o(\epsilon)\) residual has been
claimed; no exponential precision or growing-order formal
summation is required.

By the choice of the common spectral projection in (B.4),
\[
 \operatorname{dist}\bigl(z_\epsilon,
    \sigma(K_\epsilon^{\rm aux}|_{1-P_{\rm low}})\bigr)
                                                \ge\delta\epsilon.

\]
The spectral theorem and (B.17) therefore give
\[
 \|(1-P_{\rm low})f_\epsilon\|=o(1),\qquad
 \|\mathcal T_\epsilon u_\epsilon\|
                    =\|P_{\rm low}f_\epsilon\|\longrightarrow1.
 \tag{B.18}
\]
This contradicts (B.12), proving (B.8). The same fixed column and
projection work for the whole window, so the estimate is uniform
in \(z\in I_\epsilon\).

## Invertibility and the actual form source

For each fixed \(\epsilon\),
\(\mathscr H_\epsilon-z-i\) is invertible. Moreover
\[
 B_\epsilon(z)=\mathscr H_\epsilon-z-i
             +i(1-W_\epsilon)
             -i\epsilon\mathcal T_\epsilon^*\mathcal T_\epsilon
 \tag{B.19}
\]
is a relatively compact perturbation of it. The multiplier
\(1-W_\epsilon\) has compact physical support. Ambient local
elliptic regularity and Rellich compactness make its composition
with the nonreal resolvent compact, including on the closed
physical isotypic subspace. The second perturbation has finite
full rank for each fixed \(k\). Thus (B.19) is Fredholm of index
zero. Estimate (B.8) makes its kernel zero for sufficiently small
\(\epsilon\), so it is onto and
\(\|B_\epsilon(z)^{-1}\|\le C/\epsilon\).

For an \(L^2\) source, taking the real part of the equation and
using this inverse bound gives
\[
 \|B_\epsilon(z)^{-1}\|_{L^2\to\mathcal Y_\epsilon}
                                             \le C/\epsilon.
 \tag{B.20}
\]
The adjoint has the same inverse norm and its absorbing term has
the opposite imaginary sign, so the identical real-part bound
holds for its inverse. Duality yields the bound
\(\mathcal Y_\epsilon^*\to L^2\). For a form source \(F\),
\[
 \mathfrak q_\epsilon[u]-z\|u\|^2
                         =\operatorname{Re}F[u]
 \le\|F\|_{\mathcal Y_\epsilon^*}\|u\|_{\mathcal Y_\epsilon}.

\]
Together with that dual \(L^2\) bound this gives (B.9).
Approximate general form sources by \(L^2\) sources in the form
dual to obtain the claimed inverse extension. No exterior
limiting absorption statement enters this argument.

## The same actual low-boundary return

Let \(\Psi\) now be a genuine global physical eigenfield in the
window, and let \(c=\mathcal T_\epsilon\Psi\). Since the complete
absorbing inverse exists, its exact equation is
\[
 \boxed{
 \Psi=-i\epsilon B_\epsilon(z)^{-1}
                       \mathcal T_\epsilon^*c
          -iB_\epsilon(z)^{-1}W_\epsilon\Psi.}
 \tag{B.21}
\]
For a compact observation cutoff \(\chi\) between the core and
absorber, this gives an actual retained boundary relation after
applying any complete finite-occupation extraction there.
The core-to-field column in its first term is uniformly bounded
\(\mathcal C_\epsilon\to\mathcal Y_\epsilon\), by (B.5), (B.9).
The second term is the coherent return of the same field from
the absorbing exterior; its source is the literal
\(W_\epsilon\Psi\), not an independently adjustable boundary
vector. All interference between it and the first term remains
in (B.21).

The estimate proved here does not suppress that second term:
\[
 \|B_\epsilon(z)^{-1}W_\epsilon\Psi\|_{
                          \mathcal Y_\epsilon}
       \le C\epsilon^{-1}\|W_\epsilon\Psi\|.
 \tag{B.22}
\]
The earlier full-norm concentration gives
\(\|W_\epsilon\Psi\|=o(1)\), but that is not a small bound after
\(\epsilon^{-1}\), and is much weaker than a relative tunnelling
estimate. The high-fast part of a separated boundary return has
the stronger estimate of [full fast remainder][high]; the complete
retained low-band part in (B.21) still requires the actual
forbidden and open-channel matching.

The new result is the complete physical absorbing inverse
(B.8)--(B.9), including its inhomogeneous finite-core proof.
Equation (B.21) records its exact same-field interface. It is not
an outgoing kernel test, a scattering completeness argument, or
a proof of any empty positive-energy interval.

## A complex neighborhood of the auxiliary response

Choose a smaller fixed scaled window
\[
 I_\epsilon'=[E_0-C_-'\epsilon,E_0+C_+'\epsilon],
 \qquad 0<C_\pm'<C_\pm.
 \tag{B.23}
\]
The operator and core chosen above remain the ones for the larger
window. There is a fixed \(c>0\) such that
\[
 \boxed{
 \operatorname{Re}z\in I_\epsilon',\quad
 |\operatorname{Im}z|<c\epsilon
 \ \Longrightarrow\ 
 \|B_\epsilon(z)^{-1}\|_{
          \mathcal Y_\epsilon^*\to\mathcal Y_\epsilon}
                       \le C\epsilon^{-1}.}
 \tag{B.24}
\]
For example use the real inverse at \(\operatorname{Re}z\) and
\[
 B_\epsilon(z)=B_\epsilon(\operatorname{Re}z)
               -i\operatorname{Im}z.
\]
Its \(L^2\) Neumann series converges when
\(|\operatorname{Im}z|\,C/\epsilon<1/2\). The same
real-part form estimate and adjoint duality used for (B.9)
give (B.24). No sign of absorption after complex shifting
is needed for this perturbation argument.

The inverse is holomorphic in this neighborhood. Shrink both
the scaled real window and the strip once more by fixed margins.
Cauchy's estimate on discs of radius \(c_1\epsilon\) then gives
\[
 \boxed{
 \|\partial_z^m B_\epsilon(z)^{-1}\|_{
            \mathcal Y_\epsilon^*\to\mathcal Y_\epsilon}
          \le C^{m+1}m!\epsilon^{-m-1},\qquad m\ge0.}
 \tag{B.25}
\]
The constants and the admissible discs are independent of \(k\).
Equivalently, for the scaled spectral coordinate
\(\nu=(z-E_0)/\epsilon\), the family
\[
 \epsilon B_\epsilon(E_0+\epsilon\nu)^{-1}
 \tag{B.26}
\]
has uniform analytic seminorms on every fixed smaller complex
\(\nu\)-window. The uniformly bounded physical core and
observation maps may be composed with it. This is an analytic
estimate for the actual auxiliary absorbing response, not for
the physical outgoing resolvent or its boundary value.

## Observation of an actual weak matching defect

The same inhomogeneous argument gives an estimate for the actual
Hamiltonian with its full physical form source. For sufficiently
small \(\epsilon\), uniformly for real \(z\in I_\epsilon\),
\[
 \boxed{
 \|u\|_{\mathcal Y_\epsilon}\le C\left[
    \epsilon^{-1}\|(\mathscr H_\epsilon-z)u\|_{
                                       \mathcal Y_\epsilon^*}
       +\|\mathcal T_\epsilon u\|+\|w u\|\right],
                  \qquad u\in\mathcal Y_\epsilon.
 }
 \tag{B.27}
\]
Here \((\mathscr H_\epsilon-z)u\) denotes the actual form-dual
functional, not a presumed \(L^2\) operator value. This domain
is suitable for a weak matching defect; the two observations
on the right remain part of the estimate.

The needed source-domain estimate has a concrete finite-column
proof. Every compact-phase, complete finite-Hermite test column
\(A_\epsilon\) used above, with its buffered adjoint, obeys
\[
 \boxed{
 \|A_\epsilon\|_{L^2\to\mathcal Y_\epsilon}
       +\|A_\epsilon^*\|_{L^2\to\mathcal Y_\epsilon}
                                                  \le C_A.}
 \tag{B.28}
\]
To check it, use the exact charges (R.2) in
[full fast remainder][high]. On the finite Hermite jets their
fast term \(E_\alpha\) has bounded norm. Compact slow momentum
bounds \(\epsilon p_b\); the fixed parent has bounded scaled
angular generators \(\epsilon J\), because \(\epsilon k=j\).
Thus \(\epsilon D_\alpha^C\) is bounded there. The remaining
terms \(\epsilon A_\alpha\) and
\(\epsilon^2B_{\alpha j}p_{b_j}
 =\epsilon B_{\alpha j}(\epsilon p_{b_j})\)
have only fixed polynomial fast degree and are bounded on the
enlarged finite jets. Moving-frame, density and Gauss terms are
already in this exact expression. Finite-order column
corrections and their compact phase cutoffs retain these bounds.
The physical tube cutoff only adds the previously bounded
Gaussian tail. Summing the actual charge squares proves (B.28).
The same proof bounds a one-sided actual column from its
compact-phase coefficient \(L^2\) space into
\(\mathcal Y_\epsilon\); its adjoint therefore acts on the
form dual with values in coefficient \(L^2\).
This is a strong physical form upper bound on the test range;
no such global upper bound is assigned to an arbitrary
high-fast input.

First prove (B.27) with \(\|u\|\) on the left. A normalized
violating sequence would have
\(F_\epsilon=(\mathscr H_\epsilon-z_\epsilon)u_\epsilon
=o(\epsilon)\) in \(\mathcal Y_\epsilon^*\), and both
observations tending to zero. The exact real form identity gives
\[
 \|u_\epsilon\|_{\mathcal Y_\epsilon}^2
       \le C+\|F_\epsilon\|_{\mathcal Y_\epsilon^*}
                    \|u_\epsilon\|_{\mathcal Y_\epsilon},
\]
so its form norm is uniformly bounded. The vanishing
\(w\)-observation gives scaled configuration tightness.

By (B.28), the actual current source
\(F_\epsilon[A_\epsilon u_\epsilon]\) is \(o(\epsilon)\).
The complete-band commutator identities extend from the physical
core by this very form bound. Their characteristic test requires
only \(o(1)\) and has the same justification. Thus the complete
measure argument again concentrates all norm at
\((G,\Xi)=(I/2,0)\) in the full triangle band.

For the finite-core step, the compact-phase adjoint of a test
column maps \(\mathcal Y_\epsilon^*\) into \(L^2\), by
(B.28) and duality. Its application to \(F_\epsilon\) is
therefore \(o(\epsilon)\). The annular cutoff terms and the
fixed-order actual-column error are exactly those paid in
(B.17). The auxiliary gap \(\delta\epsilon\) again implies
\(\|\mathcal T_\epsilon u_\epsilon\|\to1\), contradicting
its vanishing observation. This proves the \(L^2\) version.
Finally
\[
 \mathfrak q_\epsilon[u]-z\|u\|^2
       =\operatorname{Re}F[u]
       \le\|F\|_{\mathcal Y_\epsilon^*}
                                \|u\|_{\mathcal Y_\epsilon}
\]
and that \(L^2\) bound give (B.27) by a quadratic inequality.
All statements therefore apply on the closed form domain.

This is a quantitative stability estimate for an actual
candidate or a difference of candidates with a physical weak
matching defect. It does not identify \(\|w u\|\) with a
boundary trace or an outgoing amplitude, and it does not remove
the complete low-band return in (B.21). The residual scale and
both observations remain explicit.

[compact]: compact-core-concentration.md
[assembled]: assembled-escape.md
[high]: full-fast-remainder.md
