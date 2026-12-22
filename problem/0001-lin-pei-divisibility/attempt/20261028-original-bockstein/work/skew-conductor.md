# The original skew conductor and the redundant quadratic cap test

Research date: 2026-10-29 UTC. Reference snapshot: `TheorySwampland/lin-pei-divisibility@edd7239f8a61783a03d6cfcba003655f43e8bae1`.

On the actual physically skew creator-kernel domain, the previously separate quadratic cap congruence follows from the linear congruence. This does not require a perfect physical Gram lattice or a primal wedge presentation of the kernel. The key fact is that the ordinary trace pairing of two integral physically skew endomorphisms is always even over a dyadic DVR. A proof on the original lattice also identifies precisely the conductor that remains when one tries to test the linear congruence using only skew pairings.

The full source and its original physical normalization are retained. The resulting criterion concerns the cap of the specified complete creator-kernel packet. It does not prove that the linear congruence holds for every VOA, supply the whole incoming current map, or settle the separate selected full-creator defect.

## The actual domain and full physical cap

Let \(R\) be the original characteristic-zero dyadic DVR, \(K\) its fraction field, and \(\pi\) a uniformizer. Write \(e=v_\pi(2)\). Use the original critical lattice
\[
P=S_n,\qquad E=\operatorname{End}_R(P),
\]
with its original integral symmetric nondegenerate physical form \(B_P\). Nondegeneracy means nondegeneracy over \(K\); no unimodularity is assumed. For a chosen original integral basis, write its Gram matrix as \(G\) and use the physical adjoint
\[
X^\star=G^{-1}X^{\mathsf t}G.
\]
Define the full integral physically skew lattice
\[
\mathfrak o(P)=\{Y\in E:Y^\star=-Y\}
=E\cap\mathfrak o(P_K),
\tag{S1}
\]
and the actual skew creator-kernel domain
\[
\mathfrak k=\mathfrak o(P)\cap\ker\Phi.
\tag{S2}
\]
Here \(\Phi\) is the complete original weight-two OPE adjoint. Thus \(Y\in\mathfrak k\) is an actual original endomorphism, not an abstract matrix chosen to test a quadratic form. Its original creator \(h_Y\) and full exterior contact are retained.

The full original Gram contraction is
\[
\mathsf K(X)=\sum_a\rho(e_a)X\rho(e^a),
\qquad \rho(a)=a_1|_P,
\tag{S3}
\]
where \(e_a,e^a\) are the original weight-two physical dual frames. Their denominators remain in (S3). The complete adjoint calculation, including the positive-\(L_1\) coordinate correction, proves
\[
\mathsf K(X)^\star=\mathsf K(X^\star).
\tag{S4}
\]
For the actual skew domain, \(\operatorname{Tr}Y=0\) and the full lower-vacuum contraction \(\mathsf d_n(Y)=0\). These are the exact source statements of [full-exchange-cap-defect.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/full-exchange-cap-defect.md), equations (17), (21), and (23)–(25).

Put
\[
A_Y=Y-\mathsf K(Y)\in\mathfrak o(P_K).
\tag{S5}
\]
The complete original creator-kernel contact \(\mathcal L(X,Y)\), with every shared-vacuum and half-dual term retained, has exact cap defect
\[
\boxed{
\delta_{22}\mathcal L(X,Y)
=2\operatorname{Tr}(XA_Y)+\operatorname{Tr}(YA_Y),
\qquad X\in E.
}
\tag{S6}
\]
The reference criterion required both \(A_Y\in2E\) and \(\operatorname{Tr}(YA_Y)\in4R\). The following original-lattice argument proves that the second condition is redundant for \(Y\in\mathfrak k\).

## An integral orthogonal decomposition of the original lattice

Every nondegenerate integral symmetric matrix over a DVR admits an integral orthogonal decomposition into blocks
\[
P=\mathop{\perp}_iP_i,
\qquad G_i=\pi^{a_i}U_i,
\qquad r_i=\operatorname{rank}P_i\in\{1,2\},
\qquad U_i\in\operatorname{GL}_{r_i}(R)
\text{ symmetric}.
\tag{S7}
\]
The basis changes lie in \(\operatorname{GL}_R(P)\). This is a decomposition of the original form, not a rescaling or replacement of that form.

Here is a proof that requires neither completeness nor a classification theorem. Choose an entry of the Gram matrix with minimum valuation \(a\). If a diagonal entry has that valuation, its rank-one block is \(\pi^a\) times a unit. Every cross entry is divisible by \(\pi^a\), so its orthogonal projection coefficients lie in \(R\); an integral basis change splits it off. If no diagonal entry has the minimum valuation, choose an off-diagonal entry of valuation \(a\). The corresponding rank-two block, divided only for this matrix calculation by \(\pi^a\), has unit off-diagonal entry and both diagonal entries in \(\pi R\). Its determinant is a unit. Again its inverse times every cross column is integral, so it splits off by an integral basis change. Induction on the remaining rank proves (S7).

The factors \(\pi^{a_i}\) in (S7) remain in the original block forms and in every cross-block adjoint relation. No inverse physical Gram matrix has been declared integral.

## Evenness of the trace on the full skew lattice

**Original skew trace lemma.** For every
\(Y,Z\in\mathfrak o(P)\),
\[
\boxed{\operatorname{Tr}_P(YZ)\in2R.}
\tag{S8}
\]

First consider a diagonal block of (S7). The original skew equations imply
\[
U_iY_{ii}\text{ and }U_iZ_{ii}
\quad\text{are alternating integral matrices}.
\]
In characteristic zero, a skew-symmetric matrix has zero diagonal even though two need not be a unit. Set
\[
C_i=U_i^{-1}(U_iY_{ii})U_i^{-1},
\qquad D_i=U_iZ_{ii}.
\]
Both are integral alternating matrices: \(U_i^{-1}\) is integral and symmetric. The trace of a product of alternating matrices is twice an integral sum over off-diagonal pairs. Therefore
\[
\operatorname{Tr}(Y_{ii}Z_{ii})
=\operatorname{Tr}(C_iD_i)\in2R.
\tag{S9}
\]

For two distinct blocks, the original adjoint relations give
\[
Y_{ji}=-G_j^{-1}Y_{ij}^{\mathsf t}G_i,
\qquad
Z_{ji}=-G_j^{-1}Z_{ij}^{\mathsf t}G_i.
\]
Taking a transpose and using rectangular trace cyclicity proves the exact equality
\[
\operatorname{Tr}(Y_{ij}Z_{ji})
=\operatorname{Tr}(Y_{ji}Z_{ij}).
\tag{S10}
\]
Each of these two traces is integral because the actual blocks of \(Y\) and \(Z\) are integral. Their sum is therefore in \(2R\). Summing (S9) and (S10) over the original block decomposition proves (S8).

In particular
\[
\boxed{
b_{\mathrm{sk}}(Y,Z)=-\frac12\operatorname{Tr}(YZ)
}
\tag{S11}
\]
is an actual integral symmetric bilinear form on \(\mathfrak o(P)\). The half in (S11) is justified by the original-lattice proof (S8); it is not division of a torsion value or a rescaling of the physical cap. Over \(K\), this bilinear form is nondegenerate on the orthogonal Lie algebra.

## The quadratic cap condition follows from the linear one

The lattice \(\mathfrak o(P)\) is saturated in \(E\): if a nonzero scalar multiple of an integral endomorphism satisfies the original skew equation, the endomorphism itself does, because the matrix target is torsion-free. Thus
\[
2E\cap\mathfrak o(P_K)=2\mathfrak o(P).
\tag{S12}
\]

Suppose \(A_Y\in2E\). By (S4)–(S5) and (S12), there is an actual
\[
Z_Y=A_Y/2\in\mathfrak o(P).
\]
Applying (S8) to \(Y,Z_Y\) gives
\[
\boxed{
\operatorname{Tr}(YA_Y)
=2\operatorname{Tr}(YZ_Y)\in4R.
}
\tag{S13}
\]

Consequently the full cap criterion on the actual skew domain reduces to
\[
\boxed{
\delta_{22}\mathcal L(X,Y)\in4R
\text{ for all }X\in E
\quad\Longleftrightarrow\quad
\mathsf K(Y)-Y\in2E,
\qquad Y\in\mathfrak k.
}
\tag{S14}
\]

For necessity, subtract the value at \(X=0\) from every value in (S6). The perfect *ordinary matrix trace* pairing on \(E\) gives \(A_Y\in2E\). This is not a perfect physical Gram assumption. Sufficiency follows from (S13).

There is an explicit integral expression for the whole defect when the criterion holds:
\[
\boxed{
\delta_{22}\mathcal L(X,Y)
=4\left(\operatorname{Tr}(XZ_Y)-b_{\mathrm{sk}}(Y,Z_Y)\right).
}
\tag{S15}
\]
It certifies the sharp original \(4R\) cap landing for these complete creator faces. Every full field and current correction in \(\mathcal L\) remains in the source. A cap certificate by itself does not construct the unspecified higher current and merge maps.

## The primal wedge is not the full skew lattice

The original form defines the integral primal wedge map
\[
\iota:\Lambda^2P\longrightarrow\mathfrak o(P),
\qquad
\iota(u\wedge v)(w)=uB_P(v,w)-vB_P(u,w).
\tag{S16}
\]
Its rational extension is an isomorphism. Define the actual fractional bivector lattice
\[
\mathscr L_P=\iota_K^{-1}\mathfrak o(P)
\subset\Lambda^2P_K.
\tag{S17}
\]
This lattice retains the original endomorphism-integrality condition. In general it is larger than \(\Lambda^2P\); it is not permissible to replace it by that primal wedge.

For decomposable bivectors a direct original pairing calculation gives
\[
\begin{aligned}
b_{\mathrm{sk}}\bigl(\iota(u\wedge v),\iota(x\wedge y)\bigr)
={}&B_P(u,x)B_P(v,y)\\
&-B_P(u,y)B_P(v,x).
\end{aligned}
\tag{S18}
\]
Thus (S8) says that the original determinant pairing \(B_P^{\wedge2}\) is integral on the full fractional lattice \(\mathscr L_P\). The proof did not assume its vectors were primal.

The refined seed in the reference satisfies \(B_P(P,P)\subset12R\), hence
\[
\iota(\Lambda^2P)\subset12E.
\]
The reference's actual primitive skew creator-kernel \(Y\), when used, cannot lie in this primal wedge image. It is precisely such a direction for which replacing the original conductor by a primal exterior lattice would lose the source. Equations (S8) and (S14) cover it without that replacement.

The same original block decomposition computes this saturation defect exactly:
\[
\boxed{
\frac{\mathfrak o(P)}{\iota(\Lambda^2P)}
\cong
\bigoplus_{i:\,r_i=2}R/\pi^{a_i}R
\ \oplus\!
\bigoplus_{i<j}
\left(R/\pi^{\min(a_i,a_j)}R\right)^{r_ir_j}.
}
\tag{S18a}
\]
For a rank-two diagonal block, the image of its primal wedge basis is
\(\pi^{a_i}\det(U_i)\) times the skew generator \(U_i^{-1}J\) used below; the determinant is a unit. For a cross pair with \(a_i\le a_j\), the free integral skew coordinate \(Y_{ji}\) of a primal bivector ranges over \(\pi^{a_i}\operatorname{Mat}_{r_j\times r_i}(R)\), after a unimodular Gram-coordinate change. Distinct block pairs are independent. These statements prove (S18a) and retain every original Gram scale. In particular this quotient is not removed by declaring the skew kernel to have a primal exterior representative.

## The exact remaining half-trace conductor

The integral form (S11) need not be unimodular. Its conductor can be computed exactly from the same original decomposition (S7).

A rank-one diagonal block contributes no skew endomorphism. On a rank-two block, put
\[
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
Its skew lattice is generated by \(U_i^{-1}J\), and
\[
b_{\mathrm{sk}}(U_i^{-1}J,U_i^{-1}J)
=(\det U_i)^{-1}\in R^\times.
\tag{S19}
\]
So every diagonal skew component is unimodular for (S11).

For two blocks, order their scales so that \(a_i\le a_j\), and put \(g_{ij}=a_j-a_i\). An integral skew endomorphism supported on that block pair is parameterized by the original integral matrix \(C=Y_{ji}\), with
\[
Y_{ij}=-\pi^{g_{ij}}U_i^{-1}C^{\mathsf t}U_j.
\tag{S20}
\]
For another such matrix \(D=Z_{ji}\), the original half-trace pairing is
\[
\boxed{
b_{\mathrm{sk}}(Y,Z)
=\pi^{g_{ij}}
\operatorname{Tr}(U_i^{-1}C^{\mathsf t}U_jD).
}
\tag{S21}
\]
The last trace pairing on \(\operatorname{Mat}_{r_j\times r_i}(R)\) is unimodular, because both \(U_i\) and \(U_j\) are. Distinct unordered block pairs and the diagonal blocks are orthogonal for the ordinary trace. Therefore, writing
\[
\mathfrak o(P)^\#
=\{Z\in\mathfrak o(P_K):
b_{\mathrm{sk}}(Z,\mathfrak o(P))\subset R\},
\]
one obtains the exact module isomorphism
\[
\boxed{
\mathfrak o(P)^\#/\mathfrak o(P)
\cong
\bigoplus_{i<j}
\left(R/\pi^{|a_i-a_j|}R\right)^{r_ir_j}.
}
\tag{S22}
\]
Terms of exponent zero are zero. Formula (S22) records the differences of the original Gram scales; a common scale has not been canceled from any physical evaluation. It shows why the full skew lattice can have a nontrivial dual conductor even though its trace pairing is always even.

## What remains invisible to an insufficient skew test

The exact linear landing condition is
\[
\boxed{
A_Y\in2\mathfrak o(P)
\quad\Longleftrightarrow\quad
b_{\mathrm{sk}}(A_Y,\mathfrak o(P)^\#)\subset2R.
}
\tag{S23}
\]
This is the double-dual characterization of the original finite lattice. It uses the *actual dual conductor* from (S22).

Testing only against \(\mathfrak o(P)\) is weaker. Even after \(A_Y\) is known to be integral, the undetected class can lie in
\[
\frac{\mathfrak o(P)\cap2\mathfrak o(P)^\#}{2\mathfrak o(P)}.
\]
Equations (S19)–(S21) compute this residual exactly:
\[
\boxed{
\frac{\mathfrak o(P)\cap2\mathfrak o(P)^\#}{2\mathfrak o(P)}
\cong
\bigoplus_{i<j}
\left(R/\pi^{\min(|a_i-a_j|,e)}R\right)^{r_ir_j}.
}
\tag{S24}
\]
Indeed, on a cross component with pairing scale \(\pi^g\), its dual is \(\pi^{-g}\) times the component. Intersecting \(2\pi^{-g}R\) with \(R\), then quotienting by \(2R\), gives \(R/\pi^{\min(g,e)}R\). The rank-two diagonal pieces have no residual.

Thus the quadratic condition has disappeared on the actual skew domain, but the fractional and linear parity obstruction has not. The original physically determined obstruction is the linear map
\[
\boxed{
\mathfrak k\longrightarrow
\mathfrak o(P_K)/2\mathfrak o(P),
\qquad Y\longmapsto Y-\mathsf K(Y).
}
\tag{S25}
\]
Its image in \(\mathfrak o(P_K)/\mathfrak o(P)\) first detects failure of integral landing caused by the full weight-two inverse Gram contraction. After that image vanishes, its remaining class in \(\mathfrak o(P)/2\mathfrak o(P)\) is the exact parity obstruction. Formula (S24) states precisely what an integral-skew-only half-trace check could miss.

In particular arbitrary original decorations \(X\in E\) in (S6) cannot simply be restricted to skew decorations. Doing so changes the source test. Nor can one take a half of \(X-X^\star\): the physical adjoint need not preserve \(E\), and the required half need not be integral. The original matrix-decorated source or the exact dual test (S23) retains this information.

## Result boundary

For the verified original physically skew creator-kernel domain, the complete cap criterion is now the single condition (S14), with explicit integral defect (S15). The redundancy of the quadratic trace condition holds on the whole original skew endomorphism lattice, including directions outside the primal wedge and without perfect Gram assumptions.

For a general non-skew creator-kernel element, \(\mathsf d_n(Y)I\) may be present and \(A_Y^{\mathrm{full}}\) need not be skew. The argument does not remove the quadratic condition there. The original selected full creator \(G\) also retains its separate condition \(C_\Phi-3s\in4R\). No universal proof of (S25) vanishing, no complete incoming field/current construction, no universal \(\mathcal T_2\)-integrality, and no Lin–Pei divisibility theorem is claimed.
