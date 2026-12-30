# Canonical cubic fibers force quadratic relations and restrict fixed-index characters

Date: 2026-10-28, Asia/Shanghai. Status: new consequences of the accepted source extension theorem for a **nonzero integrated** cubic class, and conditional local tests computable on candidates. This batch uses author checks only; no new independent mathematical review or numerical example is claimed. The source's pending external review is retained.

## Results and hypotheses

The preceding low-jet note did not use the canonical singularities of the source's Fano extension. Bringing that geometry into the local calculation gives a source-forced restriction: every fixed center of a nonzero integrated class is a four-dimensional rational Gorenstein singularity. If its embedding dimension is \(e=4+c\), its full quadratic initial relation space satisfies
\[
\boxed{\dim\mathcal Q\ge\binom c2.}
\tag{JR1}
\]
Embedding dimensions seven and eight therefore require at least three and six independent quadratic initial relations. In particular, the high-order-only alternative left by the codimension-three trace theorem cannot occur in this source.

There is a further character restriction under an additional, computable condition: four eigenvector linear functions, two of each nontrivial character, must form a minimal reduction of the local maximal ideal. At a reduced fixed center satisfying this condition, the local index is at most one in **every** embedding dimension, and is nonpositive in embedding dimension at least seven. At an embedding-dimension-eight center with one invariant tangent direction, the index lies in \(\{0,1,2\}\) and the fixed length is at most four. A finite quadratic multiplication test below certifies the condition. It is not asserted to hold automatically.

Retain the full minimum-selector ring and centered gauge, with
\[
0\ne\xi\in\ker c_3,\qquad
\operatorname{ob}_2(\xi)=0,\qquad
\tau=V-3r+9\ne0.
\tag{JR2}
\]
All geometric conclusions additionally require actual integration. A primary-zero tuple \(F+u_\xi+v_\xi\) remains a candidate until then. Nonzero \(\xi\) is essential: the central Calabi--Yau cone is not the nonconical canonical Fano case used here.

## Sources and dependencies

The source pin remains
[8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds).
The additional direct input is the [intrinsic negative-weight extension theorem](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/nef-big-negative-weight-extension-integration.md): “Positive grading algebraizes the target” and “The canonical extension and the Hodge consequence,” equations (13)--(16), and “A higher-weight direction,” equations (23)--(24). Its construction identifies the projectivization of the integrated third Veronese as the canonical Gorenstein Fano extension, retaining the nonzero first-neighborhood class. The proof below specifies its affine quotient chart.

The new external input is Huneke--Watanabe, *Upper bound of multiplicity of F-rational rings and F-pure rings*, [original arXiv version 1310.0584](https://arxiv.org/pdf/1310.0584), Theorem 3.2(1), printed p. 2: in a rational local ring of dimension \(d\), every minimal reduction \(J\) of the maximal ideal satisfies \(\mathfrak m^d\subset J\). Theorem 5.1(2), printed p. 5, records the Gorenstein multiplicity bound, which in dimension four is \(2(e-3)\). The retrieved original is version 1, dated October 2, 2013. The needed dimension-four Artin duality argument is included below.

For finite covers, Kollár, *Families of varieties of general type*, [author-hosted August 8, 2022 version](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook-final.pdf), (11.22)--(11.23.4), printed pp. 418--419, gives Hurwitz and quasi-étale covering formulas. Printed p. 89 explicitly recalls rationality of canonical singularities. These precise passages and the Huneke--Watanabe theorems were opened for this argument; no claim of a fresh full-book review is made.

Local inputs are the exact family from [the cubic obstruction note](cubic-obstruction-kernel.md), the finite fixed scheme and invariant pairing from [the fixed-section note](cubic-fixed-section-obstruction.md), the active count from [the moment note](cubic-moment-algebra-quotient.md), the finite parameter-independent Tor calculation from [the excess-Koszul note](cubic-excess-koszul-fixed-index.md), (EK10)--(EK13), and the height-three bounds from [the codimension-three note](cubic-codimension-three-fixed-index.md). The [low-jet note](cubic-low-jet-tor-obstruction.md), (LJ3)--(LJ5), computes the full quadratic space from the actual Jacobian and Hessians.

## 1. The actual fiber covers the canonical extension chart

Assume integration. The actual graded family and affine fiber are
\[
\mathcal R=\mathbb C[\text{primitive variables},t]/
(F_i+t u_i+t^2v_i),\qquad \deg t=3,
\]
\[
A_\xi=\mathcal R/(t-1),\qquad X_\xi=\operatorname{Spec}A_\xi.
\tag{JR3}
\]
The family is flat, and the fixed-section argument proves that \(X_\xi\) is pure four-dimensional and Gorenstein. The automorphism \(g\) multiplies a variable of original weight \(d\) by \(\zeta^d\).

Take \(\mathcal R^{(3)}\), with degrees divided by three. Its regular element \(t\) has degree one; its central quotient is \(R^{(3)}=R(Y,3H)\). Its first-order class is the nonzero image of \(\xi\) under the source isomorphism (24). The source's graded construction and nonconicality argument apply to this very integrated path. Hence
\[
\boxed{Z_\xi=\operatorname{Proj}\mathcal R^{(3)}
\text{ is canonical Gorenstein Fano}.}
\tag{JR4}
\]
The chosen path has already been integrated, so this step does not require vanishing of an entire obstruction group.

The complement of its section \(t=0\) is
\[
\boxed{
U_\xi=D_+(t)
=\operatorname{Spec}\bigl(\mathcal R[t^{-1}]\bigr)_0
\simeq\operatorname{Spec}A_\xi^{\langle g\rangle}.
}
\tag{JR5}
\]
A homogeneous element of degree \(3m\), divided by \(t^m\), maps to its value at \(t=1\). Conversely averaging a representative of an invariant class leaves only degrees divisible by three, and powers of \(t\) homogenize those terms to a common degree. This gives the inverse identification.

The fixed scheme of \(g\) is finite. Since the group has prime order, the action is free outside these points, and its finite quotient map
\[
\pi:X_\xi\longrightarrow U_\xi
\tag{JR6}
\]
is étale there. On this open set \(X_\xi\) is an étale cover of a normal scheme, so it is generically reduced and regular in codimension one. Gorensteinness gives \(S_2\); Serre's criterion makes \(X_\xi\) normal. The omitted finite set has codimension four. Thus \(\pi\) is quasi-étale.

For divisorial valuations \(F\) upstairs and \(E\) downstairs, the finite-cover discrepancy formula is
\[
a(F,X_\xi)+1
=e(F/E)\bigl(a(E,U_\xi)+1\bigr).
\tag{JR7}
\]
It follows by normalizing a birational model of \(U_\xi\) in the cover and using the coefficient \(e(F/E)-1\) in the characteristic-zero Hurwitz formula; the original ramification divisor is zero. An exceptional \(F\) has center of codimension at least two, and finiteness gives the same for \(E\). Canonicality downstairs therefore gives nonnegative discrepancy upstairs. In particular,
\[
\boxed{
\text{Every local ring of }X_\xi
\text{ is canonical and rational Gorenstein.}
}
\tag{JR8}
\]
This conclusion uses the accepted source extension theorem. Outside that source theorem, the local results below instead have the explicit hypothesis that the ring is rational Gorenstein.

## 2. Rationality forces quadratic initial relations

Let \(A=\widehat{\mathcal O}_{X_\xi,a}=P/I\) be minimal, with
\(P=\mathbb C[[X_1,\ldots,X_e]]\), \(I\subset\mathfrak m_P^2\), and \(c=e-4\).
Four general constant linear combinations of a minimal generating set of the maximal ideal form a minimal reduction \(J\). Apply Huneke--Watanabe to the algebraic local ring and then complete. For \(B=A/J\), with maximal ideal \(\mathfrak n\), this gives
\[
\boxed{
B\text{ Artin Gorenstein},\qquad
\dim\mathfrak n/\mathfrak n^2=c,\qquad
\mathfrak n^4=0.
}
\tag{JR9}
\]
These general linear combinations need not be eigenvectors; no character calculation is made with this general reduction.

Put \(h_2=\dim\mathfrak n^2/\mathfrak n^3\). If \(\mathfrak n^3=0\), then \(\mathfrak n^2\) lies in the one-dimensional socle, so \(h_2\le1\le c\) for \(c>0\). If \(\mathfrak n^3\ne0\), it is the socle, and multiplication induces an injection
\[
\mathfrak n^2/\mathfrak n^3
\hookrightarrow
\operatorname{Hom}_{\mathbb C}
(\mathfrak n/\mathfrak n^2,\mathfrak n^3).
\tag{JR10}
\]
An element in its kernel would be annihilated by \(\mathfrak n\), hence already in \(\mathfrak n^3\). Again \(h_2\le c\). The case \(c=0\) is immediate.

Let \(L\subset\mathfrak m_P/\mathfrak m_P^2\) span the four chosen linear forms, and let \(W=(\mathfrak m_P/\mathfrak m_P^2)/L\), of dimension \(c\). The equations being eliminated are exactly linear, so the quadratic relation space of \(B\) is the image \(\mathcal Q|_W\) of the full quadratic initial space of \(I\). Therefore
\[
\boxed{
\dim(\mathcal Q|_W)
=\binom{c+1}{2}-h_2
\ge\binom c2
}
\tag{JR11}
\]
for general \(L\). This proves (JR1). More strongly, the maximum restriction rank over four-dimensional subspaces \(L\) must reach \(\binom c2\).

The same Artin argument gives the multiplicity bound. Since \(\mathfrak n^4=0\), one has \(\mathfrak n^2\subset(0:\mathfrak n^2)\), whose length by Gorenstein duality is \(\operatorname{length}(B/\mathfrak n^2)=c+1\). Thus
\[
\boxed{
\operatorname{mult}_aX_\xi
=\operatorname{length}B
\le2(c+1)=2(e-3).
}
\tag{JR12}
\]
The equality on the left uses a minimal reduction and Cohen--Macaulayness. This does not bound the fixed-scheme length or the length of the old parameter quotient: those parameters need not be a minimal reduction.

On a candidate the full space \(\mathcal Q\) is already computable by the Jacobian-row-kernel Hessian map (LJ4). Hence
\[
\boxed{
\dim\mathcal Q<\binom{e-4}{2}
\Longrightarrow
\text{the nonzero candidate does not integrate in this source}.
}
\tag{JR13}
\]
In particular \(e\ge6\) forces a nonzero quadratic initial relation, with no extra survival-rank hypothesis.

## 3. Removing the high-order-only height-three residual

At \(e=7\), (JR1) gives \(\dim\mathcal Q\ge3\). By (PF8)--(PF9), a height-three Gorenstein ideal with a nonzero quadratic initial relation has at most five minimal generators. Consequently
\[
\boxed{
e=7:\qquad 3\le\dim\mathcal Q\le5,\qquad n\in\{3,5\}.
}
\tag{JR14}
\]
At a reduced fixed center in this range, \(|\iota_a|\le2\) now holds automatically. The remaining \(|\iota_a|=2\) possibility, in which all five minimal equations have the specified single nontrivial character, has not been eliminated. But \(I\subset\mathfrak m_P^4\), previously required for larger index, is incompatible with the nonzero integrated source.

If every fixed center has \(e_a\le7\), it follows that
\[
\boxed{
|\tau|
\le\operatorname{length}H_\xi+\min\{b_\xi,k_\xi+1\}
\le2\operatorname{length}H_\xi,
}
\tag{JR15}
\]
where \(b_\xi\) counts reduced embedding-dimension-seven centers not already certified to have length-one index bound, and \(k_\xi=\operatorname{rank}\beta_\xi\). Nonreduced centers in this range satisfy the length bound by PF; only active reduced seven-dimensional cotangent spaces can add one. The extra low-order-relation hypothesis in (PF40) is no longer needed.

In particular,
\[
\boxed{
|\tau|>2(1+\mu-s_\xi)
\Longrightarrow
\text{some nonzero-index center has }e_a\ge8.
}
\tag{JR16}
\]
There is no high-order-only alternative as in (PF42).

At \(e=8\), one has \(\dim\mathcal Q\ge6\), so at least six minimal equations are needed. In the one-invariant-tangent branch of LJ,
\[
\boxed{q_0+q_1+q_2=n-1\ge5.}
\tag{JR17}
\]
For fixed length two, (LJ8) also gives
\(u_0+u_1+u_2=\dim\mathcal Q-1\ge5\) and \(U_0+U_1+U_2\ge5\).
This mandatory lower rank does not by itself bound the character imbalance in (LJ16).

## 4. Certifying an equivariant minimal reduction from two-jets

The next statements impose an additional local condition \((\mathrm E)\). In a minimal equivariant presentation write
\[
V=\mathfrak m_P/\mathfrak m_P^2=V_0\oplus V_1\oplus V_2,
\qquad(\dim V_0,\dim V_1,\dim V_2)=(t,v_1,v_2).
\]
Condition \((\mathrm E)\) requires independent linear forms
\[
\ell_{11},\ell_{12}\in V_1,\qquad
\ell_{21},\ell_{22}\in V_2
\tag{JR18}
\]
whose lifts generate a minimal reduction of \(\mathfrak m_A\). Necessarily \(v_1,v_2\ge2\).

Put \(W=V/\langle\ell_{11},\ell_{12},\ell_{21},\ell_{22}\rangle\).
A sufficient test is
\[
\boxed{\operatorname{Sym}(W)/(\mathcal Q|_W)
\text{ has finite length}.}
\tag{JR19}
\]
Indeed the initial ideal of \(A\) contains \(\mathcal Q\), so the four linear initial forms give a homogeneous system of parameters of \(\operatorname{gr}_{\mathfrak m_A}A\). In sufficiently high degree that ring is generated by them. This gives
\(\mathfrak m_A^{N+1}=J\mathfrak m_A^N+\mathfrak m_A^{N+2}\), and Nakayama gives
\(\mathfrak m_A^{N+1}=J\mathfrak m_A^N\).
Thus the four forms generate a reduction, which is minimal in dimension four. Under integration they are a regular sequence.

An especially direct finite matrix certificate for (JR19) is
\[
\boxed{
(\mathcal Q|_W)\cdot\operatorname{Sym}^2W
=\operatorname{Sym}^4W.
}
\tag{JR20}
\]
It kills degree four and every higher degree of the quadratic quotient. The test uses only the full two-jets and an ordinary multiplication matrix. Failure of this sufficient test does not establish failure of \((\mathrm E)\): higher initial relations or another choice of forms may still give a reduction. None of these conditions has been shown automatic in the source.

Assume integration and \((\mathrm E)\), and use this equivariant reduction to define \(B=A/J\). Again \(\mathfrak n^4=0\). The canonical generator of \(A\) is invariant by the argument behind (EK10); the parameter determinant is \(\chi^{1+1+2+2}=1\). Hence the socle of \(B\) is invariant and its perfect pairing gives
\(d_1=d_2\), where \(d_j=\dim B_j\).
Moreover
\[
\boxed{\iota_a=\operatorname{Tr}(g\mid B)=d_0-d_1.}
\tag{JR21}
\]
For the comparison with the original parameter quotient, apply the two finite Koszul computations of (EK12) to both regular sequences. Their exterior Euler factor is the same \(9\), and the noninvariant-variable Tor complex is unchanged. The traces are therefore equal. No infinite-dimensional free-module trace is used.

## 5. Reduced fixed centers in every embedding dimension

Suppose \(H_a=\mathbb C\), so \(t=0\), and \((\mathrm E)\) holds. For \(c=e-4=0\) the center is smooth and \(\iota_a=1\). Suppose \(c>0\). The cotangent space of \(B\) has no invariant part, so every invariant element of \(\mathfrak n\) lies in \(\mathfrak n^2\).

If \(\mathfrak n^3\ne0\), it is the invariant socle. Multiplying an invariant element of \(\mathfrak n^2\) by a noninvariant minimal generator lands in a nontrivial character of \(\mathfrak n^3\), hence vanishes. The same vanishing holds if \(\mathfrak n^3=0\). All minimal generators are noninvariant, so every invariant element of \(\mathfrak n\) is in the socle, and conversely the socle is present. Thus
\[
\boxed{d_0=2\qquad(c>0,\ t=0,\ (\mathrm E)).}
\tag{JR22}
\]
Writing \(m=d_1=d_2\), surviving cotangent vectors give
\(m\ge\max\{v_1-2,v_2-2\}\), while (JR12) gives \(2+2m\le2(c+1)\).
Since \((v_1-2)+(v_2-2)=c\), we obtain
\[
\boxed{
2-c\le\iota_a=2-m
\le2-\max\{v_1-2,v_2-2\}
\le2-\lceil c/2\rceil.
}
\tag{JR23}
\]
In particular,
\[
\boxed{
H_a=\mathbb C,\ (\mathrm E)
\Longrightarrow
\iota_a\le1,\qquad e_a\ge7\Longrightarrow\iota_a\le0.
}
\tag{JR24}
\]
For \(e=7\) the necessary set is contained in \(\{-1,0\}\); for \(e=8\), in \(\{-2,-1,0\}\). This is a one-sided theorem without an embedding-dimension ceiling. It is not an absolute-value length bound, and no occurrence of any allowed index is asserted.

## 6. One invariant tangent direction in embedding dimension eight

Suppose \(e=8,t=1\) and \((\mathrm E)\). The Artin quotient \(B\) has embedding dimension \(c=4\), one invariant cotangent vector, and three noninvariant cotangent vectors. Its invariant socle lies in \(\mathfrak n^2\). To see this, if a socle generator lay outside \(\mathfrak n^2\), that ideal would be disjoint from the socle. Every nonzero ideal of an Artin local ring meets its socle, by taking its last nonzero product with powers of the maximal ideal. Hence \(\mathfrak n^2=0\), which in a Gorenstein ring would force embedding dimension one. This is impossible here.

It follows that \(d_0\ge3\). If \(\mathfrak n^3=0\), then \(\mathfrak n^2\) is the socle and \(d_0=3\). Otherwise (JR10) is equivariant, and the invariant part of \(\mathfrak n^2/\mathfrak n^3\) has dimension at most the invariant cotangent dimension one. In either case \(d_0\le4\). Also \(m=d_1=d_2\ge2\), and \(\operatorname{length}B\le10\). Thus
\[
3\le d_0\le4,\qquad
2\le m\le\left\lfloor\frac{10-d_0}{2}\right\rfloor.
\]
The fixed algebra is a quotient of \(B\), with only its invariant character surviving. Therefore
\[
\boxed{
e=8,\ t=1,\ (\mathrm E):
\quad\ell_a\le4,\quad
\iota_a\in\{0,1,2\},\quad
|\iota_a|\le\ell_a.
}
\tag{JR25}
\]
Here \(\ell_a\ge2\) follows from \(t=1\). If the double-point freeness criteria of (LJ19) also hold, their evenness restricts the index to \(\{0,2\}\). Both hypotheses must actually be checked.

## 7. Global exclusions and the remaining condition

If the entire fixed scheme is reduced and \((\mathrm E)\) holds at every center, let \(b_\xi\) now count centers with \(e_a\le6\). Then
\[
\boxed{
\tau=\sum_a\iota_a
\le\#\{a:\iota_a>0\}
\le\min\{b_\xi,k_\xi+1\}
\le1+\mu-s_\xi.
}
\tag{JR26}
\]
There is no embedding-dimension ceiling. A positive trace cannot be assembled entirely from certified reduced centers of embedding dimension at least seven.

For the complete embedding-dimension-at-most-eight range, it suffices to require \((\mathrm E)\) at the exceptional types
\((e,t)=(7,0),(8,0),(8,1)\).
All other centers satisfy \(|\iota_a|\le\ell_a\) by (EK4). Let \(\mathcal R_{\rm exc}\) be the reduced exceptional centers and \(\mathcal D\) the \((8,1)\) centers. Then
\[
\boxed{
\tau\le\operatorname{length}H_\xi-\#\mathcal R_{\rm exc}
-\sum_{a\in\mathcal D}(\ell_a-2)
\le\operatorname{length}H_\xi.
}
\tag{JR27}
\]
The subtractions use (JR24) and (JR25). This is a signed upper bound, not a bound on \(|\tau|\). On the genuine quartic source branch the trace is positive.

Consequently positive trace excess forces a sharper residual alternative: either some active center has embedding dimension at least nine, or \((\mathrm E)\) fails at some active exceptional center. Indeed if all active centers have embedding dimension at most eight and satisfy the stated local condition when exceptional, their same local upper bounds sum to at most the total fixed length. The statement does not assert that a particular sufficient quadratic test must succeed.

The source-forced test (JR13) applies before these conditional sign tests. The LJ signed sets can subsequently be intersected with (JR23) or (JR25) wherever their hypotheses have been certified, and the signed-and-active coefficient condition (LJ34) can then be used unchanged.

## Boundary

The affine quotient chart and rational Gorenstein property are proved for the actual nonzero integrated family, relative to the accepted source extension theorem. They force quadratic relations and remove the high-order-only height-three residual. The single-character index-two height-three residual is still present until an additional condition excludes it.

The further character rigidity needs a minimal reduction with two linear parameters of each nontrivial character. Being a system of parameters does not suffice. In particular the original global parameter quotient cannot be substituted into the rational multiplicity bound. Equations (JR19)--(JR20) give a finite low-jet way to certify this extra condition; its failure has not been ruled out by the source's low-weight equation structure.

It remains to force such reductions at the relevant centers, or control the local geometry when they fail. No nonzero integrated direction, sufficient general integration theorem, absolute selector-volume bound, or unrestricted Calabi--Yau Hodge bound is claimed.

