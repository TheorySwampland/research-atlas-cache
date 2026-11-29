# Assembled escape

Date: 2026-11-29. This note constructs an escape function that is
exactly a spectator function in each deep binary region and has
positive full kinetic form where the physical partitions meet.
The construction retains the regular three-body channel. It does
not use a spectral projection on the child Hamiltonian.

The actual charge-source and partition estimates are proved in
[actual exterior current][current]. The full-space angular input
is [unprojected angular current][angular]. The cutoff and charge
domain limits are treated in [escape current domain][domain].
The last section below assembles these inputs for the same actual
eigenfamily considered in [compact core concentration][core].
It excludes escape of its norm to scaled infinity, and therefore
upgrades that earlier compact statement to full norm concentration.

## An exact smooth maximum

Work first in the scalar Cartan configuration
\(Q=(x,y)\in\mathbb R^9\oplus\mathbb R^9\), with orthonormal
Jacobi normalization. For the three binary partitions write
\((x_r,y_r)\) for the corresponding orthogonal Jacobi rotations.
Put
\[
 \rho^2=|x|^2+|y|^2=|x_r|^2+|y_r|^2,
 \qquad q_r=|y_r|^2.
 \tag{G.1}
\]
For distinct roots the two short-axis projections obey
\[
 |x_r|^2+|x_t|^2\ge\frac12\rho^2,
 \qquad q_r+q_t\le\frac32\rho^2.
 \tag{G.2}
\]
Indeed their two unit vectors in Jacobi color space have scalar
product of absolute value \(1/2\), and the sum of their rank-one
projectors has smallest eigenvalue \(1/2\). Equation (G.2) holds
componentwise in physical space and hence after summation.

Choose \(0<\tau<1/8\), small enough to fit the fixed physical
binary tubes, and put \(a=1-\tau\). Choose a positive smoothing
width \(d\) sufficiently small that
\[
 a_-:=a\frac{1-d}{1+d}>\frac34,
 \qquad
 a_+:=a\frac{1+d}{1-d}<1.
 \tag{G.3}
\]
For example one may first take \(d<\tau/8\) and shrink it once
more if needed. Let \(\varpi_d\) be a smooth even probability
density, positive on \((-d,d)\), supported in \([-d,d]\).
For positive \(A,B\), define
\[
 M_d(A,B)=\int\max\{(1+t)A,(1-t)B\}\varpi_d(t)\,dt.
 \tag{G.4}
\]
This function is smooth, convex, nondecreasing in each argument,
and homogeneous of degree one. Smoothness follows either by
integrating at the single crossing
\(t=(B-A)/(A+B)\), or by the smooth convolution of the absolute
value in the equivalent perspective formula. The density is flat
at its support endpoints, so the formula joins smoothly to its
linear branches.

Writing \(M_A,M_B\) for its two first derivatives, one has
\[
 M_A,M_B\ge0,\qquad
 1-d\le M_A+M_B\le1+d.
 \tag{G.5}
\]
Moreover \(M_d\ge\max(A,B)\), by convexity of the maximum and
the zero mean of \(t\). Its branches are exact:
\[
 B\le\frac{1-d}{1+d}A\ \Longrightarrow\ M_d=A,
 \qquad
 B\ge\frac{1+d}{1-d}A\ \Longrightarrow\ M_d=B.
 \tag{G.6}
\]
If \(A\ge B\), the first branch wins for every \(t\ge0\), so
\[
                         M_A\ge\frac{1-d}{2}.
 \tag{G.7}
\]

Set \(q_0=a\rho^2\) and
\[
 \boxed{
 G(Q)=q_0+\sum_{r=1}^3\bigl(M_d(q_0,q_r)-q_0\bigr).
 }
 \tag{G.8}
\]
At most one summand differs from zero. Such a summand requires
\(q_r>a_-\rho^2\); two such inequalities contradict (G.2).
Consequently, near every nonzero point, \(G\) is either \(q_0\)
or one particular \(M_d(q_0,q_r)\). Each is convex as a
nondecreasing convex function of positive quadratic forms.
They glue smoothly by (G.6). Thus \(G\) is smooth away from zero,
convex, even, homogeneous of degree two, and obeys
\[
 a\rho^2\le G\le(1+d)\rho^2.
 \tag{G.9}
\]
Its square root \(\mathcal R=\sqrt G\) is a smooth norm away
from zero: the unit sublevel of \(G\) is convex and balanced,
and its gauge is exactly \(\sqrt G\).
The construction is invariant under physical rotations and the
permutations of the three roots.

In a deep binary region \(q_r\ge a_+\rho^2\),
\[
                  G=|y_r|^2,\qquad\mathcal R=|y_r|.
 \tag{G.10}
\]
In particular the escape vector has no child component there.
It cannot dilate a bound child at large spectator radius.

## The kinetic form at the partition

Define the quartic function
\[
                         g_0=\frac14G^2.
 \tag{G.11}
\]
On a transition where \(G=M_d(q_0,q_r)\), convexity gives
\[
 \begin{split}
 \operatorname{Hess}G
   &\ge2aM_A I+2M_B\Pi_{y_r},\\
 \operatorname{Hess}g_0
   &=\frac12\nabla G\otimes\nabla G
                         +\frac G2\operatorname{Hess}G\\
   &\ge G\bigl(aM_A I+M_B\Pi_{y_r}\bigr).
 \end{split}
 \tag{G.12}
\]
The full-radius branch has the same inequality with \(M_A=1\),
\(M_B=0\). All weights in a single-root transition depend only
on \(|x_r|^2,|y_r|^2\). They therefore commute with the separate
orbital angular Casimirs needed in [unprojected angular current][angular].
There are no small nonzero weights from the other roots.

A square partition with useful supports can be chosen explicitly.
Let \(\alpha\) be smooth, equal to zero for \(u\le1-2\tau\)
and to \(\pi/2\) for \(u\ge1-\tau=a\), flat at both endpoints.
Set
\[
 \theta_r=\sin\alpha(q_r/\rho^2),\qquad
 \theta_0^2=1-\sum_{r=1}^3\theta_r^2.
 \tag{G.13}
\]
The supports of the three nonzero binary terms are disjoint,
again by (G.2). Define \(\theta_0\) by the corresponding cosine
on each support and by one elsewhere. This is a smooth square
partition. On the support of every partition derivative,
\(q_r\le q_0\), so (G.7) pays the uniform lower bound
\[
 \boxed{
 \operatorname{Hess}g_0
       \ge\frac{a^2(1-d)}2\rho^2 I
       \quad\hbox{on the partition neck.}
 }
 \tag{G.14}
\]
There the short Jacobi radius is between fixed positive multiples
of \(\sqrt\tau\rho\); the other two roots are comparable to
\(\rho\). Thus the neck lies in a compact normalized regular
three-body region covered by the actual nested extraction estimates.

The transition between \(G\) and the pure spectator function
also stays in this regular region. Indeed \(G\ne q_r\) requires
\(q_r<a_+\rho^2\), and hence
\(|x_r|^2>(1-a_+)\rho^2\). After restricting to the binary tube
the upper short-to-long ratio is also fixed. This is why a
correction of the spectator generator is needed only where the
actual child scalar extraction is available.

## A regularization with a complete vector field

For \(s>0\), put
\[
 \Gamma_s'(R)=\frac{R^3}{(1+sR)^2},\qquad
 \Gamma_s(0)=0,\qquad
 g_s(Q)=\Gamma_s(\mathcal R(Q)),\qquad
 \omega_s(Q)=(1+s\mathcal R(Q))^{-2}.
 \tag{G.15}
\]
The convexity of the norm \(\mathcal R\) gives
\[
 \boxed{
 \frac{\omega_s}{3}\operatorname{Hess}g_0
 \le\operatorname{Hess}g_s
 \le\omega_s\operatorname{Hess}g_0 .
 }
 \tag{G.16}
\]
To check the constants, decompose each Hessian into its radial
\(d\mathcal R\otimes d\mathcal R\) term and its nonnegative
\(\operatorname{Hess}\mathcal R\) term, and use
\[
 \Gamma_s''(R)=\frac{R^2(3+sR)}{(1+sR)^3},\quad
 \Gamma_s'''(R)=\frac{6R}{(1+sR)^4},\quad
 \Gamma_s''''(R)=\frac{6(1-3sR)}{(1+sR)^5}.
 \tag{G.17}
\]
These identities and homogeneity of \(\mathcal R\) also show,
uniformly in \(s>0\),
\[
                   |\Delta^2 g_s|\le C\omega_s.
 \tag{G.18}
\]
For example every fourth derivative is bounded by a sum of
\(|\Gamma_s^{(m)}(\mathcal R)|\mathcal R^{m-4}\), \(1\le m\le4\),
each bounded by a fixed multiple of \(\omega_s\).

After a fixed inner cutoff, \(\nabla g_s\) has at most linear
growth and bounded first derivative for each fixed \(s>0\).
Its ordinary vector field is complete. The assembled physical
operator also contains fast projections; no assertion that it
generates this ordinary flow is needed. Its weak-current domain
is instead obtained by the actual outer-cutoff argument in
[escape current domain][domain].

For \(p=-i\epsilon\nabla_Q\) and
\(A_s=(\nabla g_s\cdot p+p\cdot\nabla g_s)/2\), the exact free
current on compact tests is
\[
 \frac{i}{\epsilon}\left[\frac{p^2}{2},A_s\right]
   =p^t(\operatorname{Hess}g_s)p
                              -\frac{\epsilon^2}{4}\Delta^2g_s.
 \tag{G.19}
\]
Equations (G.14)--(G.18) retain a full weighted gradient on the
neck, a spectator gradient in every binary region, and only a
bounded \(O(\epsilon^2\omega_s)\) zero-order correction.

## Compatibility of the actual scalar current

The scalar model generator is the same \(A_s\) on every regular
overlap. It need not commute with the conic partition.
For any smooth square partition and any symmetric first-order
operator,
\[
                         \sum_j\theta_j A_s\theta_j=A_s.
 \tag{G.20}
\]
For the free current in (G.19), its exact IMS identity is
\[
 \begin{split}
 \sum_j\langle\theta_jf,C_s\theta_jf\rangle
  &=\langle f,C_sf\rangle\\
  &\quad+\epsilon^2\int\sum_j
   (\nabla\theta_j)^t\operatorname{Hess}g_s
                  (\nabla\theta_j)|f|^2,
 \qquad C_s=\frac{i}{\epsilon}[p^2/2,A_s].
 \end{split}
 \tag{G.21}
\]
The last multiplier is bounded by \(C\epsilon^2\omega_s\),
because \(\nabla\theta_j=O(\rho^{-1})\).
Thus all leading common scalar transport is accounted for,
including the terms arising from \([A_s,\theta_j]\ne0\).

In binary chart \(r\), let \(T_r\) be the actual isometric
child scalar embedding. In the flat child-times-spectator
coefficient space it is independent of \(y_r\). Let \(A_{y_r,s}\)
be the spectator generator obtained from (G.15) with
\(\mathcal R=|y_r|\). The compatible binary expression is
\[
 \mathcal A_{r,s}=A_{y_r,s}
              +T_r(A_s-A_{y_r,s})T_r^*.
 \tag{G.22}
\]
The difference is supported, within the binary chart, in the
regular overlap identified after (G.14). On a buffered child
exterior where the embedding is defined, use the exact split
\(f=T_rf_0+g_2\), \(T_r^*g_2=0\),
\[
                \mathcal A_{r,s}f=T_rA_sf_0+A_{y_r,s}g_2.
 \tag{G.23}
\]
Its actual weak current is evaluated as a spectator current plus
a nested scalar current, using their two actual charge equations.
One must not commute an uncontrolled slow derivative through the
inner complementary source. This two-current realization and all
remaining complementary terms are paid in [actual exterior current][current].

This is not an extension of the child scalar embedding through the
child origin. For the global positivity estimate choose a smooth
child-only square partition \(\chi_2^2+\chi_{\rm in}^2=1\), with
\(\chi_2=1\) on every support of the correction in (G.22) and
\(\chi_2=0\) before a buffered child exterior boundary.
The transition can be placed at a fixed small multiple of the
physical exterior onset \(r_*\). It obeys
\[
 |d\chi_2|+|d\chi_{\rm in}|\le C r_*^{-1},\qquad
 [A_{y_r,s},\chi_2]=[A_{y_r,s},\chi_{\rm in}]=0.
 \tag{G.24}
\]
The spectator current form therefore splits exactly. On
\(\chi_2 f\), the child projection and its complement have the
actual form domain; on \(\chi_{\rm in}f\), use the complete
binary angular inequality directly. The child-energy form incurs
only the retained IMS cost \(Cr_*^{-2}\|f\|^2\).
This is a split of the already obtained positive comparison
form. It introduces no separately postulated charge equation
for \(\chi_2 f\), \(\chi_{\rm in}f\), or the child complement.

## The actual exterior inequality

Let the original physical eigenfamily obey
\[
 \begin{gathered}
 \|\Psi_k\|=1,\qquad H_3\Psi_k=E_k\Psi_k,\qquad
 \lambda_k=(k,k,0,0),\\
 L=(k/j)^{2/3},\qquad \epsilon=L^{-3/2},\qquad
 j=\frac{\sqrt3}{2},\qquad z_k=E_k/L\longrightarrow E_0=\frac92.
 \end{gathered}
 \tag{G.25}
\]
Keep all physical discrete conditions of the original field.
Use the finite normalized-charge orbit determined by that field,
and average its current identities. A charge image is not
presumed to remain in the original ordinary type. The bounded
shift of its second row, proved in [unprojected angular current][angular],
is sufficient for every angular inequality used below.

Choose a fixed \(R_0\) large enough that \(r_*=LR_0\ge C(E_k+1)\)
for all large \(k\), and so that all enlarged inner annuli in
\(X/L\) are disjoint from the well orbit. Apply the actual
geometric partition, fast embeddings, and the physical operator
in (G.22), with an inner exterior cutoff. Include the regular
three-body scalar coefficient. In physical variables the
regularization parameter is \(\sigma=s/L\):
\[
 g^{\rm phys}_{\sigma}(Q)=L^4g_s(Q/L),\qquad
 \frac{i}{\epsilon}[H_3/L,A_s^{\rm scaled}]
                 =L^{-3}i[H_3,A^{\rm phys}_{\sigma}].
 \tag{G.26}
\]
All comparisons of errors and positive terms use this same
factor \(L^{-3}\).

Let \(\mathcal M_{k,s}\) be the sum of the retained coefficient
norms, averaged over the finite charge orbit and weighted by
\((1+s|y|/L)^{-2}\) in binary complements and by
\((1+s\mathcal R)^{-2}\) in scalar coefficients. Include the
child-only split (G.24). At \(s=0\), orthogonality and the square
partitions identify it with the complete retained exterior
mass. No internal eigenspace or polarization is selected.

Here is the estimate needed for the limit. For each fixed
\(\eta>0\), for all sufficiently large \(k\), the exact actual
current gives
\[
 \boxed{
 c j^2\mathcal M_{k,s}+c'\mathcal T_{k,s}
 \le C\eta(z_k+L^{-1})
       +C_\eta\epsilon^2+\mathcal I_{k,R_0},
 \qquad s>0.
 }
 \tag{G.27}
\]
The constants \(c,c'>0\) are fixed by the geometry, not by
\(s,k,\eta\). The nonnegative \(\mathcal T_{k,s}\) consists
of the reserved spectator and scalar kinetic forms. The inner
boundary bound satisfies
\[
                  \mathcal I_{k,R_0}\longrightarrow0
                  \quad\hbox{for each fixed }R_0.
 \tag{G.28}
\]

For completeness, the four estimates producing (G.27) have
different roles.

1. The whole-child inequality (U.18) of
   [unprojected angular current][angular] gives a fixed positive
   mass term and reserves radial and angular kinetic energy.
   Its only child-energy loss is
   \(-\eta q_{H_2/L}\) on the actual binary pieces. The full
   graph bound, including (G.24) and the reconstructed child
   complement, bounds their sum by \(C(z_k+L^{-1})\).
   For fixed \(\eta\), its corrections \(O(k^{-1})\) and
   \(O(\eta^{-3}k^{-2})\) are absorbed into the mass term.
2. The scalar estimate (U.32) uses the full Cartan Clifford
   module and both ordinary and partial orbital angular
   Casimirs. It gives a fixed multiple of \(j^2\) times
   the scalar mass, while reserving half of the Hessian form.
   Equation (G.14) supplies the full gradient needed on the
   partition neck. No child-direction positivity is claimed
   on a pure spectator branch.
3. Equations (AC.16), (AC.28) of
   [actual exterior current][current] bound the complete
   bulk source and matched Hamiltonian neck by an arbitrarily
   small fraction of those reserved forms and
   \(C_\eta L^{-3}\sum_r(1+E_k/r)b_r^2\).
   The actual annular budget has uniformly bounded sum when
   \(r\ge r_*\). The common scalar partition term is exactly
   (G.21), with the same \(O(\epsilon^2)\) bound.
4. The compact inner annulus is not discarded. Equations
   (D.11)--(D.17) of [escape current domain][domain] use the
   previously proved compact concentration, exact eigen-IMS,
   and the charge product rule to show that its scaled mass
   and form graph vanish for every member of the actual
   charge orbit. They give precisely (G.28).

The symbol \(\eta\) in the first item is the child-energy
trade parameter. The small Young parameters in the third item
are chosen separately to consume less than the reserved kinetic
fractions. Thus taking the former parameter to zero does not
remove the kinetic terms required for the actual errors.

## Limit and full well concentration

The physical weak-current identity is first evaluated with a
compact outer cutoff. At fixed \(L,s>0\), remove that cutoff
using the strong unweighted extraction graph sum. Then let
\(s\downarrow0\). The coefficients in (G.16)--(G.18) and
all signed error bounds are uniform for this second limit;
Fatou's lemma gives from (G.27)
\[
 c j^2\mathcal M_{k,0}
 \le C\eta(z_k+L^{-1})
                +C_\eta\epsilon^2+\mathcal I_{k,R_0}.
 \tag{G.29}
\]
No cubic moment of the original field was assumed to perform
these operations. Their actual domain proof is
[escape current domain][domain].

The physical exterior is detected by these coefficients.
The actual complementary reconstruction, including the regular
three-body chart, has norm loss
\(O(r_*^{-3})\). The noncommuting conic region has norm loss
\(O((E_k+1)r_*^{-4})\), by its quartic potential and actual
eigen-IMS. Thus, with fixed geometric changes in the inner radius
if needed, the mean physical exterior mass is at most
\[
 C\mathcal M_{k,0}
     +C\bigl(r_*^{-3}+(E_k+1)r_*^{-4}\bigr).
 \tag{G.30}
\]
One can also use the weaker all-form loss
\(C(E_k+1)/r_*\) and subsequently take \(R_0\) to infinity.
Both estimates concern actual localized fields, not their
Schur minimizers. Each charge-orbit member has the same
detection estimate; averaging their local masses does not
identify those masses with the original field's local mass.
The finite average does, however, contain the original field
with a fixed positive coefficient.

For each fixed \(\eta>0\), send \(k\to\infty\) in
(G.29)--(G.30), and then send \(\eta\downarrow0\).
The physical exterior mass tends to zero for a sufficiently
large fixed scaled exterior onset. Compact core concentration
already removes every fixed compact region away from the well.
Combining them proves
\[
 \boxed{
 \text{For every open neighborhood }U\supset\mathcal W,
 \qquad
 \|\mathbf1_{\{X/L\notin U\}}\Psi_k\|
                         \longrightarrow0.
 }
 \tag{G.31}
\]
The possible escape of all or part of the norm to scaled
infinity is therefore excluded in the regime (G.25).
The conclusion makes no choice of an internal polarization
at \(\mathcal W\); the complete \(T_{111}\) fiber remains.

If in addition \(z_k\le E_0+C\epsilon\), the same-field
finite-normal localization (C.27)--(C.28) of
[compact core concentration][core] now has full leading norm:
\[
 \boxed{
 \|P_{\rm low}f_k^{[A]}\|\longrightarrow1,
 \qquad
 \|(1-P_{\rm low})f_k^{[A]}\|=O(\epsilon^{A-1})
 }
 \tag{G.32}
\]
for every prescribed fixed order \(A\), with the associated
finite-order auxiliary well operator. The first assertion uses
the actual leading isometry and (G.31); the second remains its
polynomial spectral localization estimate. Uniform finite rank
refers to the reduced multiplicity space, with the whole growing
magnetic factor retained.

In particular, along any such actual eigenfamily, the core/global
norm ratio is bounded below for all sufficiently large \(k\).
The previously proved absolute high-fast boundary-return bound
can be compared to this same core norm without a remaining
mass-escape alternative.

## The finite core determines a same-energy eigenfield

Fix a two-sided scaled well window
\(E_k/L\in[E_0-C_-\epsilon,E_0+C_+\epsilon]\), with fixed
constants, and a finite column order \(A>2\).
The construction of the actual column, buffered well cutoffs,
auxiliary operator, and \(P_{\rm low}\) can be fixed for this
whole window. Define the linear core map
\[
                 \mathcal T_k\Psi=P_{\rm low}f_k^{[A]}.
 \tag{G.33}
\]
For all sufficiently large \(k\), on each actual eigenspace in
this window,
\[
 \boxed{
 \|\mathcal T_k\Psi\|\ge\frac12\|\Psi\|,
 \qquad
 \ker\bigl(\mathcal T_k|_{\ker(H_3-E_k)}\bigr)=\{0\}.
 }
 \tag{G.34}
\]
Otherwise a sequence of normalized violating eigenvectors would
satisfy (G.25) and the energy-excess condition, contradicting
(G.32). The numerical fraction is arbitrary below one; it is
only a convenient uniform choice.

Thus two same-energy global \(L^2\) solutions satisfying the
actual full matching equations and having the same complete
finite core must coincide. The dimension of each eigenspace
in the reduced multiplicity space is bounded by the fixed
auxiliary core rank. The full magnetic factor remains present.

This statement applies to each same-energy eigenspace. It does
not assert a lower bound on arbitrary linear combinations of
eigenvectors of different energies. It also does not construct
an extension for an arbitrary core vector, calculate the
incoming low-band data as a function of that vector, or prove
that the all-open-channel outgoing amplitude is nonzero.
It excludes an independent zero-core global eigenfield;
the actual coherent outgoing kernel is still to be determined.

## Scope

This is an actual full-norm concentration theorem for the specified
rectangular high-parent, near-well-energy regime. It does not show
that all possible unbounded positive point spectra enter that
regime. Without the \(O(\epsilon)\) excess condition it does not
bound the normal excitation number.

The remaining outgoing problem is still the same physical one:
compare the actual complete low-band boundary relation with the
forbidden crossing transports at precision relative to the
tunneling amplitude, and determine the coherent all-open-channel
kernel. Neither (G.31) nor (G.32) is an outgoing amplitude,
a limiting-absorption theorem, or a positive-point upper bound.

[current]: actual-exterior-current.md
[angular]: unprojected-angular-current.md
[domain]: escape-current-domain.md
[core]: compact-core-concentration.md
