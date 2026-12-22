# Cubic integration forces a non-complete-intersection center when its trace is too large

Date: 2026-10-28, Asia/Shanghai. Status: new local Koszul calculation and its application to the actual cubic integration family. All inherited full-ring and obstruction inputs retain their pending independent mathematical review. The result strengthens the preceding smooth-center obstruction to all local complete intersections, and supplies a stronger finite Jacobian certificate. No nonzero integrated tangent is produced.

## Statement in the actual cubic setting

Retain the actual nonfibred minimum-selector ring, its fixed full minimal presentation, its parameters of weights \((1,1,2,2)\), and
\[
K=\ker c_3,\qquad
C=R_3/(R_1R_2),\qquad \mu=\dim C,\qquad
\tau=V-3\dim R_1+9\ne0.
\tag{LC1}
\]
For a primary-zero \(\xi\in K\), use the centered first representative and forced second correction. The finite center algebra is
\[
H_\xi=\mathbb C[a_1,\ldots,a_\mu]/(\Psi(\xi,a)),
\qquad
\Psi=v_6+a\circ L_\xi+\rho^*(a^2).
\tag{LC2}
\]
Write \(s_\xi=\dim L_\xi(\ker\rho)\). The [moving-center theorem](cubic-moving-center-incidence.md) gives
\[
\operatorname{length}H_\xi\le1+\mu-s_\xi.
\tag{LC3}
\]

Assume for now that \(\xi\) is already integrated. Its actual affine fiber
\[
X_\xi=\operatorname{Spec}A_\xi,\qquad
A_\xi=P/(F_i+u_i+v_i)_i
\tag{LC4}
\]
has dimension four at every center. Let \(g\) act on a variable of weight \(d\) by \(\zeta^d\), where \(\zeta^3=1\) and \(\zeta\ne1\). The fixed scheme is \(\operatorname{Spec}H_\xi\). At a closed fixed center \(a\), put
\[
\ell_a=\operatorname{length}(H_\xi)_a,\qquad
c_a=\operatorname{Tr}\!\left(g\mid
(A_\xi/(s_1,s_2,\theta_1,\theta_2))_a\right).
\tag{LC5}
\]
The [fixed-section trace theorem](cubic-fixed-section-obstruction.md) proves
\[
c_a\in\mathbb Z,\qquad
\sum_a c_a=\tau,\qquad
\#\{a:c_a\ne0\}=1+\operatorname{rank}\beta_\xi.
\tag{LC6}
\]

**Theorem.** If \(X_\xi\) is a local complete intersection at \(a\), then
\[
\boxed{c_a\in\{0,\ell_a,-\ell_a\}.}
\tag{LC7}
\]
If every fixed center with nonzero local trace is a local complete intersection, then
\[
\boxed{
|\tau|\le\sum_{c_a\ne0}\ell_a
\le\operatorname{length}H_\xi
\le1+\mu-s_\xi.
}
\tag{LC8}
\]
In particular,
\[
\boxed{|\tau|>\operatorname{length}H_\xi}
\quad\text{or the stronger sufficient inequality}\quad
\boxed{|\tau|>1+\mu-s_\xi}
\tag{LC9}
\]
forces a fixed center with nonzero local trace at which the actual fourfold is **not a local complete intersection**.

The relevant local rings of \(X_\xi\) are Gorenstein. A non-complete-intersection Gorenstein local ring has embedding codimension at least three. Thus (LC9) forces
\[
\boxed{\dim_{\mathbb C}T_aX_\xi\ge7}
\tag{LC10}
\]
at some fixed center. This is stronger than merely forcing an ambient singularity.

The theorem does not assert either inequality in (LC9) for every actual source. It also does not exclude non-complete-intersection singularities of a canonical Gorenstein extension.

## Inputs and references

The full source is pinned to commit
[8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds).
Its [weighted Francia strand](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-francia-top-resolution-strand.md)
supplies the fixed regular parameters, and the
[all-Chern Artin interface, equation (18)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/low-chern-quartic-ring-interface.md)
supplies the central Gorenstein quotient of socle degree six.

The preceding [complete cubic obstruction calculation](cubic-obstruction-kernel.md) supplies the exact integrated polynomial family. Sections 2–4 of the [fixed-section note](cubic-fixed-section-obstruction.md) prove its finite freeness over the four-parameter polynomial ring, the finite fixed scheme, and the globally perfect invariant pairing on the parameter quotient. Those are the specific inherited inputs used here.

For the basic algebra, see [Stacks, Section 15.31, Lemma 15.31.2](https://stacks.math.columbia.edu/tag/062D) for regular-sequence Koszul resolutions, [Lemma 10.104.2](https://stacks.math.columbia.edu/tag/02JN) for the dimension criterion in a Cohen–Macaulay local ring, [Section 47.21, Lemma 47.21.7](https://stacks.math.columbia.edu/tag/0DW6) for Gorenstein ascent through a regular element, and [Proposition 10.111.1](https://stacks.math.columbia.edu/tag/090U) for Auslander–Buchsbaum.
The codimension-two Gorenstein fact is also explicitly recalled at the start of
[J. Watanabe, *A Note on Gorenstein Rings of Embedding Codimension Three*, Nagoya Math. J. 50 (1973), 227–232](https://www.cambridge.org/core/journals/nagoya-mathematical-journal/article/note-on-gorenstein-rings-of-embedding-codimension-three/2358D766DFF4F850963B7D83E086B577).
The local character computation itself is given below.

## 1. An equivariant local complete-intersection presentation

Fix a center \(a\) and assume its local ring is a complete intersection. Complete the actual affine ambient space at this point:
\[
\widehat P_a=\mathbb C[[z_1,\ldots,z_{v_0},
x_1,\ldots,x_{v_1},y_1,\ldots,y_{v_2}]].
\tag{LC11}
\]
The \(z,x,y\) characters are respectively \(1,\zeta,\zeta^2\). In the actual global presentation the \(z\)'s are the cubic variables translated by their center values, the \(x\)'s have original weights one or four, and the \(y\)'s have weight two. A nonminimal ambient presentation is permitted.

The completed defining ideal is stable under \(g\). Its minimal generator space modulo the ambient maximal ideal is a finite-dimensional representation. Choose an eigenbasis and average lifts in the ideal. Nakayama gives a generating set of eigenvectors
\[
f_1,\ldots,f_c.
\]
Because the ideal is a complete intersection, these \(c\) minimal generators form a regular sequence. If \(e_j\) counts their \(\zeta^j\)-characters, then
\[
c=e_0+e_1+e_2,\qquad
v_0+v_1+v_2-c=4.
\tag{LC12}
\]

The actual parameters \(p=(s_1,s_2,\theta_1,\theta_2)\) lift to eigenvectors of \(\widehat P_a\), with characters \((\zeta,\zeta,\zeta^2,\zeta^2)\). They form a regular sequence on the local fourfold, and their quotient is the local Artin algebra \(Q_a\) occurring in (LC5). Thus
\[
(f_1,\ldots,f_c,p_1,\ldots,p_4)
\tag{LC13}
\]
is a regular sequence in \(\widehat P_a\), with quotient \(Q_a\). Completion does not change this finite-dimensional quotient or its trace.

Set all \(x\)'s and \(y\)'s to zero, and put
\[
S_0=\mathbb C[[z_1,\ldots,z_{v_0}]].
\]
A nontrivial-character series restricts to zero. Hence the fixed local algebra is
\[
(H_\xi)_a=S_0/(\bar f_1,\ldots,\bar f_{e_0}),
\tag{LC14}
\]
where only the invariant equations appear. This algebra is nonzero and finite. In particular the restricted ideal is maximal-ideal-primary and
\[
e_0\ge v_0.
\tag{LC15}
\]

## 2. The invariant Koszul Euler characteristic

Let
\[
\chi_0=\sum_j(-1)^j
\dim_{\mathbb C}H_j(K(\bar f_1,\ldots,\bar f_{e_0};S_0)).
\tag{LC16}
\]
All these homology groups have finite length, since their support lies in the finite zero set of the restricted ideal.

If \(e_0=v_0\), the restricted equations form a system of parameters of the regular local ring \(S_0\), hence a regular sequence. Thus
\[
\chi_0=\ell_a.
\tag{LC17}
\]

If \(e_0>v_0\), make an invertible constant linear change of these invariant generators so that the first \(v_0\) form a system of parameters. This choice is possible over the infinite field \(\mathbb C\): at each step avoid the finitely many associated primes of the preceding Cohen–Macaulay quotient; the original primary ideal is not contained in any positive-dimensional one. Complete the chosen independent rows to an invertible matrix. Such a change preserves the Koszul complex up to isomorphism.

The first \(v_0\) elements are regular. Their Koszul complex resolves a finite-length algebra \(D\); the remaining Koszul factors give a complex with terms
\[
D^{\binom{e_0-v_0}{j}}.
\]
Its alternating total vector-space dimension is
\[
\operatorname{length}D\,(1-1)^{e_0-v_0}=0.
\]
It equals the alternating dimension of its homology. Consequently
\[
\boxed{
\chi_0=
\begin{cases}
\ell_a,&e_0=v_0,\\
0,&e_0>v_0.
\end{cases}}
\tag{LC18}
\]
The argument includes \(v_0=0\): if there are excess invariant equations their restrictions at the origin are zero and the same exterior-complex cancellation applies.

## 3. Two computations of the same equivariant Tor groups

Resolve \(S_0=\widehat P_a/(x,y)\) by the Koszul complex on the nontrivial-character ambient variables, and tensor with \(Q_a\). All chain spaces are finite-dimensional. Taking the alternating character trace gives
\[
\sum_j(-1)^j\operatorname{Tr}
\bigl(g\mid\operatorname{Tor}^{\widehat P_a}_j(Q_a,S_0)\bigr)
=c_a(1-\zeta)^{v_1}(1-\zeta^2)^{v_2}.
\tag{LC19}
\]

Alternatively resolve \(Q_a\) by the regular-sequence Koszul complex (LC13) and tensor with \(S_0\). Every nontrivial-character equation and every actual parameter restricts to zero. The resulting complex is the invariant Koszul complex of Section 2 tensored with an exterior algebra whose characters consist of the \(e_1,e_2\) nontrivial equations and the four parameter characters. Its homology is finite-dimensional, and \(g\) is the identity on the invariant Koszul homology. Therefore the same equivariant Euler characteristic is
\[
\chi_0(1-\zeta)^{e_1+2}(1-\zeta^2)^{e_2+2}.
\tag{LC20}
\]
Only finite-dimensional homology traces are used in this second computation; no trace on an infinite-dimensional power-series module is taken.

Equating (LC19) and (LC20) proves the exact local formula
\[
\boxed{
c_a=\chi_0
(1-\zeta)^{e_1+2-v_1}
(1-\zeta^2)^{e_2+2-v_2}.
}
\tag{LC21}
\]
The negative exponents, when present, are harmless: both complex numbers being inverted are nonzero.

If \(e_0>v_0\), (LC18) gives \(c_a=0\). If \(e_0=v_0\), (LC12) shows that the two exponents in (LC21) sum to zero. Because \(|1-\zeta|=|1-\zeta^2|=\sqrt3\), it follows that
\[
|c_a|=\ell_a.
\tag{LC22}
\]
The actual invariant pairing already proves \(c_a\in\mathbb Z\), so (LC22) leaves only \(c_a=\pm\ell_a\), proving (LC7).

More explicitly, set \(A=e_1+2-v_1\). Since
\[
\frac{1-\zeta}{1-\zeta^2}=-\zeta,
\]
the nonzero case reads \(c_a=\ell_a(-\zeta)^A\). Integrality forces \(A\equiv0\pmod3\), and the sign is \((-1)^{A/3}\). Thus a negative trace is not excluded at a singular complete intersection. For a smooth center, choose a minimal four-variable presentation with no equations and \(v_0=0\); the formula reduces to \(v_1=v_2=2\) and \(c_a=1\), agreeing with the preceding theorem.

In addition, a complete-intersection center with nonzero trace has \(e_0=v_0\), so its fixed local algebra (LC14) is itself a zero-dimensional complete intersection.

## 4. Global consequence and the reduced-center refinement

Sum (LC7) over the nonzero-trace centers. Under the hypothesis of (LC8),
\[
|\tau|=\left|\sum_a c_a\right|
\le\sum_{c_a\ne0}|c_a|
=\sum_{c_a\ne0}\ell_a
\le\operatorname{length}H_\xi.
\]
This proves (LC8) and the asserted non-complete-intersection conclusion of (LC9).

If \(H_\xi\) is reduced and every nonzero-trace center is a local complete intersection on \(X_\xi\), then each nonzero \(c_a\) is \(1\) or \(-1\). Combining with (LC6), put \(k=1+\operatorname{rank}\beta_\xi\) to get the additional necessary conditions
\[
\boxed{|\tau|\le k,\qquad \tau\equiv k\pmod2.}
\tag{LC23}
\]
Failure of either condition in this reduced-center case forces a non-complete-intersection center with nonzero trace. Reducedness of the fixed scheme alone does not imply ambient smoothness or the complete-intersection property.

## 5. Why the forced center has tangent dimension at least seven

The perfect multiplication pairing on the local parameter quotient \(Q_a\) makes it an Artin Gorenstein algebra: it identifies \(Q_a\) with its vector-space dual as a \(Q_a\)-module. The four actual parameters are a regular sequence in \(\mathcal O_{X_\xi,a}\). Gorenstein ascent along that sequence therefore makes \(\mathcal O_{X_\xi,a}\) Gorenstein.

For clarity, the low-codimension fact can be seen from a minimal power-series presentation \(T\to\widehat{\mathcal O}_{X_\xi,a}\), with \(T\) regular of dimension \(e=\dim T_aX_\xi\). The quotient is Cohen–Macaulay of dimension four. Auslander–Buchsbaum gives projective dimension \(e-4\). Its last minimal free-resolution rank is one because the quotient is Gorenstein (dually, its canonical module is free of rank one). In codimension one the ideal is principal. In codimension two, the minimal resolution has ranks
\[
0\longrightarrow T
\longrightarrow T^{\,2}
\longrightarrow T
\longrightarrow\widehat{\mathcal O}_{X_\xi,a}
\longrightarrow0:
\]
the middle rank is two by the alternating rank identity. The defining ideal then has two generators and height two, hence is a regular-sequence ideal. Codimension zero is the regular case. These are precisely the cases \(e\le6\).

Consequently a non-complete-intersection Gorenstein four-dimensional local ring must have \(e\ge7\), which proves (LC10).

Let \(N\) be the number of variables in the actual global \(P\), and let
\[
J_\xi(a)=
\left(\frac{\partial(F_i+u_i+v_i)}{\partial x_j}\right)_
{x_{\mathrm{wt}\,1}=x_{\mathrm{wt}\,2}=x_{\mathrm{wt}\,4}=0,\ z=a}.
\tag{LC24}
\]
At an integrated center, its tangent dimension is \(N-\operatorname{rank}J_\xi(a)\). Thus (LC9) implies the existence of a center satisfying
\[
\operatorname{rank}J_\xi(a)\le N-7.
\tag{LC25}
\]

## 6. A stronger finite Jacobian certificate

For a primary-zero candidate, both \(H_\xi\) and the polynomial matrix (LC24) are defined without assuming integration. Suppose the computable length inequality
\[
|\tau|>\operatorname{length}H_\xi
\tag{LC26}
\]
holds; the presentation-level bound \(|\tau|>1+\mu-s_\xi\) suffices. When \(N\ge7\), let \(D^{(6)}_\xi\) be the ideal of all \((N-6)\)-minors of \(J_\xi(a)\). Then
\[
\boxed{
1\in(\Psi(\xi,a))+D^{(6)}_\xi
\quad\Longrightarrow\quad
\xi\text{ does not integrate}.
}
\tag{LC27}
\]
Indeed, assuming integration gives a center with (LC25), at which all these minors and all center equations vanish, contradicting the unit ideal.

When \(N\le6\), (LC26) itself excludes integration: every center would have embedding dimension at most six, contradicting (LC10). There is no need to define minors of negative size. If \(H_\xi=0\), the earlier empty-center criterion already excludes integration.

The analogous conclusion under the reduced-center parity or size failure in (LC23) is valid by the same argument. These are finite matrix certificates for specified actual candidates, and can be checked by explicit ideal membership. They differ from a generic Jacobian smoothness test: the length inequality forces embedding dimension at least seven, so the smaller \((N-6)\)-minors suffice, whereas an unspecified singular point would only force the \((N-4)\)-minors to vanish.

All uses of the actual affine fiber's dimension, Gorenstein property and parameter regularity occur inside the assumption that \(\xi\) is integrated. A candidate polynomial fiber is not presumed flat merely because its equations have the correct weights.

## Remaining scope

The new bound permits singular local complete intersections; it does not silently substitute smoothness for that larger class. It also explicitly allows zero and negative local traces. Those possibilities are why the absolute value and local scheme lengths occur in (LC8).

The calculation supplies a sharper target for an obstruction argument: either compute a violating trace/length/rank certificate, or understand the necessary non-complete-intersection fixed center. The current source hypotheses do not rule out the latter and do not guarantee (LC26). No actual violating source candidate, nonzero integrable direction, absolute selector-volume bound, or unrestricted Hodge bound is established here.

