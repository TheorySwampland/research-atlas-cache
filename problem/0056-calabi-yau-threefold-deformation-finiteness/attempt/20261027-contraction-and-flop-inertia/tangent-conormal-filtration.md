# Conormal filtration and the degree-three support closure

Date: 2026-10-28 (Asia/Shanghai). Status: new conditional deductions in the actual nodal common-point ideal-kernel sector, with complete proposed proofs, pending independent mathematical review. This note combines the earlier socle calculation with a new conormal filtration bound and the coprime-incidence theorem.

## Setting

Retain the source constraints of [tangent socle](tangent-socle.md): the full degeneracy scheme \(B=\coprod_i B_i\subset Y\) is a codimension-two Gorenstein regular immersion in a smooth \(K_Y=0\) threefold, \(H^1(B,\mathcal O_B)=0\), and

\[
N_{B_i/Y}=M_{i,1}^{-1}\oplus M_{i,2}^{-1},
\quad M_{i,1}M_{i,2}=\omega_{B_i}^{-1},
\quad M_{i,j}\text{ globally generated}.
\tag{CFI1}
\]

The global categorical deformation budget is

\[
\sum_i h^0(B_i,N_{B_i/Y})\le3.
\tag{CFI2}
\]

Fix a connected component \(B_i\) whose reduced support is a single smooth \(D\simeq\mathbb P^1\). Suppose its conormal \(N_{D/Y}^\vee\) is globally generated. As \(\deg N_{D/Y}=-2\), its normal bundle is necessarily

\[
N_{D/Y}\simeq\mathcal O(-1)^{\oplus2}
\quad\text{or}\quad \mathcal O\oplus\mathcal O(-2).
\tag{CFI3}
\]

Write

\[
m=\operatorname{length}_{\mathbb C(D)}\mathcal O_{B_i,\eta_D},
\quad b_i=h^0(B_i,\mathcal O_{B_i}),
\quad a_j=\deg M_{i,j}|_D,\quad r=a_1+a_2.
\tag{CFI4}
\]

The \(a_j\) are nonnegative integers, \(r=\deg(\omega_{B_i}^{-1}|_D)\) is the incidence degree, and \(m\) is the *generic transverse length*, not the dimension \(b_i\) of the global trace algebra.

## Lemma 1: an exact genus/degree identity

For any \(B_i\) as above, whether or not its conormal is globally generated,

\[
\boxed{2b_i=mr.}
\tag{CFI5}
\]

**Proof.** Let \(\mathcal J\) be the nilradical of \(\mathcal O_{B_i}\), the kernel of its quotient \(\mathcal O_D\). Since constants restrict surjectively and \(H^1(B_i,\mathcal O_{B_i})=0\), the sequence \(0\to\mathcal J\to\mathcal O_{B_i}\to\mathcal O_D\to0\) gives \(H^1(\mathcal J)=0\). The finite logarithm in characteristic zero identifies \(1+\mathcal J\) with \(\mathcal J\), and \(H^2(\mathcal J)=0\). Hence

\[
\operatorname{Pic}(B_i)\xrightarrow{\sim}\operatorname{Pic}(D).
\tag{CFI6}
\]

Filter \(\mathcal O_{B_i}\) by powers of the ideal \(I_D\mathcal O_{B_i}\). Its successive quotients \(G_q\) are coherent \(\mathcal O_D\)-modules whose generic ranks sum to \(m\). Tensoring this filtration with a line bundle on \(B_i\) of degree \(z\) on \(D\) changes its Euler characteristic by \(mz\): on a smooth curve this follows from \(\chi(G_q\otimes\mathcal O_D(z))-\chi(G_q)=z\,\operatorname{rank}G_q\), including any torsion.

Take the line bundle to be \(\omega_{B_i}\), whose restriction has degree \(-r\). Gorenstein Serre duality on the possibly nonreduced projective curve gives

\[
\chi(\omega_{B_i})=-\chi(\mathcal O_{B_i})=-b_i.
\]

The filtration instead gives \(\chi(\omega_{B_i})=b_i-mr\), proving (CFI5). \(\square\)

## Lemma 2: the first conormal layer contributes two extra sections

With \(N_{D/Y}^\vee\) globally generated,

\[
\boxed{b_i\ge m.}
\tag{CFI7}
\]

If the generic transverse Artin complete intersection has embedding dimension two, then

\[
\boxed{m\ge4,\qquad b_i\ge m+2.}
\tag{CFI8}
\]

**Proof.** Let \(G_q=I_D^q\mathcal O_{B_i}/I_D^{q+1}\mathcal O_{B_i}\). It is a quotient of

\[
I_D^q/I_D^{q+1}
=\operatorname{Sym}^q N_{D/Y}^\vee.
\tag{CFI9}
\]

All the latter bundles are globally generated; therefore every \(G_q\) is a globally generated coherent sheaf on \(\mathbb P^1\). Split its torsion-free quotient into nonnegative line bundles. Torsion only adds positive Euler characteristic, so

\[
\chi(G_q)\ge\operatorname{rank}G_q.
\tag{CFI10}
\]

Summing over the finite filtration proves (CFI7).

If the transverse algebra has embedding dimension two, the two generators of its ideal have order at least two at the generic point. As in [the preceding socle note](tangent-socle.md), the sheaf map \(I_{B_i}\to I_D/I_D^2\) is zero globally, since its generic image is zero and \(I_D/I_D^2\) is locally free. Hence \(I_{B_i}\subseteq I_D^2\). Thus \(G_1=I_D/I_D^2=N_{D/Y}^\vee\), of rank two and degree two, so

\[
\chi(G_1)=4=\operatorname{rank}G_1+2.
\tag{CFI11}
\]

All remaining \(G_q\) obey (CFI10), proving \(b_i\ge m+2\). Finally a zero-dimensional complete-intersection local algebra of embedding dimension two has Hilbert-function initial terms \(1,2\) and nonzero \(\mathfrak m^2\) (otherwise its socle would have dimension two, contradicting Gorensteinness). Hence its length is at least four. \(\square\)

This proof uses only the normal conormal bundle of the *reduced support*, not formal linearization of a \((0,-2)\)-curve.

## Lemma 3: the only noncurvilinear incidence degrees are three or four

Under (CFI1)–(CFI3), suppose \(B_i\) is generically transversely noncurvilinear. Then

\[
\boxed{(a_1,a_2)\in\{(1,2),(2,1),(2,2)\}.}
\tag{CFI12}
\]

In the incidence-degree-three case,

\[
\boxed{
m\in\{4,6\},\qquad b_i\in\{6,9\},\qquad
h^0(B_i,N_{B_i/Y})\ge m/2\ge2.
}
\tag{CFI13}
\]

In the incidence-degree-four case, the socle estimate gives \(h^0(B_i,N_{B_i/Y})\ge2\), but this argument does not bound \(m\).

**Proof.** The earlier [first-neighborhood socle bound](tangent-socle.md), equations (S5)–(S10), applies to every smooth rational reduced support even without an ordinary normal bundle. Under noncurvilinearity and (CFI2), it gives \(0\le a_j\le2\), hence \(r\le4\).

If \(a_j=0\), the Picard isomorphism (CFI6) makes \(M_{i,j}\) trivial on \(B_i\). Then \(N_{B_i/Y}\) contains \(\mathcal O_{B_i}\) as a direct summand, whence \(h^0(N_{B_i/Y})\ge b_i\ge m+2\ge6\), contradicting (CFI2). Thus both \(a_j\ge1\).

If both \(a_j=1\), then (CFI5) gives \(b_i=m\), contradicting (CFI8). Thus the only possibilities are (CFI12). If \(r=3\), equations (CFI5) and Riemann–Roch for the same filtration give

\[
b_i=3m/2,\qquad
\chi(B_i,M_{i,j}^{-1})=b_i-m=m/2
\quad\text{for the }a_j=1\text{ summand}.
\tag{CFI14}
\]

As \(h^0\ge\chi\), the budget (CFI2) gives \(m/2\le3\); integrality of \(b_i\) makes \(m\) even, so \(m=4\) or \(6\). The resulting \(b_i\) and deformation lower bound are (CFI13). If \(r=4\), both \(a_j=2\); the socle bound gives one section of each summand, hence at least two in all, but does not bound the width. \(\square\)

## Theorem: the degree-three noncurvilinear support is closed

Assume **every connected component** \(B_j\) has reduced support a single smooth rational curve \(D_j\) with globally generated conormal \(N_{D_j/Y}^\vee\), i.e. one of the two types (CFI3). Suppose some \(B_0\) is generically transversely noncurvilinear with incidence degree \(r_0=3\). Then

\[
\boxed{Y\text{ admits a nontrivial fibration, or }
b=h^0(B,\mathcal O_B)\le49,\quad L^3\le98.}
\tag{CFI15}
\]

**Proof.** By (CFI13), \(b_0\le9\) and \(B_0\) consumes at least two of the three allowed embedded-deformation dimensions. Thus every other component \(B_j\) has \(h^0(N_{B_j/Y})\le1\), and the sum over all \(j\ne0\) is at most one.

No other component can be transversely noncurvilinear: by Lemma 3, every such component costs at least two dimensions. Consequently all remaining \(B_j\) are generically transversely curvilinear and the tangent graph is normal at the generic point of their horizontal exceptional surfaces, by [tangent normalization](tangent-normalization.md).

For such a \(B_j\), global generation of the reduced conormal and Lemma 2 give \(b_j\ge m_j\). Equation (CFI5) implies \(r_j\ge2\). The socle estimate (S5), together with \(h^0(N_{B_j/Y})\le1\), forces \(r_j\le3\). Hence \(r_j=2\) or \(3\).

If at least one other component has \(r_j=2\), the normal-incidence divisibility from [tangent normalization](tangent-normalization.md) gives \(d\mid2\), where \(d\) is the Stein degree of the tangent map. If \(d=1\), the geometric generic tangent curve is integral. If \(d=2\), the \(r_0=3\) component has \(\gcd(d,r_0)=1\) and the new [coprime-incidence theorem](tangent-coprime-incidence.md) makes the curve numerically at least three-connected. In either case the previously established conditional polarization theorem gives (CFI15).

It remains to consider the case where all \(j\ne0\) have \(r_j=3\). The bound \(h^0(N_{B_j/Y})\le1\) and (S5) force Hessian degrees \((1,2)\), not \((0,3)\) or \((3,0)\). The same filtered Euler characteristic argument as (CFI14) gives \(h^0(N_{B_j/Y})\ge m_j/2\). Since \(b_j=3m_j/2\) is integral and \(m_j\ge1\), necessarily \(m_j=2\), \(b_j=3\), and this component consumes at least one deformation dimension. Thus there is at most one such \(B_j\). Therefore

\[
b\le b_0+3\le12,\qquad L^3=2b\le24,
\tag{CFI16}
\]

which is stronger than the stated numerical bound. This proves (CFI15). \(\square\)

## Boundary

The theorem **does not** close the case of a transversely noncurvilinear degree-four component on a \((0,-2)\)-curve. The preceding ordinary-support theorem handles degree four on a \((-1,-1)\)-curve, but formal linearization in that proof must not be transferred to \((0,-2)\). Reducible reduced supports and normal types with a positive summand, such as \((1,-3)\), likewise remain outside the present filtration inequality.

The proof relies on the full actual-kernel Hessian splitting, the global \(h^0N_B\le3\) bound, the tangent normalization and three-connected polarization theorems as inherited hypotheses. It does not assert that all smooth CY3 partners have these exceptional supports, nor does it settle unrestricted deformation finiteness.

## Reference

* [Pinned actual common-point source constraint](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-source-constraint.md).
* [Socle duality and ordinary support](tangent-socle.md).
* [Tangent normalization](tangent-normalization.md).
* [Tangent curve polarization](tangent-curve-polarization.md).
* [Coprime incidence and connectedness](tangent-coprime-incidence.md).

All calculations above use exact coherent-sheaf filtrations and Euler characteristics; no special formal model for a nonordinary support is assumed. No numerical experiment replaces the argument. Proposed deductions await independent mathematical review.
