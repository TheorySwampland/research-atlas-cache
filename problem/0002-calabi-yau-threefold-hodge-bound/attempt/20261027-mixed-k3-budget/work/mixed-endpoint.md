# Mixed K3 endpoint allocation

Date: 2026-10-27. Status: the surface allocation theorem below is proved directly. Its whole-path consequence is a deduction from explicitly listed source-unit MMP, conic, and topology lemmas; those lemmas are not reproved here. This closes the missing **mixed pair** in that geometric reduction, not the unrestricted Calabi–Yau Hodge-bound problem.

## Provenance

The source snapshot is `TheorySwampland/calabi-yau-threefold` at commit `8fd695b4692cba500887221f9a827c61d0c0cb93`, unit `research/calabi-yau-threefold-hodge-bounds`. The relevant notes are:

* [Point or curve Mori base](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-mori-base-curve-bound.md), formulas (MC2)–(MC9), the terminal-polarization construction (MC24)–(MC28), and topology (MC32)–(MC34).
* [Conic base](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md), the bounded-base theorem, discriminant identity (CB6), vertical inequality (CB8), and terminal-conic-topology section.
* [Fano terminal K3 path](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md), coefficient quantization (FT8)–(FT13), coefficient lemma (FT14)–(FT18), and terminal-MMP/topology argument (FT23)–(FT41).

The new step is the mixed allocation estimate. No fibration, bounded polarization, or degeneration is produced for an arbitrary Calabi–Yau threefold.

## Surface theorem

Let $S$ be a smooth projective K3 surface. All identities in this section may be numerical. Fix an integer $r\ge1$, and constants

$$
V\ge162,\qquad D_0\ge2,\qquad C_0>0.
$$

Let $q$ be an integral nef and big divisor with $2\le q^2\le D_0$. Let $n$ be a rational divisor such that

$$
q\cdot n\le C_0,
\qquad n\cdot R\ge0
\quad\text{for every prime curve }R\text{ with }q\cdot R=0.
\tag{ME1}
$$

Assume there are prime-curve occurrences $c_aC_a$, counted with repetitions, with $c_a\ge1/r$, and numbers $0\le\lambda_a\le1$, such that

$$
A_-:=\sum_a\lambda_ac_aC_a,
\qquad
A_+:=\sum_a(1-\lambda_a)c_aC_a
\tag{ME2}
$$

are the indicated effective real divisors. Either of the following two allocation systems is allowed.

**Point/conic system.** There is a nef and big rational class $a$, with $ra$ integral and $a^2\le V$, and $y\ge0$, such that

$$
A_-\equiv a-yq,
\qquad A_+\equiv n+yq.
\tag{ME3}
$$

**Curve/conic system.** There is an integral nonzero nef isotropic fiber class $C$, a rational class $n_C$, and $x,y\ge0$, such that

$$
\begin{gathered}
C^2=0,\qquad d=n_C\cdot C\in\{1,\ldots,9\},\\
q_C=n_C+\alpha C\text{ is nef and big},\qquad
q_C^2=2d^2,\qquad \alpha\ge -V/2,\\
r^3q_C\text{ is integral},\\
A_-\equiv n_C+xC-yq,
\qquad A_+\equiv n+yq-xC.
\end{gathered}
\tag{ME4}
$$

Define uniform constants

$$
\begin{gathered}
T=C_0+\max\{\sqrt{VD_0},9D_0\},\qquad R_0=r^3,\\
J=\left\lceil T+V/2\right\rceil,\qquad D_*=\max\{V,162+18J\},\\
M_*=9691R_0D_*+12921T,\\
G_*=M_*+2rD_*+rT^2.
\end{gathered}
\tag{ME5}
$$

Then

$$
\boxed{\sum_a c_a\le M_*,\qquad
\sum_a c_a g(\widetilde C_a)\le G_* .}
\tag{ME6}
$$

Moreover

$$
0\le q\cdot A_+\le T,
\qquad -\max\{\sqrt{VD_0},9D_0\}\le q\cdot n\le C_0.
\tag{ME7}
$$

In the curve/conic system,

$$
0\le x\le C_0+9D_0,\qquad 0\le y\le9,
\qquad -V/2\le\alpha\le C_0+9D_0+18.
\tag{ME8}
$$

Thus the curve normalization coefficient and the conic anticanonical degree are controlled simultaneously. No upper bound on $q\cdot q_C$ is required.

## Proof for a point endpoint

Put $s=a^2$, $D=q^2$, and $m=a\cdot q$. Intersecting the first effective allocation with the nef class $a$ gives $ym\le s$. Hodge index gives $m^2\ge sD$, and both nef and big classes lie in the same positive cone. Therefore

$$
yD\le\frac{sD}{m}\le\sqrt{sD}\le\sqrt{VD_0}.
\tag{ME9}
$$

This estimate is independent of the denominators of the actual scaling coefficient $y$. One also has $y\le\sqrt{V/2}$, although only (ME9) is needed.

By (ME1) and (ME3),

$$
0\le q\cdot A_+=q\cdot n+yD
\le C_0+\sqrt{VD_0}\le T.
\tag{ME10}
$$

The left inequality yields the lower bound on $q\cdot n$ in (ME7). Every $q$-null root satisfies $A_+\cdot R=n\cdot R\ge0$.

The point allocation has an effective completion in the bounded nef and big class $a$:

$$
a\equiv A_-+yq.
\tag{ME11}
$$

Here $q$ has an effective representative by Riemann–Roch on the K3 surface; in the geometric application it is the pullback of a very ample base divisor. Its representative is chosen once to interpret the right side as an effective real divisor. The denominator of $a$ divides $R_0$ and $a^2\le D_*$.

## Proof for a curve endpoint

Set $e=q\cdot C$. Since $q$ is nef and big and $C$ is nonzero nef isotropic, Hodge index gives $e>0$. Integrality gives $e\ge1$.

Intersect $A_-$ with $C$. The terms in $x$ vanish and

$$
0\le C\cdot A_-=d-ye,
\qquad ye\le d\le9,
\qquad y\le9.
\tag{ME12}
$$

Next intersect $A_+$ with $q$:

$$
0\le q\cdot A_+=q\cdot n+yq^2-xe.
\tag{ME13}
$$

Together with (ME1) and (ME12), this gives

$$
xe\le C_0+yq^2\le C_0+9D_0\le T,
\qquad x\le C_0+9D_0,
\tag{ME14}
$$

and $q\cdot n\ge xe-yq^2\ge-9D_0$. In particular (ME7) follows.

Intersecting $A_-=q_C+(x-\alpha)C-yq$ with $q_C$ gives

$$
0\le2d^2+d(x-\alpha)-y(q_C\cdot q).
\tag{ME15}
$$

The last term is nonpositive. It follows that $\alpha\le x+2d\le C_0+9D_0+18$, completing (ME8).

Choose

$$
\beta=\lceil\max\{0,x-\alpha\}\rceil\le J,
\qquad Q=q_C+\beta C.
\tag{ME16}
$$

Then $Q$ is nef and big, $R_0Q$ is integral, and

$$
Q^2=2d^2+2\beta d\le162+18J\le D_*.
\tag{ME17}
$$

It is an effective completion of the first allocation:

$$
Q-A_-\equiv(\alpha+\beta-x)C+yq,
\qquad \alpha+\beta-x\ge0.
\tag{ME18}
$$

No common denominator for $x$ or $y$ is assumed or needed.

For a $q$-null root $R$, decompose $C=(e/q^2)q+C^\perp$. Since $C^2=0$, the negative definite Hodge-index form on $q^\perp$ gives

$$
0\le C\cdot R\le\sqrt{2e^2/q^2}\le e.
\tag{ME19}
$$

Using the genuine vertical inequality (ME1), rather than discarding a root term, gives

$$
A_+\cdot R=n\cdot R-x(C\cdot R)\ge-xe\ge-T.
\tag{ME20}
$$

This is the root estimate missing from an estimate of $q\cdot A_+$ alone.

## Coefficient estimate

The coefficient lemma for a nef and big rational K3 class $Q$ with $R_0Q$ integral states that every effective real representative of $Q$ has coefficient sum at most $9691R_0Q^2$. A brief derivation is included to make the use explicit.

For a positive-degree prime $D$, $Q\cdot D\ge1/R_0$, so the total positive-degree coefficient is at most $R_0Q^2$. The $Q$-null primes form an ADE configuration of rank at most 19. For a positive-degree prime and a null root, Hodge index and $D^2\ge-2$ give $D\cdot R\le3R_0(Q\cdot D)$. Intersecting the effective representative with all null roots gives the positive Cartan linear system. The maximum inverse-Cartan row sum in total rank at most 19 is 170. Hence its total null-root coefficient is at most $19\cdot170\cdot3R_0Q^2$. Adding the positive-degree coefficient gives $9691R_0Q^2$.

Apply this to the completion in (ME11) or (ME18). Since all added coefficients are nonnegative,

$$
\operatorname{mass}(A_-)\le9691R_0D_*.
\tag{ME21}
$$

For the conic allocation, write

$$
A_+=A_{\rm out}+\sum_j e_jR_j
$$

using every $q$-null prime, with zero coefficient when absent. Since $q$ is integral, (ME7) bounds the positive-degree coefficient sum by $T$. For such a prime $D$, the same Hodge-index calculation gives $D\cdot R_j\le3(q\cdot D)$. The root system satisfies

$$
\mathsf C e=b,\qquad
b_j=A_{\rm out}\cdot R_j-A_+\cdot R_j\le3T+T=4T,
\tag{ME22}
$$

where (ME20) is used in the curve case; the point case satisfies the stronger lower bound zero. Nonnegativity of $\mathsf C^{-1}$ implies

$$
\operatorname{mass}(A_+)\le T+19\cdot170\cdot4T=12921T.
\tag{ME23}
$$

The vector $b$ need not be componentwise nonnegative; its upper bound and the nonnegative inverse suffice. The two allocated coefficients of every occurrence add to $c_a$, even if the same root occurs many times. Thus (ME21) and (ME23) prove the mass estimate in (ME6).

## Genus estimate

Assign each occurrence to a side on which its allocation weight is at least $1/2$. Its allocated coefficient is then at least $c_a/2\ge1/(2r)$.

For occurrences assigned to the completed side $Q$ and with nonnegative square, effectivity and nefness give $Q\cdot C_a\le2rQ^2$. Hodge index yields

$$
\sum_{a\text{ assigned to }-\atop C_a^2\ge0}c_aC_a^2
\le\frac2{Q^2}\sum_a(\text{allocated coefficient})(Q\cdot C_a)^2
\le4rQ^2\le4rD_*.
\tag{ME24}
$$

For occurrences assigned to the conic side, (ME7) gives $q\cdot C_a\le2rT$, whence

$$
\sum_{a\text{ assigned to }+\atop C_a^2\ge0}c_aC_a^2
\le\frac{4rT^2}{q^2}\le2rT^2.
\tag{ME25}
$$

A negative prime curve on a smooth K3 is a smooth rational root; for all other prime curves, normalization genus is at most the arithmetic genus $1+C_a^2/2$. Combining (ME24)–(ME25) with the mass bound proves the genus estimate in (ME6).

## Geometric corollary with declared dependency

Consider a projective SNC path

$$
X_0=V_-\cup U_1\cup\cdots\cup U_k\cup V_+
$$

with smooth projective components, smooth K3 double surfaces, no triple intersections, trivial dualizing sheaf, rationally connected caps, and a proper semistable smoothing with smooth total space and strict smooth projective Calabi–Yau general fiber. Choose **one actual ample rational divisor on the whole central path**, and use its restrictions to select the ordinary cap $K$-MMPs with scaling.

Assume one terminal Mori base is a point or a curve, and the other is a surface of Picard number one. Import the following source-unit conclusions in their stated scopes:

1. The cap/link identities yield the common-K3 effective complementary allocation (ME2)–(ME4), with $r=\operatorname{lcm}(1,\ldots,20)=232792560$, retaining every cap increment and link-defect occurrence. The curve endpoint has exactly the normalized data in (ME4), including $\alpha\ge-V/2$ and the denominator $r^3$.
2. The conic-base theorem supplies bounded base embeddings and constants $D_0,C_0$ satisfying (ME1), together with the identity

   $$
   H_B\cdot\Delta=-4K_B\cdot H_B-q\cdot n.
   \tag{ME26}
   $$

   Because $\rho(B)=1$, the actual nef base term is $yq$; no replacement of that actual term by a new polarization occurs.
3. The source terminal-MMP and link-topology lemmas convert bounded mass, weighted normalization genus, and terminal third Betti numbers into uniform Hodge bounds for the smoothing, without dependence on $k$.

The surface theorem supplies the first two required budgets. Formula (ME7) and the bounded value of $-4K_B\cdot H_B$ give

$$
H_B\cdot\Delta\le T.
\tag{ME27}
$$

The source terminal-conic-topology lemma therefore bounds $b_3$ of the actual conic terminal model. This uses bounded discriminant degree and bounded exceptional-fiber Euler contributions, not boundedness of the conic total space.

At a curve endpoint, (ME8) bounds $\alpha$ on both sides. The source terminal-polarization construction (MC24)–(MC28), now with $A_0=T+18$, produces a uniformly bounded very ample degree on the actual terminal del Pezzo fibration. Thus its third Betti number is bounded. At a point endpoint, terminal-Fano boundedness supplies that terminal Betti bound.

Let $B_T$ bound $b_3$ of all terminal models just obtained. Set

$$
Q_* = \max_{0\le d\le\lceil rM_*\rceil}D'_d+2+19\cdot119,
$$

using the same source-depth point-contraction constants $D'_d$ as in (MC32). The imported topology argument then gives, for example,

$$
\boxed{\begin{aligned}
h^{1,1}(X_t)&\le3+(r+1)M_*,\\
h^{2,1}(X_t)&\le B_T+G_*+\tfrac12rM_*Q_*+21.
\end{aligned}}
\tag{ME28}
$$

All constants are uniform in this geometric class. Original cap normals need not be nef. Arbitrary smooth links, gluing maps, repeated roots, and zero-defect links remain included.

Combining this corollary with the source point/curve and paired Picard-one conic results yields a single stated scope: **each actual terminal Mori base may be a point, a curve, or a surface of Picard number one, in any pairing**. Every surface endpoint must still have Picard number one. Higher-rank conic base terms and production of such a degeneration for arbitrary strict projective Calabi–Yau threefolds remain open.

## What has and has not been checked here

The mixed allocation inequalities, completions, root control, and genus estimates have been derived in full above. They need only the explicit surface assumptions (ME1)–(ME4). The geometric corollary additionally uses the source unit's polarized-MMP normalization, index, conic-base, and topology lemmas. Those geometric statements should retain their provenance and review status when this note is incorporated; the surface argument must not be presented as an independent proof of all of them or as an unconditional solution to the global Hodge-bound problem.
