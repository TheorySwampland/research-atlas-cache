# Nonlinear neighborhoods with nef conormal bundle

Date: 2026-10-28 (Asia/Shanghai). Status: a third-batch continuation of [socle duality](tangent-socle.md), with the fourth-batch zero-degree correction incorporated below. The arguments retain the full actual-kernel hypotheses and are proposed proofs pending independent review.

The subsequent [small-incidence theorem](tangent-small-incidence.md) corrects the zero-degree Hessian count, closes both small branches, and isolates the positive-normal remainder without assuming a list of normal types. The nef-conormal theorem proved here is unchanged.

The fifth-batch [ribbon-base theorem](tangent-ribbon-base.md) now closes that remaining positive-normal case globally. Together these results cover every smooth connected reduction in the actual-kernel sector, without assuming nef conormal or a normal-type list. Singular or reducible connected reductions are still outside that extension.

## Result and hypotheses

Use the actual nodal common-point ideal-kernel equivalence, the full codimension-two degeneracy curve \(B\subset Y\), and the source Hessian package. On each connected component \(B_i\),

\[
H^1(\mathcal O_{B_i})=0,\qquad
N_{B_i/Y}=M_{i,1}^{-1}\oplus M_{i,2}^{-1},\qquad
M_{i,1}M_{i,2}=\omega_{B_i}^{-1},
\tag{N1}
\]

both \(M_{i,j}\) are globally generated, and

\[
\sum_i h^0(N_{B_i/Y})\le3.
\tag{N2}
\]

The new conclusions are:

1. If \((B_i)_{\rm red}=D\simeq\mathbf P^1\) and \(N_{D/Y}=\mathcal O\oplus\mathcal O(-2)\), then \(B_i\) is **generically transversely curvilinear**. Arbitrary nonlinear terms in the formal neighborhood are allowed.
2. If every connected reduced support is a single smooth rational curve with nef conormal bundle, then
   \[
   \boxed{Y\text{ is fibered, or }b\le49,\quad L^3\le98.}
   \tag{N3}
   \]
   Here \(b=h^0(\mathcal O_B)\), and \(L\) is the actual nef-big line bundle supplied by the kernel. Since \(\deg N_{D/Y}=-2\), the conormal hypothesis means precisely the normal types \((-1,-1)\) and \((0,-2)\).
3. For a noncurvilinear connected thickening on a \((1,-3)\)-curve, the corrected deformation count leaves the small numerical branches \((b_i,m_i,r_i)=(2,4,1),(3,6,1)\), or
   \[
   a_{i,1}=a_{i,2}=1,\qquad r_i=2,\qquad
   b_i=m_i,\qquad h^0(N_{B_i/Y})=2.
   \tag{N4}
   \]
   This last line is a remaining case, not an existence assertion or an exclusion.

The first statement is stronger than assuming a split neighborhood. The proof constructs a formal retraction and uses finite-flat duality; it does not identify a \((0,-2)\) neighborhood with its normal bundle. Both small branches in item 3 are closed by the subsequent small-incidence theorem. The length-three trace algebra is not assumed curvilinear.

## A sharper first-neighborhood cost

Abbreviate one connected component to \(B\), with smooth reduced support \(D=\mathbf P^1\), and write

\[
N_{D/Y}=\mathcal O_D(k)\oplus\mathcal O_D(-2-k),\qquad k\ge-1,
\qquad M_j|_D=\mathcal O_D(a_j),\qquad r=a_1+a_2.
\]

The \(a_j\) are nonnegative. The earlier socle proof gives \(\operatorname{Pic}(B)\simeq\operatorname{Pic}(D)\). If the transverse algebra has embedding dimension two at the generic point, it also gives

\[
I_B\subset I_D^2,
\qquad Q:=V(I_D^2)\subset B,
\qquad
0\longrightarrow\omega_D\longrightarrow\omega_Q
\longrightarrow N_{D/Y}\otimes\omega_D\longrightarrow0.
\tag{N5}
\]

In particular \(a_1,a_2\le2\), by the previously proved Euler bound \(h^0(M_1^{-1})\ge3a_2-5\) and its transpose.

For \(a\ge1\), the left term of (N5), after twisting by the restriction of a degree-\(a\) line bundle on \(B\), has vanishing \(H^1\). Thus the dimension is exact:

\[
h^0(\omega_Q\otimes M_a|_Q)
=(a-1)_+ +(k+a-1)_+ +(a-k-3)_+,
\qquad a\ge1.
\tag{N6}
\]

Here \(x_+=\max(x,0)\). Same-dimensional Cohen–Macaulay duality injects this space into \(H^0(B,M_{\rm other}^{-1})\). The useful costs are

| Normal type of \(D\) | Cost when the opposite Hessian degree is \(a=1\) | Cost when it is \(a=2\) |
| --- | ---: | ---: |
| \((-1,-1)\) | 0 | 1 |
| \((0,-2)\) | 0 | 2 |
| \((1,-3)\) | 1 | 3 |

For a \((0,-2)\)-support, \(a_1=a_2=2\) would therefore use at least four dimensions of (N2). Hence a noncurvilinear component on such a support satisfies

\[
r\le3.
\tag{N7}
\]

## A retraction without linearization

Suppose \(N_{D/Y}^{\vee}\) is nef. Its splitting degrees are nonnegative, so

\[
H^1\bigl(D,T_D\otimes\operatorname{Sym}^mN_{D/Y}^{\vee}\bigr)=0
\quad\text{for every }m\ge1.
\tag{N8}
\]

There is consequently a formal retraction \(\widehat Y_D\to D\). Here is the required lifting argument. Start with the identity of \(D\). For the square-zero extension from the order-\(m\) to the order-\(m+1\) neighborhood, smoothness of \(D\) gives local lifts of a morphism to \(D\). Their differences are derivations with values in \(I_D^m/I_D^{m+1}\). The obstruction to gluing is precisely a Čech class in the group in (N8), so it vanishes. Induction produces compatible retractions at every finite order.

The possibly nonzero groups involving
\(N_{D/Y}\otimes\operatorname{Sym}^mN_{D/Y}^{\vee}\), which would be needed to linearize all normal coordinates, are not used.

Since \(B\) is a finite-order thickening, restriction gives a finite map

\[
\pi:B\longrightarrow D,\qquad V=\pi_*\mathcal O_B.
\tag{N9}
\]

It is flat: \(B\) is Cohen–Macaulay and a parameter of the regular curve \(D\) is a nonzerodivisor. The rank \(m\) of \(V\) is the generic transverse length.

Let \(J=\ker(\mathcal O_B\to\mathcal O_D)\), viewed as an \(\mathcal O_D\)-module via \(\pi\). Each nilpotent graded piece \(J^j/J^{j+1}\) is a quotient of \(\operatorname{Sym}^jN_{D/Y}^{\vee}\). It is globally generated and has vanishing \(H^1\), also when it has torsion. The finite filtration, starting with its last term, then shows that every \(J^j\), and in particular \(V\), is globally generated and has vanishing \(H^1\). In this induction, the vanishing of \(H^1\) of the kernel lets the global generators of a quotient lift.

The Picard restriction isomorphism identifies

\[
M_j=\pi^*\mathcal O_D(a_j),\qquad
\omega_B=\pi^*\mathcal O_D(-r).
\]

Finite-flat Gorenstein duality, including its \(V\)-module structure, gives

\[
V^\vee\simeq V(2-r).
\tag{N10}
\]

Equivalently, \(V\) has a perfect associative pairing with values in \(\mathcal O_D(r-2)\). If \(V=\bigoplus\mathcal O_D(\lambda_\nu)\), global generation and duality give

\[
\boxed{0\le\lambda_\nu\le r-2.}
\tag{N11}
\]

In particular \(r\ge2\). This conclusion applies to all full thickenings in these two normal types, including curvilinear ones.

## Excluding the noncurvilinear \((0,-2)\) case

Suppose now that \(N_{D/Y}=\mathcal O\oplus\mathcal O(-2)\) and that \(B\) is generically noncurvilinear. Combining (N7) and (N11) leaves \(r=2\) or \(r=3\).

Since \(I_B\subset I_D^2\), its full nilradical satisfies the bundle identity

\[
J/J^2=I_D/I_D^2=\mathcal O_D\oplus\mathcal O_D(2).
\tag{N12}
\]

**The case \(r=2\).** Equation (N11) makes \(V\) a trivial vector bundle. Its multiplication and unit are constant matrices, so it is a constant finite local algebra \(A\otimes\mathcal O_D\). Its nilradical quotient is then the trivial bundle \((\mathfrak m_A/\mathfrak m_A^2)\otimes\mathcal O_D\). This contradicts (N12).

**The case \(r=3\).** Duality pairs the degrees zero and one with equal multiplicity, giving

\[
V\simeq\mathcal O_D^{\oplus n}\oplus\mathcal O_D(1)^{\oplus n}.
\tag{N13}
\]

The maximal positive-degree subbundle

\[
W=\mathcal O_D(1)^{\oplus n}\subset V
\]

is an ideal: any product with an element of \(V\) has zero projection to the trivial quotient. Moreover \(W^2=0\), since there is no homomorphism from \(\mathcal O_D(2)\) to a summand of \(V\). The quotient is a constant local algebra

\[
V/W=A\otimes\mathcal O_D,\qquad \dim_{\mathbf C}A=n.
\tag{N14}
\]

It is local because its reduction is \(D\); also \(W\subset J\).

The perfect pairing from (N10) takes values in \(\mathcal O_D(1)\). As \(W\) is square-zero and has half the rank, this pairing induces an isomorphism of \(A\)-modules

\[
W\simeq A^*\otimes\mathcal O_D(1).
\tag{N15}
\]

One can check this directly in each fiber: the block pairing on \(W\times W\) is zero; nondegeneracy of the full pairing, with both blocks of rank \(n\), makes the pairing between \(W\) and \(V/W\) perfect. Associativity gives the stated module structure.

There is a surjection

\[
J/J^2\twoheadrightarrow
(\mathfrak m_A/\mathfrak m_A^2)\otimes\mathcal O_D.
\tag{N16}
\]

Every map from the \(\mathcal O_D(2)\) summand of (N12) to a trivial bundle is zero. Thus \(A\) has embedding dimension at most one. The case \(n=1\) would make each fiber of \(B\to D\) a length-two algebra, incompatible with transverse embedding dimension two. Therefore

\[
A\simeq\mathbf C[z]/(z^n),\qquad n\ge2.
\tag{N17}
\]

It is Gorenstein, so (N15) says that \(W\) is free of rank one over \(A\), with the line-bundle twist \(\mathcal O_D(1)\). As \(H^1(W)=0\), lift the constant generator \(z\in\mathfrak m_A\) to a global section, still denoted \(z\), of \(J\). The multiplication satisfies

\[
z^n\in W,\qquad
W/zW\simeq\mathcal O_D(1).
\tag{N18}
\]

If the image of \(z^n\) in \(W/zW\) is nonzero at the generic point of \(D\), take a local \(A\)-generator \(w\) of \(W\). The fiber algebra has a presentation

\[
w^2=0,\qquad z^n=h(z)w,\qquad h(0)\ne0.
\]

The second relation eliminates \(w\) as a power series in \(z\); the algebra is curvilinear. This contradicts the assumption. The section of the line bundle \(W/zW\) must therefore vanish generically, hence everywhere:

\[
z^n\in zW.
\tag{N19}
\]

Now \(J\) is generated as a module by \(z,\ldots,z^{n-1}\) and \(W\). Its products show

\[
W\cap J^2=zW.
\]

For clarity, any linear combination of \(z,\ldots,z^{n-1}\) lying in \(W\) has zero coefficients after passing to the fixed basis of \(\mathfrak m_A\); powers at least \(n\) lie in \(zW\) by (N19). This proves the displayed intersection identity without an algebra splitting of (N14).

Consequently there is an exact sequence

\[
0\longrightarrow\mathcal O_D(1)
\longrightarrow J/J^2\longrightarrow\mathcal O_D\longrightarrow0.
\tag{N20}
\]

It splits, since \(H^1(\mathcal O_D(1))=0\), contradicting the degree-two conormal bundle in (N12). The case \(r=3\) is impossible as well. This proves the first result. \(\square\)

## Closing the nef-conormal support sector

Assume every connected \(B_i\) has reduced support one smooth rational curve with nef conormal bundle. A \((0,-2)\)-support is generically curvilinear by the theorem just proved. The earlier ordinary-support calculation says that any noncurvilinear \((-1,-1)\)-component is the full quadratic thickening \((u^2,v^2)\), with

\[
b_i=8,\qquad r_i=4,\qquad h^0(N_{B_i/Y})=2.
\tag{N21}
\]

If there is no such component, the [transverse-curvilinearity criterion](tangent-normalization.md) gives a smooth geometric generic tangent curve and (N3).

If there is one, (N2) permits only one. If it is the only connected component, \(b=8\) already. Otherwise all other connected components are generically curvilinear and use at most one dimension of the remaining deformation budget. The socle bound gives \(r_j\le3\). In fact the normal type of these other smooth supports is no longer needed: Riemann–Roch gives \(m_jr_j=2b_j>0\), as in (N23), so \(r_j\ge1\). At their horizontal incidence divisors the graph is normal, so

\[
d\mid r_j,\qquad r_j\in\{1,2,3\}.
\tag{N22}
\]

The exceptional quadratic component gives \(d\mid8\). Thus \(d\le2\). In the case \(d=2\), its four ordinary nodes are the only singularities of the geometric generic tangent curve. They form a single Galois orbit; connectedness forces all four to join its two components. The curve is numerically four-connected. This is exactly the final connectedness argument in [socle duality](tangent-socle.md), with the new theorem allowing additional \((0,-2)\)-components. The [three-connected polarization theorem](tangent-curve-polarization.md) proves (N3).

The proof also gives a slightly broader sufficient condition: there is just one noncurvilinear connected component, it has ordinary \((-1,-1)\) support, and every other connected reduced support is one smooth rational curve with generically curvilinear thickness. The other normal bundles need not be nef in this version.

## The remaining positive-normal case

For comparison suppose \(N_{D/Y}=\mathcal O(1)\oplus\mathcal O(-3)\) and \(B\) is noncurvilinear. Formula (N6) and (N2) exclude \((a_1,a_2)=(2,1),(1,2),(2,2)\). If one degree is zero, its line bundle on \(B\) is trivial by the Picard restriction isomorphism; the other inverse is \(\omega_B\), whose \(H^0\) vanishes by \(H^1(\mathcal O_B)=0\). Hence the exact total cost in this case is \(b_i\le3\). The first-neighborhood cost injects into the already counted trivial inverse and must not be added again. This corrects the earlier \(3+b_i\) and \(b_i+1\) counts.

For any Gorenstein thickening with smooth integral support and generic multiplicity \(m_i\), Riemann–Roch and duality give

\[
m_i r_i=-\deg\omega_{B_i}=2\chi(\mathcal O_{B_i})=2b_i>0.
\tag{N23}
\]

A transverse embedding-dimension-two Gorenstein algebra has length at least four. Consequently a zero degree and \(b_i\le3\), together with (N23), force \(r_i=1\), with \((b_i,m_i)=(2,4)\) or \((3,6)\). In particular \((2,0)\) and \((0,2)\) are excluded by Riemann--Roch rather than by adding a second cost. These two small branches use respectively two and three deformation dimensions.

Otherwise \((a_1,a_2)=(1,1)\), so \(r_i=2\), \(b_i=m_i\), and the two Hessian line bundles are isomorphic. Each inverse has at least one global section by (N6); the total bound of three then makes each space exactly one-dimensional. Hence \(h^0(N_{B_i/Y})=2\), proving (N4).

This proof does not bound \(m_i\) in the last case. The ambient formal-retraction argument used for nef conormal fails at higher order for \(\mathcal O(-1)\oplus\mathcal O(3)\), and its negative summand invalidates the global-generation argument for \(V\). The later [positive-normal analysis](tangent-positive-normal.md) instead obtains a retraction of the actual thickening from a globally generated degree-one Hessian line bundle. It gives a three-dimensional socle and closes the rank-two quadratic-jet subcase, while leaving the stated higher-order cases open. Reducible connected reduced supports remain outside (N3).

The [small-incidence theorem](tangent-small-incidence.md) supplies the current combined reduction. Both corrected zero-degree branches give the bounded/fibered alternative, regardless of the other connected supports. If every connected reduction is smooth, any nonfibered case with \(b>49\) must have \(B\) itself connected, supported on one \((1,-3)\)-curve with the data (N4). For all other normal types the first-neighborhood costs, nef-conormal theorem and ordinary-support theorem suffice. No normal-type list is imposed in this newer statement.

The [coprime-incidence theorem](tangent-coprime-incidence.md) still forces even Stein degree in the remaining \(r=2\) case. The disappearance of additional connected factors uses a separate fact: under residue concentration, trace-integrality Lemma 1 excludes \(d=2\) when \(B\) is disconnected. The new positive-normal note further controls the quadratic jets and the possible distribution of orders on nodal tangent branches.

## References and dependency boundary

The full Hessian splitting and the global deformation budget are those in the pinned [source constraint][source] and [trace selection][trace]. They are explicit hypotheses of this continuation.

The use of canonical-module duality is as in [Stacks, Lemma 47.16.5][cmdual]. The finite-flat relative dualizing module and Gorenstein criterion are described in [Stacks, Lemma 49.16.1][finite]. The formal retraction is proved by the square-zero lifting argument above. No formal linearization theorem for a nonordinary exceptional curve is invoked.

[source]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-source-constraint.md
[trace]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-trace-selection.md
[cmdual]: https://stacks.math.columbia.edu/tag/0A7U
[finite]: https://stacks.math.columbia.edu/tag/0C16
