# New correction support permits expanding deck products

Date: 2026-10-28, Asia/Shanghai. Status: a constructive obstruction to removing the exact-cycle hypothesis from the preceding common-polarization theorem. The construction reaches an actual projective, d-semistable, simple-normal-crossing pair with a common ample line bundle. No smoothing is asserted. The calculations are symbolic and form part of the geometric proof; there are no sampled configurations or numerical experiments. This batch prioritizes exploration and author-side checks, without an additional independent-review round.

## 1. The exact-cycle theorem cannot be extended by ampleness alone

The preceding [common-polarization theorem, MP1–25](mixed-ramification-polarization-bound.md) proves finiteness of the two deck involutions when the actual correction cycle is
\[
D=2R_-+2R_+
\quad\text{as an effective divisor}.
\]
Actual normal matching in general gives only linear equivalence. The difference is essential even for the simplest initial canonical caps, with rational quotient \(\mathbb P^2\), no original nodes, no internal links, and only one ordinary smooth boundary-curve blowup on each side.

**Construction theorem.** There are a smooth projective K3 surface \(S\), two smooth canonical double covers \(\pi_i:S\to\mathbb P^2\), and two smooth projective rational threefolds \(V_i\), with \(i\in\{-,+\}\), such that:

- \(S\subset V_i\) is a smooth anticanonical divisor, with the indicated actual boundary markings;
- their normal line bundles are inverse, and ample line bundles \(P_i\) have the same ample restriction to \(S\);
- the two components glue to a projective simple-normal-crossing threefold \(X_0=V_-\cup_SV_+\), with
\[
\omega_{X_0}\simeq\mathcal O_{X_0},\qquad
H^1(X_0,\mathcal O_{X_0})=H^2(X_0,\mathcal O_{X_0})=0,\qquad
\mathcal T^1_{X_0}\simeq\mathcal O_S;
\tag{GC1}
\]
- the deck product has an invariant two-dimensional subspace on which its eigenvalues are
\[
\boxed{7+4\sqrt3,\qquad7-4\sqrt3.}
\tag{GC2}
\]

In particular the product has infinite order and expanding cohomological action. There is not even a nonzero real Néron–Severi class fixed by both involutions. Thus a common invariant big or nef class cannot be deduced from actual inverse normals and common ampleness alone. The statement is stronger than a failure of one proposed averaging formula.

The K3 surface is the classical Wehler incidence model. The new point here is the explicit correction by smooth curves outside the ramification support, together with an actual ampleness certificate and projective gluing. The construction is needed to disprove the unrestricted implication; it is not evidence for an unbounded Hodge sequence.

### Inputs and boundary of the claim

- The canonical cap construction and normal convention are those of [FP6–9](finite-product-ramification-topology.md) and [MP6–13](mixed-ramification-polarization-bound.md).
- The [pinned source transport, (20)–(22)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md) is used only to identify the comparison with the existing path notation. There are no links in the construction, so its polarization comparison is the directly checked equality \(H_+=H_-\).
- The [pinned topology note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-topology-projectivity.md) assumes a proper semistable smoothing with smooth total space before drawing smooth-fiber Hodge conclusions. That assumption is not inferred here from (GC1).
- Huybrechts, [*Lectures on K3 surfaces*, §15.2.5(i), printed p. 318](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), records Wehler's incidence \((1,1)\), \((2,2)\) model and its two covering involutions. The required double-cover and intersection properties are also proved below, without prescribing the Picard lattice or using a period theorem.
- The only ampleness criterion invoked in the new repair lemma is Nakai–Moishezon in arbitrary dimension; see Popa, [*Notes for 483-3: Kodaira dimension of algebraic varieties*, Theorem 5.1, printed p. 16](https://people.math.harvard.edu/~mpopa/483-3/notes.pdf). Both author-hosted sources were directly opened for these locators.

The projective SNC construction is proved directly. Any later invocation of a smoothing theorem, extension of its ample bundle across a smoothing, or application of the source smooth-fiber formulas requires the corresponding additional hypotheses.

## 2. An actual ampleness lemma for a boundary repair

Let \(V\) be a smooth projective threefold, \(S\subset V\) a smooth divisor, and \(C\subset S\) a smooth connected curve. Let
\[
\alpha:\widetilde V=\operatorname{Bl}_C V\longrightarrow V,
\qquad E=\operatorname{Exc}(\alpha),\qquad
\widetilde S=\alpha^*S-E.
\]
The map \(\widetilde S\to S\) is an isomorphism because \(C\) is a Cartier divisor on \(S\).

**Lemma.** Let \(A\) be an ample rational divisor on \(V\), and \(t>0\) rational. If
\[
\left(\alpha^*A+t\widetilde S\right)|_{\widetilde S}
\quad\text{is ample},
\]
then
\[
\boxed{P:=\alpha^*A+t\widetilde S\quad\text{is ample on }\widetilde V.}
\tag{GC3}
\]

**Proof.** First consider any integral curve \(\Gamma\subset\widetilde V\).
If \(\Gamma\subset\widetilde S\), positivity follows from the hypothesis. If \(\Gamma\not\subset\widetilde S\) and \(\alpha(\Gamma)\) is a curve, then
\[
P\Gamma=A\,\alpha_*\Gamma+t\widetilde S\Gamma>0.
\]
If \(\Gamma\) is contracted, it is an exceptional fiber, and
\(\widetilde S\Gamma=1\); thus \(P\Gamma=t>0\).

For an integral surface \(T\ne\widetilde S\),
\[
P^2T=P\,\alpha^*A\,T+tP(\widetilde S\cdot T)>0.
\tag{GC4}
\]
The second term is nonnegative because \(\widetilde S\cdot T\) is an effective curve cycle and \(P\) has positive degree on every curve. The first is strictly positive: intersect \(T\) with the pullback of a general divisor in a sufficiently large very ample multiple of \(A\). The resulting curve cycle is nonempty. Indeed a surface under a blowup along a curve cannot map to a point; if its image is a curve, the ample divisor meets that image and produces exceptional fibers. Positivity on curves now applies. For \(T=\widetilde S\), the hypothesis gives \(P^2T>0\).

Finally,
\[
P^3=P^2\alpha^*A+tP^2\widetilde S>0,
\tag{GC5}
\]
using the just-established positivity on surfaces. After clearing denominators, the curve, surface and threefold inequalities give ampleness by Nakai–Moishezon. This checks all dimensions; strict positivity on curves alone would not have sufficed. \(\square\)

If \(S=-K_V\), its strict transform is still anticanonical:
\[
K_{\widetilde V}+\widetilde S
=\alpha^*(K_V+S)=0,\qquad
N_{\widetilde S/\widetilde V}=N_{S/V}-C.
\tag{GC6}
\]

## 3. A general way to exchange normal corrections between two caps

Suppose \(\pi_i:S\to Y_i\) are smooth canonical double covers of smooth projective rational surfaces for which \(L_i=-K_{Y_i}\) is ample. Set \(R_i=\pi_i^*L_i\). The initial zero-node cap is
\[
f_i:W_i=\mathbb P_{Y_i}(\mathcal O\oplus L_i)\longrightarrow Y_i,
\qquad S_i\in|2\xi_i|,\qquad \xi_i|_S=R_i.
\]
For a rational \(\varepsilon>0\), suppose the integral classes
\[
C_-\sim(2+\varepsilon)R_--\varepsilon R_+,\qquad
C_+\sim(2+\varepsilon)R_+-\varepsilon R_-
\tag{GC7}
\]
have smooth connected representatives. Their sum has exactly the required normal class, even though the actual representatives need not be ramification curves:
\[
C_-+C_+\sim2R_-+2R_+.
\tag{GC8}
\]

Blow up \(W_i\) along \(C_i\), with exceptional divisor \(E_i\) and strict boundary still identified with \(S\). For any rational \(t>0\), use
\[
P_i^0=(2+\varepsilon)t\xi_i+
\varepsilon t f_i^*L_i,\qquad
P_i=\alpha_i^*P_i^0-tE_i.
\tag{GC9}
\]
Then
\[
P_i=\alpha_i^*A_i+tS_i',
\qquad
A_i=\varepsilon t(\xi_i+f_i^*L_i)\text{ ample}.
\tag{GC10}
\]
Here \(\xi_i\) is nef and relatively ample and \(L_i\) is ample; equivalently, \(\xi_i+f_i^*L_i\) is the tautological class of \(L_i\oplus L_i^2\). The boundary restriction is
\[
\boxed{
P_-|_S=P_+|_S=\varepsilon t(R_-+R_+)\text{ ample}.
}
\tag{GC11}
\]
Therefore (GC3) proves that the two actual ambient divisors \(P_i\) are ample. Their normals are
\[
N_i=2R_i-C_i=\varepsilon(R_{-i}-R_i),
\qquad N_-+N_+=0.
\tag{GC12}
\]
Clear denominators to obtain actual ample line bundles with identical restriction.

This is a sufficient construction criterion, not an assertion that the classes (GC7) are integral or have smooth members for arbitrary covers and arbitrary \(\varepsilon\). It shows where new correction support can enter: one can shift a small amount of the other ramification class into each center while keeping an ample common restriction. Section 4 supplies a genuine family satisfying the criterion and having expanding deck product.

## 4. The two double covers on the incidence K3 surface

Let
\[
\mathcal I=\{([x],[y])\in\mathbb P^2\times\mathbb P^{2*}:x\cdot y=0\}.
\]
This is a smooth divisor of bidegree \((1,1)\), and both projections are \(\mathbb P^1\)-bundles. Choose a general divisor of type \((2,2)\), and put
\[
S=\mathcal I\cap Q_{2,2}.
\tag{GC13}
\]
It is smooth by Bertini. Adjunction gives \(K_{\mathcal I}=\mathcal O_{\mathcal I}(-2,-2)\) and \(K_S=0\). The bundle structure gives \(H^q(\mathcal I,\mathcal O_{\mathcal I})=0\) for \(q>0\). The anticanonical exact sequence and Serre duality then give \(H^1(S,\mathcal O_S)=0\) and connectedness, so \(S\) is a K3 surface.

Both projections restrict to finite flat double covers
\[
\pi_-:S\longrightarrow\mathbb P^2,\qquad
\pi_+:S\longrightarrow\mathbb P^{2*}.
\tag{GC14}
\]
Here is why finiteness holds for a general choice. On any projection fiber \(\mathbb P^1\), a \((2,2)\)-equation restricts to an arbitrary quadratic: restriction from the ambient section space is surjective at that fiber. Vanishing identically imposes three independent linear conditions. The fibers form a two-dimensional family, so the incidence of a contained fiber has codimension at least one in the equation space. Avoid this proper locus for both projections, and also the Bertini singular locus. Every fiber of (GC14) is then zero-dimensional of length two. Flatness follows, for example, from the relative Cartier-divisor sequence on the \(\mathbb P^1\)-bundle.

Put \(h_i=\pi_i^*\mathcal O_{\mathbb P^2}(1)\). These line bundles are ample and globally generated. Intersection in the product gives
\[
[S]=(H_-+H_+)(2H_-+2H_+),\qquad
\boxed{h_-^2=h_+^2=2,\qquad h_-h_+=4.}
\tag{GC15}
\]
Each finite flat double cover has trace decomposition
\(\pi_{i*}\mathcal O_S=\mathcal O\oplus L_i^{-1}\). Its canonical formula and \(K_S=0\) give \(L_i=\mathcal O_{\mathbb P^2}(3)\). The branch sextic is smooth: locally the cover is \(z^2=s\), and a singular branch point would make \(S\) singular. Consequently its reduced ramification divisor satisfies
\[
R_i\sim3h_i,\qquad R_-R_+=36.
\tag{GC16}
\]

Let \(\sigma_i\) be the deck involution. The degree-two trace identity on divisor classes is
\[
v+\sigma_i^*v=\pi_i^*\pi_{i*}v=(vh_i)h_i.
\tag{GC17}
\]
The last equality is projection formula on \(\mathbb P^2\). It holds for every real Néron–Severi class by linearity, not only for the span of \(h_-\) and \(h_+\).

In particular,
\[
\sigma_-^*h_+=4h_--h_+,\qquad
\sigma_+^*h_-=4h_+-h_-.
\tag{GC18}
\]
On the ordered basis \((h_-,h_+)\), the two pullbacks and their ordered product have matrices
\[
\sigma_-^*=
\begin{pmatrix}1&4\\0&-1\end{pmatrix},
\qquad
\sigma_+^*=
\begin{pmatrix}-1&0\\4&1\end{pmatrix},
\qquad
\sigma_-^*\sigma_+^*=
\begin{pmatrix}15&4\\-4&-1\end{pmatrix}.
\tag{GC19}
\]
The product has determinant one and trace fourteen, which proves (GC2). Reversing the order gives the inverse and the same pair of eigenvalues. No assumption about the Picard rank of \(S\) enters.

Equation (GC17) also proves
\[
\operatorname{NS}(S)_{\mathbb R}^{\sigma_i}=\mathbb Rh_i,
\qquad
\boxed{\operatorname{NS}(S)_{\mathbb R}^{\langle\sigma_-,\sigma_+\rangle}=0.}
\tag{GC20}
\]
Indeed a fixed class is a scalar multiple of \(h_i\), and (GC15) shows that the two lines are distinct. Thus no common invariant nonzero nef or big class can exist for this pair.

## 5. Smooth foreign centers and the actual common ample bundle

Choose smooth connected curves with
\[
C_-\in|7h_--h_+|,\qquad
C_+\in|7h_+-h_-|.
\tag{GC21}
\]
These curves really exist. By (GC18),
\[
7h_--h_+=3h_-+\sigma_-^*h_+,\qquad
7h_+-h_-=3h_++\sigma_+^*h_-.
\tag{GC22}
\]
Each right side is a sum of ample, globally generated classes. Thus each linear system is ample and globally generated; Bertini gives smooth general members. They are connected, for example by Kodaira vanishing and the divisor exact sequence, and hence irreducible.

The center classes differ from both ramification classes in (GC16). We may and do choose the members without any ramification component. Therefore the actual effective divisor \(C_-+C_+\) has new support, while
\[
C_-+C_+\sim6h_-+6h_+=2R_-+2R_+.
\tag{GC23}
\]
This is the case \(\varepsilon=1/3\) in the general construction criterion, but it admits a particularly simple integral polarization.

Realize each double cover as the smooth anticanonical surface in
\[
f_i:W_i=\mathbb P_{\mathbb P^2}
(\mathcal O\oplus\mathcal O(3))\longrightarrow\mathbb P^2,
\qquad S_i\in|2\xi_i|,\qquad \xi_i|_S=3h_i.
\]
Let \(\alpha_i:V_i=\operatorname{Bl}_{C_i}W_i\to W_i\), and denote the exceptional divisor by \(E_i\). On \(W_i\), let \(H_i=f_i^*\mathcal O_{\mathbb P^2}(1)\), so \(H_i|_S=h_i\). Use the integral line bundle
\[
\boxed{
P_i=5\alpha_i^*\xi_i+\alpha_i^*H_i-2E_i
=\alpha_i^*(\xi_i+H_i)+2S_i'.
}
\tag{GC24}
\]
The class \(\xi_i+H_i\) is ample. To see this without an unspecified large-base-twist constant, \(\xi_i\) is globally generated and its map is an embedding on each bundle fiber; together with the base embedding by \(H_i\), it gives a closed immersion into a product of projective spaces. The pullback of \(\mathcal O(1,1)\) is \(\xi_i+H_i\).

The boundary restrictions are exactly
\[
\boxed{
P_i|_S=16h_i-2(7h_i-h_{-i})
=2(h_-+h_+).
}
\tag{GC25}
\]
They are ample. Lemma (GC3) now certifies the ampleness of the actual \(P_i\) on the blown-up threefolds. It is not merely an ample class on the K3 or a claim that a pushed-down divisor remains ample.

The strict boundaries are anticanonical by (GC6), and their actual normal line bundles are
\[
\boxed{
N_{S/V_-}\simeq\mathcal O_S(h_+-h_-),\qquad
N_{S/V_+}\simeq\mathcal O_S(h_--h_+).
}
\tag{GC26}
\]
Thus the markings give inverse-normal matching as line bundles. Each component is smooth and rational: it is obtained from a projective bundle over \(\mathbb P^2\) by one smooth curve blowup.

## 6. Projective SNC gluing, d-semistability, and the precise stopping point

The matching in (GC25) is an equality of line bundles, not just an equality of intersection numbers. It gives an actual projective gluing. For clarity, choose a sufficiently large common power \(P_i^m\) so that:

1. \(P_i^m\) is very ample;
2. restriction of its sections to \(S\) is surjective;
3. \(\mathcal I_{S/V_i}\otimes P_i^m\) is globally generated.

Serre vanishing and ampleness provide these three conditions. Choose the same basis of \(H^0(S,2m(h_-+h_+))\) on both sides, lift it to the components, and complete it by a basis of each restriction kernel. The two resulting embeddings lie in coordinate projective subspaces whose intersection is the common projective space of boundary sections. Condition 3 says that each component intersects that common subspace scheme-theoretically in exactly \(S\). Their union therefore has precisely the desired identified intersection and is projective.

Locally at \(S\), the completed union ring is
\[
\mathbb C[[z_1,z_2,x,y]]/(xy).
\tag{GC27}
\]
Thus \(X_0=V_-\cup_SV_+\) is simple normal crossing. Its smoothing-direction sheaf is the tensor product of the two normals; (GC26) gives
\[
\mathcal T^1_{X_0}
 =N_{S/V_-}\otimes N_{S/V_+}\simeq\mathcal O_S.
\tag{GC28}
\]
This is d-semistability for the two-component SNC variety. It states a local-to-global necessary compatibility of smoothing directions; it is not used as a sufficient smoothing theorem.

Each \(K_{V_i}+S\) is trivial. Scale the two logarithmic volume forms so that their residues on \(S\) are opposite. The residue description of the dualizing sheaf then gives a nowhere-zero section of \(\omega_{X_0}\), proving its triviality.

The projective-bundle and smooth-blowup formulas give \(H^q(V_i,\mathcal O_{V_i})=0\) for \(q>0\). Applying cohomology to
\[
0\longrightarrow\mathcal O_{X_0}
\longrightarrow\mathcal O_{V_-}\oplus\mathcal O_{V_+}
\longrightarrow\mathcal O_S\longrightarrow0
\]
gives
\[
H^1(X_0,\mathcal O_{X_0})=H^2(X_0,\mathcal O_{X_0})=0,
\qquad H^3(X_0,\mathcal O_{X_0})\simeq\mathbb C.
\tag{GC29}
\]
This proves all the geometric assertions of the construction theorem.

The remaining smoothing interface is explicit: one must invoke and check an appropriate global smoothing theorem for this projective d-semistable SNC threefold, obtain a proper family with smooth total space, and check extension of a polarization and the stipulated strict projective general fiber. No such theorem is invoked here. Consequently neither the source smooth-fiber Hodge formulas nor any claimed Hodge-number pair is attached to this construction.

## 7. What the actual fiber coefficients do and do not control

The construction does not bypass the true local ample tests. For a zero-node canonical cap with an arbitrary sequence of smooth boundary-curve blowups, write the polarization in the total-transform basis as
\[
P=\alpha^*P^0-\sum_{\Gamma,\ell}
d_{\Gamma,\ell}E_{\Gamma,\ell}^{\mathrm{tot}},
\qquad
a=P^0\cdot(\text{a general bundle fiber}).
\]
As in MP10, the general exceptional fibers give
\[
d_{\Gamma,1}>\cdots>d_{\Gamma,b_\Gamma}>0.
\]
There are additional first-occurrence inequalities over a general point of the image of a nonbranch curve. Put \(d_{\Gamma,1}=0\) when that curve is not used as a center. If \(\Gamma\ne\sigma\Gamma\), the original bundle fiber meets the two conjugate curves at separate simple boundary points. It is affected only by the first occurrence of each of them. If \(\Gamma=\sigma\Gamma\) and \(\Gamma\) is not ramification, its first occurrence meets that fiber twice. Hence
\[
\boxed{
d_{\Gamma,1}+d_{\sigma\Gamma,1}<a
\quad(\Gamma\ne\sigma\Gamma),\qquad
2d_{\Gamma,1}<a
\quad(\Gamma=\sigma\Gamma,\ \Gamma\not\subset R).
}
\tag{GC30}
\]
For an own ramification component the contact-two calculation instead gives \(d_1<a\) for one occurrence and \(d_1+d_2<a\) for at least two occurrences. These statements follow by subtracting the actual boundary contact at each blowup; general points avoid all other distinct centers.

The constraints concern first occurrences, or the first two ramification occurrences. They do not bound an arbitrarily repeated curve's total cost \(\sum_\ell d_{\Gamma,\ell}\) by the same constant. Nor do they make the total correction invariant under both deck actions.

In (GC24), the original fiber coefficient is \(a=5\) and the single-center coefficient is \(2\). The center is not invariant under its own involution: from (GC18),
\[
\sigma_i^*C_i\sim3h_i+h_{-i}\ne C_i.
\]
Thus the required first-occurrence inequality holds. The exact weighted restriction calculation is
\[
\Xi_i=16h_i,\qquad \Lambda_i=2C_i,\qquad
\Xi_i-\Lambda_i=2(h_-+h_+).
\tag{GC31}
\]
For the no-link path, source transport is \(H_+=H_-\), and (GC31) supplies it with
\(\Xi_+-\Xi_-=\Lambda_+-\Lambda_-\). The foreign correction classes absorb the whole difference between the two invariant original-cap restriction lines.

Taking the trace under each involution separately does not repair the problem:
\[
C_i+\sigma_i^*C_i\sim10h_i,\qquad
H+\sigma_i^*H=12h_i,\quad H=2(h_-+h_+).
\tag{GC32}
\]
Each trace is positive and invariant under its own deck action. The two invariant lines have zero intersection by (GC20). Thus positivity of the two separate trace averages supplies no simultaneous invariant class.

## 8. Consequence for the continuation strategy

The actual effective-divisor equality in MP is a substantive geometric restriction. Replacing it by numerical or even linear equivalence, while retaining normal matching and an actual common ample line bundle, does not preserve finite deck group, a common nonzero invariant nef class, or cohomological spectral radius at most one.

The constructive repair criterion (GC7)–(GC12) and the boundary ampleness lemma are positive tools for analyzing which foreign corrections can occur. The Wehler family proves that a general attempt to eliminate all such corrections by positivity or by the two individual traces would be false.

The unresolved global questions remain separate: controlling topology for arbitrary effective corrections and more general caps, checking a global smoothing when needed, and finding a reduction that covers all strict projective Calabi–Yau threefolds. No unbounded Hodge family and no counterexample to the original Hodge-boundedness question is constructed here.
