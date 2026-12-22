# A numerical obstruction for higher-rank base terms

Date: 2026-10-27. Status: explicit effective K3 allocation countermodel. This is **not** a Calabi–Yau counterexample and does not produce actual cap MMP data. It identifies which abstract numerical inputs cannot by themselves replace the Picard-number-one assumption.

## Question

The source [conic-base note, (CB9)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md) uses effective complementary allocations

$$
A_1=n_1+b_1-b_2=\sum_a\lambda_ac_aC_a,
\qquad
A_2=n_2+b_2-b_1=\sum_a(1-\lambda_a)c_aC_a.
\tag{BD1}
$$

For Picard-number-one bases one has $b_i=x_iq_i$; the Hodge-index determinant then bounds the coefficients $x_i$. Ask whether one can drop that scalar relation and retain only:

* $q_i$ integral nef and big, with uniformly bounded squares;
* uniform individual upper bounds on $q_i\cdot n_i$;
* $b_i$ nef;
* coefficient quantization $c_a\ge1/r$ and complementary weights;
* the vertical inequalities $n_i\cdot R\ge0$ for every $q_i$-null root.

The answer is no. The example below has both $q_i$ ample, fixed classes $q_i$, fixed cross intersection, ample $b_i$, unit original coefficients, and all allocation weights equal to $1/2$. Both total original mass and weighted genus nevertheless diverge.

## K3 surface

Take a smooth double cover

$$
h:S\longrightarrow\mathbb P^1\times\mathbb P^1
$$

branched along a smooth curve of bidegree $(4,4)$. Such a branch exists by Bertini. The double-cover canonical formula gives $K_S\simeq\mathcal O_S$. Moreover

$$
h_*\mathcal O_S\simeq\mathcal O\oplus\mathcal O(-2,-2)
$$

and Künneth give $H^1(S,\mathcal O_S)=0$, so $S$ is a projective K3 surface.

Put

$$
E=h^*\mathcal O(1,0),\qquad F=h^*\mathcal O(0,1).
$$

Then

$$
E^2=F^2=0,\qquad E\cdot F=2.
\tag{BD2}
$$

Both classes are nef, and every integral class $aE+bF$ with $a,b>0$ is ample, being a finite pullback of an ample divisor. No assertion about the complete Picard lattice is needed.

Choose once a general smooth $(1,1)$ curve on the base. Its inverse image is a smooth connected prime curve $C$ with class $E+F$. Its branch divisor has degree eight, so this double cover of $\mathbb P^1$ has genus three. Equivalently, K3 adjunction gives $C^2=4$ and $g(C)=3$.

## Allocation

Fix

$$
q_1=E+F,\qquad q_2=E+2F.
\tag{BD3}
$$

Their numerical data are constant:

$$
q_1^2=4,\qquad q_2^2=8,\qquad q_1\cdot q_2=6.
\tag{BD4}
$$

For every integer $N\ge1$, set

$$
\begin{aligned}
n_1&=6N(E-F),& b_1&=N(E+8F),\\
n_2&=4N(-E+2F),& b_2&=N(6E+F).
\end{aligned}
\tag{BD5}
$$

All four classes are integral, and both $b_i$ are ample. Direct intersection gives

$$
q_1\cdot n_1=q_2\cdot n_2=0.
\tag{BD6}
$$

The two effective allocations in (BD1) are

$$
n_1+b_1-b_2=N(E+F),
\qquad
n_2+b_2-b_1=N(E+F).
\tag{BD7}
$$

Use the actual effective divisors $A_1=A_2=NC$. Realize the complementary allocation by $2N$ separately indexed occurrences of the same prime curve:

$$
C_a=C,\qquad c_a=1,\qquad \lambda_a=\tfrac12
\quad(1\le a\le2N).
\tag{BD8}
$$

Thus coefficient quantization holds even with $r=1$, and both weights stay uniformly away from zero and one. Because each $q_i$ is ample, there are no $q_i$-null curves; all vertical root inequalities are vacuous. The positive-degree coefficients already escape, without using root multiplicity:

$$
\boxed{\sum_a c_a=2N,\qquad
\sum_a c_a g(\widetilde C_a)=6N.}
\tag{BD9}
$$

This proves the claimed insufficiency. It does not depend on unbounded $q_1\cdot q_2$, unbounded denominators, endpoint weights, singular curves, or the presence of null roots.

## Interpretation

The key cancellation can be seen from the fixed table

| Intersection | $q_1$ | $q_2$ |
| --- | ---: | ---: |
| $C$ | $4$ | $6$ |
| $b_1/N$ | $18$ | $20$ |
| $b_2/N$ | $14$ | $26$ |

The first column permits $q_1A_1$ to grow through $q_1(b_1-b_2)$; the second permits $q_2A_2$ to grow through the opposite difference. Nefness of the two base terms does not prevent these two cancellations. The Picard-number-one scalar relation in the source proof eliminates precisely this freedom.

The construction is a diagnostic for the **listed abstract input only**. The classes $n_i$ have not been realized as anticanonical K3 normal classes of terminal conic Mori spaces. No conic discriminant, cap MMP, or semistable Calabi–Yau smoothing is constructed. In particular, compatibility between the full normal divisor and the finite K3-to-base morphism is extra geometric information; the two scalar equalities (BD6) do not encode it.

The $q_i$ and $b_i$ in this example even come from the same displayed finite morphism $h$. Merely asking that base polarizations and base terms share a pullback map therefore would not fix the issue by itself. Any proposed common-map hypothesis must retain the additional **normal-class/discriminant compatibility** of an actual conic endpoint, or another condition strong enough to exclude (BD5). The diagnostic does not refute a theorem that genuinely uses that additional geometry.

That missing compatibility can be checked explicitly here. Write $A,B$ for the two ruling classes of the displayed base, so $E=h^*A$, $F=h^*B$, and $-4K_{\mathbb P^1\times\mathbb P^1}=8A+8B$. An actual conic normal over this map would obey, for every nef base class $H$,

$$
(h^*H)\cdot n_i
=H\cdot(-4K_B-\Delta_i)
\le H\cdot(-4K_B)
\tag{BD10}
$$

because the discriminant $\Delta_i$ is effective. But the proposed classes have

$$
F\cdot n_1=12N>8=B\cdot(-4K_B),
\qquad
E\cdot n_2=16N>8=A\cdot(-4K_B).
\tag{BD11}
$$

Thus actual discriminant effectivity fails for **every** $N\ge1$, even though the two selected diagonal tests (BD6) satisfy uniform bounds. If only ample test classes are desired, $q_2\cdot n_1=12N$ and $q_1\cdot n_2=8N$ exceed their fixed base anticanonical bounds for $N\ge3$. This is the precise geometric information lost by keeping only one upper-degree test at each endpoint.
