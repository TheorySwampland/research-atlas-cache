# Response-eight closure, complete common-annihilator injection, and zero-pairing secants

Date: 2026-10-28. These are uniform partial results for the actual
Pfaffian-complex route. The full second compound, the first wall, and
all-parameter generic R-charge concentration remain open.

## 1. Main outcome

**Theorem A.** For every odd $q\ge9$, a nonempty open of actual ternary
alternating nets has no coefficient-rank-two raw second-compound
source with $c(K)=8$. Together with the preceding response-nine
closure, every surviving rank-two raw source satisfies

\[
\boxed{c(K)\le7.}
\tag{1.1}
\]

The proof treats the complete four-dimensional joint body target,
including all nonreduced four-point schemes, every symplectic
multiplicity, and mixing of body channels. It uses the compound
coefficients of one actual matrix throughout.

Two further uniform results are proved:

- All required ordinary compounds $1\le k\le h$ are injective on
  the entire source killed by a common nonzero body form, with
  all coefficient ranks and the spectator retained. The second
  compound statement holds already for odd $q\ge5$ on the
  constant-corank-one net open.
- For every odd $q\ge11$, the zero-pairing Pfaffian secant-member
  auxiliary pencils with $A_0\wedge B=0$ are excluded. Combined
  with the previous batch, all Pfaffian tangent and secant members
  satisfying that wedge condition are now covered.

The prioritized first wall is still

\[
\ker(C\wedge:\Lambda^{q+1}V\to\Lambda^{2q+1}V)=C\wedge V,
\qquad \dim V=3q+3,\quad q\ge11\text{ odd}.
\tag{1.2}
\]

The new results do not yet establish (1.2).

## 2. Fixed actual source and response

Put $q=2h+1$, $r=h+1$, $\dim U=q$, and $Z=E_{2r}\otimes H_2$.
The ring $S=\operatorname{Sym}(\operatorname{Sym}^2H)$ acts on the
body by the three actual invariant two-forms. For one net
$\Omega(x)=\sum_i x_i\Omega_i$, the inherited spectator reduction
leaves the full raw source

\[
X_\Omega=\ker\left[
\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow
\Lambda^2U^*\otimes\Lambda^{q+3}Z
\right].
\tag{2.1}
\]

All its coefficients lie in the summed positive ideal
$\mathcal B_+=S_1\Lambda^{q-3}Z$.
For a rank-two tensor
$A\otimes\alpha+B\otimes\beta$, write
$K=\langle A,B\rangle$ and
$\mathcal S=\langle\alpha,\beta\rangle$.
Retain the literal maps

\[
C_K:K\otimes S_2^*\to\Lambda^2U^*,\qquad
c(K)=\operatorname{rank}C_K,\qquad
D_a=\operatorname{im}m_{\mathcal S}^*\subset\ker C_K.
\tag{2.2}
\]

The source tensor identifies $K^*$ with $\mathcal S$ in this
inclusion. The previous batch proved
$\dim S_2\mathcal S\ge4$. Since the domain of $C_K$ has dimension
twelve, $c(K)=8$ would force

\[
\dim S_2\mathcal S=4,\qquad D_a=\ker C_K.
\tag{2.3}
\]

This equality, including its actual coefficient correlation, is
the starting point of the new closure. The inherited necessary
conditions $w(A)\ge4$ and
$c(K)\le3+\min_{A\ne0\in K}w(A)$ remain in force.

## 3. An exact free window for every body channel

The full body type $(2^a,1^b)$ has multiplicity module $M_{a,b}$,
with $s=r-a-b$. Its first relation is the Cartan orbit of
$x^{s+1}e^b$, and its first syzygy has relative degree $s+b+2$.
Take $x$ to be a singular body form and put
$N=\operatorname{Ann}_xM_{a,b}$.

**Theorem B.** The annihilator is zero below relative degree $s$,
and there is an exact action-compatible identification

\[
\boxed{
N_{s+t}\cong\mathbb C[y,z]_t^{\,s+1},
\qquad 0\le t\le b.
}
\tag{3.1}
\]

The generators are obtained by taking the first $s+1$ coefficients
of
$(x+2ty+t^2z)^{s+1}(e+tf)^b$ and dividing them by the polynomial
variable $x$ in the free presentation. No body wedge operator is
inverted.

Modulo $x$, the remaining Cartan matrix is exactly a directional
derivative of order $s+1$ on binary forms of degree $s+b+1$.
Its active kernel has coefficient degree at least $b+1$, because
its binary forms are divisible by
$(zX-2yY)^{b+1}$. The full first syzygy shift then proves both
generation and independence in (3.1). This supplies the complete
binary model through the target degree for every body channel.

For the $k$th compound and spectator sector
$\varepsilon\in\{0,1\}$, the relative source degree is
$s+(b-k-\varepsilon)/2$. If the annihilator is nonzero, both source
and target lie in (3.1), and its polynomial source degree is

\[
d=\frac{b-k-\varepsilon}{2}
\le\frac{h+1-k-\varepsilon}{2}<h-k+1.
\tag{3.2}
\]

The saved every-line binary compound theorem has no kernel in
these degrees. Therefore, for every $1\le k\le h$ and every
singular $L$ simultaneously for the same constant-rank net,

\[
\boxed{
\ker(\Lambda^k\Omega)\cap
\left(
\Lambda^kU\otimes
\operatorname{Ann}_L\Lambda^{2r-k}(Z\oplus\mathbb C\zeta)
\right)=0.
}
\tag{3.3}
\]

For nonsingular $L$ the source annihilator is already zero by
Lefschetz. This proves the claim for every nonzero body form.
All symplectic factors and coefficient ranks are included.

The full proof and the exact source restriction are in
[quadratic-shadow-four.md](../work/quadratic-shadow-four.md).
An arbitrary raw kernel is not asserted to possess a common
annihilator; (3.3) is not full compound injectivity.

## 4. Four-dimensional joint targets have only second label two

The reduction has separate scalar and positive-second-label parts.

For a scalar body depth $s\ge3$, the critical source is the free
space $S_{s-1}$, its one-step image is in free $S_s$, and the
two-step target is $S_{s+1}/\mathcal H_{s+1}$.

**Theorem C.** Every independent pair in this scalar source has
joint quadratic image at least five.

The proof uses the exact inverse-system Hilbert values.
A hypothetical quadratic image at most four and the free linear
image at least five contradict Macaulay growth for $s\ge5$.
For $s=3,4$, equality in the linear image forces
$f=p\ell$, $g=pm$ with $\deg p=s-2$. Their ordinary quadratic
span has dimension nine, while

\[
\dim\bigl(\mathcal H_d\cap pS_{d-e}\bigr)\le d-e+1
\quad(e=\deg p)
\tag{4.1}
\]

bounds its actual relation intersection by four. The estimate
follows by an invariant $\mathrm{SL}_2$ degeneration of $p$ to
a null power and an exact harmonic weight count.
See [scalar-four-shadow.md](../work/scalar-four-shadow.md).

Any nonzero functional projection of a coefficient plane with
joint quadratic target dimension at most five is injective:
a one-dimensional projection would have quadratic image at
least three, while the image of its nonzero kernel member would
supply another three dimensions in the target-projection kernel.
Thus Theorem C removes all scalar depths at least three from a
four-shadow plane. The inherited whole-channel first-interior
injection removes depth two from an actual raw source; depth one
does not meet the positive ideal.

For positive second labels, two coprime quadratic annihilators
define a length-four complete intersection. Restrict the **full**
Cartan presentation to that finite scheme. Its coordinate ring
agrees with its four-dimensional section space from degree two
on. For every $b=2c\ge4$, both relevant coefficient degrees
$c$ and $s+c+1$ are in that range. Surjectivity of the full
sheafified presentation and actual graded duality therefore
give zero critical annihilator.

A common factor in the two annihilators instead forces a linear
annihilator: after multiplying the critical coefficient by the
common factor, the resulting middle-degree two-form common
annihilator has only scalar types. Thus a non-scalar individual
quadratic-rank-four coefficient has coprime annihilators and no
$b\ge4$ projection.

Finally, any non-scalar coefficient space all of whose nonzero
members have individual quadratic rank three has one common
singular annihilator. On each parameter line its action kernel
is $\mathcal O(-e)^3$; the image embeds in a trivial bundle
after twisting by $-1$, so $e\le1$. The singular conic makes $e$
even, hence zero. Uniqueness unifies the annihilator across
arbitrary coefficient-space dimension. Equation (3.3) then
excludes its actual raw sources.

Consequently every raw source of joint quadratic shadow at most
four has zero $b\ge4$ projection, at every coefficient rank.
For rank two, combining this with the scalar reduction leaves
only $b=2$, with $s\ge1$.

## 5. The actual response-eight equation removes every rank-three member

Suppose a $c(K)=8$ source has a coefficient $\alpha$ of quadratic
rank three. The preceding complete individual classification gives
a singular $L$ with $L\alpha=0$.
Equation (2.3), projected onto the $A$ coordinate, gives

\[
\dim\ker C_B
=\dim D_a-\operatorname{rank}m_\alpha^*
=4-3=1,
\qquad w(B)=5.
\tag{5.1}
\]

Multiplying the literal raw equation by $L$ gives
$W_B(L\beta)=0$, where $W_B\subset S_2$ is the actual
five-dimensional coordinate span of $\Lambda^2\Omega\,B$.

The new middle-degree calculation in
[response-eight-geometry.md](../work/response-eight-geometry.md)
classifies this obstruction completely. A hyperplane of quadratic
relations is either the quadratic ideal of a point, or generates
all cubics. The point case is removed by the full Cartan
evaluation; the other case is removed by levelness except in two
low modules. The full relations remove $(s,b)=(0,4)$, while
$(s,b)=(1,2)$ can survive only for the fixed harmonic hyperplane
$W_B=\mathcal H_2$.

That last possibility is exactly

\[
\left(\sum_i\Lambda^2\Omega_i\right)B=0
\tag{5.2}
\]

in compatible Cartesian coordinates. The operator is the
**inherited** bare scalar-channel compound, already generically
invertible for odd $q\ge7$. Thus $L\beta=0$, and the common
annihilator theorem (3.3) excludes the entire source.

Every nonzero coefficient in a hypothetical response-eight plane
must therefore have quadratic rank exactly four. This step uses
the true middle degree and the full actual trace; it does not
misapply a critical-degree rank-one theorem after multiplication
by $L$.

## 6. Complete nonreduced four-point classification closes the residual

Take one nonzero functional projection of that plane to a
$b=2$ body module $M_{a,2}$. It remains a two-plane, has fixed
joint target dimension four, and every nonzero member has
quadratic rank four. Its quadratic annihilators give a regular
map

\[
\mathbb P^1\longrightarrow
\operatorname{Gr}(2,S_2)_{\rm coprime}.
\tag{6.1}
\]

The full relation gives an exact finite-scheme criterion.
Let $\Gamma$ be the complete intersection of the two
annihilating quadrics, and $p$ its universal binary quadratic.
For $m=s+1\ge2$, a critical coefficient annihilated by this
scheme exists if and only if some nonzero **constant** binary
form $F$ of degree $2m+2$ satisfies

\[
F\in p^m\operatorname{Sym}^2H^*
\quad\text{over the whole scheme algebra of }\Gamma.
\tag{6.2}
\]

The Frobenius pairing of the length-four complete intersection
proves (6.2) directly from the full presentation. In particular,
its nilpotents cannot be replaced by four reduced points.

[four-point-orbits.md](../work/four-point-orbits.md)
classifies every compatible complete intersection. In coordinates
$p=xX^2+yXY+zY^2$, there are exactly two orbit types for each
fixed $m$:

| Type | Required constant form, up to scale | Quadratic ideal in adapted coordinates |
| --- | --- | --- |
| Non-null support $p_0=XY$ | $F=(XY)^{m+1}$ | $\langle x^2,z^2\rangle$ |
| Null support $p_0=X^2$ | $F=X^{2m+2}$ | $\langle z^2,xz-c_m y^2+\lambda yz\rangle$, $c_m=(m+2)/6$, $\lambda\in\mathbb C$ |

All schemes in the table are genuine body possibilities.
For distinct roots of $p_0$, the local factor scheme has length
$(r_1-m+1)(r_2-m+1)$, where $r_i$ are their multiplicities in
$F$. At a double root the local lengths are $1,3,6$ for
multiplicities $2m,2m+1,2m+2$, respectively. The complete
intersection sub-schemes in the length-six case give exactly the
second row. The sole extra multiplicity pattern when $m=2$
has a length-three subscheme on a line and another reduced point;
every containing quadratic must have that line as a factor, so
it cannot be a coprime complete intersection.

The non-null orbit is the space of unordered distinct pairs on
$\mathbb P^1$, and the null orbit is the space of ordered distinct
pairs. Their projective compactifications add only common-factor
quadratic pencils. Hence each orbit is closed inside the coprime
open of (6.1). Neither admits a nonconstant morphism from
$\mathbb P^1$: in the ordered case the two maps to $\mathbb P^1$
would have positive total intersection degree with the diagonal;
in the unordered case the image would have positive intersection
degree with the discriminant conic.

Thus (6.1) must be constant. Its fixed quadratic kernel $W$ would
make the actual action a pencil of isomorphisms
$S_2/W\to T$, between two four-dimensional spaces, for every
point of $\mathbb P^1$. Its homogeneous determinant has degree
four and must vanish somewhere over $\mathbb C$. This
contradiction completes Theorem A.

This conclusion concerns a **fixed joint target**. There are
individual rank-four coefficients of both orbit types; their
existence is fully retained.

## 7. The zero-pairing secant branch is also closed

Let $u=P(t_1)$, $v=P(t_2)$, with distinct coefficient points and
$\Omega(x)(u,v)\equiv0$. Consider
$K=\langle u\wedge v,B\rangle$ with
$(u\wedge v)\wedge B=0$.
The previous nonzero-pairing proof failed because the inverse
images of the two-dimensional response spaces are now
three-dimensional. The new proof keeps both enlarged spaces.

If a second-member vector is outside its exceptional inverse
image, the actual equation forces a marked $3\to5$ compression.
In the formerly problematic totally isotropic stratum at $q=11$,
the projected columns can be written
$(y,z,0)$ and $(A,B,C)$ with the second column nonzero at
$[1:0:0]$. If their minors annihilate a nonzero full positive-ideal
coefficient, they satisfy at least two independent extra
conditions. These conditions come from the actual common-factor
or curvilinear-triple alternatives and give positive codimension.

If both second-member vectors are exceptional, the pencil has
an exact bridge form

\[
B=\tau u\wedge s+v\wedge w,\qquad
\Omega_xw=\Omega_yu,\quad
\Omega_zs=\Omega_yv,\quad \tau\ne0.
\tag{7.1}
\]

The four vectors either span a Grassmann case already excluded,
or span a four-plane $R$. A complete marked $4\to6$ skew
incidence count, retaining all sixteen marking parameters,
proves

\[
\dim\sum_i\Omega_iR\ge7
\]

generically for every odd $q\ge11$; its bad codimension is at
least $2q-21$. The literal compound coefficients then give
$c(K)\ge8$, whereas $w(u\wedge v)=4$ forces $c(K)\le7$
for a raw source. This contradiction closes the branch.

See [zero-pairing-secant.md](../work/zero-pairing-secant.md).
Together with the previous batch, every Pfaffian tangent or
secant member with $A_0\wedge B=0$ is now covered, for either
pairing value, throughout odd $q\ge11$.

## 8. Precise remaining boundary

Every remaining rank-two raw source has $c(K)\le7$.
Its joint quadratic target still has the proved lower bound
four. The response-eight closure does **not** establish a
new universal lower bound five.

If its joint quadratic shadow is four, the body reductions
place it in $b=2$, and the four-point orbit theorem forces a
rank-three coefficient member. Applying the same middle-degree
argument shows that its complementary actual auxiliary member
must have response exactly four. This is a focused remaining
stratum, not an excluded one.

Pencils with other decomposable support lines, pencils with
$A_0\wedge B\ne0$, pencils without a decomposable member, and
all higher coefficient ranks still require work. The complete
actual coefficient-span incidence for generic $\eta$ is not
bounded by these source exclusions.

The inherited $k=1$ theorem and full cubic-primitive elimination
keep their previous ranges. Full $\eta$ does not preserve the
body-type decomposition; passing to the raw equation still
uses the complete primitive and spectator reductions.
All incoming images, $\eta$-boundaries, primitive repairs,
and higher corrected-differential terms remain in the saved
[first-wall bridge](../../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md).
Theorem B supplies an exact family of higher-compound source
exclusions, not the simultaneous full injections required by
that bridge. Larger-$N$ induction is not yet justified.

All arguments are symbolic and uniform in the stated ranges.
Independent analytical reviews check the actual presentations,
degree shifts, scheme structures, and same-net equations;
no finite physical-$q,N$ rank experiment or formal
proof-assistant certificate is used.
