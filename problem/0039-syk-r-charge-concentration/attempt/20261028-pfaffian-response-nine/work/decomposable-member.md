# Pencils through Pfaffian tangent and secant bivectors

Date: 2026-10-28. Status: the auxiliary support lemma, the uniform
compression estimate, and the raw-source exclusion below are proved.
The new exclusion holds for every odd $q\ge11$. The borderline $q=11$
incidence is removed using its actual generic three-point body
annihilator, rather than declaring a zero codimension count positive.
General pencils containing a decomposable member remain open.
Section 8 also excludes the corresponding family through a Pfaffian
secant bivector whose actual scalar pairing is nonzero, in the same
range $q\ge11$.

## 1. The family and the new conclusion

Let $q=2h+1$, let $\dim U=q$, and let

\[
\Omega(x,y,z)=x\Omega_x+y\Omega_y+z\Omega_z
\]

be an actual ternary alternating net on the established generic open.
Its rank is $q-1$ at every projective coefficient point, and its
Pfaffian map $P:\mathbb P^2\to\mathbb P(U)$ is an embedding. Write
$R_t\subset U$ for the three-dimensional vector space over the tangent
plane to the Pfaffian surface at $P(t)$.

Consider an auxiliary pencil

\[
K=\langle A_0,B\rangle,\qquad
A_0=u\wedge v,
\quad u=P(t),\quad
v\in R_t\setminus\mathbb Cu,
\quad A_0\wedge B=0.
\tag{1.1}
\]

The last condition has the exact linear-algebra meaning

\[
B=u\wedge a+v\wedge b
\quad\text{for some }a,b\in U.
\tag{1.2}
\]

Indeed, in a complement to $\langle u,v\rangle$, wedging by
$u\wedge v$ is injective on its second exterior power. Thus no component
of $B$ outside $\langle u,v\rangle\wedge U$ is allowed. The pencil is
tangent to the Pluecker decomposable locus at $[A_0]$; its other members
may have rank four. It is not assumed to lie in that locus.

**Theorem 1.1.** For every odd $q\ge11$, one nonempty open of actual
nets has no coefficient-rank-two raw source supported on any pencil
(1.1). The quantifier includes every $t$ and all source-dependent
$a,b,v$.

The previous attempt treated the subfamily with $b\in R_t$, after
normalization:

\[
K=\langle u\wedge v,\ v\wedge w+u\wedge a\rangle,
\qquad R_t=\langle u,v,w\rangle.
\]

The new theorem allows arbitrary $b$ in (1.2), including vectors outside
the full Pfaffian tangent space. It still requires both a Pfaffian
tangent first member and $A_0\wedge B=0$. It does not treat arbitrary
second members of a pencil through $A_0$.

The body and raw source are the original ones:

\[
Z=E_{q+1}\otimes\mathbb C^2,
\qquad
X_\Omega=\ker\left[
\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\to\Lambda^2U^*\otimes\Lambda^{q+3}Z\right].
\tag{1.3}
\]

## 2. Inherited actual inputs

The reference snapshot is
`TheorySwampland/syk-r-concentration@41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`.

The [adjacent-primitive theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md)
puts the complete raw kernel in the summed positive body ideal. Together
with the [quadratic rank-at-most-two classification](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-rank-two-exclusion.md),
this implies that every nonzero raw coefficient $\gamma$ satisfies

\[
\dim(S_2\gamma)\ge3,
\qquad S=\mathbb C[x,y,z].
\tag{2.1}
\]

The preceding attempt proves the following on one generic actual-net
open for odd $q\ge11$:

\[
\dim\sum_i\Omega_iR_t=6
\quad\text{simultaneously for every }t.
\tag{2.2}
\]

It also excludes the subfamily in Section 1 with $b\in R_t$. Both
statements are in its
[nondecomposable-pencil proof](../../20261028-pfaffian-pencil-closure/work/nondecomposable-pencil.md).
The complete Grassmann-pencil exclusion, valid for odd $q\ge9$, is
in its [common-Pfaffian proof](../../20261028-pfaffian-pencil-closure/work/common-pfaffian-pencil.md).
These results are inherited rather than reproved here.

## 3. A coefficient-support lemma

The following elementary lemma is the point where the actual projected
response improves a small response count to a small first-order image.

**Lemma 3.1.** Let $a,b$ be independent vectors in a complex vector
space $N$, and let $e\ne0$. Suppose the coefficient span of

\[
(xa+yb)\wedge(ze+xc+yd)
\in\Lambda^2N\otimes\mathbb C[x,y,z]_2
\tag{3.1}
\]

has dimension at most three. Then

\[
\boxed{\dim\langle a,b,e,c,d\rangle\le3.}
\tag{3.2}
\]

**Proof.** The five possibly nonzero coefficient vectors are

\[
a\wedge e,\quad b\wedge e,\quad
a\wedge c,\quad a\wedge d+b\wedge c,\quad b\wedge d.
\tag{3.3}
\]

First assume $e\notin\langle a,b\rangle$, and put
$H=\langle a,b,e\rangle$. The first two vectors are independent in
$\Lambda^2H$. Modulo $\Lambda^2H$, the remaining three have the mixed
components

\[
a\otimes\bar c,\quad
a\otimes\bar d+b\otimes\bar c,\quad
b\otimes\bar d
\quad\text{in }H\otimes(N/H).
\tag{3.4}
\]

If $(\bar c,\bar d)\ne(0,0)$, these span at least two dimensions. If
$\bar c,\bar d$ are independent they span three; if they are dependent
and nonzero, using $a,b$ as a basis shows their span is two. Together
with the first two vectors this contradicts the assumed bound three.
Thus $c,d\in H$.

If $e\in\langle a,b\rangle$, put $H=\langle a,b\rangle$. At least
one of the first two vectors is nonzero and spans $\Lambda^2H$.
If $\bar c,\bar d\in N/H$ were independent, (3.4) would supply three
additional independent dimensions. They are therefore dependent, so
$c,d$ belong to $H$ plus one further line. This again gives (3.2).
$\square$

The nonzero assumption on $e$ is essential. If $e=0$, the three binary
quadratic coefficients in (3.1) need not force a three-dimensional
support; this is precisely why the old tangent subfamily is handled
separately.

## 4. The raw equation forces a tangent three-to-five compression

Fix a coefficient point and a tangent direction. Choose coefficient
coordinates with $t=[0:0:1]$ and choose tangent lifts as in the previous
attempt. On $U=\mathbb Cu\oplus Q$, write

\[
\Omega_z|_Q=J,\qquad
\Omega u=xf+yg,
\qquad v=J^{-1}f,
\qquad w=J^{-1}g,
\tag{4.1}
\]

where $J$ is nondegenerate and $f,g$ are independent. Thus
$R_t=\langle u,v,w\rangle$. Put $H_0=\langle f,g\rangle\subset U^*$
and $N=U^*/H_0$. Bar notation denotes this quotient.

There are actual coefficient covectors $a_1,b_1$ with

\[
\Omega v=zf+xa_1+yb_1.
\tag{4.2}
\]

The tangent expansion (2.2) implies that $\bar a_1,\bar b_1$ are
independent. Consider an actual rank-two source

\[
(u\wedge v)\otimes\alpha+
(u\wedge a+v\wedge b)\otimes\beta,
\qquad \alpha,\beta\text{ independent}.
\tag{4.3}
\]

If $b\in R_t$, either the pencil is Grassmann or it belongs to the old
excluded subfamily. Hence assume $b\notin R_t$ and put

\[
\Omega b=ze+xc+yd.
\]

The vector $\bar e$ is nonzero: $e=Jb$ after removing the irrelevant
$u$ component, and $Jb\in\langle f,g\rangle$ would mean
$b\in\langle u,v,w\rangle$.

Project the literal raw equation to $\Lambda^2N$. Both the
$u\wedge v$ term and the $u\wedge a$ term disappear, because
$\Omega u$ takes its values in $H_0$. The surviving equation is

\[
\bigl((x\bar a_1+y\bar b_1)
\wedge(z\bar e+x\bar c+y\bar d)\bigr)\beta=0.
\tag{4.4}
\]

Every scalar coordinate quadratic of the displayed vector-valued
polynomial belongs to $\operatorname{Ann}(\beta)_2$. By (2.1), that
annihilator has dimension at most three. The two flattenings of its
coefficient tensor have the same rank, so the coefficient-vector span
of the projected polynomial also has dimension at most three.
Lemma 3.1 applies and gives

\[
\dim\langle\bar a_1,\bar b_1,\bar e,\bar c,\bar d\rangle\le3.
\tag{4.5}
\]

Adjoin $H_0$ and use (4.1)--(4.2). For
$R=\langle u,v,b\rangle$, one obtains the simultaneous compression

\[
\boxed{
\Omega_iR\subset H\quad(i=x,y,z),
\qquad\dim R=3,\quad\dim H\le5,
\quad\dim(R\cap R_t)\ge2.}
\tag{4.6}
\]

The point $t$, the tangent direction, $R,H$, and every body coefficient
may depend on the net. The estimate does not replace the body fiber by
an auxiliary parameter count: it uses the body rank to derive a literal
constraint on all three original matrices.

## 5. Generic nets have no such compression for odd q at least thirteen

**Proposition 5.1.** For every $q\ge12$, on a nonempty actual-net open,
there are no $t,R,H$ satisfying (4.6). For the odd degrees considered
here this means $q\ge13$.

We give the full count, including the isotropic flag strata. Pad $H$ to
dimension five, put $B=H^\perp$, and stratify by

\[
J_0=R\cap B,\qquad j=\dim J_0,\qquad0\le j\le3.
\]

The parameter dimension for $(R,B)$ is

\[
3(q-3)+5(q-5)-j(j+2)=8q-34-j(j+2).
\tag{5.1}
\]

For a fixed flag, a skew form satisfying $\Omega_iR\subset H$ must
vanish on $R\wedge B$, which has dimension

\[
3(q-5)-\frac{j(j+1)}2.
\tag{5.2}
\]

Thus the ordinary three-to-five compression count, before imposing any
Pfaffian tangency, has excess codimension

\[
D_j=q-11-\frac{j(j-1)}2.
\tag{5.3}
\]

The extra conditions of (4.6) can be counted in actual linear matrix
coordinates. Choose $u\in\mathbb P(R)$, a coefficient point $t$, and
a coefficient tangent direction $[x]\in\mathbb P(T_t\mathbb P^2)$.
On finite affine charts normalize representatives of $u,t,x$. A tangent
lift is a nonzero vector $v$ in $R/\mathbb Cu$, satisfying

\[
\Omega_tu=0,\qquad \Omega_tv=\Omega_xu.
\tag{5.4}
\]

The sign in the second identity is immaterial and can be absorbed into
$v$. The class of $v$ is a vector, not merely a projective line: its
scale is fixed by (5.4). This gives two vector parameters before any
intersection restriction. The coefficient point has dimension two and
its tangent direction has dimension one.

Here are the independent condition counts after the compression has
been imposed. For a skew form with $\Omega R\subset H$:

- if $u\notin J_0$, its evaluation at $u$ ranges over the
  four-dimensional space $H\cap u^\perp$;
- if $u\in J_0$, its evaluation ranges over
  $H\cap R^\perp$, of dimension $j+2$.

These ranges are onto. To verify this, prescribe the map $R\to H$ with
its skew-symmetry restrictions on $R\times R$, then extend the form
to a complement. The restrictions involving $J_0$ say exactly that
$\Omega(J_0)$ annihilates all of $R$.

After $\Omega_tu=0$ is imposed, the second equation in (5.4) has four
independent conditions unless both $u,v$ lie in $J_0$, in which case
it has $j+2$. For example, if $u\notin J_0$, the independent matrix
$\Omega_x$ allows $\Omega_xu$ to range over all
$H\cap u^\perp$; the allowed $\Omega_tv$ range is contained in this
same space. If $u\in J_0$ and $v\notin J_0$, the allowed
$\Omega_tv$ range is $H\cap v^\perp$, dimension four, while the
$\Omega_xu$ range is contained in it. If both vectors lie in $J_0$,
both ranges are $H\cap R^\perp$, and the two independent original
matrices again give surjectivity.

The resulting complete table is

\[
\begin{array}{c|c|c|c}
\text{stratum}&\text{allowed }j&
\text{extra parameters}&\text{extra conditions}\\\hline
u\notin J_0&0,1,2&7&8\\
u\in J_0,\ v\in J_0&2,3&2j+1&2j+4\\
u\in J_0,\ v\notin J_0&1,2&j+4&j+6.
\end{array}
\tag{5.5}
\]

For the middle row, $u$ has $j-1$ projective parameters and $v$ has
$j-1$ vector parameters in $J_0/\mathbb Cu$; this explains the
parameter count without losing its scale. In the last row, $v$ ranges
over the open subset of the two-dimensional vector quotient
$R/\mathbb Cu$. When $u\notin J_0$, whether a representative of $v$
lies in $J_0$ is irrelevant to the uniform four-condition count.

Adding (5.5) to (5.3), the codimension lower bounds are respectively

\[
\begin{array}{c|c}
u\notin J_0&q-10-j(j-1)/2\\
u,v\in J_0&q-8-j(j-1)/2\\
u\in J_0,\ v\notin J_0&q-9-j(j-1)/2.
\end{array}
\tag{5.6}
\]

Every entry is at least $q-11$. It is positive for $q\ge12$.

On the accepted constant-rank Pfaffian-embedding open, (5.4) is exactly
the intrinsic condition that $R$ contain $P(t)$ and meet $R_t$ in
dimension at least two. Thus the bad locus is a closed rank incidence
over the projective variables $t,R,H$. Its projection to this net open
is closed. The positive codimension bound on all its strata makes it
proper, proving Proposition 5.1. No new matrix coefficient was made
independent of the original skew forms.

Combining Proposition 5.1 with Section 4 and the old $b\in R_t$
exclusion proves Theorem 1.1 for odd $q\ge13$. The missing value $q=11$
is treated next.

## 6. The q equals eleven incidence and its actual body obstruction

At $q=11$, only two rows and strata of (5.6) can have zero excess:

\[
\boxed{
j=2,\ u\notin B;
\qquad j=3,\ R\subset B.}
\tag{6.1}
\]

All other strata have positive codimension. This leaves a possible
zero-dimensional support incidence over a generic net; the following
argument removes its raw-source contribution. It does not infer that a
zero codimension bound alone excludes the incidence.

To see that no extra marking parameter is hidden here, use the already
proved absence of an ordinary $3\to4$ compression for $q\ge9$: any
$H$ in (4.6) is the exact five-dimensional span $\sum_i\Omega_iR$.
Equation (2.2) excludes $R=R_t$, so $R\cap R_t$ is exactly a two-plane
and determines its tangent direction. Thus the parameters used above
do not conceal a positive-dimensional marking fiber on this open.

In fact the first stratum in (6.1) is already impossible on the inherited
no-$3\to4$ open. If $\dim(R\cap B)=2$, then $R/(R\cap B)$ has dimension
one. The alternating restriction of every $\Omega_i$ to $R$ is therefore
zero: its values involving $R\cap B$ are zero by compression, and the
remaining one-dimensional quotient has zero exterior square. Hence

\[
\Omega_iR\subset H\cap R^\perp,
\qquad\dim(H\cap R^\perp)=4,
\tag{6.2}
\]

contradicting that inherited exclusion. Only $R\subset B$ remains.

### 6.1 Three reduced noncollinear points detect the full positive ideal

**Lemma 6.1.** Let $\Gamma\subset\mathbb P(S_1^*)$ consist of three
distinct noncollinear points. No nonzero element of the positive body
ideal in degree $2r-2$ is annihilated by $I_{\Gamma,2}$.

**Proof.** The preceding attempt's
[length-three body lemma](../../20261028-pfaffian-pencil-closure/work/body-rank-three.md)
already proves this for every $b>0$ channel, even for nonreduced
noncollinear schemes, using the complete first body relation. It remains
to treat scalar channels.

For such a channel let its scalar apolar algebra be that of $Q^s$, where
$Q$ is a nondegenerate quadratic in three dual variables. The critical
source is the free polynomial piece $S_{s-1}$. The positive body ideal
has no contribution from $s=1$, whose critical source is the bottom
generator. Thus $s\ge2$ for the present source. For a nonzero scalar
coefficient $\gamma$, its inverse-system polynomial is

\[
F=\gamma(\partial)Q^s,
\qquad\deg F=s+1\ge3.
\tag{6.3}
\]

It is nonzero because the source precedes the first body relation.
It is divisible by $Q$: applying at most $s-1$ derivatives to $Q^s$
leaves at least one factor of $Q$ in every Leibniz term.

If $I_{\Gamma,2}\gamma=0$, the ideal generated by those quadrics also
annihilates $F$. That ideal is the complete ideal of the three reduced
noncollinear points. Its inverse system in degree $d=s+1$ is

\[
F=c_1\ell_1^d+c_2\ell_2^d+c_3\ell_3^d,
\tag{6.4}
\]

where the three point vectors give independent dual linear forms
$\ell_1,\ell_2,\ell_3$. This also follows directly by dualizing the
evaluation map at the three points in degree $d$.

Use these independent linear forms as coordinates. If all three
$c_i$ are nonzero, (6.4) is a smooth projective Fermat form: its three
partial derivatives cannot vanish at a projective point. A form of
degree $d\ge3$ divisible by the irreducible quadratic $Q$ cannot be
smooth, because $Q=0$ and the positive-degree remaining factor meet in
the projective plane. If only one or two $c_i$ are nonzero, (6.4) is a
binary homogeneous form or a pure power and factors completely into
linear forms over $\mathbb C$; it again has no irreducible quadratic
factor. Both alternatives contradict divisibility by $Q$.

This proves the scalar assertion. Applying it to each symplectic
functional in each scalar channel, and using the already vanishing
$b>0$ components, proves the lemma on the complete positive ideal,
including all mixed types. $\square$

The reduced-point hypothesis is intentional. A noncollinear
curvilinear triple point can annihilate a nonzero scalar coefficient;
the lemma does not remove that inherited example.

### 6.2 The borderline incidence is irreducible

Consider the marked incidence used for the middle row of (5.5) with
$j=3$. Its parameters are the flag $R\subset B$, the point
$[u]\in\mathbb P(R)$, the coefficient point $t$, its tangent direction,
and the nonzero vector class $v\in R/\mathbb Cu$. The base is irreducible.
On finite normalization charts, the conditions on the three alternating
matrices are linear, of the constant ranks used in (5.2) and (5.5).
Equivalently, after the flag is fixed, the maps $\Omega_i:R\to H$ are
free linear maps because $H\subset R^\perp$, and (5.4) imposes exactly
the two five-dimensional constraints. Their kernels form a vector
bundle over this base. The resulting marked incidence is irreducible.

Its dimension at $q=11$ is at most the dimension of net space, by
(5.6). If it does not dominate net space, it already contributes no
generic source. If it dominates, any nonempty open in this irreducible
incidence is dense, and its proper closed complement has dimension
strictly less than net space. It remains to produce a nonempty open
on which the projected minor ideal in (4.4) is detected by Lemma 6.1.

The chart normalizations do not create an extra marking parameter.
Changing representatives by $u'=a u$, $t'=b t$, and
$x'=c x+d t$ changes the solution class by
$v'=(ac/b)v$ modulo $u$. Thus the vector-class marking glues as the
appropriate twisted rank-two vector bundle. The third vector of $R$
also adds no parameter to the minor ideal: replacing
$b$ by $\lambda b+\mu v+\nu u$, $\lambda\ne0$, changes the projected
wedge of columns by the nonzero factor $\lambda$. Its quadratic span
and its projective base scheme are unchanged.

### 6.3 A nonempty open has a detected three-point minor ideal

Choose a basis $u,v,b$ of $R$ and independent covectors
$f,g,a_1,b_1,e$ spanning $H$. Since $R\subset B=H^\perp$, all these
covectors annihilate $R$. Prescribe the restrictions of the actual
three matrices by

\[
\begin{array}{c|ccc}
&u&v&b\\\hline
\Omega_z&0&f&e\\
\Omega_x&f&a_1&b_1\\
\Omega_y&g&b_1&a_1.
\end{array}
\tag{6.5}
\]

These restrictions satisfy both skew-symmetry on $R$ and (5.4), and
extend to alternating forms on $U$. They are therefore legitimate
points of the actual marked compression incidence, not independently
assigned compound entries.

After quotienting by $H_0=\langle f,g\rangle$, use
$\bar a_1,\bar b_1,\bar e$ as a basis. The two columns in (4.4) are

\[
(x,y,0)^{\mathsf T},\qquad(y,x,z)^{\mathsf T}.
\]

Their scalar quadratic span is

\[
\boxed{\langle xz,yz,x^2-y^2\rangle.}
\tag{6.6}
\]

It is the ideal in degree two of the three reduced noncollinear points
$[0:0:1],[1:1:0],[1:-1:0]$. The property that these maximal minors
define three reduced noncollinear points is open in the coefficient
matrix. Thus (6.5)--(6.6) prove that it holds on a nonempty open of the
irreducible marked incidence.

No assumption that the displayed witness itself lies in every inherited
net open is needed. If the incidence dominates the accepted net open,
its preimage there is a nonempty open of this same irreducible incidence
and therefore meets the three-point open. If it does not dominate, it
is already excluded generically.

On that three-point open, (4.4) forces
$I_{\Gamma,2}\beta=0$, so Lemma 6.1 gives $\beta=0$, contradicting
coefficient rank two. All possible actual raw sources therefore lie
over the proper closed complement of this open. Its dimension is
strictly less than net space, so its image has proper closure.
Intersecting the complement with the inherited opens excludes this
last $q=11$ stratum.

The argument does not count the body fiber as a small auxiliary
parameter space: it proves that the body fiber is zero over a dense
open of each possible borderline incidence. The exceptional incidence
itself loses one dimension before any body parameter is introduced.

This completes Theorem 1.1 for every odd $q\ge11$.

## 7. Scope of the tangent-member theorem

This theorem treats a proper family of non-Grassmann auxiliary pencils:
a Pfaffian tangent decomposable member is required, and the second
member satisfies its Pluecker tangent equation. It does not prove that
every low-response pencil has this form. The next section supplies one
secant-member extension; arbitrary second members through a tangent
member and pencils with no decomposable member remain separate
obligations.

The only body input used to derive the compression is (2.1), which
comes from the entire summed ideal and the actual quadratic-action
classification. No coefficient-span incidence dimension is inferred
from (5.6), and no independent response subspace is substituted for
the same-net expression (4.4).

The result is a literal raw-source exclusion. The full target eta
boundary still uses the inherited cubic-primitive theorem; the eta
cycle condition, spectator, incoming Gaussian image, and corrected
differential remain unchanged. Neither full second-compound injection,
first-wall vanishing, nor generic RC is claimed here. No finite physical
matrix-rank test was used.

## 8. Nonzero-pairing Pfaffian secant members

There is a companion extension with two distinct Pfaffian points.

**Theorem 8.1.** For every odd $q\ge11$, one nonempty actual-net open
has no coefficient-rank-two raw source on a pencil

\[
K=\langle A_0,B\rangle,
\quad A_0=u\wedge v,
\quad u=P(t_1),\ v=P(t_2),\quad t_1\ne t_2,
\quad A_0\wedge B=0,
\tag{8.1}
\]

provided the actual linear scalar pairing

\[
\ell_{A_0}(x)=\Omega(x)(u,v)
\tag{8.2}
\]

is not identically zero. The theorem does not include the zero-pairing
secant locus.

### 8.1 The same projected support constraint

Place $t_1=[0:0:1]$, $t_2=[1:0:0]$ and write

\[
\Omega_z u=0,\qquad\Omega_xv=0,
\qquad H_u=\langle\Omega_xu,\Omega_yu\rangle.
\]

The pairing is a nonzero multiple of $y$. Put
$f=\Omega_xu$, $g=\Omega_yu$. Then
$f(v)=0$ and $g(v)\ne0$. Write $B=u\wedge a+v\wedge b$.
If $b\in\langle u,v\rangle$, the pencil is Grassmann and is already
excluded. Otherwise $R=\langle u,v,b\rangle$ is three dimensional.

Let $N=U^*/H_u$. The projected column $\overline\Omega v$ has
coefficient rank exactly two and vanishes at $t_2$. If its coefficient
rank were at most one, all coefficients of both $\Omega u$ and
$\Omega v$ would lie in one three-dimensional auxiliary space. Their
wedge would have at most three responses, contradicting the inherited
universal response floor $w(A_0)\ge4$.

The vector $\overline\Omega_x b$ is nonzero. Indeed
$\operatorname{im}\Omega_x=v^\perp$, and

\[
H_u\cap v^\perp=\mathbb Cf=\mathbb C\Omega_xu
\]

by the nonzero pairing. Since $\ker\Omega_x=\mathbb Cv$,
the inverse image of $H_u$ under $\Omega_x$ is precisely
$\langle u,v\rangle$, which does not contain $b$.

Projection of the raw equation therefore has exactly the form of
Lemma 3.1, with two independent coefficients in its first column and
a nonzero second column at the first column's zero. The body rank
bound (2.1) again limits its quadratic coefficient span to three.
Consequently

\[
\Omega_iR\subset H,\qquad\dim H\le5,
\qquad u=P(t_1),\ v=P(t_2)\in R.
\tag{8.3}
\]

### 8.2 Secant compression incidence

Pad $H$ to dimension five and use the same $B=H^\perp$ and
$J_0=R\cap B$ notation as in Section 5. A dimension-two $J_0$ would
force a $3\to4$ compression by (6.2). A dimension-three $J_0$ would
make the pairing (8.2) zero, since every form vanishes on $R\times R$.
Thus only $j=0,1$ remain.

Neither $u$ nor $v$ can belong to $J_0$: for example if $u\in B$,
then $\Omega_i v(u)=0$ and alternation makes (8.2) zero. When $j=1$,
their classes in $R/J_0$ must also be independent for the same reason.

For a fixed compression flag and fixed marked $u,v,t_1,t_2$, the two
independent original coefficient matrices satisfy the additional
conditions

\[
\Omega_{t_1}u=0,\qquad\Omega_{t_2}v=0.
\tag{8.4}
\]

Each condition has rank four, because $u,v\notin J_0$. The two
projective points $u,v\in R$ contribute four parameters in total;
the distinct coefficient points contribute four more. Thus the extra
eight conditions exactly cancel the eight parameters. Formula (5.3)
gives the codimension lower bound

\[
\boxed{q-11\qquad(j=0,1).}
\tag{8.5}
\]

It is positive for odd $q\ge13$. On each of the two strata the marked
incidence is irreducible: the flag and point parameter space is
irreducible, (8.4) gives a constant-rank linear kernel bundle, and the
nonzero-pairing condition is a nonempty open. To finish $q=11$ it is
enough, exactly as in Section 6, to exhibit a nonempty open on which
the projected minor ideal consists of three reduced noncollinear
points. Lemma 6.1 then removes the body fiber on that dense open.

### 8.3 A genuine skew restriction witness for j equals one

Choose $R=\langle u,v,b\rangle$ with $J_0=\mathbb Cb$.
Take covectors $u^*,v^*$ that restrict to the indicated dual coordinates
on $R$, and take $k_1,k_2,k_3$ vanishing on $R$, so that

\[
H=\langle u^*,v^*,k_1,k_2,k_3\rangle.
\]

The following restrictions extend to alternating forms on $U$:

\[
\begin{array}{c|ccc}
&u&v&b\\\hline
\Omega_z&0&k_3&k_3+k_2\\
\Omega_x&k_1&0&k_2\\
\Omega_y&v^*&-u^*&0.
\end{array}
\tag{8.6}
\]

They obey (8.4), the compression, and
$\Omega_yu(v)=1$. Modulo $H_u=\langle k_1,v^*\rangle$, use
$a=k_3$, $c=-u^*$, $e=k_2$ as a basis. The projected columns are

\[
\overline\Omega v=(z,y,0)^{\mathsf T},\qquad
\overline\Omega b=(z,0,x+z)^{\mathsf T}.
\]

Their scalar quadratic span is

\[
\langle z(x+z),\ y(x+z),\ yz\rangle.
\tag{8.7}
\]

Its scheme is the three reduced noncollinear points
$[1:0:0],[-1:0:1],[0:1:0]$.

### 8.4 A genuine skew restriction witness for j equals zero

Now let $H$ have basis $u^*,v^*,b^*,k_1,k_2$, where the first three
restrict to the dual basis on $R$ and the last two vanish on $R$.
Use the restrictions

\[
\begin{array}{c|ccc}
&u&v&b\\\hline
\Omega_z&0&b^*+k_1&-v^*+k_2\\
\Omega_x&b^*&0&-u^*+k_1\\
\Omega_y&v^*&-u^*+k_2&0.
\end{array}
\tag{8.8}
\]

Every entry has the correct alternating pairing with the other basis
vectors of $R$. Thus these are restrictions of genuine alternating
matrices, not independent compound assignments. Again the two kernel
conditions and the nonzero pairing hold.

Modulo $H_u=\langle b^*,v^*\rangle$, use the basis

\[
a=k_1,\qquad c=-u^*+k_2,\qquad e=-u^*+k_1.
\]

The projected columns become

\[
(z,y,0)^{\mathsf T},\qquad(z,z,x-z)^{\mathsf T},
\]

and the minor ideal is

\[
\langle z(x-z),\ y(x-z),\ z(z-y)\rangle.
\tag{8.9}
\]

It defines the three reduced noncollinear points
$[1:0:0],[0:1:0],[1:1:1]$.

For both strata these witnesses prove nonemptiness of the required
three-point open in the irreducible actual compression incidence.
The same dominance argument as in Section 6 applies: if that incidence
dominates the accepted net open, its three-point open is dense and
meets it; otherwise it is already irrelevant generically. Over the
three-point open, the projected raw equation contradicts Lemma 6.1.
Its possible raw supports lie in a proper closed subset of an incidence
of dimension at most net space, so their projected closure is proper.
This completes Theorem 8.1 at $q=11$ as well.

## 9. The resulting remaining auxiliary loci

For odd $q\ge11$, the following pencils satisfying $A_0\wedge B=0$
are now excluded from the actual rank-two raw source:

- $A_0$ is a Pfaffian tangent bivector;
- $A_0$ is a secant of two distinct Pfaffian points with nonzero actual
  scalar pairing.

The zero-pairing secant stratum remains open. So do pencils with
$A_0\wedge B\ne0$, even if $A_0$ is tangent or secant, and pencils
without a decomposable member. No reduction of those loci to the
families treated here has been asserted.

The use of three reduced points in the borderline proof is an actual
body-annihilator argument on a dense incidence open. It is not a
numerical rank test, and it does not discard exceptional nonreduced
schemes: those are contained in the proper closed incidence subset
whose image loses a dimension. All eta and corrected-differential
qualifications of Section 7 remain in force.
