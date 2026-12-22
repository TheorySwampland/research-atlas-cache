# Tangent-plane response and a nondecomposable pencil exclusion

Date: 2026-10-28. Status: the simultaneous tangent-plane expansion theorem,
the structured nondecomposable-pencil exclusion, and the obstruction to a
uniform ten-response shortcut below are proved. This is a proper family of
auxiliary pencils, not a classification of all nondecomposable pencils.
The complete second compound and the first wall remain open.

## 1. Actual setting and the statements

Let $q=2h+1\ge11$, $\dim U=q$, and let

\[
\Omega(x,y,z)=x\Omega_x+y\Omega_y+z\Omega_z
\]

be an actual ternary alternating net. All its compounds are formed from
these same three original matrices. Retain the established nonempty open
where $\Omega(t)$ has corank one at every $t\in\mathbb P^2$ and its
Pfaffian map $P:\mathbb P^2\to\mathbb P(U)$ is an embedding. Write
$u=P(t)$ and let $R_t\subset U$ be the three-dimensional vector space over
the projective tangent plane to the Pfaffian surface at $[u]$.

The first result is a statement entirely about the original matrices:

**Theorem 1.1.** For every odd $q\ge11$, a nonempty open of actual nets
satisfies, simultaneously for all $t\in\mathbb P^2$,

\[
\boxed{\dim\left(\Omega_xR_t+\Omega_yR_t+\Omega_zR_t\right)=6.}
\tag{1.1}
\]

This dimension is independent of the chosen basis of the coefficient
three-space. The value six is the largest possible: differentiating
$\Omega P=0$ shows that the contribution of the matrix at $t$ and the
three images of $u$ together span only a two-plane.

For a constant auxiliary bivector $D$, let $C_D$ be the actual coefficient
map of $\Lambda^2\Omega(x,y,z)D$, and put

\[
w(D)=\operatorname{rank}C_D,\qquad
c(K)=\dim\sum_{D\in K}\operatorname{im}C_D.
\tag{1.2}
\]

For each $t$, choose $v,w$ so that $u,v,w$ form a basis of $R_t$. Consider
the following auxiliary pencils:

\[
D_0=u\wedge v,\qquad
D_1=v\wedge w+u\wedge s,\qquad
K=\langle D_0,D_1\rangle,
\quad s\in U.
\tag{1.3}
\]

Changing a lift of $v$ or $w$ only changes the available vector $s$.
Thus (1.3) defines a geometric family independent of a complement to
$\mathbb Cu$. If $s\notin R_t$, then $D_1$ has rank four; in particular
this pencil is not a line in the decomposable-bivector Grassmannian.

**Theorem 1.2.** On the open of Theorem 1.1, every pencil (1.3) satisfies

\[
\boxed{w(D_0)=4,\qquad 8\le c(K)\le9.}
\tag{1.4}
\]

On the common actual net/body open used in the inherited rank-two
reduction, no coefficient-rank-two raw second-compound source is supported
on any of these pencils.

The upper bound in (1.4) is also an obstruction to a tempting stronger
auxiliary claim: even for general actual nets and arbitrarily large odd
$q$, it is **false** that every pencil containing a nondecomposable
bivector has at least ten joint responses. Here the sharper inherited
source constraint, $c(K)\le3+\min_{D\in K\setminus0}w(D)$, is essential.
For (1.3) it requires $c(K)\le7$, and the lower bound eight excludes the
source. The obstruction to the ten-response shortcut is not a raw kernel
vector and is not an RC counterexample.

## 2. Exact block coordinates at one coefficient point

Place $t$ at $[0:0:1]$ and fix a complement $Q$ to $\mathbb Cu$. Let
$u^*$ be the covector equal to one on $u$ and zero on $Q$. On the
corank-one chart write

\[
\Omega_z|_Q=J,\qquad
\Omega_x|_Q=A,\qquad
\Omega_y|_Q=B,\qquad
\Omega u=xf+yg,
\tag{2.1}
\]

where $J$ is nondegenerate alternating and $f,g\in Q^*$ are independent.
These are ordinary block coordinates of the original net. In particular,
$A,B$ vary independently through alternating forms on $Q$, independently
of $f,g$.

Choose the tangent lifts and the scalar

\[
v=J^{-1}f,\qquad w=J^{-1}g,\qquad
\kappa=g(v)=-f(w).
\tag{2.2}
\]

Differentiating $\Omega P=0$ at $t$ gives the tangent vectors $-v,-w$
modulo $u$, so these choices indeed span $R_t$ with $u$. Set

\[
H=\langle f,g\rangle\subset U^*,\quad N=U^*/H,
\]

and use a bar for projection to $N$. Define actual covectors

\[
a=Av,\quad b=Bv-\kappa u^*,\quad
c=Aw+\kappa u^*,\quad d=Bw.
\tag{2.3}
\]

Alternation, including the $u^*$ coordinates, gives exactly

\[
\Omega v=zf+xa+yb,\qquad
\Omega w=zg+xc+yd.
\tag{2.4}
\]

In particular

\[
\sum_i\Omega_iR_t=H+\langle a,b,c,d\rangle.
\tag{2.5}
\]

Theorem 1.1 is therefore equivalent to independence of
$\bar a,\bar b,\bar c,\bar d$ in $N$, simultaneously at all points.
No bilinear or quadratic coefficient of the compound has been varied
independently in (2.1)--(2.5).

## 3. A fixed-point bad-locus bound

Fix $t$ and then fix $u,J,f,g$ on the chart (2.1). The following
determinantal estimates use only free cross blocks of $A,B$.

### 3.1 The nonisotropic two-plane in $Q$

Suppose $\kappa\ne0$. Then $L=\langle v,w\rangle$ is a nondegenerate
symplectic two-plane. Let $M=L^{\perp_J}\subset Q$, so

\[
\dim M=q-3,\qquad Q=L\oplus M.
\]

Both $f,g$ vanish on $M$, so restriction to $M$ descends from $N$.
The map

\[
(A,B)\longmapsto
(Av|_M,Bv|_M,Aw|_M,Bw|_M)\in(M^*)^4
\tag{3.1}
\]

is surjective. Indeed these are the two independent cross columns for
each of two alternating matrices relative to $L\oplus M$; prescribe
them freely and fill the opposite cross block by alternation.

If $\bar a,\bar b,\bar c,\bar d$ are dependent, their restrictions to
$M$ have rank at most three. The latter is the usual determinantal locus
of a $(q-3)\times4$ matrix, of codimension $q-6$. Consequently the
fixed-$t$ failure locus on $\kappa\ne0$ has codimension at least

\[
q-6.
\tag{3.2}
\]

### 3.2 The isotropic two-plane in $Q$

Suppose $\kappa=0$. Since $f,g$ are independent, $L=\langle v,w\rangle$
is an isotropic two-plane. Choose an isotropic dual two-plane $L'$ and a
symplectic complement $M$, giving

\[
Q=L\oplus L'\oplus M,\qquad \dim M=q-5.
\]

Again restriction to $M$ descends from $N$, and exactly the same cross-block
argument proves surjectivity of (3.1), now to four arbitrary covectors
on a $(q-5)$-space. The rank-at-most-three locus has codimension $q-8$
in these block variables.

The equation $\kappa=g(J^{-1}f)=0$ is a genuine codimension-one condition
on the independent frame $(f,g)$. For each nonzero $f$, it is a
hyperplane condition on $g$, and it contains independent frames. Thus the
fixed-$t$ failure locus on this stratum has codimension at least

\[
1+(q-8)=q-7.
\tag{3.3}
\]

This count does not charge any of the six scalar skew-symmetry relations
on $L$ as independent conditions on the free cross blocks. The free
blocks live on $L\times M$, and are independent of those relations.

Combining (3.2)--(3.3), the fixed-$t$ bad locus has codimension at least
$q-7$. It is therefore at least four when $q\ge11$.

## 4. Simultaneity over the coefficient plane

The condition in (2.5) is intrinsic: $R_t$ is the tangent three-plane to
the Pfaffian map, and its image under all three original alternating
matrices does not depend on any of the charts used above. Over the
accepted actual-net open and $\mathbb P^2$, these are algebraic vector
bundles and an algebraic rank condition.

For each fixed $t$, Sections 3.1--3.2 give codimension at least $q-7$
in actual net space. The coefficient plane has dimension two, so the
bad incidence projects to a locus of codimension at least

\[
q-9>0\qquad(q\ge11).
\tag{4.1}
\]

The projection is proper, because the coefficient plane is projective.
The complement of its image is therefore a nonempty Zariski open, and
(1.1) holds there for all $t$ simultaneously. This proves Theorem 1.1.
The argument remains valid when the auxiliary point and tangent basis
depend on the net. No finite list of nets or values of $q$ is tested.

## 5. The two correlated response spaces

Work on the open of Theorem 1.1. For any $s$ in (1.3), remove its $u$
component and put $e=Js\in Q^*$. The $z$ coefficient of $\Omega s$ is
$e$; its other two coefficients need not be specified.

From (2.4), the response of $D_0=u\wedge v$ is exactly

\[
\begin{split}
(\Lambda^2\Omega)D_0
={}&yz\,g\wedge f+x^2f\wedge a\\
&+xy(f\wedge b+g\wedge a)+y^2g\wedge b.
\end{split}
\tag{5.1}
\]

Its four coefficient vectors lie in $H\wedge U^*$. Modulo $\Lambda^2H$,
identify this space with $H\otimes N$. The last three displayed vectors
become

\[
f\otimes\bar a,\qquad
f\otimes\bar b+g\otimes\bar a,\qquad
g\otimes\bar b.
\tag{5.2}
\]

They are independent because $\bar a,\bar b$ are independent. The first
coefficient $g\wedge f$ is nonzero and spans $\Lambda^2H$. Hence
$w(D_0)=4$.

For $D_1=v\wedge w+u\wedge s$, its $z^2$ coefficient is
$f\wedge g$, which already belongs to the space (5.1). Its entire
quadratic response has at most six coefficients. Thus

\[
c(K)\le4+6-1=9.
\tag{5.3}
\]

This proves the asserted upper bound using a literal shared coefficient
of the same matrix net.

## 6. The lower bound eight

Projection to $\Lambda^2N$ kills the response (5.1). For $D_1$, its
$x^2,xy,y^2$ coefficients project respectively to

\[
\bar a\wedge\bar c,\qquad
\bar a\wedge\bar d+\bar b\wedge\bar c,\qquad
\bar b\wedge\bar d.
\tag{6.1}
\]

The terms coming from $(\Omega u)\wedge(\Omega s)$ disappear under this
projection. The three vectors in (6.1) are independent, since
$\bar a,\bar b,\bar c,\bar d$ are independent.

It remains to gain at least one new vector inside $H\wedge U^*$ beyond
the four in (5.1). The $xz$ and $yz$ coefficients of the same $D_1$
response are

\[
E_x=f\wedge(c+e)-g\wedge a,\qquad
E_y=f\wedge d+g\wedge(e-b).
\tag{6.2}
\]

Suppose both belonged to the response space (5.1). Reduce modulo
$\Lambda^2H$ and use the ordered basis $f,g$ of $H$. Membership of $E_x$
would give scalars $\alpha,\beta,\gamma$ with

\[
(\bar c+\bar e,-\bar a)
=(\alpha\bar a+\beta\bar b,
  \beta\bar a+\gamma\bar b).
\tag{6.3}
\]

Since $\bar a,\bar b$ are independent, its second coordinate forces
$\beta=-1$, $\gamma=0$, and consequently

\[
\bar c+\bar e=\alpha\bar a-\bar b.
\tag{6.4}
\]

Membership of $E_y$ similarly forces both $\bar d$ and $\bar e-\bar b$
into $\langle\bar a,\bar b\rangle$. Thus $\bar e$ belongs to that
two-plane, and (6.4) forces $\bar c$ to belong to it as well. This
contradicts the four-vector independence.

At least one coefficient in (6.2) therefore supplies a fifth independent
vector inside $H\wedge U^*$. Together with the three independent
quotient vectors (6.1), this proves

\[
c(K)\ge5+3=8.
\tag{6.5}
\]

The argument works for every $s$, including choices depending on the net
and on $t$. No independence between compound coefficients was used.

## 7. Exclusion of the actual raw coefficient plane

We now apply the actual body input, with $Z=E_{q+1}\otimes\mathbb C^2$
and source degree $q-1$.
The inherited [auxiliary-pencil theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-rank-two-auxiliary-pencil.md)
retains the full summed body ideal and proves, for a coefficient-rank-two
raw source with auxiliary pencil $K$,

\[
c(K)\le3+\min_{0\ne D\in K}w(D).
\tag{7.1}
\]

Here is the specific argument needed for (1.3). Write a hypothetical
source as

\[
\mathfrak a=D_0\otimes\alpha+D_1\otimes\beta,
\qquad \alpha,\beta\text{ independent},\qquad
(\Lambda^2\Omega)\mathfrak a=0.
\]

The [adjacent-primitive result](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md)
places the coefficients in the full summed ideal of the three body
forms. The [rank-at-most-two body theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-rank-two-exclusion.md)
then gives $\operatorname{rank}m_\beta\ge3$ for the actual quadratic
body-action map $m_\beta:S_2\to\Lambda^{q+3}Z$.

The two coefficient contractions in the raw equation are opposite.
Sylvester's rank inequality bounds their common rank below by
$w(D_1)+\operatorname{rank}m_\beta-6\ge w(D_1)-3$.
Their common auxiliary image is contained in
$\operatorname{im}C_{D_0}\cap\operatorname{im}C_{D_1}$. Consequently

\[
c(K)\le w(D_0)+w(D_1)-(w(D_1)-3)=7,
\tag{7.2}
\]

since $w(D_0)=4$. This contradicts (6.5), proving Theorem 1.2's raw
exclusion. The proof keeps the body fiber; it does not use the auxiliary
family dimension as a surrogate for a coefficient-span incidence bound.

## 8. Scope and remaining problem

The result treats all pencils (1.3), including a nondecomposable family
with a rank-four member. It does not classify a general nondecomposable
pencil with $c(K)\le9$, or one whose every nonzero member has six responses.
Pencils containing a tangent decomposable member but whose second member
has a different projection to $\Lambda^2(U/\mathbb Cu)$ also remain open.

The source exclusion is a literal statement about the actual raw kernel
in $\Lambda^2U\otimes\Lambda^{q-1}Z$. The full target eta boundary,
including its cubic primitive, must still be handled by the inherited
[second-primitive theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-second-primitive.md)
when passing to actual eta cohomology. No arbitrary incoming image,
spectator component, or higher corrected-differential term has been
discarded. No full second-compound injection, first-wall vanishing, or
generic RC conclusion follows from the present partial exclusion.
