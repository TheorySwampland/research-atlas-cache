# One actual spin net excludes every second-label-two source of shadow at most five

Date: 2026-10-29. Status: proved for all odd \(q\ge5\), at every
positive depth and with all coefficient ranks and symplectic
multiplicities retained. The statement concerns the literal raw
second compound. Its use on an eta-cohomology class still requires
the established primitive and incoming-image reductions.

## 1. Statement with the full coefficient span

Put \(q=2h+1\), \(h\ge2\), and \(A=\Lambda^2U\),
where \(\dim U=2h+1\). For each positive depth \(s\), let
\(M^{(s)}\) denote the complete second-label-two body module.
Its critical source and quadratic target are

\[
M^{(s)}_s=S_s\otimes\operatorname{Sym}^2H,
\qquad M^{(s)}_{s+2},
\qquad S=\mathbb C[x,y,z].
\tag{1.1}
\]

The full target is the quotient by the entire degree-\(s+2\)
relation image, rather than by any selected relation rows. The
[higher-depth body proof](higher-depth-shadow.md) records this
presentation and its retained symplectic factors.

For \(a\in A\otimes M^{(s)}_s\), define its coefficient
space and quadratic shadow by

\[
\begin{aligned}
\mathcal S(a)&=\operatorname{im}
\bigl[A^*\longrightarrow M^{(s)}_s,
\ \lambda\longmapsto(\lambda\otimes1)a\bigr],\\
\sigma_2(a)&=\dim S_2\mathcal S(a).
\end{aligned}
\tag{1.2}
\]

Thus every coefficient of \(a\) is retained, including its
relations to the other coefficients. For an actual alternating net
\(\Omega\in S_1\otimes\Lambda^2U^*\), write

\[
K_\Omega^{(s)}:
A\otimes M^{(s)}_s\longrightarrow
\Lambda^2U^*\otimes M^{(s)}_{s+2}
\tag{1.3}
\]

for the literal second compound followed by full body multiplication.

**Theorem 1.1.** For each \(h\ge2\), the single equivariant
actual net

\[
\boxed{\Omega_*=xF-yH-zE,
\qquad U=\operatorname{Sym}^{2h}\mathbb C^2}
\tag{1.4}
\]

has the following property for every \(s\ge1\):

\[
\boxed{K_{\Omega_*}^{(s)}a=0,
\quad \sigma_2(a)\le5
\quad\Longrightarrow\quad a=0.}
\tag{1.5}
\]

Consequently, for any finite set of positive depths, (1.5) holds
simultaneously on a nonempty Zariski open of actual ternary
alternating nets. In particular it holds simultaneously at every
physical positive depth \(1\le s\le h-1\).

The full second-label-two module can have vectors whose shadows
are larger than five. The theorem makes no assertion about their
raw kernels. No auxiliary rectangle replaces (1.3).

## 2. The retained body and auxiliary inputs

Use the actual body raising convention

\[
E_B y=x,\qquad E_B z=2y,\qquad E_B f=e,
\tag{2.1}
\]

with weights \(2,0,-2\) on \(x,y,z\) and \(1,-1\)
on \(e,f\). Write \(B\subset\operatorname{SL}_2\) for
the torus and raising subgroup. The following body facts are proved
in [higher-depth-shadow.md](higher-depth-shadow.md), together with
the cited full-module sources there.

1. For every \(s\ge1\), multiplication by
   \(\Delta=xz-y^2\) is an isomorphism
   \(M^{(s)}_s\to M^{(s)}_{s+2}\).
2. At every \(s\ge2\), the unique \(B\)-stable two-plane
   of quadratic shadow at most five is
   \(\Pi_s=\langle\alpha_s,\beta_s\rangle\), where
   \[
   \alpha_s=x^se^2,\qquad
   \beta_s=2s x^{s-1}ye^2+3x^sef.
   \tag{2.2}
   \]
   No three-dimensional coefficient space at these depths has
   quadratic shadow at most five.
3. The only \(B\)-stable individual lines of shadow at most
   five, for \(s\ge2\), are
   \(\mathbb C\alpha_s,\mathbb C\theta_s,
   \mathbb C\zeta_s\), where
   \[
   \begin{aligned}
   \theta_s&=x^{s-1}(ye^2-xef),\\
   \zeta_s&=x^{s-1}(ze^2-2yef+xf^2)
   +2(s+1)(s+3)\Delta x^{s-2}e^2.
   \end{aligned}
   \tag{2.3}
   \]
   The latter two have quadratic annihilator exactly
   \(\mathbb Cx^2\); \(\alpha_s\) has annihilator
   \(xS_1\).

The full
[depth-one classification](../../20261029-pfaffian-five-shadow/work/five-shadow-planes.md)
adds the following facts at \(s=1\). The unique
\(B\)-stable five-shadow plane is \(\Pi_1\). Every
coefficient space of dimension at least two and shadow at most five
lies in a unique three-space \(G_L\), parametrized equivariantly
by the null conic of body forms \([L]\). Thus the only
\(B\)-stable three-space in that locus is \(G_x\), and
there are no spaces of dimension four or greater. The highest
coefficient lines are

\[
\mathbb C\alpha_1,\quad\mathbb C\theta_1,\quad
\mathbb C\kappa_0,
\qquad\kappa_0=ze^2-2yef+xf^2.
\tag{2.4}
\]

Their individual shadows are respectively three, five, and six;
\(\operatorname{Ann}_2\theta_1=\mathbb Cx^2\).
In particular only the first two occur in the five-shadow line
locus. The rank-six assertion for \(\kappa_0\) uses its
nonzero maps on both summands of \(S_2=V_4\oplus V_0\),
as proved in that reference, rather than a finite-parameter test.

On the auxiliary side take

\[
E=u\partial_v,\quad F=v\partial_u,\quad
H=u\partial_u-v\partial_v.
\tag{2.5}
\]

The invariant symmetric form on the even symmetric power \(U\)
identifies these skew-adjoint operators with actual alternating
maps \(U\to U^*\). The net (1.4) is invariant under the
diagonal body and auxiliary \(\operatorname{SL}_2\), with
no independent compound coefficients. Its complete coefficient
table and the equivariance check are in
[depth-one-representation.md](depth-one-representation.md), §§2–3.

Abbreviate operators on the alternating two-factor representation by

\[
\begin{gathered}
HH=H_1H_2,\quad EE=E_1E_2,\quad
FH=F_1H_2+H_1F_2,\\
FE=F_1E_2+E_1F_2,\quad
HE=H_1E_2+E_1H_2,\quad
R=E_1+E_2,\quad D=F_1+F_2.
\end{gathered}
\tag{2.6}
\]

Every auxiliary highest vector is a scalar multiple of exactly one

\[
v_J=\mathfrak d^{\,n}(u_1u_2)^J,
\quad \mathfrak d=u_1v_2-v_1u_2,
\quad n=2h-J,
\quad J=1,3,\ldots,2h-1.
\tag{2.7}
\]

These have weight \(2J\), and each odd spin occurs once in
\(A\). No even auxiliary highest spin occurs. In particular
there is no highest vector of weight \(2J-2\). All of these
facts follow from the explicit decomposition in the companion
proof, §4.

## 3. Uniform injection on the canonical plane at every depth

**Proposition 3.1.** For all \(h\ge2\) and \(s\ge1\),
the fixed actual net (1.4) is injective on
\(A\otimes\Pi_s\).

**Proof.** The complete five-dimensional quadratic target of
\(\Pi_s\) has independent basis

\[
y^2\alpha_s,\quad yz\alpha_s,\quad z^2\alpha_s,
\quad yz\beta_s,\quad z^2\beta_s.
\tag{3.1}
\]

Its exact relations are

\[
x\alpha_s=0,\qquad
x\beta_s=-(s+3)y\alpha_s,\qquad
y^2\beta_s=-\tfrac32yz\alpha_s.
\tag{3.2}
\]

Combining this full table with the literal compound of (1.4), the
source \(P\otimes\alpha_s+Q\otimes\beta_s\) has
zero image precisely when

\[
\begin{aligned}
HH P+(s+3)FH Q&=0,\\
HE P+\bigl((s+3)FE-\tfrac32HH\bigr)Q&=0,\\
EE P&=0,\\
HE Q&=0,\\
EE Q&=0.
\end{aligned}
\tag{3.3}
\]

The plane is \(B\)-stable, with

\[
E_B\alpha_s=0,\qquad
E_B\beta_s=(2s+3)\alpha_s.
\tag{3.4}
\]

If the restricted kernel were nonzero, its \(B\)-stability
would supply a highest weight vector \((P,Q)\). It satisfies

\[
RQ=0,\qquad RP=-(2s+3)Q.
\tag{3.5}
\]

Suppose first \(Q\ne0\). Rescale so that \(Q=v_J\).
Because \(RDv_J=2Jv_J\), and there is no auxiliary
highest vector of weight \(2J-2\), equation (3.5) forces

\[
P=-\frac{2s+3}{2J}Dv_J.
\tag{3.6}
\]

The last equation of (3.3), together with

\[
EEv_J=
\begin{cases}
-n(n-1)\mathfrak d^{\,n-2}(u_1u_2)^{J+2},&n\ge3,\\
0,&n=1,
\end{cases}
\tag{3.7}
\]

forces \(n=1\) and \(J=2h-1\).

On the affine chart \(u_1=u_2=1\), put
\(t_i=v_i\), \(\tau=t_1+t_2\), and \(d=t_2-t_1\).
Then

\[
Q=d,\qquad P=-\tfrac{2s+3}{2}\tau d,
\quad HH(\tau d)=(J-3)(J+1)\tau d,
\quad FH(d)=J(J+1)\tau d.
\tag{3.8}
\]

The first raw equation in (3.3) is therefore

\[
\boxed{
\tfrac32(J+1)(J+2s+3)\tau d
=6h(h+s+1)\tau d\ne0.}
\tag{3.9}
\]

This is a contradiction at every indicated \(h,s\).

If \(Q=0\), the highest vector \(P\ne0\) is some
\(v_J\). The equation \(EE P=0\) again forces
\(n=1,J=2h-1\). The first equation becomes

\[
HH P=4h(h-1)P\ne0,
\tag{3.10}
\]

because \(h\ge2\). This excludes the other case and
proves the entire plane injection. \(\square\)

## 4. The other Borel-fixed coefficient lines

**Proposition 4.1.** For every \(h\ge2,s\ge1\), the
net (1.4) is injective on \(A\otimes\mathbb C\gamma\)
for every \(B\)-fixed critical coefficient line with quadratic
shadow at most five.

**Proof.** The line \(\mathbb C\alpha_s\) is already
contained in \(\Pi_s\), so Proposition 3.1 applies.
The only other lines are \(\theta_s\), and also
\(\zeta_s\) when \(s\ge2\). Their precise quadratic
annihilator is \(\mathbb Cx^2\). Consequently the five
nonzero quadratic outputs are independent, and a raw-kernel vector
\(P\otimes\gamma\) must in particular obey

\[
HH P=0,\qquad EE P=0.
\tag{4.1}
\]

Here the entire restricted raw kernel is \(B\)-stable,
because the coefficient line is \(B\)-stable and the actual
compound is equivariant. If it were nonzero it would contain an
auxiliary highest vector \(P=v_J\). Formula (3.7) then
forces \(n=1\), and (3.10) contradicts the first equation
of (4.1).

Only the highest vectors in the restricted raw kernel were tested.
No assertion that \(\ker HH\cap\ker EE\) vanishes on
the entire auxiliary representation is needed. \(\square\)

## 5. One projective incidence retains every coefficient rank

For \(a\in A\otimes M^{(s)}_s\), define the linear map

\[
\Phi_a:S_2\otimes A^*\longrightarrow M^{(s)}_{s+2},
\qquad \Phi_a(Q\otimes\lambda)
=Q\cdot(\lambda\otimes1)a.
\tag{5.1}
\]

Its image is exactly \(S_2\mathcal S(a)\), so
\(\operatorname{rank}\Phi_a=\sigma_2(a)\). Its matrix
entries are linear in the full tensor \(a\). Thus

\[
\mathcal X_s=
\{[a]\in\mathbb P(A\otimes M^{(s)}_s):
K_{\Omega_*}^{(s)}a=0,\quad
\operatorname{rank}\Phi_a\le5\}
\tag{5.2}
\]

is a closed projective subset. It is stable under the diagonal
\(B\)-action: the compound is equivariant, while the
coefficient-space construction and full body multiplication
commute with the invertible body and auxiliary actions.

If \(\mathcal X_s\) were nonempty, it would contain a
\(B\)-fixed projective tensor line. This fixed-point fact can
be proved directly in the ambient finite-dimensional representation.
Starting with any nonzero representative, take the last nonzero
raising coefficient in \(\exp(tE)\) as \(t\) goes to
infinity. The resulting projective point is fixed by the raising
subgroup and remains in the closed locus. A subsequent torus limit
selects an extremal weight component and remains raising-fixed,
because the torus normalizes that subgroup. The final point is
\(B\)-fixed and still lies in \(\mathcal X_s\).

Let \([a]\) be such a point. Its coefficient space
\(\mathcal S(a)\) is \(B\)-stable. Indeed, applying an
invertible operator to the auxiliary factor does not change the
coefficient span, whereas the body action transports that span;
the diagonal action fixes \([a]\). Let
\(r_a=\dim\mathcal S(a)\). The complete body results in
§2 now give an exhaustive list.

- If \(r_a=1\), its coefficient line is one of those in
  Proposition 4.1, which excludes \(a\).
- If \(r_a=2\), the unique \(B\)-fixed five-shadow
  plane is \(\Pi_s\), including \(s=1\). Proposition
  3.1 excludes \(a\).
- If \(r_a\ge3\), there are no such spaces at any
  \(s\ge2\). At \(s=1\), the only possibility is
  \(r_a=3\) and \(\mathcal S(a)=G_x\). To see the
  last assertion, the unique \(G_L\) containing the space
  is equivariantly parametrized by \([L]\), so stability
  forces the unique \(B\)-fixed null direction \([x]\).
  The complete fixed-net injection on \(A\otimes G_x\)
  is proved in [depth-one-representation.md](depth-one-representation.md),
  §§2–7, again excluding \(a\).

There is therefore no point in \(\mathcal X_s\). This
proves (1.5) for the single fixed net (1.4), at every positive
depth. The argument includes rank drops inside the projective
locus; it does not replace a rank-three source by a collection
of unrelated rank-one tests.

## 6. Simultaneous generic openness

Let \(\mathcal N=S_1\otimes\Lambda^2U^*\) be the
affine space of actual ternary alternating nets. Form

\[
\mathcal I_s=
\{(\Omega,[a])\in
\mathcal N\times\mathbb P(A\otimes M^{(s)}_s):
K_\Omega^{(s)}a=0,\quad
\operatorname{rank}\Phi_a\le5\}.
\tag{6.1}
\]

The compound entries are polynomial in the same three alternating
matrix coefficients of \(\Omega\). Hence \(\mathcal I_s\)
is closed. Projection to \(\mathcal N\) is proper, since
the second factor is projective, so its image is closed. Section
5 proves that \(\Omega_*\) lies outside this image.
Its complement is the required nonempty Zariski open.

For any finite collection of depths, the same \(\Omega_*\)
avoids every bad image, so the intersection of these opens is
nonempty. Taking \(1\le s\le h-1\) gives the physical
simultaneous statement. The openness argument concerns all
coefficient spans in the closed five-shadow locus, not only the
canonical Borel-fixed spans used to prove that one actual witness
exists. This completes Theorem 1.1.

## 7. Full symplectic multiplicities and projection from an actual raw source

Let \(W_s\) be the complete symplectic multiplicity space at
depth \(s\). On the full positive-depth second-label-two source

\[
\mathcal B_2^+=
\bigoplus_{s=1}^{h-1}W_s\otimes M^{(s)}_s,
\tag{7.1}
\]

the compound acts as the identity on every \(W_s\), with
the same actual \(\Omega\) in every summand. Choose a net
in the common open of §6.

Suppose a full actual raw source has zero second-compound image
and global quadratic shadow at most five. Project to one depth
of (7.1) and apply an arbitrary linear functional on its entire
\(W_s\). The resulting tensor \(a_{s,\lambda}\) still
satisfies the same actual raw equation. Its quadratic shadow is
a linear projection of the global shadow and is therefore at most
five. Theorem 1.1 gives \(a_{s,\lambda}=0\) for every
\(s,\lambda\). Thus

\[
\boxed{
\text{the whole positive-depth second-label-two projection
of such a raw source is zero}.}
\tag{7.2}
\]

This includes every coefficient rank and every correlation between
the auxiliary and symplectic factors. No previous rank-one
exclusion with a larger lower bound on \(q\) is required:
the new conclusion already holds for every odd \(q\ge5\).

The depth-zero adjacent primitive is a separate module. Its
[complete actual injection](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md),
equation (16), is proved on a nonempty generic net open for
every \(h\ge2\). The larger bound \(h\ge3\) in that
reference concerns its further combination with the bare scalar
channel, rather than the adjacent primitive itself.

Intersect its adjacent-primitive open with the open in §6. The
intersection is nonempty because the actual net space is
irreducible. The present spin net need not itself witness the
depth-zero theorem. Applying the full adjacent injection together
with (7.2) gives the following sharper conclusion.

**Corollary 7.1.** For every odd \(q\ge5\), a nonempty
generic actual-net open has this property: any complete raw
second-compound source of global quadratic shadow at most five
has zero entire second-label-two projection,

\[
\boxed{
\operatorname{pr}_{b=2}(a)=0,
\qquad
\mathcal B_2=\bigoplus_{s=0}^{h-1}W_s\otimes M^{(s)}_s.}
\tag{7.3}
\]

There is no restriction on coefficient rank, positive versus zero
depth, or symplectic multiplicity in this corollary. The source
may have arbitrary other body-label projections.

The conclusions (7.2)–(7.3) are raw-source projection statements. Full
eta need not preserve the body decomposition. An application to
actual eta cohomology must retain the full incoming image,
eta-boundaries, primitive corrections, target primitive terms,
and spectator coefficients when obtaining the raw equation.
Sources of larger quadratic shadow and other body labels remain,
as do the subsequent higher terms of the corrected differential
and the final passage to the original kernel equality. The theorem
does not by itself prove the first wall or generic R-charge
concentration.
