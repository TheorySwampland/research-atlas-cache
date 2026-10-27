# Explicit complete mixed and weight-two odd returns

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 6. The source
remains read-only at `adaae4f7dae63e75d0921576afbdae399a83a47b`. This note
continues [Odd-primary top return](odd-primary-top-return.md) and computes
the two previously unresolved scalars `P=J^{23}_1` and
`V=ell_0(C_3{}_3 C_3)` for the **complete actual** `C_2,C_3`. Nonabelian
three-current terms are retained. The answer is an explicit invariant
edge-contraction formula; it does not leave either scalar as a mode
evaluation or unspecified finite linear-algebra procedure.

The functional throughout is the physical **permutation-twisted seed
vacuum** `ell_0`. It is distinct from the ordinary reflected graded trace
computed in [Reflected current trace](reflected-current-trace.md).
Every quadratic source expression retains exactly the original `c^2`.

## 1. Original states and invariant contractions

Keep `m>max(2n,3)` prime, `epsilon=(-1)^(nm)`, `D=dim V_n`,
`d=dim V_1`, and the original one-dual scalar `c`. Write

\[
a=C_2,\quad b=C_3,\quad Q=2b-Ta,\quad
A=\ell_0(a_1a),\quad B=B_U(a,a),\quad W=b_5b.
\tag{1}
\]

The preceding state calculation proves that `a` is quasiprimary of weight
two and reflection-even, whereas `Q` is primary of weight three and
reflection-odd. The actual return identities are

\[
M:=\ell_0(a_1Q)=A+2P,\qquad
T_Q:=\ell_0(Q_3Q)=4V+6A,\qquad
B_U(Q,Q)=-4(W+5B).
\tag{2}
\]

Let `g=V_1`, `[x,y]=x_0y`, `kappa(x,y)=x_1y`, and
`B_g=-kappa`. All duals and contractions below use this **original**
metric. With original `B_g`-duals `e_a,e^a`, put

\[
E_{ij}=\sum_a e_a^{(i)}e^{a(j)}=E_{ji},\qquad
t(x,y,z)=\kappa([x,y],z),\qquad
J=\kappa^{-1}\mathrm{Kill},\qquad
\Xi=\langle t,t\rangle_{B_g}=\operatorname{Tr}J.
\tag{3}
\]

The contraction `angle F,G angle_{B_g}` raises all three indices using
the original inverse metric. The new contraction needed here is

\[
\mathcal K(F,G)=\langle F,JG\rangle_{B_g},\qquad
(JG)(x,y,z)=G(Jx,y,z).
\tag{4}
\]

For the forms used here, `J` may be put in any argument. Indeed the
complete source reconstruction gives forms in the span of `t` and
`tau_s(x,y,z)=Tr_{V_s}x_0y_0z_0`; each has the form
`kappa(C[x,y],z)` with `C` a self-adjoint centroid endomorphism. In
particular `JG` is still alternating and invariant. Put
`J_s=kappa^{-1}K_s`, where `K_s(x,y)=Tr_{V_s}x_0y_0`. The previous trace
contractions extend to

\[
\boxed{
\begin{aligned}
\mathcal K(t,t)&=\operatorname{Tr}J^2,\\
\mathcal K(\tau_s,t)&=\tfrac12\operatorname{Tr}(J_sJ^2),\\
\mathcal K(\tau_s,\tau_u)&=\tfrac14\operatorname{Tr}(J_sJ_uJ^2).
\end{aligned}}
\tag{5}
\]

These follow by inserting `J` into the same original inverse-metric
contraction that gave `Xi,Theta_s,Omega_su`. They introduce no new seed
trace data beyond the already reconstructed `K_s`.

## 2. All-subset coordinates for the complete source

Use slots `0,...,m-1`. For an antisymmetric array `x_ij=-x_ji`, define

\[
H(x)=\sum_{i\ne j}x_{ij}\sum_a(Te_a)^{(i)}e^{a(j)}.
\tag{6}
\]

If `F_ijk` is an alternating current trilinear form for each `i<j<k`,
let `T_3(F)` be the sum of its three-dual raised tensor placed in those
three slots, over **all** unordered triples. Extend `F_ijk`
alternatingly in the slot indices. No `1/3!` is inserted. This is the
same source as the preceding orbit notation, with each orbit expanded
into its `m` distinct subsets.

Set

\[
q_r=\frac{\zeta_m^r}{(1-\zeta_m^r)^2},\quad
w_r=\frac{\zeta_m^r(1+\zeta_m^r)}{(1-\zeta_m^r)^3},\quad
\psi_r=\Psi(\zeta_m^r),\quad Z_r=(z\Psi'(z))|_{z=\zeta_m^r}.
\tag{7}
\]

Here `q,psi` are even and `w,Z` are odd. Define

\[
x_{ij}=Z_{j-i},\qquad y_{ij}=w_{j-i},\qquad
F_{ijk}=F_n\bigl(-;\zeta_m^{i-k},\zeta_m^{j-k}\bigr),
\tag{8}
\]

with the full `F_n` from
[Three-current reconstruction](current-three-point-reconstruction.md),
not just its zero-mode or commuting-current part. Also put

\[
\phi(X,Y)=\frac{XY}{(X-Y)(X-1)(Y-1)},\quad
\phi_{ijk}=\phi(\zeta_m^{i-k},\zeta_m^{j-k}),\quad
G_{ijk}=\phi_{ijk}t.
\tag{9}
\]

Then the actual states are

\[
\boxed{
a=\epsilon c\left(\frac D{12}\omega_U
-\frac1{m^2}\sum_{i<j}\psi_{j-i}E_{ij}\right),\qquad
Q=\frac{\epsilon c}{m^3}\{H(x)+2T_3(F)\}.}
\tag{10}
\]

All source coefficients `x,y,F,G,q` are tame-integral. The possible
`D/12` denominator in `psi` is retained explicitly; `psi` is **not**
declared integral without checking that term.

## 3. The actual twisted-vacuum functional at weights two and three

The weight-two Riesz state for the physical functional is

\[
\boxed{
\Lambda_2=\frac{m^2-1}{12m^2}\omega_U
-\frac1{m^2}\sum_{i<j}q_{j-i}E_{ij},\qquad
\ell_0(v)=B_U(\Lambda_2,v)\quad(v\in U_2).}
\tag{11}
\]

The stress coefficient is fixed by
`ell_0(omega_U)=n(m^2-1)/m` and `B_U(omega_U,omega_U)=12nm`.
More generally the one-slot weight-two coefficient is
`(m^2-1)B_V(omega,v)/(12m^2)`. For two occupied current slots the
physical value is `kappa(x,y)q_{j-i}/m^2`, whereas contraction with
`E_ij` gives `-kappa(x,y)`. These facts prove (11) on every tensor
multidegree, including the one-slot coordinate correction.

On the reflection-odd weight-three subspace the corresponding Riesz
state is

\[
\boxed{
\Lambda_3^- =\frac1{2m^3}\{H(y)+2T_3(G)\},\qquad
\ell_0(v)=B_U(\Lambda_3^-,v).}
\tag{12}
\]

For derivative-current pairs this follows from the **complete**
coordinate transformation

\[
\ell_0\bigl((Tu)^{(i)}v^{(j)}\bigr)
=\kappa(u,v)\left(-\frac{q_{j-i}}{m^2}-\frac{w_{j-i}}{m^3}\right).
\tag{13}
\]

The even `q` term cancels on the odd combination, giving
`ell_0(H_r)=2d w_r/m^2`; its original norm is `4md`. For three
distinct current slots the physical coefficient is
`m^{-3}phi_ijk t(u,v,w)`, proving the triple part of (12).
One-slot orbit sums are reflection-even. The remaining quasiprimary
weight-two/current pairs have zero vacuum two-point coefficient; their
positive-coordinate vacuum correction multiplies a single current and
also has zero coefficient. Thus (12) covers the entire odd functional,
not just the derivative-current part.

Let `R=2Lambda_3^-`. Since `a_1Q` is odd,

\[
M=\tfrac12 B_U(R,a_1Q).
\tag{14}
\]

The primary adjunction `Q_3^dagger=-Q_1`, followed by skew symmetry,
gives a second useful identity:

\[
\boxed{T_Q=-B_U(Q,(\Lambda_2)_1Q).}
\tag{15}
\]

Indeed `Q_1Lambda_2-Lambda_2{}_1Q` is a sum of positive translations.
Each pairs to zero against the primary `Q`, because `L_1Q=0`. No
ordinary `U_0` vacuum evaluation has been substituted in (11)–(15).

## 4. Explicit invariant edge contraction

For `X=H(x)+2T_3(F)` and `Y=H(y)+2T_3(G)`, put
`Ecal_ij(x,F;y,G)=B_U(X,E_ij{}_1Y)/2`. The following evaluates it
entirely in the seed invariants (3)–(5):

\[
\boxed{
\begin{aligned}
\mathcal E_{ij}(x,F;y,G)
={}&\Xi x_{ij}y_{ij}
-3d\sum_{k\ne i,j}(x_{ik}y_{jk}+x_{jk}y_{ik})\\
&+\sum_{k\ne i,j}\Bigl[
(x_{jk}-x_{ik})\langle t,G_{ijk}\rangle_{B_g}
+(y_{jk}-y_{ik})\langle F_{ijk},t\rangle_{B_g}
+\mathcal K(F_{ijk},G_{ijk})\Bigr]\\
&-2\!\!\sum_{\substack{k<l\\k,l\ne i,j}}\!\!
\Bigl[\langle F_{ikl},G_{jkl}\rangle_{B_g}
+\langle F_{jkl},G_{ikl}\rangle_{B_g}\Bigr].
\end{aligned}}
\tag{16}
\]

It is symmetric under interchanging `(x,F)` and `(y,G)`, as required by
the self-adjoint zero mode of the quasiprimary `E_ij`.

Here is a direct current-mode proof. On a weight-three input,

\[
(E_{ij})_1=\sum_{a,p}(e_a)_p^{(i)}(e^a)_{-p}^{(j)},
\tag{17}
\]

and only `p=0,+/-1,+/-2` can contribute. For a current `z` in slot `i`,
the nonnegative current actions on the two pieces are

\[
\begin{aligned}
z_2^{(i)}H(x)&=-2\sum_{k\ne i}x_{ik}z^{(k)},\\
z_1^{(i)}H(x)&=\sum_{k\ne i}x_{ik}
\{(Tz)^{(k)}+\widehat{t(z,-,-)}^{(i,k)}\},\\
z_1^{(i)}T_3(F)&=-\sum_{\substack{k<l\\k,l\ne i}}
\widehat{F_{ikl}(z,-,-)}^{(k,l)},\qquad
z_2^{(i)}T_3(F)=0.
\end{aligned}
\tag{18}
\]

The hats use the original `B_g`-duals on the two free arguments.
Negative current modes move across the bilinear form with a minus
sign. Zero modes preserve the occupied-slot multidegree. Applying
(18) to (17) gives the following contributions to the **unhalved**
pairing `B_U(X,E_ij{}_1Y)`:

| Occupied-slot interaction | Contribution |
| --- | --- |
| Two derivative-current edges equal to `ij` | `2 Xi x_ij y_ij` |
| Derivative-current edges meeting a third slot `k` | `-6d (x_ik y_jk+x_jk y_ik)` |
| A derivative-current edge and triangle `ijk` | `2(x_jk-x_ik)<t,G_ijk>+2(y_jk-y_ik)<F_ijk,t>` |
| Two copies of triangle `ijk` | `2 K(F_ijk,G_ijk)` |
| Distinct triangles `ikl,jkl` | `-4(<F_ikl,G_jkl>+<F_jkl,G_ikl>)` |

For the equal-edge derivative term the zero modes contribute `4Xi`,
and the `+/-1` bracket actions contribute `-2Xi`, leaving the displayed
`2Xi`. For the equal triangle, diagonal current invariance and the
adjoint Casimir `sum ad(e_a)ad(e^a)=-J` give
`B_U(T_3(F),E_ij{}_1T_3(G))=K(F_ijk,G_ijk)/2`; the two factors `2` in
`X,Y` produce the table entry. All other support patterns have zero
pairing. Dividing this **identity of rational scalars** by two gives
(16); it is not a division of an integral source relation.

## 5. Complete scalar formulas for P and V

For an even cyclic vector `rho`, define the explicit finite contraction

\[
\mathcal G_\rho(x,F;y,G)
=\sum_{0\le i<j<m}\rho_{j-i}\mathcal E_{ij}(x,F;y,G).
\tag{19}
\]

Unlike an unevaluated mode expression, (16) and (19) use only scalar
root functions, `d`, and the original contractions of `t,tau_s` and
`J`. They handle every complete three-current contribution, including
two distinct triangles with a common edge.

Substitution of (10), (12) and (16) into (14) gives

\[
\boxed{
2P+A=\frac{\epsilon cD}{4}\ell_0(Q)
-\frac{c^2}{m^8}\mathcal G_\psi(y,G;x,F).}
\tag{20}
\]

The stress contribution uses `omega_U{}_1Q=3Q`; the factor `1/2`
in (14) cancels the literal `2` in the edge pairing. Likewise
(11), (15) and (2) give

\[
\boxed{
2V+3A=\frac{m^2-1}{2m^2}(W+5B)
+\frac{c^2}{m^8}\mathcal G_q(x,F;x,F).}
\tag{21}
\]

The quantities `A,B,W,ell_0(Q)` on the right are already explicit in
[Current fusion return](current-fusion-return.md),
[Odd-primary top return](odd-primary-top-return.md), and
[Three-current reconstruction](current-three-point-reconstruction.md).
In particular `ell_0(Q)` has one original `c`, and `W+5B` has exactly
`c^2`; hence both right sides are quadratic in the original scalar.
Equations (20)–(21), together with those earlier formulas, compute the
remaining `P,V` without an additional source normalization.

These equalities also identify the precise dyadic residual tests. Define

\[
\begin{aligned}
R_P&=\frac{\epsilon cD}{4}\ell_0(Q)
-\frac{c^2}{m^8}\mathcal G_\psi(y,G;x,F)-A,\\
R_V&=\frac{m^2-1}{2m^2}(W+5B)
+\frac{c^2}{m^8}\mathcal G_q(x,F;x,F)-3A.
\end{aligned}
\tag{22}
\]

Then `2P=R_P`, `2V=R_V`, and therefore

\[
\boxed{P\in R\iff R_P\in2R,\qquad
V\in R\iff R_V\in2R.}
\tag{23}
\]

At the ternary prime, two is a unit. At the dyadic prime, (23) retains
the exact required factor two; the theorem does not infer integrality
from the bare existence of (20) or (21).

## 6. Exact original-metric costs

Let `delta_cur` be the least nonnegative exponent clearing the original
inverse current Gram matrix, and `delta_wedge3` the least nonnegative
exponent clearing its `3 by 3` minors. The exterior contraction lemma
from the preceding batch gives, for integral alternating forms,

\[
\pi^{\delta_{\wedge3}}\langle F,G\rangle_{B_g}\in6R.
\tag{24}
\]

The Killing matrix is integral. Thus `pi^delta_cur J` is integral and
`pi^delta_cur JG` is still an integral alternating form. Applying (24)
gives the new weighted contraction bound

\[
\boxed{
\pi^{\delta_{\rm cur}+\delta_{\wedge3}}
\mathcal K(F,G)\in6R.}
\tag{25}
\]

It does not treat the original `c` as an inverse-current-metric
denominator. A concrete nonunit metric shows why the extra current
cost matters: for affine `sl_2` at level `k`, with
`kappa(E,F)=k`, `kappa(H,H)=2k`, the actual adjoint grade-one form gives

\[
\langle\tau_1,\tau_1\rangle_{B_g}=\frac{48}{k^3},\qquad
\boxed{\mathcal K(\tau_1,\tau_1)=\frac{192}{k^4}.}
\tag{26}
\]

At the ternary prime and `k=3^r`, the valuation in (26) is `1-4r`,
while `delta_cur+delta_wedge3=4r`; (25) is exact in this fixture.
A universal replacement by only `delta_wedge3`, or by `3delta_cur`,
is therefore false as a formal current-data bound. These are current
algebra fixtures, not asserted holomorphic VOA counterexamples.

More precisely, the terms in the already halved expression (16) have
the following original costs when their root coefficients are integral:

| Term | Containing fractional ideal |
| --- | --- |
| Dimension term | `3R` |
| `Xi` term | `(2 pi^-delta_cur R) intersect (6 pi^-delta_wedge3 R)` |
| Derivative-triangle terms | `6 pi^-delta_wedge3 R` |
| Equal-triangle weighted term | `6 pi^-(delta_cur+delta_wedge3) R` |
| Distinct-triangle terms | `12 pi^-delta_wedge3 R` |

In particular, writing `Delta=delta_cur+delta_wedge3`,

\[
\boxed{\pi^\Delta\mathcal E_{ij}\in3R,\qquad
\pi^\Delta\mathcal G_q\in3R.}
\tag{27}
\]

Since `m^2-1` is divisible by `24`, the known top-return formula for
`W+5B` and (21) now imply the complete observed bound

\[
\boxed{\pi^\Delta(2V+3A)\in3c^2R.}
\tag{28}
\]

This includes the nonabelian three-current part. At the ternary prime
it preserves a factor three after clearing the stated **original**
metric cost. It is a bound for the displayed combined observation,
not an assertion that `A` or `V` is always integral.

For (20), split the actual kernel as `psi_r=D/12+chi_r` with `chi_r`
tame-integral. Then
`G_psi=(D/12)G_1+G_chi`. Keep that exact split together with the stress
term when using (22); imposing integrality of `psi`, or silently
absorbing its `12` into `c`, would lose the original arithmetic.

## 7. Independent mode checks and remaining scope

The [checker](../script/check-current-low-returns.py) implements the
affine current commutator and negative-mode PBW rewriting directly.
It independently evaluates the tensor modes in (17), without using
(16) to generate them. Generic rational data test every edge for
`sl_2` at levels `1,2` and for the direct sum at unequal levels `2,3`;
the latter has genuinely different current-Casimir eigenvalues.

The generic checks also isolate `HH,HT,TH,TT`, giving 75 exact edge
pairings in all. It then reconstructs the complete `F_n` at exact cyclotomic roots and
computes `a_1Q` and `Q_3Q` by their actual current modes. The outputs
are evaluated in the actual physical coordinate, retaining the lower
`-q/m^2` contribution in (13) and the one-slot weight-two correction
in (11). The cases are `(m,n,k,c)=(5,1,1,1),(5,2,2,2),(7,1,3,1)`;
the complete `Q` has `120,120,336` nonzero PBW terms respectively.
Direct mode values agree with (20)–(21), and both `P,V` descend
exactly from the cyclotomic field to rational scalars. Separate
original-metric checks evaluate (26) at levels `1,2,3,9,27` and check
(25) at both arithmetic primes. The
[record](../output/current-low-returns-check.json) distinguishes these
algebraic normalization tests from a holomorphic VOA existence claim.

Among the six original observations `(A,B,P,U,V,W)`, only `U` still
lacks a complete scalar formula. This note leaves the weight-four
observation `S=ell_0(Q_1Q)-ell_0(Q_3Q)`, hence the original `U`, as a
separate unresolved calculation. No conclusion about that observation,
higher Casimirs, longer returns, arbitrary charged grades or the final
divisibility problem is inferred from the present low-weight formulas.
