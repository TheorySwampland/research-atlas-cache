# A common boundary pencil and the general cap fiber

Date: 2026-10-28, Asia/Shanghai. Status: proved descent, paired discriminant budget, and boundedness of the resulting general surface-fiber pairs. No fibration of the Calabi–Yau smoothing is asserted.

## Setting

Use the actual two-cap finite-boundary conic setting of [the full-discriminant allocation note](full-discriminant-allocation.md). Thus the terminal models have conic Mori morphisms
\[
f_i:W_i\longrightarrow B_i,\qquad i=1,2,
\]
smooth anticanonical K3 boundaries \(S_i\sim-K_{W_i}\), and finite degree-two boundary maps \(h_i:S_i\to B_i\). Identify both K3 boundaries with \(S\) by the actual path identifications. The deck involutions are \(\sigma_i\), the normal classes are \(n_i=S_i|_{S_i}\), and the actual cap/link occurrence list satisfies
\[
n_1+n_2=\sum_\alpha c_\alpha C_\alpha\ge0,\qquad c_\alpha\ge1/r. \tag{PF1}
\]
Numerical equality suffices; every prime occurrence and repetition is retained. The source index is \(r=\operatorname{lcm}(1,\ldots,20)\).

Assume there is a common primitive integral nef class
\[
F^2=0,\qquad \sigma_1^*F=\sigma_2^*F=F. \tag{PF2}
\]
Its complete linear system is a genus-one pencil \(p:S\to\mathbb P^1\), by [Huybrechts, Chapter 2, Proposition 3.10](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). This is the boundary alternative isolated in the preceding note.

The source hypotheses imply smoothness of \(W_i,B_i\) here. Finiteness of \(h_i\) precludes exceptional curves in the boundary resolution, so the terminal boundary is smooth; the source ambient-boundary regularity lemma then makes \(W_i\) smooth. A nonsymplectic involution of a smooth K3 has only smooth fixed curves, making its finite quotient \(B_i\) smooth. These bases are rational, as in the source cap reduction. The conic bundle presentation also follows from [Mori–Prokhorov, Corollary 2.4.2](https://www.kurims.kyoto-u.ac.jp/~prims/pdf/44-2/44-2-13.pdf).

Alternatively the proof can be read directly under these smooth conic-bundle hypotheses, with (PF1) as its only input from the paired degeneration.

## Descent of the pencil

Let \(\bar\sigma_i\) be the induced action on the pencil base, and put
\[
q_i:\mathbb P^1\longrightarrow Q_i:=\mathbb P^1/\langle\bar\sigma_i\rangle\simeq\mathbb P^1,\qquad
a_i=\deg q_i\in\{1,2\}. \tag{PF3}
\]
The invariant morphism \(q_i p\) descends through the finite quotient \(h_i\) to a morphism
\[
g_i:B_i\longrightarrow Q_i,\qquad g_i h_i=q_i p. \tag{PF4}
\]
This is actual morphism descent; it does not assert descent of the primitive line bundle \(\mathcal O_S(F)\) in the degree-two base-action case.

The fibers of \(g_i\) are connected. For a general fiber this is immediate: when \(a_i=1\), it is the quotient of one connected genus-one fiber; when \(a_i=2\), it is the quotient of two fibers exchanged by \(\sigma_i\), and either component maps isomorphically onto it. Stein factorization over the normal curve then gives connectedness of every fiber. Equivalently, connectedness follows from relative algebraic closure in the function fields and
\[
\mathbb C(p)\cap\mathbb C(S)^{\sigma_i}=\mathbb C(p)^{\bar\sigma_i}.
\]

For a general fiber \(G_i\) of \(g_i\),
\[
h_i^*G_i\sim a_iF,\qquad g(G_i)=a_i-1. \tag{PF5}
\]
The genus-one assertion when \(a_i=2\) follows from its isomorphism with one upstairs fiber. When \(a_i=1\), the deck involution acts trivially on the pencil base. Its action on the K3 two-form is \(-1\), so its action on the relative one-form of a general fiber is also \(-1\). It has four fixed points on that fiber, whose quotient is therefore \(\mathbb P^1\). A fiberwise translation involution would be symplectic and is excluded by the rational quotient base.

## General surface fiber and boundary

The composite
\[
\pi_i=g_i f_i:W_i\longrightarrow Q_i\simeq\mathbb P^1
\]
is a morphism. A general surface fiber \(V_i=f_i^{-1}(G_i)\) is smooth by generic smoothness, and \(V_i\to G_i\) is a conic bundle. Its actual K3 intersection satisfies
\[
D_i=S_i\cap V_i\sim-K_{V_i}. \tag{PF6}
\]
Indeed the normal line bundle of the fiber divisor \(V_i\) is trivial, so adjunction gives \(K_{V_i}=K_{W_i}|_{V_i}\).

There are two forms:

* For \(a_i=1\), \(G_i\simeq\mathbb P^1\), and \(D_i\) is one smooth connected genus-one curve, a double multisection of \(V_i\to G_i\).
* For \(a_i=2\), \(G_i\) is elliptic, and \(D_i=E_i^++E_i^-\) is the union of two disjoint smooth elliptic sections, corresponding to the two upstairs fibers exchanged by the deck involution.

Write
\[
d_i=F\cdot n_i\in\mathbb Z,\qquad
\delta_i=\Delta_i\cdot G_i\in\mathbb Z_{\ge0}. \tag{PF7}
\]
Here \(\Delta_i\) is the conic discriminant. A general parameter avoids the images of its nodes and the finitely many critical values of its horizontal components. Hence \(G_i\) meets those components transversely. The integer \(\delta_i\) counts the reducible fibers of the surface conic bundle, each consisting of two transverse lines. Vertical discriminant components do not meet this general \(G_i\).

The exact identity is
\[
\boxed{a_id_i=8(2-a_i)-\delta_i.} \tag{PF8}
\]
The source [conic identity (CB6)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md) gives
\[
a_id_i=n_i h_i^*G_i
=G_i(-4K_{B_i}-\Delta_i)
=8(1-g(G_i))-\delta_i,
\]
using \(G_i^2=0\) and adjunction. Independently, \(K_{V_i}^2=D_i^2=a_id_i\), while a conic surface over a genus-\(g\) curve with \(\delta\) simple reducible fibers satisfies
\[
e(V)=4(1-g)+\delta,\qquad \chi(\mathcal O_V)=1-g.
\]
Noether's formula recovers \(K_V^2=8(1-g)-\delta\).

For \(a_i=2\), both boundary sections have the same self-intersection:
\[
(E_i^+)^2_{V_i}=(E_i^-)^2_{V_i}=d_i. \tag{PF9}
\]
Their normal line bundles in \(V_i\) are restrictions of \(\mathcal O_{W_i}(S_i)\) to two fibers of \(p\), and hence both have degree \(F n_i\). In particular, \(\delta_i=-2d_i\) is even in this branch.

## Paired discriminant budget

Intersect the actual effective sum (PF1) with the common nef class \(F\):
\[
0\le d_1+d_2. \tag{PF10}
\]
If \(m=\#\{i:a_i=1\}\), summing (PF8) after division by \(a_i\) gives
\[
\boxed{\frac{\delta_1}{a_1}+\frac{\delta_2}{a_2}\le8m.} \tag{PF11}
\]
Thus every \(\delta_i\le16\), with the following sharper distinction.

| Action on the two pencil bases | Exact budget | Individual consequence |
| --- | --- | --- |
| Both trivial, \((a_1,a_2)=(1,1)\) | \(\delta_1+\delta_2\le16\) | Each rational conic surface has at most 16 reducible fibers. |
| One trivial, one nontrivial, \((1,2)\) | \(\delta_1+\delta_2/2\le8\) | Rational side: \(\delta_1\le8\); elliptic side: \(\delta_2\le16\). |
| Both nontrivial, \((2,2)\) | \(\delta_1+\delta_2\le0\) | \(\delta_1=\delta_2=d_1=d_2=0\). |

In particular,
\[
b_1(V_i)=b_3(V_i)=2(a_i-1),\qquad
b_2(V_i)=2+\delta_i\le18,\qquad p_g(V_i)=0. \tag{PF12}
\]
These formulas also follow from the ruled-model description below.

## Boundedness of the general surface pair

The general pairs \((V_i,D_i)\) actually belong to a bounded projective family.

Choose one irreducible component from each reducible conic fiber. It is a \((-1)\)-curve: if the fiber is \(L+L'\), then \((L+L')L=0\) and \(LL'=1\), giving \(L^2=-1\). Chosen curves in different fibers are disjoint. Contracting them yields a smooth \(\mathbb P^1\)-bundle over \(G_i\) after exactly \(\delta_i\) contractions.

The boundary remains smooth, and its components remain disjoint in the two-section case. Every chosen exceptional curve \(L\) has \(D_iL=(-K_{V_i})L=1\). Thus it meets exactly one boundary branch transversely once. Contraction preserves that branch's smoothness; a boundary component disjoint from \(L\) cannot acquire an intersection with it. The image boundary is again anticanonical.

For completeness, a smooth conic bundle over a complex curve has a rational section by Tsen's theorem, which extends by properness. A smooth \(\mathbb P^1\)-fibration with a section is the projectivization of a rank-two vector bundle, using the relative degree-one line bundle of that section. The field statement is [Stacks Project, Theorem 59.67.10, tag 03RD](https://stacks.math.columbia.edu/tag/03RD), or the trivial-Brauer formulation [tag 03RF](https://stacks.math.columbia.edu/tag/03RF).

### Rational base curve

For \(a_i=1\), the contracted ruled surface is a Hirzebruch surface \(\mathbb F_e\), \(e\ge0\). Its image boundary \(D_i^0\) is a smooth irreducible anticanonical elliptic curve. If \(C_0^2=-e\) is its negative section,
\[
D_i^0C_0=(-K_{\mathbb F_e})C_0=2-e\ge0.
\]
The two curves are distinct, so their intersection cannot be negative. Hence
\[
e\in\{0,1,2\}. \tag{PF13}
\]
Every rational general-fiber pair therefore comes from a smooth member of the fixed anticanonical systems on \(\mathbb F_0,\mathbb F_1,\mathbb F_2\) by at most 16 boundary-point blowups. On the rational side of a mixed-action pair, eight blowups suffice.

### Elliptic base curve

For \(a_i=2\), the contracted ruled surface has two disjoint elliptic sections. The two corresponding quotient line bundles split the rank-two bundle, since their direct sum map is a fiberwise isomorphism. After a line-bundle twist, the pair is
\[
\mathbb P_{G_i}(\mathcal O\oplus L_i)
\quad\text{with its two coordinate sections}. \tag{PF14}
\]
Their self-intersections are \(\ell_i,-\ell_i\), where \(\ell_i=\deg L_i\) after ordering the sections. Let \(k_i^\pm\) count the inverse blowups on them. Then
\[
k_i^++k_i^-=\delta_i,\qquad
\ell_i-k_i^+=d_i,\qquad
-\ell_i-k_i^-=d_i,
\]
where the equality of the original self-intersections uses (PF9). Consequently
\[
2\ell_i=k_i^+-k_i^-,
\qquad |\deg L_i|\le\delta_i/2\le8. \tag{PF15}
\]
Every elliptic general-fiber pair thus comes from one of the split ruled pairs (PF14), with bounded line-bundle degree, by at most 16 boundary-point blowups.

These descriptions prove actual boundedness. The rational branch starts from three fixed surfaces and their anticanonical linear systems. For the elliptic branch, parameterize the base by a smooth plane cubic with a chosen point \(o\). Every line bundle of one of the finitely many degrees \(\ell\in[-8,8]\) is \(\mathcal O(p+(\ell-1)o)\) for some point \(p\) on that cubic. These data give finite-type families of split ruled pairs. A bounded number of blowups along boundary points is then parameterized by a finite sequence of universal boundary families, restricted to the smooth locus. Every actual pair occurs in these projective finite-type families.

If both base actions are nontrivial, \(\delta_i=0\); no blowups occur and
\[
\boxed{(V_i,D_i)\simeq
\bigl(\mathbb P_{G_i}(\mathcal O\oplus L_i),
\text{two coordinate sections}\bigr),
\qquad L_i\in\operatorname{Pic}^0(G_i).} \tag{PF16}
\]

## Horizontal occurrence budget

The actual cap and link occurrence list has the uniform horizontal budget
\[
\boxed{\sum_\alpha c_\alpha(F\cdot C_\alpha)
=d_1+d_2
=8m-\sum_i\delta_i/a_i\le8m\le16.} \tag{PF17}
\]
Every horizontal prime has \(F C_\alpha\ge1\), by integrality. Therefore
\[
\sum_{F C_\alpha>0}c_\alpha\le8m,
\qquad
F C_\alpha\le8mr
\quad\text{for every horizontal occurrence}. \tag{PF18}
\]
For a mixed-action pair the mass bound is eight. If both base actions are nontrivial, every cap increment and link-defect occurrence is vertical for \(p\). The actual coefficients and every repetition are retained.

## Limit of the vertical conclusion

In the two-nontrivial-action case each ramification divisor \(R_i\) is vertical: any fixed point of \(\sigma_i\) lies over one of the two fixed points of \(\bar\sigma_i\) on the pencil base. Thus \(R_i\) is supported in those two fibers. The full identities remain
\[
n_i+\sigma_i^*n_i=4R_i-h_i^*\Delta_i,\qquad n_iF=0. \tag{PF19}
\]

However, \(F^2=0\) makes the horizontal estimate blind to arbitrary multiples of a whole fiber. Also \(n_i\in F^\perp\) does not imply that \(n_i\) is a vertical divisor class: fiber-orthogonal classes can include nonvertical section-difference classes. Averaging only a finite set of fiber components and applying that result to \(n_i\) would therefore require an additional verticality argument. No absolute vertical coefficient bound is claimed here, and whole-fiber multiples have not been removed.

The companion [irreducible-pencil vertical-budget theorem](irreducible-pencil-vertical-budget.md) closes the subcase in which every K3 pencil fiber is irreducible and both base actions are nontrivial. It retains the whole-fiber multiples and uses the actual central polarization to prove $M,G\le8$, without first claiming that the individual normal classes are vertical. Reducible fibers remain outside that additional theorem.

## Scope of the advance

The common boundary pencil now supplies actual morphisms on both terminal caps, whose **general surface-fiber pairs form a bounded family**, with at most 16 conic degenerations and at most 16 boundary blowups. This is stronger than the preceding fixed-pair boundary-fibration alternative. The paired estimate is independent of the degree of the actual central polarization and permits either action on the pencil base.

The proof does not bound the special surface fibers of \(\pi_i\), the full discriminant curves in \(B_i\), or total terminal-threefold topology. It does not show that the terminal cap morphisms pass backward through every original cap MMP, glue across all internal components, or extend to a morphism of the Calabi–Yau smoothing. A boundary pencil and a bounded general cap fiber do not provide those extensions automatically.

