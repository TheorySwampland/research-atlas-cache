# A finite deck group at two conic endpoints

Date: 2026-10-27. Status: derived extension of the commuting-involution theorem; the terminal-MMP and semistable-path transport are imported at their recorded source hypotheses. The original unrestricted Calabi–Yau Hodge-bound problem remains unresolved.

## Statement

Retain the smooth projective semistable K3-path setup and the two actual ordinary cap MMPs selected by one central ample rational divisor from [the previous note](higher-rank-conic.md). Its source snapshot is `TheorySwampland/calabi-yau-threefold` at `8fd695b4692cba500887221f9a827c61d0c0cb93`.

Both terminal Mori contractions are conic fibrations

$$
f_i:W_i\longrightarrow B_i,\qquad
h_i=f_i|_{T_i}\circ\mu_i:S\longrightarrow B_i,
\qquad i\in\{-,+\},
\tag{F1}
$$

where `S` is the common smooth K3 after the actual link identifications, `T_i` is the terminal Du Val anticanonical boundary, and `mu_i:S->T_i` is its minimal resolution. The generically quadratic field extension of each `h_i` gives a deck involution `sigma_i` of `S`.

**Theorem A.** If both actual morphisms `h_i` are finite and

$$
G=\langle\sigma_-,\sigma_+\rangle\subset\operatorname{Aut}(S)
\quad\text{is finite},
\tag{F2}
$$

then the smoothing Hodge numbers are uniformly bounded. The involutions need not commute, their order-two subgroups need not be normal in `G`, and the bases need not have Picard number one. No bound on the order of `G` is an extra input.

**Theorem B.** The same conclusion holds without finiteness of `h_i` if their actual exceptional loci agree as reduced curve configurations:

$$
\operatorname{Exc}(h_-)=\operatorname{Exc}(h_+)=\mathcal E.
\tag{F3}
$$

The finite-group hypothesis (F2) is retained. Equality in (F3), including every contracted prime curve, is a genuine geometric hypothesis. Replacing it by a negative-definite union is not justified by this proof.

Theorem A is the case `E=empty` of Theorem B. Its proof may alternatively use the smooth-base Matsusaka argument of the previous note. The argument below uses finite-cover topology and therefore also treats singular bases in Theorem B.

## Uniform order

The deck involutions are nonsymplectic. Indeed, each normal base is rational, whereas a symplectic involution has a quotient with a nonzero holomorphic two-form on its minimal resolution. Equivalently, the two-form on `S` would descend through a symplectic quotient and contradict rationality of the birational base. Thus both involutions act by `-1` on `H^{2,0}(S)`.

Put `tau=sigma_- sigma_+`. It is symplectic, and the relations of two involutions give

$$
\sigma_-\tau\sigma_-=\tau^{-1},\qquad
G=\langle\tau\rangle\sqcup\sigma_-\langle\tau\rangle.
\tag{F4}
$$

The two cosets are disjoint because the first is symplectic and the second is antisymplectic. A finite-order nonidentity symplectic automorphism of a complex K3 has order at most eight. An exact author source is Mukai, *Lecture notes on K3 and Enriques surfaces*, Basic Observation 3.4, printed p.4, [PDF](https://www.impan.pl/~pragacz/mukai.pdf); the statement includes all orders and is attributed to the classical Nikulin–Mukai theory. Consequently

$$
N:=|G|=2\operatorname{ord}(\tau)\le16=:N_0.
\tag{F5}
$$

The case `tau=id` gives `N=2`. Thus the only additional finite behavior beyond the previous commuting case comes from the finite dihedral possibilities; no classification of all finite K3 automorphism groups is needed.

There is also a classification-free replacement for (F5). Burns–Rapoport, *On the Torelli problem for kählerian K-3 surfaces*, Proposition 1.1, printed p.239, proves that an automorphism trivial on `H^2(S,Z)` is the identity; see the [original paper](https://numdam.org/item/10.24033/asens.1287.pdf). Since the K3 lattice has rank 22,

$$
G\hookrightarrow\operatorname{GL}_{22}(\mathbb Z).
$$

Reduction modulo three is injective on every finite subgroup. Here is the elementary kernel argument. A nontrivial finite-order kernel element has a power `A` of prime order `ell`; write `A=I+3^k C`, where `k>=1` and at least one entry of `C` is not divisible by three. If `ell!=3`, expansion of `A^ell=I` modulo `3^{k+1}` gives `ell C=0 mod 3`, a contradiction. If `ell=3`, expansion and division by `3^{k+1}` give

$$
C+3^kC^2+3^{2k-1}C^3=0,
$$

again a contradiction modulo three. Hence one can instead take

$$
N_0=|\operatorname{GL}_{22}(\mathbb F_3)|
=\prod_{j=0}^{21}(3^{22}-3^j).
\tag{F6}
$$

All arguments below work with either uniform value. The sharper choice `N_0=16` will be used for the displayed constants.

## Common Du Val contraction

In Theorem B, the Stein factorization of each `h_i` contracts its negative-definite ADE configuration and then makes a finite degree-two map. Equality (F3) identifies the two normal contracted surfaces: the contraction of the same ADE configuration on `S` is unique. Thus

$$
p:S\longrightarrow Y,\qquad
B_i=Y/\langle\sigma_i\rangle,
\tag{F7}
$$

where `Y` is a Du Val K3. Each involution preserves the exceptional locus of its own Stein contraction, so the common configuration is `G`-invariant. The whole action descends to `Y`; it remains faithful because it is faithful on the dense open where `p` is an isomorphism.

Form

$$
Z=Y/G,\qquad
\pi:Y\longrightarrow Z,\qquad
c_i:B_i\longrightarrow Z.
\tag{F8}
$$

Every `c_i` is finite of degree `d_i=N/2`. No normal-subgroup assumption is used: inclusion of invariant rings for `H_i=<sigma_i>` inside `G` supplies the finite map, and the degree is the index `[G:H_i]`. This remains valid when `c_i` is not Galois.

Let `Lambda` be the usual quotient boundary, with coefficient `1-1/e_D` at each divisorial branch component. The finite-cover formula gives

$$
K_Y=\pi^*(K_Z+\Lambda),\qquad
K_Z+\Lambda\sim_{\mathbb Q}0.
\tag{F9}
$$

For every divisorial valuation `E` of `Z` and extension `F` to `Y`,

$$
A(F,Y)=e(F/E)A(E,Z,\Lambda),\qquad e(F/E)\le N\le N_0.
$$

The canonical surface `Y` has `A(F,Y)>=1`, so `(Z,Lambda)` is `1/N_0`-lc. The quotient `Z` is rationally connected because it is an image of the rational surface `B_i`. Birkar, *Singularities on Fano fibrations and beyond*, [Theorem 1.6](https://arxiv.org/html/2305.18770v2), bounds `Z` up to isomorphism in codimension one, and therefore actually bounds `Z` in dimension two.

Choose a very ample Cartier divisor `H_Z` from a bounded family of embeddings. There are universal positive constants `D_Z,C_Z` with

$$
H_Z^2\le D_Z,\qquad
0\le-K_Z\cdot H_Z=\Lambda\cdot H_Z\le C_Z.
\tag{F10}
$$

Since every nonzero coefficient of `Lambda` is at least one half, the reduced branch support `D_br=Supp Lambda` satisfies

$$
H_Z\cdot D_{\rm br}\le2C_Z.
\tag{F11}
$$

Boundedness of the anticanonical degree in (F10) follows from hyperplane adjunction and the finite Hilbert data of the bounded normal surface family. Singular points are avoided by a general hyperplane curve.

## Normal and discriminant budget

Set

$$
H_i=c_i^*H_Z,\qquad
q=p^*\pi^*H_Z=h_i^*H_i.
\tag{F12}
$$

The `H_i` are ample Cartier divisors. The class `q` is integral, nef and big, with

$$
2\le q^2=NH_Z^2\le N_0D_Z.
\tag{F13}
$$

Its null curves are exactly the roots in `E`. The finite ramification formula, applicable also to the non-Galois maps `c_i`, gives

$$
K_{B_i}=c_i^*K_Z+R_i,\qquad R_i\ge0.
$$

The quadratic quotient `Y->B_i` gives an effective half-boundary numerically equal to `-K_{B_i}`. Hence

$$
0\le-K_{B_i}\cdot H_i
\le d_iC_Z\le (N_0/2)C_Z.
\tag{F14}
$$

Write `Delta_i` for the reduced conic discriminant and `n_i=mu_i^*(T_i|_{T_i})`. The source conic identity is

$$
q\cdot n_i=H_i\cdot(-4K_{B_i}-\Delta_i)
\le 2N_0C_Z=:C.
\tag{F15}
$$

For `N_0=16` one can take `C=32C_Z`. Recall the full effective occurrence sum, including every cap increment and every internal-link defect:

$$
A:=n_-+n_+=\sum_ac_aC_a,\qquad c_a\ge1/r,
\qquad r=\operatorname{lcm}(1,\ldots,20).
\tag{F16}
$$

Effectivity gives

$$
0\le q\cdot A\le2C,
\qquad -C\le q\cdot n_i\le C,
\qquad 0\le H_i\cdot\Delta_i\le2C.
\tag{F17}
$$

Every `q`-null root is contracted by both actual `h_i`, so `b_i.R=0` and the terminal conic vertical inequality gives `n_i.R>=0`. Thus `A.R>=0`. The source Cartan estimate, with at most 19 roots and maximum inverse-Cartan row sum 170, gives

$$
M:=\sum_ac_a\le2C(1+57\cdot170)=2C\cdot9691.
\tag{F18}
$$

If the boundary maps are finite, `q` is ample and the sharper direct estimate is

$$
M\le q\cdot A\le2C.
\tag{F19}
$$

For every positive-degree occurrence, `q.C_a<=2rC`. Hodge index and adjunction imply

$$
\sum_{C_a^2\ge0}c_aC_a^2
\le\frac{1}{q^2}\sum_ac_a(q\cdot C_a)^2
\le2rC^2,
\qquad
G_{\rm curve}:=\sum_ac_a g(\widetilde C_a)\le M+rC^2.
\tag{F20}
$$

Null primes are rational roots and therefore add no normalization genus. Equations (F18)–(F20) control the repeated-root and curve-genus costs of the full MMPs.

## Finite-cover topology

The following elementary observation avoids imposing a smooth-base Matsusaka theorem on the singular bases in Theorem B.

**Finite-cover lemma.** Let `Z` range over a bounded family of embedded normal complex projective surfaces, and let reduced curves `D_br` and `D` have bounded degree. Suppose `c:B->Z` is finite of degree at most `d_0`, with `B` normal and all divisorial branching contained in `D_br`. For a reduced union `Delta` of components of `c^{-1}(D)`, both `e(Delta)` and the number of its singular points are uniformly bounded. The same data bound `e(B)` and the number of singular points of `B`.

To prove the lemma, set

$$
P=\operatorname{Sing}Z\ \cup\ \operatorname{Sing}(D_{\rm br}\cup D).
$$

This is a finite set of uniformly bounded cardinality. The embedded triples form a finite-type family; a finite algebraic topological stratification bounds Euler characteristics of the complement, the smooth curve strata, and their punctures. Over the smooth complement the finite map is unramified, by purity. Near a point of a single smooth branch component, away from `P`, a normal finite cover has local analytic pieces

$$
(u,v)\longmapsto(u^e,v).
\tag{F21}
$$

This follows from the cyclic local fundamental group of the complement of a smooth divisor and normalization; it is valid without a Galois assumption. In particular the reduced preimage of that branch stratum is smooth and maps as an unramified covering in the curve direction. Each smooth stratum of `D\setminus P` is either disjoint from the branch or is itself a branch component. Its portion in `Delta` is a covering of degree at most `d_0`. All singularities of `Delta` and `B` lie over `P`, and each finite fiber has at most `d_0` reduced points. Additivity and multiplicativity of compactly supported Euler characteristic now give the claimed bounds. The same argument with `D` omitted controls `B`.

This lemma uses the entire reduced branch support. A degree bound for `D` alone would not bound the genus of an arbitrary finite cover of its normalization.

Apply it to `c_i:B_i->Z` and

$$
D_i=c_i(\Delta_i)_{\rm red},\qquad
H_Z\cdot D_i\le H_i\cdot\Delta_i\le2C,
\tag{F22}
$$

with `d_0=N_0/2`. The discriminant `Delta_i` is a union of components of the reduced inverse image of `D_i`, because finite maps preserve dimension. The branching of `c_i` is contained in `D_br` since `c_i` is an intermediate quotient of `Y->Z`. Equations (F10), (F11), (F22) therefore give bounded `e(B_i)`, bounded `e(Delta_i)`, and bounded cardinalities of both singular loci.

The proof deliberately avoids claiming that arbitrary degree-bounded finite covers of bounded varieties form a bounded family. Only the Euler and singular-point estimates needed here are obtained.

## Terminal topology and smoothing

Every terminal cap model has at most 19 singular points and Cartier index dividing `r`, by the source boundary-index lemma. Let

$$
\Sigma_i=\operatorname{Sing}B_i\cup f_i(\operatorname{Sing}W_i).
$$

Its cardinality is uniformly bounded. Over `B_i\setminus Sigma_i`, the conic bundle has smooth total space and nodal reduced discriminant. Smooth conics and double lines have Euler characteristic 2, while rank-two conics have Euler characteristic 3. The number of rank-one fibers on this open set is at most the already bounded number of singular points of `Delta_i`. Consequently

$$
e\bigl(f_i^{-1}(B_i\setminus\Sigma_i)\bigr)
=2e(B_i\setminus\Sigma_i)
 +e(\Delta_i\setminus\Sigma_i)-\nu_i
\tag{F23}
$$

is uniformly bounded.

The source conic-fiber argument bounds the Euler characteristic of every omitted reduced fiber by `2r+1`: after the normalized local quotient-cover construction, `-rK` has degree `2r` on the flat scheme fiber, whose reduction is a rational tree with at most `2r` components. Thus the finitely many omitted fibers give a bounded addition to (F23).

Picard number is also uniformly bounded: pullback of numerical divisor classes under `h_i` injects `N^1(B_i)_R` into `N^1(S)_R`, so `rho(B_i)<=20` and `rho(W_i)<=21`. The source terminal Betti identities yield

$$
b_3(W_i)=2+2\rho(W_i)-e(W_i),
\tag{F24}
$$

hence bounded terminal `b_3`. Finally (F18)–(F20), (F24), the source MMP intersection-cohomology transport, and the semistable-path restriction formula give a uniform Hodge bound for the smoothing. This proves Theorems A and B.

For Theorem A alone, finiteness of `h_i` implies smooth `T_i`, smooth `B_i`, and smooth `W_i`. The shorter smooth conic Euler formula and the Matsusaka argument from the previous note give the same conclusion.

## Why a negative-definite union is still insufficient

If the two exceptional configurations differ, even a finite `G`-invariant negative-definite configuration containing both can be contracted to a common Du Val K3. Its quotient then supplies a common nef-big `q`, but a `q`-null root need not be vertical for both original maps. The actual base term can have positive degree on it, and the normal degree can be negative. The lower bound needed for the root coefficients is therefore absent.

Furthermore, the induced maps from the original bases to the common quotient can acquire a birational contraction part. The finite-cover lemma above does not apply to such a part, and discriminant components contracted to points disappear from (F22). This is a second, separate loss of information. Equality (F3) prevents both failures at once. No argument here proves (F3), (F2), or the existence of one of these K3-path degenerations for every strict projective Calabi–Yau threefold.

## Source register

* Burns–Rapoport (1975), Proposition 1.1, p.239: faithfulness on integral second cohomology. Original [PDF](https://numdam.org/item/10.24033/asens.1287.pdf), DOI `10.24033/asens.1287`.
* Mukai, *Lecture notes on K3 and Enriques surfaces*, Basic Observation 3.4, p.4: finite symplectic automorphism order at most eight. Author [PDF](https://www.impan.pl/~pragacz/mukai.pdf). The classification-free alternative (F6) removes dependence on this sharper order bound.
* Birkar, *Singularities on Fano fibrations and beyond*, Theorem 1.6, version `2305.18770v2`: boundedness up to codimension-one isomorphism of rationally connected epsilon-lc varieties with nef negative log canonical class. [Source](https://arxiv.org/html/2305.18770v2).
* The finite-cover discrepancy and ramification formulas are the same ones used in the pinned source conic-base note. The local branch model (F21), the mod-three torsion argument, and the finite-cover Euler application are derived explicitly above.
* [Pinned conic-base note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md) and [pinned terminal-MMP path note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md): exactly the index, conic, Cartan, topology and smoothing inputs stated here.
