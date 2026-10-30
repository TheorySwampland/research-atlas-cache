# Handoff: the full five-shadow stratum is closed

Date: 2026-10-29. Read [RESULT.md](../output/RESULT.md) first.
The actual eta second compound, the first-wall kernel equality and
the original all-odd-q, all-N generic RC statement remain open.

## 1. New strongest theorem and closed branches

For every odd \(q\ge9\), a nonempty actual-net open satisfies

\[
\boxed{
0\ne a\in X_\Omega
\quad\Longrightarrow\quad
\sigma(a):=\dim S_2\mathcal S(a)\ge6.}
\tag{1.1}
\]

Here \(X_\Omega\) is the full literal second-compound kernel on
\(\Lambda^2U\otimes\Lambda^{q-1}Z\); all body labels, depths,
symplectic multiplicities and coefficient ranks are included.
This improves the previous all-rank floor of five.

The [complete integration](five-shadow-closure.md) proves:

- Every rank-two raw source has \(c(K)\le6\). The entire
  response-seven stratum is closed.
- For every nonzero coefficient \(\alpha\) of a rank-two
  raw source, \(\rho(\alpha)=\dim S_2\alpha\ge4\), for
  every odd \(q\ge9\), without a shadow or response hypothesis.
- Therefore the entire prior rank-two scalar null-power branch
  \(v\otimes(A\otimes L^{s-1}+B\otimes g)\) is closed.
  This conclusion uses the global floor and the response bound,
  not merely the scalar small-shadow theorem.
- For every odd \(q\ge11\), the only remaining necessary
  rank-two pairs are
  \[
  (c(K),\sigma)=(6,6),\ (5,6),\ (5,7).
  \tag{1.2}
  \]
  Existence of these possibilities is not asserted.

Do not restart the depth-one \(G_L\), higher-depth \(b=2\)
five-shadow, scalar five-shadow, higher-label five-shadow,
response-seven, or rank-two rank-three-coefficient problems.

## 2. Exact next interface

For \(a=A\alpha+B\beta\), retain the full actual maps

\[
C_K:K\otimes S_2^*\to\Lambda^2U^*,\qquad
D_a=\operatorname{im}m_{\mathcal S}^*\subset\ker C_K,
\qquad \dim D_a=\sigma.
\tag{2.1}
\]

Coordinate projection gives the uniform inequality

\[
\sigma-\rho(\alpha)\le6-w(B).
\tag{2.2}
\]

Together with the inherited \(w(B)\ge4\), this proves
the unrestricted rank-two individual-rank floor in §1.
The formulas refer to complementary coefficients from the
same source-adapted basis, after every basis change.

The three remaining rows have the following exact information:

| Pair \((c,\sigma)\) | Retained relation |
| --- | --- |
| \((6,6)\) | \(D_a=\ker C_K\), \(\rho(\alpha)=w(B)\) |
| \((5,6)\) | \(D_a\) has codimension one in \(\ker C_K\), \(w(B)\le\rho(\alpha)\le w(B)+1\) |
| \((5,7)\) | \(D_a=\ker C_K\), \(\rho(\alpha)=w(B)+1\) |

The generic auxiliary response in either \(c=5\) row is five.
An all-four-response pencil would be entirely decomposable
for \(q\ge11\) and is removed by the complete Grassmann-pencil
theorem.

On the regular \((6,6)\) branch choose \(B\) with \(w(B)=6\).
Then \(m_\alpha\) is also invertible and

\[
C_{uA+vB}
=-C_B\,m_{u\beta-v\alpha}^{\mathsf T}
(m_\alpha^{\mathsf T})^{-1}.
\tag{2.3}
\]

This is strict pencil equivalence with constant invertible
left and right matrices. Keep repeated determinant roots,
infinity, and local elementary divisors. If there is no
six-response member, the determinant is identically zero;
that singular-pencil branch is not covered by the inversion.

A concrete next target is to combine this exact pencil
correlation with the actual body multiplication and the
Pfaffian constraints. The strict \((5,6)\) row must retain
its extra one-dimensional response kernel; it cannot be
silently treated as an equality row. General coefficient
ranks at least three remain in parallel.

## 3. Scalar body geometry now available

The scalar module has critical source \(S_{s-1}\) and full
target \(S_{s+1}/\mathcal H_{s+1}\).
For every \(s\ge3\), its Borel-fixed nonzero spaces of
shadow at most five are exactly

\[
\mathbb Cx^{s-1},\qquad
\Pi_s=\langle x^{s-1},x^{s-2}y\rangle,
\tag{3.1}
\]

and only at \(s=3\),

\[
G_x^{\rm sc}=\langle x^2,xy,xz+6y^2\rangle.
\tag{3.2}
\]

The entire quadratic inverse image of \(S_2\Pi_s\) is
\(\Pi_s\) for \(s\ge4\), and \(G_x^{\rm sc}\) for \(s=3\).
No higher-dimensional fixed spaces exist. This yields actual
body growth bounds for arbitrary coefficient spaces, but
does not claim a complete geometry of nonfixed planes.

The proof is [scalar-shadow.md](scalar-shadow.md).
It retains the actual scalar annihilator

\[
\operatorname{Ann}_2(x^{s-1})
=\langle x^2,xy,xz+2sy^2\rangle,
\tag{3.3}
\]

which must not be replaced by \(xS_1\).

## 4. The scalar witness must be reducible

The irreducible spin-\(h\) net has a genuine rank-one raw
kernel in scalar depth \(s=h-1\), for every \(h\ge4\):

\[
v_{2h-1}\otimes x^{h-2},\qquad
4h(h-s-1)=0.
\tag{4.1}
\]

This is a precisely scoped special-net failure, not a generic
counterexample. Reusing that witness for all scalar depths
would invalidate the Borel incidence.

The repair in [scalar-spin.md](scalar-spin.md) is

\[
U=R_j\oplus(T\otimes K),\qquad
j=\begin{cases}2&h\text{ even},\\3&h\text{ odd},\end{cases}
\quad \dim K=h-j,
\tag{4.2}
\]

with \(T\) the two-dimensional spin-half representation and
\(K\) symplectic. The tensor of their alternating forms is
symmetric, so \(\Omega=xF-yH-zE\) is an actual alternating
net for this representation.

Its complete auxiliary exterior square reduces to
\(\Lambda^2R_j\), \(R_j\otimes T\), and \(T\otimes T\)
with all multiplicities. Every plane and exceptional-three-space
equation is checked on all three types. The mixed obstructions
are \(-2j(2s+1)\), \(-7(2j+3)/2\) and
\(-(18j^2+59j+28)/2\); the half-half block gives
\(-(2s+1)\) and \(-31\).

The fixed witness works for every \(s\ge3\), all odd \(q\ge5\).
Intersecting the separate full \(s=1\) and \(s=2\) opens gives
the entire scalar projection theorem for odd \(q\ge9\).
The reducible witness need not itself satisfy those other
opens or all prior Pfaffian regularity conditions.

## 5. A new invariant quadratic isomorphism for every even label

For all \(s\ge0\), even \(b=2c\ge0\), and present critical
degree \(d=s+c-1\ge0\),

\[
\boxed{
\Delta=xz-y^2:(M_{s,b})_d
\xrightarrow{\sim}(M_{s,b})_{d+2}.}
\tag{5.1}
\]

The [full-body proof](higher-label-shadow.md) restricts the
complete Cartan relation to the conic \(x=u^2,y=uv,z=v^2\).
The exact relation map is a transfer-\(\mathfrak{sl}_2\)
raising power, from weight \(-(2s+2)\) to \(+(2s+2)\).
The independent component scalar is
\(\binom bj/\binom{2s+b+2}{j}\ne0\).
Source relations for \(b\ge4\) are fully retained.

For \(b\ge4\), the same note proves the middle-degree quadratic
floor of three. Hence a coefficient space of shadow at most
five which meets \(\operatorname{Ann}_x\) lies wholly there.
Every Borel-stable small-shadow space in the full higher-label
sum has exactly one of the forms

\[
x\mathcal S=0,\qquad\text{or}\qquad
\mathcal S=\mathbb C\gamma,\ 
\operatorname{Ann}_2(\gamma)=\mathbb Cx^2.
\tag{5.2}
\]

This includes arbitrary mixed labels, depths and symplectic
factors. It does not impose a false body rank-five floor:
rank-three common-null spaces really exist.

The [actual higher-label proof](higher-label-actual.md) uses
the original irreducible spin net, which has constant corank
one at every projective coefficient point. Its full binary
null-window restriction has source coefficient degree
\(c-1<h-1\), below the exact second-compound kernel-bundle
gap. The other case of (5.2) is excluded by the actual
highest-vector \(EE,HH\) equations. Thus this witness closes
all higher-label small-shadow raw sources.

## 6. Projective incidence and preserved quantifiers

Both branches use the complete tensor-linear shadow map

\[
\Phi_a:S_2\otimes(\Lambda^2U)^*\to\text{full body target},
\qquad
\Phi_a(Q\otimes\lambda)=Q(\lambda\otimes1)a.
\tag{6.1}
\]

The fixed-net projective locus
\(K_\Omega a=0,\ \operatorname{rank}\Phi_a\le5\)
is closed and Borel-stable, with all coefficient-rank drops.
A fixed tensor line has a Borel-stable full coefficient space.
The exact fixed-space lists then exclude it.

Proper projection gives nonempty actual-net opens. The scalar,
\(b=2\), and higher-label opens are intersected in the same
irreducible framed-net space. No single special witness is
claimed to prove all unrelated conditions simultaneously.

## 7. Remaining eta and first-wall obligations

The quadratic shadow \(\sigma\) is not the eta evaluation
rank. That remains

\[
R(\mathcal S)=
\dim(\mathcal S\wedge\Lambda^4Z)
+\dim(\mathcal S\wedge\Lambda^3Z).
\tag{7.1}
\]

One still needs the actual coefficient-span-image inequalities
\(\dim\Sigma_{t,r}(\Omega)<r\), or a full replacement
argument. The three rank-two rows and every higher coefficient
rank are not yet removed by the new floor.

The inherited \(k=1\) actual eta injection holds for odd
\(q\ge7\), body degrees at most \(q\), with full incoming
image. The complete cubic-primitive theorem for odd \(q\ge9\)
is still required before obtaining the literal raw equation.
Full eta does not preserve the body projections above.

Retain all eta-boundaries, incoming images, spectator terms,
target primitives and repairs. Even after the second compound,
the full higher corrected differential or Schur residual remains.
The [transfer bridge](../../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md)
requires all its actual hypotheses before giving the first wall.
The larger-\(N\) induction remains a further step.

The [independent review](independent-review.md) and
[source audit](../source-audit.md) record proof checks and
ranges. All arguments are symbolic and uniform; no finite
physical-parameter rank test establishes a theorem here.

