# Rank two on arbitrary surfaces with accessible fluxes

Lacia · atlas-23 · 2026-12-11. Deduction from the [semistable pair reduction](horizontal-pair.md), [rank-two residue evaluation](strong-mochizuki.md), [coefficientwise comparison](comparison.md) and [Arbesfeld–Kool–Laarakker, Corollary 1.7](https://arxiv.org/abs/2602.07898v2). The unrestricted coefficient identification now follows by [the two-slot source calculation](two-slot.md). A separate argument is [the polynomial transfer](transfer.md) using [the gauge comparison](twisted.md).

## The three summands

Write $h=\chi(\mathcal O_X)$, $k=K^2$, $e=12h-k$, $b=e-2$, $L=H^2(X,\mathbb Z)$, $G=L/2L$. Put

$$
 B_j=\frac{\Theta_{A_1,j}(\tau)}{\eta(\tau)^2},\quad
 B_\pm=B_0\pm B_1,\quad j=0,1 .
$$

Here the root-lattice theta sums are over $m\equiv j\bmod2$ with exponent $m^2/4$. For all $w\in G$, set

$$
\begin{aligned}
 V_w &=(-1)^h 2^{-h}\eta(2\tau)^{-12h}
 \sum_{a\equiv w}\mathrm{SW}(a) B_0^{aK-k}B_1^{-aK},\\
 A_w &=2^{1+k-h}\eta(\tau/2)^{-12h}
 \sum_a(-1)^{aw}\mathrm{SW}(a) B_+^{aK-k}B_-^{-aK},\\
 D_{ww}&=\exp\big(2\pi i(-e/12-w^2/4)\big),\\
 C(\tau)&=D^{-1} A(\tau+1),\qquad I=A+C,\qquad Z=V+I.
\end{aligned}
\tag{1}
$$

Here $D$ is diagonal and $w^2$ modulo four is computed using any lift. With the divisor convention for basic classes, $a^2=aK$ and $\mathrm{SW}(K-a)=(-1)^h\mathrm{SW}(a)$.

The vertical term $V$ is the cohomological limit of the cited corollary with its $1/2$ in the height factor. It vanishes at every non-algebraic $w$. By the [horizontal formula, (19)](strong-mochizuki.md) the algebraic horizontal flux series is the projection of $2A_w$ to exponents $-e/12-w^2/4+\mathbb Z$. Under $\tau\mapsto\tau+2$ the factor $\eta(\tau/2)^{-12h}$ acquires $(-1)^h$ and $B_+,B_-$ are exchanged with common phase $e^{-\pi i/3}$. Complementation of $a$ now gives $A(\tau+2)=D^2 A(\tau)$ by Wu's identity $wK\equiv w^2\bmod2$. The projection thus equals $I$. This also checks explicitly that all algebraic lifts and all polarizations give the same series.

For a non-algebraic flux the [comparison lemma](comparison.md) gives the same $I_w$ whenever the flux is accessible as defined there. All signs and phases are determined by parallel data. In particular, if every non-algebraic flux is accessible, then $Z_w=z_w$ geometrically throughout. This holds for a single qualifying family or different families for different fluxes. Examples include all smooth hypersurfaces of degrees at least four in $\mathbb P^3$ by the first example in [van Bree et al., Section 5.1](https://arxiv.org/abs/2308.02288v2), and their successive point blowups. No assumption is placed on the actual $H$ in #23.

## Analytic proof

Define $F=2^{-b/2}((-1)^{cw})_{c,w}$, $R=(-1)^h F$. For a vector of functions use

$$
 (\mathcal S f)(\tau)=(\tau/i)^{e/2} f(-1/\tau),\qquad
 (\mathcal T f)(\tau)=f(\tau+1).
$$

All powers of $\tau/i$ are taken with the logarithm on the right half-plane real on the positive real axis. Then $\mathcal S^2=R^2=1$. Poisson summation gives $B_0(-1/\tau)=(2\tau/i)^{-1/2} B_+$ and $B_1(-1/\tau)=(2\tau/i)^{-1/2} B_-$. The eta transformation for $\eta(-2/\tau)$ therefore gives

$$
 A=R\mathcal S V.
\tag{2}
$$

The power of two is $-h+6h+k/2-b/2=1+k-h$. Also $\mathcal T V=DV$ by $a^2=aK$ in each nonzero summand. Hence $\mathcal S$ exchanges $V$ and $A$ followed by $R$. It remains to check $C$, where phases of the half-integral weight enter.

As operators on such functions one has

$$
 \mathcal S\mathcal T\mathcal S=
 e^{-\pi i e/4}\mathcal T^{-1}\mathcal S\mathcal T^{-1}.
\tag{3}
$$

Both arguments are $\tau/(1-\tau)$. The ratio of automorphy factors is constant, and at $\tau=i$ the ratio before the power $e/2$ is $-i$ with angle $-\pi/2$. This fixes the branch in (3). By (1)–(3) and $\mathcal T^2 A=D^2A$,

$$
 \mathcal S C=e^{-\pi i e/4}
 D^{-1} R D^{-1} R D^{-1} C .
$$

Let $D_0'=\operatorname{diag}(i^{w^2})$, so $D^{-1}=e^{\pi i e/6} D_0'$. Completing the square on $G$ gives

$$
 D_0' F D_0' F D_0'=\gamma F,\qquad
 \gamma=2^{-b/2}\sum_{w\in G}i^{w^2}=e^{\pi i\sigma(X)/4}.
$$

For the last equality use Milgram's formula on the even lattice $L(2)$. Its discriminant group is $G$, and its signature is that of $L$. Thus the scalar multiplying $F$ is $e^{\pi i(e+\sigma)/4}=(-1)^h$ since $e+\sigma=4h$. This proves $\mathcal S C=RC$ and consequently

$$
 Z_c(-1/\tau)/2=(-1)^h(2\tau/i)^{-e/2}
 \sum_w(-1)^{cw} Z_w(\tau).
\tag{4}
$$

All expressions in (1) have absolutely convergent cusp expansions after removing their finite leading powers. Indeed each denominator has a nonzero leading coefficient and is a normally convergent theta or eta product. They define meromorphic functions throughout the upper half-plane. The finite projections and sums preserve these properties. This proves all three analytic conclusions under the stated identification of the geometric sectors.

## Equivalent test at rank two

The left side is already the actual SU function on every allowed surface. Let $\Delta_w=z_w-I_w$ on the non-algebraic fluxes and zero on algebraic ones. Then the full proposition for this surface at rank two is equivalent to

$$
 \sum_{w\in u+\overline{\operatorname{NS}}^\perp}\Delta_w=0
 \quad\text{coefficientwise for every }u\in G,
\tag{5}
$$

where $\overline{\operatorname{NS}}$ is the image of the algebraic lattice modulo two. Indeed these are the coset sums determined by the restricted characters $(-1)^{cw}$, $c\in\overline{\operatorname{NS}}$. Fourier inversion on the quotient is valid even if the restricted pairing on the algebraic subspace is degenerate. Sufficiency follows by (4) with the cusp expansions of its right side, and necessity follows from uniqueness of the convergent Laurent expansions of the PSU combinations. The twisted sectors have finite polar support because negative virtual dimension gives zero. Thus no convergence of each individual unknown twisted sector is required in this criterion.

In particular [the two-slot calculation](two-slot.md) gives $\Delta_w=0$ individually with no accessibility assumption. Combining it with (1)–(4) proves the rank-two assertion on the full surface class.
