# Contracted pair return on the physical vacuum deck

Author derivation, continuation batch 2, from the read-only source `TheorySwampland/lin-pei-divisibility` at `adaae4f7dae63e75d0921576afbdae399a83a47b`. The universal Lin–Pei proposition remains open. This note derives an actual finite neutral-state reconstruction for the contracted pair modes in the complete physical-vacuum return of `F_h-X_h`. It then retains the complete four-field coefficient tensor in a reachable/observable pairing. No unitarity, positive pairing, new charge-two lattice, or extra original coevaluation is assumed.

## Original input

Use exactly the actual magnetic VOA, physical deck convention, canonical seed order, and top coevaluation of the source notes

- [charged-vacuum-complete-source.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-vacuum-complete-source.md);
- [charged-vacuum-mode-carrier.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-vacuum-mode-carrier.md);
- [charged-fractional-circle-return.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-fractional-circle-return.md);
- [charged-neutral-source-reconstruction.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-neutral-source-reconstruction.md).

Put

\[
h=nm,\quad m>\max(2n,3),\quad
\beta=n/m,\quad b=-n\pmod m,\quad
\alpha=1-\beta,\quad
\lambda_j=h-\beta+j.
\tag{1}
\]

The retained physical magnetic-twisted module has sector-one grades `lambda_j`, `j>=0`, canonically identified with the seed grades `V_{mj}`. The actual bottoms needed below are

\[
\mu_{2,b}=h+1-2\beta,
\qquad \mu_{0,b}=\kappa,
\qquad
\kappa=\begin{cases}1,&V_1\ne0,\\2,&V_1=0.\end{cases}
\tag{2}
\]

The lower physical seed label is fixed here to `s=0`, the vacuum deck. The integers `j,l` are descendant-grade offsets within that one fixed deck; they are not the lower seed label `s` used elsewhere in the source. In particular the sector-two seed residue is `m-n>=2`, so its bottom is exactly the displayed value with `epsilon_2=1`. For a different lower seed deck, replace `beta` by `(n-s)/m` and retain its actual `epsilon_2`; the general upper exponent would be `U_l=h+l+1-epsilon_2` and the degree bound `D_lj=3h+j+l-kappa-epsilon_2`. Those other decks are not asserted to satisfy the vacuum-specific bound (18).

Every original top field has weight `h` and is primary. Retain dual bases `u_i in P^+_h`, `v^i in P^-_h` with `B(u_i,v^j)=delta_ij`, and the originally prescribed one-dual scalar `c=pi^delta`. Write `hat v^i=c v^i`. The mode grid of the negative field is `alpha+Z`; that of the positive field is `-alpha+Z=beta+Z`.

Let `P_j` denote the actual grade projection in sector one, and let its lattice be the canonical `S_{mj}`. All projections below select actual input and output grades of a mode word. No projection to the original charged top is inserted inside a field product.

## Contract the top tensor first

For `j,l>=0` and `k in Z`, define the complete paired mode block

\[
\boxed{
T^{lj}_k=
P_l\sum_i
(\widehat v^i)_{\alpha+k}
(u_i)_{2h+j-l-2-\alpha-k}
P_j.
}
\tag{3}
\]

The sum contracts one entire original top coevaluation before any valuation estimate. It is invariant under changing the original top basis. It is distinct from either one labelled charged path or the maximum norm over the separate label pairs.

The complete source compiler supplies four-field words in the original order

\[
(v^i)_{r_1}(u_i)_{r_2}(v^j)_{r_3}(u_j)_{r_4}
\tag{4}
\]

for both `F_h` and `X_h`. For `X_h`, the middle two labels come from the original product `(u_i)_a v^j` in `K_ij`; the compiler unfolds this product in that order. The coefficient of each compiled word depends on its weights, mode indices, and homogeneous output grades, and does not depend on the top basis labels `i,j`.

Therefore, after collecting identical grade/mode patterns, there is a finite matrix of tame integral coefficients `C=(C_ab)` such that

\[
\boxed{
c^2\ell_0(F_h-X_h)
=\sum_{a,b}C_{ab}\,
\langle\mathbf1^*,T_aT_b\mathbf1\rangle.
}
\tag{5}
\]

Here `T_a` has type `lambda_j -> lambda_0`, `T_b` has type `lambda_0 -> lambda_j`, and the finite index includes every compatible middle grade. The coefficients are obtained by the source's finite Borcherds compiler applied to the two full state trees, followed only by collecting equal adjacent paired blocks. This gives a deterministic definition of `C`; it does not replace the source by an independently chosen quadratic expression. Each `T` contains one `c`, so (5) has exactly the original `c^2`.

In particular, (5) is constructed before the alternative commutator rewriting to a `v v u u` quartet. No pairing of nonadjacent labels is used. All singular terms that appear in that alternative formula are already present in the original complete state trees and their compiler. The common singular kernel of `charged-vacuum-complete-source.md` is not deleted.

## Finite reconstruction of every paired mode

Define an operator-valued formal matrix coefficient, with expansion at infinity,

\[
F_{lj}(t)=\sum_{k\in\mathbb Z}T^{lj}_k\,t^{-\alpha-k-1}.
\tag{6}
\]

Homogeneity fixes the second mode in (3); equivalently (6) is the grade-projected matrix coefficient of `sum_i Y(hat v^i,t)Y(u_i,1)`. No analytic specialization is required.

Set

\[
L_j=2h+j-\kappa-1,\qquad U_l=h+l,\qquad
D_{lj}=L_j+U_l=3h+j+l-\kappa-1.
\tag{7}
\]

Then the actual matrix coefficient has the finite form

\[
\boxed{
F_{lj}(t)=t^{-\alpha-L_j}(t-1)^{-2h}P_{lj}(t),
\qquad P_{lj}\in\operatorname{Hom}_K(V_{mj},V_{ml})[t],
\quad \deg P_{lj}\le D_{lj}.
}
\tag{8}
\]

### Actual endpoint bound

In the ordering (3), the intermediate state after the rightmost positive field has weight

\[
\lambda_l-h+(\alpha+k)+1=k+l+2-2\beta
\]

in sector two. Its actual bottom (2) forces `k>=h-l-1`. Consequently `t^alpha F_lj(t)` at infinity has highest possible exponent `l-h`, and multiplication by `(t-1)^{2h}` gives highest exponent at most `U_l=h+l`.

For the reversed ordering, the rightmost negative field has intermediate weight

\[
\lambda_j+h-(\alpha+k)-1=2h+j-k-2
\]

in sector zero. Its actual bottom forces `k<=2h+j-kappa-2`. Thus the expansion at zero of the same locality-multiplied coefficient has lowest possible exponent at least `-L_j`.

The product of two weight-`h` states has no singular OPE term with mode index at least `2h`, because such a state would have negative weight. Twisted locality therefore equates the two expansions after multiplication by `(t-1)^{2h}`. Multiplication by `t^alpha` cancels the specified fractional mode grid. The resulting common formal distribution is bounded above by `U_l` and below by `-L_j`, hence is a Laurent polynomial. Multiplication by `t^{L_j}` proves (8). This argument uses only actual locality and the two actual bottoms, rather than an assumption about integral charged intertwining operators.

### Collision coefficient

Define the actual neutral Casimir states, including every regular OPE product,

\[
\boxed{
C_d=\sum_i(\widehat v^i)_{2h-d-1}u_i\in U_d,
\qquad d\ge0,
}
\tag{9}
\]

and their ordinary neutral mode maps

\[
R_d^{lj}=P_l(C_d)_{d+j-l-1}P_j.
\tag{10}
\]

The mode in (10) is dictated by the actual input/output weights; it is a zero mode only for `j=l`. Twisted associativity expanded at `t=1+w` gives

\[
F_{lj}(1+w)=\sum_{d\ge0}R_d^{lj}w^{d-2h}.
\tag{11}
\]

The usual weak-associativity prefactor is a power of `1+w`, a unit in this expansion, and can be canceled over the coefficient field. No branch is changed: `(1+w)^alpha` always has constant coefficient one. There is no extra factor of `(1+w)^alpha` on the right of (11); that factor occurs when forming the polynomial (8).

Indeed (8) and (11) give the exact polynomial identity

\[
\boxed{
P_{lj}(1+w)=
\sum_{r=0}^{D_{lj}} B_r^{lj}w^r,
\qquad
B_r^{lj}=\sum_{d=0}^r
\binom{\alpha+L_j}{r-d}R_d^{lj}.
}
\tag{12}
\]

All coefficients of the untruncated right side above degree `D_lj` vanish by (8). Thus (12) retains every neutral singular term `d<2h` and every required regular term `2h<=d<=D_lj`. Neither a vacuum-only nor a primary-only projection appears.

Finally put `e_kr=k+1-L_j+r-2h`. Expansion at infinity recovers each original block explicitly:

\[
\boxed{
T_k^{lj}
=\sum_{\substack{0\le r\le D_{lj}\\ e_{kr}\ge0}}
(-1)^{e_{kr}}\binom{r-2h}{e_{kr}}B_r^{lj}.
}
\tag{13}
\]

A binomial coefficient with nonnegative integer upper argument vanishes beyond that argument; negative integer upper arguments use their ordinary integral convention. Since `alpha in Z_p` for `p=2,3`, every coefficient in (12)–(13) is integral at both relevant primes. Formula (13) holds for every `k`, including arbitrarily high intermediate sector-two grades. It is a bound on contracted returning maps at fixed sector-one endpoint grades, not on all individual charged maps.

## Automatic finite neutral bound

The canonical seed and tensor lattice is

\[
L=(S^{\otimes m})^{C_m},\qquad H_R=S_n.
\]

Its complete ordinary neutral action on the canonical permutation-twisted seed lattice is integral. Use paired Smith bases in each `L_d`,

\[
B(e_{d,a},f_{d,b})=\pi^{s_{d,a}}\delta_{ab}.
\tag{14}
\]

Let `rho` be the actual neutral zero-mode action on the original charged top `H_R`, and let `E=exp(L_1)` be the supplied divided positive-coordinate operation. The actual neutral transpose identity in the source gives, at every weight `d`,

\[
\boxed{
B(C_d,x)=(-1)^h c\,\operatorname{Tr}_{H}\rho(Ex),
\qquad
C_d=(-1)^h c\sum_a
\pi^{-s_{d,a}}\operatorname{Tr}_{H}\rho(Ee_{d,a})f_{d,a}.
}
\tag{15}
\]

This identity retains the original coevaluation. The inverse neutral Gram in the second expression is used to calculate the actual coefficients of this same state; no additional source coevaluation is appended. The traces are integral because both the positive-coordinate operation and the actual neutral action preserve the specified lattices.

For a supplied finite weight cutoff `D_*`, define the signed coefficient exponent

\[
\gamma_{D_*}=
\max_{\substack{0\le d\le D_*\\a}}
\left(s_{d,a}-\delta-
v_\pi\!\left(\operatorname{Tr}_{H}\rho(Ee_{d,a})\right)\right).
\tag{16}
\]

Zero traces contribute `-infinity`. Thus `C_d in pi^{-gamma}L_d` for every retained `d`, exactly retaining all trace cancellations. If all these states vanish, their contracted pair maps vanish too. A nonnegative denominator-clearing bound is `max(0,gamma)`; negative `gamma` records actual divisibility.

Equations (12)–(13) and integral ordinary neutral action prove the new automatic estimate

\[
\boxed{
T_k^{lj}(S_{mj})\subseteq
\pi^{-\gamma_{D_*}}S_{ml}
\quad\text{for every }k,
\qquad D_{lj}\le D_*.
}
\tag{17}
\]

Its input is finite ordinary neutral pairing and top-trace data. No independent integral structure for charged fields on sector two remains in this estimate. A coarser explicit bound replaces (16) by `max_{d,a}s_{d,a}-delta`, but that discards genuine trace divisibility and is not the preferred criterion.

For the complete source (5), the accepted compiler keeps every grade at most `22h+1`. A middle sector-one grade is `h-beta+j`, hence `j<=21h+1`. One endpoint of each paired block in (5) is the physical vacuum, so `j=0` or `l=0`. Consequently it suffices to use

\[
\boxed{D_*=24h-\kappa.}
\tag{18}
\]

This proves, at exactly the originally prescribed normalization,

\[
\boxed{
c^2\ell_0(F_h-X_h)\in\pi^{-2\gamma_{24h-\kappa}}R.
}
\tag{19}
\]

If `gamma<=0`, the complete vacuum return is integral at the original `c^2`; if `gamma<0`, (19) records the additional divisibility. This is not cancellation of `c^2`, and it is not the complete physical first/secondary trace relation. Universal control of the finite neutral trace/Gram valuations in (16) remains open. The bound can be coarser than a directly evaluated selected source; the next section retains those additional cancellations.

## Actual cancellation in the singular row

One neutral coefficient can be removed without an arithmetic assumption:

\[
\boxed{C_1=0.}
\tag{20}
\]

Indeed `U_1` is the diagonal current algebra, `r_0` fixes it pointwise, and its actual action on `H=V_n` is the seed current zero-mode action. Every such operator is skew-adjoint for the nondegenerate invariant form on `V_n`, hence has trace zero in characteristic zero. For `x in U_1`, `Ex=x`, so (15) gives `B(C_1,x)=0`. Nondegeneracy on `U_1` proves (20). Individual uncontracted top-pair weight-one products need not be zero. This is an actual complete-coevaluation cancellation, not a cancellation in an artificial matrix model.

The vacuum coefficient is retained as `C_0=(-1)^h c dim(H) 1`. Higher nonconformal coefficients remain. The general commutator of the contracted pair with its reversed ordering is exactly the sum of the neutral `C_d` mode maps, with its original binomial coefficients; (20) deletes only its weight-one row.

## Reachable and observable source

The full coefficient tensor in (5) can give a sharper result than either the individual pair bound or (19). Let

\[
x_b=T_b\mathbf1,\qquad
\varphi_a=\mathbf1^*T_a,
\tag{21}
\]

in the finite middle sector-one space and its ordinary restricted dual. These use exactly one original factor `c` each.

The observable row is also an actual contragredient field construction. Since the original top fields are primary,

\[
\left((\widehat v^i)_r(u_i)_s\right)^\vee
=(u_i)_{2h-s-2}(\widehat v^i)_{2h-r-2}
\tag{22}
\]

on the contragredient twisted module; the two signs `(-1)^h` cancel. Equation (22) reverses the entire product as an adjoint. It does not commute the fields or erase a singular commutator. The pairing between a module and its restricted dual introduces no inverse Gram and assumes neither a positive form nor a self-identification of the twisted module.

Let `R_0` be the lattice generated by the actual `x_b`, and let `O_0` be that generated by the restrictions of the actual `varphi_a` to `K R_0`. Quotient `R_0` by its intersection with the common `K`-kernel of `O_0`; restrict `O_0` to that quotient. The resulting lattices `R_eff,O_eff` are finite free and have a nondegenerate `K`-pairing. Their common rank is the rank of the finite actual matrix

\[
H_{ab}=\varphi_a(x_b).
\tag{23}
\]

This is a quotient by actual unobservable mode combinations. It is not a saturation that declares a nonzero source integral.

Choose paired Smith bases `r_i,o_i` of these two generated lattices with

\[
o_i(r_j)=\pi^{e_i}\delta_{ij},\qquad e_i\in\mathbb Z.
\tag{24}
\]

The entries can have negative valuations. This Smith calculation is carried out on the existing evaluation pairing; it does not insert a new coevaluation into the VOA expression. Expand the whole source tensor

\[
\Gamma=\sum_{a,b}C_{ab}\varphi_a\otimes x_b
=\sum_{i,j}Z_{ij}o_i\otimes r_j,
\qquad Z_{ij}\in R.
\tag{25}
\]

Then the complete original source is exactly

\[
\boxed{c^2\ell_0(F_h-X_h)=\sum_i\pi^{e_i}Z_{ii}.}
\tag{26}
\]

Every original coefficient, every pair contraction, every unobservable direction, and every surviving diagonal cancellation has been combined before valuation. In particular it is unnecessary that each separately labelled return be integral.

Put `D=max(0,-min_i e_i)` and form the integral numerator

\[
N=\sum_i\pi^{D+e_i}Z_{ii}\in R.
\tag{27}
\]

The exact original-normalization criterion is

\[
\boxed{
c^2\ell_0(F_h-X_h)\in\pi^sR
\quad\Longleftrightarrow\quad
N\in\pi^{D+s}R,
}
\tag{28}
\]

for any specified integer `s`, with the usual fractional-ideal interpretation for negative exponents. The least nonnegative denominator clearing is `max(0,D-v_pi(N))`. Empty effective rank means the complete return is zero.

For comparison, if `d_T` is the best signed entry bound for the contracted `T_a,T_b` on the original canonical sector-one lattice, then `min_i e_i>=-2d_T`, hence

\[
\max(0,D-v_\pi(N))\le D
\le2\max(0,d_T).
\tag{29}
\]

The contracted bound `d_T` is no larger than the corresponding maximum for all uncontracted pair matrices, while (17) gives `d_T<=gamma` on the required blocks. Equations (20), (25)–(28) are the places where further actual source cancellations are retained. No generic matrix example is used as evidence for a VOA valuation.

## Parameter scope

If an additional actual family has the same finite word table and its complete coefficient matrix `C(t)` belongs to a supplied integral polynomial or Kummer source algebra, all maps (21)–(25) are fixed finite linear maps over that algebra. The exact numerator becomes `N(t)`, retaining the same Smith exponents. The selected-source localization criterion can then be applied to the actual augmented relation presentation. This statement does not manufacture an all-order family or a faithful source-to-trace comparison: the fixed table and the complete augmented rows must first be supplied.

The present theorem closes a specific missing estimate interface: contracted charged pair modes at fixed physical endpoint grades can be reconstructed from finitely many ordinary neutral Casimir states, uniformly in the intermediate mode index. It does not give a universal bound on the neutral discriminant/trace numerator, establish a seed circle relation, or remove the physical-square, positive, secondary, and exterior components of the full Lin–Pei comparison.

The reproducible [batch checker](../script/check-source-identity.py) verifies (12)–(13) by independently expanding a scalar polynomial fixture at collision and infinity: 459 exact comparisons over eighteen parameter cases, including the endpoint vanishing range. It rejects dropping the regular neutral OPE tail in every case. The [record](../output/source-identity-check.json) marks these as coefficient fixtures, not VOA realizations. The finite reconstruction theorem itself is proved above from locality and the actual bottoms.

## Source

The third continuation batch makes the complete weight-two state explicit in [Casimir vacuum arithmetic](casimir-vacuum-arithmetic.md), and evaluates every two-step return of that state in [Current fusion return](current-fusion-return.md). It also shows why the all-state condition `gamma<=0` can already contain the conjectural divisibility in that low weight. The sharper observed channel and its two scalar moments retain cancellations that this sufficient state bound cannot see. The higher neutral rows and the full coefficient tensor in (20), (25)–(28) remain necessary.

The pinned source directory is

<https://github.com/TheorySwampland/lin-pei-divisibility/tree/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work>.

The endpoint and mode-grid data are from `charged-fractional-circle-return.md` and `charged-vacuum-complete-source.md`; the original complete alternating compiler and `22h+1` window are from `charged-vacuum-mode-carrier.md`; the ordinary neutral transpose and integral canonical module action are from `charged-neutral-source-reconstruction.md`, equations (1)–(3). The new formulas (8), (12)–(13), (17)–(19), and the retained source criterion (26)–(28) are derived above. No numerical family scan was used.

One focused exact rational calculation checked 416 instances of the collision-to-infinity coefficient conversion (12)–(13), using `h=m=5,7`, both `kappa=1,2`, endpoint offsets `(0,0),(0,2),(2,0),(1,3)`, and 26 consecutive permitted mode indices. It compares two expansions of arbitrary polynomial numerators of the proved degree; it checks arithmetic indices and signs, not VOA realizability or a numerical divisibility family.
