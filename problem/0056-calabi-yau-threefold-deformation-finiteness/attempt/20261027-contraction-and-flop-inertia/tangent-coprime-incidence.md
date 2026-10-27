# Coprime incidence degree forces numerical connectedness

Date: 2026-10-28 (Asia/Shanghai). Status: new conditional theorem in the actual nodal common-point kernel sector, with proof below; independent mathematical review pending. This is a continuation of the published tangent normalization and conductor calculations, not a proof of unrestricted CY3 deformation finiteness.

## Statement

Retain the actual flat nodal ideal-kernel Fourier–Mukai equivalence, its full codimension-two local-complete-intersection degeneracy curve B in the smooth Calabi–Yau threefold Y, and the tangent graph

\[
\Gamma=\operatorname{Bl}_B Y\xrightarrow{\tau}\mathbb P^2.
\]

The pinned source proves \(\Gamma\) integral Gorenstein and \(\tau_*\mathcal O_\Gamma=\mathcal O_{\mathbb P^2}\). The preceding [tangent conductor note](tangent-conductor.md) proves that the geometric generic tangent curve \(C\) is reduced and planar at every exceptional point, and that normalization followed by Stein factorization gives

\[
\Gamma^\nu\longrightarrow S\xrightarrow{f}\mathbb P^2,
\qquad d=[\mathbb C(S):\mathbb C(\mathbb P^2)].
\tag{CI1}
\]

The geometric generic \(C\) has exactly \(d\) irreducible components; its genus and canonical bundle remain as in the preceding notes.

For a reduced irreducible component \(D\) of \(B\), its gradient line induces a map \(j_D:\widetilde D\to(\mathbb P^2)^\vee\). Assume the incidence degree

\[
r_D=\deg j_D^*\mathcal O(1)
=\deg(\omega_B^{-1}|_{\widetilde D})
>0.
\tag{CI2}
\]

**Coprime-incidence theorem.** Suppose \(d\ge2\) and \(\gcd(d,r_D)=1\). Every proper union \(C_I\) of \(s\) of the \(d\) geometric irreducible components of \(C\) satisfies

\[
\boxed{\deg(\omega_C|_{C_I})-\deg\omega_{C_I}
\ \ge\ r_D s(d-s).}
\tag{CI3}
\]

In particular \(C\) is numerically \(r_D(d-1)\)-connected. Therefore, when

\[
\boxed{\gcd(d,r_D)=1,\qquad r_D(d-1)\ge3,}
\tag{CI4}
\]

the existing [three-connected polarization theorem](tangent-curve-polarization.md) gives

\[
\boxed{Y\text{ admits a nontrivial fibration, or }
b=h^0(B,\mathcal O_B)\le49,\quad L^3\le98.}
\tag{CI5}
\]

No normality assumption on the ambient tangent graph along the exceptional surface is made. This is stronger than the previous divisibility test, which only bounded \(d\) when the graph was normal there.

The case \(d=1\) is already bounded/fibered because \(C\) is geometrically integral. Especially useful instances of (CI4) are \(d=2\) with any odd \(r_D\ge3\), \(d=3\) with \(r_D\ge2\) coprime to 3, and \(d\ge4\) with even \(r_D=1\) replaced by any \(r_D\) coprime to \(d\), including \(r_D=1\).

## Proof: the two function fields

Put \(K=\mathbb C(\mathbb P^2)\), \(K'=\mathbb C(S)\), and let \(F_D\) denote the *reduced* horizontal incidence surface over \(D\). Its function field \(F=\mathbb C(F_D)\) has degree

\[
[F:K]=r_D.
\tag{CI6}
\]

The separability of \(F/K\) follows from characteristic zero, and its generic geometric fiber consists of \(r_D\) distinct incidence points. Let \(E_j\) be any prime component of the inverse image of \(F_D\) in \(\Gamma^\nu\). It dominates \(F_D\), and, because \(F_D\to\mathbb P^2\) is dominant and \(S\to\mathbb P^2\) is finite, it also dominates \(S\). Hence there are compatible inclusions

\[
K\subset F\subset F_j:=\mathbb C(E_j),
\qquad K'\subset F_j.
\tag{CI7}
\]

Here \(F_j/F\) is finite, the residue degree \(q_{D,j}\) from the earlier note. No equality \(q_{D,j}=1\) is presumed.

If \(\gcd(d,r_D)=1\), then

\[
\boxed{[FK':K]=dr_D,\qquad [FK':F]=d.}
\tag{CI8}
\]

Indeed the first degree is divisible by \([F:K]=r_D\) and by \([K':K]=d\), while it is at most their product. Coprimality forces equality. Thus \(F\) and \(K'\) are linearly disjoint over \(K\).

Fix an embedding of \(F\) into an algebraic closure of \(K\), corresponding to one of the \(r_D\) distinct geometric incidence points \(P\) on the generic curve. Since \(FK'/F\) has degree \(d\) and is separable, all \(d\) embeddings of \(K'/K\) extend, above this *same* embedding of \(F\), to embeddings of \(FK'/F\). By (CI7), each of these extends further to an embedding of \(F_j/F\).

The finite normalization map \(\Gamma^\nu\to\Gamma\), restricted to the geometric generic curve, identifies these extensions with distinct points of the normalization lying over \(P\). The \(d\) different constant-field embeddings label the \(d\) geometric components of the normalized generic curve. **Thus every one of the \(d\) components has at least one branch through each incidence point \(P\).** This argument requires an actual normalization divisor \(E_j\) dominating \(F_D\), but not normality of \(\Gamma\) along \(F_D\).

This also verifies a necessary residue bound \(q_{D,j}\ge d\) in the coprime situation. It sharpens the previous general divisibility \(d\mid r_Dq_{D,j}\), but does not bound \(q_{D,j}\) without coprimality.

## Proof: local intersection and the global curve

At any such geometric incidence point \(P\), the tangent curve is planar and geometrically reduced, by the actual generic-pencil argument in the [tangent conductor note](tangent-conductor.md). Write the local reduced equation as a product of distinct irreducible branch equations, grouped by the \(d\) global components.

For any proper subset \(I\subset\{1,\ldots,d\}\) with \(s=|I|\), each of the \(s\) components and each of the \(d-s\) complementary components has at least one distinct local branch at \(P\). A pair of distinct plane branches through \(P\) has intersection multiplicity at least one. The local intersection number of \(C_I\) and \(C_{I^c}\) is therefore at least \(s(d-s)\).

There are \(r_D\) distinct incidence points, and they are disjoint on the generic curve. Summing gives

\[
\operatorname{length}(C_I\cap C_{I^c})
\ge r_Ds(d-s).
\tag{CI9}
\]

Because \(C\) is a reduced Gorenstein planar curve, adjunction for the union of components gives

\[
\deg(\omega_C|_{C_I})-\deg\omega_{C_I}
=\operatorname{length}(C_I\cap C_{I^c}).
\tag{CI10}
\]

This proves (CI3). The minimum of \(s(d-s)\) over \(1\le s\le d-1\) is \(d-1\). Thus (CI4) makes the curve numerically three-connected, and (CI5) follows from the inherited polarization theorem. \(\square\)

## Scope, counterdirection, and next target

Coprimality is sufficient, not necessary. If \(\gcd(d,r_D)>1\), the Stein constant field may already be partly visible in the incidence field \(F\), so all normalized branches over one incidence point need not meet every geometric component. For example, a quadratic Stein cover with an even incidence degree may distribute its geometric incidence points between its two components without producing cross-nodes. No bound is inferred in that case.

For \(d=2,r_D=1\), the theorem gives only one cross-intersection and cannot exclude failure of numerical three-connectedness. An ordinary node connecting two conjugate components at one point is the correct schematic test for this limitation.

The original categorical hypothesis and the earlier geometric generic planarity assertion are retained. Neither arbitrary two-generator complete-intersection pencil algebra nor an abstract function-field cover is independently claimed to arise from a global Fourier–Mukai equivalence. In particular the theorem does not settle the noncoprime residue-gluing obstruction or unrestricted CY3 deformation finiteness.

## Reference

* [Source trace and tangent graph](https://github.com/ACACIA0047/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-trace-selection.md).
* [Tangent conductor and generic planarity](tangent-conductor.md).
* [Three-connected polarization theorem](tangent-curve-polarization.md).

The new ingredient is the elementary coprime compositum degree and its translation to every incidence point. Field inclusions, planarity, adjunction, and all hypotheses are made explicit. Independent review of the inherited kernel results and this deduction remains pending.
