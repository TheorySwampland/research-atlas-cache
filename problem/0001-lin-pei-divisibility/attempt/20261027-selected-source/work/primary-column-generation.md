# Primary-pair generation of the complete Virasoro-reduced source

Research date: 2026-10-27. Continuation of `research/lin-pei-divisibility-2`, pinned at source commit `adaae4f7dae63e75d0921576afbdae399a83a47b`. This is a new algebraic reduction following the interrupted forty-sixth batch. The source repository was read only.

**Result.** After quotienting the explicit Virasoro relation-word space, the entire ordinary complex `C_2` source is generated, as a module over the stress variable, by the coupled primary-primary higher-negative-mode columns. Descendant input pairs add no further generators. The reduction has an explicit finite normal-order recursion with integer coefficients. At each fixed output weight it gives a finite, complete column presentation without any reflection-positivity assumption.

**Boundary.** This proves equality over the characteristic-zero coefficient field. It does not prove integral saturation of the actual labelled source lattice, does not replace the original inverse-Gram coefficients, and does not give a finite matrix controlling all physical weights. The stress variable below is `x`; it changes physical weight by two. It is distinct from an external sewing parameter `t` in a polynomial or power-series source carrier.

## Source

The retained PBW quotient and projector are those of [Virasoro source reduction](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/positive-virasoro-source-reduction.md). The explicit coupled primary columns are those of [Primary OPE source](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/positive-primary-ope-source.md). Their first positive-level and current-pair coefficients are given in [Primary pair return](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/source-primary-pair-return.md).

The new point here is exhaustiveness: those columns, with their stress multiples, generate the projection of every descendant `C_2` pair, not merely a subspace of it. No old source theorem is re-audited.

## Relative Virasoro quotient

Let `V` be a target VOA of central charge `c=24n`. Work first over `K=\mathbb C`; the same statements hold over any characteristic-zero coefficient field on which the displayed data are defined. Set

\[
D=L_{-1},\qquad
\mathcal P_r=\bigcap_{j>0}\ker(L_j:V_r\to V_{r-j}),
\qquad \mathcal P_0=K\mathbf1.
\]

Use the accepted decomposition into the vacuum Virasoro module and positive-weight irreducible Verma modules. It uses the original invariant bilinear form; no positive conjugation on the full VOA is required.

Define the explicit relation-word space

\[
\mathcal N=DV+\sum_{k\ge3}L_{-k}V.
\tag{1}
\]

Every summand is in `C_2(V)`:

\[
Dz=z_{(-2)}\mathbf1,
\qquad
L_{-k}z
=\frac1{(k-2)!}(D^{k-3}\omega)_{(-2)}z
\quad(k\ge3).
\tag{2}
\]

The factorial in (2) is retained. All spaces in this section are over `K`.

The PBW description of `\mathcal N` is exactly the span of the words other than a pure `L_{-2}` word in each primary module. Indeed, a PBW word containing a part at least three begins with such a mode. A word containing only parts one and two, with at least one part one, can be reduced using

\[
L_{-2}D=DL_{-2}-L_{-3}.
\]

Conversely, reordering a `D`-image or a word with a part at least three never produces a pure `L_{-2}` word. The scalar PBW Gram is nonsingular in the stated central-charge/highest-weight range, so these are actual independent PBW coordinates.

The space `\mathcal N` is stable under `L_{-2}`. Besides the preceding commutator, one uses

\[
[L_{-2},L_{-k}]=(k-2)L_{-(k+2)}\qquad(k\ge3).
\]

Thus `x=L_{-2}` defines an action on

\[
\mathcal Q=V/\mathcal N,
\qquad \deg x=2.
\]

There is an exact graded `K[x]`-module identification

\[
\boxed{\mathcal Q\simeq\bigoplus_{r\ge0}K[x]\otimes_K\mathcal P_r.}
\tag{3}
\]

Here `x^j\otimes a` is the class of `L_{-2}^j a`. The orthogonal retained vector `\mathcal T_{r,j}a` has the same class. Formula (3) is a module identification; it does not assert that multiplication of primary labels is free.

Write `\langle v\rangle` for the class of `v` in `\mathcal Q`, to distinguish it from the final `C_2` class.

## Finite descendant recursion

The following identity is the principal new calculation.

**Proposition 1.** For homogeneous `b` of weight `q`, every state `u`, and integers `k,m\ge2`,

\[
\boxed{
\begin{aligned}
\langle(L_{-k}u)_{(-m)}b\rangle
={}&\delta_{k,2}\,x\langle u_{(-m)}b\rangle\\
&+(-1)^k\bigg(
\big((k-1)(q-1)-m\big)
\langle u_{(-m-k)}b\rangle\\
&\hspace{4em}+
\sum_{i\ge2}\binom{k+i-2}{i}
\langle u_{(-m-k-i+1)}L_{i-1}b\rangle
\bigg).
\end{aligned}}
\tag{4}
\]

The sum is finite on each input. Every remaining state mode is still a higher negative mode of index at most `-2`.

**Proof.** The iterate identity for `\omega_{(1-k)}u=L_{-k}u` is

\[
\begin{aligned}
(L_{-k}u)_{(-m)}b
={}&\sum_{i\ge0}\binom{k+i-2}{i}
L_{-k-i}\bigl(u_{(-m+i)}b\bigr)\\
&+(-1)^k\sum_{i\ge0}\binom{k+i-2}{i}
u_{(-m-k-i+1)}L_{i-1}b.
\end{aligned}
\tag{5}
\]

This uses `(-1)^i\binom{1-k}{i}=\binom{k+i-2}{i}`. In the first line all terms vanish in `\mathcal Q`, except `k=2,i=0`, which gives the first term of (4).

In the second line the `i=0` term is reduced by translation:

\[
\langle u_{(s)}Db\rangle
=s\langle u_{(s-1)}b\rangle.
\tag{6}
\]

Indeed, `D(u_{(s)}b)=-s u_{(s-1)}b+u_{(s)}Db`. Put `s=1-k-m`. The `i=1` term has coefficient `(k-1)q` and the same output `u_{(-m-k)}b`. Their sum is exactly `((k-1)(q-1)-m)u_{(-m-k)}b`. The other terms are as written. `\square`

The two required companion rules are

\[
\boxed{(Du)_{(-m)}b=m\,u_{(-m-1)}b,}
\tag{7}
\]

and, by skew symmetry modulo the derivative space,

\[
\boxed{\langle a_{(-m)}b\rangle
=(-1)^{m+1}\langle b_{(-m)}a\rangle.}
\tag{8}
\]

For example, if `b` is primary, all positive-mode terms in (4) vanish and the `k=2` case is

\[
\boxed{
\langle(L_{-2}u)_{(-m)}b\rangle
=x\langle u_{(-m)}b\rangle
+(q-m-1)\langle u_{(-m-2)}b\rangle.
}
\tag{9}
\]

This checks the coefficient and sign directly against the normal-ordered `\omega_{(-1)}u` formula. For `m=2` its second coefficient is `q-3`, not `q-1`.

## Complete primary-pair presentation

For `a\in\mathcal P_p`, `b\in\mathcal P_q`, and `m\ge2`, define the full coupled column

\[
\mathfrak r_{p,q,m}(a,b)=\langle a_{(-m)}b\rangle\in\mathcal Q_{p+q+m-1}.
\tag{10}
\]

Let `\mathcal J` be their `K[x]`-span. Terms with a vacuum input vanish in `\mathcal Q`, so only `p,q>0` are required.

**Theorem 2.** The exact kernel of `\mathcal Q\to V/C_2(V)` is `\mathcal J`. Equivalently,

\[
\boxed{
V/C_2(V)\simeq
\frac{\displaystyle\bigoplus_{r\ge0}K[x]\otimes_K\mathcal P_r}
{\displaystyle\sum_{p,q>0,\ m\ge2}
K[x]\,\mathfrak r_{p,q,m}(\mathcal P_p,\mathcal P_q)}.
}
\tag{11}
\]

**Proof of completeness.** Decompose the two inputs of any `C_2` pair into Virasoro PBW words on actual primaries. Induct on the sum of their relative descendant levels. If the left input is primary and the right input is not, use (8) to swap them. A left factor `D` is removed by (7). A left factor `L_{-k}` with `k\ge2` is removed by (4).

In every term of (4), the left descendant level decreases by `k`. For `i\ge2`, the positive mode `L_{i-1}` on the right decreases its descendant level further by `i-1`, after ordinary Virasoro PBW reduction in the same primary module. The first term occurs only for `k=2` and supplies one factor of `x`. The other modes remain negative of index at most `-2`. Thus the induction terminates at primary-primary columns, with stress multiples. The case of a vacuum primary also terminates: `\mathbf1_{(-m)}b=0`, and `a_{(-m)}\mathbf1` is a derivative when `m\ge2`.

This proves that the projection of every ordinary `(-2)` pair is in `\mathcal J`.

For the reverse containment, every generator in (10) is in `C_2(V)` by

\[
a_{(-m)}b=\frac1{(m-1)!}(D^{m-2}a)_{(-2)}b.
\tag{12}
\]

Its stress multiples are also in `C_2(V)`. This last fact has a literal source formula on primary `a` of weight `p`:

\[
\begin{aligned}
L_{-2}^{\ell}(a_{(-m)}b)
={}&\sum_{j=0}^{\ell}\binom\ell j
\left(\prod_{s=0}^{j-1}(m-p+1+2s)\right)\\
&\hspace{3em}\cdot a_{(-m-2j)}L_{-2}^{\ell-j}b.
\end{aligned}
\tag{13}
\]

It follows by iterating `[L_{-2},a_{(-m)}]=(m-p+1)a_{(-m-2)}`. Every summand has the witness (12), with its corresponding mode index. Finally `\mathcal N\subseteq C_2(V)` by (2), so the kernel is exactly the projected `C_2` space. `\square`

The theorem also applies inside a conformal vertex subalgebra `U\subseteq V` generated by specified actual input states. The universal Virasoro projectors preserve `U`, since they are finite expressions in its conformal modes. Hence each primary label produced in the proof is a covariant of the original input, and all witnesses remain in `U`. It is unnecessary to adjoin unrelated ambient primaries as free source labels. An equality for the complete `C_2(U)` source is not an assertion that an arbitrarily restricted finite subset of source columns already spans it.

## Explicit column and finite horizon

The inherited Ward formula evaluates (10) in the coordinates (3). Put `N=p+q+m-1` and

\[
C_{pqr}(a,b)=\mathsf P_r a_{(p+q-r-1)}b.
\]

Then

\[
\boxed{
\mathfrak r_{p,q,m}(a,b)
=\sum_{r+2j=N}
\frac{\gamma_{pqrj}}{\sigma_{r,j}}\,
x^j C_{pqr}(a,b).
}
\tag{14}
\]

All channels are coupled in the same column. The vacuum term uses the original pairing and sign. Neither target-block orthogonality nor a nonzero coefficient permits deleting the other channels.

For clarity, the scalar is explicit. If `W_\lambda=L_{-\lambda_1}\cdots L_{-\lambda_s}`, `s_i=\lambda_1+\cdots+\lambda_i`, and the retained vector is

\[
\mathcal T_{r,j}=W_{(2^j)}-\sum_\lambda b_{r,j,\lambda}W_\lambda,
\]

write

\[
v_\lambda(p,q;N)=\prod_i
\bigl(N-q-s_{i-1}+\lambda_i(p-1)\bigr).
\]

Then `\gamma_{pqrj}=v_{(2^j)}-\sum_\lambda b_{r,j,\lambda}v_\lambda`. The factors `b`, the primary projections `\mathsf P_r`, and the Schur factors `\sigma` are the original ones. Formula (14) adds no new form or normalized dual.

At a fixed physical weight `H`, equation (11) becomes the finite exact presentation

\[
\boxed{
\ker(\mathcal Q_H\to(V/C_2(V))_H)
=\operatorname{span}_K
\{x^\ell\mathfrak r_{p,q,m}(a,b):
p+q+m-1+2\ell=H\}.
}
\tag{15}
\]

Here `p,q\ge1`, `m\ge2`, `\ell\ge0`; hence `p+q\le H-1`, `m\le H-1`, and `\ell\le\lfloor(H-3)/2\rfloor`. Each primary space in this finite list is finite dimensional. Choosing actual bases gives one finite coupled column matrix `A_H`.

For a selected actual output `F:Z\to V_H`,

\[
F(Z)\subseteq C_2(V)
\quad\Longleftrightarrow\quad
\langle F(Z)\rangle\subseteq\operatorname{im}_K A_H.
\tag{16}
\]

This is an exact algebraic range test and requires no original OPE reflection positivity. Positivity may serve a different strategy for proving a range inclusion without explicitly solving it; it is not a premise of (16).

The entire module `\mathcal Q` has infinitely many primary generators in general. Equation (15) does not turn separate finite horizons into a single finite all-height carrier. Even `C_2`-cofiniteness, which ensures eventual vanishing of the quotient over `K`, supplies no uniform relevant-prime saturation estimate here.

## Integral source boundary

On a supplied DVR model, the reduction must be applied to actual labelled matrices, with the original primary-projector and PBW witnesses present. The displayed quotient coefficients in (4), (7), (8), (13) are integers at integer central charge and integral weights. This does not make the coordinate changes, the primary labels obtained by projection, or the conversion factors (2), (12) integral. In particular, the exact remainder discarded in (8) is

\[
a_{(-m)}b-(-1)^{m+1}b_{(-m)}a
=\sum_{j\ge1}\frac{(-1)^{m+j-1}}{j!}
D^j\bigl(b_{(-m+j)}a\bigr).
\tag{17}
\]

Written in ordinary derivatives, its witness retains `1/j!`. Batch 2 sharpens this boundary: in a mode-closed integral model, creation already supplies the integral state `D^[j]v=v_(-j-1)1`. However, that state need not lie in the ordinary derivative submodule; only `jD^[j]v=D(D^[j-1]v)` is automatic. Thus the integer sign in the quotient relation is still not an integral-source comparison by itself.

In particular, ordinary integral `C_2` means the span of literal `(-2)` pairs. It must not be replaced by the full higher-negative-mode span. The factorial witnesses in the first-batch presentation are valid but unnecessarily costly: the [integral translation continuation](integral-translation-source.md) proves `(m-1)a_(-m)b=(D^[m-2]a)_(-2)b`, so `lcm(1,...,H-1)` suffices for the full-negative/ordinary-source comparison at weight `H`. It also gives height-independent bounds for translation towers on a fixed finite set of original labels and preserves the dyadic diagonal torsion. The original primary-projection and PBW-coordinate conductors remain separate, and repeated descendant reductions retain their actual coefficient products. This refinement does not give a uniform integral all-height primary decomposition.

A useful finite source for the model-route criterion is therefore the augmented **actual** matrix consisting of:

1. the retained original source columns;
2. the literal Virasoro relation-word witnesses;
3. the primary-pair columns (14), lifted with their actual source witnesses and any explicitly supplied clearing factors.

The selected output is the original `h`, not a replacement primary form or an orthogonal projection with its torsion discarded. Passing only to rational retained coordinates can lose the torsion of the relation-word quotient. If such a finite augmented source and output depend polynomially on an external parameter `t`, a source-specific annihilator/localization test may be applied to that same matrix over `R[t]`. Theorem 2 supplies exhaustive descendant reduction at each physical horizon; existence of the polynomial finite carrier and its unit-local source relation are additional statements.

## Integration of the interrupted note

The two ternary notes have compatible bounded meanings. [Corrected return square](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/layer-corrected-return-square.md) cancels the finite first-root correction from the complete outgoing comparison, leaving the original collision return. [Paired depth bound](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/layer-paired-depth-bound.md) bounds all retained depth blocks, but the exact-depth `s=u=v=e` term still has possible valuation `-e`; its opposite off-depth partner adds with coefficient two, a unit at three. Neither removes the original critical insertion cost.

[Annular endpoint repair](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/annular-circle-endpoint-repair.md) gives a finite same-label repair for a fixed vacuum translation tower. It is not a proof for arbitrary nonvacuum pairs.

The new theorem addresses the other interrupted interface: the nonconformal primary pair is now a complete generating mechanism for the Virasoro-reduced complex `C_2` source. What remains for the universal divisibility problem is the selected arithmetic relation at its original normalization. No proof or counterexample to Lin–Pei is claimed.
