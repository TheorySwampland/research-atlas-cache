# Restriction ranks for K3 paths with defects on negative curves

Date: 2026-10-28, Asia/Shanghai. Status: new cohomological restriction and rank arguments, with conditional Hodge consequences. The source link and semistable-smoothing inputs retain their pending independent mathematical review. The result concerns an explicit class of actual paths; it neither constructs a smoothing nor reduces every Calabi–Yau threefold to this class. No sampled examples or numerical enumeration are used.

## Statements

Let a smooth projective K3 surface \(S\) carry a reduced divisor
\[
D_{\rm red}=R_1+\cdots+R_q
\]
whose components have negative-definite intersection matrix. Put
\[
\mathcal W=\operatorname{span}_{\mathbb Q}\{[R_1],\ldots,[R_q]\}
\subset \mathcal V:=H^2(S,\mathbb Q).
\tag{NR1}
\]
The letters \(\mathcal V,\mathcal W\) denote cohomology spaces, not a cap or the quartic generator space.

Consider two initial smooth projective rationally connected caps \((V_-^0,S)\), \((V_+^0,S)\), and a normally matched path obtained by ordinary blowups of smooth connected curves in their boundaries and by inserting arbitrary smooth projective two-boundary K3 links. Use the actual orbit identifications and actual gluing maps to transport every boundary to \(S\). Assume
\[
N_-^0+N_+^0\equiv Z_0=\sum_{j=1}^q d_jR_j,\qquad d_j>0,
\]
\[
[N_-^0],[N_+^0]\in\mathcal W,
\qquad
\mathcal W\subset I_-\cap I_+,\qquad
I_\pm=\operatorname{im}\bigl(H^2(V_\pm^0,\mathbb Q)\to\mathcal V\bigr).
\tag{NR2}
\]
The numerical identity is sufficient; on a K3 it gives the indicated equality of rational cohomology classes. In the actual blowup/path setting the effective divisor on the other side of this identity is integral. The negative-support theorem consequently identifies it with \(Z_0\) as a divisor, so the occurring \(d_j\)'s are integers.

Set
\[
d=\dim_{\mathbb Q}(I_-+I_+),\qquad
b=\text{total number of cap boundary blowups}.
\tag{NR3}
\]
For link \(U_i\), let \(a_i\) be the number of its interior fixed curves plus half the number of its isolated fixed points, as in the source link budget. If the path has \(k\) internal links, and \(\delta\) is its full rational-cohomology difference-of-restriction map, then
\[
\boxed{\operatorname{rank}\delta=22k+d.}
\tag{NR4}
\]
The rank does not require \(I_-=I_+\). The inclusion of every support class in both images is the useful hypothesis.

Assume, in addition, the path admits the source semistable smoothing with smooth total space and a strict smooth projective Calabi–Yau general fiber \(X_t\). Then
\[
\boxed{
\begin{aligned}
h^{1,1}(X_t)
&=b_2(V_-^0)+b_2(V_+^0)+b+\sum_i a_i-d-1,\\
h^{2,1}(X_t)
&=\frac{b_3(V_-^0)+b_3(V_+^0)}2+21-d,
\end{aligned}}
\tag{NR5}
\]
and
\[
\boxed{b+\sum_i a_i\le \sum_j d_j.}
\tag{NR6}
\]
In particular, the second Hodge number is determined by the initial cap third cohomology and the combined restriction image. An unlimited number of zero-defect links contributes no additional uncertainty.

For the actual caps obtained by resolving one ordinary node of a rational-surface double-cover branch, Section 4 proves a particularly explicit consequence. If their transported ramification divisors are the same union of \(q\) smooth rational curves, then
\[
10+q\le d\le20,\qquad 1\le q\le10,
\]
\[
\boxed{
h^{2,1}(X_t)=21-d\le11-q,\qquad
h^{1,1}(X_t)\le11+5q,\qquad
h^{1,1}(X_t)+h^{2,1}(X_t)\le22+4q\le62.
}
\tag{NR7}
\]
When the two quotient restriction images agree, \(d=10+q\), and hence
\[
\boxed{h^{2,1}(X_t)=11-q.}
\tag{NR8}
\]
For the original Coble cap and its quotient-induced markings from the preceding batch, this gives the conditional whole-class statement
\[
\boxed{h^{2,1}(X_t)=10,\qquad h^{1,1}(X_t)\le16.}
\tag{NR9}
\]
These are statements about any smoothing satisfying all the hypotheses, not assertions that a particular proposed marking or link collection smooths. In fact the companion polarization theorem excludes distinct Coble contraction markings from the same projective path.

## Inputs and references

All source files are pinned to
[8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds).

- The [negative-support normal-matching theorem](negative-support-normal-matching-budget.md) gives the actual divisor identity, rational support, and the combined blowup/link budget (NR6).
- The [source link transport](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md), equations (5), (6), and (20)–(22), supplies the two actual line-bundle cells, their reciprocal transition, and normal transport.
- The [source link divisor budget](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-divisor-budget.md), its statement and “Chain consequence,” supplies \(b_2(U_i)=23+a_i\), \(b_3(U_i)=2g_i\), the genus/defect budget, and restriction surjectivity.
- The [source point-endpoint note, FT40–41](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md) records a direct resolution proof of that surjectivity and the general path cohomology formulas. Only these general formulas are used here, not its Fano-endpoint hypothesis or Fano boundedness theorem.
- The [source semistable path formula](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-topology-projectivity.md), equation (3) and “Boundary blowup subclass,” supplies the smoothing and ordinary curve-blowup formulas.
- The [Coble construction](common-pencil-nontrivial-base-exceptional-bound.md), Section 6, and the [actual polarization-ordering theorem](coble-common-polarization-ordering.md) give the cap geometry and the complementary projectivity restriction.
- For the standard topological tools, see Allen Hatcher, [*Algebraic Topology*, Section 4.D, Theorem 4D.1, Corollary 4D.9, and Theorem 4D.10](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf): Leray–Hirsch and the oriented normal-bundle Thom isomorphism. Their specific use below is proved by the indicated excision and restriction arguments.

The source statements about arbitrary links and semistable smoothings are inherited inputs. The new work is the restriction comparison away from the actual defect support, the resulting exact rank calculation, and its application to these cap restriction images.

## 1. Cohomology outside the defect support

Every negative prime curve on a smooth K3 is a smooth rational \((-2)\)-curve. Let
\[
S^\circ=S\setminus D_{\rm red}.
\]
Then
\[
\boxed{
\ker\bigl(H^2(S,\mathbb Q)\to H^2(S^\circ,\mathbb Q)\bigr)=\mathcal W.
}
\tag{NR10}
\]

Here is the topological argument, including possibly intersecting support curves. Remove the finite set of intersection points from \(S\). This does not change \(H^2(S,\mathbb Q)\): the relative cohomology of a real four-ball and its punctured ball is zero in degrees two and three. The remaining pieces of the \(R_j\)'s are disjoint connected oriented codimension-two submanifolds. Excision and the Thom isomorphism identify degree-two cohomology with support on those pieces with one copy of \(\mathbb Q\) for each \(R_j\). In the long exact sequence for their complement, the map to \(H^2(S,\mathbb Q)\) sends these generators to the divisor classes \([R_j]\). This proves (NR10). Negative definiteness in particular makes those classes independent, but independence is not needed for the kernel identity.

Now take an internal link \(U\) whose actual defect is supported on \(D_{\rm red}\), and whose incoming normal has class in \(\mathcal W\). Write its two boundary restriction maps as
\[
r_0,r_\infty:H^2(U,\mathbb Q)\longrightarrow H^2(S,\mathbb Q).
\]
We claim
\[
\boxed{(r_\infty-r_0)\bigl(H^2(U,\mathbb Q)\bigr)\subset\mathcal W.}
\tag{NR11}
\]

The source open cells are \(\operatorname{Tot}(N_0)\) and \(\operatorname{Tot}(N_\infty)\). Their transition on the generic orbit is
\[
uv=f,\qquad \operatorname{div}(f)=-E.
\tag{NR12}
\]
On \(S^\circ\), the actual section \(f\) is invertible. The two cells restricted there therefore glue, by the reciprocal transition, to
\[
\mathbb P_{S^\circ}(\mathcal O\oplus N_0|_{S^\circ})
\tag{NR13}
\]
with its two sections. This is an open subvariety of \(U\): the two cell maps agree on the full nonzero-bundle overlap by separatedness, since they agree generically. On any overlap their maps to the separated base \(S\) also agree, and \(uv=f\ne0\) excludes zero-section points. Thus there are no further identifications beyond the reciprocal transition. This does not assert that the rational orbit projection extends over the whole link.

The class \(c_1(N_0)|_{S^\circ}\) is zero in rational cohomology by (NR10). The degree-two projective-bundle formula on (NR13) writes every restricted class as a base class plus a scalar multiple of the tautological class. Its two section restrictions differ by that scalar times \(c_1(N_0)|_{S^\circ}\), hence agree. Equation (NR10) now gives (NR11). Actual holomorphic triviality of \(N_0|_{S^\circ}\) is unnecessary.

For the path in (NR2), the negative-support theorem puts every link defect and every cap blowup center on \(D_{\rm red}\). Normal matching expresses every incoming link normal as a signed endpoint normal plus a sum of preceding defects. It therefore lies in \(\mathcal W\). Thus (NR11) applies to every link.

## 2. Exact elimination of the internal links

For each link \(U_i\), the source restriction \(r_{0,i}\) is surjective. One direct proof, already given in source FT40, resolves its rational orbit projection:
\[
U_i\xleftarrow{p}Y\xrightarrow{q}S.
\]
The resolution can be chosen to be an isomorphism over the entire source open cell. The cohomological correspondence \(p_*q^*\) restricts to the identity on the source K3, providing a right inverse.

Choose any rational linear splitting
\[
s_i:\mathcal V\to H^2(U_i,\mathbb Q),\qquad
r_{0,i}s_i=\operatorname{id}_{\mathcal V}.
\]
Put
\[
J_i=r_{\infty,i}s_i,\qquad K_i=\ker r_{0,i}.
\]
Equation (NR11) gives
\[
(J_i-\operatorname{id})(\mathcal V)\subset\mathcal W,\qquad
r_{\infty,i}(K_i)\subset\mathcal W,\qquad
J_i(\mathcal W)\subset\mathcal W.
\tag{NR14}
\]
There is no assertion that \(J_i\) is invertible, or that it acts identically on the support classes.

An ordinary blowup of a curve in a cap boundary leaves the strict boundary isomorphic to \(S\). In degree two its new class is the exceptional divisor, restricting to the center class. Because every center is one of the \(R_j\)'s and \(\mathcal W\subset I_\pm\), both final cap restriction images are still exactly \(I_\pm\).
\[
\operatorname{im}H^2(V_\pm,\mathbb Q)|_S=I_\pm.
\tag{NR15}
\]

Use the source restriction of each link as a free \(\mathcal V\)-coordinate in \(\delta\). Successive elimination along the first \(k\) edges gives \(22k\) independent image coordinates. The residual map on the final edge has image generated by
\[
J_k\cdots J_1(I_-),\qquad I_+,\qquad
\text{images of the }K_i\text{ transported through later }J_j.
\tag{NR16}
\]
All the third terms lie in \(\mathcal W\). Moreover,
\[
J_k\cdots J_1(v)-v\in\mathcal W
\quad\text{for every }v\in\mathcal V.
\tag{NR17}
\]
Since \(\mathcal W\subset I_+\), it follows that
\[
J_k\cdots J_1(I_-)+I_+=I_-+I_+.
\tag{NR18}
\]
The remaining kernel terms add nothing outside this space. The residual image is therefore exactly \(I_-+I_+\), proving (NR4).

This also proves the \(k=0\) case: there the sole difference map has image \(I_-+I_+\). The calculation uses full \(H^2(S,\mathbb Q)\), including its transcendental part, for all \(22k\) eliminated directions. It does not substitute Picard rank for the dimension of K3 cohomology.

## 3. Consequences for smoothings

All the support curves are rational. The negative-support normal-matching theorem and the source link genus bound therefore give
\[
b_3(V_\pm)=b_3(V_\pm^0),\qquad
b_2(V_-)+b_2(V_+)=b_2(V_-^0)+b_2(V_+^0)+b,
\]
\[
g_i=0,\qquad b+\sum_i a_i\le\sum_jd_j.
\tag{NR19}
\]
For each boundary-curve blowup, the possible change of \(b_3\) is twice the center genus, which is zero here. The arbitrary-link estimate includes isolated fixed-point contributions in \(a_i\).

The source smoothing formulas, with the exact rank \(22k+d\), are
\[
h^{1,1}(X_t)=b_2(V_-)+b_2(V_+)+\sum_i a_i-d-1,
\]
\[
b_3(X_t)=b_3(V_-)+b_3(V_+)+2\sum_i g_i+44-2d.
\tag{NR20}
\]
For a strict smooth Calabi–Yau threefold, \(b_3=2+2h^{2,1}\). Substitution of (NR19) proves (NR5)–(NR6).

In particular,
\[
h^{1,1}(X_t)+h^{2,1}(X_t)
\le b_2(V_-^0)+b_2(V_+^0)
+\frac{b_3(V_-^0)+b_3(V_+^0)}2
+\sum_jd_j+20-2d.
\tag{NR21}
\]
This does not require choosing a boundary genus-one pencil or bounding its horizontal exceptional degree. The exact restriction rank provides the needed cancellation directly.

## 4. Caps obtained from one ordinary branch node

### Geometric hypotheses and the normal class

Let
\[
\pi:S\to Y
\]
be a smooth canonical double cover of a smooth projective rational surface \(Y\). Thus the smooth branch divisor is in \(|-2K_Y|\). Suppose the ramification divisor on the K3 is
\[
R=R_1+\cdots+R_q
\]
with the \(R_j\)'s disjoint smooth rational curves. Fix a \((-1)\)-curve \(E\subset Y\) meeting the branch transversely at two distinct points, and contract it:
\[
b:Y\to B.
\]
The branch on \(B\) has one ordinary node and no other singularity. The two points on \(E\) may lie on the same branch component or on different components.

Put \(L=-K_B\), and form the quotient-convention bundle
\[
W_E=\mathbb P_B(\mathcal O_B\oplus L).
\]
The nodal double cover is its anticanonical surface \(T=\{u^2=s_Dv^2\}\). Blow up its unique \(A_1\) point in the smooth ambient threefold, obtaining \(V_E\). As in the preceding cap construction, its strict anticanonical boundary is the original smooth \(S\). These assertions use the same local equation \(z^2=xy\); no Halphen nefness or Coble automorphism theorem is needed for this construction.

Write \(C_E=\pi^*E\) and \(h=b\pi\). The exceptional divisor restricts to \(C_E\), and the tautological class restricts to \(h^*L\). Since
\[
K_Y=b^*K_B+E,\qquad R=-\pi^*K_Y=h^*L-C_E,
\]
the original cap normal is
\[
\boxed{N_{S/V_E}=2h^*L-2C_E=2R.}
\tag{NR22}
\]
All these caps are smooth projective rational threefolds.

### Betti numbers and the restriction image

The ramification formula and disjointness give
\[
-2q=R^2=2K_Y^2.
\]
For a smooth rational surface, \(b_2(Y)+K_Y^2=10\); this follows from the formula on a minimal rational surface and its invariance under point blowups. Consequently
\[
K_Y^2=-q,\qquad \rho(Y)=b_2(Y)=10+q.
\tag{NR23}
\]
Put \(r_Y=10+q\).

The projective-bundle formula and the point-blowup cohomology formula give
\[
\boxed{b_2(V_E)=r_Y+1,\qquad b_3(V_E)=0.}
\tag{NR24}
\]
Indeed \(b_2(B)=r_Y-1\); the bundle adds one degree-two class, the ambient point blowup adds one more, and neither operation adds third cohomology because \(B\) is rational.

The full restriction image is
\[
\boxed{
I_E=\pi^*H^2(Y,\mathbb Q),\qquad \dim I_E=r_Y.
}
\tag{NR25}
\]
To see this, \(H^2(V_E)\) is generated by pullbacks from \(B\), the tautological class, and the ambient exceptional divisor. The tautological restriction \(h^*L\) is already a base pullback. The exceptional restriction supplies \(C_E=\pi^*E\). Since
\[
H^2(Y,\mathbb Q)=b^*H^2(B,\mathbb Q)\oplus\mathbb Q[E],
\]
their image is exactly (NR25). Pullback under the degree-two map is injective: pullback followed by pushforward, equivalently the degree formula for intersection products, gives \(\pi_*\pi^*=2\operatorname{id}\).

For every branch component \(D_j\subset Y\),
\[
\pi^*[D_j]=2[R_j].
\tag{NR26}
\]
Hence the complete support space \(\mathcal W=\operatorname{span}[R_j]\) is contained in \(I_E\). Since all these classes are algebraic on a K3, \(r_Y\le20\), proving \(q\le10\). A rational canonical double cover in this setup has nonempty branch, so \(q\ge1\).

### Two endpoints and arbitrary links

First use two caps constructed from the same \(\pi:S\to Y\), with boundary markings preserving \(\pi^*H^2(Y,\mathbb Q)\) and the transported divisor \(R\). The selected \((-1)\)-curves need not coincide for the cohomological argument. Their initial normals sum to \(4R\). The negative-support theorem forces every additional boundary blowup and every link defect to be supported on \(R\), and gives
\[
b+\sum_i a_i\le4q.
\tag{NR27}
\]
Both cap restriction images remain \(I=\pi^*H^2(Y,\mathbb Q)\), so \(d=r_Y\). Applying (NR5) gives the exact and bounded quantities
\[
h^{1,1}(X_t)=11+q+b+\sum_i a_i\le11+5q,
\qquad h^{2,1}(X_t)=11-q.
\tag{NR28}
\]
For the Coble family \(q=1\), every quotient-induced marking in the preceding construction preserves \(I\) and \(R\), so (NR9) follows. The companion ordering theorem separately says which contraction markings can share an actual ample path polarization.

More generally, the two endpoints may come from different smooth rational canonical quotients \(\pi_\pm:S\to Y_\pm\), provided their transported ramification divisors are exactly the same \(R\) and each cap is constructed as above. Let
\[
I_\pm=\pi_\pm^*H^2(Y_\pm,\mathbb Q),\qquad
d=\dim(I_-+I_+).
\]
Both contain \(\mathcal W\), both have dimension \(r_Y=10+q\), and their sum is algebraic. Therefore
\[
10+q\le d\le20.
\tag{NR29}
\]
The same argument yields
\[
\boxed{
h^{1,1}(X_t)=21+2q+b+\sum_i a_i-d,\qquad
h^{2,1}(X_t)=21-d.
}
\tag{NR30}
\]
Combining (NR27) and (NR29) proves (NR7). Equality of the two restriction images gives (NR8); no equality of quotient involutions is inferred merely from equality of ramification support.

## 5. What is closed, and what remains

The previous Coble marking obstruction showed that optimizing all common pencils need not bound the exceptional fiber degree under separate cap conditions. The present result controls the smoothing topology for this specified cap class directly through negative normal support and the full cohomology restriction map. It does not require a bound for the optimized pencil degree.

The companion polarization argument is stronger in a different direction: with one ramification component it excludes distinct contraction markings on a common projective normally matched path, even after permitted boundary-curve repairs. Neither argument asserts that a permitted common marking has a smoothing.

For general caps, the initial normal sum need not have negative-definite effective support, and the support may fail to lie in both restriction images. The two initial cap Betti numbers are also not bounded by the present abstract rank theorem. Those are substantive hypotheses, not automatic consequences of having a common K3 boundary. None of the results establishes a reduction of every strict projective Calabi–Yau threefold to these paths.

