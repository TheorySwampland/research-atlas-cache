# A realized rank-four marking descent: Wehler threefolds

Date: 2026-10-30. Status: an explicit geometric realization of the finite-selfmap selector, with coefficient exactly one. The underlying movable-cone and ordinary-model finiteness for Wehler varieties is already established by Cantat–Oguiso; it is not claimed as a new finiteness theorem here. This note records their geometric reduction, its integer termination bound, and the original-system lc consequence in this attempt's conventions. No novelty is claimed for the Wehler descent mechanism.

Primary source: Serge Cantat and Keiji Oguiso, [*Birational automorphism groups and the movable cone theorem for Calabi–Yau manifolds of Wehler type via universal Coxeter groups*, arXiv:1107.5862](https://arxiv.org/pdf/1107.5862). The proof below records the relevant threefold geometry directly, so the selector does not depend on assuming a cone cover or on treating a formal matrix as a realized selfmap.

## 1. A concrete smooth strict seed and four actual selfmaps

Let
\[
Z\subset P=(\mathbb P^1)^4
\tag{1}
\]
be a smooth hypersurface of multidegree \((2,2,2,2)\). Require the following generic condition for each of its four projections. When its equation is written as a binary quadratic in the \(i\)-th factor,
\[
a_i(x_{\widehat i})u_i^2+
b_i(x_{\widehat i})u_iv_i+
d_i(x_{\widehat i})v_i^2=0,
\tag{2}
\]
the three coefficients, each of multidegree \((2,2,2)\) on
\(P_i=(\mathbb P^1)^3\), have transverse zero-dimensional common zero scheme. These are simultaneous nonempty Zariski-open conditions: for a fixed projection the coefficients are three independently variable sections, and there are only four projections. Thus this is an actual nonempty open family of smooth threefolds, not a hypothetical numerical configuration.

Adjunction gives \(K_Z\simeq\mathcal O_Z\). The hypersurface sequence and Künneth give \(h^1(Z,\mathcal O_Z)=h^2(Z,\mathcal O_Z)=0\), so these are strict projective CY3 seeds. Lefschetz gives
\[
\operatorname{Pic}(Z)=\bigoplus_{i=1}^4\mathbb Z H_i,
\qquad
H_i=\mathcal O_P(0,\ldots,1,\ldots,0)|_Z.
\tag{3}
\]
There is no unspecified extra divisor lattice in the calculation.

The projection \(p_i:Z\to P_i\) is generically a double cover. Its only positive-dimensional fibres occur at the common zeros of the coefficients in (2). Their number is
\[
(2h_j+2h_k+2h_\ell)^3=48.
\tag{4}
\]
Each is a copy of the \(i\)-th \(\mathbb P^1\), denoted \(C_{i,s}\). For a fixed \(i\) these curves are disjoint. The normal sequence is
\[
0\longrightarrow N_{C_{i,s}/Z}
\longrightarrow\mathcal O_{\mathbb P^1}^{\oplus3}
\xrightarrow{(u_i^2,u_iv_i,v_i^2)}
\mathcal O_{\mathbb P^1}(2)
\longrightarrow0.
\tag{5}
\]
Transversality identifies the coefficient derivatives with the three displayed quadratic monomials. Their two linear syzygies give
\[
N_{C_{i,s}/Z}\simeq
\mathcal O_{\mathbb P^1}(-1)^{\oplus2}.
\tag{6}
\]

Away from these finitely many curves the projection is a finite flat double cover. Its deck transformation is therefore an actual regular involution on this open set, and extends as an actual birational involution
\[
\iota_i:Z\dashrightarrow Z
\tag{7}
\]
which is an isomorphism in codimension one. The complement on both source and target has codimension two. In the usual Stein factorization it interchanges the two small resolutions at the associated ordinary double points. In particular (7) is a genuine geometric selfmap, not an abstract reflection chosen from a lattice group.

Write \(G_i=\iota_i^*\) for strict-transform pullback. The other three projections are fixed, while the two roots of (2) are exchanged. On the divisor \(d_i=0\), the two roots give the divisor \(u_i=0\) and its deck transform. Comparing their divisor classes gives
\[
\boxed{
G_iH_j=H_j\quad(j\ne i),\qquad
G_iH_i=-H_i+2\sum_{j\ne i}H_j.
}
\tag{8}
\]
This is a divisor identity at generic points, which suffices because the maps are small. There is no pullback of exceptional divisors to omit.

## 2. The seed nef chamber and an integral positive height

Every \(H_i\) is basepoint-free. Conversely, the actual curves above satisfy
\[
H_jC_{i,s}=\delta_{ij}.
\tag{9}
\]
Thus a class \(A=\sum_i a_iH_i\) can be nef only if every \(a_i\ge0\). Positive combinations are ample because they are restrictions of ample classes on the product. It follows directly that
\[
\operatorname{Nef}(Z)=\sum_i\mathbb R_{\ge0}H_i,
\qquad
\operatorname{Amp}(Z)=\sum_i\mathbb R_{>0}H_i.
\tag{10}
\]
No movable-cone theorem is needed to identify this chamber.

Put \(J=H_1+H_2+H_3+H_4\), an actual very ample divisor. The intersections on \(Z\) are
\[
H_i^2=0,\qquad H_iH_jH_k=2
\quad\text{for distinct }i,j,k,
\tag{11}
\]
and hence
\[
J^2H_i=12,\qquad J^3=48.
\tag{12}
\]
Define
\[
\nu(A)=\frac{J^2A}{12}=\sum_i a_i.
\tag{13}
\]
For a nonzero pseudoeffective class, the intersection with the square of an ample class is strictly positive. One way to see strictness is to pair it with
\(J(J\pm\delta E_k)\) for a divisor basis and sufficiently small \(\delta>0\); vanishing of \(J^2A\) would force \(JE_kA=0\) for every \(k\), and nondegeneracy of the Hodge index form would give \(A=0\). Therefore
\[
A\in\overline{\operatorname{Mov}}(Z)\cap\operatorname{Pic}(Z),\ A\ne0
\quad\Longrightarrow\quad \nu(A)\in\mathbb Z_{>0}.
\tag{14}
\]
This is positivity of an actual intersection degree. It is not a choice of a norm whose behaviour under birational maps has been assumed.

There is also a complete finite outer-cone certificate in the sense of [higher-rank-selection.md](higher-rank-selection.md). For complementary pairs \(\{i,j\}\) and \(\{k,\ell\}\), intersections with the globally generated divisors give
\[
2(a_i+a_j)=AH_kH_\ell\ge0
\qquad(A\in\overline{\operatorname{Mov}}(Z)).
\]
Thus
\[
P_0=\{(a_1,\ldots,a_4):a_i+a_j\ge0\text{ for every }i<j\}
\]
is a rational polyhedral outer cone. The sum of its six defining forms is \(3\nu\). If \(\nu=0\), every pair sum is zero and hence every \(a_i=0\); therefore \(\nu\) is strictly positive on \(P_0\setminus\{0\}\), and \(P_0\) is pointed. The four terminal inequalities
\(\nu((G_i-I)A)=4a_i\ge0\) make its terminal cone exactly the nef orthant (10). Its primitive rays \(H_i\) have the seed itself as their actual nef-model witness. Every input of the finite certificate is thereby realized by the displayed geometry.

## 3. The actual re-marking algorithm

Fix any smooth strict projective CY3 \(X\) birational to \(Z\), an initial marking
\(\phi:X\dashrightarrow Z\), and any integral ample divisor \(A_X\) on \(X\).
The marking is small, as for smooth minimal CY models. Its transform is an integral big movable class
\[
A=\phi_*A_X=\sum_i a_iH_i.
\tag{15}
\]

If some \(a_i<0\), replace the marking by
\[
\boxed{\phi\longleftarrow\iota_i\circ\phi.}
\tag{16}
\]
The source variety \(X\) and the divisor \(A_X\) have not changed. Since \(\iota_i\) is an involution, its pushforward and strict-transform pullback agree; the transported class becomes \(G_iA\). Formula (8) gives the explicit coefficient update
\[
a_i'=-a_i,\qquad
a_j'=a_j+2a_i\quad(j\ne i),
\tag{17}
\]
so
\[
\boxed{\nu(G_iA)=\nu(A)+4a_i<\nu(A).}
\tag{18}
\]
Every update is induced by an actual selfmap and preserves the nonzero movable integral lattice. Therefore (14) applies after every update, and (18) decreases a positive integer by at least four. The procedure terminates after finitely many steps with every coefficient nonnegative. A direct initial bound is
\[
\#\text{updates}\le
\left\lfloor\frac{\nu(A_{\rm initial})-1}{4}\right\rfloor.
\tag{19}
\]
Only the four explicitly constructed maps are used. There is no search over all markings and no assumed lower bound for an optimized lc threshold.

### Why the terminal marking is an actual isomorphism

Let \(\phi_t\) be the terminal marking and \(A_t\) the transported ample class. It belongs to the seed nef cone by (10). For a sufficiently small positive rational \(\delta\), the class
\[
A_t+\delta J
\tag{20}
\]
is ample on \(Z\), since every coefficient is then positive. Its transform on \(X\) is
\(A_X+\delta\phi_t^*J\), which is also ample for all sufficiently small \(\delta>0\) by openness of \(\operatorname{Amp}(X)\). Thus this one rational divisor class is ample on both marked models.

Clear denominators. The small birational marking identifies all sections of all multiples of the two corresponding divisors, so it identifies their full section rings. Both varieties are the Proj of that same section ring because the divisors are ample. Consequently
\[
\boxed{\phi_t:X\xrightarrow{\sim}Z.}
\tag{21}
\]
This also handles the possible zero coefficients in the preliminary terminal condition; no assertion that an arbitrary boundary nef class is automatically ample was used. After (21), the class \(A_t\) itself is ample, so in fact its four integral coefficients are positive. Retrospectively \(\nu(A_t)\ge4\), which sharpens (19) to
\[
\#\text{updates}\le
\left\lfloor\frac{\nu(A_{\rm initial})-4}{4}\right\rfloor.
\tag{22}
\]
The existence of the algorithm implies \(\nu(A_{\rm initial})\ge4\) for any actual class (15).

This is a concrete rank-four realization of [higher-rank-selection.md](higher-rank-selection.md). Its matrices do not decompose into the independent rank-two blocks discussed there. The actual deck geometry makes the terminal cone exactly the seed nef chamber, which is why the selected marking is an isomorphism instead of merely entering a finite unknown model atlas.

## 4. The original member, virtual degrees and ordinary-model count

Let \(H\) now denote the original arbitrary very ample integral divisor specified in the fixed-seed problem. It need not equal the auxiliary \(J\) used in (13). Under the actual isomorphism (21), choose a general member \(S\in|H|\) and set
\[
T=\phi_t^{-1}(S)\in|\phi_t^*H|.
\tag{23}
\]
The very ample member can be chosen smooth by Bertini, so
\[
\boxed{(X,T)\text{ is log canonical},\qquad
\varepsilon(Z,H)=1.}
\tag{24}
\]
Smoothness is available for this explicit construction; it is not imposed as an additional hypothesis on the general problem or on the finite-sector results. The system in (23) is unscaled and uses exactly the given \(H\).

The selected isomorphism has no wall inversion. Its Chern correction is zero, and its positive-twist cohomology vanishes by the seed ample vanishing theorem:
\[
c_2(X)\phi_t^*H-c_2(Z)H=0,
\qquad
h^1(X,m\phi_t^*H)=0\quad(m\ge1).
\tag{25}
\]
In particular the requested actual-lc-to-virtual-degree bridge is satisfied with no nontrivial virtual flop degrees after this marking choice. Each ordinary smooth model of this seed is isomorphic to \(Z\), so the ordinary-model count is exactly one.

The distinction between ordinary models and marked models is substantial here. For example the action of \(\iota_i\iota_j\) on the quotient by the other two \(H\)-directions is a nontrivial unipotent integral matrix, so the actual birational group already has infinite image. A regular automorphism, in contrast, preserves the orthant (10), and its integral action permutes the four primitive rays. Infinite birational images therefore supply repeated noncompatible markings without producing different ordinary smooth varieties. None of those repeated markings obstructs (24).

## 5. Scope and continuation

Cantat–Oguiso already prove the corresponding Wehler movable-cone statement and the resulting model control. This unit records the finite four-map re-marking procedure in its original-system conventions, the explicit outer-cone certificate, integral decrease (18), bound (22), and sharp actual coefficient one. This is an application and constructive specialization of known geometry, not a claimed new descent mechanism or solution of the general cone conjecture.

Under the inherited alternating-component comparison from [model-finiteness.md](model-finiteness.md), the one ordinary-model class also bounds the specified deformation classes in this seed's alternating deformation/birational component by one. The collection (1) is itself one concrete bounded family. Neither fact supplies representatives of all CY3 birational classes or selects markings for arbitrary seeds.

The geometric feature worth seeking beyond this example is an actual finite menu of maps which crosses every negative facet of one realized nef chamber while decreasing an integral positive degree. Here the four degree-two projections construct precisely such maps. Finitely many supplied pencils by themselves do not construct the deck involutions or verify the coefficient decrease, so no extension to arbitrary multiple-fibration seeds is inferred.
