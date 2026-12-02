# Free-field crossing: composite identity and spectral cost

## Current outcome

The composite continuation constructs a central identity with an
exponentially large external wire. For normalized oscillator monomials
\(M_\alpha=a^\alpha/\sqrt{\alpha!}\) on an exact external energy shell
\(U_h\), define
\[
C_h(e_\alpha\otimes\psi)=M_\alpha^\dagger\psi,\qquad
R_h=(e^Q-I)|_{U_h\otimes W_E},\quad Q=\sum_i b_i a_i.
\]
The exact identity is
\[
\boxed{I=C_h^\dagger C_h-\Gamma(R_h^\dagger R_h).}
\]
Both native matrices are positive, and their cuts match the two crossed
cuts in the tensor paper. All lower contractions are included.

The large family has a definite cost. In the ordinary three-dimensional
scalar, the crossed exact rank has the full leading central entropy.
The creation squared norm is exactly
\(\binom{2h+\lfloor2E\rfloor}{2h}\), exponential in energy for
comparable \(h,E\). At fixed particle degree, a complete spectrum
shows that allowing a fixed small central error does not remove the
leading rank. A different signed attenuation filter also fails to
produce an inexpensive factorization: its regrouped first term retains
more than \(3/4\) of the central dimension in a scalable family, even
with operator-norm error below \(3/5\).

Variable-degree energy shells are more delicate. The actual
three-dimensional \(h=3/2\) shell has invariant positive eigenvalues
asymptotic to \(27/n\). Their deletion gives a controlled central error.
This removes polynomially many directions, so the desired exponential
saving is still open. The next precise target is the squared-eigenvalue
tail of the variable-degree crossed Gram.

The three new verifiers were executed successfully: 54 composite-shell,
94 spectral, and 480 filter checks. Their scope is exact free oscillator
algebra. The physical mixed-crossing witness and prepared GFF tail
remain below; no interacting Ising result has been inferred.

## Energy-shell central pairing

An external occupation antichain is exactly the condition for this
particular crossed remainder to be positive for every physical cutoff.
Exact positive-energy shells are antichains. A comparable pair
\(\alpha<\beta\) instead produces a two-dimensional principal block
with determinant \(-\binom{\beta}{\alpha}<0\).

The proper-contraction target retains a residual external occupation:
\[
R_h:U_h\otimes W_E\longrightarrow
\bigoplus_{e(\nu)<h}\mathbb C e_\nu\otimes W_{E-h+e(\nu)}.
\]
Since \(e^Q-I=K(Q)Q\) with invertible \(K(Q)\), its exact rank is the
rank of the first contraction. The unique ground mode of energy \(1/2\)
then gives
\[
\operatorname{rank}R_h\ge d(h-\tfrac12)D(E-\tfrac12).
\]
Writing \(c_3=3(\zeta(3)/2)^{1/3}\), the three-dimensional Fock count
therefore implies, for comparable large \(h,E\),
\[
\log\operatorname{rank}R_h
=c_3(h^{2/3}+E^{2/3})+o(h^{2/3}+E^{2/3}).
\]
This is the full leading entropy of \(U_h\otimes W_E\). Counting only
the physical target \(W_{E-h}\) would omit an essential auxiliary wire.

Exact rank does not settle approximation. In the full \(h=3/2\)
shell, a modewise charge block has nonzero matrix
\[
\begin{pmatrix}
3&\sqrt3\,b\\
\sqrt3\,b&b^2+c
\end{pmatrix},
\qquad b^2=\binom{n+3}{3},\quad c=\tfrac32(n+3)(n+4).
\]
Its small positive eigenvalue is \(27/n+O(n^{-2})\).
Deleting these eigenvalues for \(n=N,\ldots,M\), when included in the
physical cutoff, changes the central identity by operator norm at most
\(54/\sqrt N\). The general sufficient budget is
\[
\|\Gamma\Delta\|_{\rm op}\le\|\Delta\|_F
=\left(\sum_{\rm discarded}\lambda_j^2\right)^{1/2}.
\]
This uses Frobenius isometry, not operator-norm invariance of partial
transpose. Proofs and the exact Fock norm are in
[composite-crossing.md](../work/composite-crossing.md).

## Fixed-degree spectrum and signed filtering

For \(m\) modes, external degree \(p\), physical degree \(k\), and
\(D_j=\binom{m+j-1}{j}\), all proper contractions form a positive
matrix \(Q_{p,k}\). Its spectrum is
\[
\lambda_j=\binom{m+p+k-1}{j}-1,\qquad
d_j=D_{p-j}D_{k-j}-D_{p-j-1}D_{k-j-1},
\quad 0\le j\le\min(p,k).
\]
Consequently its rank is \(R_0=D_{p-1}D_{k-1}\).
For any matrix \(Z\) of rank at most \(r\),
\[
\|Q_{p,k}-Z\|_F^2
\ge\max(R_0-r,0)(m+p+k-2)^2.
\]
Holding creation exact, a central operator-norm error at most \(\eta\)
therefore requires
\[
r\ge R_0-\frac{\eta^2D_pD_k}{(m+p+k-2)^2}.
\]
At \(m=p=n,k=2n\), this retains the central leading entropy.
The energy-shell joint-kernel character is also explicit:
\[
Z_{\rm joint}(x,y)
=Z_{\rm Fock}(x)Z_{\rm Fock}(y)\prod_\omega(1-(xy)^\omega).
\]
It counts common kernels of the distinct energy-shell contractions,
not an unrestricted kernel across energy-mixed inputs. The complete
derivation is in [composite-spectrum.md](../work/composite-spectrum.md).

Attenuation with an independent vacuum ancilla gives another exact
route to central extraction. After every signed cancellation, its
two-cut identity is
\[
I=Q_\gamma-\gamma\Gamma(G_-),\qquad
Q_\gamma=I+\gamma\Gamma(G_-).
\]
The spectrum of \(\Gamma(G_-)\) is
\((-1)^j\binom{k-j}{p-j}\) on the corresponding two-row Schur summand.
For \(m=p,k=2p,p\ge6\), this implies the sharp rank floor
\[
\min_\gamma\operatorname{rank}Q_\gamma
=\frac{3p^2}{4p^2-1}D_pD_{2p}>\frac34D_pD_{2p}.
\]
The same floor holds under operator-norm error below \(3/5\).
Factoring through \(H_{3p}\) costs at least
\(\exp[p\log(729/256)-O(\log p)]\) auxiliary copies.
The best constant-extraction weights on \([a,1]\) also have exact
total variation \(T_{p-1}((1+a)/(1-a))\).
These are bounds on this fully regrouped filter, not on arbitrary
two-cut relations. See
[contraction-filter.md](../work/contraction-filter.md).

## Retained mixed-crossing result

The continuation separates two constructions that the previous version
had conflated. The physical mixed-correlator identity is
\[
G_{\rm odd}=S_\sigma\otimes S_\epsilon+\mathcal R(E_{\rm even}),
\qquad
\mathcal R(E)_{\alpha\beta,\gamma\delta}=E_{\alpha\gamma,\beta\delta}.
\]
Its even factorization is low rank in a different matrix cut.
The earlier unweighted sum-of-ranks bound is therefore withdrawn,
even with perfect OPE tails. A four-mode Gaussian Wick fixture has
central rank \(40\), odd rank \(24\), and even mixed rank \(10\).

The valid replacement measures the negative spectrum of the realigned
even contribution after whitening the actual external pairings:
\[
(d-r_o)(1-\eta)^2
\le\|[-\operatorname{Herm}\mathcal R(E_K)]_+\|_F^2.
\]
A full positive even block supplies a computable upper budget in terms
of its two diagonal spectra. This retains both the tensor cut and its
norm cost.

A separate free-boson construction gives the source paper's correct
two crossed cuts directly. The oscillator commutator gives
\[
I=G_+-\Gamma(G_-),
\]
and a mode shell of energy \(h\), acting on Fock states below \(E\),
factors exactly through energies \(E+h\) and \(E-h\). Its finite
negative-spectrum witness is sharp. The identity is free oscillator
algebra; it does not assume such an algebra for interacting fields.

The composite GFF test \(\epsilon=:\!\sigma^2\!:/\sqrt2\) adds another
useful distinction. At fixed descendant cutoff, its trace-leg Gram is
central pairing plus a positive correction of rank at most two.
The complete local product map is nevertheless unbounded because its
one-particle contraction grows with cutoff. The selected mixed
Laplacian preparation remains controlled: uniformly for
\(\delta=1/2+\varepsilon\in[1/2,1]\),
\[
\|\Xi_{\sigma\epsilon}(1/\sqrt2)\|^2<69642\varepsilon,\qquad
\|(1-P_{\le32})\Xi_{\sigma\epsilon}(\sqrt2-1)\|^2
<1.8\times10^{-10}\varepsilon.
\]
This is a tail at the same order as the small external trace metric.
It preserves the lowest odd spin-two primary at \(3\delta+2\).

The earlier free-field null certificate, primary-sensitive moment
matrix, crossing geometry and radial completion remain below. The
interacting realigned even block and its metric-dependent tail are
still unknown; no Ising exclusion or non-Gaussianity theorem has been
established. Full derivations are in
[mixed-identity-crossing.md](../work/mixed-identity-crossing.md),
[bosonic-crossing.md](../work/bosonic-crossing.md), and
[composite-sewing.md](../work/composite-sewing.md).
[reference.md](../reference.md) records the source and correction history.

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
For \(1/2\le\delta\le1\) and \(r<1\), the unitary representation
bounds imply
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
For \(\delta=\tfrac12+\varepsilon\), \(0\le\varepsilon\le1/2\),
\[
K_{\mathcal N,\delta}(t)
\le2\varepsilon\frac{t-\log(1-t)}{(1-t)^2}.
\]
At \(r_*=\sqrt2-1\), this gives the explicit bound
\(K_{\mathcal N,\delta}(r_*^2)\le(3+\sqrt2)\varepsilon/4\).
This controls the trace projection of the specified radial coherent
vector after summing all levels. It does not bound the norm of the
orthogonal projection, or every unit vector in the trace space.

For GFF the vacuum-subtracted pair sewing is the bosonic two-particle
creation map, whose norm is exactly
\[
\|\mathcal B(f\otimes g)\|^2
=\|f\|^2\|g\|^2+|\langle f,g\rangle|^2.
\]
The first term is the direct Shapovalov pairing. With the second
fundamental leg fixed, the second is a rank-one evaluation; on the
full two-leg tensor product it is the swap. Compressing the fixed-leg
evaluation to the trace space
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

## Corrected mixed witness and its norm cost

All four tensor slots must carry their actual coordinate transport and
radial adjoints. A distance power alone does not identify arbitrary
finite-point descendants with a bare Shapovalov matrix. In real
reflection-compatible bases, product whitening gives
\[
\overline G=I_d+\mathcal R(\overline E).
\]
If the finite odd Gram \(G_L\succeq0\) and retained even block \(E_K\)
obey
\[
G_L=I_d+\mathcal R(E_K)+H,\qquad\|H\|_{\rm op}\le\eta<1,
\]
then on the kernel of \(G_L\), the Hermitian realigned block has
quadratic form at most \(-(1-\eta)I\). Min–max gives
\[
(d-\operatorname{rank}G_L)(1-\eta)^2
\le\|[-\operatorname{Herm}\mathcal R(E_K)]_+\|_F^2
\le\|E_K\|_F^2.
\]
For a positive even completion with diagonal blocks \(A=X^*X\) and
\(B=Y^*Y\), and \(E_K=X^*Y\),
\[
\|E_K\|_F^2\le\sum_i\lambda_i(A)\lambda_i(B).
\]
A crude state-count form is
\[
r_o+\frac{r_e\|A\|_{\rm op}\|B\|_{\rm op}}{(1-\eta)^2}\ge d.
\]
The norm factor cannot be discarded.

Realignment is an isometry for the Frobenius norm. Consequently an
even mixed tail is controlled by the diagonal tail traces:
\[
\|X^*P_{>K}Y\|_F
\le\sqrt{\operatorname{tr}(X^*P_{>K}X)
         \operatorname{tr}(Y^*P_{>K}Y)}.
\]
Together with the positive odd tail, this supplies a valid upper bound
for \(\eta\). It requires actual outer-radius Gram bounds in the same
whitened coordinates.

In the four-mode Gaussian fixture the realigned even correction has
negative squared Frobenius mass \(104-24\sqrt{13}\). The witness
certifies \(r_o\ge23\), against exact rank \(24\); its full Frobenius
mass is \(256\) and is too coarse for a nontrivial bound. The distinction
makes retaining the negative spectrum useful in a finite implementation.
Proof and countermodel are in
[mixed-identity-crossing.md](../work/mixed-identity-crossing.md).

## A faithful bosonic two-crossed-cut model

For \(V=\mathbb R^m\), \(\mathcal H_k=\operatorname{Sym}^kV\), define
\[
B_+(e_i\otimes\psi)=a_i^\dagger\psi,\qquad
B_-(e_i\otimes\psi)=a_i\psi.
\]
The two positive native Grams satisfy
\[
I=G_+-\Gamma(G_-),\qquad G_\pm=B_\pm^*B_\pm,
\]
where \(\Gamma\) transposes the mode index. Both native factorization
cuts separate the endpoints of each central wire, as in the source
paper. At fixed particle number,
\[
G_+=(k+1)P_{\rm sym},\qquad
\operatorname{rank}G_+=D_{k+1},\qquad
\operatorname{rank}G_-=D_{k-1},\quad\|G_-\|=m+k-1.
\]
The partial-transposed spectrum is \(k\) on the symmetric summand
and \(-1\) on its complement. The negative-spectrum witness is exact.

For an equal-energy mode shell \(h\), the external space \(V_h\otimes
W_E\) has exact outputs in \(W_{E+h}\) and \(W_{E-h}\). This supplies
the concrete shifted energy cutoff without a tail. Compressing the
oscillators before their product is different: in a one-mode cutoff,
\[
[P_KaP_K,P_Ka^\dagger P_K]
=I-(K+1)|K\rangle\langle K|.
\]
The extra creation output must be retained to avoid this boundary term.

A fixed-chaos Gaussian multiplication map
\(B_T:\mathcal H_1\otimes\mathcal H_2\to\mathcal H_1\oplus\mathcal H_3\)
with first-leg weights \(T\) is bounded exactly when \(T\) is
Hilbert–Schmidt. For ordinary free-scalar modes, \(T=r^{D_1}\) is
admissible for every \(r<1\), and the squared norm at
\(r=\sqrt2-1\) is at most
\[
-2+\frac{9\sqrt2}{4}
+\frac12\sqrt{58-38\sqrt2}<\frac94.
\]
This is a mode-algebra bound; a local spacetime preimage and inverse
pairing must still be checked. Full proof is in
[bosonic-crossing.md](../work/bosonic-crossing.md).

## Composite local sewing and a relative tail

For \(\epsilon=:\!\sigma^2\!:/\sqrt2\), let \(g=k_y\),
\(G=\|g\|^2\), and \(\ell_y(f)\) be the local contraction. The complete
mixed product obeys
\[
\|\sigma_f\epsilon(y)|0\rangle\|^2
=G^2\|f\|^2+2G|\langle f,g\rangle|^2+2G|\ell_y(f)|^2.
\]
On a trace space through level \(N\), its whitened Gram is
\[
M_N=G^2I+2G(|g_N\rangle\langle g_N|
                  +|h_N\rangle\langle h_N|).
\]
Writing
\[
\mathcal K_{\delta,N}(z)=\sum_{j=2}^N
\left[\frac{(2\delta)_j}{j!}-\frac{(\delta)_j}{(1/2)_j}\right]z^j,
\]
one has
\[
\|h_N\|^2=|y|^{-4\delta}\mathcal K_{\delta,N}(|y|^{-2}).
\]
This is \(O(\varepsilon)\) for fixed \(N\), but grows without bound
as \(N\to\infty\). A one-leg damping \(q^{D-\delta}\) makes this local
map bounded precisely for \(q<|y|\); the inverse central metric then
pays the cutoff-dependent \(q^{-N}\) factor. This is distinct from the
Gaussian mode damping above.

The explicitly prepared antipodal Laplacian vector avoids an
unjustified full-map bound. Its independent physical Wick norm is
\[
\|\Xi_{\sigma\epsilon}(r)\|^2
=t^2(4t)^{3\delta}(G^2F+2Gh^2+2Gc^2),\quad t=r^2,
\]
with \(G,F,h,c\) given in
[composite-sewing.md](../work/composite-sewing.md). Its leading term is
\[
\frac{96t^{7/2}}{(1-t)^7}\varepsilon.
\]
The exact outer cap is
\[
\|\Xi_{\sigma\epsilon}(1/\sqrt2)\|^2
\le(69640+8192/6561)\varepsilon.
\]
Radial covariance gives the squared-norm tail
\[
\|(1-P_{\le L})\Xi_{\sigma\epsilon}(r_*)\|^2
\le(69640+8192/6561)\varepsilon(6-4\sqrt2)^L.
\]
The rational \(L=32\) bound is below
\(1.8\times10^{-10}\varepsilon\). For a spin-two separation
\(\gamma>0\), the primary coefficient further bounds the
\(\Psi_{\sigma\epsilon}(r_*)\) weight above \(3\delta+2+\gamma\) by
\[
\frac{16(69640+8192/6561)\varepsilon}
{\gamma^2(\gamma+5)^2}.
\]
The lowest odd spin-two state at \(3\delta+2\) is retained. These
estimates are for the explicit GFF family and selected preparation.

## Verification and correction record

Thirteen current scripts use exact SymPy differentiation and rational or
algebraic arithmetic:

| Check | Verified content | Recorded result |
|---|---|---|
| [External null](../script/verify_external_null.py) | Slot normalization, primary coefficient, fourth derivatives and free/GFF controls | [JSON](external-null-verification.json) |
| [Crossing jet](../script/verify_crossing_jet.py) | Affine Gram, free minors, spurious atom and recession construction | [JSON](crossing-jet-verification.json) |
| [Crossing frame](../script/verify_crossing_frame.py) | Radius map, mixed covariance and conditional norm cap | [JSON](crossing-frame-verification.json) |
| [Radial tail](../script/verify_radial_tail.py) | Exact coefficients, rational tails and odd primary control | [JSON](radial-tail-verification.json) |
| [Conformal defect](../script/verify_conformal_descendant_bound.py) | Shifted polynomial norm/tail bound and controls | [JSON](conformal-descendant-verification.json) |
| [Trace kernel](../script/verify_external_null_ladder.py) | 118 checks: trace ladder, kernel and fixed-leg sewing; generic trace is not a conformal submodule | [JSON](external-null-ladder-verification.json) |
| [Mixed pairing](../script/verify_mixed_identity_pairing.py) | 71 dimension and Shapovalov checks; no rank-sum inference | [JSON](mixed-identity-pairing-verification.json) |
| [Realignment](../script/verify_crossing_realignment.py) | 57 checks: sharp countermodel, Gaussian ranks/spectra, norm budget and weighted oscillator blocks | [JSON](crossing-realignment-verification.json) |
| [Bosonic crossing](../script/verify_bosonic_crossing.py) | 43 checks: two-cut CCR, exact energy shift and boundary commutator | [JSON](bosonic-crossing-verification.json) |
| [Composite sewing](../script/verify_composite_sewing.py) | 50 checks: physical Wick norm, finite Riesz Gram, null limit and rational tail | [JSON](composite-sewing-verification.json) |
| [Composite crossing](../script/verify_composite_crossing.py) | 54 checks: antichain identity, actual energy target, exact rank/norm, tagged family and small positive spectral block | [JSON](composite-crossing-verification.json) |
| [Composite spectrum](../script/verify_composite_spectrum.py) | 94 checks: complete native/PT spectra, rank, Frobenius approximation threshold and energy-shell character | [JSON](composite-spectrum-verification.json) |
| [Contraction filter](../script/verify_contraction_filter.py) | 480 checks: independent ancilla Gram, signed regrouping, sharp rank floor, spectral separation and optimal interpolation | [JSON](contraction-filter-verification.json) |

The first ten listed scripts were executed successfully in the preceding
continuation. The three new scripts were executed in this continuation,
again with SymPy 1.14.0. Every recorded JSON comes from a successful
program run. The general analytic claims remain supported by the proofs
in the notes.

The previous mixed-pairing script stopped at a structural equality
comparison between algebraically equal SymPy expressions. Its earlier
all-pass claim was incorrect. The comparison now simplifies the
difference, and the JSON is regenerated from the actual successful
run. This verification correction is separate from the mathematical
rank error: the trace norms survive, while the rank-sum claim does not.

The trace-kernel language is also narrowed to the norm of a specified
coherent projection. Generic harmonic/trace spaces are not conformal
submodules, and the full two-leg crossed Fock term is a swap, becoming
rank one only after fixing the other fundamental leg. The polynomial
conformal-defect estimate assumes \(1/2\le\delta\le1\).

No floating-point SDP optimum is used as a proof. The general
inequalities, convergence statements and domains are proved in the
notes; the scripts check the displayed identities and exact finite
fixtures. Reproduction commands are in [ATTEMPT.md](../ATTEMPT.md).

## Next target

For the source-paper route, the large external family and central
isolation are now explicit. The remaining target is a controlled
spectral deletion in the variable-degree energy-shell crossed Gram:
bound the sum of squared discarded eigenvalues in the original
central metric while retaining sufficiently few directions to beat
the central leading entropy. A concrete strong benchmark is retained
rank at most a polynomial times \(D(E+h)\), with a fixed central
operator-norm error below one. The small invariant block proves that
some approximate deletion is possible, but does not establish that
asymptotic benchmark. Fixed-degree grouping and the specified
attenuation filter already have robust obstructions.

For physical mixed crossing, the finite interface is the realigned
even spectrum together with positive diagonal tail budgets in the
correct external metric. The selected GFF tail is a positive control,
not a bound on all those interacting entries. No Ising conclusion is
claimed at this stage.
