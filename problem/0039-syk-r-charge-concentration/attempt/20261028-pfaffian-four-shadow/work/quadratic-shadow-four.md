# The full null-annihilator window and the higher-label four-shadow exclusion

Date: 2026-10-28. Status: the free null-annihilator window, its
all-required-compound injection, the constant-quadratic-rank-three
plane theorem, and the higher-second-label four-shadow exclusion
below are proved. These retain the actual body presentation and the
restriction of the same net. The full second compound and RC are not
proved.

## 1. The actual body and the exact free window

Let $q=2h+1$, $r=h+1$, and $Z=E_{2r}\otimes H_2$. Write
$S=\mathbb C[x,y,z]$ for the three actual invariant two-forms, with
$x=B_+$ singular and

\[
D(x)=2y,\quad D(y)=z,\quad D(z)=0,\qquad D(e)=f,\quad D(f)=0.
\tag{1.1}
\]

For the full body channel $M=M_{a,b}$ put $s=r-a-b$. Suppress only
its fixed determinant twist, and retain its complete generator space
$G=\operatorname{Sym}^bH$. Its actual presentation and first syzygy
degree are

\[
S(-s-1)\otimes\operatorname{Sym}^{2s+b+2}H
\xrightarrow{\mathcal C}S\otimes G\longrightarrow M\longrightarrow0,
\qquad
\text{first syzygy degree }s+b+2.
\tag{1.2}
\]

Both statements, including the literal first relation
$x^{s+1}e^b$, are inherited from the
[full body presentation](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md)
and
[minimal resolution](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-tor.md).
Relative degrees are ordinary polynomial degrees after removing the
bottom physical degree $2a+b$.

Put $R=\mathbb C[y,z]$ and $N=\operatorname{Ann}_x M$. Define the
complete first relations $R_j$ by

\[
(x+2ty+t^2z)^{s+1}(e+tf)^b
=\sum_{j=0}^{2s+b+2}t^j R_j.
\tag{1.3}
\]

For $0\le j\le s$, every term of $R_j$ is divisible by the polynomial
variable $x$. Set

\[
v_j=\left[R_j/x\right]\in M_s.
\tag{1.4}
\]

This division takes place in the free polynomial presentation before
passing to the actual body quotient. No body wedge operator is
inverted. By construction $xv_j=0$.

**Theorem 1.1 (full null-annihilator window).** There is no
$x$-annihilator below relative degree $s$. For every $0\le t\le b$,
the literal map

\[
\boxed{
R_t^{\,s+1}\xrightarrow{\sim}N_{s+t},\qquad
(p_0,\ldots,p_s)\longmapsto\sum_{j=0}^s p_j(y,z)v_j
}
\tag{1.5}
\]

is an isomorphism. These maps commute with multiplication by $y,z$
whenever both degrees remain in the displayed window.

This is a statement about the entire actual multiplicity module,
not just the $s=0$ polynomial realization. Tensoring (1.5) with the
full symplectic factor retains every body multiplicity.

### 1.1 The specialized Cartan map has no early active syzygy

Put $d=s+1$. Modulo $x$, the first $d$ relation columns
$R_0,\ldots,R_{d-1}$ vanish. The other $d+b+1$ columns are the
coefficients of

\[
(2y+tz)^d(e+tf)^b.
\tag{1.6}
\]

Their map $\Phi:R^{d+b+1}\to R^{b+1}$ has entry in row $j$ and
column $k$, with $0\le j\le b$ and $0\le k\le d+b$,

\[
\Phi_{jk}
=\binom bj\binom d{k-j}(2y)^{d-k+j}z^{k-j},
\tag{1.7}
\]

with out-of-range binomial terms zero. This matrix is an exact
directional-derivative matrix. To a column vector $(a_k)$ associate

\[
F(X,Y)=\sum_{k=0}^{d+b}
\frac{b!\,a_k}{(d+b-k)!\,k!}\,X^{d+b-k}Y^k.
\tag{1.8}
\]

Then $\Phi(a_k)=0$ if and only if

\[
(2y\partial_X+z\partial_Y)^dF=0.
\tag{1.9}
\]

The factorials in (1.8) verify (1.7) term by term; every factor is
nonzero in characteristic zero.

Over the fraction field $\mathbb C(y,z)$, the kernel of the
directional derivative (1.9) on binary forms of degree $d+b$ consists
exactly of the forms divisible by

\[
(zX-2yY)^{b+1}.
\tag{1.10}
\]

Indeed choose one linear coordinate killed by the derivative and one
on which it is nonzero. Only powers less than $d$ of the second
coordinate can occur, giving precisely (1.10).

The polynomial $zX-2yY$ is primitive over $\mathbb C[y,z]$.
Unique factorization therefore makes divisibility by (1.10) over the
fraction field divisibility in $R[X,Y]$ itself. Consequently a
nonzero homogeneous polynomial vector in $\ker\Phi$ must have
coefficient degree at least $b+1$:

\[
\boxed{(\ker\Phi)_t=0\qquad(0\le t\le b).}
\tag{1.11}
\]

The claim uses the original Cartan matrix; it is not a rank assertion
for a generic replacement of that matrix.

### 1.2 Exact generation and independence

Let $n\le s+b$, and let $\alpha\in M_n$ satisfy $x\alpha=0$.
Choose a representative $a\in S_n\otimes G$. If $n<s$, there is no
relation in degree $n+1$, so $xa=0$ in the free polynomial module,
and $\alpha=0$.

For $n\ge s$, the annihilator equation gives

\[
xa=\mathcal C u,\qquad
u\in S_{n-s}\otimes\operatorname{Sym}^{2s+b+2}H.
\tag{1.12}
\]

The relation map in this degree is injective: its output degree is
$n+1\le s+b+1$, below the first syzygy shift $s+b+2$ in (1.2).
Reduce (1.12) modulo $x$. The active columns satisfy (1.11), because
$n-s\le b$. Hence the reduction of $u$ is supported only in the
first $s+1$ vanishing columns. There are uniquely determined
$p_j\in R_{n-s}$ and a polynomial vector $w$ such that

\[
u=\sum_{j=0}^s p_j E_j+xw,
\tag{1.13}
\]

where $E_j$ denotes the relation-basis vector mapping to $R_j$.
Dividing the polynomial identity (1.12) by $x$ gives

\[
a=\sum_{j=0}^s p_j(R_j/x)+\mathcal C w.
\tag{1.14}
\]

Thus (1.5) is onto.

If $\sum p_jv_j=0$, lift that equation to the free presentation and
multiply by $x$. It gives

\[
\mathcal C\left(\sum_{j=0}^s p_jE_j-xw\right)=0
\]

in the same syzygy-free degree. Injectivity in (1.2) implies
$\sum p_jE_j=xw$; reducing modulo $x$ gives every $p_j=0$.
This proves independence and Theorem 1.1. Compatibility with $y,z$
follows from the fixed polynomial generators (1.4).

## 2. All required actual compounds are injective on a common null annihilator

Let $\Omega(x,y,z)$ be one actual ternary alternating net on $U$,
$\dim U=2h+1$, whose rank is $2h$ at every projective coefficient
point. This is the inherited height-three Pfaffian open. Its
restriction to **every** coefficient line has constant corank one.

The saved
[binary compound theorem](../../20261028-pfaffian-pencil-closure/work/binary-compound-gap.md)
gives, for the restriction $\overline\Omega=\Omega|_{x=0}$,

\[
\ker\Lambda^k\overline\Omega
\simeq
\bigoplus_j
\mathcal O(j-h)^{\binom hj\binom h{k-1-j}}.
\tag{2.1}
\]

In particular there is no nonzero polynomial source of coefficient
degree $d<h-k+1$ when $1\le k\le h$.

**Theorem 2.1 (all required compounds on a null annihilator).**
For every $1\le k\le h$, and every nonzero singular body form
$L\in S_1$,

\[
\boxed{
\ker(\Lambda^k\Omega)\cap
\bigl(\Lambda^kU\otimes
\operatorname{Ann}_L\Lambda^{2r-k}(Z\oplus\mathbb C\zeta)\bigr)=0.
}
\tag{2.2}
\]

The compound in (2.2) has target
$\Lambda^kU^*\otimes\Lambda^{2r+k}(Z\oplus\mathbb C\zeta)$.
The spectator $\zeta$ is retained and is trivial for the body action.
The assertion holds simultaneously for every singular $L$ for this
same constant-rank net. It concerns all coefficient ranks.

**Proof.** A body $\operatorname{SL}_2$ coordinate change takes $L$
to $x$ and changes only the coefficient coordinates of the same net.
Work separately in each complete body channel and spectator sector.
Let $\varepsilon=0$ or $1$ according as the source contains $\zeta$.
The source relative degree in $M_{a,b}$ is

\[
n=s+\frac{b-k-\varepsilon}{2}.
\tag{2.3}
\]

It occurs only with the appropriate parity. If $b<k+\varepsilon$,
then $n<s$, and Theorem 1.1 says its $x$-annihilator is zero.
Otherwise put

\[
d=\frac{b-k-\varepsilon}{2}\ge0.
\]

Both the source and its $k$-step target lie in the exact free window:

\[
n=s+d,\qquad n+k=s+\frac{b+k-\varepsilon}{2}\le s+b.
\tag{2.4}
\]

Thus Theorem 1.1 identifies the whole source annihilator with
$s+1$ copies of $R_d$, and its target image with the corresponding
independent copies in $R_{d+k}$. All terms containing $x$ kill the
source. The compound equation in each copy becomes the literal
polynomial identity

\[
\bigl(\Lambda^k\overline\Omega(y,z)\bigr)A_j(y,z)=0,
\qquad A_j\in\Lambda^kU\otimes R_d.
\tag{2.5}
\]

No body relation through the target degree is omitted by this
identification.

Finally $b\le r=h+1$, and $1\le k\le h$, so

\[
d\le\frac{h+1-k-\varepsilon}{2}<h-k+1.
\tag{2.6}
\]

The gap (2.1) forces every $A_j=0$. The argument is independent of
the full symplectic multiplicity factor and applies to both spectator
sectors. It proves (2.2). The line used in (2.5) may depend on the
source, since (2.1) holds for every line of the fixed net.
$\square$

For a nonsingular $L$, the source annihilator in (2.2) is already
zero by ordinary symplectic Lefschetz, since each $Z$ source degree
is below $2r$. Thus the same conclusion holds for every nonzero
actual body form.

In particular, for $h\ge2$ (odd $q\ge5$), the full raw second
compound has no nonzero source all of whose body coefficients are
annihilated by one body form. This is stronger than the inherited
$s=0$ special-family statement and stronger than an exclusion only
at coefficient rank two.

The theorem is a source-subspace result. It does not assert that
arbitrary compound kernels possess a common body annihilator, and
therefore does not prove any full compound or first-wall theorem.

## 3. A non-scalar plane of constant individual quadratic rank three has a common null form

Return to the second-compound critical degree $2r-2$, and write

\[
\mathcal B_+=S_1\Lambda^{2r-4}Z.
\]

The preceding attempt's
[individual rank-three theorem](../../20261028-pfaffian-response-nine/work/quadratic-net-reduction.md)
proves that a nonzero coefficient in $\mathcal B_+$ supported in
positive-second-label body channels, with quadratic image dimension
three, has

\[
\operatorname{Ann}(\gamma)_2=L_\gamma S_1,\qquad
L_\gamma\gamma=0,
\tag{3.1}
\]

for a unique singular line $\mathbb C L_\gamma$.

**Theorem 3.1.** Let $\mathcal S=\langle\alpha,\beta\rangle$ be a
two-plane in the sum of the positive-second-label channels of
$\mathcal B_+$. If every nonzero member has individual quadratic
image dimension three, then there is one singular $L$ with

\[
\boxed{L\mathcal S=0.}
\tag{3.2}
\]

There is no hypothesis on the dimension of the **joint** quadratic
target in this theorem.

**Proof.** Let $T=S_2\mathcal S$. Over the parameter line
$\mathbb P(\mathcal S)$, the actual multiplication maps form a
constant-rank-three morphism

\[
S_2\otimes\mathcal O
\longrightarrow T\otimes\mathcal O(1).
\tag{3.3}
\]

The unique lines $\mathbb C L_\gamma$ vary algebraically, because
they are the constant-rank-one kernel of the linear multiplication
map of each $\gamma$. They define a line subbundle

\[
\mathcal L=\mathcal O(-e)\subset S_1\otimes\mathcal O.
\]

By (3.1), multiplication of polynomials identifies the kernel of
(3.3) with $\mathcal L\otimes S_1=\mathcal O(-e)^3$. Its image
bundle $\mathcal E$ therefore has rank three and degree $3e$.
But

\[
\mathcal E(-1)\subset T\otimes\mathcal O,
\]

so its determinant has degree at most zero: its nonzero determinant
map is a morphism
$\mathcal O(3e-3)\to\Lambda^3T\otimes\mathcal O$.
Consequently $e\le1$.

On the other hand the morphism
$\mathbb P^1\to\mathbb P(S_1)$ defined by $\mathcal L$ takes values
in the smooth singular body conic. Its pullback degree $e$ is zero
if it is constant and is a positive even integer otherwise.
Hence $e=0$, and $L_\gamma$ is constant. This proves (3.2).
$\square$

Combining Theorems 2.1 and 3.1 excludes every such coefficient plane
from an actual raw second-compound source. It is not necessary to
derive a small linear shadow first. The exact free window supplies
the complete binary model for all its body channels.

The same conclusion holds for a coefficient space of arbitrary
dimension: if every nonzero member is supported in positive second
labels and has quadratic rank three, then the space has one common
singular annihilator. For a one-dimensional space this is (3.1).
Otherwise fix a nonzero member and apply Theorem 3.1 to each plane
through it. Uniqueness in (3.1) makes all resulting annihilator
lines equal. Consequently Theorem 2.1 excludes this entire
constant-individual-rank-three coefficient-space locus at every
coefficient rank.

## 4. Four-point complete intersections detect every second label at least four

The full presentation gives a further uniform annihilator theorem.
This is useful because an individual quadratic image of dimension
four has a two-dimensional quadratic annihilator.

**Lemma 4.1.** Let $Q_1,Q_2\in S_2$ be coprime quadrics. For every
even $b=2c\ge4$ and every allowed $s$,

\[
\boxed{
\{\gamma\in(M_{a,b})_{s+c-1}:
Q_1\gamma=Q_2\gamma=0\}=0.
}
\tag{4.1}
\]

All symplectic multiplicities and mixtures of the indicated channels
are included.

**Proof.** The quadrics form a complete intersection defining a
length-four projective scheme $\Gamma$, with every possible
nonreduced structure retained. Its saturated coordinate ring
$R_\Gamma=S/(Q_1,Q_2)$ has

\[
(R_\Gamma)_n\simeq
H^0(\Gamma,\mathcal O_\Gamma(n))
\quad(n\ge2),\qquad
\dim(R_\Gamma)_n=4\quad(n\ge2).
\tag{4.2}
\]

These facts follow from the exact complete-intersection resolution
$0\to S(-4)\to S(-2)^2\to S\to R_\Gamma\to0$.

Sheafifying the complete relation map (1.2) gives a surjection onto
its generator bundle, since $M$ has finite length. Restrict it to
$\Gamma$, twist by
$n'=s+c+1$, and take sections. Restriction is right exact, and
sections on a finite scheme are exact. Both relevant coefficient
degrees, $c$ and $s+c+1$, are at least two. Hence (4.2) identifies
the section map exactly with

\[
(R_\Gamma)_c\otimes\operatorname{Sym}^{2s+b+2}H
\longrightarrow
(R_\Gamma)_{s+c+1}\otimes\operatorname{Sym}^bH.
\]

It is onto. Therefore
$(M/(Q_1,Q_2)M)_{s+c+1}=0$.
The actual graded self-duality of $M$ pairs complementary relative
degrees summing to $2s+b$. Its dual is precisely the simultaneous
annihilator in degree
$2s+2c-(s+c+1)=s+c-1$, proving (4.1).
$\square$

The bound $b\ge4$ is essential to this proof: at $b=2$ the relation
coefficient degree is one, where the coordinate ring in (4.2) has
dimension three instead of the section dimension four.

### 4.1 Common-factor quadratic pencils on non-scalar channels

Suppose a coefficient $\gamma$ is supported entirely in positive
second labels and is killed by two independent quadrics
$L\ell_1,L\ell_2$ with a common factor. The vector $L\gamma$ has
physical degree $2r$ and is killed by the two-plane
$\langle\ell_1,\ell_2\rangle$.

The exact
[two-form annihilator theorem](../../20261028-pfaffian-pencil-closure/work/two-form-koszul.md)
states that the common annihilator of any body two-plane in physical
degree $2r$ contains **only scalar** body channels. Multiplication
preserves the body label, so

\[
L\gamma=0.
\tag{4.3}
\]

If $\gamma\ne0$, Lefschetz makes $L$ singular; the three-dimensional
space $L S_1$ is then contained in $\operatorname{Ann}(\gamma)_2$.
Consequently a non-scalar coefficient of individual quadratic rank
exactly four cannot have a common-factor quadratic annihilator.

It follows from Lemma 4.1 that

\[
\boxed{
\text{A coefficient supported entirely in }b\ge4
\text{ has no individual quadratic rank four.}
}
\tag{4.4}
\]

Within the positive ideal, every nonzero such coefficient has rank
at least three by the inherited quadratic-rank-at-most-two theorem.
If its rank is at most four, its rank is therefore exactly three
and its annihilator has the form (3.1).

More generally, a rank-four coefficient supported in arbitrary
positive second labels can have components only at $b=2$:
its coprime annihilator kills all $b\ge4$ projections by (4.1).

## 5. Consequence for actual sources with joint quadratic shadow at most four

**Theorem 5.1.** On the inherited actual-net open, for every odd
$q\ge9$, a raw second-compound source, at any coefficient rank, whose
full coefficient space $\mathcal S$ satisfies

\[
\dim(S_2\mathcal S)\le4
\tag{5.1}
\]

has zero projection to every body type with $b\ge4$. This includes
all its symplectic multiplicities and mixtures.

**Proof.** Project the full source to the sum of its $b\ge4$ body
types. The projected compound equation is still the literal raw
equation for the same net. A nonzero projected source has a nonzero
coefficient space $\mathcal S'$ of some dimension.

Every nonzero member of $\mathcal S'$ has quadratic image at most
four by (5.1), and at least three by the positive-ideal rank floor.
Equation (4.4) excludes rank four. Hence every nonzero member has
individual rank three. The arbitrary-dimensional consequence of
Theorem 3.1 gives one common singular annihilator, and Theorem 2.1
excludes the entire projected raw source. This contradiction proves
the theorem.
$\square$

For coefficient planes there is also a useful projection
observation: if a nonzero body projection had source rank one,
its projected quadratic image would have dimension at least three.
The quadratic images of a nonzero source vector in its kernel,
also of dimension at least three, lie in the kernel of the target
projection. A joint target of dimension at most four cannot
contain both. Thus every nonzero body projection of such a
positive-ideal plane is injective on the source plane.

The previously established response-nine exclusion and literal
correlation $D_a\subset\ker C_K$ imply that a hypothetical
$c(K)=8$ rank-two source has joint quadratic shadow exactly four.
Theorem 5.1 removes every $b\ge4$ component of such a source. Any
additional removal of scalar channels must be supplied by a
separate scalar-plane argument. After that removal, only the
$b=2$ body channels remain.

The surviving $b=2$ case is a real boundary of Lemma 4.1; it is
not permissible to replace degree-one coordinate sections on a
length-four scheme by its full four-dimensional section space.
No conclusion about that remaining layer is asserted in this
note.

## 6. Scope and retained obligations

The strongest source theorem here, Theorem 2.1, covers all required
ordinary compounds on a full common body annihilator, including
the spectator and every coefficient rank. It neither proves that
an arbitrary source has such an annihilator nor proves complete
compound injectivity.

The coefficient-plane results are statements about the raw
second-compound kernel. Passage from an $\eta$-boundary equation
to that raw equation still uses the inherited full cubic-primitive
theorem and spectator reduction. Full $\eta$ does not preserve
the body-type decomposition. All incoming images, boundaries,
primitive corrections, correlated coefficient-span incidence, and
higher terms of the corrected differential remain in the original
first-wall problem.

The arguments use the exact actual Cartan matrix, its complete
syzygy shift, and the restriction of the same alternating net.
There is no finite physical-parameter rank experiment or
replacement by independent compound coefficients.
