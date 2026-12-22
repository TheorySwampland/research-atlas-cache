# Negative normal support fixes the entire matching budget

Date: 2026-10-28 (Asia/Shanghai). Status: a new general support theorem and its source-relative topology consequences, pending external mathematical review. The argument uses the actual cap normals, actual curve centers, and actual internal-link defects. It does not replace a shared polarization or assert that normal matching is sufficient for a projective smoothing.

## Result and setup

Let \((V_-^0,S_-)\) and \((V_+^0,S_+)\) be smooth projective threefolds with smooth anticanonical K3 boundaries. Identify their boundaries with one K3 surface \(S\) using the markings under consideration, and write

\[
N_\pm^0=c_1(N_{S_\pm/V_\pm^0})\in\operatorname{Pic}(S).
\tag{NM1}
\]

Suppose that distinct prime curves \(R_1,\ldots,R_s\subset S\) have a negative definite intersection matrix and that

\[
N_-^0+N_+^0\equiv Z_0:=\sum_{\nu=1}^{s}d_\nu R_\nu,
\qquad d_\nu\ge0.
\tag{NM2}
\]

Numerical equivalence suffices. Real coefficients are permitted in this initial condition, although the existence of a matched configuration below will force them to be integers. The empty configuration \(Z_0=0\) is allowed. On a K3, every \(R_\nu\) is a smooth rational \((-2)\)-curve.

Make any finite sequences of ordinary blowups along smooth connected curves in the current boundary of either initial cap. Each strict boundary remains isomorphic to \(S\). Let \(B_\pm\) be the sum of the transported curve centers, retaining every repetition, and let \(V_\pm\) be the resulting caps.

Join \(V_-\) and \(V_+\) by \(k\ge0\) smooth projective K3 links, with no triple intersections and with inverse normal bundles at every double surface. Here the links belong to the precise class used in the pinned source: each \(U_j\) has two disjoint K3 boundaries with
\(K_{U_j}+S_{j,0}+S_{j,\infty}\sim0\), is birational to a \(\mathbb P^1\)-bundle over a K3, and carries the source's orbit identification of its two boundaries. All divisors below are transported to \(S\) by the actual link identifications and gluing maps.

Let \(E_j\) be the actual effective integral normal defect of \(U_j\), and set \(E=\sum_jE_j\). Then

\[
\boxed{B_-+B_++E=Z_0}
\quad\text{as effective divisors, not merely as numerical classes.}
\tag{NM3}
\]

In particular, every cap center and every component of every link defect is one of the curves \(R_\nu\). Put

\[
\mu_0=\operatorname{mass}(Z_0):=\sum_\nu d_\nu,
\qquad b_\pm=\#\{\text{connected cap blowup centers on side }\pm\}.
\tag{NM4}
\]

Existence of such a matched configuration forces all \(d_\nu\) to be nonnegative integers and gives the exact budget

\[
\boxed{
b_-+b_++\operatorname{mass}(E)=\mu_0.
}
\tag{NM5}
\]

Thus all additional cap centers and all link defect curves have genus zero. There is no unbounded repetition of a negative root, even if the path contains arbitrarily many links.

The proof and consequences are given below. The support theorem is elementary and independent of a common pencil, an involution group, the cone of ample cap restrictions, or a cap MMP. Its application to arbitrary links uses the actual effective-defect theorem in the pinned source; it does not assume that arbitrary links factor into boundary blowups.

## 1. An effective class on negative definite support has a unique effective representative

We first prove a surface statement.

**Lemma.** Let \(T\) be a smooth projective surface and let \(R_1,\ldots,R_s\) be distinct prime curves with negative definite intersection matrix. If \(Z_0=\sum_\nu d_\nu R_\nu\), with \(d_\nu\ge0\), and an effective real divisor \(D\) satisfies \(D\equiv Z_0\), then \(D=Z_0\).

Choose an ample integral divisor \(A\), put

\[
M_{\nu\eta}=-R_\nu R_\eta,
\qquad v_\nu=AR_\nu>0,
\qquad a=M^{-1}v.
\tag{NM6}
\]

The matrix \(M\) is positive definite and has nonpositive off-diagonal entries. We include the positivity argument to avoid importing a contraction theorem. Write \(a=a^+-a^-\), with \(a^\pm\) nonnegative and disjointly supported. If \(a^-\ne0\), then

\[
(a^-)^{\mathsf t}Ma
=(a^-)^{\mathsf t}Ma^+-(a^-)^{\mathsf t}Ma^-<0,
\tag{NM7}
\]

because the first term is nonpositive and the second is strictly negative. This contradicts
\((a^-)^{\mathsf t}Ma=(a^-)^{\mathsf t}v>0\). Hence \(a\ge0\); in fact \(a_\nu>0\), since if \(a_\nu=0\), the \(\nu\)-th entry of \(Ma\) would be nonpositive.

The rational divisor

\[
Q=A+\sum_\nu a_\nu R_\nu
\tag{NM8}
\]

therefore satisfies

\[
QR_\nu=0,\qquad
QC\ge AC>0\ \text{for every prime }C\notin\{R_\nu\},
\qquad
Q^2=A^2+v^{\mathsf t}M^{-1}v>0.
\tag{NM9}
\]

Here intersections of distinct prime curves on a smooth surface are nonnegative. Thus \(Q\) is nef and big, and its null prime curves are exactly the specified configuration.

Since \(QD=QZ_0=0\), every prime component of the effective divisor \(D\) is one of the \(R_\nu\). Write \(D=\sum_\nu e_\nu R_\nu\). Intersecting \(D-Z_0\equiv0\) with all \(R_\eta\), and using invertibility of their intersection matrix, gives \(e_\nu=d_\nu\) for every \(\nu\). This proves the lemma. For the empty configuration, use \(Q=A\) directly.

On a K3, each diagonal entry \(R_\nu^2\) is negative. Adjunction and \(p_a(R_\nu)\ge0\) give

\[
R_\nu^2=-2,\qquad p_a(R_\nu)=0,
\tag{NM10}
\]

so \(R_\nu\) is smooth rational. The negative definite subspace has dimension at most \(\rho(S)-1\le19\), although no rank bound is needed for the exact budget.

The lemma concerns actual effective divisors. Numerical equivalence alone cannot hide another effective curve outside the support, and two different effective coefficient vectors on this support cannot have the same numerical class.

## 2. Normal matching and the exact divisor identity

For a double K3 surface \(S=V_1\cap V_2\) in a simple normal crossing threefold with no triple locus, the local equation is \(xy=0\). Changing the two local normal coordinates shows that the local smoothing parameter is a section of

\[
\mathcal T^1|_S
\simeq N_{S/V_1}\otimes N_{S/V_2}.
\tag{NM11}
\]

A semistable smoothing with smooth total space has local equation \(xy=t\), so this parameter is nowhere zero along \(S\). Consequently inverse normal bundles are necessary. This is the normal-matching part of d-semistability. It is not, by itself, a sufficient criterion for a global smoothing or for a common ample bundle.

For one ordinary blowup \(\beta:\widetilde V\to V\) along a smooth curve \(C\subset S\), let \(Q_C\) be the exceptional divisor and \(\widetilde S\) the strict boundary. Since \(C\) is Cartier on the smooth surface \(S\), the map \(\widetilde S\to S\) is an isomorphism. Moreover,

\[
\widetilde S=\beta^*S-Q_C,\qquad
Q_C|_{\widetilde S}=C,\qquad
N_{\widetilde S/\widetilde V}=N_{S/V}-C.
\tag{NM12}
\]

The blowup also preserves \(K_{\widetilde V}+\widetilde S\sim0\), since both canonical discrepancy and boundary multiplicity are one. Applying (NM12) to every actual center gives

\[
N_\pm=N_\pm^0-B_\pm.
\tag{NM13}
\]

For an arbitrary smooth source-class link, the pinned
[link divisor budget](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-divisor-budget.md)
constructs the actual effective integral divisor \(E_j\) satisfying

\[
N_{j,0}+N_{j,\infty}\sim-E_j.
\tag{NM14}
\]

Telescoping inverse normals at the double surfaces therefore gives

\[
N_-+N_+\sim E=\sum_{j=1}^{k}E_j.
\tag{NM15}
\]

This is also equation (20) of the pinned
[link polarization transport note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md).
Combining (NM2), (NM13), and (NM15) yields

\[
B_-+B_++E\equiv Z_0.
\tag{NM16}
\]

Every divisor on the left is effective and integral. The surface lemma now proves (NM3), including the asserted integrality and coefficientwise equality. Taking masses proves (NM5).

A smooth connected curve is irreducible, so each cap blowup consumes exactly one unit of the coefficient budget. If a disconnected smooth center is blown up at once, count its connected components; the same identity applies. Repeated centers are copies of the original curve in the current strict boundary, which remains isomorphic to \(S\), and consume their multiplicity on every occurrence.

Several consequences are immediate:

* If \(Z_0=0\), there are no cap curve blowups and every link has zero defect.
* If there is no internal link, then \(B_-+B_+=Z_0\); precisely \(\mu_0\) connected cap centers are required.
* If the initial caps are not modified, the entire initial normal sum is the actual internal defect \(E=Z_0\).
* For each \(\nu\), the number of cap centers equal to \(R_\nu\), plus its total internal defect multiplicity, is exactly \(d_\nu\).

These are necessary restrictions on the configuration actually being glued. They neither allow negative defect cancellation nor prescribe a new marking or a new polarization.

## 3. The actual polarization transport, with the initial normal retained

Suppose now that the whole normally matched path has an ample rational line bundle. Let \(H_-\) and \(H_+\) be its restrictions to the two cap boundaries, transported to \(S\). For link \(j\), let \(\ell_j>0\) be its degree on a general orbit closure, and put \(L=\sum_j\ell_j\).

The pinned
[polarization transport identity, (21)–(22)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md)
gives an actual effective rational divisor \(Z_{\mathrm{pol}}\) with

\[
H_+-H_-\equiv L N_- -Z_{\mathrm{pol}},
\qquad
0\le Z_{\mathrm{pol}}\le LE.
\tag{NM17}
\]

For \(k=0\), use \(L=E=Z_{\mathrm{pol}}=0\). Substituting the actual cap normal (NM13) gives

\[
\boxed{
H_+-H_-\equiv L N_-^0-T,\qquad
T:=LB_-+Z_{\mathrm{pol}},
}
\tag{NM18}
\]

with the precise coefficientwise interval

\[
\boxed{
LB_-\le T\le L(B_-+E)=L(Z_0-B_+)\le LZ_0.
}
\tag{NM19}
\]

In particular,

\[
H_+-H_-\in
\mathbb Q N_-^0+\operatorname{span}_{\mathbb Q}\{R_1,\ldots,R_s\}.
\tag{NM20}
\]

The term \(L N_-^0\) must be retained. Hypothesis (NM2) controls the sum of the two initial normals, and does not imply that either individual normal lies in the root span.

If, in addition, \(N_-^0\in\operatorname{span}_{\mathbb Q}\{R_\nu\}\), then both initial normals lie there and (NM20) simplifies to

\[
H_+-H_-\in\operatorname{span}_{\mathbb Q}\{R_\nu\}.
\tag{NM21}
\]

More generally, for two numerical curve classes \(C,C'\) satisfying

\[
(C-C')R_\nu=0\ \text{for every }\nu,\qquad
(C-C')N_-^0=0,
\tag{NM22}
\]

equation (NM18) proves the exact equality

\[
H_+C-H_+C'=H_-C-H_-C'.
\tag{NM23}
\]

Thus the actual endpoint polarizations give the same degree comparisons inside any family with constant root-intersection profile and constant \(N_-^0\)-degree. Under (NM21), the latter condition is redundant. This is the interface with the companion
[common-polarization ordering theorem](coble-common-polarization-ordering.md).

No part of this argument substitutes an average polarization, a reflected class, or a new ample chamber for the given ample bundle. In particular, ampleness of the pushforward of a cap polarization after reversing boundary blowups is not assumed.

## 4. A topology budget for arbitrary smooth internal links

For an internal link \(U_j\), denote by \(c_j\) the number of interior fixed curves, by \(2p_j\) the number of isolated fixed points, and by \(g_j\) the sum of the genera of its interior fixed curves. Set \(a_j=c_j+p_j\).

The pinned [link divisor budget](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-divisor-budget.md) supplies

\[
\begin{gathered}
a_j\le\operatorname{mass}(E_j),\qquad
g_j\le\sum_C\operatorname{mult}_C(E_j)\,g(\widetilde C),\\
b_2(U_j)=23+a_j,\qquad b_3(U_j)=2g_j.
\end{gathered}
\tag{NM24}
\]

This statement includes isolated fixed-point contributions and requires no boundary-blowup factorization of \(U_j\). By (NM3) and (NM10), every curve in the right-hand genus sum is smooth rational. Hence

\[
\boxed{
g_j=0\text{ for all }j,\qquad
b_-+b_++\sum_j a_j\le\mu_0.
}
\tag{NM25}
\]

All cap centers are rational as well. The smooth curve blowup cohomology formula therefore gives

\[
b_2(V_\pm)=b_2(V_\pm^0)+b_\pm,\qquad
b_3(V_\pm)=b_3(V_\pm^0).
\tag{NM26}
\]

For the following smoothing corollary, additionally assume
\(b_1(V_-^0)=b_1(V_+^0)=0\), as holds in particular for rationally connected initial caps. This supplementary topological hypothesis is not needed for the preceding support or polarization theorems. Suppose the entire path admits a proper semistable smoothing with smooth total space and strict projective Calabi–Yau general fiber \(X_t\), in the source's setting. Let

\[
\delta:
H^2(V_-)\oplus\bigoplus_{j=1}^{k}H^2(U_j)\oplus H^2(V_+)
\longrightarrow
\bigoplus_{\text{double K3s}}H^2(S)
\tag{NM27}
\]

be the difference-of-restrictions map on full rational cohomology, including the actual gluing maps.

The rank argument in
[the pinned Fano-terminal note, (FT40)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md)
uses only smooth internal-link geometry: restriction from an internal link to its source K3 is surjective. Indeed, resolve its rational orbit projection by \(p:Y\to U_j\), \(q:Y\to S\), taking \(p\) to be an isomorphism near the source open cell. Then \(p_*q^*:H^2(S)\to H^2(U_j)\) is a right inverse to source restriction. The resulting \(22k\) source directions form a triangular block in \(\delta\). Thus

\[
\operatorname{rank}\delta=22k+\kappa,
\qquad 0\le\kappa\le22.
\tag{NM28}
\]

This particular rank argument has no Fano-terminal hypothesis on the caps.

The source
[semistable path formula](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-topology-projectivity.md),
or equivalently (FT41) of the cited note, then gives

\[
\begin{aligned}
h^{1,1}(X_t)
&=b_2(V_-)+b_2(V_+)+\sum_j a_j-\kappa-1,\\
b_3(X_t)
&=b_3(V_-)+b_3(V_+)+2\sum_jg_j+44-2\kappa.
\end{aligned}
\tag{NM29}
\]

Combining (NM25)–(NM29) and \(b_3(X_t)=2+2h^{2,1}(X_t)\) proves

\[
\boxed{
\begin{aligned}
h^{1,1}(X_t)
&\le b_2(V_-^0)+b_2(V_+^0)+\mu_0-\kappa-1,\\
h^{2,1}(X_t)
&=\frac{b_3(V_-^0)+b_3(V_+^0)}2+21-\kappa.
\end{aligned}
}
\tag{NM30}
\]

In particular the number \(k\) of internal links cancels, including any number of zero-defect links. This is a topology bound directly in terms of the initial caps and their negative normal sum. No choice of common genus-one pencil and no exceptional-degree bound \(H\) enter it.

The topological statement is conditional on the indicated smoothing; the support and mass identities (NM3)–(NM5) require only the stated normal-matched component data. Projectivity of each individual component does not by itself supply the shared ample bundle required in §3.

## 5. Application to the marked Coble caps

The actual smooth caps in
[the Coble construction](common-pencil-nontrivial-base-exceptional-bound.md)
have a common abstract boundary \(S\) and

\[
N_\pm^0=2R,\qquad
R^2=-2,\qquad
b_2(V_\pm^0)=12,\qquad
b_3(V_\pm^0)=0.
\tag{NM31}
\]

Here \(R\) is the smooth rational ramification curve. The lifted Coble automorphisms used to change the contraction marking preserve \(R\). Consequently the two initial normal classes, even for the different markings of
[the optimized-pencil obstruction](common-pencil-optimized-degree-obstruction.md), have

\[
Z_0=4R,\qquad \mu_0=4.
\tag{NM32}
\]

The two unmodified caps cannot be glued directly with inverse normals, since \(4R\) is nontrivial. For any normally matched extension of the allowed form, (NM3) forces

\[
\boxed{
B_-+B_++E=4R.
}
\tag{NM33}
\]

Thus every extra cap center is \(R\), every internal defect is supported on \(R\), and the sum of the numbers of additional cap centers and all internal defect multiplicities is exactly four.

Normal matching alone allows repair on an internal link: starting with the split bundle over \(S\) having boundary normals \(-2R,+2R\), four successive blowups of the copy of \(R\) in the second boundary give normals \(-2R,-2R\). This supplies projective components with the required normals; it asserts neither a shared ample bundle on their union nor a smoothing.

For any actual shared ample bundle, (NM21) gives

\[
H_+-H_-\in\mathbb Q R.
\tag{NM34}
\]

Every exceptional root \(C\) coming from a Coble \((-1)\)-curve satisfies \(RC=2\). Equation (NM23) therefore preserves the degree ordering among all such roots. The companion
[ordering theorem](coble-common-polarization-ordering.md)
uses actual ample tests on each cap, including all additional boundary blowups allowed by (NM33), to prove that its selected contraction root is the unique degree minimizer. Different selected roots at the two ends are therefore excluded by a shared ample polarization.

This distinguishes the genuine batch-seven conclusion from a joint-path claim: the former constructs actual individual caps with unbounded exceptional degree, even after optimizing the pencil; it does not construct a jointly polarized path with that growth.

If a path in this Coble class does admit the indicated strict projective Calabi–Yau smoothing, (NM30) specializes to

\[
\boxed{
h^{1,1}(X_t)\le27-\kappa,\qquad
h^{2,1}(X_t)=21-\kappa.
}
\tag{NM35}
\]

The sharper calculation of \(\kappa\) from the common cap restriction image is developed separately in
[negative-support-restriction-rank.md](negative-support-restriction-rank.md).
The general theorem above keeps \(\kappa\) explicit and does not assume that this image is the same at both ends.

## 6. Scope and dependencies

The new independent ingredients are the surface uniqueness lemma, the exact coefficient budget for combined cap blowups and arbitrary internal defects, and its actual-polarization interval (NM19). The topology conclusion combines these with the pinned source's effective-defect, restriction-surjectivity, and smoothing formulas.

The five direct pinned-source dependencies are:

1. [k3-cap-polarized-mmp.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-cap-polarized-mmp.md), especially the distinction between the actual normal and terminal MMP normal, and (KPM20)–(KPM22) for actual joint data.
2. [k3-link-polarization-transport.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md), effective coefficientwise correction and path identity (20)–(22).
3. [link-divisor-budget.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-divisor-budget.md), actual integral link defect and arbitrary-link mass/genus comparison.
4. [link-topology-projectivity.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-topology-projectivity.md), smoothing formula and the need to distinguish component projectivity from the projectivity and smoothability of the glued space.
5. [k3-path-fano-terminal-bound.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md), only the general-link restriction-rank and smoothing formulas (FT40)–(FT41). No Fano-terminal conclusion from that note is imported into the hypotheses here.

The following limitations remain explicit:

* The effective negative definite representative in (NM2) is a hypothesis; the argument does not force an arbitrary pair of cap normals to have such a representative.
* The result permits additional ordinary smooth boundary-curve blowups of specified initial caps. It does not classify all possible birational modifications of arbitrary caps or replace their initial Betti numbers by a universal constant.
* Arbitrary internal links are included only in the source's smooth projective K3-link class. The imported source arguments retain their own mathematical-review status.
* Normal matching is necessary and supplies a divisor budget; it does not prove a shared ample bundle or a semistable smoothing exists.
* The genus-one-pencil obstruction from the preceding batch is still valid for individual marked caps. This note explains why that isolated-cap obstruction does not produce unbounded topology in the negative-support matched-path class.
* No finite numerical examples or lattice experiments are needed for these proofs.

