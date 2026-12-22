# A common quotient for higher-rank conic endpoints

Date: 2026-10-27. Status: new sufficient-condition theorem and two geometric subclasses, derived relative to the source unit's terminal-MMP and semistable-path lemmas. The unrestricted Calabi–Yau Hodge-bound problem remains open.

## Provenance and scope

The source is `TheorySwampland/calabi-yau-threefold` at commit `8fd695b4692cba500887221f9a827c61d0c0cb93`, unit `research/calabi-yau-threefold-hodge-bounds`. The immediate inputs are the immutable versions of:

* [Conic-base theorem](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md), especially (CB6), (CB8), (CB9), and its terminal-topology argument.
* [Polarized cap MMP](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-cap-polarized-mmp.md), for the actual two-endpoint allocation.
* [Fano-terminal path theorem](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md), for the uniform index, coefficient floor, intersection-cohomology transport, and semistable-path formula.

The ambient setup is unchanged: a projective SNC K3 path, smooth projective components, no triple intersection, trivial central dualizing sheaf, rationally connected end caps, and a proper semistable smoothing with smooth total space and strict projective Calabi–Yau threefold general fiber. Both cap MMPs are selected by one actual ample rational divisor on the whole central path. The common abstract smooth K3 after all actual link identifications is denoted by `S`.

Suppose both terminal Mori contractions are conic fibrations

$$
f_i:W_i\longrightarrow B_i,\qquad i\in\{-,+\}.
$$

Write `T_i` for the Du Val anticanonical boundary, `mu_i:S->T_i` for its minimal resolution, `h_i=f_i|_{T_i} mu_i`, and `n_i=mu_i^*(T_i|_{T_i})`. The actual nef base terms are `b_i`. The source allocation reads

$$
A_-=n_-+b_--b_+=\sum_a\lambda_a c_aC_a,\qquad
A_+=n_++b_+-b_-=\sum_a(1-\lambda_a)c_aC_a,
\tag{H1}
$$

where all `C_a` are prime curves, occurrences and repetitions are retained, `0<=lambda_a<=1`, and

$$
c_a\ge1/r,\qquad r=\operatorname{lcm}(1,\ldots,20).
\tag{H2}
$$

In particular the exact effective sum is

$$
A_-+A_+=n_-+n_+=\sum_a c_aC_a.
\tag{H3}
$$

No rank restriction on `B_i` will be used below.

## Common pullback criterion

Assume there is one integral nef and big class `q` on `S` such that:

1. `q=h_i^*H_i` for ample Cartier divisors `H_i` on both actual bases;
2. `q.n_i<=C` for a constant `C` uniform over the family;
3. the polarized bases `(B_i,H_i)` have a uniform very ample multiple and bounded degree in that multiple, and `-K_{B_i}.H_i` is uniformly bounded above.

Then the smoothing Hodge numbers are uniformly bounded.

Here condition 1 concerns the actual morphisms, not merely the same deck transformation on the function field. Condition 3 can be replaced by any established boundedness statement sufficient to convert a bound on `H_i.Delta_i` into bounded discriminant topology.

**Proof.** Effectivity and nefness give

$$
0\le q\cdot A_i\le q\cdot(A_-+A_+)\le2C.
\tag{H4}
$$

Each individual `q.n_i` is at least `-C`, because their sum is nonnegative and the other is at most `C`. Every `q`-null prime curve `R` is vertical for both `h_i`: ampleness of both `H_i` is essential here. Hence `b_i.R=0`. The conic vertical inequality from (CB8) yields

$$
A_i\cdot R=n_i\cdot R\ge0.
\tag{H5}
$$

All such roots form an ADE configuration of rank at most 19. Apply the source inverse-Cartan estimate (CB17) directly to the full effective sum in (H3), with $(T,K)=(2C,0)$. Its mass is at most

$$
2C+19\cdot170\cdot6C=2C\cdot9691.
$$

Thus the total original mass obeys

$$
M:=\sum_ac_a\le2C\cdot9691.
\tag{H6}
$$

For every positive-degree occurrence, the original coefficient floor and (H3) give $q\cdot C_a\le2rC$. Consequently Hodge index gives

$$
\sum_{C_a^2\ge0}c_aC_a^2
\le\frac{1}{q^2}\sum_ac_a(q\cdot C_a)^2
\le\frac{4rC^2}{q^2}\le2rC^2.
$$

The null primes are rational roots. Adjunction therefore yields

$$
G:=\sum_ac_a g(\widetilde C_a)\le M+rC^2,
\tag{H7}
$$

using $q^2\ge2$. Complementary allocation remains essential to the mixed-endpoint theorem; here the common test class allows the whole effective sum to be used directly.

The discriminant identity is

$$
q\cdot n_i=H_i\cdot(-4K_{B_i}-\Delta_i).
\tag{H8}
$$

In the two geometric applications below the right-hand term `-4K_{B_i}.H_i` is itself uniformly bounded. With `q.n_i>=-C`, this bounds `H_i.Delta_i`. Condition 3 and the source terminal-conic topology argument then bound `b_3(W_i)`. The source MMP transport and semistable restriction formula turn `M,G`, bounded terminal Picard number, and bounded terminal `b_3` into uniform bounds for both smoothing Hodge numbers. This is the same terminal-topology input as in the source proof, with `rho(W_i)=rho(B_i)+1` instead of the special value 2. QED.

The anticanonical-degree part of condition 3 is automatic for a bounded family of polarized normal surfaces with the chosen embeddings, by hyperplane adjunction.

## The same actual base map

**Corollary 1.** Suppose there is an isomorphism `u:B_- -> B_+` with

$$
h_+=u\circ h_-.
\tag{H9}
$$

Then the smoothing Hodge numbers are uniformly bounded, without a Picard-number-one assumption on either base.

**Proof.** Identify the bases and maps through `u`. The source bounded-base theorem applies to `B`. Choose a bounded very ample Cartier divisor `H_B`, and put `q=h^*H_B`. Then the common-pullback criterion applies: the conic identity gives

$$
q\cdot n_i\le-4K_B\cdot H_B\le C,
$$

and both polarized bases are the same bounded embedded surface. All null roots are genuinely vertical for both maps; all actual base terms vanish on them even though those terms need not be scalar multiples of `q`. QED.

This covers arbitrary base rank. It retains nonfinite `h`, terminal ambient singularities, repeated cap roots, and internal links under the original source hypotheses.

## Finite boundary maps with commuting involutions

The next subclass allows distinct base maps and provides a common *ample* class, so there is no null-root correction.

**Corollary 2.** Suppose both `h_i:S->B_i` are finite, and their deck involutions `sigma_-`, `sigma_+` commute after the actual identifications of `S`. Then the smoothing Hodge numbers are uniformly bounded. No Picard-rank, polarization-degree, or discriminant-degree input is imposed.

**Proof.** A finite degree-two morphism from the normal `S` to normal `B_i` identifies `B_i` with `S/<sigma_i>`. Its involution is nonsymplectic: a symplectic quotient has a nonzero invariant two-form and a K3 minimal resolution, whereas `B_i` is rational. Locally a nonsymplectic involution on a smooth K3 has eigenvalues `(1,-1)` at a fixed point, hence only fixed curves and a smooth quotient. Consequently `B_i` is a smooth rational surface. Finiteness of `h_i` also forces `mu_i` to be an isomorphism, so `T_i` is smooth; the source ambient-boundary regularity lemma then makes `W_i` smooth.

Let

$$
G=\langle\sigma_-,\sigma_+\rangle,\qquad
N=|G|\in\{2,4\},\qquad Z=S/G.
\tag{H10}
$$

The quotient factors through finite maps `c_i:B_i->Z` of degree `N/2<=2`. Let `Lambda` be the standard quotient boundary on `Z`, with coefficient `1-1/e_D` along a branch divisor of ramification index `e_D`. The finite-cover formula gives

$$
K_S=\pi^*(K_Z+\Lambda),\qquad K_Z+\Lambda\sim_{\mathbb Q}0.
\tag{H11}
$$

For an extension `F` of a divisorial valuation `E` on `Z`,

$$
A(F,S)=e(F/E)A(E,Z,\Lambda),\qquad e(F/E)\le N\le4.
$$

Smoothness of `S` gives `A(F,S)>=1`, so `(Z,Lambda)` is `1/4`-lc. The surface `Z` is rationally connected because it is an image of the rational surface `B_i`. [Birkar, Theorem 1.6](https://arxiv.org/html/2305.18770v2), applied in dimension two with epsilon `1/4`, bounds `Z` up to isomorphism in codimension one. For normal projective surfaces such an isomorphism in codimension one is an isomorphism, hence these `Z` form an actual bounded family.

Choose a very ample Cartier divisor `H_Z` from a bounded family of embeddings. There are absolute constants `D_Z,C_Z>0` with

$$
H_Z^2\le D_Z,\qquad 0\le-K_Z\cdot H_Z\le C_Z.
\tag{H12}
$$

The anticanonical degree is bounded by hyperplane adjunction and the finite Hilbert data of the bounded family; its nonnegativity also follows from (H11). Set

$$
H_i=c_i^*H_Z,\qquad q=\pi^*H_Z=h_i^*H_i.
\tag{H13}
$$

These divisors are integral and ample. For the ramification divisor `R_i>=0`, the finite canonical formula gives

$$
K_{B_i}=c_i^*K_Z+R_i.
$$

Therefore

$$
0\le-K_{B_i}\cdot H_i
\le (N/2)(-K_Z\cdot H_Z)\le2C_Z,
\qquad H_i^2\le2D_Z.
\tag{H14}
$$

The left inequality uses the ordinary double-cover boundary on `B_i`, which makes `-2K_{B_i}` effective. The conic identity now gives

$$
q\cdot n_i\le8C_Z=:C.
\tag{H15}
$$

Since `q` is ample, (H3) bounds the mass directly, without allocating roots:

$$
M\le\sum_ac_a(q\cdot C_a)=q\cdot(n_-+n_+)\le2C.
\tag{H16}
$$

Every `q.C_a` is a positive integer and at most `2rC`, by (H2). Hodge index and adjunction on `S` give

$$
\sum_{C_a^2\ge0}c_aC_a^2
\le\frac{1}{q^2}\sum_ac_a(q\cdot C_a)^2
\le\frac{4rC^2}{q^2}\le2rC^2,
$$

and hence

$$
G\le2C+rC^2.
\tag{H17}
$$

As before, (H3) also implies `q.n_i>=-C`, so

$$
0\le H_i\cdot\Delta_i\le2C.
\tag{H18}
$$

It remains to convert this into terminal topology. The smooth rational surfaces `B_i` have `chi(O_{B_i})=1`, and

$$
\chi(B_i,\mathcal O_{B_i}(mH_i))
=\tfrac12H_i^2m^2-\tfrac12(K_{B_i}\cdot H_i)m+1.
\tag{H19}
$$

The bounded integral coefficients in (H14) give finitely many such Hilbert polynomials. Matsusaka's big theorem, or [Siu, Theorem 0.1](https://numdam.org/item/10.5802/aif.1378.pdf), gives one multiple `kH_i` that is very ample for all these polarized surfaces. Their embedding degrees are bounded, and (H18) bounds the discriminant degrees in the same embeddings. Thus the reduced pairs `(B_i,Delta_i)` are bounded.

Here `W_i` and `B_i` are smooth, so the discriminant of the conic bundle is nodal. A smooth fiber has Euler characteristic 2, a rank-two singular conic has Euler characteristic 3, and a rank-one double line has Euler characteristic 2. If `nu_i` is the number of nodes of the reduced discriminant, then

$$
e(W_i)=2e(B_i)+e(\Delta_i)-\nu_i.
\tag{H20}
$$

The bounded pair controls this integer. Also `rho(W_i)=rho(B_i)+1` is bounded. Rational connectedness and Poincare duality give

$$
b_3(W_i)=2+2\rho(W_i)-e(W_i).
\tag{H21}
$$

This supplies all terminal-topology inputs. The source MMP transport and semistable-path formula complete the Hodge bound. QED.

Only the standard finite-cover discrepancy formula and the two primary theorems explicitly cited above are added to the source path machinery. The finite quotient has order at most four; no classification or uniform-order theorem for finite K3 automorphism groups is used.

## The remaining obstruction

Equality of the lifted deck involutions alone is insufficient for Corollary 1: the two maps may contract different root configurations before taking the finite quotient. Likewise a common coarsening `B_i->B_*` gives a common nef-big class `q=(S->B_*)^*H_*`, but introduces additional `q`-null curves. Such curves need not be vertical for either original conic fibration. The terms `b_i.R` may survive, and the inequality `n_i.R>=0` need not hold there. A bound on `q.(n_-+n_+)` alone cannot bound repeated null-root mass.

Corollary 2 removes this issue by requiring the actual boundary maps to be finite, making `q` ample. Noncommuting involutions that generate an infinite group, and arbitrary higher-rank base terms with incompatible contraction loci, remain outside this result. No existence theorem for one of these degenerations for every strict projective Calabi–Yau threefold is supplied.
