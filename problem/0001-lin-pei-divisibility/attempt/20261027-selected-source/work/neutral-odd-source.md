# The first odd neutral Casimir and exact mixed-return compression

Research date: 2026-10-27 (UTC), following continuation commit `499f1ec`. The original Lin–Pei source remains pinned at `adaae4f7dae63e75d0921576afbdae399a83a47b` and read-only. This note uses [the actual neutral transpose and reflection](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/permutation-neutral-state-transpose.md), [contracted-neutral-return.md](contracted-neutral-return.md), [casimir-vacuum-arithmetic.md](casimir-vacuum-arithmetic.md), and [current-fusion-return.md](current-fusion-return.md).

**Result.** The original opposite-charge contraction does **not** automatically satisfy `C_3=(1/2)T C_2`. Its exact remainder `Q_3=2C_3-T C_2` is a reflection-odd Virasoro primary. A nonzero derivative-current component can be computed explicitly from the actual twisted top trace, even for an abelian current algebra. Nevertheless, all mixed `C_2/C_3` two-step vacuum returns add only one new actual scalar observation to the previous `C_2` data. Including `C_3` self-returns requires six actual observations in total, with an integral compiler at both two and three. The universal divisibility proposition remains open.

## 1. The original orientation is part of the source

Let `T=L_{-1}` denote translation, to distinguish it from the dimension `D=dim V_n`. Retain

\[
h=nm,\qquad m>\max(2n,3)\text{ prime},\qquad
\epsilon=(-1)^h,\qquad c=\pi^\delta,
\]

and the actual opposite top bases `u_i in P_h^+`, `v^i in P_h^-`, paired by `B(u_i,v^j)=delta_ij`. Each top state is primary of weight `h`. The original neutral coefficients are

\[
C_d=\sum_i(cv^i)_{2h-d-1}u_i,\qquad d\ge0.
\tag{1}
\]

No replacement self-pairing on one charged top is made. The pinned transpose gives

\[
B_U(C_d,x)=\epsilon c\operatorname{Tr}_{V_n}
\rho_m(e^{L_1}x),\qquad x\in U_d.
\tag{2}
\]

Every positive-coordinate term in this formula is retained. Write `r_0` for the actual physical reflection. It exchanges the two charged factors and preserves their original coevaluation. Actual skew symmetry therefore gives the formal state identity

\[
\boxed{r_0 C(t)=e^{tT}C(-t),\qquad
C(t)=\sum_{d\ge0}t^d C_d.}
\tag{3}
\]

In coefficients,

\[
r_0 C_d=\sum_{j=0}^d(-1)^{d-j}T^{[j]}C_{d-j}.
\tag{4}
\]

This is the pinned reverse-orientation identity applied to the same original contraction. It does not assert `r_0 C_d=C_d`.

The accepted complete contraction has `C_1=0` and `C_0=epsilon c D 1`. Hence

\[
r_0 C_2=C_2,\qquad C_3+r_0C_3=T C_2.
\tag{5}
\]

In particular the correct integral remainder is

\[
\boxed{Q_3:=2C_3-T C_2=(1-r_0)C_3,\qquad r_0Q_3=-Q_3.}
\tag{6}
\]

All terms retain exactly one original factor `c`.

## 2. Virasoro covariance and the first odd primary

For every `k>=1`, primary input covariance gives

\[
\boxed{L_k C_d=((k-1)h+d-k)C_{d-k},}
\tag{7}
\]

with negative-index coefficients zero. Indeed, commute `L_k` through the actual first top mode in (1); it kills the second primary top. In particular,

\[
L_1C_3=2C_2,\qquad L_2C_3=0,\qquad L_3C_3=2hC_0,
\qquad L_2C_2=hC_0.
\]

Combining these with `[L_k,T]=(k+1)L_{k-1}` proves

\[
\boxed{L_kQ_3=0\quad(k\ge1).}
\tag{8}
\]

Thus `Q_3` is an actual weight-three primary, not merely a quasiprimary projection. It was constructed using integral state operations and the original coevaluation.

The next reflection-odd coefficient is already a descendant:

\[
\boxed{2(1-r_0)C_4=TQ_3.}
\tag{9}
\]

The factor two is displayed; it is not canceled in an integral source quotient. More generally (4) and (7) give the full reflection and Virasoro hierarchy without assuming that higher odd primaries vanish.

## 3. Which weight-three tensor slots can contribute?

The weight-three tensor decomposition consists of one occupied slot, slots of weights `2+1`, and three slots of weight one. Reflection fixes every one-slot orbit. Consequently the one-slot contribution to (6) is zero, and the one-slot contribution to `C_3` is exactly half the translation of its already known `C_2` component.

There is a stronger vanishing for a quasiprimary seed state `a in V_2` paired with a current `x in V_1`: every balanced two-field seed trace is zero. For the zero-mode pair, `o(a)` is self-adjoint and `x_0` is skew-adjoint for the seed invariant pairing, so its trace vanishes. For a nonzero mode separation, rectangular trace cyclicity reduces successively to commutators

\[
[x_\ell,a_{1-\ell}]
=\sum_{j\ge0}\binom\ell j(x_j a)_{1-j}.
\tag{10}
\]

The `j=0` zero mode is `[x_0,o(a)]`, whose trace is zero on every grade. The `j=1` output is a current and again has zero trace. The `j=2` vacuum output is zero because its pairing is, up to the current adjoint sign, `B(a,Tx)=B(L_1a,x)=0`. Higher outputs vanish by weight. The recurrence terminates below seed weight zero. This proves the assertion on every seed grade, rather than relying on a critical-grade trace approximation.

The complete coordinate transform of a quasiprimary weight-two input can additionally contain a vacuum term; paired with the current, its trace is still zero. Thus the entire `2+1` contribution comes from derivative-current pairs. This decomposition is used over the fraction field to compute the actual state, not as an integral primary projector.

The remaining three-current component is retained as `C_3^{111}`. It is primary, because its three occupied slots are currents, and reflection-odd by (5): translation of a weight-two state has no three-slot component. In an abelian current algebra this component is zero. Indeed, the commuting zero-mode triple has trace zero by skew-adjoint transposition, and all nonzero-mode commutators reduce to a central contraction times a single current trace. No such vanishing is asserted for a nonabelian current algebra. The companion [three-current reconstruction](current-three-point-reconstruction.md) supplies that entire remaining component and its physical-vacuum scalar from finite actual seed current traces.

## 4. The explicit derivative-current odd component

Use the same actual `B_V`-dual current bases as in the preceding notes, with `kappa=-B_V`. For a nonzero distance `r`, set

\[
A_r=\sum_{p,a}(Te_a)^{(p)}e^{a\,(p+r)},\qquad
H_r=A_r-A_{-r},\qquad TK_r=A_r+A_{-r}.
\tag{11}
\]

Then `r_0H_r=-H_r`; also `L_1A_r=2K_r`, so `L_1H_r=0`. All higher positive Virasoro modes kill `H_r`, making it primary. For half-distance representatives,

\[
B_U(A_r,A_r)=2m d_1,\qquad
B_U(A_r,A_{-r})=0,\qquad
B_U(H_r,H_r)=4m d_1.
\tag{12}
\]

The same statements hold at the full bilinear tensor level, with the original current Gram retained; the scalar display is its coevaluation contraction. Coefficient extraction below uses that full bilinear pairing, so it introduces no division by `d_1`.

Write `z_r=zeta_m^r` and

\[
\begin{aligned}
\Psi(z)&=D\left(\frac1{12}+q(z)\right)
+\sum_{\ell=1}^n b_\ell(z^\ell+z^{-\ell}-2),\\
q(z)&=\frac z{(1-z)^2},\qquad
b_\ell=\ell\sum_{j=1}^{\lfloor n/\ell\rfloor}\dim V_{n-j\ell},\\
Z(z)&=z\Psi'(z)
=D\frac{z(1+z)}{(1-z)^3}
+\sum_{\ell=1}^n\ell b_\ell(z^\ell-z^{-\ell}).
\end{aligned}
\tag{13}
\]

The actual coordinate transform on a derivative current is

\[
\Delta_m(1)(Tx)=m^{-2}Tx+(1-m)m^{-2}x.
\tag{14}
\]

For the bilinear notation, put `A_r(x,y)=sum_p (Tx)^{(p)}y^{(p+r)}` and `H_r(x,y)=A_r(x,y)-A_{-r}(y,x)`. Their original dual contractions are precisely (11). Let `f(s,t)=Tr_{V_n}Y(x,s)Y(y,t)`. Its balanced homogeneity gives `(s partial_s+t partial_t)f=-2f`, while `t f(1,t)=kappa(x,y)Psi(t)`. Differentiate this actual two-field coefficient using (14), then sum its `m` rotations. The result is

\[
\boxed{
\operatorname{Tr}_{V_n}\rho_m(A_r(x,y))
=\kappa(x,y)\left[-\frac{\Psi(z_r)}m-\frac{Z(z_r)}{m^2}\right].}
\tag{15}
\]

This includes the lower-weight term in (14). Reversing the distance changes the sign of `Z`, and gives

\[
\operatorname{Tr}_{V_n}\rho_m(H_r(x,y))
=-\frac{2\kappa(x,y)}{m^2}Z(z_r).
\tag{16}
\]

For `A_r`, the transpose (2) also retains `e^{L_1}A_r=A_r+2K_r`. Equations (12), (15), and (16) therefore give the exact coefficients

\[
\boxed{
(C_3)^{21}=\frac{\epsilon c}{2m^3}
\sum_{r\ne0}\bigl(Z(z_r)-m\Psi(z_r)\bigr)A_r,}
\tag{17}
\]

and, equivalently,

\[
\boxed{
Q_3=\frac{\epsilon c}{m^3}
\sum_{r\in\mathscr D}Z(z_r)H_r+2C_3^{111}.}
\tag{18}
\]

Here `mathscr D` again means one representative per nonzero distance modulo sign. Formula (18) has no new division by two. Each displayed current dual is the actual original current dual.

### This component need not vanish

If `d_1,D>0` and `m>2n+4`, not all `Z(z_r)` can vanish. The polynomial

\[
N(z)=z^n(1-z)^3Z(z)
\tag{19}
\]

has degree at most `2n+3` and `N(1)=2D`, so it is nonzero. Vanishing at all `m-1` nontrivial roots would contradict its degree. The independent tensor supports and nonzero derivative-current coevaluation then imply `Q_3 ne0`. Thus `C_3=(1/2)TC_2` is not a universal identity in the stated construction. This argument uses no numerical VOA family scan and is independent of the nonabelian three-current component.

When `V_1=0`, both multi-slot components are absent, so (5) instead proves the exact state identity `2C_3=TC_2`.

## 5. Actual arithmetic of the derivative-current coefficient

Every `Z(z_r)` is integral at both two and three: its root differences are units and its displayed coefficients are integers. The constant `D/12` has disappeared under differentiation. Thus the first term of (18) has only the original current inverse-Gram cost and the original factor `c`.

For the actual coefficients in (17), define

\[
\begin{aligned}
\Gamma_r={}&\frac D2\bigl(z_rq'(z_r)-mq(z_r)\bigr)\\
&+\frac12\sum_{\ell=1}^n b_\ell
\left((\ell-m)z_r^\ell-(\ell+m)z_r^{-\ell}+2m\right).
\end{aligned}
\tag{20}
\]

Then

\[
\frac{Z(z_r)-m\Psi(z_r)}2=\Gamma_r-\frac{mD}{24},
\qquad\Gamma_r\in R.
\tag{21}
\]

For the first numerator in (20), use
`zq'-mq=q[(1-m)+(1+m)z]/(1-z)` and the evenness of `m-1,m+1`. For the other terms, if `ell` is odd then `ell±m` is even; if `ell` is even then `b_ell` is even by its definition. This proves the dyadic assertion literally; at three the division by two is a unit. Thus the apparent division by two in (17) introduces no unrecorded cost: the exceptional rational coefficient is explicitly `D/24`, together with the unchanged current inverse Gram.

## 6. The derivative-current remainder on the physical vacuum

On the physical vacuum only the central current term survives. Put `w(z)=zq'(z)`. The same differentiation gives

\[
\ell_0(H_r)=\frac{2d_1}{m^2}w(z_r).
\tag{22}
\]

Consequently the derivative-current part of the odd remainder is

\[
\boxed{
\ell_0(Q_3^{\rm der})=\frac{2\epsilon c d_1}{m^5}\,Y,
\qquad
Y=\sum_{r\in\mathscr D}Z(z_r)w(z_r).}
\tag{23}
\]

Its rational expression is

\[
\boxed{
Y=-\frac{D(m^2-1)(m^2-4)(m^2+5)}{15120}
+\frac16\sum_{\ell=1}^n\ell^2 b_\ell(m-\ell)(m-2\ell).}
\tag{24}
\]

Indeed, `w^2=q^2+4q^3`, so the already proved root moments give

\[
\sum_{r\in\mathscr D}w(z_r)^2
=-\frac{(m^2-1)(m^2-4)(m^2+5)}{15120}.
\]

The antisymmetric full Fourier sum of `w` is
`sum_{r ne0}w(z_r)z_r^ell=ell(m-ell)(m-2ell)/6`. It follows either by a finite second difference from `(z+z^{-1}-2)w=(1+z)/(1-z)`, or by direct finite summation. This gives the second term of (24).

In particular `Y in R` at both relevant primes because its original root expression is a sum of tame integral factors. The current Gram has canceled from this observed derivative channel, and

\[
\ell_0(Q_3^{\rm der})\in2cR.
\tag{25}
\]

If `V_1` is abelian, (18) has no three-current term, so

\[
\boxed{
\ell_0(C_3)=-\ell_0(C_2)+\frac{\epsilon c d_1}{m^5}Y.}
\tag{26}
\]

Thus in this case the one-step `C_3` vacuum channel is integral whenever the preceding `C_2` channel is, at the same original normalization. This scalar conclusion introduces no dyadic division. For nonabelian currents, the complete three-current observation remains in (18); it must not be omitted from (26).

## 7. All mixed two-step returns add one actual observation

Put `a=C_2`, `b=C_3`, and retain the entire original fields. For `d,e in {2,3}`, define

\[
J^{de}_\ell=(C_d)_{\ell+d-1}(C_e)_{e-1-\ell}\big|_{\rm vac},
\qquad\ell\ge1.
\tag{27}
\]

Each is a scalar on the actual one-dimensional physical lowest line. Its rightmost mode raises by `ell`; the reverse-ordered product vanishes there. Each return contains exactly `c^2`.

The preceding complete fusion result gives

\[
J^{22}_\ell=\ell A+\binom{\ell+1}{3}\mathcal B.
\tag{28}
\]

Define just one additional actual observation,

\[
P:=J^{23}_1=a_2b_1\big|_{\rm vac}.
\tag{29}
\]

Then the two complete mixed families are

\[
\boxed{
\begin{aligned}
J^{23}_\ell&=\ell P+\binom\ell2 A
+2\binom{\ell+1}{4}\mathcal B,\\
J^{32}_\ell&=\ell P-\binom{\ell+1}{2}A
-2\binom{\ell+2}{4}\mathcal B.
\end{aligned}}
\tag{30}
\]

These integral coefficients are valid at both two and three. In particular the odd primary has not been silently set to zero.

Here is the actual source proof. Set `Q=Q_3=2b-Ta`, and let `X_i=ell_0(a_iQ)`. Reflection makes `a_2Q` odd in weight two. The physical weight-two vacuum functional is reflection-even: it is fixed on one-slot states, and on every two-current orbit its central value is `kappa(x,y)q(z_r)/m`, unchanged under reflection and interchange. Hence `X_2=0`. Also `X_3=0` because every diagonal current kills the seed vacuum, and `a_4Q=0` because a reflection-odd vacuum scalar is zero. Finally the zero-mode commutator on the one-dimensional lowest line gives `X_0=-X_1`.

The ordinary mode commutator therefore yields

\[
a_{\ell+1}Q_{2-\ell}\big|_{\rm vac}
=Q_{\ell+2}a_{1-\ell}\big|_{\rm vac}
=\ell M,\qquad M=X_1.
\tag{31}
\]

For the reverse equality, skew symmetry gives the zero-mode values `ell_0(Q_0a)=-2X_1`, `ell_0(Q_1a)=X_1`, and all higher relevant values zero. The exact derivative mode identity gives

\[
\begin{aligned}
2J^{23}_\ell&=(\ell-2)J^{22}_\ell+\ell M,\\
2J^{32}_\ell&=-(\ell+2)J^{22}_\ell+\ell M.
\end{aligned}
\tag{32}
\]

At `ell=1`, this is `M=A+2P`, with `P` the actual original observation (29). Substituting this integral identity and simplifying the binomial coefficients proves (30). No factor two is inverted in the final reconstruction. Equivalently `P=ell_0(a_1b)+A`, an identity between original fused observations.

## 8. Complete weight-three self-return and the six-observation criterion

Primarity of `b=C_3` is not required for its self-return. Put

\[
U=\ell_0(b_1b)-\ell_0(b_3b),\qquad
V=\ell_0(b_3b),\qquad W=b_5b\in K\mathbf1,
\tag{33}
\]

identifying the last vacuum state with its scalar. Then

\[
\boxed{J^{33}_\ell=\ell U+\binom{\ell+1}{3}V
+\binom{\ell+2}{5}W.}
\tag{34}
\]

To see this directly, skew symmetry gives `b_4b=0` and, after the actual vacuum zero mode,
`ell_0(b_2b)=-ell_0(b_3b)` and
`ell_0(b_0b)=-2ell_0(b_1b)+ell_0(b_3b)`.
Insert these identities into the full mode commutator with coefficient `binom(ell+2,i)`. This gives (34), keeping the actual `b_5b`; it is not replaced by a quasiprimary norm formula.

The coefficients are recovered from the first three original observations with integers:

\[
\boxed{
U=J^{33}_1,\quad
V=J^{33}_2-2J^{33}_1,\quad
W=J^{33}_3-4J^{33}_2+5J^{33}_1.}
\tag{35}
\]

Together with `A=J^{22}_1` and `mathcal B=J^{22}_2-2J^{22}_1`, this proves the exact criterion, for any ideal `I` of the original DVR,

\[
\boxed{
\begin{gathered}
J^{de}_\ell\in I\quad(d,e\in\{2,3\},\ \ell\ge1)\\
\Longleftrightarrow\\
J^{22}_1,J^{22}_2,J^{23}_1,J^{33}_1,J^{33}_2,J^{33}_3\in I.
\end{gathered}}
\tag{36}
\]

Every coefficient and inverse extraction in this six-observation compiler is integral. The source scalar remains `c^2`. The needed additional physical grades are only offsets one, two, and three, present inside the retained source window. No unobserved lattice, arbitrary mark, or state saturation is introduced.

### Exact current-free boundary

When `V_1=0`, the odd primary is zero and `2b=Ta`. The six coefficients reduce to

\[
P=-\frac A2,\qquad U=\frac{3A}{4},\qquad
V=-\frac{3A}{2},\qquad W=-5\mathcal B,
\tag{37}
\]

with the complete stress values

\[
A=\frac{n(cD)^2(m^2-1)}{72m},\qquad
\mathcal B=\frac{nm(cD)^2}{12}.
\tag{38}
\]

The displayed fractions in (37) describe actual source values; they are not declared integral without checking (38). That check gives a precise result: including every `C_3` self and mixed return adds **no** new integrality condition to the complete `C_2` stress-return condition. At residue two the common condition is `n(cD)^2 in 4R`; at residue three it is `n(cD)^2 in 3R`. Necessity already follows from `mathcal B in R`. For sufficiency, `m^2-1` is divisible by eight and by three, so these bounds make `A/4` integral at two and `A` integral at three; all entries of (37) are then integral. This remains valid in a ramified DVR with the displayed ideals interpreted literally. The current-free weight-three extension therefore does not itself supply a stronger factor for the universal divisibility target.

## 9. Verification and remaining interface

The retained [odd-source verifier](../script/check-neutral-odd-source.py) and its [record](../output/neutral-odd-check.json) use exact cyclotomic quotient calculations for `m=5,7,11,13,17` to verify the derivative root sums, the literal tame integrality of `Gamma_r`, and the rational expression (24). Independent rational binomial calculations check the mixed and self-return coefficient identities through height twenty. There are 97 checks; dimension vectors are algebraic fixtures, not asserted VOA characters. These checks complement the state derivations and establish no universal divisibility claim by themselves.

The new odd source `Q_3` is real, can be nonzero, and has a controlled derivative-current component. Its nonabelian three-current numerator is supplied in the companion reconstruction and remains part of the complete source. For the complete two-step channels, the unresolved arithmetic is now a finite list of original observations in (36); the theorem does not assert those values are integral. The [general return interpolation](neutral-return-interpolation.md) explains why the self-return reconstruction needs no primary hypothesis. Higher `C_d`, higher marks, and more than two original insertions require additional arguments. The unmarked reflection and one-dimensional physical-vacuum hypotheses used here must not be silently transferred to an arbitrary charged grade or marked source.

