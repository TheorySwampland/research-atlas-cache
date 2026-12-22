# The complete second-label-two middle four-quadric obstruction

Date: 2026-10-29. Status: the classification below is proved from the
complete actual body presentation. It includes genuine base-point-free
low-depth obstructions and does not assert that an arbitrary four-space
is the response space of an actual auxiliary bivector.

## 1. Scope and exact middle pairing

Keep the actual body decomposition and write $M=M_{a,2}$,
$s=r-a-2\ge1$, and $n=s+1\ge2$. Its critical and middle relative
degrees are $n-1$ and $n$, and its sole socle degree is $2n$.
The suppressed symplectic representation and one-dimensional
determinant twists are restored by tensoring throughout.

The complete presentation is

\[
S(-n)\otimes\operatorname{Sym}^{2n+2}H
\longrightarrow S\otimes\operatorname{Sym}^{2}H
\longrightarrow M\longrightarrow0.
\tag{1.1}
\]

This is the actual Cartan presentation, including its entire first
relation, from the frozen
[body decomposition](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md)
and
[body resolution](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-tor.md).

Let $W\subset S_2$ have dimension four and put

\[
R=S/(W),\qquad K=W^\perp\subset S_2^*.
\tag{1.2}
\]

For $F\in S_n^*$ let $\mu_n(F)\in\operatorname{Sym}^{2n}H^*$
be its Cartan projection. Equivalently, identify
$S_1^*\simeq\operatorname{Sym}^2H^*$ and multiply the $n$ binary
quadratics. This specifies the normalization up to one fixed nonzero
scalar.

**Proposition 1.1.** The exact middle annihilator is

\[
\boxed{
\operatorname{Ann}_{M_n}(W)
\simeq
\ker\!\left[
R_n^*\otimes\operatorname{Sym}^2H^*
\xrightarrow{\ F\otimes g\mapsto\mu_n(F)g\ }
\operatorname{Sym}^{2n+2}H^*
\right].}
\tag{1.3}
\]

**Proof.** Quotient (1.1) by $W$ and take degree $n$. Its complete
first relation has coefficient degree zero:

\[
\operatorname{Sym}^{2n+2}H
\longrightarrow R_n\otimes\operatorname{Sym}^2H
\longrightarrow(M/WM)_n\longrightarrow0.
\]

Dualizing gives the kernel in (1.3). The actual complementary-degree
body pairing identifies the dual cokernel with the annihilator at
degree $2n-n=n$. Evaluating the highest relation and its full orbit
identifies the dual map with Cartan multiplication. There is no
generic-matrix or reduced-scheme substitution. $\square$

## 2. An elementary classification of every quadratic four-space

Put $E=S_1^*$. The dual $R_d^*$ consists of the degree-$d$ forms
whose derivatives of order $d-2$ lie in the two-plane
$K\subset\operatorname{Sym}^2E$.

Call $K$ binary when $K\subset\operatorname{Sym}^2P$ for a
two-plane $P\subset E$. The following statement includes every
four-space $W$; in particular it includes embedded low-degree
torsion in $S/(W)$.

**Proposition 2.1.** Exactly one of the following cases holds.

1. $K$ is not binary and contains no square. Then $R_d=0$ for
   all $d\ge3$. Equivalently $W$ has no projective base point.
2. $K$ is not binary and contains a square $\ell^2$. This square
   is unique projectively, and $R_d^*=\mathbb C\ell^d$ for
   every $d\ge3$.
3. $K$ is binary. There is a length-two scheme
   $\Gamma\subset\mathbb P(E)$ on the line $\mathbb P(P)$ such
   that $W=I_{\Gamma,2}$, and
   $R_d=H^0(\Gamma,\mathcal O_\Gamma(d))$ for every $d\ge2$.
   The scheme is either two distinct points or one double point.

In particular, **a base-point-free four-space of quadrics contains
every cubic in its generated ideal**, not merely every quartic.

**Proof.** For $F\in R_3^*$ the gradient span has dimension at
most two, so $F$ depends on at most two linear coordinates. If
its gradient span has dimension two, it is a concise binary
cubic and $K$ is exactly its gradient span; hence $K$ is binary.
If $K$ is not binary, every nonzero such $F$ is a cube.
A linear space consisting entirely of cubes has dimension at
most one: the sum of cubes of two independent linear forms is
not a cube. Thus $R_3^*$ is zero or one line $\mathbb C\ell^3$.
The second possibility is equivalent to $\ell^2\in K$.
Two independent squares in $K$ would make it binary, proving
uniqueness. Repeated differentiation gives the same descriptions
in all degrees $d\ge3$.

If $K\subset\operatorname{Sym}^2P$, choose a complementary
coordinate $t\in E^*$ vanishing on $P$. Then

\[
W=tS_1+\mathbb C Q,
\tag{2.1}
\]

where $Q$ is the nonzero binary quadratic annihilating the
codimension-one subspace $K\subset\operatorname{Sym}^2P$.
The quotient in every degree at least two is exactly that of
the binary algebra $\operatorname{Sym}(P^*)/(Q)$. It is the
section space of the degree-two divisor $Q=0$ on
$\mathbb P(P)$. In degree one the extra $t$ class remains;
it has not been discarded from the algebra.

A projective point $[\ell]$ is a common zero of $W$ exactly
when $\ell^2\in K$. Every binary pencil of quadrics contains a
square, since its projective line intersects the conic of
binary squares over $\mathbb C$. This proves the final
base-point-free assertion as well. $\square$

## 3. Every depth at least two: exactly double-point ideals

Assume $s\ge2$, so $n\ge3$.

**Theorem 3.1.** A four-space $W\subset S_2$ has a nonzero
annihilator in $(M_{a,2})_n$ if and only if

\[
\boxed{W=I_{\Gamma,2},\qquad
\Gamma\text{ is a length-two scheme supported at one point}.}
\tag{3.1}
\]

Write its dual quadratic pencil as

\[
K=\langle\ell_0^2,\ell_0\ell_1\rangle,
\qquad \ell_0,\ell_1\text{ independent},
\tag{3.2}
\]

and let $p_0,p_1\in\operatorname{Sym}^2H^*$ be the corresponding
binary quadratics. Then

\[
\operatorname{Ann}_{M_n}(W)
\simeq
\left\{(g_0,g_1)\in(\operatorname{Sym}^2H^*)^2:
p_0g_0+p_1g_1=0\right\}.
\tag{3.3}
\]

If $e=\deg\gcd(p_0,p_1)\in\{0,1\}$, its dimension is exactly
$e+1$. Formula (3.3) retains the nonreduced direction of
$\Gamma$.

**Proof.** In the first case of Proposition 2.1 the domain in
(1.3) is zero. In its second case (1.3) is multiplication by
the nonzero binary form $p^n$, which is injective.

For two distinct points, $R_n^*=\langle\ell_0^n,\ell_1^n\rangle$.
The map is

\[
(g_0,g_1)\longmapsto p_0^n g_0+p_1^n g_1.
\tag{3.4}
\]

The distinct quadratics have common divisor of degree zero or
one. The minimal degree of a coefficient in a nonzero syzygy
of their $n$th powers is respectively $2n$ or $n$. Both
exceed two for $n\ge3$, so (3.4) is injective.

For a double point,
$R_n^*=\langle\ell_0^n,\ell_0^{n-1}\ell_1\rangle$.
The map in (1.3) is

\[
(g_0,g_1)\longmapsto
p_0^{n-1}(p_0g_0+p_1g_1).
\]

Cancel the nonzero factor $p_0^{n-1}$. Writing $d=\gcd(p_0,p_1)$,
every remaining syzygy has the form

\[
(g_0,g_1)=
\left(\frac{p_1}{d}v,-\frac{p_0}{d}v\right),
\qquad v\in\operatorname{Sym}^{e}H^*.
\tag{3.5}
\]

This proves both nonvanishing and the dimension formula.
$\square$

The dimensions in (3.3) are multiplicity dimensions. All full
symplectic multiplicities remain. In particular, deleting
double points would delete genuine actual body annihilators.

## 4. Depth one: the complete harmonic-pencil criterion

Now $s=1$ and $n=2$. Write

\[
\mu_2:S_2^*\longrightarrow\operatorname{Sym}^4H^*,
\qquad\ker\mu_2=\mathbb C\kappa,
\tag{4.1}
\]

where $\kappa$ is the fixed invariant quadratic functional.

**Theorem 4.1.** For $K=W^\perp$ of dimension two:

- If $\kappa\in K$, then
  $\operatorname{Ann}_{M_2}(W)\simeq
  \mathbb C\kappa\otimes\operatorname{Sym}^2H^*$ has
  dimension three. Equivalently $W\subset\mathcal H_2$.
- If $\kappa\notin K$, choose a basis $Q_0,Q_1$ and put
  $f_i=\mu_2(Q_i)$. The quartics $f_0,f_1$ are independent.
  With $d=\deg\gcd(f_0,f_1)\le3$,

  \[
  \boxed{\dim\operatorname{Ann}_{M_2}(W)=\max(0,d-1).}
  \tag{4.2}
  \]

  If $d\ge2$, its actual tensors are precisely

  \[
  Q_0\otimes\frac{f_1}{g}v
  -Q_1\otimes\frac{f_0}{g}v,
  \qquad g=\gcd(f_0,f_1),\quad
  v\in\operatorname{Sym}^{d-2}H^*.
  \tag{4.3}
  \]

**Proof.** Apply (1.3) at degree two. If $\kappa\in K$, its
three-dimensional tensor factor lies in the kernel and the
other basis element acts by multiplication by a nonzero
quartic, which is injective. Otherwise both quartics are
independent. The elementary syzygy calculation in the binary
polynomial ring gives (4.2)--(4.3). $\square$

For example, in the reduced two-point case the annihilator at
this depth is nonzero precisely when the two represented
binary quadratics share one linear factor; its dimension is
one. The double-point formula (3.3) also remains valid at
$n=2$. The theorem additionally covers nonsaturated one-point
ideals and base-point-free four-spaces.

## 5. A genuine base-point-free obstruction

Take coordinates $E=X^2$, $F=XY$, $G=Y^2$ for
$S_1^*\simeq\operatorname{Sym}^2H^*$, so
$\kappa=EG-F^2$. Set

\[
K=\langle E^2+\kappa,\ EF+2\kappa\rangle,
\qquad W=K^\perp.
\tag{5.1}
\]

This pencil contains no nonzero square of a ternary linear
form. Indeed a member with coefficients $a,b$ has symmetric
matrix

\[
\begin{pmatrix}
a&b/2&(a+2b)/2\\
b/2&-a-2b&0\\
(a+2b)/2&0&0
\end{pmatrix}.
\]

Rank one would first force $a+2b=0$ from the principal
minor on the first and third coordinates, and then force
$b=0$ from the first two coordinates. Thus $W$ is
base-point-free. It is not contained in $\mathcal H_2$.
Nevertheless its harmonic quartics are $X^4$ and $X^3Y$;
Theorem 4.1 gives a two-dimensional middle annihilator.

Consequently neither base-point-freeness of the four-space
nor the inherited trace exclusion alone proves its middle
annihilator is zero. This is an obstruction to that proposed
body-only shortcut, not an actual-net kernel or an RC
counterexample.

## 6. Retaining the special middle source L beta

The actual residual equation gives $\phi=L\beta$, with $L$
a singular body form, rather than an arbitrary middle vector.
There is a small exact normal form at $s=1$ that preserves
this additional condition.

Choose $L=x$ and the full relation orbit

\[
(x+2ty+t^2z)^2(u+tv)^2.
\tag{6.1}
\]

By the proved
[complete null-annihilator window](../../20261028-pfaffian-four-shadow/work/quadratic-shadow-four.md),
the middle annihilator of $x$ is the four-dimensional space
spanned by

\[
xyu^2,\quad xzu^2,\quad
4y^2u^2+2xyuv,\quad
4yzu^2+2xzuv.
\tag{6.2}
\]

Use dual variables

\[
E=x^*,\qquad F=y^*/2,\qquad G=z^*,
\]

so their Cartan images are $X^2,XY,Y^2$. Symmetric products
are paired as symmetric multilinear tensors; for example
$EF(xy)=1/4$ and $XY(uv)=1/2$.

Write a middle dual tensor as

\[
\Psi=T_0\otimes X^2+T_1\otimes XY+T_2\otimes Y^2,
\qquad T_i\in S_2^*.
\tag{6.3}
\]

It represents an actual middle vector exactly when

\[
\mu_2(T_0)X^2+\mu_2(T_1)XY+\mu_2(T_2)Y^2=0.
\tag{6.4}
\]

Under the actual middle pairing, $\phi\in xM_1$ if and
only if its tensor also annihilates (6.2). The complete
solution of these eleven linear conditions is

\[
\boxed{
\begin{pmatrix}
0&0&3d\\
0&-4d&e-j\\
0&-2e&m\\
d&j&-f-k-m\\
e&k&-l\\
f&l&0
\end{pmatrix},}
\tag{6.5}
\]

with columns $T_0,T_1,T_2$ and rows
$E^2,EF,EG,F^2,FG,G^2$. The seven parameters
$d,e,f,j,k,l,m$ are arbitrary.

For completeness, (6.2) gives
$(T_0)_{EF}=(T_0)_{EG}=0$,
$4(T_0)_{F^2}+(T_1)_{EF}=0$, and
$2(T_0)_{FG}+(T_1)_{EG}=0$.
The seven coefficients of (6.4) then determine exactly
the remaining entries in (6.5). Thus the normal form uses
the whole actual Cartan relation and the whole null window.

**Corollary 6.1.** If $\phi\in xM_1$ and
$\dim S_2\phi\le2$, then $x^2\phi=0$.

**Proof.** The rank of (6.5) is the rank of quadratic
multiplication by $\phi$: it is its tensor under the
perfect top/bottom pairing. The minor on rows
$E^2,EF,F^2$ has nonzero scalar multiple $d^3$.
Rank at most two therefore forces $d=0$. The $E^2$ row
then vanishes, which is exactly $x^2\phi=0$. $\square$

The condition $\phi=L\beta$ still does not remove every
base-point-free obstruction. Take

\[
K=\langle FG,F^2-2EG\rangle,
\qquad
\Psi=FG\otimes X^2+(F^2-2EG)\otimes XY.
\tag{6.6}
\]

Its Cartan image is
$XY^3X^2-X^2Y^2XY=0$. It is exactly (6.5) with
$e=j=1$ and all other parameters zero. Hence it represents
a nonzero $\phi\in xM_1$ killed by $W=K^\perp$.
The pencil $K$ contains no ternary square: its $E^2$
coefficient is zero, so a square would have no $E$ term;
its $EG$ coefficient then forces the coefficient of
$F^2-2EG$ to vanish, and the remaining $FG$ is not a
square. Also $\kappa\notin K$. This verifies the claimed
base-point-free and nontrace exception with the special
middle-image condition retained.

## 7. Consequences for one actual response space

Let $W_B\subset S_2$ be the four-dimensional scalar response
space of $\Lambda^2\Omega(x)B$, for one fixed actual net.
Keep the inherited open on which
$\sum_i\Lambda^2\Omega_i$ is invertible, so

\[
B\ne0\quad\Longrightarrow\quad
W_B\not\subset\mathcal H_2.
\tag{7.1}
\]

The complete five-space middle theorem and its actual trace
interpretation are in
[response-eight-geometry.md](../../20261028-pfaffian-four-shadow/work/response-eight-geometry.md).
The present classification has the following precise uses:

- In every depth $s\ge2$, a nonzero middle component killed
  by $W_B$ forces $W_B$ to be the full quadratic ideal of
  one double point. Reduced two-point schemes, a lone point
  with the residual quadratic torsion, and base-point-free
  four-spaces all give zero.
- In depth $s=1$, (7.1) removes exactly the invariant-kernel
  branch of Theorem 4.1. The remaining harmonic quartics
  must have a common divisor of degree two or three.
- If a nonzero such depth-one component is also $L\beta$
  for a singular $L$, then

  \[
  \boxed{L^2\in W_B.}
  \tag{7.2}
  \]

To justify the last statement, a quadratic-rank-one middle
coefficient has annihilator $\mathcal H_2$ by Theorem 4.1
or the inherited hyperplane classification, and would
contradict (7.1). Thus its quadratic rank is exactly two.
Its annihilator and $W_B$ both have dimension four and
coincide. Corollary 6.1 gives (7.2). Applying a functional
to each full symplectic multiplicity factor gives the same
conclusion for mixtures whenever a nonzero depth-one
projection occurs.

These are necessary conditions on the **same actual** $W_B$.
The examples in Sections 5--6 do not construct such a
response space from a generic net, and no dimension count
replacing that realization problem is asserted.

The classification is also available when future coefficient
span arguments produce middle four-quadric obstructions
outside the previous four-shadow branch. It changes no
incoming image, eta boundary, primitive correction,
spectator reduction, or corrected differential term.
It proves neither a complete second-compound injection
nor the first-wall kernel equality or RC.
