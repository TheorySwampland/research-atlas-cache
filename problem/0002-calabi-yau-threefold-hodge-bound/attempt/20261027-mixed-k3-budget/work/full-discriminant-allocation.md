# Full discriminant allocation and a fixed-pair fibration alternative

Date: 2026-10-27. Status: proved numerical recession lemma and fixed-K3, fixed-involution-pair consequence. The resulting bound is not uniform over changing K3 surfaces or involution pairs. A genus-one fibration obtained here is on the boundary K3, not on the Calabi–Yau smoothing.

## Setup and geometric input

Let $S$ be a fixed smooth complex projective K3 surface, and let $\sigma_1,\sigma_2\in\operatorname{Aut}(S)$ be fixed involutions. All divisor identities below are in

$$
V=\operatorname{NS}(S)_{\mathbb R}.
$$

Write $\mathcal E=\overline{\operatorname{Eff}}(S)$ for the closed pseudoeffective cone and $\mathcal N=\operatorname{Nef}(S)$ for the nef cone. Inequality $u\preceq v$ means $v-u\in\mathcal E$. Fix two trace ceilings $K_1,K_2\in V$.

Consider classes $A_i,n_i,b_i$ satisfying

$$
\begin{gathered}
A_1=n_1+b_1-b_2\in\mathcal E,
\qquad A_2=n_2+b_2-b_1\in\mathcal E,\\
b_i\in\mathcal N,\qquad \sigma_i^*b_i=b_i,\\
n_i+\sigma_i^*n_i\preceq K_i.
\end{gathered}
\tag{FD1}
$$

The trace constraint is stronger than a single diagonal degree estimate against a chosen $\sigma_i$-invariant ample class. It is exactly the extra information omitted by [the earlier numerical countermodel](base-term-diagnostic.md).

For the actual finite-boundary conic setting, the constraint has a direct source. Suppose the source-unit cap reduction has a finite degree-two boundary map

$$
h_i:S=T_i\longrightarrow B_i
$$

with deck involution $\sigma_i$, anticanonical normal class $n_i=T_i|_{T_i}$, and effective conic discriminant $\Delta_i$. Finiteness excludes exceptional curves of the boundary resolution, so $S=T_i$ is the smooth boundary. The source [conic discriminant identity (CB6)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md) gives

$$
(h_i)_*n_i=-4K_{B_i}-\Delta_i.
$$

The finite double-cover pull-push identity and the ramification formula give

$$
\begin{aligned}
n_i+\sigma_i^*n_i
&=h_i^*((h_i)_*n_i)\\
&=h_i^*(-4K_{B_i}-\Delta_i)
=4R_i-h_i^*\Delta_i\preceq4R_i,
\end{aligned}
\tag{FD2}
$$

where $R_i$ is the ramification divisor and $K_S=h_i^*K_{B_i}+R_i=0$. Thus one may take $K_i=4R_i$. There is no exceptional-root correction in this finite-map setting. The actual base term $b_i=h_i^*\beta_i$, with $\beta_i$ nef, is invariant under $\sigma_i$. The common-polarization allocation is inherited from the source reduction, rather than replaced by unrelated ample choices.

For nonfinite boundary maps, (FD2) is not asserted: root corrections require separate control. The numerical theorem below is valid whenever (FD1) is established, regardless of its origin.

## Homogeneous recession lemma

**Lemma.** Assume (FD1) with $K_1=K_2=0$. Then

$$
A_1=A_2=n_1=n_2=0,
\qquad b_1=b_2.
\tag{FD3}
$$

The common nef class $b_1=b_2$ may be nonzero. It is necessarily fixed by both involutions.

**Proof.** The cones are preserved by automorphisms. A nef class has nonnegative intersection with every pseudoeffective class. By invariance of $b_i$,

$$
2b_i\cdot n_i=b_i\cdot(n_i+\sigma_i^*n_i)\le0.
\tag{FD4}
$$

Let $s_i=b_i^2$ and $m=b_1\cdot b_2$. Intersecting the two allocations with their respective nef base classes gives

$$
0\le b_i\cdot A_i=b_i\cdot n_i+s_i-m\le s_i-m,
\qquad m\le\min\{s_1,s_2\}.
\tag{FD5}
$$

First dispose of a zero base class. If $b_1=0$, then $n_1=A_1+b_2\in\mathcal E$. Both $n_1+\sigma_1^*n_1$ and its negative belong to $\mathcal E$. The cone is pointed, so their common class is zero; intersecting with an ample divisor shows $n_1=0$. Since $A_1,b_2\in\mathcal E$, both vanish. The same argument then gives $n_2=A_2=0$. The case $b_2=0$ is symmetric.

Suppose now that both base classes are nonzero. If exactly one has square zero, a nonzero nef isotropic class has positive intersection with a nef and big class, contradicting (FD5). If both have positive square, Hodge index and (FD5) give

$$
s_1s_2\le m^2\le\min\{s_1,s_2\}^2\le s_1s_2.
\tag{FD6}
$$

All inequalities are equalities. Hence $s_1=s_2=m$ and Hodge-index equality forces $b_1=b_2$. The allocations now say $n_i=A_i\in\mathcal E$. As in the zero-class argument, the trace inequality forces $A_i=n_i=0$.

The only remaining case is $b_1^2=b_2^2=0$. Nefness and (FD5) give $b_1\cdot b_2=0$. Two nonzero nef isotropic classes with zero intersection lie on the same ray. Write

$$
b_1=xF,\qquad b_2=yF,\qquad x,y>0,
$$

where $F$ is a nonzero real nef class. Each involution fixes $F$, because it fixes its corresponding positive multiple $b_i$. The two trace inequalities become

$$
\begin{aligned}
A_1+\sigma_1^*A_1&\preceq2(x-y)F,\\
A_2+\sigma_2^*A_2&\preceq2(y-x)F.
\end{aligned}
\tag{FD7}
$$

Intersect with any ample divisor. The left sides are pseudoeffective, so the first inequality forces $x\ge y$ and the second forces $y\ge x$. Thus $x=y$, and both effective traces are bounded above by zero. Pointedness gives $A_i=0$, and consequently $n_i=0$. This proves (FD3). $\square$

The lemma excludes every nonzero **linear** scaling model for the mass or the normal classes under the full trace inequalities. It does not by itself establish a uniform bound: the common nef base direction in (FD3) remains a possible limit of sequences in which the base terms grow faster than the allocations.

## Compactness consequence

Fix an integral ample divisor $H$ on $S$. The slice

$$
\{u\in\mathcal E:H\cdot u\le1\}
\tag{FD8}
$$

is compact. Indeed, $H$ lies in the interior of the cone dual to $\mathcal E$, so its degree is strictly positive on every nonzero pseudoeffective class; intersection with $H$ controls any norm on a closed cone slice. The same is true for the nef subcone.

**Proposition.** If (FD1), with fixed $S,\sigma_i,K_i$, admits a sequence for which

$$
H\cdot(A_1+A_2)\longrightarrow\infty,
\tag{FD9}
$$

then there exists a nonzero nef class $b$ fixed by both $\sigma_1$ and $\sigma_2$.

More precisely, along a subsequence, if

$$
t=H\cdot(A_1+A_2+b_1+b_2),
$$

then

$$
\frac{A_i}{t}\longrightarrow0,
\qquad \frac{n_i}{t}\longrightarrow0,
\qquad \frac{b_1}{t},\frac{b_2}{t}\longrightarrow b,
\qquad 2H\cdot b=1.
\tag{FD10}
$$

**Proof.** By (FD9), $t\to\infty$. The compact slices (FD8) give simultaneous limits for $A_i/t$ and $b_i/t$ after passing to a subsequence. The identities $n_i=A_i-b_i+b_j$ also give limits for $n_i/t$.

Divide the trace inequalities by $t$. Since $K_i/t\to0$ and the pseudoeffective cone is closed, the limits satisfy the homogeneous hypotheses. The recession lemma gives vanishing allocation and normal limits, and equal nef base limits. The defining normalization of $t$ gives $2H\cdot b=1$, hence $b\ne0$. Invariance passes to the limit. $\square$

In particular, if the common fixed nef cone is zero, then the whole set of $(A_1,A_2,b_1,b_2)$ satisfying (FD1) is bounded. The same normalization argument applies to an unbounded total degree even without first assuming (FD9).

## Fixed-pair fibration alternative

Let

$$
\Gamma=\langle\sigma_1,\sigma_2\rangle,
\qquad
W=\ker(\sigma_1^*-1)\cap\ker(\sigma_2^*-1)
\subset V.
\tag{FD11}
$$

The fixed subspace $W$ is rational, since the two actions are integral lattice isometries.

**Theorem.** For fixed $S,\sigma_1,\sigma_2,K_1,K_2$, one of the following assertions holds:

1. There is a finite constant $D_H$, depending on this fixed data and $H$, such that every allocation satisfying (FD1) obeys

   $$
   H\cdot(A_1+A_2)\le D_H.
   \tag{FD12}
   $$

2. There is a primitive nonzero integral nef class $F\in\operatorname{NS}(S)$ with

   $$
   F^2=0,\qquad \sigma_1^*F=\sigma_2^*F=F.
   \tag{FD13}
   $$

   Its complete linear system defines a genus-one fibration $S\to\mathbb P^1$, preserved by both involutions.

These alternatives need not be exclusive. The theorem asserts that failure of the fixed-data degree bound forces the invariant genus-one fibration.

**Proof.** Suppose the bound (FD12) fails. The compactness proposition gives $0\ne b\in W\cap\mathcal N$.

We first show that $W$ cannot contain any positive-square vector. If $v\in W$ has $v^2>0$, the stabilizer of $v$ in the real orthogonal group of the Lorentz space $V$ is compact: it acts orthogonally on the negative definite space $v^\perp$. Its intersection with the discrete lattice group $O(\operatorname{NS}(S))$ is finite. The image of $\Gamma$ on $\operatorname{NS}(S)$ is therefore finite.

The kernel of $\operatorname{Aut}(S)\to O(\operatorname{NS}(S))$ is finite, because it fixes an ample line-bundle class and the polarized automorphism group of a K3 surface is finite. This standard fact is recorded in Huybrechts, [*Lectures on K3 Surfaces*, Proposition 5.3.3 and Remark 15.2.2(ii)](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). Thus $\Gamma$ itself is finite.

Choose the integral ample invariant divisor

$$
Q=\sum_{g\in\Gamma}g^*H.
$$

Because $Q$ is fixed by both involutions, the full trace inequalities give

$$
\begin{aligned}
Q\cdot(A_1+A_2)
&=Q\cdot(n_1+n_2)\\
&\le\tfrac12 Q\cdot(K_1+K_2).
\end{aligned}
\tag{FD14}
$$

The right side is fixed. Compactness of the pseudoeffective slice defined by the ample $Q$ then bounds its $H$-degree, contradicting the failure of (FD12). Hence $W$ contains no positive-square vector.

Since $b$ is nef and nonzero, $b^2\ge0$. The absence of a positive-square vector in $W$ forces $b^2=0$. For every $u\in W$, one has $b\cdot u=0$: otherwise

$$
(b+tu)^2=2t(b\cdot u)+t^2u^2
$$

is positive for a sufficiently small $t$ of the appropriate sign, a contradiction. Thus $b$ belongs to the radical of the restricted form on $W$.

That radical is exactly one-dimensional. It is nonzero, and a Lorentz space of signature $(1,\rho-1)$ contains no two-dimensional totally isotropic subspace. Since $W$ and its intersection form are rational, this one-dimensional radical is a rational line. The nef ray through $b$ consequently has a primitive integral generator $F$, proving (FD13).

On a K3 surface a primitive nonzero nef line bundle of square zero is the fiber class of a base-point-free genus-one pencil; see Huybrechts, [Chapter 2, Proposition 3.10](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). The identification $\operatorname{Pic}(S)=\operatorname{NS}(S)$ makes numerical invariance of $F$ actual line-bundle invariance, so each involution acts on the pencil and preserves the resulting fibration. This is preservation of the fibration; pointwise trivial action on its base is not asserted. $\square$

The proof uses no classification of K3 involutions or automorphism groups. The only dynamical conclusion is the invariant genus-one ray forced by failure of a fixed-pair bound.

## Consequence for occurrence mass and genus

Suppose the effective allocations come from the source complementary occurrence list, so

$$
A_1+A_2=\sum_a c_aC_a,
\qquad c_a\ge1/r,
\tag{FD15}
$$

with prime curves and repetitions retained. Whenever (FD12) holds, integrality and ampleness give $H\cdot C_a\ge1$, hence

$$
M:=\sum_a c_a\le D_H.
\tag{FD16}
$$

Also $H\cdot C_a\le rD_H$. For curves of nonnegative square, Hodge index implies

$$
\sum_{C_a^2\ge0}c_aC_a^2
\le\frac1{H^2}\sum_a c_a(H\cdot C_a)^2
\le\frac{rD_H^2}{H^2}.
$$

Negative prime curves on a K3 are rational $(-2)$-curves. Adjunction therefore yields

$$
G:=\sum_a c_a g(\widetilde C_a)
\le D_H+\frac{rD_H^2}{2H^2}.
\tag{FD17}
$$

Thus an unbounded mass or weighted genus for this fixed geometric pair, under the full trace conditions, requires a common invariant genus-one fibration. The earlier diagonal-only countermodel does not survive these conditions.

## Limit of the conclusion

The quantifiers are essential. The constant $D_H$ is for **one fixed** K3 surface, involution pair, and trace ceilings. The compactness proof does not bound it uniformly as the marked lattice, the two finite quotient maps, or their relative position changes. Even on a fixed K3, changing the involution pair is outside the fixed-data conclusion. Therefore this note does not prove the absolute mass bound needed for all higher-rank conic endpoint pairs.

If the common invariant genus-one ray occurs, the note identifies an actual boundary fibration. It does not prove that this pencil extends across a cap, survives every intermediate MMP step, or extends to a fibration of the Calabi–Yau smoothing. That extension is an additional geometric problem. Nor has an unbounded sequence satisfying the full actual cap and smoothing hypotheses been constructed.

The useful narrowing is precise: full discriminant compatibility removes every nontrivial homogeneous allocation direction; failure of a bound for fixed boundary data is confined to a common invariant genus-one boundary pencil. A uniform family argument, or a way to convert that boundary pencil into an already bounded Calabi–Yau fibration branch, remains necessary.
