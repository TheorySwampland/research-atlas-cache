# Four actual responses are exactly Pfaffian secants and tangents

Date: 2026-10-29. Status: proved uniformly for every odd $q\ge11$,
with the complete proof analytically checked. This is an actual-net theorem, before any
body coefficient is chosen. It does not prove complete second-compound
injection or generic RC.

## 1. Statement and the inherited open

Let $\dim U=q=2h+1$, and let

\[
\Omega(x,y,z)=xX+yY+zZ
\]

be one actual alternating net. For $0\ne B\in\Lambda^2U$ write

\[
M_B(x,y,z)=\Lambda^2\Omega(x,y,z)B,
\qquad W_B\subset\mathbb C[x,y,z]_2,
\qquad w(B)=\dim W_B,
\tag{1.1}
\]

where $W_B$ is the scalar coordinate span of this same quadratic
matrix. Equivalently, up to a fixed harmless sign, $M_B=\Omega B\Omega$.
All equations below are identities in these original three matrices.

**Theorem 1.1.** For every odd $q\ge11$, a nonempty open of actual
ternary alternating nets satisfies

\[
\boxed{w(B)=4\quad\Longrightarrow\quad B\text{ is decomposable}}
\tag{1.2}
\]

simultaneously for every nonzero $B$.

In fact the proof gives the stronger assertion that the actual
relation pencil $W_B^\perp$ contains a square. Section 7 then gives
the complete classification: $w(B)=4$ if and only if $B$ spans the
line of two distinct Pfaffian points or a tangent line to the
Pfaffian surface. In both cases $W_B$ is exactly the quadratic
ideal of the corresponding length-two coefficient scheme.

We intersect the new compression open proved in Section 2 with the
following established actual-net opens:

1. Every $\Omega(t)$ has corank one. Its kernel is the Pfaffian line
   $\mathbb CP(t)$.
2. The Pfaffian system separates **every** length-three coefficient
   scheme. In particular three distinct points, a double point and
   another point, a curvilinear triple, and the first infinitesimal
   neighborhood at a point have three-dimensional Pfaffian spans.
3. There is no simultaneous $3\to4$ compression of all three forms.

The precise separation statement is equation (8) of
[spin-net-higher-separation.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-net-higher-separation.md),
valid for $h\ge4$, hence $q\ge9$. Its proof uses the correlated
inverse-form catalecticant, not an arbitrary Pfaffian linear system.
The no-$3\to4$ theorem is equations (19)--(21) of
[eta-rank-two-auxiliary-pencil.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-rank-two-auxiliary-pencil.md).
Both statements hold simultaneously over their projective parameters.

## 2. An unmarked uniform expansion theorem

**Proposition 2.1.** For odd $q\ge11$, a generic actual net has no
simultaneous compression

\[
\Omega_iD\subset H\quad(i=1,2,3),
\qquad \dim D=k,\quad\dim H=k+1,
\tag{2.1}
\]

for any even $2\le k\le q-3$. It also has no compression with
$\dim D=\dim H=q-1$.

Put $l=q-k-1$, which is even and at least two. Write $T=H^\perp$,
so $\dim T=l$, and stratify the flag by $j=\dim(D\cap T)$.
The flag dimension is

\[
k(q-k)+(k+1)(q-k-1)-j(j+1)
=2kl+k+l-j(j+1).
\tag{2.2}
\]

For a fixed flag, an alternating form satisfies (2.1) precisely when
it vanishes on $D\wedge T$. There are

\[
kl-\frac{j(j+1)}2
\tag{2.3}
\]

independent linear conditions: the kernel of $D\otimes T\to
\Lambda^2U$ is $\operatorname{Sym}^2(D\cap T)$.
The three original forms are independent parameters. Subtracting
(2.2) from three times (2.3), the bad-net codimension is at least

\[
\boxed{kl-k-l-\frac{j(j+1)}2.}
\tag{2.4}
\]

Let $a=\min(k,l)$ and $b=\max(k,l)$. Since $j\le a$, the smallest
bound in (2.4) is

\[
(a-1)b-\frac{a(a+3)}2.
\tag{2.5}
\]

Here $a,b$ are even, $a\ge2$, and $a+b=q-1\ge10$. If $a=2$,
then $b\ge8$ and (2.5) is $b-5\ge3$. If $a=4$, then $b\ge6$
and it is $3b-14\ge4$. If $a\ge6$, use $b\ge a$ to obtain
$a(a-5)/2\ge3$. Every stratum therefore has positive codimension.

For the last assertion take $\dim D=\dim H=q-1$, so $\dim T=1$
and $j=0,1$. The flag dimension is $2(q-1)-j^2$, while the
three-form condition count is
$3[(q-1)-j(j+1)/2]$. Their difference is $q-1$ for $j=0$ and
$q-3$ for $j=1$, again positive.

The full incidences over the relevant pairs of Grassmannians are
projective over net space. Their images are closed, and the positive
codimension bounds make them proper. There are finitely many $k$.
Intersecting their complements proves Proposition 2.1 on one
nonempty open. No auxiliary marking parameter is omitted: these
are the complete **unmarked** flag incidences.

## 3. The quadratic relation pencil

Suppose $w(B)=4$. Its actual coefficient map has a two-dimensional
kernel

\[
Q_B=W_B^\perp\subset\operatorname{Sym}^2\mathbb C^3.
\tag{3.1}
\]

An element of $Q_B$ is a relation among the six coefficients of
$\Omega B\Omega$. If $Q_B$ contains a rank-one quadratic $t^2$,
then

\[
\Lambda^2\Omega(t)B=0.
\]

Because $\ker\Omega(t)=\mathbb CP(t)$, elementary exterior algebra
gives

\[
\ker\Lambda^2\Omega(t)=P(t)\wedge U.
\tag{3.2}
\]

Thus $B$ is decomposable. It remains to exclude relation pencils
containing no rank-one quadratic.

### 3.1 Complete normal forms without a rank-one member

**Lemma 3.1.** Over $\mathbb C$, every two-dimensional subspace of
ternary quadrics containing no nonzero rank-one member is equivalent,
under a coefficient change of basis and a pencil change of basis, to
exactly one of the following four types for present purposes:

\[
\begin{array}{c|c}
\mathrm{I}&\langle x^2-y^2,\ y^2-z^2\rangle\\
\mathrm{II}&\langle xy,\ y^2-z^2\rangle\\
\mathrm{III}&\langle yz,\ y^2+2xz\rangle\\
\mathrm{IV}&\langle xy,\ xz\rangle.
\end{array}
\tag{3.3}
\]

The first three types have a nonsingular member; their determinant
divisors have respectively three simple points, one double and one
simple point, or one triple point. The fourth has constant rank two.

Here is a proof retaining the singular-pencil case. If $Q_0$ is
nonsingular, write the other symmetric matrix as $Q_0T$. Then $T$
is self-adjoint for the nondegenerate form $Q_0$. Absence of rank-one
members means every eigenspace of $T$ has dimension at most one.
Therefore $T$ is cyclic and its Jordan type is $1+1+1$ with distinct
eigenvalues, $2+1$ with distinct eigenvalues on the two blocks, or
$3$.

Different generalized eigenspaces are orthogonal. On a Jordan block,
self-adjointness gives, in a cyclic Jordan basis, an anti-triangular
Gram matrix with nonzero anti-diagonal. For a block of size two,
the matrix is $\left(\begin{smallmatrix}0&a\\a&b\end{smallmatrix}\right)$,
with $a\ne0$; changing the cyclic generator by a multiple of its
nilpotent image removes $b$. For a block of size three it is
$\left(\begin{smallmatrix}0&0&a\\0&a&b\\a&b&c\end{smallmatrix}\right)$,
with $a\ne0$; changing the generator by a combination of its first
and second nilpotent images removes $b,c$. Scaling normalizes $a$.
The resulting antidiagonal block matrices give Types II and III.
In the distinct-eigenvalue case the pencil is diagonal and its
one-dimensional diagonal orthogonal complement has all three
coordinates nonzero; otherwise the pencil contains a square.
Scaling the three coefficient coordinates gives Type I.

For explicit conversion in the $2+1$ case, the block presentation is
$\langle2xy+z^2,\ y^2+\lambda z^2\rangle$, $\lambda\ne0$.
Subtracting $\lambda^{-1}$ times the second generator from the first,
then shifting $x$ by a multiple of $y$ and rescaling $z$, gives
Type II. The $3$ block gives $\langle2xz+y^2,2yz\rangle$.

Finally suppose every member is singular. Put one rank-two member
in the form $2xy$ and write the other as

\[
ax^2+2bxy+2cxz+dy^2+2eyz+fz^2.
\]

Vanishing of the determinant along the whole pencil first gives
$f=0$ and then $ce=0$. If, for example, $c=0$ and $e\ne0$, its
remaining determinant gives $a=0$. Both quadrics then share the
factor $y$. The other linear factors span a plane not containing
$y$, since otherwise the pencil contains $y^2$. This is Type IV.
If $c=e=0$, the pencil is binary; its binary determinant has a root
over $\mathbb C$, producing a nonzero rank-one member. That case
is excluded. The case $e=0,c\ne0$ is symmetric. This proves the
list.

No genericity assumption on the relation pencil has entered this
classification. In particular repeated discriminant roots and
identically singular pencils cannot be discarded.

## 4. A polarization support lemma

Set $D=\operatorname{im}(B:U^*\to U)$ and $k=\dim D$, an even
integer. The bivector $B$ is nondegenerate on $D$; denote the
resulting invertible skew map by $J:D^*\to D$. For a restriction
$F:D\to U^*$ put

\[
M(F)=FJF^{\mathsf T},\qquad
P(F,G)=FJG^{\mathsf T}+GJF^{\mathsf T}.
\tag{4.1}
\]

These are, up to the same convention sign, the square and mixed
coefficients of the actual compound.

Every $F=\Omega(t)|_D$ has kernel dimension $\varepsilon=0$ or $1$.
If $\varepsilon=0$, $M(F)$ has rank $k$ and image $\operatorname{im}F$.
If $\varepsilon=1$, it has rank $k-2$, while
$\dim\operatorname{im}F=k-1$. These assertions follow by writing
$\operatorname{im}F^{\mathsf T}=\operatorname{ann}(\ker F)$ and
restricting the nondegenerate alternating form on $D^*$ to that
hyperplane.

**Lemma 4.1.** Let $H\subset U^*$ contain $\operatorname{im}F$.
If $P(F,G)\in\Lambda^2H$, then

\[
\dim\frac{H+\operatorname{im}G}{H}\le\varepsilon.
\tag{4.2}
\]

Indeed, project the first factor of (4.1) to $U^*/H$.
The resulting equation is
$\bar GJF^{\mathsf T}=0$. The map $JF^{\mathsf T}$ has rank
$k-\varepsilon$, so $\bar G$ factors through a vector space of
dimension $\varepsilon$.

## 5. Every normal form forces support expansion at most one

Assume $Q_B$ has no square and choose (3.3). The changes of
coefficient variables only replace the three original forms by
three linear combinations; their common image span on $D$ is
unchanged.

### Type I

The equations are

\[
XBX=YBY=ZBZ=C.
\tag{5.1}
\]

Their ranks force the same $\varepsilon$ for all three restrictions.
If it is zero, all three image spaces equal $\operatorname{im}C$,
of dimension $k$. If it is one, each image space has dimension
$k-1$ and contains the common $(k-2)$-space $\operatorname{im}C$.
Their sum has dimension at most $k+1$.

### Type II

The equations are

\[
XBY+YBX=0,\qquad YBY=ZBZ=C.
\tag{5.2}
\]

The $Y,Z$ restrictions have the same $\varepsilon$. For
$\varepsilon=0$, their images equal $\operatorname{im}C$, and
Lemma 4.1 forces $XD$ into this same $k$-space. For
$\varepsilon=1$, their images together have dimension at most $k$;
Lemma 4.1 with $F=Y|_D$ adds at most one new dimension from $XD$.
Again the total span is at most $k+1$.

### Type III

The equations are

\[
YBZ+ZBY=0,\qquad YBY+XBZ+ZBX=0.
\tag{5.3}
\]

Put $\varepsilon=\dim\ker(Z|_D)$. The first equation and Lemma 4.1
put $YD$ inside $ZD$ plus at most $\varepsilon$ dimensions. Put
$H_1=ZD+YD$. In the second equation $YBY\in\Lambda^2H_1$;
applying Lemma 4.1 once more, with $F=Z|_D$, adds at most
$\varepsilon$ dimensions from $XD$. The total is at most

\[
(k-\varepsilon)+2\varepsilon=k+\varepsilon\le k+1.
\tag{5.4}
\]

### Type IV

Here

\[
XBY+YBX=0,\qquad XBZ+ZBX=0.
\tag{5.5}
\]

Apply Lemma 4.1 twice with $F=X|_D$. The same bound (5.4) results.

Thus every type gives $\dim(XD+YD+ZD)\le k+1$. Proposition 2.1
excludes all even $k\le q-3$. It remains to treat $k=q-1$.
In every displayed type, the $\varepsilon=0$ branch actually
gives a $(q-1)\to(q-1)$ compression, also excluded by that
proposition. Hence throughout the remainder $\varepsilon=1$.

## 6. The maximal-rank bivector forces an actual 3-to-4 compression

Now $\operatorname{rank}B=q-1$ and $\ker B$ is a one-dimensional
subspace of $U^*$. For any three-dimensional $R\subset D$,

\[
\dim B^{-1}(R)=4.
\tag{6.1}
\]

We prove in every type that one three-space $R\subset U$ satisfies
$R\subset D$ and $XR+YR+ZR\subset B^{-1}(R)$. This is a
forbidden simultaneous $3\to4$ compression.

### 6.1 Three distinct Pfaffian points

For Type I the common $C$ in (5.1) has rank $q-3$. Its radical
$R=\ker C$ has dimension three and contains the three Pfaffian
vectors

\[
u=P([1:0:0]),\quad v=P([0:1:0]),\quad w=P([0:0:1]).
\]

They are independent by length-three separation and each belongs
to $D$ by $\varepsilon=1$. Hence they span $R\subset D$.
For $r\in R$, $XBXr=0$ gives $BXr\in\mathbb Cu$, and similarly
$BYr\in\mathbb Cv$, $BZr\in\mathbb Cw$. Thus all three images
of $R$ lie in $B^{-1}(R)$, contradicting (6.1) and the inherited
no-$3\to4$ theorem.

### 6.2 A double point and another point

For Type II put $u=P(Y)$, $v=P(Z)$, and let $w$ be a tangent
Pfaffian lift at $Y$ in direction $X$, chosen so that

\[
Yu=0,\qquad Yw+Xu=0.
\tag{6.2}
\]

The common $C=YBY=ZBZ$ has rank $q-3$. Its radical contains $u,v$.
Applying the mixed equation in (5.2) to $u$ also gives
$YBXu=0$, hence $Cw=0$ by (6.2). The double-point-plus-point
length-three scheme has independent Pfaffian images, so
$R=\ker C=\langle u,v,w\rangle$.

For each $r\in R$, write $BYr=a_r u$. The mixed equation gives

\[
YBXr=-XBYr=-a_r Xu=a_rYw,
\]

and therefore

\[
BXr-a_r w\in\mathbb Cu.
\tag{6.3}
\]

Some $a_r$ is nonzero: otherwise $YR\subset\ker B$, which has
dimension one, although $\ker Y\cap R=\mathbb Cu$ makes
$\dim YR=2$. As $BXr,u\in D$, equation (6.3) implies $w\in D$.
The other two generators already belong to $D$ by
$\varepsilon=1$. Finally (6.3), $BYR\subset\mathbb Cu$, and
$BZR\subset\mathbb Cv$ give all three images in $B^{-1}(R)$.
This again contradicts no-$3\to4$.

### 6.3 A curvilinear triple point

For Type III work over $A=\mathbb C[t]/(t^3)$ and set

\[
\Omega(t)=Z+tY+t^2X.
\]

Equations (5.3) state literally that

\[
\Omega(t)B\Omega(t)=C:=ZBZ\quad\text{over }A.
\tag{6.4}
\]

Its rank is $q-3$ at $t=0$, and put $R=\ker C$. Choose a local
Pfaffian generator

\[
P(t)=u+t v+t^2w\quad\text{over }A.
\]

The matrix $\Omega(t)$ has kernel the free rank-one $A$-module
$AP(t)$: a nonzero maximal minor at $t=0$ is a unit in $A$,
and the usual Pfaffian identity gives the generator. Multiplying
(6.4) by $P(t)$ gives $Cu=Cv=Cw=0$. The coefficient curve
$[t^2:t:1]$ defines a curvilinear length-three scheme, so length-three
separation says that $u,v,w$ are independent. Thus they span $R$.

For each constant $r\in R$, equation (6.4) yields

\[
B\Omega(t)r=f_r(t)P(t),\qquad f_r(t)=a_r+t b_r+t^2c_r.
\]

Its three coefficients are

\[
BZr=a_ru,\qquad BYr=a_rv+b_ru,\qquad
BXr=a_rw+b_rv+c_ru.
\tag{6.5}
\]

Again some $a_r$ is nonzero: otherwise $ZR\subset\ker B$, while
$\ker Z\cap R=\mathbb Cu$ implies $\dim ZR=2$.
Since $u\in D$, the second and then the third equation of (6.5)
force $v,w\in D$. All equations in (6.5) then put $XR,YR,ZR$
inside $B^{-1}(R)$, a contradiction.

### 6.4 The full infinitesimal tangent scheme

For Type IV put $u=P(X)$ and choose tangent lifts $v,w$ with

\[
Xu=0,\qquad Xv+Yu=0,\qquad Xw+Zu=0.
\tag{6.6}
\]

The response $C=XBX$ has rank $q-3$. Equations (5.5) applied to
$u$ give $Cv=Cw=0$, while $Cu=0$. Length-three separation for
the square of the maximal ideal at $[1:0:0]$ makes these three
vectors independent, so $R=\ker C=\langle u,v,w\rangle$.

For $r\in R$ write $BXr=a_ru$. The two mixed identities give

\[
BYr-a_rv\in\mathbb Cu,
\qquad BZr-a_rw\in\mathbb Cu.
\tag{6.7}
\]

Some $a_r\ne0$ by the same two-dimensional-image argument for
$XR$. Hence $v,w\in D$, and (6.7) places every image of $R$ in
$B^{-1}(R)$. The final type is also impossible.

The four contradictions exclude every relation pencil without a
square. Equation (3.2) proves Theorem 1.1.

## 7. The complete four-response classification

The proof through Section 6 establishes that every $w(B)=4$ has
a rank-one relation. Thus $B=u\wedge v$ with $u=P(t)$.
Place $t=[0:0:1]$ and write

\[
\Omega u=xf+yg,\qquad \Omega v=ze+xa+yb.
\tag{7.1}
\]

The covectors $f,g$ are independent: two independent coefficient
points killing $u$ would make the Pfaffian map constant on their
line. Also $e\ne0$, because $v$ is independent of $u=\ker Z$.

If $e\in\langle f,g\rangle$, then $v$ belongs to the three-space
over the Pfaffian tangent plane at $u$. Indeed differentiating
$\Omega P=0$ identifies that tangent space modulo $u$ with
$Z^{-1}\langle f,g\rangle/\mathbb Cu$. Therefore $B$ is a
Pfaffian tangent bivector.

Suppose $e\notin\langle f,g\rangle$, and put
$H_0=\langle f,g,e\rangle$. The $xz,yz$ coefficient vectors
$f\wedge e,g\wedge e$ are independent in $\Lambda^2H_0$.
Modulo this space, the $x^2,xy,y^2$ coefficients have mixed
components

\[
f\otimes\bar a,\qquad
f\otimes\bar b+g\otimes\bar a,\qquad
g\otimes\bar b
\quad\text{in }H_0\otimes(U^*/H_0).
\tag{7.2}
\]

If $\bar a,\bar b$ were independent, these three vectors would
be independent, giving $w(B)\ge5$. If both were zero, every
response would lie in $\Lambda^2H_0$, giving $w(B)\le3$.
Thus they span exactly one nonzero line. The total first-order
image of $\langle u,v\rangle$ has dimension four.

Choose a fourth covector $c$ modulo $H_0$. In the ordered basis
$f,g,e,c$, the two columns in (7.1) take the form

\[
\begin{pmatrix}x\\y\\0\\0\end{pmatrix},\qquad
\begin{pmatrix}\ell_1\\\ell_2\\z+\ell_3\\\ell\end{pmatrix},
\tag{7.3}
\]

where $\ell_1,\ell_2,\ell_3,\ell$ are linear forms in $x,y$,
and $\ell\ne0$. Their five possibly nonzero minors span

\[
W_B=\langle
D,\ x(z+\ell_3),\ y(z+\ell_3),\ x\ell,\ y\ell
\rangle,
\qquad D=x\ell_2-y\ell_1.
\tag{7.4}
\]

The last four displayed quadrics are independent. The first two
have independent $xz,yz$ parts, while the last two are independent
binary quadrics. Since $w(B)=4$ and $D$ has no $z$ term,

\[
D\in\ell\langle x,y\rangle.
\tag{7.5}
\]

Consequently the actual minor ideal in degree two is

\[
W_B=\langle x,y\rangle\langle\ell,z+\ell_3\rangle
\quad\text{in degree two}.
\tag{7.6}
\]

It is exactly the degree-two ideal of two distinct reduced points:
$t=[0:0:1]$ and the point $t'$ cut out by
$\ell=z+\ell_3=0$. They are distinct because $z+\ell_3$ does
not vanish at $t$. At $t$ this ideal is locally $(x,y)$, and at
$t'$ at least one of $x,y$ is a unit, so it is locally
$(\ell,z+\ell_3)$. There is no other projective support.
Both this four-space and $I_{\{t,t'\},2}$ have dimension four,
which also verifies the stated quadratic-ideal equality.

At $t'$ the two columns are dependent, so the restriction of
$\Omega(t')$ to $\langle u,v\rangle$ has a nonzero kernel.
The full kernel is $\mathbb CP(t')$, and the Pfaffian embedding
ensures $P(t')$ is independent of $u=P(t)$. Thus

\[
\langle u,v\rangle=\langle P(t),P(t')\rangle.
\tag{7.7}
\]

This proves that the remaining case is a Pfaffian secant. In
particular a four-response support line meeting the Pfaffian
surface in a single reduced point is impossible.

For completeness, in the tangent case choose the coefficient
direction so that $e=f$. Formula (7.1) then gives only four
possible nonzero monomials in the compound:

\[
yz,\quad x^2,\quad xy,\quad y^2.
\tag{7.8}
\]

The established universal response floor $w(B)\ge4$ makes their
coefficient vectors independent. Hence $W_B$ is their full span,
the quadratic ideal of the double point at $[0:0:1]$ in direction
the $x$ axis. Its local ideal is $(y,x^2)$.

Conversely, a secant bivector has two distinct rank-one relations,
so $w(B)\le4$. A tangent bivector has the four-term expression
(7.8), so it also has $w(B)\le4$. The universal floor gives
equality in both cases. We have proved

\[
\boxed{
w(B)=4\iff
[B]\text{ is a Pfaffian secant or tangent bivector},
\qquad W_B=I_{\Gamma,2},\quad\operatorname{length}\Gamma=2.
}
\tag{7.9}
\]

The floor and its precise range $q\ge9$ are in
[eta-rank-two-auxiliary-pencil.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-rank-two-auxiliary-pencil.md).
The new no-square argument is what raises (7.9) to a complete
classification on the generic actual-net open for odd $q\ge11$.

## 8. Exact use in the surviving coefficient strata

The result is independent of the body coefficient plane. It applies
to every occurrence of a four-response auxiliary member, with no
assumption that its pencil already contains a decomposable member.

For example, suppose an actual coefficient-rank-two raw source
$a=A\otimes\alpha+B\otimes\beta$ has $c(K)=7$ and joint quadratic
target dimension five. Then the exact inclusion
$D_a\subset\ker C_K$ is equality, both sides having dimension five.
If $\alpha$ has quadratic rank three, projection to the $A$
coordinate gives

\[
\dim\ker C_B=5-3=2,
\qquad w(B)=4.
\tag{8.1}
\]

Thus (7.9) identifies this actual complementary member as a
Pfaffian secant or tangent, and identifies its precise four-dimensional
quadratic coordinate span. The prior completed secant/tangent
raw-source exclusion applies if additionally $A\wedge B=0$.
Neither (8.1) nor (7.9) proves that extra wedge equation; it remains
a separate obligation on this branch.

The exact correlated response inclusion is retained throughout.
The theorem never treats compound entries as independent, never
estimates an actual coefficient Grassmann image by an auxiliary
parameter count, and never removes an eta boundary, primitive
correction, incoming image, or higher differential term. Complete
second-compound injection, the first wall, and generic RC remain
unproved by this auxiliary classification.
