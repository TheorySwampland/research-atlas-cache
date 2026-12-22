# Integral primary source, Hasse translation, and the coupled OPE tail

Research date: 2026-10-27. Batch 2 continuation of the source unit pinned at `adaae4f7dae63e75d0921576afbdae399a83a47b`. The source repository is read only. This follows the new primary-column-generation theorem and the interrupted [primary OPE source](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/positive-primary-ope-source.md) and [primary pair return](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/source-primary-pair-return.md).

**Main result.** A three-term literal `(-2)`-source witness controls the full differentiated singular OPE tail. It gives an integral witness for every Hasse derivative of a current commutator, a uniform `2q` bound for the derivative tower of an original integral primary of weight `q`, and a uniform `2^q q!` bound for the derivative tower of any original integral weight-`q` state. None of these bounds grows with translation height. At three, all weight-one and weight-two towers, and the tower on the actual zero-product of two weight-two states, already lie in ordinary integral `C_2` with no extra denominator.

**Additional result.** The full higher-negative-mode source differs from ordinary integral `C_2` by a precisely organized torsion module: at weight `H`, its exponent divides `lcm(1,...,H-1)`, with logarithmic prime valuation. Prime-power mode indices generate an actual filtered source. The integral alternating-source quotient retains a diagonal `R/2R` layer; an explicit Virasoro source exhibits this layer and a separate exact order-four source discrepancy.

**Scope.** These are identities of original VOA states and actual integral source witnesses. A mode-closed integral model containing the displayed fields is supplied whenever an integral claim is made; its existence with any additional good-model property is not inferred from the complex VOA hypotheses. No source is replaced by a saturated lattice or a new pairing. These results do not prove the original critical first-trace integrality or the universal Lin–Pei conjecture.

## Integral convention

Let `M=\bigoplus_{h\ge0}M_h` be a supplied graded integral vertex-algebra model in the characteristic-zero VOA, containing `\mathbf1`, with `M_0=R\mathbf1`, closed under every state mode. For the stress specialization assume also that `\omega\in M_2`. The ring `R` may be `\mathbb Z`, a localization, or a characteristic-zero DVR. No unimodularity or original OPE positivity is assumed.

Let `D=L_{-1}` and use the original Hasse translations

\[
\partial^{[j]}a=\frac{D^j}{j!}a=a_{(-j-1)}\mathbf1.
\tag{1}
\]

Creation proves that these states are in `M` whenever `a\in M`. Thus no additional closure hypothesis is needed for Hasse translation itself. This does not assert that `\partial^{[j]}a` is in the ordinary derivative submodule `DM`.

Define two graded `R`-submodules, retaining their different sources:

\[
\begin{aligned}
C^{\mathrm{ord}}&=\operatorname{span}_R\{a_{(-2)}b:a,b\in M\},\\
C^{\mathrm{neg}}&=\operatorname{span}_R\{a_{(-m)}b:a,b\in M,\ m\ge2\}.
\end{aligned}
\tag{2}
\]

No algebra structure on the quotient by `C^{\mathrm{ord}}` is used below. In particular, ordinary integral `C_2` is not silently enlarged to the full higher-negative span.

The following exact identities supply all needed source conversions:

\[
\boxed{
\begin{aligned}
(\partial^{[r]}a)_{(-s)}b
 &=\binom{s+r-1}{r}a_{(-s-r)}b,\qquad s\ge1,\\
(m-1)a_{(-m)}b
 &=(\partial^{[m-2]}a)_{(-2)}b,\qquad m\ge2,\\
j\partial^{[j]}v
 &=D\partial^{[j-1]}v
   =(\partial^{[j-1]}v)_{(-2)}\mathbf1,\qquad j\ge1.
\end{aligned}}
\tag{3}
\]

The coefficient needed for a literal source conversion is therefore `m-1` or `j`, rather than the factorial arising from an ordinary-derivative presentation. The original state `\partial^{[r]}a` is integral by (1).

Ordinary `C_2` is stable under every Hasse translation. The full witness is

\[
\boxed{
\partial^{[j]}(a_{(-2)}b)
=\sum_{r=0}^j
(\partial^{[r]}a)_{(-2)}\partial^{[j-r]}b.
}
\tag{4}
\]

This follows from the divided Leibniz identity for the original translation action. It retains the same original field labels with actual divided descendants.

## Exact comparison with the full negative source

For `H\ge1`, put

\[
L_H=\operatorname{lcm}(1,2,\ldots,H-1),
\qquad L_1=1.
\tag{5}
\]

**Theorem 1.** At every fixed output weight,

\[
\boxed{L_H C^{\mathrm{neg}}_H\subseteq C^{\mathrm{ord}}_H.}
\tag{6}
\]

Indeed, a nonzero higher-negative pair has a positive-weight left input; a scalar vacuum left input has no such mode. If its input weights are `a_0\ge1`, `b_0\ge0`, then

\[
H=a_0+b_0+m-1,
\qquad 1\le m-1\le H-1.
\]

Multiply its source conversion in (3) by the integer `L_H/(m-1)`. Summing these actual witnesses proves (6), without any saturation step.

If `R` is a DVR of residue characteristic `p`, with `v_\pi(p)=e`, then

\[
\boxed{v_\pi(L_H)=e\,\lfloor\log_p(H-1)\rfloor}
\tag{7}
\]

for `H\ge2`. The empty case has valuation zero. This is a bound on the source discrepancy at a specified output weight, not on the whole `C_2` quotient or on an original inverse-Gram tensor.

There is also a useful exact prime-typical organization. Work over `R` where all integers prime to `p` are units. Write `t=m-1=p^r u`, `p\nmid u`. Then

\[
\boxed{
\binom{t}{p^r}a_{(-m)}b
=(\partial^{[t-p^r]}a)_{(-p^r-1)}b.
}
\tag{8}
\]

The binomial coefficient is a `p`-unit: modulo `p`, the coefficient of `X^{p^r}` in `(1+X)^t` is `u`. Thus the full higher-negative span is generated by the actual indices

\[
2,\ p+1,\ p^2+1,\ldots,
\]

with the displayed original Hasse descendant attachment kept on the first input. This rewriting does not keep that descendant primary and does not authorize replacing its original source by a free primary label.

Let `C_r` be the span of the indices through `p^r+1`; `C_0=C^{\mathrm{ord}}`. For `r\ge1`,

\[
(\partial^{[p^r-p^{r-1}]}a)_{(-p^{r-1}-1)}b
=\binom{p^r}{p^{r-1}}a_{(-p^r-1)}b,
\tag{9}
\]

and the binomial has exact `p`-valuation one. Consequently

\[
\boxed{pC_r\subseteq C_{r-1}.}
\tag{10}
\]

These are actual source submodules, not abstract layers added to the model. At weight `H`, only `r\le\lfloor\log_p(H-1)\rfloor` can occur. At two every higher prime-power index in this list is odd; at three every such index is even. Their actual derivative attachments and the residual Hasse rows still matter for source symmetry.

## Integral source symmetry

For homogeneous inputs of a fixed total output weight, skew symmetry is the finite state identity

\[
\boxed{
a_{(-m)}b-(-1)^{m+1}b_{(-m)}a
=\sum_{j\ge1}(-1)^{m+j-1}
\partial^{[j]}(b_{(-m+j)}a).
}
\tag{11}
\]

All terms are integral original states. The terms with a vacuum output vanish under a positive translation.

Modulo ordinary `C_2`, a term with `p\nmid j` is zero over a `p`-local ring by (3). Thus the exact remaining skew defect is represented by only the rows with `p\mid j`. Such a row has an actual annihilator `j`; it must not simply be discarded. In addition, (4) permits dropping a translated inner state only when that state already has its literal ordinary `C_2` witness.

For a finite free homogeneous source lattice `P` and the full Hasse derivative quotient

\[
\overline M_H=M_H\Big/\sum_{j\ge1}\partial^{[j]}M_{H-j},
\tag{12}
\]

the map `a\otimes b\mapsto a_{(-m)}b` factors as follows:

- if `m` is odd, through `\operatorname{Sym}^2_R P`;
- if `m` is even, through
  `W^-(P)=(P\otimes_RP)/\langle a\otimes b+b\otimes a\rangle`.

The second source is not automatically the exterior square. If `2` is a nonunit, its exact diagonal layer is

\[
\boxed{
0\longrightarrow F^*(P/2P)
\longrightarrow W^-(P)
\longrightarrow\Lambda_R^2P\longrightarrow0.
}
\tag{13}
\]

Here `F^*` is Frobenius pullback over `R/2R`, and the first map sends `z\otimes\bar a` to `z[a\otimes a]`. With a chosen basis `e_i`, the middle module is the direct sum of free off-diagonal classes `e_i\otimes e_j` for `i<j` and diagonal classes `e_i\otimes e_i` killed by two. This proves exactness and clarifies why the diagonal map is Frobenius-semilinear rather than an ordinary linear assignment in `a`.

At three, two is a unit and the middle source is the ordinary exterior square. At two, the diagonal layer must be retained unless its actual field image is separately proved zero. The source sequence does not claim this diagonal module injects into the actual state quotient; further genuine VOA relations may kill part of it.

An exact source comparison before any quotient can be recorded as

\[
A_m(1-(-1)^{m+1}\tau)=\partial B_m,
\tag{14}
\]

where `A_m(a\otimes b)=a_{(-m)}b`, the `j`-component of `B_m(a\otimes b)` is `(-1)^{m+j-1}b_{(-m+j)}a`, and `\partial` on that component is `\partial^{[j]}`. The arithmetic row `j\partial^{[j]}` is the literal source in (3). This retains the torsion connecting the symmetric or skew source to ordinary `C_2`.

## Coupled singular-tail witness

The strongest new identity avoids any division, projector, or Gram matrix.

**Theorem 2.** For any original integral states `a,b` and integer `j\ge2`,

\[
\boxed{
\begin{aligned}
\mathscr T_j(a,b)
&:=\sum_{i\ge0}(-1)^i(i+1)
\partial^{[j+i]}(a_{(i)}b)\\
&=a_{(-2)}\partial^{[j-2]}b
-D\bigl(b_{(-j+1)}a\bigr)
+(\partial^{[j-2]}b)_{(-2)}a
\ \in C^{\mathrm{ord}}.
\end{aligned}}
\tag{15}
\]

The sum is finite by truncation, and every singular OPE output remains in it. The derivative term is itself the literal source `(b_{(-j+1)}a)_{(-2)}\mathbf1`.

**Proof.** Apply the actual mode commutator to the original vacuum:

\[
[a_{(-2)},b_{(-j+1)}]\mathbf1
=\sum_{i\ge0}\binom{-2}{i}
(a_{(i)}b)_{(-j-i-1)}\mathbf1.
\]

Since `\binom{-2}{i}=(-1)^i(i+1)`, creation identifies this with the first line of (15). Its left side is

\[
a_{(-2)}\partial^{[j-2]}b-b_{(-j+1)}Da.
\]

Translation gives

\[
b_{(-j+1)}Da
=D(b_{(-j+1)}a)-(j-1)b_{(-j)}a,
\]

and the last term is `(\partial^{[j-2]}b)_{(-2)}a` by (3). This proves the complete three-term witness. `\square`

The proof has no assumption of primarity, nondegenerate pairing, positivity, or strong rationality. Applying it to a contracted source retains the original contraction coefficients; it does not make nonintegral dual coefficients integral.

### Current specialization

Let `a,b\in M_1`. Only `a_{(0)}b\in M_1` and `a_{(1)}b\in R\mathbf1` can be nonzero among the singular products. Every positive Hasse derivative of the second output is zero. Thus

\[
\boxed{
\partial^{[j]}(a_{(0)}b)
=a_{(-2)}\partial^{[j-2]}b
-D(b_{(-j+1)}a)
+(\partial^{[j-2]}b)_{(-2)}a
\in C^{\mathrm{ord}},\qquad j\ge2.
}
\tag{16}
\]

For `j=1`, the ordinary derivative witness is immediate. For example,

\[
\partial^{[2]}(a_{(0)}b)
=a_{(-2)}b+b_{(-2)}a-D(b_{(-1)}a).
\tag{17}
\]

This is a lossless integral nonconformal source for the entire translation tower of the derived current lattice. The map

\[
M_1\longrightarrow M_{j+1}/C^{\mathrm{ord}}_{j+1},
\qquad u\longmapsto\partial^{[j]}u
\]

therefore factors through the actual integral abelianization `M_1/[M_1,M_1]`. No saturation of the bracket lattice is performed. If that integral current Lie algebra is perfect, all its positive Hasse derivatives are ordinary `C_2` sources. Complex semisimplicity alone does not imply this integral perfection.

### Original primary specialization

Let `b\in M_q` be an original Virasoro primary, `q\ge1`, and take `a=\omega`. The only singular outputs are `Db` and `qb`. Equation (15) gives

\[
\boxed{(j+1-2q)\partial^{[j+1]}b\in C^{\mathrm{ord}}.}
\tag{18}
\]

Together with the literal witness `k\partial^{[k]}b\in C^{\mathrm{ord}}`, this proves

\[
\boxed{\gcd(k,2q)\,\partial^{[k]}b\in C^{\mathrm{ord}}
\qquad(k\ge1).}
\tag{19}
\]

For `k\ge3`, use integer Bezout coefficients for `k` and `k-2q`; for `k=1,2`, (3) gives the claim directly. In particular, the single constant `2q` clears the whole original primary translation tower, independently of translation height.

At a prime `p`, the sufficient source cost is at most

\[
v_\pi(p)\min\{v_p(k),v_p(2q)\}.
\]

No primary projector is used: `b` must be the actual original integral primary label. If it was first obtained by a nonunit projector, that previous cost remains.

The same proof applies when every positive Virasoro return of `b` is a vacuum scalar, because its positive Hasse derivatives vanish. In particular, it applies to the original stress vector itself, with `q=2`, and gives `\gcd(k,4)\partial^{[k]}\omega\in C^{\mathrm{ord}}`. This does not call the stress vector an ordinary primary.

### Arbitrary original state

There is a weaker uniform bound needing no primary decomposition at all.

**Theorem 3.** If `b\in M_q`, `q\ge1`, put `A_q=2^q q!`. Then

\[
\boxed{A_q\,\partial^{[k]}b\in C^{\mathrm{ord}}
\quad\text{for every }k\ge1.}
\tag{20}
\]

**Proof.** For `k\ge3`, specialize (15) to `a=\omega`, `j=k-1`. Retain every positive Virasoro return:

\[
(k-2q)\partial^{[k]}b
+\sum_{i\ge1}(-1)^{i+1}(i+2)
\partial^{[k+i]}L_i b\in C^{\mathrm{ord}}.
\tag{21}
\]

Each nonzero nonvacuum `L_i b` has weight strictly less than `q`; a vacuum return has zero positive derivative. By induction, multiplication by `A_{q-1}` clears all terms in the sum, since every lower `A_s` divides `A_{q-1}`. Subtract the actual ordinary derivative witness for `A_{q-1}k\partial^{[k]}b`. The resulting scalar is `2qA_{q-1}=A_q`. For `k=1,2`, (3) suffices because `A_q` is even. The `q=1` start has only a possible vacuum lower return, and the same argument gives `A_1=2`. `\square`

The bound is attached to the original seed weight, not the growing output weight. For a finite set of original homogeneous labels of weights at most `Q`, the one scalar `2^Q Q!` clears their entire translation towers into ordinary `C_2`, with the actual recursively constructed witnesses. It does not clear arbitrary new field products, fractional modes, primary projectors, or inverse-Gram insertions. Coefficientwise uniform clearing alone is not asserted to be one finite polynomial source carrier in an external sewing parameter.

### Ternary low-state return

Over a ring where every integer prime to three is a unit, `A_1=2` and `A_2=8` are units. Therefore

\[
\boxed{\partial^{[k]}M_1+\partial^{[k]}M_2
\subseteq C^{\mathrm{ord}}\qquad(k\ge1).}
\tag{22}
\]

For any original integral `a,b\in M_2`, (15) is exactly

\[
\partial^{[j]}(a_{(0)}b)
-2\partial^{[j+1]}(a_{(1)}b)
+3\partial^{[j+2]}(a_{(2)}b)
\in C^{\mathrm{ord}}.
\tag{23}
\]

The remaining `i=3` output is vacuum and has zero derivative. The last two displayed outputs have weights two and one, so (22) supplies their actual ordinary-source witnesses. Hence

\[
\boxed{\partial^{[j]}(M_2{}_{(0)}M_2)
\subseteq C^{\mathrm{ord}}\qquad(j\ge1),}
\tag{24}
\]

with no ternary denominator. These are raw actual zero-product outputs, not a freely projected weight-three primary lattice. The full inverse-Gram contraction in the ternary critical insertion is not changed by this result.

## Actual Virasoro source test

The following small source calculations show that the retained torsion is real. They do not scan VOA families or test divisibility coefficients.

Take the vacuum Virasoro subalgebra at `c=24n`, `n\ge1`, with its PBW integral form `\mathcal V_R` spanned by

\[
L_{-\lambda_1}\cdots L_{-\lambda_s}\mathbf1,
\qquad\lambda_i\ge2.
\]

This is a mode-closed integral vertex-algebra form: the Virasoro commutator coefficients are integral at `c=24n`; normalized derivatives of the stress field have integral binomial mode coefficients; and normal ordering reconstructs the displayed PBW state fields with integral actions. In characteristic zero its PBW vectors are independent in this central-charge range, using the inherited Virasoro decomposition recorded in [primary-column generation](primary-column-generation.md). This source occurs inside each target's Virasoro subalgebra, although additional nonconformal fields in the full target can supply further relations.

At weight five, the basis is

\[
e_5=L_{-5}\mathbf1,\qquad
e_{32}=L_{-3}L_{-2}\mathbf1.
\]

Its full Hasse derivative submodule is exactly

\[
\sum_{j\ge1}\partial^{[j]}(\mathcal V_R)_{5-j}
=R e_5+2R e_{32}.
\tag{25}
\]

Indeed, the direct Hasse source rows are `D(L_{-4}\mathbf1)=3e_5`, `\partial^{[2]}(L_{-3}\mathbf1)=3e_5`, `\partial^{[3]}\omega=e_5`, and `D(L_{-2}^2\mathbf1)=2e_{32}+e_5`. These generate the displayed submodule. Therefore

\[
\omega_{(-2)}\omega=e_{32}
\]

is a nonzero order-two diagonal class in that quotient over `\mathbb Z` or a dyadic DVR. This is an actual homogeneous-field example of the diagonal layer in (13). The stress vector here is not asserted to be an ordinary primary.

At weight six, use the basis

\[
e_6=L_{-6}\mathbf1,\quad
e_{42}=L_{-4}L_{-2}\mathbf1,\quad
e_{33}=L_{-3}^2\mathbf1,\quad
e_{222}=L_{-2}^3\mathbf1.
\]

All ordinary `(-2)` input weight pairs are `(5,0),(3,2),(2,3)`; the vacuum-left pair is zero and weight one is absent. Their complete source is

\[
\boxed{
C^{\mathrm{ord}}_6(\mathcal V_R)
=4R e_6+2R e_{42}+R e_{33}.
}
\tag{26}
\]

The explicit rows are

\[
\begin{aligned}
D(L_{-5}\mathbf1)&=4e_6,\\
D(L_{-3}L_{-2}\mathbf1)&=2e_{42}+e_{33},\\
(D\omega)_{(-2)}\omega&=2e_{42},\\
\omega_{(-2)}D\omega&=e_{33}.
\end{aligned}
\]

The full higher-negative span is `R e_6+R e_{42}+R e_{33}`: the first two generators are `\omega_{(-5)}\mathbf1` and `\omega_{(-3)}\omega`, and no pure `L_{-2}` word belongs to this span over the characteristic-zero field. Hence

\[
\boxed{
C^{\mathrm{neg}}_6(\mathcal V_R)/C^{\mathrm{ord}}_6(\mathcal V_R)
\simeq R/4R\oplus R/2R.
}
\tag{27}
\]

The dyadic valuation in (7) is attained at `H=6`. This is a statement about the displayed Virasoro source lattice, not the full `C_2` source of an arbitrary holomorphic extension. It is neither a counterexample to Lin–Pei nor evidence that its target coefficient violates divisibility.

It also shows that the stress-tower bound cannot be uniformly lowered in this original source: `\partial^{[4]}\omega=e_6` has exact order four modulo (26) at two, attaining the factor `\gcd(4,4)=4` without any primary-projector issue. The creation convention is `\partial^{[r]}\omega=L_{-r-2}\mathbf1` throughout.

## Preserved normalization and remaining interface

The first primary-column theorem gave complete descendant reduction over the coefficient field, while retaining primary-projector, PBW, and source-lattice costs. This continuation supplies genuinely integral source comparisons on the original labels:

1. creation replaces avoidable factorial losses by the linear factors in (3);
2. the actual higher-negative discrepancy has the finite prime-typical filtration (8)–(10);
3. the full singular OPE tail has the three-term source (15);
4. original primary and arbitrary finite seed translation towers have the height-independent bounds (19), (20);
5. the dyadic diagonal and the original ordinary-source quotient torsion are explicitly retained.

Applying these identities to an already divided coevaluation does not clear that coevaluation. A primary or critical inverse Gram, a nonintegral fused-state normalization, and an unproved finite carrier remain separate inputs. The relations prove actual ordinary `C_2` membership, not ordinary-circle membership and not equality of critical zero-mode traces. In particular, they do not set the remaining ternary two-inverse-Gram insertion or the charged second-placement residual to zero.

The concrete next use is to feed these literal ordinary-source columns into the same original labelled source matrix, retaining both the coupled singular tail and the full torsion layer. A selected unit-source test can then exploit the proved uniform translation bound; it must still establish its own comparison with the original first trace.

## Reproducible check

The batch [source-identity script](../script/check-source-identity.py) verifies the current three-term identity in the negative-loop `sl_2` PBW algebra and rejects reversed derivative signs. It independently generates the low-weight Virasoro Hasse rows using `[D,L_{-r}]=(r-1)L_{-r-1}` and computes their Smith invariants from all minors. The [record](../output/source-identity-check.json) gives the exact source matrices: `(1,2)` at weight five and `(1,2,4)` at weight six. These checks test actual source algebra, not universal target divisibility.
