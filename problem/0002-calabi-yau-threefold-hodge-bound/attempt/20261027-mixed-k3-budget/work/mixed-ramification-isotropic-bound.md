# Uniform topology for mixed vertical ramification

Date: 2026-10-28, Asia/Shanghai. Status: a new source-relative uniform bound for two possibly different canonical-cover ramification divisors. The surface and divisor estimates are proved below; arbitrary-link topology and semistable smoothing retain the pinned source's pending independent review. This note uses general symbolic arguments and the Kodaira fiber table, without numerical examples or computational experiments.

## Main theorem

Let \(S\) be a smooth projective complex K3 surface, equipped with two canonical double covers
\[
\pi_i:S\longrightarrow Y_i,\qquad i\in\{-,+\},
\]
where each \(Y_i\) is smooth projective rational and the branch divisor is smooth and belongs to \(|-2K_{Y_i}|\). Let \(R_i\) be the reduced ramification divisor and \(\sigma_i\) the deck involution.

Use the canonical caps obtained by contracting zero, one, or several pairwise disjoint \((-1)\)-curves on each \(Y_i\), each meeting its branch transversely in two distinct points, and resolving the corresponding nodes of the double cover inside its split \(\mathbb P^1\)-bundle. Allow arbitrary further ordinary blowups along smooth connected curves in the current cap boundaries, and arbitrary smooth K3 links in the pinned source class. Transport every class by the actual boundary markings and link identifications. Assume actual inverse-normal matching at every double surface.

Suppose there is one primitive nef integral class \(F\ne0\) such that
\[
F^2=0,\qquad FR_-=FR_+=0.
\tag{MI1}
\]
Neither equality of the two ramification classes nor preservation of \(F\) by either deck involution is assumed.

If the path admits the source semistable smoothing with smooth total space and strict smooth projective Calabi–Yau general fiber \(X_t\), then
\[
\boxed{
h^{1,1}(X_t)+h^{2,1}(X_t)\le450,\qquad
h^{1,1}(X_t)\le448,\qquad h^{2,1}(X_t)\le20.
}
\tag{MI2}
\]
The constants are not claimed to be sharp.

The same conclusions hold if the intersection matrix of the union of the ramification supports is negative semidefinite. In its negative-definite subcase the stronger sum bound is \(62\); otherwise the support itself supplies the common \(F\) in (MI1).

The complete normal-correction linear system also has the uniform source topology budget
\[
\boxed{A+33G_{\mathrm{eff}}\le612.}
\tag{MI3}
\]
Here \(A\) counts additional cap blowups together with the link second-Betti contributions, and \(G_{\mathrm{eff}}\) counts cap-center and link genera. The improvement from the direct Hodge-sum bound \(634\) to \(450\) uses the Euler number of the same pencil; it does not assert that the coefficient \(612\) in (MI3) can be replaced by \(428\).

## Inputs and source boundaries

All direct source inputs are pinned at [8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds).

- [Link normal and polarization transport](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md), equations (20)–(22), gives the actual integral normal-correction identity.
- [The arbitrary-link divisor budget](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-divisor-budget.md) bounds link topology by coefficient mass and normalization genus of the actual effective defects.
- [The terminal-path note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md), FT40–41, supplies boundary restriction surjectivity and the general chain cohomology formulas. Its separate Fano boundedness assertion is not used.
- [Topology and projectivity](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-topology-projectivity.md), equation (3) and the boundary-blowup discussion, supplies the smoothing and ordinary blowup formulas.

The local dependencies are the [integral fiber classification, IF1–12, IF19–32](isotropic-normal-fiber-budget.md), the [canonical-cap geometry and one-sided rank estimate, NC3–12](canonical-double-cover-cap-topology-bound.md), the zero-or-several-node extension in [FP6–9](finite-product-ramification-topology.md), and [negative-support uniqueness, NM6–9](negative-support-normal-matching-budget.md). Only FP6–9 is used from the finite-product note; its group hypothesis and later topology estimates play no role.

The primary fiber reference is [Huybrechts, *Lectures on K3 surfaces*](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf): Chapter 2, Proposition 3.10, printed p. 32; Chapter 11, Proposition 1.6 and Corollary 1.7, pp. 209–210; Theorem 1.9 and its multiplicity/Euler-number table, pp. 211–212; and Remark 1.12, equation (1.1), p. 213. The last identity is \(\sum_t e(T_t)=24\). The argument below does not require a section or the classification of nonsymplectic invariant lattices.

## 1. Actual cap data and the topology quantity to bound

Write \(r_i=\rho(Y_i)\). The initial caps satisfy
\[
\boxed{
N_{S/V_i^0}=2R_i,\qquad
b_2(V_i^0)=r_i+1,\qquad b_3(V_i^0)=0,\qquad
\dim\operatorname{im}\bigl(H^2(V_i^0,\mathbb Q)\to H^2(S,\mathbb Q)\bigr)=r_i.
}
\tag{MI4}
\]
For completeness, if \(b:Y_i\to B_i\) contracts \(\ell\) selected disjoint curves, the bundle over \(B_i\) has second Betti number \(r_i-\ell+1\), and its \(\ell\) ambient point blowups restore \(r_i+1\). Their boundary restrictions supply the missing \(\pi_i^*E_j\), so the image is exactly \(\pi_i^*H^2(Y_i,\mathbb Q)\). The strict boundary class is \(2\xi-2\sum Q_j\); its restriction is \(2R_i\). The rational base has \(b_1(B_i)=b_3(B_i)=0\); the projective-bundle and ambient point-blowup formulas therefore give \(b_3(V_i^0)=0\). These are precisely the local calculations of FP6–9, including \(\ell=0\).

Let \(B_i\) now denote the actual sum of additional cap boundary-curve centers, counting repetitions, and let \(E_j\) be the actual effective integral defect of link \(j\). The source normal telescope gives
\[
\boxed{
D:=B_-+B_++\sum_jE_j\equiv D_0:=2R_-+2R_+.
}
\tag{MI5}
\]
The letter \(B_i\) in (MI5) denotes a divisor on the identified K3, not the rational base used in the preceding construction paragraph.

For any effective divisor \(D=\sum_C d_CC\), define
\[
\operatorname{mass}(D)=\sum_Cd_C,\qquad
\gamma(D)=\sum_Cd_C\,g(\widetilde C).
\]
Let
\[
A=b_{\mathrm{cap}}+\sum_j a_j,\qquad
G_{\mathrm{eff}}=\sum_{\mathrm{cap\ centers}\ C}g(C)+\sum_jg_j,
\]
where \(b_{\mathrm{cap}}\) is the number of additional cap blowups and the link invariants satisfy \(b_2(U_j)=23+a_j\), \(b_3(U_j)=2g_j\). The source bounds are
\[
A\le\operatorname{mass}(D),\qquad
G_{\mathrm{eff}}\le\gamma(D).
\tag{MI6}
\]

For \(k\) links, write the full restriction-map rank as \(22k+\kappa\). Surjectivity from both ends of each link allows triangular elimination in either direction; hence
\[
\kappa\ge\max(r_-,r_+).
\tag{MI7}
\]
Since the initial caps are rational, the source smoothing identities give
\[
h^{1,1}=r_-+r_++1+A-\kappa,\qquad
h^{2,1}=G_{\mathrm{eff}}+21-\kappa.
\tag{MI8}
\]
Therefore it is enough to control every effective integral representative of \(D_0\), using
\[
\boxed{
h^{1,1}+h^{2,1}
\le22-|r_--r_+|+\operatorname{mass}(D)+\gamma(D).
}
\tag{MI9}
\]
No equality of endpoint restriction images is needed.

## 2. Vertical fixed components and when the involution preserves the pencil

The primitive nef class \(F\) gives a genus-one pencil
\[
p:S\longrightarrow\mathbb P^1,\qquad
T_t=p^*(t)=\sum_C\mu_{tC}C\sim F.
\tag{MI10}
\]
Its fibers are connected and have coprime scheme multiplicities. A prime curve has zero intersection with \(F\) exactly when it is vertical.

The ramification components are smooth and pairwise disjoint on each side. Every such vertical component is either a smooth rational component of a reducible fiber or an entire smooth elliptic fiber. An irreducible singular fiber cannot be a ramification component because its normalization map is not an isomorphism.

Let \(q_i\) and \(e_i\) count the rational and elliptic components of \(R_i\), respectively. Since \(R_i=\pi_i^*(-K_{Y_i})\),
\[
R_i^2=2K_{Y_i}^2=-2q_i,\qquad
r_i=10-K_{Y_i}^2=10+q_i.
\]
Pullback injects \(H^2(Y_i,\mathbb Q)\) into \(\operatorname{NS}(S)_{\mathbb Q}\), so
\[
\boxed{q_i\le10,\qquad R_i^2\ge-20.}
\tag{MI11}
\]

If \(\sigma_iF=F\), its action on the base of \(p\) is nontrivial. Indeed, if the base action were trivial, a general smooth fiber would avoid the vertical fixed divisor and the restricted involution would be free. Its quotient would again have genus one by Riemann–Hurwitz, so its action on the fiber one-form would be the identity. Together with the trivial base action this would make the K3 two-form invariant, contradicting the nonsymplectic deck action. There are no isolated fixed points to avoid separately: the local determinant of the deck action is \(-1\), whereas an isolated involution fixed point has eigenvalues \((-1,-1)\).

Thus, whenever \(\sigma_iF=F\), all components of \(R_i\) lie in the two fixed base fibers. In particular, an elliptic component itself has class \(F\), so its presence forces \(\sigma_iF=F\). It follows that
\[
\boxed{
e_i\le2,\qquad
e_i=2\Longrightarrow q_i=0,\qquad
e_i=1\Longrightarrow
\text{all rational fixed components lie in one other fiber}.
}
\tag{MI12}
\]
Together with (MI11), this gives \(q_i+e_i\le11\).

There is a second useful sufficient condition for preservation:
\[
\boxed{
q_i=10\Longrightarrow \sigma_iF=F.
}
\tag{MI13}
\]
Indeed then \(r_i=20=\rho(S)\). The \(20\)-dimensional pullback of the rational quotient fills \(\operatorname{NS}(S)_{\mathbb Q}\) and is fixed pointwise by \(\sigma_i\). Thus \(\sigma_i\) fixes \(F\). In particular a rational-only ramification divisor with ten components lies in at most two fibers.

Outside these cases the proof makes no assertion that \(FR_i=0\) forces \(\sigma_iF=F\). Verticality alone is sufficient for all subsequent divisor arguments.

## 3. Complete scheme fibers and the two-color constraint

Apply the integral classification IF9–12 to the actual reference divisor \(D_0\). If \(d_{tC}\) is its coefficient on a component of \(T_t\), including zero coefficients, set
\[
k_t^0=
\left\lfloor\min_{C\subset T_t}\frac{d_{tC}}{\mu_{tC}}\right\rfloor,
\qquad
Z_{\mathrm{fix}}=D_0-\sum_tk_t^0T_t,
\qquad
M=\sum_tk_t^0,\qquad K=\operatorname{mass}(Z_{\mathrm{fix}}).
\tag{MI14}
\]
Then \(Z_{\mathrm{fix}}\) has only rational components, and every effective integral representative of \(D_0\) is exactly
\[
\boxed{
D=Z_{\mathrm{fix}}+\sum_tk_tT_t,\qquad
k_t\in\mathbb Z_{\ge0},\qquad \sum_tk_t=M.
}
\tag{MI15}
\]
Equivalently, \(|D_0|=Z_{\mathrm{fix}}+p^*|\mathcal O_{\mathbb P^1}(M)|\). Thus the moving fiber degree is integral. In particular (MI14) retains all fixed residual coefficients on a nonreduced fiber; replacing it by its reduced support is not permitted.

Suppose all components of a reducible fiber belong to \(R_-\cup R_+\). No component can belong to both: every vertex has a neighbor, and that neighbor would have to belong to one of the two sides, contradicting disjointness of components on that side. Every component therefore belongs to exactly one side, and adjacent components belong to different sides. Consequently
\[
\boxed{
d_{tC}=2\text{ for every component},\qquad
\text{the intersection graph is bipartite},\qquad
k_t^0=\left\lfloor\frac2{\max_C\mu_{tC}}\right\rfloor.
}
\tag{MI16}
\]
If a component is absent from the union, \(k_t^0=0\). Shared components can occur in this latter situation and then have coefficient four; they create no exception to the floor rule.

The Kodaira possibilities are now precise:

| Reducible fiber type | Scheme mass \(s_t=\sum_C\mu_{tC}\) | Maximum multiplicity | Positive extraction when fully covered |
| --- | ---: | ---: | --- |
| \(I_{2n}\), \(n\ge1\) | \(2n\) | \(1\) | \(k_t^0=2\), zero fixed remainder |
| \(III\) | \(2\) | \(1\) | \(k_t^0=2\), zero fixed remainder |
| \(I_{2n+1}\), \(n\ge1\), or \(IV\) | \(2n+1\), or \(3\) | \(1\) | Full coverage is impossible: the graph is not bipartite |
| \(I_n^*\), \(n\ge0\) | \(2n+6\) | \(2\) | \(k_t^0=1\), fixed remainder of mass \(4\) |
| \(IV^*,III^*,II^*\) | \(12,18,30\) | \(3,4,6\) | \(k_t^0=0\) |

For \(I_n^*\), the four multiplicity-one components have residual coefficient one and every multiplicity-two component has residual coefficient zero. For the three exceptional starred types, even full reduced support remains fixed because its coefficient two cannot contain a complete scheme fiber.

A smooth elliptic fiber appearing in one ramification divisor contributes two to \(M\), and one appearing in both contributes four. Thus the total contribution from smooth fibers is exactly
\[
M_{\mathrm{ell}}=2(e_-+e_+).
\tag{MI17}
\]
It contributes nothing to \(Z_{\mathrm{fix}}\).

## 4. A uniform coefficient/genus budget before using Euler number

The complete-fiber estimate IF24–28 gives
\[
\operatorname{mass}(D)+33\gamma(D)\le K+34M,\qquad
\gamma(D)\le M.
\tag{MI18}
\]
Here \(34\) bounds the scheme-multiplicity sum of any fiber on a complex K3. It includes the rank bound \(\sum(r_t-1)\le18\).

For the rational part of \(D_0\), count occurrences in \(R_-\) and \(R_+\) separately, so that a shared component counts twice. The per-fiber quantity \(K_t+34k_t^0\) is at most \(34\) times the number of these occurrences:

- a partial or nonextractable fiber contributes only its initial coefficient mass, twice the occurrence number;
- a fully covered reduced fiber of type \(I_{2n}\) or \(III\) contributes \(68\) and consumes at least two components;
- a fully covered \(I_n^*\) contributes \(4+34=38\) and consumes at least five components.

Hence
\[
\boxed{
K+34M\le34(q_-+q_+)+68(e_-+e_+).
}
\tag{MI19}
\]
The following refinements of this coarse inequality handle the endpoint cases.

First suppose \(e_-=e_+=0\). If both \(q_i\le9\), then
\[
K+34M\le612.
\tag{MI20}
\]
If some \(q_i=10\), that side is supported on at most two fibers by (MI13). Every extractable reducible fiber must contain components from both sides, and each has \(k_t^0\le2\). Therefore
\[
M\le4,\qquad K\le2(q_-+q_+)\le40,\qquad
K+34M\le176.
\tag{MI21}
\]
Its Hodge sum is at most \(198\).

Next suppose at least one \(e_i>0\). If some \(e_i=1\), its rational components occupy at most one fiber, so at most one rational fiber can be extracted and its contribution to \(M\) is at most two. If some \(e_i=2\), that side has no rational components, so no rational fiber can be extracted. Together with (MI17) this gives the following valid upper bounds; the pair of elliptic counts is unordered.

| \((e_-,e_+)\) | Bound for \(K\) | Bound for \(M\) | Bound for \(K+34M\) |
| --- | ---: | ---: | ---: |
| \((1,0)\) | \(40\) | \(4\) | \(176\) |
| \((1,1)\) | \(40\) | \(6\) | \(244\) |
| \((2,0)\) | \(20\) | \(4\) | \(156\) |
| \((2,1)\) | \(20\) | \(6\) | \(224\) |
| \((2,2)\) | \(0\) | \(8\) | \(272\) |

In particular,
\[
\boxed{
(e_-+e_+>0)\Longrightarrow
K+34M\le272,\qquad h^{1,1}+h^{2,1}\le294.
}
\tag{MI22}
\]
The table does not claim that every displayed combination is realizable. Its inequalities cover every case permitted by (MI11)–(MI12), without using the finer fixed-locus classification.

Equations (MI18), (MI20)–(MI22) prove (MI3) uniformly. They already imply a Hodge-sum bound \(634\), but that bound spends the largest fiber mass without accounting for the Euler number occupied by that fiber. The next section retains that constraint.

## 5. The Euler bound for the rational regime

Only the case
\[
e_-=e_+=0,\qquad q_-,q_+\le9
\tag{MI23}
\]
can exceed \(294\) in the preceding bounds. The rational quotient has nonempty branch, so there is a rational ramification component. A smooth rational vertical curve belongs to a reducible fiber. Thus, for this particular pencil,
\[
c:=\max_t\operatorname{mass}(T_t)\ge2.
\tag{MI24}
\]
The maximum is attained at a reducible singular fiber.

A smooth fiber has mass plus normalization genus equal to two. Every singular fiber has normalization genus zero. From (MI15) and \(c\ge2\),
\[
\operatorname{mass}(D)+\gamma(D)\le K+cM.
\tag{MI25}
\]
Every fiber extracted from the rational reference \(D_0\) is reducible and has scheme mass at least two. Therefore
\[
K
=2(q_-+q_+)-\sum_tk_t^0s_t
\le2(q_-+q_+)-2M
\le36-2M.
\tag{MI26}
\]
This remains exact at the first equality when some ramification components are shared.

Let \(\mathrm e(T)\) denote the topological Euler number of a fiber. Huybrechts, Chapter 11, Remark 1.12 gives
\[
\sum_{T\ {\rm singular}}\mathrm e(T)=24.
\tag{MI27}
\]
It also follows directly from \(e(S)=24\), additivity of Euler number, and the zero Euler number of the smooth genus-one fibers. In the rational regime every positive \(k_t^0\) comes from one of the reducible types in Section 3 and satisfies \(k_t^0\le\mathrm e(T_t)\). For any chosen singular fiber \(T\), consequently,
\[
\boxed{M\le24-\mathrm e(T)+k_T^0.}
\tag{MI28}
\]
This uses the original divisor \(D_0\). The actual correction \(D\) can move its whole fibers to different points, but the same pencil and its Euler constraint still control \(M\).

Choose \(T\) attaining \(c\). The Kodaira table and (MI16) give:

| Type of the chosen \(T\) | \(c\) | \(\mathrm e(T)\) | Valid bound for \(k_T^0\) | Bound for \((c-2)M\) |
| --- | ---: | ---: | ---: | ---: |
| \(I_n\), \(n\ge2\) | \(n\) | \(n\) | \(2\) | \((n-2)(26-n)\le144\) |
| \(III\) | \(2\) | \(3\) | \(2\) | \(0\) |
| \(IV\) | \(3\) | \(4\) | \(0\) | \(20\) |
| \(I_n^*\), \(n\ge0\) | \(2n+6\) | \(n+6\) | \(1\) | \((2n+4)(19-n)\le220\) |
| \(IV^*\) | \(12\) | \(8\) | \(0\) | \(160\) |
| \(III^*\) | \(18\) | \(9\) | \(0\) | \(240\) |
| \(II^*\) | \(30\) | \(10\) | \(0\) | \(392\) |

The \(I_n\) row deliberately allows \(k_T^0\le2\) even for odd \(n\), where the actual value is zero. Its bound follows from
\[
(n-2)(26-n)=144-(n-14)^2.
\]
For \(I_n^*\), the exact identity
\[
(2n+4)(19-n)=\frac{441-(2n-17)^2}{2}\le220
\]
uses that \(2n-17\) is an odd integer. These are symbolic inequalities for the entire Kodaira families, not a finite sampling of fiber configurations.

The table proves
\[
(c-2)M\le392.
\tag{MI29}
\]
Combining (MI25)–(MI26) now gives
\[
\boxed{
\operatorname{mass}(D)+\gamma(D)
\le K+cM
\le36+(c-2)M
\le428.
}
\tag{MI30}
\]
Thus (MI9) gives the desired Hodge-sum bound \(22+428=450\) in (MI23). Equations (MI21)–(MI22) cover every other vertical ramification case with smaller constants.

The distinction between (MI18) and (MI30) matters: the former controls \(33\) times the genus and gives a universal weighted link budget; the latter controls mass plus genus and uses the geometry of the same pencil to improve the Hodge sum.

## 6. The individual Hodge bounds and actual polarization

In the rational regime (MI23), each extractable fiber consumes at least \(k_t^0\) rational-component occurrences in \(R_-\) and \(R_+\): a reduced extractable fiber has at least two components and \(k_t^0=2\), while an extractable starred fiber has at least five and \(k_t^0=1\). Summing gives
\[
M\le q_-+q_+.
\tag{MI31}
\]
Since \(r_i=10+q_i\), equations (MI6)–(MI8), (MI30) and (MI31) imply
\[
\begin{aligned}
h^{1,1}
&\le11+\min(q_-,q_+)+A
\le20+428=448,\\
h^{2,1}
&\le M+11-\max(q_-,q_+)
\le11+\min(q_-,q_+)\le20.
\end{aligned}
\tag{MI32}
\]

In the rational case with some \(q_i=10\), (MI21) gives \(h^{1,1}\le197\) and \(h^{2,1}\le5\). In the elliptic cases, the table gives \(K+34M\le272\), \(M\le8\), and \(\min(q_-,q_+)\le10\); hence \(h^{1,1}\le293\) and \(h^{2,1}\le19\). These weaker individual bounds already lie below those in (MI2). This finishes the proof of all three bounds.

The divisor estimate actually applies to every effective integral member of \(|D_0|\); it does not assume that such a member is geometrically realizable as cap centers and link defects. Conversely, every actual matched path has the specific member (MI5), so its repeated centers and original defect multiplicities are all counted.

If the path carries one actual ample rational divisor, its endpoint restrictions \(H_\pm\) satisfy the source transport identity
\[
H_+-H_-\equiv L N_- -Z_{\mathrm{pol}},\qquad
0\le Z_{\mathrm{pol}}\le L\sum_j E_j.
\]
All corrections are vertical, and \(N_-=2R_- -B_-\) is vertical too. Therefore
\[
\boxed{FH_+=FH_-.}
\tag{MI33}
\]
This is an identity for the given polarization. The topology proof neither changes that polarization nor infers ambient ampleness or smoothing existence from a numerical surface class.

## 7. Semidefinite ramification support supplies the pencil

Let \(C_1,\ldots,C_s\) be the distinct components of \(R_-\cup R_+\), including each shared component once, and suppose
\[
(C_aC_b)_{a,b}\quad\text{is negative semidefinite}.
\tag{MI34}
\]
Every diagonal entry is nonpositive, so every component has genus zero or one.

If the matrix is negative definite, all components are rational. The negative-support uniqueness theorem applies to the actual positive coefficient divisor \(D_0=2R_-+2R_+\), including coefficient four on shared components. It gives \(D=D_0\) for every effective representative. Thus
\[
\gamma(D)=0,\qquad
\operatorname{mass}(D)=2(q_-+q_+)\le40,\qquad
h^{1,1}+h^{2,1}\le62.
\tag{MI35}
\]

Otherwise the positive primitive kernel argument IF19–23 supplies a whole scheme fiber supported on a connected block with singular intersection matrix. Its primitive class \(F\) is nef and isotropic. Every other connected support block is disjoint from it, hence \(FR_-=FR_+=0\). This is exactly (MI1), so (MI2) applies:
\[
\boxed{
\operatorname{Supp}(R_-\cup R_+)\text{ negative semidefinite}
\Longrightarrow h^{1,1}+h^{2,1}\le450.
}
\tag{MI36}
\]
The same proof gives the individual bounds in (MI2). There is no assumption of a finite deck group, equal ramification classes, an a priori common preserved pencil, or equality of cap restriction images.

## Scope and remaining requirements

The new step is the absolute bound on the full integral correction linear system when two reduced, individually disjoint ramification divisors are vertical for one pencil. Their different classes are retained. The bipartite support constraint controls exactly which complete scheme fibers can move; the Euler constraint bounds how much movable fiber degree can be spent on a fiber of large multiplicity mass.

The theorem applies to the explicit canonical-cover cap construction, its specified boundary blowups, source-class smooth links, and an actual source semistable smoothing. Normal matching alone does not produce a common ample class or a smoothing. No assertion is made that arbitrary Calabi–Yau threefolds admit such a presentation, or that an arbitrary pair of ramification divisors has negative-semidefinite support.

The direct imported sources are precisely the four pinned files listed above. The local cap extension FP6–9 and the earlier integral-fiber, negative-support and rank calculations are used at their stated hypotheses. The general surface proof, the new constants, and their source-relative application remain pending external independent mathematical review.

