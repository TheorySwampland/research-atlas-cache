# The critical seed Gram controls its current block

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 9. This note keeps the prescribed fully coordinate-stable seed order and its original invariant form. It proves an integral orthogonal inclusion of the entire current lattice in the critical seed grade whenever the residue characteristic does not divide `n`. More generally, it gives an exact inverse-Gram compression with a specified factor `n`, and a low-weight quasiprimary extension. These are actual seed-lattice statements, not conditional statements about a freely chosen finite matrix.

The original magnetic top conductor is a different datum. The source explicitly distinguishes its magnetic lattice from the canonical twisted seed top. The new comparison therefore does not identify that conductor with the critical seed Gram cost or claim universal absorption of denominators.

## 1. Keep the two original lattices distinct

Let `R` be the original characteristic-zero DVR, with fraction field `K`, uniformizer `pi`, and residue characteristic `p=2` or `3`. Keep the normalized graded seed order `S` and integral invariant form `B_V`. Full coordinate stability includes the divided operators

\[
T^{[a]}=L_{-1}^{a}/a!,\qquad L_1^{[a]}=L_1^a/a!.
\tag{1}
\]

These are part of the stated seed premise in [the canonical permutation top construction](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/permutation-top-lattice.md#canonical-top). Plain mode closure alone would not imply all the needed divided positive operators. Put

\[
J=S_1,\qquad P=S_n,\qquad
\delta_{S,n}=\min\{d\ge0:\pi^dP^\#\subseteq P\}.
\tag{2}
\]

The canonical twisted module has top literally `P=S_n`. However, [the original magnetic conductor](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-positive-level-reciprocity.md#one-top-conductor-for-every-grade) is defined on

\[
L_+=M\cap P_h^+,\qquad L_-=\sigma L_+,
\qquad
\delta_{\rm top}(m)=\min\{d:\pi^dL_+^{\vee}\subseteq L_-\},
\tag{3}
\]

for the chosen actual magnetic model `M`. Its source states explicitly that `H≅V_n` does not identify the top lattices as `m` varies. The canonical construction instead embeds the opposite top as the literal dual of `S_n`, normalized by evaluation. For a nonperfect seed it only proves that the annihilation map lands in the neutral dual lattice; [its selected discriminant image](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/permutation-top-lattice.md#nonperfect-seed) remains an extra arithmetic input.

Consequently a comparison with (2) cannot be inserted into the magnetic formulas merely by replacing the symbol `delta_top` with `delta_S,n`. The results below concern exactly the specified seed `S` and `B_V`.

## 2. An actual divided-current inclusion and its adjoint

Every current is quasiprimary: `L_1 V_1=0`. Indeed, for `x∈V_1`,
`B_V(L_1x,1)=B_V(x,L_{-1}1)=0`, and the vacuum form is nondegenerate. Define the actual integral maps

\[
E=T^{[n-1]}:J\longrightarrow P,
\qquad F=L_1^{[n-1]}:P\longrightarrow J.
\tag{4}
\]

The Möbius commutation relation gives, on a lowest vector of weight `r`,

\[
L_1^{[k]}T^{[k]}v=\binom{2r+k-1}{k}v.
\tag{5}
\]

At `r=1,k=n-1`, this becomes

\[
\boxed{FE=nI_J,\qquad E^\dagger=F,\qquad
B_V(Ex,Ey)=nB_V(x,y).}
\tag{6}
\]

For example, the divided creation map is literally `Ex=x_{-n}1`; no quasiprimary projection or divided state relation is introduced. Formula (5) follows inductively from
`L_1T^kv=k(2r+k-1)T^{k-1}v`, and the factorials cancel to the displayed binomial. The adjoint is the original invariant-form adjoint, since `L_{-1}^†=L_1`.

### Exact inverse-Gram compression

Choose bases of the original free modules `J` and `P`. Let `G_1,G_n` be their Gram matrices, and use `E,F` also for the matrices of (4). Then

\[
F=G_1^{-1}E^{\mathsf T}G_n,\qquad
E^{\mathsf T}G_nE=nG_1.
\]

Combining these equalities, with no inverse-current matrix remaining on the right, gives

\[
\boxed{G_1^{-1}=\frac1n F G_n^{-1}F^{\mathsf T}.}
\tag{7}
\]

Here `F` is integral on the original lattices. Thus, for every `n≥1`,

\[
\boxed{\delta_{\rm cur}\le\delta_{S,n}+v_\pi(n).}
\tag{8}
\]

The sign change `B_V|_{V_1}=-kappa` has no effect on its Smith exponents. At any exterior rank `q≤rank J`, Cauchy–Binet applies to (7) and yields

\[
\boxed{
\delta_{\wedge^q J}
\le\delta_{\wedge^q P}+qv_\pi(n).}
\tag{9}
\]

The left side is the actual largest inverse determinant-form exponent, not `q` separately chosen worst current exponents. In particular, (9) applies to the original third exterior cost used in the current-forest calculation. Zero exterior powers are omitted.

## 3. On the hard prime branches, the entire Smith profile splits

Assume `p∤n`. Then `F/n` is integral, and

\[
e=\frac1n EF\in\operatorname{End}_R(P)
\]

is an integral self-adjoint idempotent. It follows that

\[
\boxed{P=EJ\mathbin{\perp}\ker F.}
\tag{10}
\]

This is an orthogonal direct sum of the original lattices. In particular `EJ` is saturated as a consequence of the retraction; it has not been replaced by its saturation. Its form is the unit multiple `nG_1`. Therefore the complete Smith multiset of the current Gram is a submultiset of the complete Smith multiset of `G_n`.

Writing the current exponents in descending order as `d_1≥d_2≥…` and those of `G_n` as `a_1≥a_2≥…`, one obtains

\[
\boxed{d_j\le a_j,\qquad
\delta_{\rm cur}\le a_1,\qquad
\delta_{\wedge3}\le a_1+a_2+a_3.}
\tag{11}
\]

The third inequality is used only when there are at least three currents. A perfect critical seed Gram forces the entire current Gram to be perfect on these branches. No perfectness in other seed grades is required for that implication.

This is exactly the prime condition relevant to the existing odd dyadic branch and the nontrivial ternary branch: `h` odd implies `n` odd, while `h≡1 mod 3` implies `3∤n`. The original positive-level/source restrictions remain unchanged.

### Integral current-module content

Every current zero mode commutes with `L_{-1}` and `L_1`. Hence both summands in (10) are preserved by the actual `S_1` action. The splitting is therefore also a splitting of integral current representations. For every finite word in current zero modes,

\[
\boxed{
\operatorname{Tr}_{S_n}(x^1_0\cdots x^t_0)
=\operatorname{Tr}_{S_1}(\operatorname{ad}x^1\cdots\operatorname{ad}x^t)
+\operatorname{Tr}_{\ker F}(x^1_0\cdots x^t_0).}
\tag{12}
\]

Every matrix on the right is integral. For `t=2`, the first summand is the Killing form. This is a decomposition of the actual top trace tensors, rather than a substitution of the current trace for the whole top trace. Its complementary trace cannot be omitted. In particular, it provides an actual integral complement on which the remaining part of the critical trace-form identity must be realized.

## 4. Low-weight extension with its exact scalar obstruction

Let `1≤r≤n`, and let

\[
\mathfrak q_r=\ker(L_1:V_r\to V_{r-1}),\qquad J_r=S_r\cap\mathfrak q_r.
\]

These are quasiprimary spaces; annihilation by all positive Virasoro modes is not required. For `r≥2`, the original orthogonal Möbius projector over `K` is the finite operator

\[
\boxed{
\Pi_r=\sum_{j=0}^{r-1}
\frac{(-1)^j}{\binom{2r-2}{j}}T^{[j]}L_1^{[j]}.}
\tag{13}
\]

For `r=1`, set `Pi_1=1`. The recurrence obtained by applying `L_1` to each summand makes `L_1 Pi_r=0`; the last possible term vanishes because `L_1^r V_r=0`. The operator fixes `q_r` and is self-adjoint term by term, so it is the orthogonal projector. This proof also establishes nondegeneracy on `q_r`. The lattice `J_r` is the literal integral kernel, not an assumed direct summand for the form.

Define

\[
b_{n,r}=\binom{n+r-1}{n-r},\qquad
E_{n,r}=T^{[n-r]}|_{J_r},\qquad
E_{n,r}^{\dagger}=\Pi_r L_1^{[n-r]}.
\tag{14}
\]

Then the actual equality is

\[
\boxed{E_{n,r}^{\dagger}E_{n,r}=b_{n,r}I_{J_r}.}
\tag{15}
\]

If `Pi_r` preserves `S_r` and `b_{n,r}` is a unit, the same retraction proof gives an integral orthogonal summand `E_{n,r}J_r` of `S_n`, with its exact Smith multiset unchanged. Different `r` give orthogonal images: one moves more raising operators across the form than the smaller descendant degree, annihilating the quasiprimary input. Thus all such unit branches may be split simultaneously.

There is also a uniform explicit bound when these unit conditions fail. Put

\[
\eta_r=\max_{0\le j\le r-1}v_\pi\binom{2r-2}{j}\quad(r\ge2),
\qquad \eta_1=0.
\]

Then `pi^eta_r Pi_r` maps `S_r` into `J_r`. The matrix
`F_{n,r}=pi^eta_r Pi_r L_1^[n-r]` is integral from `S_n` to `J_r`, and the literal Gram compression is

\[
\boxed{
G_{J_r}^{-1}
=\frac{1}{\pi^{2\eta_r}b_{n,r}}
F_{n,r}G_n^{-1}F_{n,r}^{\mathsf T}.}
\tag{16}
\]

Accordingly

\[
\boxed{
\delta_{J_r}\le\delta_{S,n}+2\eta_r+v_\pi(b_{n,r}).}
\tag{17}
\]

The two projector costs in (16) and the scalar binomial cost are retained. Formula (17) is a sufficient bound, not a claim that this projection has minimal denominator.

### A concrete symbolic ternary range

At `p=3`, `Pi_2=1-TL_1/2` is integral. For `n≥2`,

\[
b_{n,2}=\frac{n(n^2-1)}6.
\tag{18}
\]

On the nontrivial ternary branch `3∤n`, it is a unit precisely when `n` is not congruent to `1` or `-1` modulo `9`. In that range both the current block and the weight-two quasiprimary block split orthogonally into `S_n`. Since
`S_2=TS_1 ⊥ J_2` at three, the entire original weight-two Smith multiset is a submultiset of the critical seed Smith multiset. This is an all-`n` symbolic criterion, not a scan of examples. At the two excluded residue classes, the exact cost `v_pi(b_n,2)` remains; the unit splitting is not asserted.

## 5. Consequence and limit for the current-forest bound

The [complete forest reduction](current-forest-trace-reduction.md) obtained the actual ideal

\[
S_{\rm return}\in c^2\left(
R+2\pi^{-\delta_{\rm cur}}R
+6\pi^{-(\delta_{\wedge3}+2\delta_{\rm cur})}R\right).
\tag{19}
\]

The present [quadratic-current calculation](current-quadratic-arithmetic.md)
strengthens (19) by removing its bare `R` summand. Applying (11) to that
improved bound gives the valid sufficient seed-only replacement on `p∤n`:

\[
\boxed{
S_{\rm return}\in c^2\left(
2\pi^{-a_1}R
+6\pi^{-(3a_1+a_2+a_3)}R\right),}
\tag{20}
\]

with the exterior term omitted for fewer than three currents. This also applies to the positive-height family and its first three interpolation coefficients, by the current-return theorems. The sharper original current profile remains available; (20) is useful when the critical seed Gram is the datum controlled. In particular a perfect critical seed Gram gives `S_return∈2c^2R` on these branches, without assuming perfectness of every seed grade.

Equations (7)–(12) are unconditional for the supplied coordinate-stable seed and the indicated prime branch. Transferring (20) to the original magnetic `c=pi^delta_top(m)` still requires an actual compatible top-lattice/pairing comparison, which is absent from the source inputs listed in Section 1. The original selected operator premise can hold for a top not stable under the seed `L_±1`; its natural divided twisted operators are `L_±m/m` instead. Hence one cannot apply (4) to that magnetic top by renaming its underlying vector space `V_n`.

The note neither changes the original scalar `c` nor asserts that `S_return-A-8P` lies in `4R`. It isolates a true low-grade seed constraint, an actual integral complementary current representation, and an exact source boundary for the proposed magnetic-metric shortcut. No independent audit or VOA-family calculation was added.

## 6. Full grading removes the conformal-content slack

The preceding [weight-two state calculation](casimir-vacuum-arithmetic.md#4-exact-state-cost-and-a-concrete-circularity-test) retained the local bound `0≤e_omega≤v_pi(2)`. For the full graded mode-closed seed order used here, the stronger conclusion is

\[
\boxed{e_\omega=0.}
\tag{21}
\]

Indeed, if `pi^(-s)omega∈S_2`, its mode of index one is `pi^(-s)L_0` and must preserve every `S_j`. Whenever `V_j≠0`, applying it to a primitive lattice vector in `S_j` forces `s≤v_pi(j)`. Both `V_2` and `V_3` are nonzero: the conformal vector is nonzero, and `L_1 Tomega=4omega` makes `Tomega` nonzero in characteristic zero. Since `2` and `3` are coprime, `s≤0`. Under the earlier premise `omega∈S_2`, this proves (21), including at ramified primes. The argument uses full grading and actual mode closure; it would not follow from a lone weight-two bilinear lattice.

Consequently the exact one-slot contribution to the earlier signed weight-two state cost is
`v_pi(12)-delta-v_pi(D)`, with no conformal-content subtraction. The other current multidegrees retain their own costs. In particular, state integrality of that complete Casimir at unit original `c` requires `D/12∈R`; it cannot be justified from a weaker target containing the factor `n` alone.

There is an inherited direct seed comparison which clarifies this boundary. The [full-grade corrected trace Casimir](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility/work/full-grade-trace-casimir.md#exact-trace-state) already proves

\[
\kappa_n=(-1)^n\sum_{i,j,k\ge0}(-1)^j
\bigl(L_1^{[k]}u_i\bigr)_{2n-j-k-3}L_1^{[j]}u^i
=\frac D{12}\omega.
\tag{22}
\]

Here `u_i,u^i` are the actual seed grade-`n` dual bases, and all descendant corrections are retained. Formula (22) is an accepted source result, not a new trace-Casimir derivation in this batch. Clearing the one original seed dual by `pi^delta_S,n` puts every state on its left in `S_2`. Combining it with (21) gives

\[
\boxed{
\delta_{S,n}+v_\pi(D)\ge v_\pi(12),
\qquad
S_n=S_n^\#\Longrightarrow D/12\in R.}
\tag{23}
\]

The case `D=0` is read with valuation `+infinity`. Only critical-grade self-duality is needed for this conditional conclusion. The source's [pairing-layer analysis](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/primary-radical-filtration.md#the-pairing-filtration) already gives deeper structural constraints under hypothetical ternary failure, so (23) is not presented as a solution to that missing normalization problem.

The new Hasse splittings above show which actual low-grade Gram blocks must already occur inside this critical seed discriminant. Equation (21) removes a needless conformal-content freedom in the earlier state-cost interface. None of these conclusions constructs a critical self-dual seed order, bounds the specified magnetic conductor by the critical seed conductor, or permits cancellation of the original scalar `c`.
