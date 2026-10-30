# Primal translation reduction for bounded abelian-fibre polarization degree

Date: 2026-10-30 (Asia/Shanghai). Status: a constructive refinement of a sector already known to contain finitely many ordinary models. The new ingredient is that the actual regular kernel translations have full-rank displacement for **every relatively big polarization**, not only for the ample divisor used to construct them. This gives an actual reduction of integral ample classes, a finite rational movable envelope, and a finite-history coefficient for members of the original unscaled hyperplane system.

The argument does not bound the generic polarization degree across all ordinary models. It therefore does not solve unrestricted fixed-seed selection. Its qualitative finite-sector consequence is already contained in [horizontal-selection.md](horizontal-selection.md) and [kernel-translation.md](kernel-translation.md). The additional output is a primal marking construction which handles the extra absolute numerical kernel.

## 1. Setup and statement

Let
\[
f:Y\longrightarrow B
\]
be a projective contraction from a smooth strict projective Calabi–Yau threefold to a curve, with geometric generic fibre an abelian surface. A section is not required. Write
\[
\Lambda=N^1(Y)_{\mathbb Z}/\mathrm{torsion},\qquad
V=\Lambda\otimes\mathbb R,\qquad
W=N^1(Y/B)_{\mathbb R},\qquad q:V\to W,
\]
\[
K=\ker q,\qquad \Lambda_B=q(\Lambda),\qquad
C=\overline{\operatorname{Mov}}(Y).
\tag{1.1}
\]
Let \(F\) be the class of a general fibre. Let \(F_0\) be the primitive positive generator of the rank-one lattice \(\Lambda\cap\mathbb RF\). Thus \(F_0\) is a positive rational multiple of \(F\); no primitivity of the actual fibre is assumed. Put
\[
\mathcal L=(K\cap\Lambda)/\mathbb ZF_0,
\qquad r=\operatorname{rank}\mathcal L.
\tag{1.2}
\]
The spaces and lattices are rational, and \(\mathcal L\) is free because \(F_0\) is primitive.

For a marking \(\phi:X\dashrightarrow Y\) and an integral ample divisor \(A_X\) on \(X\), set \(A=\phi_*A_X\) and
\[
Q(qA)=FA^2=(A|_{Y_\eta})^2.
\tag{1.3}
\]
This is a positive integer. The generic restriction of a globally movable class is nef on the abelian surface; a big divisor restricts to a big class on a general fibre. The square is computed on \(Y\), not on a target model on which \(\phi^*F\) might be nonnef.

**Theorem.** For every finite integer \(D\ge1\), there is a finite rational polyhedral cone
\[
P_D\subset C
\tag{1.4}
\]
with the following property. Every supplied marking and integral ample divisor satisfying
\[
0<Q(q\phi_*A_X)\le D
\tag{1.5}
\]
can be re-marked by an actual element of \(\operatorname{Bir}(Y/B)\) so that its ample class lies in \(P_D\). The construction uses a fixed relative reduction cone, finitely many generic-degree lattice classes, and actual products of the regular kernel translations.

Consequently finite generator histories for \(P_D\) give actual selected members of the original seed systems
\[
T\in|\theta^*H|,\qquad (X,\varepsilon_D T)\text{ lc}
\tag{1.6}
\]
for one positive coefficient. The auxiliary ample divisor may be multiplied by one fixed integer in the construction; the prescribed \(H\) and the system in (1.6) are not multiplied.

## 2. The actual translations and their unipotent action

The construction in [kernel-translation.md, §§2–4](kernel-translation.md) gives commuting actual regular automorphisms
\[
g_1,\ldots,g_r\in\operatorname{Aut}(Y/B),
\]
acting trivially on \(W\). For integral \(D_i\in K\) forming a real basis modulo \(\mathbb RF\), and an auxiliary integral ample \(A_0\), they satisfy
\[
g_i^*A_0=A_0+a_iD_i+t_iF,
\qquad a_i>0,
\tag{2.1}
\]
\[
(g_i^*-I)K\subseteq\mathbb RF,
\qquad g_i^*F=F.
\tag{2.2}
\]
In particular each action preserves the filtration
\[
0\subset\mathbb RF\subset K\subset V
\]
and is the identity on every associated quotient. Every product of the \(g_i^*\) is therefore unipotent, with \((h^*-I)^3=0\). The independence of the \(D_i\) and (2.1) show that no nonzero integer exponent vector gives the identity linear action: on \(A_0\) modulo \(\mathbb RF\), its displacement is \(\sum_i n_i a_iD_i\).

These are actual automorphisms, obtained using generic polarization isogenies, vertical fibre geometry and properness of the relative movable projection. The primary inputs are [Li, Theorem 4.9](https://arxiv.org/pdf/2309.04673) and [Kawamata, Lemmas 4.1(3), 4.3 and the relative ample criterion](https://arxiv.org/pdf/alg-geom/9701006). Their regularity is needed below for preservation of the cubic and of the pseudoeffective cone; a formal unipotent matrix would not suffice.

## 3. Full-rank displacement for every relatively big lift

Fix an integral class \(U\) which is globally movable and relatively big. Adding a sufficiently large multiple of the fibre makes \(U\) big on \(Y\). Such addition changes neither its relative class nor any displacement modulo \(\mathbb RF\), so we make that choice once. Set
\[
\delta_i(U)=[g_i^*U-U]\in\mathcal L.
\tag{3.1}
\]
These differences lie in \(K\cap\Lambda\), because the translations act trivially on \(W\).

**Lemma.** The \(r\) vectors \(\delta_i(U)\) are linearly independent over \(\mathbb R\). Thus
\[
\Gamma_U=\sum_i\mathbb Z\delta_i(U)
\subseteq\mathcal L
\tag{3.2}
\]
is a full sublattice of finite index.

**Proof.** Since the matrix is integral, a real dependence would give a nonzero integer dependence. Let \(h=\prod_i g_i^{n_i}\) be the corresponding actual automorphism. The action on \(K/\mathbb RF\) is trivial, so displacements add, and the dependence says
\[
h^*U=U+tF_0
\tag{3.3}
\]
for an integer \(t\). Cubic invariance, \(F_0^2=0\), and relative bigness give
\[
0=(h^*U)^3-U^3=3tF_0U^2,
\qquad F_0U^2>0.
\tag{3.4}
\]
Hence \(t=0\): the linear action fixes the big class \(U\).

The integral stabilizer of an interior point of a closed, pointed, full-dimensional cone is finite. Here the cone is the pseudoeffective divisor cone and \(U\) is an interior point because it is big. For completeness, choose a basis \(e_j\) and small \(\epsilon>0\) with \(U\pm\epsilon e_j\) in that cone. Every stabilizer element sends \(e_j\) to the compact order interval defined by \(U\pm\epsilon v\) lying in the cone. Pointedness makes that interval bounded. Only finitely many integral images of the basis are possible.

It follows that \(h^*\) has finite order. It is unipotent by §2, so it is the identity. Equation (2.1) then forces all \(n_i=0\), a contradiction. This proves the lemma. \(\square\)

The proof does not need \(U\) to be nef on \(Y\), and it does not replace preservation of volume by preservation of the cup-product cubic under a nonregular map: the only maps used in (3.4) are the proved regular translations.

## 4. Bounded generic square gives finite relative lattice data

Use the finite actual relative cone from [Li, Theorem 1.3 and Corollary 6.3](https://arxiv.org/pdf/2309.04673), as in [volume-contact.md](volume-contact.md). Choose a rational polyhedral cone
\[
\Sigma\subseteq\overline{\operatorname{Mov}}(Y/B)
\tag{4.1}
\]
which meets every rational relative movable orbit. Its finitely many generators have actual globally movable integral lifts \(L_i\) after positive scaling and sufficiently large twists from \(B\). Write \(u_i=q(L_i)\).

Each nonzero \(u_i\) has nonzero generic numerical restriction. Indeed, if the effective movable lift restricts numerically to zero, its effective generic divisor is zero, so the line bundle is trivial on the generic fibre and the divisor is vertical. A movable vertical divisor over a curve has numerical class proportional to a whole fibre. To see the latter assertion, rational functions relating vertical divisors restrict to constants on the generic fibre and hence belong to the base function field. Their divisors change the coefficients only by whole fibres; any remaining special-fibre component is fixed in the linear system. Once the fixed components are removed, only whole fibres move. The relative class would therefore be zero, contrary to the choice of generator.

Generic restrictions of the \(u_i\) are nef on the abelian surface. Their pairings are nonnegative, and two nonzero nef classes with zero pairing are proportional isotropic classes by the surface Hodge index theorem. These are exactly the properties used in the K3 lattice argument; that argument does not require a K3 surface here.

After a rational simplicial subdivision, choose a common positive integer \(N\) so that every \(w\in\Sigma\cap\Lambda_B\), on a cone containing it, has an expression
\[
w=\sum_i a_i u_i,
\qquad a_i\in N^{-1}\mathbb Z_{\ge0}.
\tag{4.2}
\]
If \(Q(w)\le D\), positive-square generators have coefficients \(O(\sqrt D)\). An active isotropic generator must pair positively with another active generator, whose coefficient is at least \(1/N\); hence its coefficient is \(O(D)\). All constants depend only on the fixed cones and lifts. Therefore
\[
\mathcal W_D=\{w\in\Sigma\cap\Lambda_B:0<Q(w)\le D\}
\tag{4.3}
\]
is finite, and \(\|w\|\le C(D+\sqrt D)\), exactly as in [volume-contact.md, Lemma 2](volume-contact.md).

There is a small integral-lift issue which is avoided by the fixed integer \(N\), rather than assuming every relative lattice point has an integral movable lift of the desired degree. For each \(w\in\mathcal W_D\), fix an expression (4.2) and set
\[
U_w=\sum_i (Na_i)L_i+n_wF,
\qquad q(U_w)=Nw,
\tag{4.4}
\]
where \(n_w\ge0\) is chosen large enough to make \(U_w\) big. This is an integral movable divisor, and relative bigness supplies such a twist. For a supplied actual ample class, we apply the reduction to \(N A_X\). Its chamber is unchanged; its relative class after the first reduction is \(Nw\). The fixed scaling concerns only this auxiliary ample class, not the original hyperplane system.

## 5. Actual kernel reduction and finite absolute lifts

Fix \(w\in\mathcal W_D\). Apply §3 to \(U_w\), and choose a finite set of representatives \(\mathcal R_w\subset K\cap\Lambda\) for
\[
\mathcal L/\Gamma_{U_w}.
\tag{5.1}
\]
If an integral movable class \(v\) has \(q(v)=Nw\), then \(v-U_w\in K\cap\Lambda\). For every product \(h\) of the translations,
\[
[h^*v-U_w]=[v-U_w]+[h^*U_w-U_w]
\quad\text{in }\mathcal L,
\tag{5.2}
\]
because the action on \(K/\mathbb RF\) is trivial. Full rank supplies actual integer powers sending the right side into one of the finitely many cosets. Thus, after an actual regular re-marking,
\[
h^*v=U_w+R+nF_0,
\qquad R\in\mathcal R_w,\quad n\in\mathbb Z.
\tag{5.3}
\]
This does not undo the first relative reduction: all the \(g_i\) act trivially on \(W\).

For each \(R\in\mathcal R_w\), an actual movable upper lift can be constructed. Choose an integer \(m\ge1\) and an actual product \(h_R\) with
\[
h_R^*U_w=U_w+mR+tF_0.
\tag{5.4}
\]
Such \(m\) exists because the lattice index in (5.1) is finite. Averaging actual movable classes gives
\[
U_w+R+\frac tmF_0
=\left(1-\frac1m\right)U_w+\frac1m h_R^*U_w\in C.
\tag{5.5}
\]
Choose an integer \(b_{w,R}\ge t/m\), and put
\[
V_{w,R}=U_w+R+b_{w,R}F_0\in C.
\tag{5.6}
\]
This is an actual convex-cone construction; it does not assume that an arbitrary lift of a relatively movable numerical class becomes movable merely by twisting.

Choose a fixed ample integral \(H_0\) on \(Y\), and let \(\nu(v)=H_0^2v\). Positivity on the pseudoeffective cone and \(\nu(F_0)>0\) give the lower bound
\[
n\ge\ell_{w,R}:=
\left\lceil-\frac{\nu(U_w+R)}{\nu(F_0)}\right\rceil
\tag{5.7}
\]
for the movable class in (5.3). If \(n\ge b_{w,R}\), it belongs to \(\operatorname{Cone}(V_{w,R},F_0)\). Between \(\ell_{w,R}\) and \(b_{w,R}-1\), there are only finitely many integral candidates.

Let \(\mathcal E_D\) be the resulting finite list of these lower candidates, over all \(w\) and \(R\). Then
\[
P_D=\operatorname{Cone}\left(
F_0,\ V_{w,R}\ (w\in\mathcal W_D,R\in\mathcal R_w),\
E\ (E\in\mathcal E_D\cap C)\right)
\subseteq C
\tag{5.8}
\]
is a finite rational movable envelope containing every selected class in (5.3). Retaining only the movable members of a finite list is an existence construction from finite geometric data. No general decision procedure for movable-cone membership is claimed. Rational movable descent supplies a nef endpoint for each retained generator, as in [dual-selection.md](dual-selection.md).

To finish the theorem, first re-mark the supplied ample divisor by Li's actual relative reduction, replace it by its fixed multiple \(N A_X\), and apply (5.2)–(5.8). Pullback by \(h\) on divisor classes corresponds to composing the marking with \(h^{-1}\); all maps are actual and the ordinary variety \(X\) is unchanged. Since \(P_D\) is a cone, membership of the scaled ample class also gives membership of the unscaled class. This proves (1.4)–(1.5).

## 6. Original-system member and exact scope

Transport the finitely many rational generators of \(P_D\) to the original seed \(Z\), and scale them individually to integral classes \(E_j\). For each, record a finite \(E_j\)-negative history to its nef endpoint \(Z_j\). The finite-history argument in [dual-selection.md](dual-selection.md) bounds all inversions of any selected chamber by the union of those recorded histories. If
\[
B_D=\sum_j
\frac{c_2(Z_j)H_j-c_2(Z)H}{2},
\tag{6.1}
\]
the actual-member construction gives
\[
\varepsilon_D=
\begin{cases}
1,&B_D=0,\\[1mm]
\min\{1,5/(16B_D)\},&B_D>0.
\end{cases}
\tag{6.2}
\]
The chosen effective member lies in \(|\theta^*H|\), with no normality or smoothness requirement. The actual lc-pair bridge then truncates virtual hyperplane flop degrees at \(\lfloor2/\varepsilon_D\rfloor\), and the retained seed budget controls first-twist cohomology and Chern correction. The same envelope meets only finitely many compatible marked ample chambers, hence only finitely many ordinary model types after the actual re-markings.

The mixed inequality already gave
\[
c_\phi(F)\le2\bigl(Q(q\phi_*A_X)-1\bigr),
\tag{6.3}
\]
so bounded generic degree was already a finite sector. The new construction explains how to reduce the **ample class itself** when the absolute numerical kernel is larger than the fibre line. It replaces the qualitative Chern-antichain selection in that sector by finite relative lattice data, full-rank actual translations, convex movable lifts, and recorded histories.

All translations used here preserve the fibre class and its generic square. Neither this construction nor (6.3) gives a bounded degree choice for every ordinary model. Pairwise nonisomorphic models escaping all finite sectors must still have divergent optimized generic degree and divergent optimized fibre-Chern cost. Establishing an absolute degree-lowering mechanism, or covering those remaining models by another actual selector, remains the missing step. Bounded representatives across all birational classes and the original global deformation-finiteness problem remain separate layers.
