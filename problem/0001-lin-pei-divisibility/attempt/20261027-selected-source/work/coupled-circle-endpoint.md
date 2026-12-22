# Full circle comparison for the original coupled OPE tail

Research date: 2026-10-27 (UTC). This continues [integral translation source](integral-translation-source.md) and the pinned [annular endpoint repair](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/annular-circle-endpoint-repair.md). The source repository remains read only.

**Result.** The actual three-term `C_2` tail has a finite, integral full-circle comparison to an explicit tuple of the original singular OPE outputs. Its entire translation-height family reduces by a unimodular integer matrix to that fixed weighted tuple. For an original symmetric tensor of weight-two quasiprimary states, the complete endpoint reduces to the original fused weight-two state. Heights two and four have endpoint coefficients two and minus three, giving a primitive source-preserving recovery without dividing by either prime. The actual paired tail is also an integral half of the corresponding stress tail, at the original supplied tensor normalization. In particular, this applies directly to the complete contracted Casimir tensor `C_2 tensor C_2`, without a primary projector.

**Boundary.** The circle statements use the explicit full module including all higher vacuum circles `C_s(c,\mathbf1)`. They do not identify that module with an ordinary integral `C_0`-only presentation or with a higher-level `O_N` quotient. The fused state is retained as a nonzero endpoint; no implication from `C_2` membership to circle membership is asserted. Original dual coefficients and selected first-trace normalization remain unchanged.

## Original field and circle convention

Let `M` be the supplied mode-closed integral model used in the preceding batch, and let `a\in M_p`, `b\in M_q` have positive integral weights. Use

\[
I_kc=\partial^{[k]}c=\frac{D^k}{k!}c,
\qquad
\beta_k(d)=(-1)^k\binom{d+k-1}{k}.
\tag{1}
\]

The full vacuum circle for an original homogeneous state `c` of weight `d` is

\[
C_s(c,\mathbf1)
=\operatorname{Res}_z\frac{(1+z)^d}{z^{s+2}}Y(c,z)\mathbf1
=\sum_{r=0}^{\min(d,s+1)}\binom dr I_{s+1-r}c,
\quad s\ge0.
\tag{2}
\]

The inherited integral triangular inverse is

\[
\boxed{
I_kc-\beta_k(d)c
=\sum_{s=0}^{k-1}\beta_{k-s-1}(d)C_s(c,\mathbf1).
}
\tag{3}
\]

It is a finite identity of original states with integer coefficients. No independence of these states is required when applying it.

Write `\equiv_\circ` when the displayed difference has an explicit finite witness in the full circle module. Each use below specifies the actual fused labels supplying that witness; no new independent state label is introduced.

For any graded module on which zero modes are defined,

\[
o(I_kc)=\beta_k(d)o(c),\qquad o(C_s(c,\mathbf1))=0.
\tag{4}
\]

The second equality is the same integral binomial convolution as (3), and holds on every grade, not only on an ordinary Zhu bottom. This zero-mode statement does not replace the literal state witness (3).

## Complete endpoint of the three-term tail

Retain the entire tail and its preceding-batch ordinary `C_2` source:

\[
\begin{aligned}
T_j(a,b)
&=\sum_{i\ge0}(-1)^i(i+1)I_{j+i}(a_{(i)}b)\\
&=a_{(-2)}I_{j-2}b
-D(b_{(-j+1)}a)
+(I_{j-2}b)_{(-2)}a,
\qquad j\ge2.
\end{aligned}
\tag{5}
\]

Put

\[
N=p+q-2,\qquad w_i=a_{(i)}b,\qquad d_i=p+q-i-1.
\tag{6}
\]

Only `0\le i\le N` can contribute: the possible last singular output `w_{N+1}` is vacuum and its positive derivatives vanish. Every `w_i` in the retained range is the actual bilinear output of the original pair, of positive weight `d_i`.

**Theorem 1.** The full circle endpoint is

\[
\boxed{
T_j(a,b)\equiv_\circ R_j(a,b),\qquad
R_j=(-1)^j\sum_{i=0}^{N}(i+1)
\binom{N+j}{j+i}\,w_i.
}
\tag{7}
\]

Its literal difference is

\[
\boxed{
W_j:=T_j-R_j
=\sum_{i=0}^{N}(-1)^i(i+1)
\sum_{s=0}^{j+i-1}\beta_{j+i-s-1}(d_i)
C_s(w_i,\mathbf1).
}
\tag{8}
\]

**Proof.** Apply (3) separately to the complete original term `I_{j+i}w_i`. Its endpoint coefficient is

\[
(-1)^i(i+1)\beta_{j+i}(d_i)
=(-1)^j(i+1)\binom{p+q+j-2}{j+i},
\]

which proves (7)–(8). `\square`

All coefficients are integers. Every circle input `w_i` is a fixed original covariant of `(a,b)`, and its second input is the original vacuum. This is a fused-state vacuum-circle witness preserving the original external labels; it is not claimed to use only the literal pair `C_s(a,b)`.

No circle state in (8) has physical weight above `p+q+j-1`, the original output weight of (5). The finite remainder has lower, generally mixed, physical weights, as is appropriate for the full circle presentation. A scalar clearing the original paired source clears (8) without an additional denominator. If the paired source carries inverse-Gram coefficients, those coefficients are still present.

## Finite endpoint compiler

The whole family of endpoints has a finite integral presentation. Put

\[
B_j=(-1)^jR_j,\qquad
Z_k=(N-k+1)w_{N-k},\quad 0\le k\le N.
\]

Then

\[
\boxed{B_j=\sum_{k=0}^{N}\binom{N+j}{k}Z_k.}
\tag{9}
\]

The evaluation matrix at consecutive heights `j=2,\ldots,N+2` is unimodular. Indeed, the forward differences satisfy

\[
\Delta^rB_2
=\sum_{k=r}^{N}\binom{N+2}{k-r}Z_k.
\tag{10}
\]

This triangular system has diagonal one, and has the explicit integer inverse

\[
\boxed{
Z_r=\sum_{s=r}^{N}\binom{-N-2}{s-r}\Delta^sB_2.
}
\tag{11}
\]

It follows that all endpoints are generated integrally by those `N+1` heights, and conversely they recover precisely the original weighted singular tuple

\[
(w_0,\ 2w_1,\ldots,(N+1)w_N).
\]

The factors `i+1` are part of the original tail and are not removed. This conclusion is valid even if the actual `w_i` are linearly dependent. It is an integer identity between original-source maps, not a saturation test in a chosen ambient space.

## Current pair

For `a,b\in M_1`, put `u=a_{(0)}b`. The endpoint is particularly simple:

\[
\boxed{T_j(a,b)=I_ju\equiv_\circ(-1)^j u.}
\tag{12}
\]

The unscaled nonvacuum endpoint `u` remains. It is not zero merely because the three-term source (5) is in ordinary `C_2`.

There is also an exact comparison with the original Zhu product. For a homogeneous state of weight `d`, use

\[
a*b=\sum_{r=0}^{d}\binom dr a_{(r-1)}b.
\tag{13}
\]

For two currents, skew symmetry gives `b_{(0)}a=-u` and
`a_{(-1)}b-b_{(-1)}a=Du`. Therefore

\[
H:=a*b-b*a=Du+2u,
\qquad H-u=C_0(u,\mathbf1).
\tag{14}
\]

Combining this with (3) gives the complete finite witness

\[
\boxed{
T_j-(-1)^jH
=2(-1)^{j-1}C_0(u,\mathbf1)
+\sum_{s=1}^{j-1}(-1)^{j-s-1}C_s(u,\mathbf1).
}
\tag{15}
\]

On every finite original grade, `o(u)=[a_{(0)},b_{(0)}]`. Thus the uninserted trace of this particular tail is zero by ordinary cyclicity, while an inserted trace retains

\[
\operatorname{Tr}\bigl(K\,o(T_j)\bigr)
=(-1)^j\operatorname{Tr}([K,a_{(0)}]b_{(0)}).
\tag{16}
\]

No commutation of the specified insertion `K` is presumed. Equation (15), rather than trace vanishing alone, provides the actual circle comparison.

## Complete weight-two pair

For original weight-two states, set

\[
u=a_{(0)}b\in M_3,\qquad
v=a_{(1)}b\in M_2,\qquad
w=a_{(2)}b\in M_1.
\tag{17}
\]

The possible `a_{(3)}b` is a vacuum scalar and its positive derivatives vanish. The full endpoint is

\[
\boxed{
R_j=(-1)^j\left[
\binom{j+2}{2}u+2(j+2)v+3w\right].
}
\tag{18}
\]

At heights two, three and four, the endpoint compiler on `z=(u,2v,3w)^T` is

\[
\begin{pmatrix}B_2\\B_3\\B_4\end{pmatrix}
=\begin{pmatrix}6&4&1\\10&5&1\\15&6&1\end{pmatrix}z,
\qquad \det=-1.
\tag{19}
\]

Its integer inverse is

\[
\boxed{
z=\begin{pmatrix}1&-2&1\\-5&9&-4\\15&-24&10\end{pmatrix}
\begin{pmatrix}B_2\\B_3\\B_4\end{pmatrix}.
}
\tag{20}
\]

Again the recovered tuple is weighted; (20) does not divide its second or third component by two or three.

### Actual commutator comparison

Let `H=a*b-b*a`, with both stars as in (13). There is an integral full-circle witness retaining the current return:

\[
\boxed{
H-(u+v)
=C_0(u,\mathbf1)-C_1(v,\mathbf1)
+C_1(w,\mathbf1)+C_2(w,\mathbf1).
}
\tag{21}
\]

**Proof.** Skew symmetry, with the vacuum derivatives retained until they vanish, gives

\[
\begin{aligned}
b_{(2)}a&=-w,\\
b_{(1)}a&=v-Dw,\\
b_{(0)}a&=-u+Dv-I_2w,\\
a_{(-1)}b-b_{(-1)}a&=Du-I_2v+I_3w.
\end{aligned}
\]

Substitute in `H=a_{(-1)}b-b_{(-1)}a+2(a_{(0)}b-b_{(0)}a)+(a_{(1)}b-b_{(1)}a)`. The result is

\[
H=Du+4u-I_2v-2Dv+I_3w+2I_2w+Dw.
\]

Subtract `u+v` and use the weights three, two and one in (2), proving (21). No division by two is used. `\square`

Put

\[
A_j=\binom{j+2}{2},\qquad
d_j=\frac{(j+2)(3-j)}2\in\mathbb Z.
\tag{22}
\]

Then the complete endpoint decomposes as

\[
\boxed{R_j=(-1)^j[A_j(u+v)+d_jv+3w].}
\tag{23}
\]

The ordinary mode commutator gives, on every grade,

\[
o(u+v)=[a_{(1)},b_{(1)}].
\]

Consequently every original inserted trace retains the exact formula

\[
\boxed{
\operatorname{Tr}(K\,o(T_j))
=(-1)^j\left[
A_j\operatorname{Tr}([K,a_{(1)}]b_{(1)})
+d_j\operatorname{Tr}(K\,o(v))
+3\operatorname{Tr}(K\,o(w))\right].
}
\tag{24}
\]

This does not discard the mark commutator or the current zero mode. For the uninserted trace on an original target grade, cyclicity kills the first term; the original nondegenerate invariant form makes a current zero mode skew-transpose and kills the last term. On an arbitrary charged module or with an insertion, the last term remains unless its vanishing is separately established.

## Original symmetric quasiprimary tensor

Let `C` be an original symmetric tensor of ordinary weight-two quasiprimary states: each input satisfies `L_1 a=0`, while its `L_2` return may be a vacuum scalar. Its original coefficients, including any inverse Gram, are kept. Denote contraction by subscripts `C`, for example

\[
v_C=\sum_C a_{(1)}b,\qquad T_j(C)=\sum_C T_j(a,b).
\tag{25}
\]

The alternating maps have exact cancellations `H_C=0` and `w_C=0`. These are cancellations of the supplied symmetric tensor before any quotient, not an inference from a residual rank or a replacement coevaluation. Equation (21) therefore supplies the literal witness

\[
\boxed{u_C+v_C=-C_0(u_C,\mathbf1)+C_1(v_C,\mathbf1).}
\tag{26}
\]

In particular, this step does not cancel a factor two in an integral quotient.

Combining (8), (23), and (26) yields

\[
\boxed{
T_j(C)-(-1)^j d_jv_C
=W_j(C)-(-1)^jA_j
\bigl(C_0(u_C,\mathbf1)-C_1(v_C,\mathbf1)\bigr).
}
\tag{27}
\]

This is a finite circle witness with every original tensor coefficient unchanged. At the two useful heights,

\[
\boxed{T_2(C)\equiv_\circ2v_C,\qquad
T_4(C)\equiv_\circ-3v_C.}
\tag{28}
\]

Adding the two witnesses gives the primitive endpoint recovery

\[
\boxed{v_C\equiv_\circ-T_2(C)-T_4(C).}
\tag{29}
\]

There is no division by two or three. Each `T_j(C)` is the original actual three-term ordinary `C_2` source from (5), with its original coefficients. Formula (29) compares those sources with the fused state; it does **not** say that either side is zero in the circle quotient.

### Relative factor of two in the actual state source

There is an additional exact state identity behind this primitive endpoint. Quasiprimary input fields suffice. The Virasoro commutator gives `[L_1,a_1]=a_2` and `[L_2,a_1]=2a_3+(L_2a)_1`; the last term is zero since `L_2a` is a vacuum scalar. Also `a_1 L_2b=0`. Therefore

\[
L_1v_C=w_C=0,\qquad
L_2v_C=2\sum_C a_{(3)}b\in K\mathbf1.
\]

Skew symmetry gives `2u_C=Dv_C`. Therefore

\[
2T_j(C)=(j-3)I_{j+1}v_C.
\tag{30}
\]

The stress specialization of the full tail, with its vacuum return retained, is

\[
T_j(\omega,v_C)=(j-3)I_{j+1}v_C.
\]

Thus

\[
\boxed{T_j(\omega,v_C)=2T_j(C).}
\tag{31}
\]

If the original `C` is integral, the nonconformal paired construction supplies an actual integral half of this stress-tail source. This statement neither divides `C` by two nor declares `v_C/2` integral. For an original fractional coevaluation it is a relative improvement with the same original clearing cost, not an absolute conductor bound.

### Application to the complete contracted weight-two state

The complete state `mathscr C=C_2` from the [Casimir calculation](casimir-vacuum-arithmetic.md) is quasiprimary: its conformal component and every two-slot current component are killed by `L_1`. Thus the original symmetric tensor `C=mathscr C tensor mathscr C` is permitted. Its fused endpoint is exactly `v_C=mathscr C_1 mathscr C`, with the original scalar `c^2` retained. Equations (29) and (31) give

\[
\mathscr C_1\mathscr C\equiv_\circ
-T_2(\mathscr C,\mathscr C)-T_4(\mathscr C,\mathscr C),
\qquad
T_j(\omega,\mathscr C_1\mathscr C)
=2T_j(\mathscr C,\mathscr C).
\tag{31a}
\]

Applying the actual physical-vacuum zero mode to these finite circle witnesses identifies its fused scalar `A` with `-ell_0(T_2)-ell_0(T_4)`, and individually `ell_0(T_2)=2A`, `ell_0(T_4)=-3A`. These are exact original-source comparisons, not assertions that `A` vanishes or is integral. The companion [complete current-fusion calculation](current-fusion-return.md) retains every term contributing to this same `A`.

## Stress-primary comparison

For an actual primary `b` of weight `q`, the stress tail is

\[
T_j(\omega,b)=(j+1-2q)I_{j+1}b.
\]

Its full circle endpoint is

\[
\boxed{
T_j(\omega,b)\equiv_\circ E_j(q)b,
\qquad
E_j(q)=(-1)^{j+1}(j+1-2q)
\binom{q+j}{j+1}.
}
\tag{32}
\]

The same formula applies when all positive Virasoro returns of `b` are vacuum scalars, as for `v_C` above.

The exact integer coefficient ideal of this endpoint family is `q\mathbb Z`. First,

\[
E_j(q)=(-1)^j q\left[
2\binom{q+j}{j+1}-\binom{q+j}{j}\right],
\]

so every coefficient is divisible by `q`. Conversely, the highest finite difference in (10), now `N=q`, recovers the original singular output `Db`. Reducing that output by `Db+qb=C_0(b,\mathbf1)` proves the finite coefficient identity

\[
\boxed{
\sum_{r=0}^{q}\binom qr\,T_{r+2}(\omega,b)
\equiv_\circ(-1)^{q+1}q\,b.
}
\tag{33}
\]

Thus heights `2,\ldots,q+2` already attain the ideal `q\mathbb Z`.

At weight two, the stress-family endpoints at heights two, three and four are `4b,0,-6b`, retaining a common factor two. The actual symmetric quasiprimary-pair family has endpoints `2v_C,0,-3v_C`, whose coefficient ideal is the unit ideal. Equations (27)–(31) exhibit the source relation responsible for that difference, with no extra inverse pairing or arithmetic normalization.

## Remaining interface

The batch has replaced a possible inference from ordinary `C_2` to a circle relation by explicit finite state witnesses and explicit nonvacuum endpoints. All external labels, singular OPE components, current returns, insertion commutators, and original contraction coefficients are retained.

The general endpoint is the fixed weighted singular tuple; the symmetric weight-two endpoint is the original fused state `v_C`. Universal first-trace integrality still requires control of that actual fused insertion at its original coefficient cost. The primitive combination (29) alone supplies no vanishing or new integrality for its trace, because the ordinary `C_2` sources on the right can have nonzero zero modes.

No infinite circle limit, endpoint evaluation of a separated tail, scalar trace substitute for a state witness, or enlargement to a saturated source was used. The result is specific to the full vacuum-circle presentation displayed in (2); a comparison to a different native or higher-level presentation must carry these same original sources through an additional proved map.

## Reproducible verification

The [batch verifier](../script/check-contact-circle-casimir.py) checks 96 literal tail-minus-endpoint identities in free Hasse labels, with `1<=p,q<=4` and `2<=j<=7`. It also checks 45 rows of the integer endpoint inverse, the weight-two star-commutator witness, and the stress endpoint ideal for seed weights one through twelve. The [record](../output/contact-circle-casimir-check.json) retains the symmetric weight-two endpoint coefficients `2,0,-3`. These checks concern the stated source identities and do not replace the quasiprimary or VOA derivations above.
