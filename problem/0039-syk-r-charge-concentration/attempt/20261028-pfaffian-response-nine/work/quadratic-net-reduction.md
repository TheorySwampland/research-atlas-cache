# Three quadratic relations and the positive-second-label body

Date: 2026-10-28. Status: the quadratic-net classification, the low-socle
reduction, and the complete individual rank-three conclusion below are
proved. This is a result about the actual exterior body. Its application
to the actual compound is in the companion rank-nine note.

## 1. The body statement

Let \(q=2h+1\), \(r=h+1\), \(Z=E_{2r}\otimes H_2\), and
\(S=\mathbb C[x,y,z]\) act through the three fixed invariant two-forms.
Consider a nonzero coefficient

\[
\alpha\in S_1\Lambda^{2r-4}Z\subset\Lambda^{2r-2}Z,
\qquad \dim S_2\alpha=3.
\tag{1.1}
\]

The positive ideal in (1.1) is the sum of all three images. Put

\[
W_\alpha=\{f\in S_2:f\alpha=0\},\qquad\dim W_\alpha=3.
\]

**Theorem 1.1.** Exactly one of the following alternatives applies:

1. \(\alpha\) has only scalar body types \((2^a)\).
2. \(\alpha\) has only positive-second-label types \((2^a,1^b)\), \(b>0\),
   and there is a unique singular body form \(L\), up to scale, such that
   \[
   \boxed{L\alpha=0,\qquad W_\alpha=L S_1.}
   \tag{1.2}
   \]

Thus an individual quadratic-rank-three coefficient cannot mix scalar
and positive-second-label parts. A coefficient entirely in the latter
part always has the common-factor annihilator (1.2).

The inherited inputs are the actual
[body decomposition](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md),
[complete minimal resolution](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-tor.md),
and full
[two-point annihilator theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-two-point-annihilator.md).
The preceding attempt's
[three-point lemma](../../20261028-pfaffian-pencil-closure/work/body-rank-three.md)
proves that every noncollinear length-three quadratic ideal has zero
annihilator on all positive-second-label critical channels, including
their full symplectic multiplicities.

## 2. A complete elementary classification of three quadrics

Let \(W\subset S_2\) have dimension three, with independent basis
\(q_1,q_2,q_3\), initially with no common factor. Its projective base
is finite or empty. Let \(\tau\) be the dimension of its linear syzygy
space. There are precisely the following possibilities:

| Linear syzygies | Projective base | Degree-three and higher consequence |
| --- | --- | --- |
| \(\tau=2\) | Noncollinear length-three scheme \(\Gamma\) | \(W=I_{\Gamma,2}\) and \((W)=I_\Gamma\). |
| \(\tau=1\) | Length-two scheme \(\Gamma\) | \((W)_n=I_{\Gamma,n}\) for every \(n\ge3\). |
| \(\tau=0\), nonempty base | One reduced point \(p\) | \((W)_n=I_{p,n}\) for every \(n\ge3\). |
| \(\tau=0\), empty base | Empty | Regular sequence of three quadrics; quotient Hilbert series \((1+t)^3\). |

All scheme structures, including nonreduced ones, are retained.

### 2.1 Two independent linear syzygies

Two independent linear syzygies are independent over the fraction field.
Otherwise they would be linear forms times one constant vector, producing
a constant relation among the independent \(q_i\). Their nonzero quadratic
cross product is proportional to \((q_1,q_2,q_3)\). Primitivity of this
quadratic vector removes every possible height-one pole of the
proportionality factor; equal degrees then make it a nonzero constant.

Thus the quadrics are exactly the three maximal minors of the matrix of
the two linear syzygies, and its height-two maximal-minor complex gives

\[
0\longrightarrow S(-3)^2\longrightarrow S(-2)^3
\longrightarrow S\longrightarrow S/(W)\longrightarrow0.
\tag{2.1}
\]

One may check exactness at the syzygies directly: over the fraction field
the two columns span the syzygies; at every height-one prime some minor
is a unit, so the rational coefficients have no height-one pole and are
polynomials. The last quotient is Cohen--Macaulay of dimension one,
with Hilbert function \((1,3,3,\ldots)\). The ideal is saturated and
defines the stated noncollinear length-three scheme. Resolution (2.1)
also says that all linear syzygies are constant combinations of the two
columns, so no larger \(\tau\) occurs.

### 2.2 Exactly one linear syzygy

The entries of a nonzero linear syzygy cannot span one dimension, since
that would give a constant relation among the \(q_i\). If they span three,
the Koszul complex of those independent linear forms expresses the
quadratic vector as their cross product with another linear vector.
This supplies a second independent linear syzygy. Therefore at
\(\tau=1\) the entries span two dimensions, and basis changes give

\[
W=\langle La,Lb,Q\rangle,\quad
a,b\text{ independent},\quad L\ne0,\quad L\nmid Q.
\tag{2.2}
\]

Let \(p=V(a,b)\). If \(Q(p)=0\), write \(Q=ac+bd\) with \(c,d\)
linear. Then \(LQ-c(La)-d(Lb)=0\) is a second linear syzygy, independent
of \(b(La)-a(Lb)=0\). Hence \(Q(p)\ne0\).

The projective base is scheme-theoretically \(\Gamma=V(L,Q)\), of
length two. At a point of \(V(L,Q)\) at least one of \(a,b\) is nonzero,
so the localized ideal is exactly \((L,Q)\); away from it the only other
possible base point is \(p\), where \(Q\ne0\).

Choose a third coordinate \(c_0\) nonzero at \(p\). Modulo \((a,b)\),
\(Q\) is a nonzero multiple of \(c_0^2\). Multiplication by \(L\) gives

\[
L S_2\subset(W)_3,\qquad (W)_3=(L,Q)_3.
\tag{2.3}
\]

The ideal \((L,Q)\) is generated in degrees one and two, so equality
continues in every degree at least three.

### 2.3 No linear syzygy

Every finite scheme of length at least two contains a length-two
subscheme \(\Gamma'\), whose quadratic ideal is
\(I_{\Gamma',2}=\ell S_1+\mathbb Cg\) of dimension four. If it were
in the base of \(W\), the intersection \(W\cap\ell S_1\) would have
dimension at least two. Two independent members \(\ell a,\ell b\)
would give a linear syzygy. Thus a nonempty base at \(\tau=0\) has
length exactly one, and is a reduced point \(p\).

There are nine independent cubic products of the three quadrics.
They lie in the nine-dimensional \(I_{p,3}\), so
\((W)_3=I_{p,3}\), and multiplication gives equality in higher degrees.
If the projective base is empty instead, the ideal has height three.
Its three generators form a regular sequence, whose Koszul resolution
gives the Hilbert series \((1+t)^3\).

Finally, if \(W\) has a common factor, that factor is linear, since
a quadratic factor would make \(W\) one dimensional. Its three
independent linear quotients span \(S_1\). Therefore

\[
\boxed{W=L S_1.}
\tag{2.4}
\]

This completes the classification without any genericity assumption
on \(W\).

## 3. Levelness removes the one- and two-point tails

In a body channel \((a,b)\), write \(b=2c\) and \(s=r-a-b\).
The critical source relative degree and its socle distance are

\[
d=s+c-1,\qquad
\delta=(2s+2c)-d=s+c+1=d+2.
\tag{3.1}
\]

The full positive ideal at this physical degree consists precisely
of channels with \(d\ge1\). The two \(d=0\) bottom channels do not
contribute to the ideal. Thus all components of (1.1) have
\(\delta\ge3\).

We use levelness in its literal module sense. Every nonzero finite
graded submodule has a nonzero socle vector in its own top degree,
which is also a socle vector of the ambient module. A generated
submodule whose top would be below the unique body socle is therefore
zero.

In the one-point row of Section 2, equality of cubic ideals gives
\(S_2(I_p)_1\alpha=0\). Each \((I_p)_1\alpha\) would generate a
submodule ending at degree at most \(d+2\), below the actual socle.
It is zero. A two-plane of body forms would therefore kill \(\alpha\).
Such a plane contains a nonsingular form, since the body conic
contains no line; symplectic Lefschetz at degree \(2r-2\) forces
\(\alpha=0\).

In the two-point row, \(S_1 I_{\Gamma,2}\alpha=0\).
The same socle argument gives \(I_{\Gamma,2}\alpha=0\), and the
inherited complete two-point annihilator theorem forces \(\alpha=0\).
This includes tangent length-two schemes.

In the noncollinear length-three row, the preceding attempt's
three-point lemma forces every \(b>0\) projection to vanish. This
row can leave only scalar types.

In the common-factor row, \(S_1(L\alpha)=0\). Levelness gives
\(L\alpha=0\), and Lefschetz makes \(L\) singular. Scalar source
pieces are free polynomial pieces \(S_{s-1}\), so multiplication
by the nonzero \(L\) is injective there. Every scalar projection
of \(\alpha\) vanishes in this row.

It remains to treat the complete-intersection row.

## 4. A complete intersection leaves three depth-one source modules

If \(W\) is a regular sequence of three quadrics, its quotient
\(R=S/(W)\) is Artin Gorenstein with Hilbert function

\[
(1,3,3,1)
\tag{4.1}
\]

and socle degree three. In particular \(S_4\alpha=0\).
By levelness all body components with socle distance greater than
three vanish. Equation (3.1) and the positive-ideal premise leave

\[
(s,c)=(2,0),\qquad(1,1),\qquad(0,2).
\tag{4.2}
\]

All three have relative source degree one and relative socle degree
four. The first is scalar first-interior. The other two have
\((s,b)=(1,2)\) and \((0,4)\). We now exclude those two using their
actual complete first relations.

## 5. Gorenstein duality excludes both non-scalar low-depth modules

Let \(M\) be either non-scalar module in (4.2), and suppose
\(0\ne\alpha\in M_1\) is killed by the complete-intersection \(W\).
The cyclic map

\[
R(-1)\longrightarrow M,\qquad1\longmapsto\alpha
\tag{5.1}
\]

is injective. Indeed levelness gives \(R_3\alpha\ne0\), since otherwise
its generated submodule would end below the sole socle degree four.
Every nonzero ideal in the Artin Gorenstein \(R\) contains its
one-dimensional socle \(R_3\). Therefore the kernel of (5.1) is zero.

The actual body pairing identifies \(M\) with its graded dual with
complementary degrees summing to four. The Gorenstein pairing
identifies \(R\) with its graded dual with complementary degrees
summing to three. Dualizing (5.1), with its shift retained, gives

\[
\boxed{M\twoheadrightarrow R.}
\tag{5.2}
\]

As \(M\) is generated by \(M_0=\operatorname{Sym}^bH\), the map
is determined by a nonzero functional
\(\ell:\operatorname{Sym}^bH\to R_0=\mathbb C\).

Project the full actual first Cartan relation

\[
\operatorname{Sym}^{2s+b+2}H
\longrightarrow S_{s+1}\otimes\operatorname{Sym}^bH
\]

by \(1\otimes\ell\). For every nonzero \(\ell\), its image has dimension

\[
\boxed{\operatorname{rank}\mathcal C_\ell\ge2s+3.}
\tag{5.3}
\]

Here is a direct proof. The projective orbit closure of every nonzero
binary form contains a pure power: choose coordinates with a nonzero
extreme coefficient and take a diagonal one-parameter limit. Rank
cannot increase in that limit. For a pure functional selecting the
\(e^b\) coefficient, the actual relation orbit of \(x^{s+1}e^b\)
projects onto

\[
D^j x^{s+1},\qquad 0\le j\le2s+2,
\quad D(x)=2y,\quad D(y)=z.
\]

These are \(2s+3\) nonzero independent vectors of distinct weights,
the full harmonic Cartan component of degree \(s+1\). They are nonzero
also directly from
\(\exp(tD)x^{s+1}=(x+2ty+t^2z)^{s+1}\).
This proves (5.3) with the actual relation retained.

For \((s,b)=(1,2)\), at least five projected quadratic relations must
belong to \(\ker(S_2\to R_2)=W\), of dimension three, in order for
(5.2) to exist. This is impossible.

For \((s,b)=(0,4)\), at least three projected linear relations must
vanish in \(R_1\). But \(R\) has no linear relation at all. This is
also impossible.

The argument applies after any projection on the full symplectic
factor. A nonzero isotypic component would give a nonzero multiplicity
vector with the same annihilator equations and positive degree.
Thus no full symplectic factor or mixture restores either excluded
complete-intersection coefficient.

The complete-intersection row can consequently leave only the scalar
first-interior type. Combining the rows of Section 2 proves Theorem
1.1. Uniqueness of \(L\) follows from \(W=L S_1\), or from Lefschetz:
two independent linear annihilators would span a plane containing a
nonsingular form.

## 6. Application and exact scope

For a genuine rank-two raw source with \(c(K)=9\), the inherited
joint-response theorem forces its entire quadratic body shadow to
have dimension three. Every nonzero member has quadratic rank three
by the positive-ideal rank floor.

The companion [rank-nine classification](rank-nine-body.md) applies
Theorem 1.1 in a family over the coefficient parameter line. A family
of annihilators \(L_\gamma S_1\) would have kernel-bundle degree
\(-3\), forcing its map to the smooth body conic to have degree one.
This is impossible. The remaining joint-shadow-three plane is
therefore confined to one scalar first-interior factor. The new
[full first-interior injection](first-interior-compound.md) then
removes it from the actual raw kernel.

This note alone is a body classification. No eta condition, incoming
image, primitive correction, or coefficient relation of the actual
compound has been discarded. The body-only sharpness examples from
the preceding attempt remain valid; the additional actual matrix
theorem is essential to the final exclusion.

