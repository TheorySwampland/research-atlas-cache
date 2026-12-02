# Free-field crossing: a finite null certificate

## Outcome

The third step produces an exact finite certificate for the free-field
benchmark. An external Laplacian gives a prepared vector whose norm
vanishes for the ordinary free scalar. Its overlap with an internal
primary is a known quadratic polynomial times the original pair overlap.
Consequently a two-vector positive Gram constraint, using four-point
derivatives through order four, forces the spin-two primary weight seen
by `phi x phi` to be supported at dimension three. At the trial dimension
\(7/2\), that weight is exactly zero.

This is the familiar free scalar shortening mechanism expressed in a
finite form suitable for the proposed crossing relaxation. The
contribution of the tensor-inspired viewpoint is a concrete chain:

\[
\text{controlled prepared map}
\longrightarrow\text{external null or small-norm direction}
\longrightarrow\text{finite positive Gram constraint}
\longrightarrow\text{internal primary-weight bound}.
\]

The same step also clarifies why the earlier finite moment matrix was
insufficient. It admits a spurious positive atom even on exact free
moments. A crossing constraint can normalize that relaxation without
forcing the atom to disappear. The extra null row removes it exactly.
Both the crossed ordinary-free odd primary and an independent
generalized-free positive control survive the new constraint.

The direct radial tail now covers the crossing geometry, beyond the
radius covered by the earlier global Gaussian sewing construction.
A conditional norm estimate makes a finite crossing relaxation compact.
These results do not yet give an interacting Ising exclusion. The
remaining transfer input is a uniform bound on a specific bilocal
descendant norm. Full proofs and exact checks are linked below;
[reference.md](../reference.md) distinguishes established ingredients
from the calculations in this attempt.

## The external-null certificate

Use the unit-normalized scalar primaries \(O_a,O_b\), with external
dimension sum \(s=\Delta_a+\Delta_b\), and the normalized radial pair

\[
\Psi_{ab}(x,y)=(2r)^sO_a(x+y)O_b(x-y)\Omega-\delta_{ab}\Omega,
\qquad r=|y|.
\]

Apply a coordinate Laplacian to the first field before multiplying by
its normalization:

\[
\Xi^{(a)}_{ab}=r^2(2r)^s
[\partial^2O_a(x+y)]O_b(x-y)\Omega.
\]

The vacuum component is \(\delta_{ab}s(s-1)/4\). After subtracting it,
the defect is the following genuine second-order coordinate jet:

\[
\boxed{\widehat\Xi^{(a)}_{ab}
=\left[\frac{r^2}{4}(\partial_x+\partial_y)^2
-\frac{s}{2}y\cdot(\partial_x+\partial_y)+\frac{s(s-1)}4\right]
\Psi_{ab}.}
\]

Normalization and midpoint derivatives are part of this formula. In
particular, computing its norm requires the full radial adjoint and
independent bra and ket derivatives. A descendant cannot be treated as
an unrelated primary of dimension \(\Delta_a+2\).

For an internal primary, its bra annihilates physical translations since
\(P_\mu^\dagger=K_\mu\). Its pair amplitude is therefore independent
of the midpoint and has radial-angular dependence \(r^\Delta Y_j(n)\).
The three-dimensional harmonic identity gives

\[
\boxed{\Pi_{\Delta,j}^{\rm prim}\widehat\Xi_{ab}
=c_s(\Delta,j)\Pi_{\Delta,j}^{\rm prim}\Psi_{ab},
\quad
c_s(\Delta,j)=\frac{(\Delta-s)(\Delta-s+1)-j(j+1)}4.}
\]

The primary projection is used in this proof; no approximate projector
is needed to construct the Gram. If \(w\) is the prepared mass of an
actual primary atom, positivity of the complementary state gives

\[
\boxed{
\begin{pmatrix}
\|\Psi\|^2&\langle\Psi,\widehat\Xi\rangle\\
\langle\widehat\Xi,\Psi\rangle&\|\widehat\Xi\|^2
\end{pmatrix}
-w\binom{1}{c_s}(1,c_s)\succeq0.}
\]

The bottom diagonal alone implies
\(w c_s^2\le\|\widehat\Xi\|^2\). For the ordinary free scalar,
\(\Delta_\phi=1/2\) and \(\partial^2\phi=0\), so

\[
\widehat\Xi_{\phi\phi}=0,\qquad
c_1(\Delta,2)=\frac{(\Delta-3)(\Delta+2)}4.
\]

Unitary spin-two primaries have \(\Delta\ge3\). Thus the
\(\phi\phi\)-coupled primary weight vanishes away from \(\Delta=3\).
At \(\Delta=7/2\), the exact inequality reads

\[
\frac{121}{256}w\le0.
\]

For the mixed even atom matrix on the pair columns
\((\phi\phi,\epsilon\epsilon)\), append the defect only to the
\(\phi\phi\) column. The zero diagonal forces its corresponding atom
diagonal to vanish; atom positivity then kills the off-diagonal entry.
It leaves an \(\epsilon\epsilon\)-only atom unrestricted by this null
row. In particular, the known dimension-four four-particle primary with
residue \((1024/3)e_\epsilon e_\epsilon^{\mathsf T}\) is retained.

For identical pairs the symmetrized defect has the same primary
coefficient and no larger norm:

\[
\widehat\Xi_+
=\frac14\left[r^2P^2+(D-2\delta)(D-2\delta+1)-J^2\right]\Psi_\delta.
\]

The \(r^2P^2\) term can be dropped only after primary projection. Dropping
it in the full-state Gram gives a false result: at free \(r=1/2\), the
energy-three scalar alone contributes \(3/32\) to the incorrect norm,
while the correct defect norm is exactly zero. This supplies a second
regression against premature restriction of differential operators,
complementing the earlier incorrect frozen-slice \(Q^2\) example.

The complete derivation is in
[external-null.md](../work/external-null.md).

## Positive control and near-free transfer

The coefficient depends on the actual external dimension sum. For the
crossed free \(\phi\epsilon\) pair, \(s=3/2\), and

\[
c_{3/2}(7/2,2)=0.
\]

Thus differentiating its free \(\phi\) slot gives a null state without
excluding its genuine odd spin-two primary at \(7/2\), whose radial
residue is \(256/5\). The independent generalized-free scalar with
\(\delta=3/4\) has the same external dimension sum and retains its
leading spin-two primary with residue \(336/5\). Reusing the free
\(\phi\phi\) coefficient \(11/16\) in either channel would be wrong.

The generalized-free defect can be computed exactly. Put \(q=r^2\) and
\(\chi_\delta=2\delta(2\delta-1)\). Independent Laplacians of the radial
one-particle kernel give

\[
\begin{aligned}
\|\widehat\Xi\|^2
=(4q)^{2\delta}q^2\bigg[
&\frac{\chi_\delta[6+4(2\delta-1)q+\chi_\delta q^2]}
{(1-q)^{4\delta+4}}\\
&+\frac{\chi_\delta^2q^2}{(1+q)^{4\delta+4}}
\bigg].
\end{aligned}
\]

At \(\delta=3/4,r=1/2\), the one-sided and symmetrized norms are,
respectively,

\[
\frac{130963744}{56953125},\qquad
\frac{67503392}{56953125}.
\]

Subtracting the actual primary mass \(21/40\) from the two-state Gram
leaves a positive definite matrix in both cases. This is a quantitative
positive test, not merely a zero of the coefficient polynomial.

For an identical external scalar of dimension
\(\delta=1/2+\varepsilon\), any unitary candidate obeys the
representation identity

\[
\|P^2|O_\delta\rangle\|^2=12\delta(2\delta-1).
\]

For \(0\le\varepsilon\le\gamma/4\), the primary coefficient satisfies
\(c_{2\delta}(\Delta,2)\ge5\gamma/8\) on \(\Delta\ge3+\gamma\).
Consequently, at the selected preparation radius,

\[
\boxed{
\mu_{{\rm prim},2}([3+\gamma,\infty))
\le\frac{64}{25\gamma^2}\|\widehat\Xi\|^2.}
\]

The missing interacting input is now precise. The small norm of a
single-field descendant does not alone bound its product with another
field. Let \(\mathcal S_{r,\tau}\) be the separated bilocal evaluation
map after radial damping of each input. A uniform product-direction
bound \(M\), restored with the known damping factors, would imply

\[
\|\widehat\Xi\|^2
\le6\chi_\delta\,r^4(2r)^{4\delta}
M^2e^{2\tau(2\delta+2)}.
\]

That yields an \(O(\varepsilon/\gamma^2)\) primary mass estimate.
It suffices to control this descendant direction; a bounded global
Hilbert-tensor multiplication operator is stronger than necessary.
Alternatively, crossing can directly bound the relevant four-point
defect norm. The generalized-free formula verifies the directional
behavior, but cannot be substituted for interacting Ising data or the
composite \(\epsilon\) four-point function.

## What the smaller crossing matrix can establish

The first primary-sensitive basis uses commuting observables
\(D,Q=\sum_\mu P_\mu K_\mu\ge0,J^2\). A spin-two primary has joint
value \((\Delta_*,0,6)\). At the crossing radius
\(r_*=\sqrt2-1\), set

\[
c_*=-3+\frac{9\sqrt2}{4},\quad
\mathcal R=Q-c_*D,\quad
p=(1,D,\mathcal R,J^2).
\]

Define four moments

\[
M=\|\Psi\|^2,\quad Y=\langle J^2\rangle,\quad
Z=\langle D^2\rangle,\quad T=\langle(J^2)^2\rangle,
\quad n=\delta(M+1).
\]

Actual Ward derivatives and the first two reduced crossing derivatives
reduce the Gram to the affine matrix

\[
H=\begin{pmatrix}
M&\sqrt2n&0&Y\\
\sqrt2n&Z&3\sqrt2n/8&B\\
0&3\sqrt2n/8&15n/16+Y/2+3Z/4&3n/2+Y/2\\
Y&B&3n/2+Y/2&T
\end{pmatrix},
\]

\[
B=\sqrt2\left[\frac Z2+\left(\delta+\frac12\right)Y
-\left(\delta-\frac14\right)n\right].
\]

The atom vector is \(v_*=(1,\Delta_*,-c_*\Delta_*,6)^{\mathsf T}\).
The literal small relaxation consists of

\[
H-wv_*v_*^{\mathsf T}\succeq0,\qquad w\ge0,
\]

and the residual support localizer

\[
\sqrt2 n-gM-(\Delta_*-g)w\ge0.
\]

Assume the declared channel support \(g>a=\sqrt2\delta\) and
\(\Delta_*\ge\max\{g,3\}\). Writing the localizer as \(L_{\rm res}\),
the exact dual identity is

\[
a-(\Delta_*-a)w=L_{\rm res}+(g-a)(M-w)\ge0.
\]

This gives an upper bound \(a/(\Delta_*-a)\). A Schur-complement
construction with higher moments tending to infinity proves that it is
the exact supremum of this specified small cone. It is not attained.
At free parameters \(\delta=1/2,g=1,\Delta_*=7/2\), the supremum is

\[
\frac{2+7\sqrt2}{47}.
\]

Even the exact free moment values
\((M,Y,Z,T)=(3/2,3/4,21/8,6)\) leave a feasible spurious atom
\(w=1/100\). Exact residual principal minors and the residual gap
localizer are positive. This is a finite-relaxation artifact, not an
actual primary of the free field. The external-null row above removes
it. Imposing only an undifferentiated harmonicity identity on the reduced
jet does not reproduce the full null Gram constraint.

A stronger finite relaxation can stop the divergent-moment sequence.
Under the same gap assumption, the outer-radius crossing estimate below
gives

\[
K(1/\sqrt2)\le C_{\delta,g}
=2^{6\delta}\left[1+r_*^{2g}\frac a{g-a}\right]-1.
\]

At \(\beta_*=\log((3+2\sqrt2)/2)>1\), radial evolution identifies this
with an exponential moment at \(r_*\). It follows that

\[
Z\le\frac47C_{\delta,g},\quad
Y\le Z+a(M+1),\quad T\le52C_{\delta,g}.
\]

Add these inequalities explicitly to the small cone. Its four moment
variables then lie in a compact feasible set. With

\[
B_{\delta,g}=
\left(\frac{15\delta}{16}+\frac a2\right)\frac g{g-a}
+\frac57C_{\delta,g},\qquad
\kappa=\frac{(g-a)c_*^2\Delta_*^2}{B_{\delta,g}},
\]

the residual \((1,\mathcal R)\) principal minor gives the stricter bound

\[
\boxed{w\le
\frac{2a}{\Delta_*-a+\sqrt{(\Delta_*-a)^2+4\kappa a}}
<\frac a{\Delta_*-a}.}
\]

This is an explicit primary-sensitive improvement valid for the stated
candidate class; it is not asserted to be the optimum of the strengthened
SDP. The free null certificate is stronger still. The complete matrix,
false atom, supremum proof and norm cap are in
[crossing-jet.md](../work/crossing-jet.md).

## Normalization and the actual crossing frame

There are two separate obstructions to a naive finite implementation.
First, fixed external two-point normalization does not by itself fix a
unique vacuum in a relaxation. An exact reflection-positive example is
obtained by multiplying every external field by a shared independent
random amplitude \(A\), where

\[
A=\sqrt t\ \text{with probability }1/t,
\qquad A=0\ \text{otherwise},\qquad t\ge1.
\]

Then \(\mathbb E A^2=1\), \(\mathbb E A^4=t\), so four-point data scale
while the two-point function stays fixed. The additional state
\((A^2-1)\Omega\) has zero energy and is orthogonal to the chosen vacuum.
The finite atom objective can be unbounded along this ray. This
counterexample is positive on the full auxiliary Hilbert space, not just
at a few sampled positions. A positive nonvacuum support localizer
excludes this model, though finitely many such localizers need not remove
every recession direction.

Second, the actual crossing point lies outside the earlier globally
bounded Gaussian local-preparation bridge. In balanced collinear radial
coordinates,

\[
z(r)=\frac{4r^2}{(1+r^2)^2},\qquad
T(r)=\frac{1-r}{1+r},\qquad z(T(r))=1-z(r).
\]

The selfdual radius is \(r_*=\sqrt2-1>1/3\). The global Gaussian bridge
requires \(r<1/3\), and unequal damping still gives that restriction.
Its finite conformal realization, including Jacobian and mixed external
weights, is worked out in
[crossing-frame.md](../work/crossing-frame.md). Mixed even correlators
cross to the ordered odd pair block; using only the two identical-pair
blocks would omit required data.

For identical external dimension \(\delta\), the first derivative of
crossing at \(r_*\) gives

\[
\langle D\rangle=\sqrt2\delta(1+\|\Psi\|^2).
\]

If all nonvacuum energies in this pair obey \(D\ge g>\sqrt2\delta\),
then

\[
\|\Psi(r_*)\|^2\le
\frac{\sqrt2\delta}{g-\sqrt2\delta}.
\]

Dilation support transports this bound to the smaller radius
\(r_*^2\); crossing transports it to \(1/\sqrt2\), yielding the
outer-radius constant used above. The finite retained configurations
\(r_*,r_*^2,1/\sqrt2\) are closed under the stated radius involution.
A finite cross-radius Gram can be enlarged with its necessary partners,
but arbitrary repeated channel closure is not assumed finite.

The gap is a declared hypothesis. Scalar unitarity alone does not give
\(g>\sqrt2\delta\). The free \(\phi\phi\) pair satisfies it with
\(g=1\); the free \(\epsilon\epsilon\) pair with the same gap does not.
The scalar estimate must not be advertised as a uniform mixed-Ising norm
bound without the missing channel input. The auxiliary-vacuum model and
a separate two-radius normalization certificate are detailed in
[vacuum-normalization.md](../work/vacuum-normalization.md).

## Direct radial tail and the crossed odd sector

The appropriate replacement for the restrictive global bridge is the
exact covariance of the prepared image:

\[
e^{sD}\Psi(r)=\Psi(e^sr).
\]

For \(r<R<1\), this gives a finite exponential moment at the original
radius. The same identity holds for the normalized external defect,
including its \(r^2\) factor and vacuum subtraction. Thus the augmented
column map containing the moment vectors and defect vectors satisfies

\[
\boxed{0\preceq H_{\rm aug}(r)-H_{{\rm aug},L}(r)
\preceq (r/R)^{2L}H_{\rm aug}(R).}
\]

No commutation of the defect with \(D\) is claimed; its prepared vector
scales covariantly. When the full outer augmented Gram is retained, no
polynomial prefactor is needed. A primary atom rescales within the same
channel as \(W_R=(R/r)^{2\Delta}W_r\). At finite cutoff the positive
upper completion must be added before imposing an exclusion LMI.

For the eight-column even free basis, one can instead bound the
polynomial moments using the exact energy coefficients. At cutoff
\(L=32\), rational arithmetic gives operator tail bounds below
\(3\times10^{-14}\) at \(r_*\), and below \(6\times10^{-9}\) at
\(r=1/2\). The crossing bound uses the rational enclosure
\(r_*^2<7/40\); it is not a floating-point convergence guess.

The required odd block can also be computed exactly. With

\[
s=\frac{4q}{1+q^2-2qc},\qquad
 t=\frac{4q}{1+q^2+2qc},
\]

the normalized ordered-pair Gram is

\[
K_{\rm odd}=\begin{pmatrix}d&o\\o&d\end{pmatrix},\qquad
d=\sqrt s(2+s+2t),\quad o=\sqrt t(2+t+2s).
\]

For unequal external dimensions the Ward operator acquires the term
\(2(\Delta_a-\Delta_b)y\). Its sign and its contribution to the
\(Q^2\) Gram are independently checked. At spin two and energy
\(7/2\), the odd residue decomposes as

\[
\frac{232}{3}=\frac{392}{15}+\frac{256}{5},
\]

where the first term on the right is descendant weight and the second
is genuine primary weight. This is precisely the crossed state that
must survive the even free null certificate. Kernel, tail and odd-sector
proofs are in [direct-radial-tail.md](../work/direct-radial-tail.md).

## Relation to the earlier tensor construction

The earlier Gaussian calculation remains useful, with its scope now
clearer. For one Hermite mode, the compensated product map
\(B_r(f\otimes g)=(r^Nf)(r^Ng)\) is a bounded linear Hilbert-tensor map
exactly for \(r^2\le1/3\). Its positive sewing form is \(B_r^*B_r\),
obtained by applying a half-inverse radial metric to each prepared
output. The inverse metric need not be bounded on the entire space.

For the full free scalar mode algebra, the corresponding sharp
threshold is \(\tau\ge\log3\). A corrected Gaussian tree with \(m\)
external legs has a finite global norm in the strict domain
\(\tau>\log(m-1)\); fixed-damping finite approximations satisfy
\(\log R_\varepsilon=O((\log(1/\varepsilon))^{2/3})\).
Those statements concern the Gaussian mode algebra and do not imply
arbitrary spacetime OPE or loop convergence.

The present continuation identifies the smaller analytic requirement
needed for crossing: control the selected radial preparations and their
relevant descendant directions. A global product operator can fail to
cover the desired geometry while the finite prepared image still has
exact exponential tails. The external-null certificate then converts
norm information into primary selection directly. Detailed earlier
proofs remain in [bounded-sewing.md](../work/bounded-sewing.md),
[gaussian-tree.md](../work/gaussian-tree.md),
[primary-jet.md](../work/primary-jet.md), and
[radial-tail-completion.md](../work/radial-tail-completion.md).

## Conformal-algebra control of the external defect

The symmetrized defect is a finite conformal-generator probe,
\[
\widehat\Xi_+
=\frac14[r^2P^2+(D-2\delta)(D-2\delta+1)-J^2]\Psi_\delta.
\]
The unitary representation bounds imply
\[
\|\widehat\Xi_+\|^2\le\int p_{\rm def}(E)d\mu_\Psi(E),\qquad
p_{\rm def}(E)=\frac{256E^4+1408E^3+2928E^2+2704E+955}{128}.
\]
The \(P^2\) term raises radial energy by exactly two. Under the
existing crossing support hypothesis \(g>\sqrt2\delta\), the ordinary
pair-state outer norm therefore supplies both a candidate-uniform
defect norm bound and the positive tail completion
\[
0\preceq H_{\rm aug}-H_{{\rm aug},L}
\preceq2C_{\delta,g}
\operatorname{diag}\left(e^{-\beta L},
p_{\rm def}(L-2)e^{-\beta(L-2)}\right),\quad L\ge6.
\]
The outer defect Gram is no longer an independent input. The full
derivation and exact controls are in
[conformal-descendant-bound.md](../work/conformal-descendant-bound.md).

This is a finite norm/tail result, not a near-free estimate:
the right-hand side does not scale as \(\delta-\tfrac12\). The
\(\sigma\times\sigma\) support gap remains an explicit assumption.

## Exact trace-ideal kernel and GFF sewing

The scalar module's radial coherent kernel has the Gegenbauer expansion
\[
(1-2tc+t^2)^{-\delta}
=\sum_{N\ge0}t^NC_N^\delta(c).
\]
The exact Gegenbauer-to-Legendre connection coefficient at
\(N=j+2k\) contains \((\delta-\tfrac12)_k\). Removing the harmonic
\(k=0\) tower leaves the trace-ideal kernel
\[
K_{\mathcal N,\delta}(t)
=(1-t)^{-2\delta}-{}_2F_1(\delta,1;\tfrac12;t).
\]
For \(\delta=\tfrac12+\varepsilon\),
\[
K_{\mathcal N,\delta}(t)
\le2\varepsilon\frac{t-\log(1-t)}{(1-t)^2}.
\]
At \(r_*=\sqrt2-1\), this gives the explicit bound
\(K_{\mathcal N,\delta}(r_*^2)\le(3+\sqrt2)\varepsilon/4\).
This controls the complete trace ideal after summing all levels, not
only the level-two Laplacian state.

For GFF the vacuum-subtracted pair sewing is the bosonic two-particle
creation map, whose norm is exactly
\[
\|\mathcal B(f\otimes g)\|^2
=\|f\|^2\|g\|^2+|\langle f,g\rangle|^2.
\]
The first term is the direct Shapovalov pairing and the second is the
crossed rank-one evaluation. Compressing the latter to the trace ideal
uses \(K_{\mathcal N,\delta}\), giving a sewing bound uniform in
descendant cutoff. The independent one-sided Laplacian calculation
reproduces the exact two-Wick-pairing defect norm in the earlier
four-point derivative note. Details and the exact symbolic verifier are
in [external-null-ladder.md](../work/external-null-ladder.md).

For an interacting CFT, the same four-point Gram contains a connected
kernel in addition to the disconnected direct/crossed pairings. The
connected kernel is crossing-symmetric but is not separately positive.
The next target is a cutoff-uniform bound on its compression to the
external trace ideal, or a finite crossing-cone obstruction to such a
bound. This is the precise remaining tensor-inspired sewing problem;
the GFF estimate is not being promoted to an Ising theorem.

## Mixed crossing supplies a central identity pairing

The \(\sigma\sigma|\epsilon\epsilon\) OPE channel contains the identity,
whereas the crossed \(\sigma\epsilon|\sigma\epsilon\) channel has no
identity because \(\langle\sigma\epsilon\rangle=0\). Applying finite
external descendant probes turns that identity term into the tensor
product \(S_\sigma\otimes S_\epsilon\) of Shapovalov pairings. The exact
mixed crossing equation therefore takes the form
\[
S_\sigma\otimes S_\epsilon
=F_{\rm odd}-F_{\rm even}^{\rm off},
\]
where the odd factorization is positive and the even mixed term is the
off-diagonal block of the full positive \(2\times2\) even OPE matrix.

On the \(\sigma\) trace ideal, the central matrix is
\[
C_{N,M}(\varepsilon)
=\varepsilon C_{N,M}^{(1)}+O(\varepsilon^2),
\qquad C_{N,M}^{(1)}\succ0.
\]
Its rank is
\[
\left[\binom{N+3}{3}-(N+1)^2\right]\binom{M+3}{3}.
\]
If the two OPE factorizations are truncated at compatible energy cutoffs
with total operator-norm tail smaller than \(s_{\min}(C_{N,M})\), their
finite-rank difference must have full rank. This gives a conditional
lower bound on the total number of even and odd intermediate states.
The missing input is precisely the tensor-paper-style shifted energy
cutoff and a uniform OPE-tail estimate at accuracy \(O(\Delta_\sigma-1/2)\).
The derivation and exact dimension verifier are in
[mixed-identity-crossing.md](../work/mixed-identity-crossing.md).

## Verification and next target

Seven new scripts use exact SymPy differentiation and rational or
algebraic arithmetic:

| Check | Verified content | Recorded result |
|---|---|---|
| [External null](../script/verify_external_null.py) | Slot normalization, primary coefficient, independent fourth radial derivatives, exact free null, positive controls, midpoint regression | [JSON](external-null-verification.json) |
| [Crossing jet](../script/verify_crossing_jet.py) | Affine matrix, independent midpoint \(Q^2\), free principal minors, spurious finite atom, dual identity and recession limit | [JSON](crossing-jet-verification.json) |
| [Crossing frame](../script/verify_crossing_frame.py) | Radius involution, finite conformal Jacobian, mixed covariance, first moments and norm-cap constants | [JSON](crossing-frame-verification.json) |
| [Radial tail](../script/verify_radial_tail.py) | Exact energy coefficients, rational tail bounds, odd Wick contractions, unequal Ward action and positive Gram | [JSON](radial-tail-verification.json) |
| [Conformal defect](../script/verify_conformal_descendant_bound.py) | Polynomial (P^2) norm bound, rational quartic majorant, crossing cap, free/GFF defect controls | [JSON](conformal-descendant-verification.json) |
| [Null-ideal kernel](../script/verify_external_null_ladder.py) | Exact Gegenbauer/Legendre decomposition, trace-ideal kernel, (O(\varepsilon)) bound, GFF direct/crossed sewing checks | [JSON](external-null-ladder-verification.json) |
| [Mixed identity pairing](../script/verify_mixed_identity_pairing.py) | Exact trace-ideal dimensions, leading Shapovalov eigenvalues and finite central-pairing rank | [JSON](mixed-identity-pairing-verification.json) |

All seven pass. No floating-point SDP optimum is used as a proof. Analytic
steps such as the Schur-complement construction, support inequalities
and uniform-tail lemma are proved in the notes rather than inferred from
the numerical size of a residual. Reproduction commands and retained
older checks appear in [ATTEMPT.md](../ATTEMPT.md).

The next target is to derive the two intermediate-energy cutoffs for
the even and odd mixed OPE factorizations and bound their tails in the
same external Shapovalov metric. The tail must be smaller than the least
singular value of the null-ideal central pairing, which is
(O(\Delta_\sigma-\tfrac12)) at fixed external cutoffs. This is the
precise point where the tensor paper's two-cut/Euclidean-price estimate
must enter. No Ising exclusion or non-Gaussianity theorem is yet claimed.
