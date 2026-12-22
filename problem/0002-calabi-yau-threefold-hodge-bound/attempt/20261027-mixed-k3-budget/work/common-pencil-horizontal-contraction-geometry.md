# Horizontal boundary contractions and the common pencil

Date: 2026-10-28, Asia/Shanghai. Status: new geometric reductions and explicit conic-cap examples. The examples concern actual individual Mori conic endpoints and marked boundary morphisms; they are not constructions of a complete polarized semistable path or counterexamples to a Calabi–Yau Hodge bound. Imported source statements retain their pending independent review status.

## Results and scope

Let a group \(G\subset\operatorname{Aut}(S)\) preserve a primitive nef class \(F\ne0\), \(F^2=0\), on a smooth projective complex K3 surface. In the actual two-cap setting, \(G=\langle\sigma_1,\sigma_2\rangle\), and each boundary morphism has the factorization
\[
h_i:S\xrightarrow{\pi_i}\overline B_i=S/\langle\sigma_i\rangle
\xrightarrow{g_i}B_i.
\tag{HG1}
\]
Here \(\pi_i\) is finite of degree two and \(g_i\) is birational. The main conclusions are:

1. The invariant quotient of the original pencil descends through \(g_i\) **if and only if every \(h_i\)-exceptional curve is \(F\)-vertical**.
2. A horizontal curve with finite \(G\)-orbit forces \(G\) itself to be finite. Thus the finite negative-definite orbit theorem already covers a finite full exceptional orbit containing horizontal curves, provided its negative definiteness is verified.
3. Orthogonal projection of \(F\) away from a negative-definite root configuration containing a horizontal component is nef and big, with explicitly positive square. It does not preserve the square-zero pencil class.
4. Smooth actual conic caps can have horizontal boundary-exceptional curves. An explicit \((2,3)\) K3 in \(\mathbb P^1\times\mathbb P^2\) has nine such sections, with full exceptional trace correction \(D=2E\) and \(FD=18\).
5. Even with the same deck involution on both marked boundary maps, hence a group of order two, two individually negative-definite exceptional configurations can have a union with a positive direction. A common pencil and finiteness of \(G\) alone do not imply the full-orbit negative-definiteness hypothesis.
6. For another fixed primitive pencil on this same K3, the fiber degree of an actual marked single-cap exceptional root is unbounded under those translations. Thus the remaining horizontal-degree parameter cannot be bounded from individual cap geometry and an arbitrarily specified preserved pencil alone.

No uniform bound for the general horizontal-exceptional branch is proved here.

## 1. Two different factorizations must not be interchanged

The pinned [conic-base source, (CB2)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md) begins with the Stein factorization
\[
S\longrightarrow Y_i\longrightarrow B_i,
\tag{HG2}
\]
where the first map contracts an ADE configuration and the second map is finite of degree two. The deck involution lifts to \(S\). Its smooth rational quotient gives the different factorization (HG1), proved in [orbit-root-discriminant-budget.md, (O6)–(O9)](orbit-root-discriminant-budget.md). In (HG1), it is the **first** map that is finite of degree two; the **second** map is birational.

In particular, the statement that \(h_i\) is generically of degree two does not assert that it is finite. Its exceptional configuration is
\[
E_i=(\pi_i^{-1}\operatorname{Exc}(g_i))_{\rm red}.
\tag{HG3}
\]
It may include curves not contracted by the boundary resolution \(\mu_i:S\to T_i\). Such a curve maps to a curve component of a conic fiber on the actual terminal threefold. The source normal inequality \(n_iC\ge0\) applies to it, but that inequality says nothing by itself about its degree \(FC\) in an independently preserved pencil.

## 2. An exact criterion for descent of the old pencil

Write \(p:S\to\mathbb P^1\) for the genus-one pencil. For one involution \(\sigma\), let
\[
q:\mathbb P^1\longrightarrow\mathbb P^1/\langle\sigma_{\rm base}\rangle
\]
be the quotient of its base action, of degree \(a\in\{1,2\}\). The composite \(q p\) is invariant and descends through the finite quotient to a morphism
\[
\overline p:\overline B\longrightarrow\mathbb P^1.
\]
For a general fiber \(\overline G\) of \(\overline p\),
\[
\pi^*\overline G\sim aF.
\tag{HG4}
\]

**Proposition.** The morphism \(\overline p\) descends through \(g:\overline B\to B\) if and only if every curve in \(E\) is \(F\)-vertical.

**Proof.** If it descends, the pullback under \(h\) of a general fiber downstairs has degree zero on every \(h\)-exceptional curve. Equation (HG4) makes its class \(aF\), so \(FC=0\) on every such curve.

Conversely, suppose every such \(C\) is vertical. By the finite projection formula and (HG4), every \(g\)-exceptional curve is vertical for \(\overline p\). The fibers of the proper birational morphism \(g\) are connected because \(B\) is normal. Thus \(\overline p\) is constant on each exceptional fiber. The reduced graph image in \(B\times\mathbb P^1\) has a proper quasi-finite birational projection to \(B\). This projection is finite and is an isomorphism by normality of \(B\), proving the required descent. \(\square\)

This proves that the vertical hypothesis in the previous descent argument is exact for the **given** pencil. Contracting a horizontal curve cannot be followed by declaring that its original fiber class descends. A different pencil would require a new argument.

## 3. Orthogonal projection turns the pencil into a big class

Let \(\mathcal E=C_1+\cdots+C_k\) be any negative-definite configuration of smooth rational roots on \(S\). Write
\[
M=-(C_iC_j)_{ij},\qquad
f=(FC_1,\ldots,FC_k)^{\mathsf T},\qquad
\alpha=M^{-1}f.
\tag{HG5}
\]
The matrix \(M\) is a block sum of ADE Cartan matrices. Its inverse has nonnegative entries, and \(f\ge0\), so \(\alpha\ge0\). Define
\[
F_{\mathcal E}=F+\sum_j\alpha_jC_j.
\tag{HG6}
\]
Then
\[
\boxed{
F_{\mathcal E}C_j=0,\qquad
F_{\mathcal E}\text{ is nef},\qquad
F_{\mathcal E}^2=f^{\mathsf T}M^{-1}f.
}
\tag{HG7}
\]
Indeed, orthogonality is the defining linear system. On any prime curve outside the configuration, every added intersection is nonnegative, so nefness follows from nefness of \(F\). Expanding the square gives
\[
0+2\alpha^{\mathsf T}f-\alpha^{\mathsf T}M\alpha
=f^{\mathsf T}M^{-1}f.
\]

Consequently \(F_{\mathcal E}\) is nef and big whenever \(\mathcal E\) contains a horizontal component. It descends as a rational numerical divisor class to the Du Val contraction of \(\mathcal E\), but it is then a positive-square class. The original \(F\) itself descends only when \(f=0\).

If a group preserves \(F\) and permutes \(\mathcal E\), uniqueness of this orthogonal projection makes \(F_{\mathcal E}\) invariant. This is a valid passage to an invariant big class; it is not a construction of a new genus-one pencil. Its square and its coefficients depend on the horizontal degrees in \(f\), for which the negative-definite rank bound alone supplies no bound.

## 4. A finite horizontal orbit forces a finite group

**Proposition.** If \(G\) preserves \(F\) and one horizontal prime curve has a finite \(G\)-orbit, then \(G\) is finite.

**Proof.** Let \(Z\) be the reduced sum of the finitely many curves in that orbit. Its class is \(G\)-invariant and \(FZ>0\). For a sufficiently large positive integer \(N\), the invariant integral class
\[
x=Z+NF
\]
has
\[
x^2=Z^2+2N(FZ)>0.
\tag{HG8}
\]
The orthogonal complement of \(x\) in the real Néron–Severi space is negative definite. Hence its stabilizer in the real orthogonal group is compact. The integral orthogonal group of the Néron–Severi lattice is discrete and closed, so the subgroup fixing \(x\) is finite. It follows that the image of \(G\) on \(\operatorname{NS}(S)\) is finite.

The kernel of \(\operatorname{Aut}(S)\to O(\operatorname{NS}(S))\) is finite as well. It fixes an ample line bundle because \(\operatorname{Pic}(S)=\operatorname{NS}(S)\). The automorphism group preserving a polarization is an algebraic subgroup of a projective linear group, and its tangent space is contained in \(H^0(S,T_S)=0\). The last vanishing follows from the holomorphic symplectic form and \(H^0(S,\Omega_S^1)=0\). This polarized automorphism group is therefore zero-dimensional and finite. The kernel and image bounds prove that \(G\) is finite. \(\square\)

Two consequences make the possible combination of the earlier routes precise.

- If \(G\) is infinite, **every** horizontal curve has infinite orbit. Thus there is no finite invariant horizontal root configuration available for a simultaneous contraction.
- If the full exceptional orbit is finite, contains a horizontal component, and has negative-definite intersection matrix, finiteness of \(G\) is automatic. The [orbit-root theorem](orbit-root-discriminant-budget.md) and its [terminal topology continuation](conic-discriminant-root-topology.md) then apply directly. Preserving a pencil through that contraction is unnecessary.

The negative-definite hypothesis still concerns the **full** orbit of both exceptional loci. Contracting only a negative-definite subset of horizontal roots does not prove that the remaining roots admit the same reduction. If the finite full orbit is instead singular negative semidefinite, the existing kernel-vector construction produces a possibly different invariant pencil, as explained in [common-pencil-vertical-contractions-all-actions.md](common-pencil-vertical-contractions-all-actions.md).

## 5. A smooth actual conic cap with nine horizontal exceptional sections

Choose smooth plane cubics \(A,C\) meeting transversely at nine distinct points \(p_1,\ldots,p_9\), and set
\[
W=\mathbb P^1_{[x:y]}\times\mathbb P^2,
\qquad
S=\{x^2A+y^2C=0\}\subset W.
\tag{HG9}
\]
The hypersurface \(S\) is smooth. At \(x=0\) or \(y=0\), this follows from smoothness of \(C\) or \(A\). Away from those loci, differentiation in the \(\mathbb P^1\) direction is nonzero unless \(A=C=0\); at a base point, independence of \(dA,dC\) makes \(x^2dA+y^2dC\ne0\). Adjunction gives \(K_S=0\), and the hypersurface sequence gives \(H^1(S,\mathcal O_S)=0\). Thus \(S\) is a K3.

Projection \(f:W\to\mathbb P^2\) is a smooth Mori conic fibration. Its anticanonical divisor is \(S\), and the boundary map
\[
h=f|_S:S\longrightarrow\mathbb P^2
\]
is generically of degree two. Its exceptional curves are precisely
\[
C_j=\mathbb P^1\times\{p_j\}\subset S,
\qquad j=1,\ldots,9.
\tag{HG10}
\]
They are disjoint smooth rational \((-2)\)-curves. The other projection \(p:S\to\mathbb P^1\) is a genus-one pencil; if \(F\) is its fiber class, then
\[
FC_j=1.
\tag{HG11}
\]
In particular \(F\) is primitive and every boundary-exceptional curve is horizontal.

The deck involution is
\[
\sigma([x:y],z)=([-x:y],z).
\tag{HG12}
\]
It preserves the pencil and acts nontrivially on its base. Its fixed locus consists of the two smooth elliptic fibers \(x=0\) and \(y=0\). The quotient is
\[
\overline B=\operatorname{Bl}_{p_1,\ldots,p_9}\mathbb P^2.
\tag{HG13}
\]
Indeed, \(\overline B\) is the graph of the resolved cubic pencil, and \(S\) is its base change by \([x:y]\mapsto[x^2:y^2]\). Thus \(\pi:S\to\overline B\) is the finite double quotient, while \(g:\overline B\to\mathbb P^2\) blows down its nine exceptional sections. This is exactly factorization (HG1).

Let \(H=h^*\mathcal O_{\mathbb P^2}(1)\), \(n=S|_S\), \(R\) be the reduced ramification divisor, and \(E=\sum_jC_j\). Direct intersection and the resolved-pencil relation give
\[
\begin{gathered}
F^2=0,\qquad H^2=2,\qquad FH=3,\\
n=2F+3H,\qquad R=2F,\qquad E=3H-2F.
\end{gathered}
\tag{HG14}
\]
For the last relation, a fiber on \(\overline B\) has class \(3\overline H-\sum_j\overline E_j\), whose pullback is \(2F\); also \(\pi^*\overline E_j=C_j\).

The conic discriminant \(\Delta\) is empty. Since both \(F,H\) are invariant, the actual full trace correction is therefore
\[
\boxed{
n+\sigma^*n=4R+D,
\qquad D=6H-4F=2E,
\qquad FD=18,
\qquad Fn=9.
}
\tag{HG15}
\]
Also \(nC_j=2\), so the source inequality on exceptional roots is satisfied strictly. Here \(\mu=\mathrm{id}_S\): these curves are contracted by the boundary map to the conic base, not by the resolution of a singular boundary.

This is an actual smooth rationally connected cap. It can already be selected as a conic endpoint by a scaling polarization \(-K_W+\epsilon f^*\mathcal O(1)\), \(\epsilon>0\): at the final nef wall the supporting divisor is \(\epsilon f^*\mathcal O(1)\), whose zero curves are exactly the conic fibers. The example does not require a hypothetical singular terminal model.

It shows concretely why a nontrivial pencil-base action does **not** force \(Fn=0\) when horizontal exceptional curves are present. The missing contribution is precisely \(FD/2=9\). In this example, (HG6) gives
\[
F_E=F+\tfrac12E=\tfrac32H,
\qquad F_E^2=\tfrac92,
\tag{HG16}
\]
so the natural projected class is visibly big.

## 6. Finite group and common pencil do not force a negative full orbit

The preceding example also supplies an obstruction to an automatic combination of the two existing methods. Choose the cubic pencil generally enough that all its fibers on \(\overline B\) are irreducible. Take two of its exceptional sections as zero section \(O\) and section \(P\). They are disjoint. The height formula on the rational elliptic surface, with no reducible-fiber corrections, gives
\[
\langle P,P\rangle=2+2(P\cdot O)=2,
\qquad
(nP)\cdot O=n^2-1.
\tag{HG17}
\]
In particular \(P\) is nontorsion. Translation by \(nP\) is an automorphism \(t_n\) of \(\overline B\) preserving its elliptic fibration. It lifts under the quadratic base change to an automorphism \(\widetilde t_n\) of \(S\), which preserves \(F\) and commutes with \(\sigma\).

For these standard elliptic-surface facts, see Schütt–Shioda, [*Elliptic surfaces*, §7.6, Theorem 11.5 and §11.8](https://arxiv.org/html/0907.0298v3). Translation extends over singular fibers; the height pairing is positive definite modulo torsion and has the intersection formula used in (HG17).

Consider the two marked boundary maps
\[
h_0=g\pi,
\qquad
h_n=g\,t_n^{-1}\pi=h_0\widetilde t_n^{-1}.
\tag{HG18}
\]
Each is realized by the same smooth cap (HG9), with a different boundary marking. Each exceptional configuration is a union of nine disjoint \((-2)\)-sections, and both deck involutions are exactly \(\sigma\). Thus their generated group has order two and the full exceptional orbit is finite.

However, the two configurations contain the curves \(\pi^*O\) and \(\pi^*(nP)\), respectively, and finite pullback gives
\[
(\pi^*O)\cdot(\pi^*(nP))=2n^2-2.
\tag{HG19}
\]
For \(n\ge2\), their two-by-two intersection matrix has a positive eigenvalue:
\[
\begin{pmatrix}
-2&2n^2-2\\
2n^2-2&-2
\end{pmatrix}.
\tag{HG20}
\]
The full union is therefore neither negative definite nor negative semidefinite, even though each individual exceptional configuration is negative definite and both maps preserve the same pencil via their deck involution. It cannot be simultaneously contracted to a normal surface by a birational morphism.

This last construction is a statement about marked boundary morphisms and actual individual cap realizations. It does **not** assert that the two markings occur together in an actual central ample polarization with the source complementary allocations, nor that they form a smoothable normally matched path. Those extra conditions may impose further restrictions; the example shows that the common-pencil and finite-group data alone do not supply them.

## 7. The horizontal degree is unbounded for another fixed preserved pencil

Retain the same \(S,\pi,\overline B,O,P\) and the same translated boundary maps \(h_n\). Denote the elliptic fiber class on \(\overline B\) by \(\overline G\), and let \(\overline H\) be the pullback of a line in the original plane. The resolved pencil of lines through \(p_1\) has fiber class
\[
D=\overline H-O,
\qquad D^2=0,\quad DO=1,\quad DP=0,\quad D\overline G=2.
\tag{HG21}
\]
This is a morphism \(\overline B\to\mathbb P^1\): the further blowups of the other eight base points do not create indeterminacy. Put
\[
F_{\rm r}=\pi^*D.
\tag{HG22}
\]
A general ruling fiber is a projective line meeting the branch divisor, of class \(2\overline G\), in four distinct points. Its inverse image is a connected smooth genus-one curve. Consequently \(F_{\rm r}\) is a primitive nef genus-one fiber class. The involution \(\sigma\) acts trivially on its base, because this pencil is pulled back from the quotient.

Let \(P_n\) denote the section corresponding to \(nP\). Since all elliptic fibers of \(\overline B\) are irreducible, its divisor class is
\[
[P_n]=(1-n)[O]+n[P]+(n^2-n)\overline G.
\tag{HG23}
\]
To verify this without an extra lattice assumption, the difference
\([P_n]-n[P]+(n-1)[O]\) restricts trivially to the generic elliptic fiber by the group law. It is therefore numerically vertical, hence a multiple of \(\overline G\). Intersecting with \(O\) and using \(P_nO=n^2-1\), \(PO=0\), and \(O^2=-1\) from (HG17) gives the coefficient \(n^2-n\).

Equations (HG21)–(HG23) now give
\[
DP_n=2n^2-3n+1.
\]
The actual \(h_n\)-exceptional root \(C_n=\pi^*P_n\) therefore satisfies
\[
\boxed{F_{\rm r}C_n=2DP_n=4n^2-6n+2\longrightarrow\infty.}
\tag{HG24}
\]

The surface \(S\), involution \(\sigma\), primitive class \(F_{\rm r}\), and actual conic base \(B=\mathbb P^2\) are all fixed in this sequence. Each map \(h_n\) is an actual marked boundary map of the smooth cap (HG9). Only its marking, and hence the transported exceptional configuration and normal class, varies. Pairing \(h_0,h_n\) still gives the same two deck involutions and a common preserved \(F_{\rm r}\), with both base actions trivial.

Thus the quantity \(F_{\rm r}(E_0+E_n)\) is not bounded by these geometric data. The [horizontal-exceptional budget](common-pencil-horizontal-exceptional-budget.md) remains a meaningful bound in that integer; removing its dependence requires the actual joint-polarization conditions or a controlled **choice** of a different common pencil. The original base-change pencil \(F\) still satisfies \(FE_0=FE_n=9\), since all translations preserve it. Hence (HG24) is a failure of an automatic bound for a **fixed specified pencil**, not an unboundedness claim for the minimum over all available common pencils, and not a construction of actual paired-path data.

## What remains to be supplied by a horizontal-exceptional argument

The precise new reductions are now available: an infinite group has no finite horizontal orbit; a finite negative-definite full orbit containing horizontal roots reduces to the established finite-group theorem; and contraction of horizontal roots changes the old fiber class into a big class rather than preserving a pencil.

Outside those cases, the actual polarization must do additional work. One needs a bound or a favorable cancellation for the horizontal part of the signed trace corrections, or a genuinely new common nef test that retains the actual two base terms. Individual ADE rank, generic degree two, a bounded base surface, and preservation of a pencil do not themselves justify deleting that contribution or asserting a simultaneous orbit contraction.

All source-specific references in this note use commit `8fd695b4692cba500887221f9a827c61d0c0cb93`. No unconditional Hodge or volume conclusion is asserted.
