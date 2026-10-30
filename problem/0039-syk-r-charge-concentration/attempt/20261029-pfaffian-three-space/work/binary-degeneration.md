# A uniform two-step binary degeneration for a fixed G_x

Date: 2026-10-29. Status: the fixed-three-space injection below is
proved for every \(h\ge2\). It was found independently before the
simultaneous equivariant witness in
[depth-one-representation.md](depth-one-representation.md).
This note alone does not exchange a fixed \(L\) quantifier with
all \(L\). The equivariant proof supplies that stronger assertion.

## 1. The full actual three-space equation

Put \(q=2h+1\), and write the complete source as

\[
A\otimes\alpha+B\otimes\beta+C\otimes\delta,
\quad
\alpha=xe^2,\quad\beta=2ye^2+3xef,\quad
\delta=\tfrac13ze^2+2yef+xf^2.
\tag{1.1}
\]

The coefficients \(A,B,C\in\Lambda^2U\) are arbitrary and
independent. For actual skew maps \(X,Y,Z:U\to U^*\), let
\(\mathcal P(X,Y)\) be the literal mixed compound
\(Xu\wedge Yv+Yu\wedge Xv\). The complete raw equation is

\[
\begin{aligned}
(\Lambda^2Y)A-4\mathcal P(X,Y)B+8(\Lambda^2X)C&=0,\\
\mathcal P(Y,Z)A-(4\mathcal P(X,Z)+\tfrac32\Lambda^2Y)B
+\tfrac43\mathcal P(X,Y)C&=0,\\
(\Lambda^2Z)A-\tfrac53\mathcal P(X,Z)C&=0,\\
\mathcal P(Y,Z)B-(2\mathcal P(X,Z)+\tfrac13\Lambda^2Y)C&=0,\\
(\Lambda^2Z)B-\tfrac13\mathcal P(Y,Z)C&=0.
\end{aligned}
\tag{1.2}
\]

These are the five rows of the exact body multiplication table;
no relation between \(A\) and \(C\) has been imposed.

## 2. One actual pencil and one explicit transverse matrix

Choose

\[
U=F\oplus G,
\quad F=\langle f_0,\ldots,f_h\rangle,
\quad G=\langle g_0,\ldots,g_{h-1}\rangle.
\]

Define skew maps by

\[
\begin{array}{ll}
Xf_i=g_{i-1}^*,&Xg_j=-f_{j+1}^*,\\
Zf_i=g_i^*,&Zg_j=-f_j^*,
\end{array}
\tag{2.1}
\]

with out-of-range vectors zero. Their binary pencil is the usual
constant-corank-one pencil. Its endpoint radicals are
\(\mathbb Cf_0\) and \(\mathbb Cf_h\).

Let \(Y_0\) have precisely the following nonzero columns:

\[
Y_0f_h=f_0^*,\quad Y_0f_0=-f_h^*,\qquad
Y_0g_0=g_{h-1}^*,\quad Y_0g_{h-1}=-g_0^*.
\tag{2.2}
\]

For \(h\ge2\), the two pairs in (2.2) are distinct, and
\(Y_0\) is an actual skew map. Substitute \(Y=tY_0\)
in the same actual net \(xX+yY+zZ\).

**Theorem 2.1.** For every \(h\ge2\), the map in (1.2) is
injective over \(\mathbb C(t)\). Consequently it is injective
for generic complex \(t\), and the fixed-\(G_x\) actual
compound is injective on a nonempty open of ternary nets.

The proof uses the first two coefficients of a hypothetical formal
kernel, retaining their correction terms.

## 3. The full zeroth-order kernel

If a rational kernel exists, clear denominators and divide by the
smallest common power of \(t\). There is then a formal kernel
\((A(t),B(t),C(t))\) with at least one of
\(A_0,B_0,C_0\) nonzero.

At \(t=0\), the five equations give

\[
(\Lambda^2X)C_0=0,\quad
\mathcal P(X,Z)B_0=0,\quad
(\Lambda^2Z)A_0=\tfrac53\mathcal P(X,Z)C_0,\quad
\mathcal P(X,Z)C_0=0,\quad
(\Lambda^2Z)B_0=0.
\tag{3.1}
\]

For a corank-one linear map with radical \(r\), its second
compound kernel is exactly \(r\wedge U\). Thus
\(C_0=f_0\wedge v\). The mixed equation says
\(Zf_0\wedge Xv=0\); hence \(Xv\) is a multiple of
\(g_0^*=Xf_1\). Similarly the mixed equation for
\(B_0=f_h\wedge w\) forces \(Zw\) to be a multiple
of \(g_{h-1}^*=Zf_{h-1}\). Consequently

\[
\boxed{
C_0=\gamma f_0\wedge f_1,\qquad
B_0=\beta f_h\wedge f_{h-1},\qquad
A_0=f_h\wedge w.}
\tag{3.2}
\]

This is the entire zeroth-order kernel, of dimension \(q+1\).
No unproved polarized-kernel classification is needed for (3.2).

## 4. First-order equations and the surviving two-space

Abbreviate

\[
u=f_h,\quad u'=f_{h-1},\quad
a=f_0^*,\quad p=g_{h-1}^*,\quad p'=g_{h-2}^*.
\tag{4.1}
\]

The first equation at order one is
\(8(\Lambda^2X)C_1=4\mathcal P(X,Y_0)B_0\).
Contract it with \(f_0\). The left side is zero, while
\(\mathcal P(X,Y_0)(u\wedge u')=a\wedge p'\).
Therefore \(\beta p'=0\), and \(B_0=0\).

The last equation at order one is
\((\Lambda^2Z)B_1=\mathcal P(Y_0,Z)C_0/3\).
Contract it with \(u\). Its left side is zero, while

\[
\mathcal P(Y_0,Z)(f_0\wedge f_1)
=-f_h^*\wedge g_1^*.
\tag{4.2}
\]

Since \(g_1^*\ne0\) for \(h\ge2\), this forces
\(C_0=0\).

The remaining first-order equations now give

\[
C_1\in\mathbb C(f_0\wedge f_1),\quad
B_1=u\wedge v,\qquad
a\wedge Zw=4p\wedge Zv.
\tag{4.3}
\]

The last equality is the second equation, with its full
first-order repair \(B_1\) retained. Since \(a,p\) are
independent, equality of these two wedges puts both \(Zw,Zv\)
in their span. More exactly there are scalars \(s,\tau,\kappa\)
with

\[
Zw=sp+\tau a,\qquad
Zv=-\tfrac{s}{4}a+\kappa p.
\tag{4.4}
\]

Using \(Zu'=p\), \(Zg_0=-a\), and ignoring the multiples
of \(u\) which disappear in the wedges, this is

\[
\boxed{
A_0=su\wedge u'-\tau u\wedge g_0,
\qquad B_1=\tfrac{s}{4}u\wedge g_0+\kappa u\wedge u'.}
\tag{4.5}
\]

## 5. The second-order obstruction kills that entire space

The first equation at order two is exactly

\[
(\Lambda^2Y_0)A_0-4\mathcal P(X,Y_0)B_1
+8(\Lambda^2X)C_2=0.
\tag{5.1}
\]

From the explicit columns,

\[
\begin{aligned}
(\Lambda^2Y_0)A_0&=-\tau a\wedge p,\\
\mathcal P(X,Y_0)(u\wedge g_0)&=-a\wedge f_1^*,\\
\mathcal P(X,Y_0)(u\wedge u')&=a\wedge p'.
\end{aligned}
\tag{5.2}
\]

In the middle equality the other term is \(p\wedge p=0\);
it was not discarded by assuming a complementary block zero.
Contract (5.1) with \(f_0\). The \(C_2\) term vanishes
because \(f_0\) is the radical of \(X\). The remaining
necessary equation is

\[
\boxed{s f_1^*-\tau p-4\kappa p'=0.}
\tag{5.3}
\]

These three covectors are independent: \(f_1^*\in F^*\),
while \(p,p'\) are distinct basis covectors of \(G^*\).
Thus \(s=\tau=\kappa=0\), so \(A_0=0\). Together with
\(B_0=C_0=0\), this contradicts the chosen least valuation.
Theorem 2.1 follows.

The argument was uniform in \(h\); no finite-parameter matrix
rank computation or omitted correction was used.

## 6. What this degeneration does and does not establish

Injectivity over \(\mathbb C(t)\) means a maximal minor of
the finite actual matrix is a nonzero polynomial in \(t\).
It therefore supplies an actual complex witness and a nonempty
open in the full ternary-net parameter space for this fixed
\(G_x\). Applying a body change gives the corresponding
fixed-\(G_L\) assertion.

Without a further argument, intersecting those opens over all
\(L\in\mathbb P^1\) is not justified. The equivariant witness
in the companion note proves simultaneous injection instead by
one invariant net and proper projection of the projective family
of possible kernel lines.

The special net used here need not have constant corank at every
ternary coefficient point. That property is unnecessary for the
fixed-space rank witness; its nonempty rank-open subsequently
intersects any inherited nonempty net-open by irreducibility.
No failure of a special family is asserted, and no complete eta
second-compound or RC theorem follows from this fixed-space result.
