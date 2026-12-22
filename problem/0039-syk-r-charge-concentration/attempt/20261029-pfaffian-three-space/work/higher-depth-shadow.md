# Higher-depth second-label-two spaces cannot have three coefficients and five shadows

Date: 2026-10-29. Status: the invariant-quadratic isomorphism,
Borel-fixed-plane calculation, exact inverse image, and full
three-coefficient classification below are proved and independently
reviewed by the primary researcher and the representation branch.
The complete
five-shadow **plane** locus at higher depth is not classified here.

## 1. Full modules and retained inputs

Let \(S=\mathbb C[x,y,z]=\operatorname{Sym}(\operatorname{Sym}^2H)\),
with the actual conventions

\[
Dx=2y,\quad Dy=z,\quad De=f,
\qquad Ey=x,\quad Ez=2y,\quad Ef=e.
\tag{1.1}
\]

For the second-label-two multiplicity module of depth \(s\ge1\),
write \(M^{(s)}\), suppressing only the fixed determinant twist.
Its critical space is the complete free space

\[
M^{(s)}_s=S_s\otimes\operatorname{Sym}^2H.
\tag{1.2}
\]

The first relation is the entire Cartan orbit

\[
(x+2ty+t^2z)^{s+1}(e+tf)^2
=\sum_{j=0}^{2s+4}t^jR_j.
\tag{1.3}
\]

The relation map has its first syzygies in degree \(s+4\).
In the quadratic target \(M^{(s)}_{s+2}\), its image is therefore
the injective copy of

\[
S_1\otimes V_{2s+4}
\cong V_{2s+6}\oplus V_{2s+4}\oplus V_{2s+2}.
\tag{1.4}
\]

Here \(V_d=\operatorname{Sym}^dH\), and \(E\) is its raising
operator. All statements concern the full three-generator module.

We use four already proved body inputs:

- The [individual quadratic-rank theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-rank-two-exclusion.md)
  says that every nonzero positive-ideal coefficient has at least three
  independent quadratic outputs. In particular this applies to every
  nonzero vector in the direct sum of the critical \(b=2\), \(s\ge1\)
  modules with all multiplicities retained. The sole quadratic-rank-one
  channel is the bare type, and quadratic rank two never occurs.
- The [full null-annihilator window](../../20261028-pfaffian-four-shadow/work/quadratic-shadow-four.md)
  identifies \(\operatorname{Ann}_x(M^{(s)})_{s+t}\) with
  \(\mathbb C[y,z]_t^{s+1}\), compatibly with multiplication,
  for \(0\le t\le2\). Its generators are \(v_j=R_j/x\),
  \(0\le j\le s\).
- The [full plane theorem](../../20261029-pfaffian-middle-four/work/four-shadow-pencils.md)
  gives quadratic shadow at least five for every two-plane in the
  direct sum of these critical modules, with arbitrary full symplectic
  multiplicities. In one module it also supplies the exact canonical
  plane and its target described below.
- The [depth-one classification](../../20261029-pfaffian-five-shadow/work/five-shadow-planes.md)
  says that every coefficient subspace of dimension at least two and
  quadratic shadow at most five in \(M^{(1)}_1\) is contained in
  a unique \(G_L\), with \(\dim G_L=3\).

Set

\[
\alpha_s=x^se^2,\qquad
\beta_s=2s x^{s-1}y e^2+3x^sef,\qquad
\Pi_s=\langle\alpha_s,\beta_s\rangle.
\tag{1.5}
\]

The complete canonical target is

\[
T_s=S_2\Pi_s
=\langle y^2\alpha_s,yz\alpha_s,z^2\alpha_s,
yz\beta_s,z^2\beta_s\rangle,
\qquad\dim T_s=5.
\tag{1.6}
\]

Its weight multiplicities are one, one, two, one at weights
\(2s+2,2s,2s-2,2s-4\), respectively. The relations include

\[
x\alpha_s=0,\qquad
x\beta_s=-(s+3)y\alpha_s,\qquad
y^2\beta_s=-\frac32yz\alpha_s.
\tag{1.7}
\]

## 2. The invariant quadratic is an isomorphism in every depth

Put \(\Delta=xz-y^2\). It is invariant under the actual
\(\operatorname{SL}_2\).

**Proposition 2.1.** For every \(s\ge1\), the full map

\[
\boxed{\Delta:M^{(s)}_s\xrightarrow{\sim}M^{(s)}_{s+2}}
\tag{2.1}
\]

is an isomorphism.

**Proof.** A nonzero kernel would be an \(\operatorname{SL}_2\)
submodule and would contain a highest-weight vector \(\gamma\).
All source highest weights are at most \(2s+2\). Multiplication
by \(\Delta\) is injective in the free polynomial presentation,
so \(\Delta\gamma\) would be a nonzero highest vector in the
relation image (1.4), of the same weight as \(\gamma\).
The only possible weight is \(2s+2\), whose highest source
line is \(\mathbb C\alpha_s\).

But (1.7) and the full null window give

\[
\Delta\alpha_s=-y^2\alpha_s\ne0
\quad\text{in }M^{(s)}_{s+2}.
\tag{2.2}
\]

Thus the kernel is zero. Finally the two dimensions are equal:

\[
\dim M^{(s)}_s=3\binom{s+2}{2},\qquad
\dim M^{(s)}_{s+2}
=3\binom{s+4}{2}-3(2s+5)
=3\binom{s+2}{2}.
\tag{2.3}
\]

This proves the isomorphism. \(\square\)

This is a body multiplication theorem. It does not replace a
compound of an actual odd alternating matrix by a scalar invariant.

## 3. A uniform weight restriction on singular-square kernels

**Lemma 3.1.** Every weight in
\(\ker(x^2:M^{(s)}_s\to M^{(s)}_{s+2})\) is nonnegative.
Every weight in the corresponding \(z^2\) kernel is nonpositive.
In particular, a nonzero positive-weight critical vector is never
killed by \(z^2\).

**Proof.** The complete
[second-power parametrization](../../20261029-pfaffian-five-shadow/work/null-power-lifts.md),
with \(n=s+1\), gives the following basis of the \(x^2\) kernel:

\[
\begin{gathered}
R_j/x\quad(0\le j\le s),\\
yR_j/x^2,\quad zR_j/x^2\quad(0\le j\le s-1),\\
\bigl(yR_s-\tfrac{s+1}{2}xR_{s+1}\bigr)/x^2.
\end{gathered}
\tag{3.1}
\]

The divisions are polynomial divisions in that theorem, before
passing to the quotient. Their respective weights are

\[
2s+2-2j,\qquad 2s-2j,\qquad 2s-2-2j,\qquad0.
\tag{3.2}
\]

All are nonnegative in the indicated ranges. Interchanging the
two basis vectors of \(H\) interchanges \(x,z\) and reverses
the weights. This proves the other assertion. \(\square\)

## 4. All Borel-fixed individual lines of quadratic rank at most five

The Borel is generated by the diagonal torus and \(E\). In
addition to \(\alpha_s\), define

\[
\theta_s=x^{s-1}(ye^2-xef)
\tag{4.1}
\]

and, for \(s\ge2\),

\[
\zeta_s=x^{s-1}(ze^2-2yef+xf^2)
+2(s+1)(s+3)\Delta x^{s-2}e^2.
\tag{4.2}
\]

Their weights are \(2s+2,2s,2s-2\), respectively.

**Lemma 4.1.** For \(s\ge2\), the only Borel-fixed critical
lines with individual quadratic rank at most five are

\[
\boxed{\mathbb C\alpha_s,\quad
\mathbb C\theta_s,\quad\mathbb C\zeta_s.}
\tag{4.3}
\]

The first has rank three and annihilator \(xS_1\). The other
two have rank five and annihilator exactly \(\mathbb Cx^2\).

**Proof.** For a highest-weight coefficient \(\gamma\), its
quadratic annihilator is a Borel-stable subspace of
\(S_2=V_4\oplus V_0\). If nonzero, it contains a Borel-fixed
line. The only such lines are \(\mathbb Cx^2\) and
\(\mathbb C\Delta\). Proposition 2.1 excludes the latter,
so \(x^2\gamma=0\).

The highest vectors in the degree-\(s+2\) relation image (1.4)
are, with the actual normalization of (1.3),

\[
\begin{aligned}
xR_0&=x^2\alpha_s,\\
(s+2)yR_0-\tfrac12xR_1&=x^2\theta_s,\\
(s+2)(2s+3)zR_0-(2s+3)yR_1+xR_2&=x^2\zeta_s.
\end{aligned}
\tag{4.4}
\]

These follow directly from

\[
\begin{aligned}
R_0&=x^{s+1}e^2,\\
R_1&=2(s+1)x^sy e^2+2x^{s+1}ef,\\
R_2&=\bigl((s+1)x^sz+2s(s+1)x^{s-1}y^2\bigr)e^2
+4(s+1)x^syef+x^{s+1}f^2.
\end{aligned}
\tag{4.5}
\]

The three irreducibles in (1.4) are distinct, so (4.4) exhausts
all highest relation lines. Polynomial multiplication by \(x^2\)
is injective before quotienting. Consequently these are exactly
the possible highest source lines in its kernel.

The full null window gives rank three and annihilator \(xS_1\)
for \(\alpha_s\). Suppose \(\theta_s\) or \(\zeta_s\)
had a second independent quadratic annihilator. A Borel-stable
annihilator containing \(x^2\) and of dimension at least two
must also contain \(xy\) or \(\Delta\): take a highest line
in its quotient by \(\mathbb Cx^2\). The possible next weights
in \(V_4\oplus V_0\) are precisely two and zero.

The \(\Delta\) option is impossible. If \(xy\gamma=0\)
as well as \(x^2\gamma=0\), then \(x\gamma\) lies in
\(\operatorname{Ann}_x M^{(s)}_{s+1}\), and multiplication
by \(y\) kills it. The free window identifies this multiplication
with the injective map
\(\mathbb C[y,z]_1^{s+1}\to\mathbb C[y,z]_2^{s+1}\).
Thus \(x\gamma=0\).

In the critical null window, the raising operator satisfies

\[
Ev_0=0,\qquad Ev_j=(2s+5-j)v_{j-1}\quad(1\le j\le s).
\tag{4.6}
\]

It is one Jordan chain, so its only highest line is
\(\mathbb C\alpha_s\). Neither \(\theta_s\) nor
\(\zeta_s\) lies there. This contradiction proves their
one-dimensional quadratic annihilator and rank five. \(\square\)

## 5. The unique Borel-fixed five-shadow plane at every higher depth

Let

\[
\mathcal Z_s=\{\Pi\in\operatorname{Gr}(2,M^{(s)}_s):
\dim S_2\Pi\le5\},\qquad s\ge2.
\tag{5.1}
\]

**Proposition 5.1.** The only Borel-fixed point of \(\mathcal Z_s\)
is \(\Pi_s=\langle\alpha_s,\beta_s\rangle\).

**Proof.** A Borel-stable plane has at most a two-step raising
chain. Each highest line in it is one of the three lines (4.3).
We exhaust all these cases.

### 5.1. A plane starting with alpha

Apart from \(\langle\alpha_s,\zeta_s\rangle\), every
possibility starting at \(\alpha_s\) is

\[
\langle\alpha_s,\xi\rangle,
\qquad \xi=p x^{s-1}ye^2+q x^sef\ne0.
\tag{5.2}
\]

The actual identities give

\[
E\xi=(p+q)\alpha_s,\qquad
x\xi=(p-(s+1)q)y\alpha_s.
\tag{5.3}
\]

In this two-dimensional weight space, the condition
\(y^2\xi\in\mathbb C yz\alpha_s\) has kernel exactly
\(\mathbb C\beta_s\). Indeed (1.7) puts \(\beta_s\)
in that kernel. The independent vector \(\theta_s\) does not
belong to it: \(xz\theta_s=(s+2)yz\alpha_s\ne0\), and
any proportionality of \(y^2\theta_s\) with that vector
would contradict \(\operatorname{Ann}_2\theta_s=\mathbb Cx^2\).

Moreover \(yz\xi\) never belongs to
\(\mathbb Cz^2\alpha_s\). If it did, applying \(E\)
and using (5.3) would force
\(y^2\xi\in\mathbb C yz\alpha_s\), hence
\(\xi\in\mathbb C\beta_s\). The independence of
\(yz\beta_s,z^2\alpha_s\) in (1.6) rules this out.
Finally \(z^2\xi\ne0\) by Lemma 3.1, since \(\xi\)
has positive weight \(2s\).

The three images of \(\alpha_s\), the new image \(yz\xi\)
at weight \(2s-2\), and the image \(z^2\xi\) at weight
\(2s-4\) already give five dimensions. Unless
\(\xi\in\mathbb C\beta_s\), its \(y^2\) image gives
a sixth dimension at weight \(2s\). Thus (5.2) contributes
only \(\Pi_s\).

The plane \(\langle\alpha_s,\zeta_s\rangle\) also has
shadow at least six: \(\zeta_s\) has rank five, while the
weight \(2s+2\) image \(y^2\alpha_s\) is outside its
quadratic target. The highest possible nonzero image of
\(\zeta_s\) has weight \(2s\), because \(x^2\zeta_s=0\).

### 5.2. A plane starting with theta or zeta

For \(\theta_s\), a second vector in a raising chain has
weight \(2s-2>0\). Its nonzero \(z^2\) image has weight
\(2s-6\), below every weight in \(S_2\theta_s\), whose
lowest weight is \(2s-4\). This gives a sixth dimension.
The argument also includes \(\langle\theta_s,\zeta_s\rangle\),
where the raising action on the second vector is zero.

For \(\zeta_s\), a second chain vector has weight \(2s-4\).
When \(s\ge3\), this is positive. Its nonzero \(z^2\)
image is again below the lowest quadratic-image weight of
\(\zeta_s\), giving a sixth dimension.

At \(s=2\), the prospective second vector has weight zero.
Its \(z^2\) image would have to vanish. The complete basis
(3.1), after interchanging \(x,z\) and \(e,f\), gives exactly
the following two-dimensional weight-zero kernel:

\[
u_0=3xyf^2+xzef,
\qquad
w_0=8yze^2+(9xz+24y^2)ef+15xyf^2.
\tag{5.4}
\]

Their raising images, in the full free critical presentation, are

\[
\begin{aligned}
Eu_0&=xze^2+8xyef+3x^2f^2,\\
Ew_0&=(17xz+40y^2)e^2+96xyef+15x^2f^2,
\end{aligned}
\tag{5.5}
\]

whereas

\[
\zeta_2=(31xz-30y^2)e^2-2xyef+x^2f^2.
\tag{5.6}
\]

If \(E(au_0+bw_0)=c\zeta_2\), the \(y^2e^2\) and
\(xze^2\) coefficients give \(b=-3c/4\), \(a=175c/4\).
The \(x^2f^2\) coefficient then gives \(120c=c\).
Thus \(c=a=b=0\). No nonzero vector in (5.4) can complete
the chain, including the option that its raising image is zero.

These cases exhaust both a nonzero raising chain and two independent
highest lines. The only remaining plane is \(\Pi_s\), whose
shadow is five by (1.6). \(\square\)

## 6. Exact inverse image of the canonical target

**Proposition 6.1.** For every \(s\ge2\),

\[
\boxed{\{\gamma\in M^{(s)}_s:S_2\gamma\subset T_s\}
=\Pi_s.}
\tag{6.1}
\]

**Proof.** Denote the left side by \(N_s\). It is a Borel-stable
linear subspace and contains \(\Pi_s\). Every highest line in
it has individual rank at most five, so Lemma 4.1 applies.

The line \(\theta_s\) is absent: since its annihilator is
exactly \(\mathbb Cx^2\), its \(xz\) and \(y^2\) images
are independent at weight \(2s\), while \(T_s\) has only
one dimension at that weight. The line \(\zeta_s\) is also
absent: its positive weight \(2s-2\) makes its \(z^2\) image
nonzero at weight \(2s-6\), below \(T_s\).

Thus \(\ker(E|_{N_s})=\mathbb C\alpha_s\). The nilpotent
raising operator on \(N_s\) has just one Jordan block. If
\(\dim N_s\ge3\), its first two positions are the invariant
plane \(\Pi_s\). There is consequently a weight vector
\(\gamma\in N_s\) of weight \(2s-2\) with
\(E\gamma=\beta_s\), after rescaling. Lemma 3.1 gives
\(z^2\gamma\ne0\), of weight \(2s-6\), again impossible
inside \(T_s\). Hence \(N_s=\Pi_s\). \(\square\)

The contrast with depth one is exact: there the inverse image is
the entire three-space \(G_L\); at every higher depth it is
only the canonical plane. This fact does not, by itself, classify
all five-shadow planes at higher depth.

## 7. No three-dimensional five-shadow space at higher depth

**Theorem 7.1.** For every \(s\ge2\) and every coefficient
subspace \(\mathcal S\subset M^{(s)}_s\) of dimension at least
three,

\[
\boxed{\dim S_2\mathcal S\ge6.}
\tag{7.1}
\]

**Proof.** It suffices to consider three-spaces. If a three-space
of shadow at most five existed, the corresponding determinantal
closed subset of \(\operatorname{Gr}(3,M^{(s)}_s)\) would be
nonempty and Borel-stable. It has a Borel-fixed point.

For completeness, the last assertion can be checked in the
Pluecker representation: taking \(\exp(tE)\) to infinity
gives the last nonzero raising coefficient, fixed by the unipotent
subgroup; a subsequent diagonal-torus limit remains unipotent-fixed
and is also torus-fixed. Closedness retains membership in the
Grassmannian and determinantal locus.

Let \(\mathcal S_0\) be this Borel-stable three-space. It has
a Borel-stable two-plane: choose a highest weight line and lift
a highest weight line from the quotient. Proposition 5.1 makes
that plane exactly \(\Pi_s\). Since its target already has
dimension five, \(S_2\mathcal S_0=T_s\). Proposition 6.1
then puts \(\mathcal S_0\subset\Pi_s\), a contradiction.
\(\square\)

No smoothness or tangent-dimension statement about the plane
scheme \(\mathcal Z_s\) was used. In particular, uniqueness
of its Borel-fixed point was not incorrectly promoted to a full
classification of its other points.

## 8. Classification with every depth and symplectic multiplicity retained

Let \(W_s\) be arbitrary finite-dimensional multiplicity spaces,
on which the body ring acts trivially, and consider a finite sum

\[
\mathcal B_2=\bigoplus_{s\ge1}W_s\otimes M^{(s)}_s.
\tag{8.1}
\]

This includes the full positive-ideal second-label-two part of the
actual exterior body, with its complete symplectic factors.

**Theorem 8.1.** If \(\mathcal S\subset\mathcal B_2\) has
dimension at least three and \(\dim S_2\mathcal S\le5\), then
there are a nonzero \(v\in W_1\) and a unique singular body
form \([L]\) such that

\[
\boxed{\mathcal S=v\otimes G_L\subset W_1\otimes M^{(1)}_1,
\qquad\dim\mathcal S=3.}
\tag{8.2}
\]

Conversely every space (8.2) has quadratic shadow five.

**Proof.** Put \(T=S_2\mathcal S\). Project to any one depth
and apply any linear functional on its full multiplicity space.
Call the resulting source and target projections \(p,p_2\).

If \(p(\mathcal S)\) is a nonzero line, its quadratic target
has dimension at least three. A nonzero vector in
\(\ker(p|_{\mathcal S})\) also has quadratic image at least
three, all lying in \(\ker(p_2|_T)\). This would give
\(\dim T\ge6\), impossible.

If \(p(\mathcal S)\) is a plane, its quadratic image has
dimension at least five by the full plane theorem. Thus
\(\dim T=5\) and \(p_2|_T\) is injective. For a vector
\(\gamma\in\ker(p|_{\mathcal S})\), every quadratic image
then vanishes. In particular \(\Delta\gamma=0\); Proposition
2.1, applied to the direct sum, gives \(\gamma=0\). Hence
\(p\) would inject a space of dimension at least three into
a plane, again impossible.

Every nonzero such projection therefore has dimension at least
three. Theorem 7.1 excludes every higher depth. The depth-one
classification makes every remaining image a full \(G_L\),
with source dimension three and target dimension five. The same
injectivity argument for \(p_2|_T\) shows
\(\dim\mathcal S=3\).

It remains to retain the multiplicity correlations. Choose one
nonzero projection identifying \(\mathcal S\) with \(G_x\)
after an actual body coordinate change. Any other nonzero
functional projection gives isomorphisms on source and quadratic
target, preserving every individual quadratic annihilator. Its
rank-three coefficient must have annihilator \(xS_1\), so its
image three-space has the same singular direction and is also
\(G_x\).

Write the induced source map as \(J:G_x\to G_x\). The exact
depth-one table shows that the following lines are intrinsically
distinguished by their annihilators:

\[
\begin{array}{c|c}
\text{coefficient line}&\text{defining annihilators inside }G_x\\\hline
\mathbb C\alpha&xS_1,\\
\mathbb C\beta&x^2,\ xz-\tfrac83 y^2,\\
\mathbb C\delta&z^2.
\end{array}
\tag{8.3}
\]

Thus \(J\alpha=c\alpha\), \(J\beta=d\beta\), and
\(J\delta=e\delta\). The induced target map must intertwine
the three expressions

\[
y^2\alpha=-\tfrac14xy\beta=\tfrac18x^2\delta\ne0.
\tag{8.4}
\]

Consequently \(c=d=e\), so \(J\) is scalar. Every functional
projection is therefore a scalar multiple of the chosen one,
including those that are zero. The scalar is linear in the
functional, so all multiplicity coefficients combine into one
vector \(v\in W_1\). This proves (8.2). Its converse is the
exact depth-one multiplication table. \(\square\)

## 9. Application boundary for an actual raw source

Theorems 7.1 and 8.1 are body theorems. An actual compound-source
application must still impose the same-matrix equations on
\(G_L\), as in the companion work of this attempt; the mere
existence of (8.2) is not a raw-kernel witness.

There is also a useful projection fact for a general positive-ideal
coefficient space \(\mathcal S\) of shadow five and dimension
at least three, even when other body labels occur. A nonzero
single-module \(b=2\) projection cannot have rank one: a
nonzero vector in its kernel and its nonzero image each have at
least three quadratic outputs. It cannot have rank two either:
the projected plane already has target five, forcing the full
target projection, and hence the source projection, to be
injective. At higher depth rank at least three is impossible by
Theorem 7.1. At depth one it must therefore be the full \(G_L\).

Thus an actual-net injection on every entire \(G_L\) removes
all nonzero \(b=2\) projections from a raw source with full
coefficient rank at least three and quadratic shadow five. This
implication uses literal raw projections; it does not assume that
full eta preserves the body decomposition.

For coefficient rank two at higher depth, the existence of a unique
Borel-fixed plane and its small inverse image does not establish
that every five-shadow plane contains a rank-three coefficient.
There is, however, a different bridge to an actual-net theorem:
the [companion equivariant-net argument](all-depth-five-shadow.md)
proves injection on every canonical \(\Pi_s\) for the same spin
net. A hypothetical kernel on any higher-depth five-shadow plane
would give a nonempty projective Borel-stable kernel incidence.
Its Borel-fixed point would lie above \(\Pi_s\), by Proposition
5.1, contradicting that canonical-plane injection. This excludes
the general five-shadow plane as an actual raw source without
classifying its body-space geometry.

Scalar channels, higher positive second labels, larger shadows,
the full spectator-sensitive eta incidence, target primitives,
incoming images and the higher corrected differential remain
outside the present body classification. No finite physical-
parameter rank computation is used in any proof above.
