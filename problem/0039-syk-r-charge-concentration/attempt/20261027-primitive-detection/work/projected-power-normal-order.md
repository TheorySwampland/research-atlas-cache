# Rank fraction and normal-order obstruction

Started: 2026-10-27. Updated: 2026-10-28. Status: proved consequences of the [exact two-cluster kernel](projected-power-two-cluster.md) and the pinned source [Vandermonde determinant identity](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/20261027-projected-power-vandermonde.md).

These are statements for the actual projected-power weight family. They neither prove that its full determinant is nonzero nor constrain arbitrary primitive-coefficient perturbations outside that family. No finite exterior instance or numerical rank is used.

## Setup

Let $p\ge2$, $m=3p-1$, and
$$
V=P_p\!\left(\mathbb C[z_1,\ldots,z_m]/(z_i^2)\right),\qquad
d=\dim V=\binom{3p-1}{p-1}.
$$
Write $M(a)k=\pi_p((\sum_i a_i z_i)^p)k$. Its target in degree $2p$ also has dimension $d$.

Use the two-cluster weight $a^*$, with $p$ entries equal to one and $2p-1$ entries equal to zero. Its exact kernel dimension is
$$
K_p=\sum_{i=1}^{\lfloor p/2\rfloor}
\left[\binom pi-\binom p{i-1}\right]
\left[\binom{2p-1}{p-i}-\binom{2p-1}{p-i-1}\right].
\tag{1}
$$
Thus $\operatorname{rank}M(a^*)=d-K_p$.

## A uniform positive fraction

**Corollary.** For every $p\ge2$,
$$
\boxed{K_p<\frac23d,\qquad
\operatorname{rank}M(a^*)>\frac13d.}
\tag{2}
$$
The same strict rank lower bound holds on a nonempty Zariski-open set of pairwise-distinct weights.

For a term in (1), division by its two un-differenced binomial coefficients gives
$$
\frac{
(\binom pi-\binom p{i-1})
(\binom{2p-1}{p-i}-\binom{2p-1}{p-i-1})
}{
\binom pi\binom{2p-1}{p-i}
}
=
\frac{2i(p+1-2i)}{(p+1-i)(p+i)}.
\tag{3}
$$
For integer $1\le i\le p/2$, this is at most $1/3$. Indeed, after multiplying by the positive denominator, the required difference is
$$
p^2+p-(6p+5)i+11i^2.
$$
Write $p=2i+k$, where $k\ge0$ is an integer. The difference becomes
$$
(k-i)^2+2i^2-3i+k.
\tag{4}
$$
It is nonnegative when $i\ge2$. For $i=1$, it is $k(k-1)$, again nonnegative for integral $k\ge0$. This proves the termwise bound.

Vandermonde convolution and omission of the positive $i=0$ term now give
$$
K_p
\le\frac13\sum_{i=1}^{\lfloor p/2\rfloor}
 \binom pi\binom{2p-1}{p-i}
<
\frac13\binom{3p-1}{p}
=\frac23d.
$$
This proves (2). It is a convenient uniform fraction; the exact formula (1) is sharper.

## Forced determinant order

The source gives the polynomial identity
$$
\det M(a)=c_p\Delta(a)^{\kappa_p},\qquad
\kappa_p=\frac1{2p-1}\binom{3p-3}{p-1},
\tag{5}
$$
where $c_p$ may be zero. It also gives
$$
\binom{3p-1}{2}\kappa_p=pd.
\tag{6}
$$

For a linear weight perturbation $a(\varepsilon)=a^*+\varepsilon w$, every difference between weights in the same cluster is divisible by $\varepsilon$. Therefore (5), without assuming $c_p\ne0$, implies
$$
\operatorname{ord}_{\varepsilon=0}\det M(a(\varepsilon))
\ge\nu_p,\qquad
\nu_p=\kappa_p\left[\binom p2+\binom{2p-1}{2}\right],
\tag{7}
$$
with order $+\infty$ if the determinant vanishes identically. For a generic splitting direction and nonzero $c_p$, equality holds.

Equation (6) gives the exact ratio
$$
\boxed{\frac{\nu_p}{d}=
\frac{p(p-1)(5p-2)}{(3p-1)(3p-2)}>\frac23.}
\tag{8}
$$
After cross multiplication, the strict inequality is
$$
15p^3-39p^2+24p-4>0.
$$
With $u=p-2\ge0$, the polynomial becomes
$$
15u^3+51u^2+48u+8>0.
$$
Combining (2) and (8) yields
$$
\boxed{\nu_p>K_p.}
\tag{9}
$$

## Every first normal map is singular

Let
$$
\mathcal N_w:
\ker M(a^*)\longrightarrow\operatorname{coker}M(a^*)
$$
be the actual first normal map for the weight direction $w$. Explicitly, its multiplier is
$$
\dot h_w
=p\,\pi_p\!\left(L_A^{p-1}\sum_iw_i z_i\right),
\qquad
\mathcal N_w(k)=[\dot h_w k].
\tag{10}
$$
Both its source and target have dimension $K_p$.

**Corollary.**
$$
\boxed{\det\mathcal N_w=0\quad\text{for every weight direction }w.}
\tag{11}
$$

Choose fixed source and target complements for the rank-$(d-K_p)$ map $M(a^*)$. Its corresponding large block is invertible at $\varepsilon=0$. The Schur complement has the form
$$
\varepsilon\mathcal N_w+O(\varepsilon^2).
$$
If $\mathcal N_w$ were invertible, the full determinant would have vanishing order exactly $K_p$. Equation (9) rules this out. This proves (11), including the possibility $c_p=0$.

Thus the exact two-cluster kernel cannot be removed in one step by an invertible first normal map inside the projected-power family. Its first normal map can still have positive rank and begin a longer elimination. A successful continuation from this specialization must control higher orders or use a different construction. This is an obstruction to a particular first-order argument, not a proof that the full determinant vanishes.

The pair-collision normal map from the source is a different specialization with a different forced order. Statement (11) must not be transferred to that map.


## Stronger first-normal classification

The [next calculation](projected-power-first-normal.md) identifies the complete first normal map at every admissible two-cluster split. It proves all-split singularity directly, including a positive but incomplete generic rank when an even cluster is present and the zero map when both clusters are odd. The explicit ranks yield the [strict all-parameter bound improvement](projected-power-parity-transfer.md). The determinant-order argument in this note remains valid and provides independent information for higher-order work.

## Fifth batch: an elimination-order obstruction growing with the parameter

The same determinant identity gives more than first-normal singularity. This applies to any formal weight curve $a(t)$ with $a(0)=a^*$, including curves that move both clusters.

Suppose first that $M(a(t))$ is invertible over $\mathbb C((t))$. Over the discrete valuation ring $\mathbb C[[t]]$, invertible row and column operations put it into Smith form. There are $d-K_p$ unit diagonal entries and $K_p$ entries with positive exponents

$$
t^{\tau_1},\ldots,t^{\tau_{K_p}},\qquad \tau_i\ge1.
$$

This is an algebraic description of the complete sequence of source corrections and Schur eliminations. It follows by successively choosing an entry of least valuation, clearing its row and column over the valuation ring, and continuing on the remaining block.

Every within-cluster difference is divisible by $t$, so

$$
\sum_{i=1}^{K_p}\tau_i
=\operatorname{ord}_t\det M(a(t))\ge\nu_p.
$$

Consequently

$$
\boxed{\max_i\tau_i\ge\left\lceil\frac{\nu_p}{K_p}\right\rceil.}
\tag{12}
$$

For a generic linear splitting direction, the sum equals $\nu_p$ if $c_p\ne0$. Existence of such a nonzero determinant is not asserted.

Equivalently, without assuming $c_p\ne0$, no formal deformation from this split can resolve all residual columns through order $h$ whenever $hK_p<\nu_p$: finite Smith exponents at most $h$ would force determinant order at most $hK_p$. If the determinant is identically zero, full elimination is already impossible.

The previously proved strict bound $K_p<2d/3$ gives the explicit uniform condition

$$
h\le
\left\lfloor
\frac{3p(p-1)(5p-2)}
{2(3p-1)(3p-2)}
\right\rfloor
\quad\Longrightarrow\quad
\text{full elimination through order }h\text{ is impossible}.
\tag{13}
$$

The cutoff grows linearly with $p$. More explicitly,

$$
\frac{3p(p-1)(5p-2)}
{2(3p-1)(3p-2)}
>\frac{5p-3}{6}
\qquad(p\ge2).
\tag{14}
$$

After taking a common positive denominator, the numerator of the difference is $9p^2-19p+6$. Substituting $p=u+2$ gives $9u^2+17u+4>0$, proving (14).

In particular, for every $p\ge3$ even complete second-order elimination is impossible. Indeed,

$$
\frac{\nu_p}{d}>\frac43
$$

because the cross-multiplied difference is

$$
15p^3-57p^2+42p-8
=15u^3+78u^2+105u+10>0,
\qquad p=u+3.
$$

Together with $2K_p<4d/3$, this proves

$$
\boxed{\nu_p>2K_p\qquad(p\ge3).}
\tag{15}
$$

For odd $p$, every first normal map at this split is zero, so (15) in particular forces every full actual second Schur map to be singular, even when both clusters move. For even $p$, the statement concerns the complete first- and second-order elimination, including the already nonzero first-normal part. These are restrictions inside the actual projected-power weight family; no claim is made for arbitrary primitive-multiplier perturbations.

The [exact generic B-direction second-normal rank](weighted-lowering-generic.md) is consistent with this obstruction and improves the rank bound. A mixed-cluster second-normal calculation can improve it further, but (13) proves that bounded-order completion at this original collision split cannot be a uniform strategy. A full determinant argument from this split needs control of higher orders growing with $p$, or a different analytic witness.


## Sixth-batch all-order continuation

The [all-order cluster reduction](projected-power-all-order-cluster.md) now gives complete actual kernel equations at an arbitrary equal-weight cluster and an explicit Lefschetz spectral filter. It also derives the entire quadratic splitting of a single pair collision. A separate supercritical theorem proves the raw cross multiplier injective; the old-image quotient and the critical diagonal ranks remain unproved. The original matrix's quadratic dependence does not bound the order of its Schur complement, and the Smith-exponent obstruction in this note is unchanged.
