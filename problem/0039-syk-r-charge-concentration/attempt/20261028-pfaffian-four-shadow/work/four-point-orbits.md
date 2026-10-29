# Four-point factor schemes in the second-label-two body channel

Date: 2026-10-28. Status: the complete intersection classification,
its orbit closures, and the constant-rank-four plane obstruction below
are proved. These are exact body statements. Their use in the actual
second-compound problem requires the source reductions stated in the
companion notes.

## 1. The exact factor-scheme interface

Let $H$ be a two-dimensional complex vector space and identify the
coefficient plane of the three actual body forms with
$\mathbb P(\operatorname{Sym}^2H)$. Use binary coordinates $X,Y$ and
write the universal quadratic as

\[
p=uX^2+aXY+bY^2.
\tag{1.1}
\]

This is a coordinate normalization of the actual body conic;
in the root-form coordinates its middle coefficient is twice the
middle body variable. The discriminant is

\[
\Delta=a^2-4ub.
\tag{1.2}
\]

Fix the actual body channel with second label $b_{\rm lab}=2$,
depth $s\ge1$, and critical relative degree $s$. Put

\[
m=s+1\ge2.
\]

The complete
[factor-scheme criterion, Proposition 7.1](response-eight-geometry.md)
says the following. If $W\subset S_2$ is a two-dimensional space of
coprime actual coefficient quadrics and
$\Gamma=V(W)\subset\mathbb P(\operatorname{Sym}^2H)$, then

\[
\operatorname{Ann}_{M_{s,2}}(W)_s
\cong
\left\{
F\in\operatorname{Sym}^{2m+2}H:
F\in p^m\operatorname{Sym}^2H
\text{ over }\Gamma
\right\}.
\tag{1.3}
\]

The right side means a constant binary form in the indicated
subbundle on the entire nonreduced scheme. It is not a test only at
the reduced support. The companion proof uses the full actual Cartan
map, the Frobenius pairing on the complete intersection algebra, and
the exact hyperplane of linear coefficient functions. Thus (1.3)
retains every body relation.

For a fixed nonzero binary form $F$ of degree $2m+2$, define its
factor scheme $\mathcal D_m(F)$ by the condition

\[
F\in p^m\operatorname{Sym}^2H.
\tag{1.4}
\]

More formally, multiplication embeds the rank-three bundle
$\mathcal O(-m)\otimes\operatorname{Sym}^2H$ into the trivial bundle
with fiber $\operatorname{Sym}^{2m+2}H$. The image is a subbundle,
because multiplication by a nonzero polynomial is injective at every
point. The scheme $\mathcal D_m(F)$ is the zero scheme of the
constant section $F$ in its quotient. Equation (1.3) is therefore
equivalent to scheme-theoretic containment
$\Gamma\subset\mathcal D_m(F)$ for some $F\ne0$.

**Theorem 1.1.** For every $m\ge2$, a complete intersection
$\Gamma$ of two coprime quadrics has such a containment if and only
if, after a binary linear change of coordinates, it is one of the
following two types:

1. **Non-null support:**
   \[
   F=(XY)^{m+1},\qquad
   \Gamma=V(u^2,b^2).
   \tag{1.5}
   \]
   The support is the single non-null quadratic $XY$.
2. **Null support:**
   \[
   F=X^{2m+2},\qquad
   \Gamma=
   V\left(b^2,\ ub-c_m a^2+\ell ab\right),
   \quad
   c_m=\frac{m+2}{6},\quad \ell\in\mathbb C.
   \tag{1.6}
   \]
   The support is the single null quadratic $X^2$.

For fixed $m$, each type is one two-dimensional $\operatorname{SL}_2$
orbit. Both orbits are closed within the open set of coprime
quadratic pencils. Neither contains a complete curve.
The first orbit is independent of $m$.

Sections 2--5 prove the classification, and Sections 6--7 establish
the orbit assertions and their coefficient-plane consequence.

## 2. Local factor schemes at two distinct roots

Factor $F$ into linear binary factors with multiplicities $r_i$.
The reduced support of $\mathcal D_m(F)$ consists precisely of

- quadratics $L_iL_j$, $i\ne j$, with $r_i,r_j\ge m$;
- quadratics $L_i^2$ with $r_i\ge2m$.

There are finitely many such quadratics, so the factor scheme is
zero dimensional.

At a quadratic with two distinct roots, the root coordinates are
étale local coordinates on the coefficient plane. Write the two
small root displacements as $\xi,\zeta$. Because their two linear
factors remain relatively prime over the completed local base,
divisibility by $p^m$ is equivalent to order-$m$ divisibility at
each moving root.

For a root of multiplicity $r\ge m$, the relevant Taylor
coefficients are $F^{(j)}(\xi)$ for $0\le j<m$. The last of these
is $\xi^{r-m+1}$ times a unit, and all the others are divisible
by that power. Therefore the complete local factor ideal is

\[
\boxed{
(\xi^{r_i-m+1},\ \zeta^{r_j-m+1}).
}
\tag{2.1}
\]

In particular its local length is

\[
(r_i-m+1)(r_j-m+1).
\tag{2.2}
\]

The étale root coordinates in this argument preserve the full
scheme structure; no infinitesimal root conditions are omitted.

## 3. Local factor schemes at a double root

Put the double root at $X^2$ and use the affine chart $u=1$:

\[
p=X^2+aXY+bY^2.
\tag{3.1}
\]

Its multiplicity in $F$ is one of $2m,2m+1,2m+2$.

### 3.1 Multiplicity exactly 2m

Write $F=X^{2m}Q_0(X,Y)$ with $Q_0(0,1)\ne0$.
A first-order deformation of (1.4) has the form

\[
mX^{2m-2}(\dot aXY+\dot bY^2)Q_0
+X^{2m}\dot Q=0.
\]

Divisibility by $X^{2m}$ forces
$(\dot aXY+\dot bY^2)Q_0$ to be divisible by $X^2$.
Since $Q_0$ is a unit at the root $X=0$, both
$\dot a,\dot b$ vanish. The local Artin ring has zero cotangent
space and is reduced, by Nakayama. Its length is one.

### 3.2 Multiplicity exactly 2m plus one

Choose the other root as $Y$, so $F=X^{2m+1}Y$.
Comparison of the highest coefficients forces the quotient
quadratic in $F=p^m Q$ to be

\[
Q=XY-maY^2.
\]

The first remaining coefficients give

\[
mb-\frac{m(m+1)}2a^2=0
\]

and

\[
-mab-\frac{m(m-1)(m+1)}3a^3=0.
\]

Substituting the first equation in the second leaves a nonzero
multiple of $a^3$, with coefficient
$-m(m+1)(2m+1)/6$. Every further coefficient has larger
weighted degree, with weights $\deg a=1$, $\deg b=2$, and vanishes
in the resulting quotient. Thus the exact local ideal is

\[
\boxed{
\left(b-\frac{m+1}{2}a^2,\ a^3\right),
}
\tag{3.2}
\]

of length three.

### 3.3 Pure multiplicity 2m plus two

Now $F=X^{2m+2}$. Comparison of the first three highest
coefficients uniquely determines

\[
Q=X^2-maXY+
\left[\frac{m(m+1)}2a^2-mb\right]Y^2.
\tag{3.3}
\]

The next two remainder coefficients are

\[
R_3=m(m+1)
\left[-ab+\frac{m+2}{6}a^3\right]
\tag{3.4}
\]

and

\[
R_4=m(m+1)
\left[
-\frac{b^2}{2}
-\frac{m-2}{2}a^2b
+\frac{(m-1)(m+2)}8a^4
\right].
\tag{3.5}
\]

Put

\[
c_m=\frac{m+2}{6},\qquad
d_m=\frac{(m+2)(m+1)}{12}.
\]

Reducing (3.5) by (3.4) gives the exact two-generator ideal

\[
\boxed{
I_m=(ab-c_m a^3,\ b^2-d_m a^4).
}
\tag{3.6}
\]

Indeed

\[
d_m-c_m^2=\frac{(m+2)(2m+1)}{36}\ne0.
\]

Multiplying the first relation by $b$, and comparing with
$a$ times the second, gives $a^5=0$. Then every monomial of
weighted degree at least five vanishes. This kills every
higher remainder coefficient, so (3.6) is the full factor
ideal rather than a necessary truncation.

For example the lexicographic Gröbner basis, with $b>a$, consists
of the two relations in (3.6) together with $a^5$; its sole
nontrivial overlap reduces by $(d_m-c_m^2)a^5$.
The local algebra has basis

\[
1,\ a,\ a^2,\ a^3,\ a^4,\ b
\tag{3.7}
\]

and length six.

## 4. Exhaustion of the binary multiplicity patterns

Suppose first that $m\ge3$. At most two distinct roots of $F$
can have multiplicity at least $m$, because $3m>2m+2$.

If there are two such roots, write their multiplicities as
$m+i,m+j$, where $i,j\ge0$ and $i+j\le2$.
Their only possible factor point has local length
$(i+1)(j+1)$. A length at least four occurs only for
$i=j=1$, so

\[
F=(L_1L_2)^{m+1}.
\tag{4.1}
\]

Neither multiplicity reaches $2m$, and there is no null factor
point. Thus this factor scheme has length exactly four and
$\Gamma$ must be the entire scheme.

If there is only one root of multiplicity at least $m$, a
quadratic factor requires that multiplicity to be at least
$2m$. The local lengths from Section 3 are one, three, and six.
Only the pure power $F=L^{2m+2}$ can contain a length-four scheme.
If there is no such root there is no factor point at all.

For $m=2$, the degree is six. The possible extra distributions
of roots with multiplicity at least two are as follows:

| Eligible multiplicities | Complete factor-scheme contribution |
| --- | --- |
| $(2,2,2)$ | Three reduced non-null factor points; total length three. |
| $(2,2)$, with no further eligible root | One reduced factor point. |
| $(3,2)$ | One factor point of length two. |
| $(3,3)$ | One factor point of length four, as in (4.1). |
| $(4,2)$ | A non-null factor point of length three and a null factor point of length one. |
| One eligible root of multiplicity $4,5,6$ | Null local lengths one, three, six respectively. |

A single eligible root of smaller multiplicity gives no quadratic
factor. This list exhausts the partitions of six relevant to
(1.4).

The only extra length-four possibility is $F=X^4Y^2$.
At the non-null factor $XY$, formula (2.1) gives a triple point
obtained by moving the $X$ factor while keeping the $Y$ factor
fixed. It lies scheme-theoretically on the line of quadratics
divisible by $Y$. Its other factor point is $X^2$, which is
outside that line. The complete factor scheme has length four,
so any length-four $\Gamma$ inside it must equal it.

A conic vanishing on a length-three subscheme of a projective
line must contain that line: its restriction has degree two
and cannot have three zeros counting multiplicity unless it
vanishes identically. Therefore every conic through this
factor scheme contains the fixed-factor line. Two such conics
cannot be coprime. This eliminates the $(4,2)$ case.

Hence for every $m\ge2$, a coprime quadratic complete intersection
can arise only from (4.1) or from a pure power. These are the
two possibilities in Theorem 1.1.

## 5. The complete intersection schemes within those two possibilities

### 5.1 The non-null case

Normalize (4.1) to $F=(XY)^{m+1}$. The exact root ideal is
$(\xi^2,\zeta^2)$ by (2.1). Near $p=XY$, write

\[
p=(X+\xi Y)(Y+\zeta X)
=\zeta X^2+(1+\xi\zeta)XY+\xi Y^2.
\]

On the chart where the $XY$ coefficient equals one, its other
coordinates are
$\zeta/(1+\xi\zeta)$ and $\xi/(1+\xi\zeta)$.
Modulo $(\xi^2,\zeta^2)$ these are exactly $\zeta,\xi$.
Thus the unique length-four factor scheme has global quadratic
ideal

\[
\boxed{W=\langle u^2,b^2\rangle.}
\tag{5.1}
\]

It is a complete intersection of two coprime quadrics. This
scheme does not depend on $m$.

### 5.2 Every null complete intersection is curvilinear

For the pure power, the factor algebra is (3.6)--(3.7).
Let $\Gamma$ be a length-four complete intersection contained
in it. Its local algebra is Artin Gorenstein.

If its embedding dimension were two, its Hilbert function would
be $(1,2,1)$ and its maximal ideal would have cube zero. Relations
(3.6) would then give $ab=b^2=0$. The nonzero tangent class of
$b$ would be a socle element independent of the nonzero square
of the maximal ideal. This contradicts the one-dimensional
socle of a local complete intersection.

Thus $\Gamma$ is curvilinear. In a coordinate
$t$ on its local ring $\mathbb C[t]/(t^4)$, the leading terms
of (3.6) imply that $b$ has zero linear coefficient: its square
has no term of degree two, whereas $a^4=0$. Therefore $a$ has
a nonzero linear coefficient and is itself a uniformizer.
Write

\[
b=c'a^2+va^3\pmod {a^4}.
\]

The relation $ab-c_m a^3=0$ gives $c'=c_m$. The other
relation imposes no further condition modulo $a^4$.
Consequently all possible local ideals are

\[
\left(a^4,\ b-c_m a^2-va^3\right),
\qquad v\in\mathbb C.
\tag{5.2}
\]

### 5.3 The global quadrics and their sufficiency

A degree-at-most-two polynomial on the chart $u=1$ has the form

\[
A_0+A_1a+A_2b+A_3a^2+A_4ab+A_5b^2.
\]

On (5.2) its coefficients are
$A_0$, $A_1$, $c_mA_2+A_3$, and $vA_2+c_mA_4$.
Since $c_m\ne0$, the whole two-dimensional space of conics
vanishing on $\Gamma$ is therefore

\[
\left\langle
b^2,\ b-c_ma^2-\frac{v}{c_m}ab
\right\rangle.
\]

Homogenizing gives exactly

\[
\boxed{
W=\left\langle b^2,\ ub-c_ma^2+\ell ab\right\rangle,
\quad \ell=-v/c_m.
}
\tag{5.3}
\]

Conversely these quadrics are coprime, because the second is not
divisible by $b$. Their projective intersection has support
$[u:a:b]=[1:0:0]$ and length four. On its affine local ring,

\[
b(1+\ell a)=c_ma^2,\qquad b^2=0,
\]

so $a^4=0$ and both relations (3.6) hold. Thus every member
of (5.3) really is contained in the full factor scheme.
This proves the classification in both directions.

## 6. Exact orbit compactifications and absence of complete curves

The relevant action is the original $\operatorname{SL}_2$ action
on binary forms, preserving the fixed body conic. We give explicit
compactifications so that the absence of complete curves does not
rely on an informal parameter count.

Fix a volume form on $H$. For a nonzero binary linear form
$L\in H$, let $JL\in H^*$ be the covector obtained using that
volume form, and define the coefficient linear form

\[
\lambda_L(p)=p(JL).
\tag{6.1}
\]

For $L_1,L_2$ let $\mu_{12}(p)$ be twice the corresponding
polar evaluation of $p$, and put
$\delta=\det(L_1,L_2)$. In the basis $L_1=X,L_2=Y$, these
forms are $\lambda_X=b$, $\lambda_Y=u$, and $\mu_{XY}=-a$.
The exact binary quadratic identity is

\[
\boxed{
\mu_{12}^2-4\lambda_{L_1}\lambda_{L_2}
=\delta^2\Delta.
}
\tag{6.2}
\]

### 6.1 Non-null support orbit

For an unordered pair of distinct linear forms, (5.1) is

\[
W_0(L_1,L_2)
=\langle\lambda_{L_1}^2,\lambda_{L_2}^2\rangle.
\tag{6.3}
\]

This is one $\operatorname{SL}_2$ orbit, since the group is
transitive on unordered distinct pairs. It is parametrized by
the non-null quadratics, or $\mathbb P^2$ minus its discriminant
conic.

For a direct closure check, start with the ordered-pair parameter
space $\mathbb P(H)\times\mathbb P(H)$. The map
$L\mapsto\lambda_L^2$ is a rational normal quartic in its
five-dimensional span. Its Plücker wedge

\[
\lambda_{L_1}^2\wedge\lambda_{L_2}^2
\]

vanishes to first order on the diagonal. Divide all its
coordinates by the diagonal equation $\delta$. They become
sections of $\mathcal O(3,3)$ and have no common zero: off the
diagonal the two quartic points are distinct, and on the
diagonal the quartic is immersed.

This gives a morphism from the complete surface
$\mathbb P^1\times\mathbb P^1$ to the Grassmannian of quadratic
pencils. Its diagonal value is the tangent pencil

\[
\langle\lambda_L^2,\lambda_L\lambda_L'\rangle,
\tag{6.4}
\]

where $\lambda_L'$ is a nonzero tangent direction to the
coefficient conic modulo $\lambda_L$. Both quadrics in (6.4)
have the common factor $\lambda_L$.
Thus the closure of the orbit adds only common-factor pencils,
and the orbit is closed in the coprime-pencil open.

### 6.2 Null support orbit

Put $c=c_m$, so $c\ne0$ and $1-4c\ne0$.
For an ordered distinct pair, define

\[
W_c(L_1,L_2)=
\left\langle
\lambda_{L_1}^2,\
\lambda_{L_1}\lambda_{L_2}-c\mu_{12}^2
\right\rangle.
\tag{6.5}
\]

The expression is invariant under independent rescalings of the
two projective linear forms. Its second generator is also

\[
(1-4c)\lambda_{L_1}\lambda_{L_2}-c\delta^2\Delta.
\]

For $L_1=X$, $L_2=Y+tX$, direct evaluation gives

\[
W_c(X,Y+tX)
=\left\langle
b^2,\ ub-ca^2+(4c-1)t\,ab
\right\rangle.
\tag{6.6}
\]

The discarded term is a multiple of $b^2$. Since $4c-1\ne0$,
every finite $\ell$ in (5.3) occurs. Thus (6.5) parametrizes
exactly the null-support family, and equivariance shows that
it is one $\operatorname{SL}_2$ orbit.

Its Plücker wedge is

\[
\lambda_{L_1}^2\wedge
\left(\lambda_{L_1}\lambda_{L_2}-c\mu_{12}^2\right),
\tag{6.7}
\]

of bidegree $(6,2)$. It vanishes on the diagonal and is divisible
by $\delta$. To check the extension and its order, set
$L_2=L_1+\varepsilon M$ locally. Then

\[
\lambda_{L_2}
=\lambda_{L_1}+\varepsilon\mu_{1M}
+\varepsilon^2\lambda_M.
\]

After subtracting a multiple of the first generator, the
second generator in (6.5) has first-order term

\[
(1-4c)\varepsilon\lambda_{L_1}\mu_{1M}.
\tag{6.8}
\]

It is independent of $\lambda_{L_1}^2$ when $M$ is transverse
to $L_1$, because the coefficient conic is immersed.
Therefore division by $\delta$ yields a base-point-free
Plücker system of bidegree $(5,1)$ on
$\mathbb P^1\times\mathbb P^1$. Off the diagonal the two
generators are independent and coprime by (6.6).

Hence (6.5) extends to a morphism from the complete parameter
surface, and every diagonal value has the common-factor form

\[
\langle\lambda_L^2,\lambda_L\mu_{LM}\rangle.
\tag{6.9}
\]

These are all boundary values. The orbit is therefore closed
inside the coprime-pencil open.

This explicit extension rules out hidden limits in which one
of the allowed null or non-null orbits acquires a new coprime
quadratic pencil. In particular, different values of $m$ do
not need to be joined through an unexamined complete curve.

### 6.3 No complete curve in either orbit

The complement of the diagonal in
$\mathbb P^1\times\mathbb P^1$ contains no complete curve.
Indeed, on the normalization of such a curve let its two
projections have degrees $d_1,d_2$. The equation of the
diagonal pulls back to a nowhere-zero section of a line bundle
of degree $d_1+d_2$. This forces $d_1=d_2=0$, so both
projections are constant.

Each of the two proper compactification maps above has
common-factor image on the whole diagonal. If an orbit
contained a complete curve, its inverse image under the
corresponding compactification would be a complete closed
subset disjoint from the diagonal and surjecting onto that
curve. Some component would be a complete positive-dimensional
subset of the parameter surface. It would contain a complete
curve avoiding the diagonal, contradicting the preceding
paragraph.

Thus neither orbit contains a complete curve. This argument
also avoids any need to assume that the ordered-pair
parametrization is injective.

## 7. Consequence for coefficient planes with a fixed four-dimensional target

Let $\mathcal S$ be a two-dimensional subspace of the full actual
positive body ideal at critical degree. Suppose:

1. it is supported entirely in second-label-two channels, with
   all symplectic multiplicities retained;
2. its joint quadratic target $T=S_2\mathcal S$ has dimension four;
3. every nonzero $\gamma\in\mathcal S$ has
   $\dim S_2\gamma=4$;
4. its quadratic annihilator
   $W_\gamma=\operatorname{Ann}(\gamma)_2$ consists of two
   coprime quadrics.

Then no such plane exists.

To prove this, for each $\gamma$ project to any nonzero body
multiplicity component, using a linear functional on the
symplectic factor if necessary. The same $W_\gamma$ annihilates
that nonzero projected vector. Its depth satisfies $s\ge1$,
because the depth-zero critical component is the bottom
generator and has no positive-ideal contribution.
The full factor criterion (1.3) and Theorem 1.1 put
$W_\gamma$ in one of the two allowed orbits for that $s$.

For fixed $q$ only finitely many depths occur. Each allowed
orbit is closed within the coprime-pencil open by Section 6.
Consequently the map

\[
f:\mathbb P(\mathcal S)\longrightarrow\operatorname{Gr}(2,S_2),
\qquad [\gamma]\longmapsto W_\gamma,
\tag{7.1}
\]

has image in a finite union of such closed orbits. The map is
algebraic because the quadratic action has constant rank four.
The parameter line is irreducible, so its image lies in one
orbit. Since that orbit has no complete curve, $f$ is constant.

On the other hand, the actual fixed-target multiplication maps
form an everywhere surjection

\[
S_2\otimes\mathcal O_{\mathbb P^1}
\longrightarrow T\otimes\mathcal O_{\mathbb P^1}(1).
\tag{7.2}
\]

Its kernel has rank two and degree $-4$. If (7.1) were constant,
this kernel would be the fixed two-space
$W_\gamma\otimes\mathcal O$, of degree zero. This contradiction
proves the assertion.

The argument uses the joint target $T$, not only the individual
quadratic ranks. Arbitrary mixtures of depths and representation
coefficients are retained by the finite-union argument. It does
not assert that a full $\eta$ operator preserves this body
decomposition.

For application to raw rank-two sources, the reductions to
these four hypotheses, or the treatment of a rank-three
member and common-factor annihilator, belong to the companion
[response-eight geometry](response-eight-geometry.md) and
[null-annihilator window](quadratic-shadow-four.md).
The present note supplies their complete-intersection
four-point step. No full second-compound, first-wall, or
generic RC conclusion follows by itself.

