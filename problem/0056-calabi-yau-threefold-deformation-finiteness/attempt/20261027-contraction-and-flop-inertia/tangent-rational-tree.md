# Rational support trees, one-branch separation, and prime trace factors

Date: 2026-10-28 (Asia/Shanghai). Status: sixth-batch proposed deductions in the retained actual nodal common-point ideal-kernel setting, pending independent mathematical review. These structural results are independent of and supplement the companion full-base theorem, which now establishes the bounded/fibered alternative throughout this actual kernel sector. The universal Calabi--Yau deformation-finiteness problem remains unresolved.

Seventh-batch continuation: the [natural quotient and log-canonicity proof](tangent-fiber-base.md) identifies each canonical closed fiber with its scheme contraction fiber. In the selected large residue-concentrated branch \(b>9\), the full base \(Q_0\) is reduced and is a nodal rational chain; the original \(B_0\) may still have arbitrary nilpotent thickness. The other factors retain the general tree conclusions below. The [boundedness theorem](tangent-sector-boundedness.md) now completes the smooth-deformation-finiteness consequence for the full retained parameter sector.

## Setting and results

Retain the actual full codimension-two lci exceptional curve

\[
B=\coprod_i B_i\subset Y,\qquad b_i=h^0(B_i,\mathcal O_{B_i}),\qquad b=\sum_i b_i,
\]

and the Hessian package

\[
H^1(\mathcal O_{B_i})=0,\qquad
N_{B_i/Y}=M_{i,1}^{-1}\oplus M_{i,2}^{-1},\qquad
M_{i,1}M_{i,2}=\omega_{B_i}^{-1},
\tag{T1}
\]

where both \(M_{i,j}\) are globally generated and

\[
\sum_i h^0(N_{B_i/Y})\le3.
\tag{T2}
\]

These are the [pinned source][source] and [trace][trace] hypotheses used throughout the attempt. Let \(d\) be the finite Stein degree of the normalized tangent graph. Its geometric generic tangent curve \(C\) is connected, reduced and locally planar, with \(d\) conjugate integral components. Each component's normalization has genus at least two by [the conductor calculation](tangent-conductor.md). The supplied polarization satisfies \(L^3=2b\).

The new conclusions are:

1. Every connected reduction \(R_i=(B_i)_{\mathrm{red}}\) is a seminormal union of smooth rational curves. Its **bipartite component--singular-point incidence graph** is a tree. Its only singularities are ordinary nodes and ordinary spatial triple points. In particular an irreducible connected reduction is automatically smooth. Moreover
   \[
   \operatorname{Pic}(B_i)\xrightarrow{\sim}\operatorname{Pic}(R_i)
   \xrightarrow{\sim}\mathbf Z^{\{\text{irreducible components of }R_i\}}.
   \tag{T3}
   \]
   This does not construct a retraction \(B_i\to R_i\).
2. Write \(a_{j,D}=\deg(M_{i,j}|_D)\), \(T_{i,j}=\sum_{D\subset R_i}a_{j,D}\), and \(r_D=a_{1,D}+a_{2,D}\). Then
   \[
   h^0(N_{B_i/Y})\ge(T_{i,1}-1)_++(T_{i,2}-1)_+.
   \tag{T4}
   \]
   If either \(T_{i,j}=0\), then \(h^0(N_{B_i/Y})=b_i\le3\). Otherwise
   \[
   2\le\sum_{D\subset R_i}r_D=T_{i,1}+T_{i,2}\le5.
   \tag{T5}
   \]
3. Under residue concentration, a hypothetical \(d\ge2\) forces **every exceptional incidence point** to lie on at least two distinct geometric components of \(C\). Therefore one horizontal support component whose generic transverse tangent pencil is geometrically unibranch already forces \(d=1\). One horizontal generically transversely curvilinear component is sufficient; no condition is imposed on other components or their gluing.
4. Under residue concentration and \(b>9\), if \(d=2\), then \(B\) is connected, \(T_1=T_2=1\), and \(C\) consists of two smooth curves meeting at exactly two ordinary nodes. Consequently \(b\) is even. The horizontal reduced support has either one component of incidence degree two or two components of incidence degree one; all remaining support components have degree zero for both Hessian bundles.
5. If any connected trace algebra \(H^0(\mathcal O_{B_i})\) has odd prime dimension, then
   \[
   \boxed{Y\text{ admits a nontrivial fibration, or }b\le49\text{ and }L^3\le98.}
   \tag{T6}
   \]
   This includes noncurvilinear trace algebras, such as the length-three square-zero algebra. The same conclusion holds if the connected trace lengths have gcd one, or if the one-unibranch-support condition in item 3 holds.

The local unibranch criterion closes, for example, any actual kernel having one horizontal transverse ideal formally of the form \((u^a,v^c)\) with \(\gcd(a,c)=1\). Both exponents may be at least two, and the transverse length \(ac\) need not be bounded. This is a conditional class of actual kernels, not a realization claim.

## 1. The reduced support has only nodes and spatial triples

Fix one connected \(B_i\), abbreviate it to \(B\), and put \(R=B_{\mathrm{red}}\). The quotient \(\mathcal O_B\to\mathcal O_R\) gives \(H^1(\mathcal O_R)=0\), since its kernel is supported on a curve and has no \(H^2\). Also \(H^0(\mathcal O_R)=\mathbf C\), because \(R\) is reduced, connected and proper.

Let \(\widetilde R\to R\) be the normalization, with \(v\) connected components of genera \(g_1,\ldots,g_v\). At a singular point \(p\), let \(r_p\) be its number of branches and \(\delta_p\) its normalization length. Form the bipartite incidence graph with one vertex for each normalized irreducible component, one vertex for each singular point, and one edge for each branch over that point. Repeated branches on the same component are retained as separate edges. It is connected.

The normalization sequence and the elementary graph Euler characteristic give

\[
0=p_a(R)
=\sum_{j=1}^v g_j
+\sum_p\bigl(\delta_p-(r_p-1)\bigr)
+b_1(\text{incidence graph}).
\tag{T7}
\]

Every term is nonnegative. For the local inequality, in completed local rings the image of \(\widehat{\mathcal O}_{R,p}\) in

\[
\bigoplus_{a=1}^{r_p}\mathbf C[[t_a]]
\]

lies in the equal-residue subring

\[
S_p=\{(f_1,\ldots,f_{r_p}):f_1(0)=\cdots=f_{r_p}(0)\}.
\]

The normalization modulo \(S_p\) has length \(r_p-1\). Thus \(\delta_p\ge r_p-1\), with equality exactly when \(\widehat{\mathcal O}_{R,p}=S_p\). Equation (T7) therefore forces every \(g_j=0\), every such equality, and a tree incidence graph.

The equal-residue ring is explicitly

\[
S_p\simeq
\mathbf C[[x_1,\ldots,x_{r_p}]]/(x_ax_c:\ a\ne c).
\tag{T8}
\]

Its embedding dimension is \(r_p\). Since \(R\) is a closed subscheme of the smooth threefold \(Y\), this dimension is at most three. A singular point consequently has two or three branches. In suitable completed ambient coordinates the ideals are respectively

\[
(z,xy)\quad\text{or}\quad(xy,xz,yz).
\tag{T9}
\]

These are an ordinary node and an ordinary spatial triple. Equality with the equal-residue ring also proves seminormality directly. There are no cusp singularities, singular irreducible components, self-intersections or cycles in the bipartite incidence graph.

The graph convention matters. A spatial triple point gives one singular-point vertex of valency three in this tree. If one instead draws an edge between every pair of meeting curve components, that same point gives a triangle. No tree assertion is made about that pairwise graph.

## 2. The multidegree determines every line bundle

Let \(\mathcal N\) be the nilradical of \(\mathcal O_B\). Constants lift through \(\mathcal O_B\to\mathcal O_R\), and \(H^1(\mathcal O_B)=0\). The cohomology sequence gives

\[
H^1(\mathcal N)=0.
\]

Also \(H^2(\mathcal N)=0\). In characteristic zero the finite logarithm identifies the sheaf of groups \(1+\mathcal N\) with the additive sheaf \(\mathcal N\). The units sequence therefore gives

\[
\operatorname{Pic}(B)\xrightarrow{\sim}\operatorname{Pic}(R).
\tag{T10}
\]

On the seminormal rational incidence tree, line bundles on the normalized components are glued by scalar identifications at the singular points. The tree lets one change component trivializations successively to remove every gluing scalar. There is no cycle parameter. Hence restriction identifies \(\operatorname{Pic}(R)\) with the direct sum of the \(\operatorname{Pic}(\mathbf P^1)=\mathbf Z\) factors. This proves (T3).

For more than one reduced component this is a multidegree statement, not \(\operatorname{Pic}(B)=\mathbf Z\). It does not split the structure sheaf extension and does not provide a morphism from \(B\) to its singular reduction.

## 3. A total reduced-degree budget

For a globally generated line bundle \(M\) on \(B\), put

\[
T=\sum_{D\subset R}\deg(M|_D)\ge0.
\]

If \(T=0\), every component degree is zero, so (T3) makes \(M\) trivial. If \(T>0\), then

\[
H^0(R,M^{-1}|_R)=0.
\tag{T11}
\]

Indeed the restriction to every positive-degree component is zero. On a zero-degree component, a section is constant; vanishing propagates from an adjacent positive-degree component through the connected incidence graph, including at a spatial triple point. Riemann--Roch on the genus-zero reduced curve consequently gives

\[
h^1(R,M^{-1}|_R)=(T-1)_+.
\tag{T12}
\]

The reduced curve \(R\) is Cohen--Macaulay, although it need not be Gorenstein at a triple. Same-dimensional finite duality gives

\[
\omega_R=\mathcal Hom_B(\mathcal O_R,\omega_B)
\hookrightarrow\omega_B.
\]

Tensor with either Hessian bundle and use \(\omega_B M_1=M_2^{-1}\) and its counterpart. Taking global sections and using Serre duality on \(R\) yields

\[
h^0(B,M_2^{-1})\ge h^0(R,\omega_R M_1|_R)
=h^1(R,M_1^{-1}|_R)=(T_1-1)_+.
\]

Interchanging indices proves (T4). If both \(T_j>0\), the global budget (T2) gives \(T_1+T_2-2\le3\), proving (T5).

If \(T_1=0\), then \(M_1=\mathcal O_B\) and \(M_2^{-1}=\omega_B\). Thus

\[
h^0(N_{B/Y})=h^0(\mathcal O_B)+h^0(\omega_B)=b_i,
\tag{T13}
\]

because \(H^1(\mathcal O_B)=0\). This proves the asserted \(b_i\le3\) in the zero-total-degree case. The contribution is counted only once; no first-neighborhood contribution is added again to the same inverse summand.

There is also an exact weighted identity. Let \(m_D\) be the generic transverse length of \(B\) along \(D\). Degree on the full fundamental cycle and \(\deg\omega_B=-2\chi(\mathcal O_B)=-2b_i\) give

\[
\boxed{2b_i=\sum_{D\subset R}m_Dr_D,\qquad
r_D=\deg(\omega_B^{-1}|_D)=a_{1,D}+a_{2,D}.}
\tag{T14}
\]

The incidence presentation in the source says that a component is horizontal precisely when \(r_D>0\). Its reduced incidence surface has degree \(r_D\) over the tangent \(\mathbf P^2\). Thus (T5) bounds the number of horizontal components of each connected reduction by five, without bounding the number of degree-zero components.

## 4. Canonical separation for any number of components

Assume residue concentration, and work over the algebraic closure of the generic tangent field \(K=\mathbf C(\mathbf P^2)\). Write

\[
C=C_1\cup\cdots\cup C_d,\qquad
\mathscr D=F\cap C=\coprod_i\mathscr D_i.
\]

Here \(\mathscr D_i\) is the finite Cartier divisor associated with the connected factor \(B_i\), of length \(2b_i\). We use \(\mathscr D\) for this divisor to distinguish it from an irreducible support curve \(D\subset R_i\).

The actual canonical restriction formula, in the source trivialization, is

\[
\operatorname{im}\bigl(H^0(C,\omega_C)\to H^0(\mathscr D,\mathcal O_{\mathscr D})\bigr)
=\ker\ell+\overline Kt,
\qquad t\bmod A=\ell,
\tag{T15}
\]

where \(A=\bigoplus_i H^0(\mathcal O_{B_i})\otimes\overline K\). As recorded in [trace integrality](tangent-trace-integrality.md#the-canonical-restriction-package), all reduced points of one \(\mathscr D_i\) at which the complete canonical system is generated have the same canonical image. On the residue factor, the nilpotent maximal ideal evaluates to zero and only the coefficient of \(t\) remains. On every other factor, the image is the actual local algebra and its evaluations are proportional to its common residue.

Each \(C_j\) is integral and locally planar, hence Gorenstein. Its arithmetic genus is at least two, since its normalization has genus at least two. By [CFHR, Theorem 3.3(b)][cfhr], its own dualizing sheaf is generated: an integral curve satisfies the numerical two-connectedness condition vacuously. Finite duality gives a subspace

\[
V_j=H^0(C_j,\omega_{C_j})\hookrightarrow H^0(C,\omega_C)
\tag{T16}
\]

whose sections are supported on \(C_j\). At a point of \(C_j\) lying on no other component, this inclusion is locally an isomorphism of the dualizing sheaves. Hence evaluation on \(V_j\) is nonzero there. Evaluation on \(V_j\) is zero at a point belonging only to a different component.

It follows that the canonical images of two such nonconnector points on different geometric components are different. This statement requires neither numerical two-connectedness of the full \(C\) nor generation at the connectors themselves.

Suppose some \(\mathscr D_i\) contains a point lying on only one geometric component. The subset of all such points in \(\mathscr D_i\) is defined over \(K\). Galois transitivity on the \(C_j\) makes this nonempty subset meet every component. At these points the complete canonical system is generated by (T16); (T15) gives one common canonical image, contradicting the separation just proved if \(d\ge2\). We have established

\[
\boxed{d\ge2\Longrightarrow
\operatorname{Supp}(\mathscr D)\subseteq
\{\text{points lying on at least two geometric components of }C\}.}
\tag{T17}
\]

The converse support inclusion also holds: every connector is a singular point, and the geometric generic tangent curve is smooth away from \(F\). We need only the displayed direction below.

## 5. One unibranch horizontal pencil suffices

For one horizontal support component \(D\), the source local-pencil description identifies the geometric generic tangent singularity at its incidence points with a generic member of its transverse complete-intersection pencil. If that pencil is geometrically unibranch, each such point lies on only one geometric component. This contradicts (T17) unless \(d=1\).

In particular a generically transversely curvilinear ideal has local form \((u,v^n)\). Its generic pencil member is smooth, so **one** horizontal component with this property suffices. Other horizontal components may be noncurvilinear, and other support components may have incidence degree zero. No normality assumption on the full tangent graph is added.

A genuinely noncurvilinear sufficient class is

\[
I_{B,\eta_D}\widehat{\ }=(u^a,v^c),\qquad
\gcd(a,c)=1.
\tag{T18}
\]

For the actual generic pencil, a change of the two minimal generators only changes the two coefficients of \(u^a\) and \(v^c\) to units over the generic pencil field. After algebraic closure, taking a root of one unit gives the same branch count as \(u^a-v^c\). Its normalization has one branch when \(\gcd(a,c)=1\), by the parameterization \(u=s^c,v=s^a\). This includes arbitrary coprime \(a,c\ge2\), whose transverse algebra is not curvilinear.

Under the actual kernel hypotheses, either \(b\le9\) already, or residue concentration is automatic. In the latter case the criterion gives geometric integrality of \(C\), hence numerical three-connectedness. The [existing polarization theorem](tangent-curve-polarization.md) proves (T6). The criterion is a theorem conditional on the indicated actual local ideal; it does not construct such kernels.

## 6. Trace lengths control the Stein degree

Two elementary restrictions hold for every connected trace factor under residue concentration and a hypothetical \(d\ge2\).

First, \(\mathscr D_i\) is defined over \(K\), so its degree after pullback to the normalization of each conjugate component \(C_j\) is the same integer. The total is \(2b_i\). Therefore

\[
\boxed{d\mid2b_i\quad\text{for every }i.}
\tag{T19}
\]

Equivalently, this follows by summing the normalized-incidence divisibilities from [the conductor note](tangent-conductor.md). A disjoint piece of the finite Cartier divisor is still Cartier; no length comparison between an arbitrary Artin algebra and its normalization is being assumed.

Next, for each horizontal \(D\subset R_i\), let \(\mu_D\) be the multiplicity of the generic reduced transverse pencil member. Formula (T17) forces at least two branches, so \(\mu_D\ge2\). Its transverse ideal \(I=(f,g)\) is a parameter ideal in a regular two-dimensional local ring, and \(\mu_D=\min(\operatorname{ord}f,\operatorname{ord}g)\) for a general pencil member. Since \(I\subseteq\mathfrak m^{\mu_D}\), multiplicity monotonicity gives

\[
m_D=\ell(\mathcal O/I)=e(I)
\ge e(\mathfrak m^{\mu_D})=\mu_D^2.
\tag{T20}
\]

A reduced plane curve of multiplicity \(\mu_D\) has at most \(\mu_D\) geometric branches. There are \(r_D\) generic incidence points on that support. The nonempty \(K\)-defined inverse image of \(\mathscr D_i\) in the normalization meets every conjugate component. Counting those points gives

\[
d\le\sum_{D\subset R_i}r_D\mu_D
\le\frac12\sum_{D\subset R_i}r_Dm_D=b_i.
\tag{T21}
\]

Here \(\mu\le\mu^2/2\le m/2\) for \(\mu\ge2\). Equality in the second inequality is possible only when every horizontal \(D\) has \(\mu_D=2\) and \(m_D=4\). Then (T14) makes \(b_i=2\sum_Dr_D\) even. Consequently

\[
\boxed{b_i\text{ odd and }d\ge2\Longrightarrow d<b_i.}
\tag{T22}
\]

If both Hessian total degrees are positive, Cauchy--Schwarz and (T5), (T20) additionally give the useful estimate

\[
\boxed{d^2\le
\left(\sum_Dr_D\right)\left(\sum_Dr_D\mu_D^2\right)
\le10b_i.}
\tag{T23}
\]

This does not bound \(b_i\) itself. It bounds possible Stein degrees by the size of each actual connected trace factor.

## 7. The exact two-component remainder is even

Assume residue concentration and \(d=2\). The two-component separation lemma in [trace integrality](tangent-trace-integrality.md#trace-concentration-forces-a-single-connected-exceptional-factor) first gives

\[
B\text{ connected},\qquad
\operatorname{Supp}(\mathscr D)=\operatorname{Supp}(C_1\cap C_2),\qquad
\ell(C_1\cap C_2)\in\{1,2\}.
\tag{T24}
\]

Its applicability is independent of curvilinearity: a numerically three-connected double-component curve would be honestly hyperelliptic, contradicting the positive normalization genera, so the intersection length is at most two.

Suppose \(b>9\). In particular \(b>3\), so by (T13), neither Hessian bundle can have total degree zero. Hence \(T_1,T_2\ge1\). The reduced incidence divisor has exactly

\[
\sum_Dr_D=T_1+T_2
\tag{T25}
\]

distinct geometric generic points. Indeed a general section of \(\omega_B^{-1}|_D=\mathcal O_D(r_D)\) has \(r_D\) distinct zeros; it avoids the finitely many support singularities, and components of degree zero contribute no point. The incidence equation is exactly the source's one, so these counts describe the actual \(\mathscr D\).

By (T24), every point counted in (T25) is a connector, each contributing at least one to the intersection length. Therefore

\[
2\le T_1+T_2\le\ell(C_1\cap C_2)\le2.
\]

Equality holds throughout: \(T_1=T_2=1\), there are exactly two connectors, and each has intersection multiplicity one. The curve is locally planar, so these are ordinary nodes with each \(C_j\) smooth there. The generic tangent curve is smooth away from \(\mathscr D\), so both components are smooth everywhere. They have the same genus \(g\), and

\[
b+1=p_a(C)=2g+1,\qquad\boxed{b=2g.}
\tag{T26}
\]

Thus \(b\) is even. Each Hessian bundle has degree one on exactly one reduced component and zero on every other. If these two components coincide, there is one horizontal component of incidence degree two. Otherwise there are two horizontal components, each of incidence degree one. This proves item 4 without assuming that the connected reduction is smooth or nodal rather than spatial-triple.

We use the conclusion only in the source's \(b>9\) residue-concentrated sector. The elementary exclusion of a trivial Hessian bundle needs \(b>3\): if one is trivial, (T13) only bounds \(b\) by three, and the above two-point count must not be imposed on that small case.

## 8. New bounded/fibered classes

Suppose one connected trace factor has odd prime dimension \(b_i=p\). It is enough to consider \(b>49\), so residue concentration holds. If \(d\ge2\), (T19) and (T22) give

\[
d\mid2p,\qquad d<p.
\]

The only possibility is \(d=2\) (or there is no such integer, when \(p=3\) the same statement still gives just two). Formula (T24) makes \(B\) connected, so the total \(b\) equals \(p\). Since \(b>49>3\), (T26) makes it even, contradicting the odd prime value. Therefore \(d=1\), and the existing three-connected polarization theorem proves (T6).

No Frobenius, Gorenstein or curvilinear property of the global trace algebra is required. The length-three square-zero algebra is therefore covered, while the theorem also applies to arbitrarily large odd prime lengths.

There is a separate easy consequence of (T19). If the gcd of the connected trace lengths is one, then \(d\mid2\). The degree-two case forces \(B\) to be connected by (T24), and then its only trace length is one, incompatible with the assumed \(b>49\). Hence again \(d=1\), proving (T6). In particular two coprime connected trace lengths suffice, with no smooth-support condition.

The one-unibranch-support class was proved in Section 5. These independent arguments extend the previous smooth-connected-reduction theorem to genuine reducible-support sectors and to noncurvilinear trace algebras. The companion full-base theorem goes further and covers the entire retained actual sector. None of the arguments here constructs a retraction onto a singular rational tree.

## A stronger companion bound on the canonical closed fiber

The companion [full-base theorem](tangent-full-base.md) works with the canonical closed fiber

\[
Q_i=B_i/\bigl(\mathfrak m_{A_i}\mathcal O_{B_i}\bigr),
\qquad A_i=H^0(\mathcal O_{B_i}),
\]

rather than only its reduction. It proves \(H^0(\mathcal O_{Q_i})=\mathbf C\), \(H^1(\mathcal O_{Q_i})=0\), and Cohen--Macaulayness. When \(i\) is the residue-selected factor, this is the actual full global base scheme. The cohomology and duality conclusions apply to the canonical closed fiber of every factor.

If both Hessian bundles are nontrivial, its duality budget strengthens (T5) to

\[
\deg_{Q_i}(M_{i,1}M_{i,2})
=\sum_D n_Dr_D\le5,
\qquad
\dim\operatorname{Soc}(A_i)
=\deg_{Q_i}(M_{i,1}M_{i,2})-1\le4,
\tag{T27}
\]

where \(n_D\) is the generic multiplicity of \(Q_i\), not the generally larger \(m_D\) of \(B_i\). If one Hessian bundle is trivial, (T13) gives \(b_i\le3\), so its socle dimension is also at most four. In particular every connected trace factor has socle dimension at most four.

In the large degree-two case of Section 7, (T27) gives \(n_D\le2\) if the two degree-one Hessian marks lie on the same horizontal component. If they lie on two different components, it gives \(n_{D_1}+n_{D_2}\le5\). These are necessary weighted constraints on the full base. They do not assert its local planarity, nor do they bound multiplicities on degree-zero support components.

## Relation to the full-base theorem and the global problem

The preceding arguments supply structural information independently of the companion [full-base theorem](tangent-full-base.md). Before applying that theorem, a would-be nonfibered example with \(b>49\) would have to satisfy all the restrictions above: every connected reduction is a rational incidence tree with at most spatial triple points; every horizontal generic pencil has at least two geometric branches; every connected trace factor has dimension at least four and at most five total reduced Hessian degrees; and odd-prime trace factors and gcd-one combinations are excluded. Degree-zero tree components are not counted by that last degree budget.

For Stein degree two, Section 7 gives the two-node, two-Hessian-mark structure and even \(b\), with the additional weighted constraints (T27). These necessary conditions alone do not prove that the full base quotient is locally planar or that its ordinary blowup is normal canonical. The companion full-base theorem avoids imposing either condition: it uses the socle bound, the actual isolated base ideal, Lech's multiplicity inequality and a smooth principalization with a sectional Clifford argument. Its conclusion removes the remaining large nonfibered cases in the entire retained actual nodal codimension-two kernel sector, including reducible support trees and embedding-dimension-three base points.

Thus the unresolved issue is no longer the reduced support or local planarity within this actual sector. The original problem still requires methods for Calabi--Yau threefolds and equivalences outside that package, in particular an existence mechanism for a suitable kernel or another uniform geometric selector. Neither the full-base theorem nor the present structural results prove universal deformation finiteness.

## Sources and verification boundary

[source]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-source-constraint.md
[trace]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-trace-selection.md
[cfhr]: https://people.dm.unipi.it/franciosi/lavori/embeddings.pdf

- The source constraint and trace selection are pinned above. The source's reduced-\(B\) discussion already uses the genus-zero normalization argument; Section 1 applies it to the reduction of an arbitrary full \(B\), retaining possible non-Gorenstein spatial triple points.
- [Catanese--Franciosi--Hulek--Reid, *Embeddings of curves and surfaces*][cfhr], Lemma 2.4 and Theorem 3.3(b), supply same-dimensional dualizing inclusion and canonical generation on the integral planar components. The theorem statement was checked in the author-hosted manuscript. Numerical two-connectedness is imposed only where it holds; the full reducible \(C\) need not have a generated canonical system at all points.
- The [conductor note](tangent-conductor.md) supplies the positive normalization genera and the exact generic transverse-pencil model. [Trace integrality](tangent-trace-integrality.md) supplies (T15) and the two-component lemma (T24). The [polarization theorem](tangent-curve-polarization.md) supplies the bounded/fibered conclusion once \(d=1\).
- The equal-residue local rings, multidegree calculation, Hessian degree budget, branch count and prime-length deduction are proved explicitly above. The multiplicity step (T20) uses only the usual parameter-ideal equality, monotonicity and power formula in a regular two-dimensional local ring.

No numerical sampling, formal ambient splitting, unproved lci claim for the full base quotient, or curve-realizability assumption is used.
