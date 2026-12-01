# External shortening as a finite primary certificate

## Result

The free-field benchmark admits an exact finite null certificate. Apply
the Laplacian to one external scalar before forming its normalized
bilocal state. The resulting state vanishes for the ordinary free scalar,
while its overlap with any internal primary is a known quadratic
polynomial in that primary's dimension and spin times the original
pair overlap. A two-state Gram matrix therefore excludes every spin-two
primary seen by the free $\phi\times\phi$ pair away from dimension three,
using four-point derivatives
only through order four.

This is the usual free scalar equation of motion and conformal
shortening, expressed as an explicit finite positive certificate. It
supplies a useful transfer principle: a uniformly bounded bilocal
preparation on the normalized external descendant would turn near
shortening into a quantitative bound on internal primary weight. The
free calculation verifies that principle exactly; its uniform
interacting preparation estimate is a separate analytic input.

## Normalization and vacuum subtraction

Let $O_a,O_b$ be unit-normalized scalar primaries in an orthonormal
two-point basis. Write

\[
a=x+y,\quad b=x-y,\quad r=|y|,\quad
s=\Delta_a+\Delta_b,\qquad N(y)=(2r)^s.
\]

The normalized bilocal state is

\[
\Psi_{ab}(x,y)=N(y)O_a(a)O_b(b)\Omega-\delta_{ab}\Omega.
\]

Here $\delta_{ab}$ is the two-point Kronecker symbol. Define the
external descendant insertion at the first slot by

\[
\Xi^{(a)}_{ab}(x,y)=r^2N(y)
[\Delta_a^{\mathrm{coord}}O_a(a)]O_b(b)\Omega,
\qquad
\Delta_a^{\mathrm{coord}}=\frac14(\partial_x+\partial_y)^2.
\tag{1}
\]

The coordinate Laplacian in (1) acts on the first field only; the
normalization outside it is not differentiated. For identical fields of
dimension $\delta$, the vacuum component is

\[
\langle\Omega,\Xi_\delta\rangle
=r^2(2r)^{2\delta}\Delta_a|a-b|^{-2\delta}
=\frac{\delta(2\delta-1)}2
=:\kappa_\delta.
\tag{2}
\]

For distinct orthogonal fields it is zero. Thus the exact normalized
vacuum-subtracted defect is

\[
\widehat\Xi^{(a)}_{ab}
=\Xi^{(a)}_{ab}-\delta_{ab}\frac{s(s-1)}4\Omega
=\mathcal X^{(a)}_s\Psi_{ab},
\]

\[
\boxed{\mathcal X^{(a)}_s
=\frac{r^2}{4}(\partial_x+\partial_y)^2
-\frac s2y\cdot(\partial_x+\partial_y)+\frac{s(s-1)}4.}
\tag{3}
\]

For the second external slot, replace $\partial_y$ by $-\partial_y$
inside the squared derivative and use

\[
\mathcal X^{(b)}_s
=\frac{r^2}{4}(\partial_x-\partial_y)^2
+\frac s2y\cdot(\partial_x-\partial_y)+\frac{s(s-1)}4.
\tag{4}
\]

These formulas follow by applying the slot Laplacian to
$N^{-1}(\Psi+\delta_{ab}\Omega)$ before multiplying by $r^2N$.
The constant in (3) is not a new vacuum source: $\Psi$ already has
zero vacuum component, so the whole right side does too.

All insertions are distinct and strictly within a radial preparation
neighborhood. In particular, free-field contact terms at coincident
points are excluded by the stated geometry.

## The exact primary coefficient

Let $\Pi_{\Delta,j}^{\mathrm{prim}}$ denote a primary spectral component,
used for the proof rather than implemented as a numerical filter. A
primary bra is killed by $P_\mu$ because $P_\mu^\dagger=K_\mu$.
Consequently its pair amplitude is independent of the midpoint $x$;
indeed $\Psi(x,y)=e^{x\cdot P}\Psi(0,y)$.
Dilation and rotation give an amplitude proportional to
$r^\Delta Y_j(n)$, with $n=y/r$.

In three dimensions,

\[
\Delta_y[r^\alpha Y_j(n)]
=[\alpha(\alpha+1)-j(j+1)]r^{\alpha-2}Y_j(n).
\]

Apply this with $\alpha=\Delta-s$ to the unnormalized primary
amplitude. The exact factor from the slot change of variables is $1/4$:

\[
\boxed{
\Pi_{\Delta,j}^{\mathrm{prim}}\widehat\Xi^{(a)}_{ab}
=c_s(\Delta,j)\Pi_{\Delta,j}^{\mathrm{prim}}\Psi_{ab},
\quad
c_s(\Delta,j)=\frac14[(\Delta-s)(\Delta-s+1)-j(j+1)].}
\tag{5}
\]

The same coefficient holds for differentiation of the second slot.
Vacuum subtraction does not change any positive-dimension primary
component.

For the identical free scalar, $s=1$ and $j=2$, so

\[
c_1(\Delta,2)=\frac{(\Delta-3)(\Delta+2)}4,
\qquad c_1(7/2,2)=\frac{11}{16}.
\tag{6}
\]

The ordinary free equation of motion gives
$\widehat\Xi^{(a)}=\widehat\Xi^{(b)}=0$. Since a unitary spin-two
primary has $\Delta\ge3$, the only primary dimension allowed by (5)
in this even pair OPE is $\Delta=3$.

For the crossed free $\phi\epsilon$ pair, $s=3/2$. Differentiating its
free $\phi$ slot again gives a zero state, but

\[
c_{3/2}(7/2,2)=0.
\tag{7}
\]

Its genuine odd spin-two primary at dimension $7/2$ is therefore
retained. The sector distinction follows from the actual external data,
not from inserting a desired gap into the constraint.

## Finite Gram certificate

Use the two prepared vectors $(\Psi,\widehat\Xi)$ and their Gram
matrix

\[
H_{\mathrm{ext}}=
\begin{pmatrix}
\|\Psi\|^2&\langle\Psi,\widehat\Xi\rangle\\
\langle\widehat\Xi,\Psi\rangle&\|\widehat\Xi\|^2
\end{pmatrix}.
\]

Its entries are ordinary four-point derivatives through order four.
For an actual primary atom of prepared-state mass $w$,

\[
\boxed{H_{\mathrm{ext}}-
 w\binom{1}{c_s(\Delta,j)}
 (1,c_s(\Delta,j))\succeq0.}
\tag{8}
\]

In particular, whenever $c_s\ne0$,

\[
w\le\frac{\|\widehat\Xi\|^2}{c_s(\Delta,j)^2}.
\tag{9}
\]

The full two-state matrix can improve (9) by its Schur/Christoffel
bound. If the defect norm vanishes, its bottom diagonal alone forces
$w=0$ wherever $c_s\ne0$. Thus the free spin-two absence at $7/2$ has an
exact finite certificate, in contrast to a progressively small
energy-only approximation. No internal primary projector needs to be
approximated in constructing (8).

For a mixed even atom $W$ on the columns $(\Psi_\phi,\Psi_\epsilon)$,
append only the free external defect of the $\phi\phi$ column. Its atom
embedding is

\[
L=\begin{pmatrix}1&0\\0&1\\c_1(\Delta,2)&0\end{pmatrix},
\qquad H_{\mathrm{aug}}-LWL^\dagger\succeq0.
\]

The exact zero last Gram diagonal forces $W_{\phi\phi}=0$ when
$c_1\ne0$, and positivity of $W$ then forces its off-diagonal entry to
zero. It does **not** force $W_{\epsilon\epsilon}=0$. In particular, the
known free four-particle spin-two primary at dimension four has residue
$(1024/3)e_\epsilon e_\epsilon^{\mathsf T}$ and is retained. Thus this
certificate controls the primary weight visible in the chosen pair,
not the spectrum of the whole free theory.

The same reasoning gives a whole-interval statement. Write
$\delta=1/2+\varepsilon$ for identical external scalars. Then

\[
c_{2\delta}(\Delta,2)
=\frac14(\Delta-3-2\varepsilon)(\Delta+2-2\varepsilon).
\]

If $0\le\varepsilon\le\gamma/4$, then on $\Delta\ge3+\gamma$,
$c_{2\delta}\ge5\gamma/8$, so

\[
\boxed{\mu_{\mathrm{prim},2}([3+\gamma,\infty))
\le\frac{64}{25\gamma^2}\|\widehat\Xi\|^2.}
\tag{10}
\]

An exact zero defect therefore forces support at dimension three in
the free case. A quantitative near-free conclusion needs a bound on
the defect norm, addressed below.

## Removing a pure translation contribution

For identical pairs it is useful to average the two external
Laplacians:

\[
\widehat\Xi_+=\frac12(\widehat\Xi^{(a)}+\widehat\Xi^{(b)}),
\qquad
\widehat\Xi_-=\frac12(\widehat\Xi^{(a)}-\widehat\Xi^{(b)}).
\]

At $x=0$, the exact parameter identities give

\[
\boxed{\widehat\Xi_+
=\frac14\bigl[r^2P^2+(D-2\delta)(D-2\delta+1)-J^2\bigr]\Psi_\delta.}
\tag{11}
\]

The difference is a total translation:

\[
\widehat\Xi_-
=P\cdot\left(\frac{r^2}{2}\partial_y-\delta y\right)\Psi_\delta.
\tag{12}
\]

Hence $\widehat\Xi_-$ has no primary component. Exchange of the two
identical antipodal insertions is implemented by a rotation sending
$n$ to $-n$; it exchanges the two defects and makes $\Xi_+$ and
$\Xi_-$ orthogonal. Thus $\|\widehat\Xi_+\|\le\|\widehat\Xi^{(a)}\|$,
while its coefficient (5) is unchanged. It gives the stronger version
of (8)–(10) for identical pairs. For a mixed pair where only one field
is free, the individually differentiated free slot is the useful exact
null, rather than this average.

### Keep the midpoint derivative in the Gram

The primary coefficient (5) is a statement after primary projection.
It is not a replacement for the full state operator (3) or (11).
Discarding the midpoint derivative before computing the norm would
again give a false free-field test.

For example, the incorrect state
$\frac14[(D-1)D-J^2]\Psi_\phi$ has a nonzero energy-three scalar
component. The known kernel coefficient there is $8/3$, and its
multiplier is $3/2$. Its squared norm is therefore at least
$6q^3>0$, equal to $3/32$ at $q=1/4$. The correct state (11), including
$r^2P^2$, is exactly zero. This is a direct regression against confusing
a primary-projected identity with an identity on all descendants.

## Exact generalized-free defect norm

Let $O_\delta$ be a generalized free scalar, and use the universal
one-particle radial kernel

\[
W_\delta(u,v)=(1-2u\cdot v+u^2v^2)^{-\delta}.
\]

Set $k=1-2u\cdot v+u^2v^2$ and
$\chi_\delta=2\delta(2\delta-1)$. Direct coordinate derivatives give

\[
\Delta_v W_\delta(u,v)
=\chi_\delta u^2 k^{-\delta-1},
\]

\[
\boxed{\Delta_u\Delta_vW_\delta(u,v)
=\chi_\delta
[6+4(2\delta-1)u\cdot v+\chi_\delta u^2v^2]
k^{-\delta-2}.}
\tag{13}
\]

At $u=v=0$, this recovers the scalar shortening norm

\[
\boxed{\|P^2|O_\delta\rangle\|^2
=12\delta(2\delta-1)=6\chi_\delta.}
\tag{14}
\]

Write $q=r^2$. After subtracting the vacuum (2), Wick's rule identifies
$\widehat\Xi=r^2(2r)^{2\delta}:(\Delta f_+)f_-:$.
The two possible cross contractions give

\[
\boxed{\begin{aligned}
\|\widehat\Xi^{(a)}\|^2
={}&(4q)^{2\delta}q^2\left[
\frac{\chi_\delta[6+4(2\delta-1)q+\chi_\delta q^2]}
     {(1-q)^{4\delta+4}}
+\frac{\chi_\delta^2q^2}{(1+q)^{4\delta+4}}
\right].
\end{aligned}}
\tag{15}
\]

The mixed Gram entry is

\[
\langle\Psi,\widehat\Xi^{(a)}\rangle
=(4q)^{2\delta}\chi_\delta q^2
[(1-q)^{-4\delta-2}+(1+q)^{-4\delta-2}].
\tag{16}
\]

The cross inner product between the two external defects is

\[
(4q)^{2\delta}q^2\left[
\frac{\chi_\delta^2q^2}{(1-q)^{4\delta+4}}
+\frac{\chi_\delta[6-4(2\delta-1)q+\chi_\delta q^2]}
{(1+q)^{4\delta+4}}\right].
\tag{17}
\]

Consequently the norm squared of $\widehat\Xi_+$ is half the sum of
(15) and (17). All these expressions are finite for every fixed $r<1$.
They vanish exactly at the free value $\delta=1/2$.

At fixed $q<1$, the unsymmetrized norm has the expansion

\[
\|\widehat\Xi^{(a)}\|^2
=\frac{48q^3}{(1-q)^6}\varepsilon+O(\varepsilon^2),
\qquad \delta=1/2+\varepsilon.
\tag{18}
\]

The symmetrized norm has the smaller leading coefficient

\[
\|\widehat\Xi_+\|^2
=24q^3[(1-q)^{-6}+(1+q)^{-6}]
\varepsilon+O(\varepsilon^2).
\tag{19}
\]

## Positive control at dimension seven halves

For generalized free $\delta=3/4$, the known leading bilinear spin-two
primary has $\Delta=2\delta+2=7/2$ and radial/Legendre residue $336/5$.
Its defect coefficient is

\[
c_{3/2}(7/2,2)=0,
\]

not the ordinary-free coefficient $11/16$. In fact every generalized-free
leading-twist primary at $\Delta=2\delta+j$ has zero coefficient (5),
while the higher double-trace level $\Delta=2\delta+2n+j$ has
$c=n(2n+2j+1)/2$.

At the exact configuration $r=1/2$, the positive-control values are

\[
\|\Psi\|^2=\frac{9728}{3375},\qquad
\langle\Psi,\widehat\Xi\rangle=\frac{53888}{253125},
\]

\[
\|\widehat\Xi^{(a)}\|^2=\frac{130963744}{56953125},
\qquad
\|\widehat\Xi_+\|^2=\frac{67503392}{56953125}.
\tag{20}
\]

The actual spin-two primary mass is
$(336/5)q^{7/2}=21/40$. Both versions of (8) retain it; their
corresponding subtracted Gram matrices are positive definite.
For the ordinary free scalar at the same radius, the stress mass
$16q^3=1/4$ is retained because its coefficient is zero, while the
absent even primary at $7/2$ has nonzero coefficient and is excluded
exactly. In the crossed ordinary-free odd sector the positive primary
mass is $(256/5)q^{7/2}=2/5$ per orientation, also with zero coefficient.

## Tail of the augmented probe

The descendant bilocal scales as a normalized prepared state:

\[
e^{sD}\widehat\Xi(r,n)=\widehat\Xi(e^s r,n).
\]

Its underlying field product has dimension $\Delta_a+\Delta_b+2$,
which is exactly compensated by the factor $r^2(2r)^{\Delta_a+\Delta_b}$.
The subtracted vacuum coefficient is radius independent. For an augmented
column map $V_{\mathrm{aug}}$ containing the retained $p_i\Psi$ and any
such defects, all columns therefore dilate in the same way. If
$R=e^{\beta/2}r<1$, its exact larger-radius Gram is

\[
H_{\mathrm{aug}}(R)
=V_{\mathrm{aug}}(r)^\dagger e^{\beta D}V_{\mathrm{aug}}(r).
\]

The energy cutoff has the direct positive bound

\[
\boxed{0\preceq H_{\mathrm{aug}}(r)-H_{\mathrm{aug},L}(r)
\preceq e^{-\beta L}H_{\mathrm{aug}}(R).}
\]

This form needs no polynomial factor when the complete augmented Gram at
$R$ is itself retained or computed. It does not require treating $\Xi$
as an operator commuting with $D$; covariance of its prepared vector is
the relevant fact. An atom of dimension $\Delta$ rescales as
$W_R=e^{\beta\Delta}W_r$, so a second atom LMI at the enlarged radius is
also a finite linear constraint for fixed candidate dimension.

## Quantitative transfer input

Equation (14) is fixed by conformal symmetry in any unitary CFT with
external dimension $\delta$; it is not specifically Gaussian. Small
norm of that single external descendant does not by itself bound the
norm of its product with another field.

A concrete sufficient input is the following. For fixed separated
geometry and a fixed collar parameter $\tau>0$, let

\[
\mathcal S_{r,\tau}
=\mathcal E_r\circ(e^{-\tau D}\otimes e^{-\tau D}),
\quad
\mathcal E_r(|A\rangle\otimes|B\rangle)
=O_A(rn)O_B(-rn)\Omega.
\]

The evaluation map is initially defined on the operator-state domain
containing the indicated vectors. Here $O_A$ is the operator associated
to the input state, so the first
input $P^2|O_\delta\rangle$ corresponds to $\Delta O_\delta$.
It is enough to have a uniform bound on the relevant product input
\(P^2|O_\delta\rangle\otimes|O_\delta\rangle\), after its known
damping factors have been restored. A bounded linear Hilbert-tensor
map is sufficient, but a bound only on these product directions is
already enough for this application.

For example, if the bilinear product-input norm of $\mathcal S_{r,\tau}$
is at most $M$ throughout the candidate class, then vacuum projection
can only decrease the norm, and

\[
\boxed{\|\widehat\Xi\|^2
\le6\chi_\delta\,r^4(2r)^{4\delta}
M^2e^{2\tau(2\delta+2)}.}
\tag{21}
\]

Combining with (9) gives a finite primary atom bound; combining with
(10) gives $O(\varepsilon/\gamma^2)$ mass above $3+\gamma$, with all
geometry and collar factors explicit. For generalized free fundamental fields,
(15) calculates the required directional bound directly and uniformly
on any compact interval of $\delta\ge1/2$ at fixed $r<1$.

For an interacting application, (21)'s uniform preparation estimate must
be established or replaced by a certified four-point-jet bound on
$\|\widehat\Xi\|^2$. The Gaussian expression (15) cannot be substituted
for unknown interacting data, or for the non-Gaussian four-point function
of the composite $\epsilon=:\phi^2:/\sqrt2$ merely because its dimension
is known. This identifies a precise norm-transfer
input connecting external shortening to internal primary decoupling.

## Verification

The companion [verify_external_null.py](../script/verify_external_null.py) differentiates the
one-particle radial kernel independently, checks the normalization,
primary polynomial, free null, generalized-free norm and positive-control
Gram, and records the exact rational values. Its checks require only
SymPy and the Python standard library.

The recorded result is [external-null-verification.json](../output/external-null-verification.json).
