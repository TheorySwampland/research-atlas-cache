# An orbit-root budget with unequal conic contractions

Date: 2026-10-28 (Asia/Shanghai). Status: direct mass and normalization-genus deduction relative to the pinned conic identity, vertical-normal inequality, and MMP occurrence list. Terminal threefold topology is not asserted in this note. The preceding batch is `6f437932e504f209cc8c2f234bc4479b7534ce77`; the source snapshot remains `8fd695b4692cba500887221f9a827c61d0c0cb93`.

## Statement

Retain the actual paired conic-endpoint setup of [the finite deck-group note](finite-deck-group.md). In particular, the two cap MMPs use one actual central ample rational divisor, and the transported boundary is a smooth projective K3 surface $S$. Write

\[
h_i=f_i|_{T_i}\mu_i:S\longrightarrow B_i,
\qquad n_i=\mu_i^*(T_i|_{T_i}),
\qquad i\in\{-,+\}.
\tag{O1}
\]

Each $h_i$ is generically of degree two. Let $\sigma_i$ be its lifted deck involution, let $E_i$ be the reduced sum of its exceptional prime curves, and let $\Delta_i$ be the reduced conic discriminant on $B_i$. The full actual occurrence divisor is

\[
A:=\sum_a c_aC_a\ge0,\qquad A\equiv n_-+n_+,
\qquad c_a\ge1/r,
\qquad r=\operatorname{lcm}(1,\ldots,20).
\tag{O2}
\]

Every occurrence is retained, including repetitions of the same root and internal-link defects. Define its mass and weighted normalization genus by

\[
M(A)=\sum_a c_a,\qquad
G(A)=\sum_a c_a g(\widetilde C_a).
\tag{O3}
\]

Assume

\[
G=\langle\sigma_-,\sigma_+\rangle\text{ is finite},
\qquad
\mathcal F=\left(\bigcup_{g\in G}g(E_-\cup E_+)\right)_{\rm red}
\text{ has negative-definite intersection matrix}.
\tag{O4}
\]

The empty configuration is allowed. Equality $E_-=E_+$ is not required.

**Theorem.** There are absolute constants bounding $M(A)$, $G(A)$, the total mass of the two full discriminant pullbacks $h_i^*\Delta_i$, and their total weighted normalization genus. These bounds include every root component contracted by the common orbit contraction.

One choice is obtained from the bounded quotient-surface constant $C_Z>0$ constructed below:

\[
\boxed{\begin{aligned}
M(A)&\le M_0:=620224C_Z+25916,\\
G(A)&\le M_0+128rC_Z^2,\\
\sum_iM(h_i^*\Delta_i)&\le2M_0,\\
\sum_iG(h_i^*\Delta_i)&\le2M_0+512C_Z^2.
\end{aligned}}
\tag{O5}
\]

No nefness of $n_i$, of $A$, or of the correction divisor on the orbit roots is imposed. The new ingredient is an equality with an additional effective divisor, followed by an inverse-Cartan estimate on the entire effective left side.

## The quotient before the birational contraction

The lifted involution $\sigma_i$ is nonsymplectic because its rational quotient is birational to the rational surface $B_i$. Its quotient of the smooth K3 is therefore a smooth rational surface:

\[
\pi_i:S\longrightarrow\overline B_i=S/\langle\sigma_i\rangle.
\tag{O6}
\]

Indeed, a nonsymplectic involution has no isolated fixed point: at a fixed point its tangent eigenvalues are $1,-1$, so the quotient is smooth there. Denote the reduced ramification divisor of $\pi_i$ by $R_i$. The fixed curves are smooth and mutually disjoint, and

\[
K_S=\pi_i^*K_{\overline B_i}+R_i,
\qquad \pi_i^*K_{\overline B_i}\equiv-R_i.
\tag{O7}
\]

The morphism $h_i$ is invariant under $\sigma_i$, first on the dense finite locus and hence everywhere. The universal property of the quotient factors it as

\[
h_i=g_i\pi_i,
\qquad g_i:\overline B_i\longrightarrow B_i
\text{ a projective birational morphism}.
\tag{O8}
\]

Its degree is one because $h_i$ and $\pi_i$ have the same generic degree. Moreover,

\[
E_i=\pi_i^{-1}(\operatorname{Exc}(g_i))_{\rm red}.
\tag{O9}
\]

The bases $B_i$ are klt surfaces, by the pinned [conic-base theorem](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md). In particular they are Q-factorial. Thus $\Delta_i$ has a Q-Cartier **total pullback** $h_i^*\Delta_i$. This pullback is effective and has degree zero on every $h_i$-exceptional curve. These facts would fail for the substitute of an arbitrarily chosen strict transform; the total pullback is used throughout.

## The full trace correction

The source conic identity, as a numerical divisor identity on $B_i$, is

\[
(h_i)_*n_i\equiv-4K_{B_i}-\Delta_i.
\tag{O10}
\]

There is a uniquely determined signed rational divisor $D_i$, supported on $E_i$, such that

\[
\boxed{
n_i+\sigma_i^*n_i
\equiv4R_i-h_i^*\Delta_i+D_i.
}
\tag{O11}
\]

Here uniqueness means uniqueness of the exceptional representative of the indicated numerical class. It does not claim that $D_i$ is effective.

To justify the support assertion, put

\[
U_i=(\pi_i)_*n_i+4K_{\overline B_i}+g_i^*\Delta_i
\quad\text{in }N^1(\overline B_i)_{\mathbb Q}.
\tag{O12}
\]

Equation (O10) gives $(g_i)_*U_i\equiv0$. For a birational morphism of projective surfaces with Q-factorial target, the kernel of numerical pushforward is the span of the exceptional prime divisors. Its intersection matrix is negative definite. Consequently $U_i$ has a unique $g_i$-exceptional numerical representative. Pull that representative back through the finite map $\pi_i$; it is supported on (O9). Finally use

\[
\pi_i^*(\pi_i)_*n_i=n_i+\sigma_i^*n_i,
\qquad 4\pi_i^*K_{\overline B_i}\equiv-4R_i
\]

to obtain (O11). This argument is needed: the kernel of pushforward under a generically finite degree-two map also contains anti-invariant classes, so numerical pushforward zero under $h_i$ alone would not establish exceptional support.

## Ramification degree on a root

Let $C$ be a prime component of $E_i$. This configuration is preserved by $\sigma_i$. There are three cases:

| Action on $C$ | Ramification intersection |
| --- | --- |
| $C$ is fixed pointwise | $R_i\cdot C=C^2=-2$ |
| $C$ is preserved but not fixed pointwise | $R_i\cdot C=2$ |
| $\sigma_i(C)\ne C$ | $0\le R_i\cdot C\le C\cdot\sigma_i(C)\le1$ |

In the first case all other fixed curves are disjoint from $C$. In the second case the nontrivial involution of $C\simeq\mathbb P^1$ has two fixed points. At each, its derivative on the tangent to $C$ is $-1$, while the ambient fixed curve has tangent eigenvalue $1$. Hence both intersections are transverse. In the third case every fixed point on $C$ lies on $C\cap\sigma_i(C)$. The two distinct roots belong to a negative-definite configuration, so their intersection is at most one; if it is one, they meet transversely. Therefore in every case

\[
R_i\cdot C\le2.
\tag{O13}
\]

The source vertical-normal inequality (CB8) gives

\[
n_i\cdot C\ge0,\qquad
n_i\cdot\sigma_i(C)\ge0.
\tag{O14}
\]

Since $h_i^*\Delta_i\cdot C=0$, (O11)–(O14) imply

\[
D_i\cdot C\ge-8.
\tag{O15}
\]

Write $D_i=\sum_jd_jC_j$, and let $\mathsf C_i$ be the positive ADE Cartan matrix of $E_i$. Then

\[
\mathsf C_i d\le8\mathbf1.
\]

The inverse matrix has nonnegative entries, and its maximum row sum in total rank at most 19 is 170. Thus

\[
d_j\le1360\quad\text{for every }j.
\tag{O16}
\]

No lower bound on the $d_j$ is required. In particular the divisor

\[
F_i:=h_i^*\Delta_i+1360E_i-D_i
\tag{O17}
\]

is effective, and the full corrected identity is

\[
n_i+\sigma_i^*n_i+F_i
\equiv4R_i+1360E_i.
\tag{O18}
\]

## The common orbit contraction

The reduced orbit configuration $\mathcal F$ is finite and $G$-invariant. By hypothesis its matrix is negative definite; since every prime is a $(-2)$-curve, it is an ADE configuration of rank at most 19.

It has a projective contraction $p:S\to Y$ to a Du Val K3. One construction makes the projectivity explicit. Choose an ample integral divisor $H$, let $\mathsf C$ be the Cartan matrix of $\mathcal F=\sum_{j=1}^sC_j$, and solve

\[
a=\mathsf C^{-1}(H\cdot C_j)_j\ge0,
\qquad L=H+\sum_ja_jC_j.
\tag{O19}
\]

Then $L\cdot C_j=0$, whereas $L\cdot C>0$ for every other prime curve, and $L^2=L\cdot H>0$. A sufficiently divisible integral multiple is nef and big and hence semiample on a K3. Its Stein morphism contracts exactly $\mathcal F$. The usual K3 linear-system facts used here are in [Huybrechts, Chapter 2](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf); the construction does not impose a bound on the initial $H$. Contraction uniqueness makes $p$ equivariant for $G$.

As in [the preceding note](finite-deck-group.md), the group is finite dihedral of order

\[
N=|G|\le16.
\tag{O20}
\]

The action on $Y$ is faithful on its dense smooth open set. Let

\[
\pi:Y\longrightarrow Z=Y/G.
\]

The quotient pair $(Z,\Lambda)$ has $K_Z+\Lambda\sim_{\mathbb Q}0$ and is $1/16$-lc. Indeed, the upstairs Du Val K3 is canonical and each divisorial ramification index is at most 16. The surface $Z$ is rationally connected: the invariant morphism $\pi p$ factors through the rational smooth quotient $\overline B_i$, which dominates $Z$. The factor morphism need not be finite, and no assertion of finiteness is used.

[Birkar, Theorem 1.6](https://arxiv.org/html/2305.18770v2), in dimension two, gives an actually bounded family of such normal $Z$. Here a birational isomorphism in codimension one between normal projective surfaces is an isomorphism. Choose a very ample Cartier $H_Z$ in bounded embeddings and constants $C_Z,D_Z>0$ with

\[
0\le-K_Z\cdot H_Z\le C_Z,\qquad H_Z^2\le D_Z.
\tag{O21}
\]

The bound on $-K_Z\cdot H_Z$ follows from the finite Hilbert data of a bounded family and adjunction for a general hyperplane curve, which avoids the finite singular locus.

Set

\[
q=p^*\pi^*H_Z.
\tag{O22}
\]

It is $G$-invariant, integral, nef and big, with null curves exactly $\mathcal F$, and

\[
q^2=NH_Z^2\ge N\ge2.
\tag{O23}
\]

## Effective averaged domination

Use pullbacks for the action of $G$ on divisor classes and cycles; the group orbit as a set is independent of this convention. Define

\[
A_G=\frac1N\sum_{g\in G}g^*A,
\qquad B_G=\frac1{2N}\sum_{g\in G}g^*(F_-+F_+).
\tag{O24}
\]

Both are effective. Averaging (O18) gives the numerical identity

\[
\boxed{
A_G+B_G\equiv
\frac2N\sum_{g\in G}g^*(R_-+R_+)
+\frac{680}{N}\sum_{g\in G}g^*(E_-+E_+).
}
\tag{O25}
\]

Decompose the effective right side as $D_{\rm out}+D_{\rm root}$, with $D_{\rm root}$ supported on $\mathcal F$ and $D_{\rm out}$ having no such component. Every root coefficient on the right is at most

\[
U:=\frac2N(2N)+\frac{680}{N}(2N)=1364.
\tag{O26}
\]

This counts all orbit multiplicities, including repeated occurrences of the same root in different terms.

Let $R_\pi$ be the ramification divisor of the finite quotient $Y\to Z$, so

\[
K_Y=\pi^*K_Z+R_\pi,
\qquad \pi^*H_Z\cdot R_\pi=-N K_Z\cdot H_Z\le NC_Z.
\tag{O27}
\]

Every nonexceptional component of $g^*R_i$ is fixed by a conjugate involution in $G$, so its image in $Y$ occurs in $R_\pi$ with coefficient at least one. Each $R_i$ is reduced. Summing the $2N$ terms in the first part of (O25) therefore gives

\[
p_*D_{\rm out}\le4R_\pi,
\qquad
q\cdot D_{\rm out}\le4NC_Z=:T.
\tag{O28}
\]

In particular $T\le64C_Z$. No bounded degree of a chosen polarization on either original base was assumed.

## Cartan estimate with an effective complement

**Lemma.** Let $q$ be an integral nef-big class on a smooth projective K3, with null-root configuration of rank at most 19. Suppose effective real divisors satisfy

\[
L\equiv D_{\rm out}+D_{\rm root},
\]

where $D_{\rm out}$ has no null component, $q\cdot D_{\rm out}\le T$, and every coefficient of $D_{\rm root}$ is at most $U$. Then

\[
M(L)\le9691T+19U.
\tag{O29}
\]

There is no hypothesis $L\cdot C_j\ge0$ on the null roots.

**Proof.** Write

\[
L=L_{\rm out}+\sum_j\ell_jC_j,
\qquad D_{\rm root}=\sum_jd_jC_j.
\]

The integral positive $q$-degree of every non-null prime gives

\[
M(L_{\rm out})\le q\cdot L_{\rm out}
=q\cdot D_{\rm out}\le T.
\tag{O30}
\]

If $C$ is a non-null prime and $d=q\cdot C\ge1$, the negative-definite Hodge-index complement of $q$, $C^2\ge-2$, and $q^2\ge2$ imply

\[
0\le C\cdot C_j
\le\sqrt{2d^2/q^2+4}\le3d.
\tag{O31}
\]

Intersecting the numerical identity with the roots gives

\[
\mathsf C(\ell-d)
=\bigl(L_{\rm out}\cdot C_j-D_{\rm out}\cdot C_j\bigr)_j
\le3T\mathbf1.
\tag{O32}
\]

The subtraction is favorable because $D_{\rm out}\cdot C_j\ge0$. Multiplication by the entrywise nonnegative inverse Cartan matrix yields

\[
\ell_j\le d_j+510T\le U+510T.
\]

There are at most 19 roots, so their total mass is at most $19U+9690T$. Combining with (O30) proves (O29). The vector on the right of (O32) need not itself be nonnegative. QED.

Apply this lemma to $L=A_G+B_G$ in (O25). Averaging preserves the mass of an effective divisor, so

\[
M(A)=M(A_G)\le M(L)\le9691T+19U.
\tag{O33}
\]

Also $q\cdot A=q\cdot A_G\le T$. With $T=4NC_Z$, $U=1364$, and $N\le16$, (O33) gives the first line of (O5).

## Genus and full discriminant pullback

Every occurrence of positive $q$-degree satisfies $q\cdot C_a\le rT$. Hodge index and adjunction give

\[
\begin{aligned}
G(A)
&\le M(A)+\frac12\sum_{C_a^2\ge0}c_aC_a^2\\
&\le M(A)+\frac{rT^2}{2q^2}
\le M(A)+8rNC_Z^2
\le M_0+128rC_Z^2.
\end{aligned}
\tag{O34}
\]

Null prime curves are rational roots. Thus the lack of positive $q$-degree on the orbit configuration does not lose any normalization genus.

The effective complement also controls the entire discriminant pullback. From (O17) and (O24),

\[
B_G\ge\frac1{2N}\sum_{g\in G}g^*
\bigl(h_-^*\Delta_-+h_+^*\Delta_+\bigr).
\tag{O35}
\]

Taking mass, and using (O29), yields

\[
\sum_iM(h_i^*\Delta_i)\le2M(L)\le2M_0.
\tag{O36}
\]

All of $1360E_i-D_i$ is supported in the $q$-null configuration. Intersecting (O25) with $q$ therefore retains the sharper accounting identity

\[
\boxed{
q\cdot A+\frac12\sum_iq\cdot h_i^*\Delta_i
=q\cdot D_{\rm out}\le T.
}
\tag{O37}
\]

For a component of $h_i^*\Delta_i$ of positive $q$-degree, the coefficient is a positive integer: such a curve is not $h_i$-exceptional, and over the generic smooth point of a discriminant component the pullback coefficient is the ramification index, either one or two. Coefficients of exceptional roots may be rational, but these roots have genus zero. Apply the same Hodge-index argument to the effective sum of the two pullbacks, whose degree is at most $2T$. It gives

\[
\sum_iG(h_i^*\Delta_i)
\le2M_0+\frac{(2T)^2}{2q^2}
\le2M_0+32NC_Z^2
\le2M_0+512C_Z^2.
\tag{O38}
\]

This proves the remaining lines of (O5). In particular the number of reduced components of the original $\Delta_-\cup\Delta_+$, counted separately on their bases, is bounded by (O36). Their total normalization genus is bounded by (O38): choose one nonexceptional preimage component for each base component and apply Riemann–Hurwitz to its degree-one or degree-two map. Components subsequently collapsed by the common orbit contraction are included, not discarded.

## Scope and next use

The hypothesis weakened here is equality of the two exceptional configurations. Finiteness of the group generated by the two deck involutions and negative definiteness of the **whole group orbit** now suffice for the divisor mass and normalization-genus budgets. Negative definiteness is still a real assumption; an affine or indefinite orbit configuration is not covered.

The proof does not infer nefness of the original normals or of their sum on the common roots. It also does not replace total discriminant pullbacks by strict transforms. Signed exceptional trace corrections are first bounded from above and then absorbed into an effective complement; that is what permits (O32) and retains collapsed discriminant terms.

The companion continuation [Conic discriminant topology with unequal contraction roots](conic-discriminant-root-topology.md) completes the terminal-topology step and the resulting whole-path bound under the same orbit hypothesis. The interface has been checked: (O37) bounds the degree of the reduced inverse image of each strict-transform discriminant; adjoining the endpoint's own exceptional roots controls every contact point; finite quotient and birational Euler formulas then retain the components lost in the common contraction. The terminal-MMP and semistable-smoothing inputs retain their pinned source hypotheses and recorded review status. Universal production of a suitable K3 path remains outside the result.

## Source register

* [Pinned conic-base note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md): the actual divisor pushforward identity (CB6), klt base, and vertical-normal inequality (CB8).
* [Pinned polarized cap MMP](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-cap-polarized-mmp.md) and [pinned terminal-path note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md): the full effective occurrence sum, coefficient floor $1/r$, and rank-19 inverse-Cartan constant 170. Their prior review status is retained.
* [The preceding finite-deck-group note](finite-deck-group.md): finite dihedral order at most 16, the finite-cover discrepancy formula, and the quotient boundedness input. Its Mukai and Burns–Rapoport references are unchanged.
* [Birkar, Theorem 1.6](https://arxiv.org/html/2305.18770v2): the bounded family of rationally connected $1/16$-lc log Calabi–Yau quotient surfaces.
* [Huybrechts, Chapter 2](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf): K3 nef-big semiampleness used only to realize the explicitly constructed contraction in (O19). The finite group, trace correction, ramification-root table, and effective-complement Cartan argument are written out above.
