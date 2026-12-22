# Complete current fusion and all two-step weight-two vacuum returns

Research date: 2026-10-27 (UTC). This continues [the complete weight-two Casimir calculation](casimir-vacuum-arithmetic.md), with the same read-only source `TheorySwampland/lin-pei-divisibility` pinned at `adaae4f7dae63e75d0921576afbdae399a83a47b`. The result is an exact finite formula for the **full** fused vacuum scalar, including every current channel. It assumes neither an abelian current algebra, a unimodular current Gram matrix, nor integrality of the original Casimir state. The universal Lin–Pei proposition remains open.

## 1. Original normalization and current tensors

Retain the canonical seed order and invariant form from the preceding note. Work over the characteristic-zero fraction field containing the required roots of unity. Put

\[
m>\max(2n,3)\text{ prime},\quad D=\dim V_n,\quad d_1=\dim V_1,
\quad\epsilon=(-1)^{nm},\quad c=\pi^\delta.
\tag{1}
\]

Here `c` is the original one-dual clearing scalar, not the central charge, which is `24n`. Let `mathscr D` contain one representative of each nonzero residue modulo sign in `Z/mZ`. Define even cyclic vectors

\[
q_r=\frac{\zeta_m^r}{(1-\zeta_m^r)^2},\qquad
\psi_r=\Psi(\zeta_m^r)\quad(r\ne0),\qquad q_0=\psi_0=0.
\tag{2}
\]

The values at zero are **zero extensions of finite cyclic vectors**, not evaluations of `q(z)` at its pole. For `g=V_1`, use the actual invariant form `B=B_V|_g`, actual `B`-dual bases `e_a,e^a`, and

\[
[x,y]=x_0y,\qquad x_1y=\kappa(x,y)\mathbf1,\qquad\kappa=-B.
\tag{3}
\]

For distinct tensor positions `i,j`, set

\[
\begin{aligned}
E_{ij}&=\sum_a e_a^{(i)}e^{a\,(j)}=E_{ji},\\
\Omega&=\sum_a(e_a)_{-1}e^a\in V_2,\\
F_{ij}&=\sum_{a,b}[e_a,e_b]^{(i)}[e^a,e^b]^{(j)}=F_{ji},\\
K_r&=\sum_i E_{i,i+r},\qquad F_r=\sum_iF_{i,i+r}.
\end{aligned}
\tag{4}
\]

Undisplayed factors are vacuum. These basis-independent tensors retain their displayed original current inverse Grams; no lattice membership follows merely from dual-basis notation. The preceding complete state formula is

\[
\mathscr C=C_2=\epsilon c(a\omega_U+S),\qquad
 a=\frac D{12},\qquad S=\sum_{r\in\mathscr D}\beta_rK_r,
\qquad\beta_r=-\frac{\psi_r}{m^2},\quad\beta_0=0.
\tag{5}
\]

Each `K_r` is primary of weight two, so `L_1 mathscr C=0`. The original source appears twice in a two-step return, with scalar exactly `c^2`.

## 2. Exact edge fusion

For the VOA `1`-product, the complete table is

\[
\boxed{
\begin{array}{rcll}
(E_{ij})_1E_{kl}&=&0,&\{i,j\}\cap\{k,l\}=\varnothing,\\[2pt]
(E_{ij})_1E_{ik}&=&-E_{jk},&i,j,k\text{ distinct},\\[2pt]
(E_{ij})_1E_{ij}&=&-\Omega^{(i)}-\Omega^{(j)}+F_{ij}.&
\end{array}}
\tag{6}
\]

For the identical edge the tensor-product mode formula has exactly three contributions:

\[
(x\otimes y)_1(u\otimes v)
=(x_{-1}u)\otimes(y_1v)
+(x_0u)\otimes(y_0v)
+(x_1u)\otimes(y_{-1}v).
\tag{7}
\]

The first and third contract `kappa=-B` against the dual tensor and give the negative `Omega` terms; the middle is precisely `F`. For one shared vertex only its central double pole contributes to a `1`-product, producing the negative opposite edge. Disjoint edges have no singular product. Thus (6) omits no derivative or one-slot bracket term.

Use cyclic convolution on the full zero-extended vector,

\[
(\beta*\beta)_r=\sum_{t\in\mathbb Z/m\mathbb Z}\beta_t\beta_{r-t}.
\tag{8}
\]

Then summing the edge table gives the exact state identity

\[
\boxed{
S_1S=-2\left(\sum_{r\in\mathscr D}\beta_r^2\right)J\Omega
+\sum_{r\in\mathscr D}\beta_r^2F_r
-2\sum_{r\in\mathscr D}(\beta*\beta)_rK_r.}
\tag{9}
\]

The first `2` counts the two edges of each distance incident to a fixed vertex. The last counts the two orders of distinct edges sharing a vertex. In that term the intermediate vertex differs from both endpoints automatically because `beta_0=0`. Each unordered edge occurs once in the half-distance sum; no further factor `1/2` belongs to the original state. In general `F_r` need not be proportional to `K_r`.

## 3. Killing contraction and physical-vacuum values

Define

\[
\boxed{
\Xi=\sum_{a,b}B([e_a,e_b],[e^a,e^b])
=\operatorname{Tr}_{\mathfrak g}(\kappa^{-1}\operatorname{Kill}),
\qquad
\operatorname{Kill}(x,y)=\operatorname{Tr}_{\mathfrak g}
(\operatorname{ad}x\operatorname{ad}y).}
\tag{10}
\]

The last expression is contraction of the two form matrices. Its sign follows from invariant-form skew-adjointness:

\[
\operatorname{Kill}(x,y)=-\sum_aB([x,e_a],[y,e^a]).
\tag{11}
\]

Contracting with `B^{-1}` gives `-Xi`, and `kappa^{-1}=-B^{-1}` gives `Xi`. No proportionality between the two forms, semisimple decomposition, or abelian specialization is needed.

For the actual physical-vacuum functional `ell_0`,

\[
\begin{aligned}
\ell_0(\omega_U)&=\frac{n(m^2-1)}m,&
\ell_0(K_r)&=-\frac{d_1}m q_r,\\
\ell_0(J\Omega)&=-\frac{d_1(m^2-1)}{12m},&
\ell_0(F_r)&=-\frac{\Xi}m q_r.
\end{aligned}
\tag{12}
\]

For the third identity, `L_1 Omega=0` because the symmetric dual tensor contracts to zero under the bracket, and

\[
B_V(\omega,\Omega)=L_2\Omega
=\sum_a\kappa(e_a,e^a)=-d_1.
\tag{13}
\]

The actual one-slot coordinate formula, applied to the seed vacuum, gives the claimed value. For the fourth, apply the actual two-slot root operator to each bracket pair in `F_r`. Only the central term survives on the seed vacuum, and its contraction is `-Xi`. No current zero mode is being discarded on a higher seed grade.

No integrality of `Xi` is assumed. If `pi^{delta_cur}` clears the original current inverse Gram, mode closure makes the Killing matrix integral. In fact the invariant metric gives the stronger universal bound

\[
\boxed{\pi^{\delta_{\rm cur}}\Xi\in2R.}
\tag{14}
\]

To prove (14), choose a basis of the supplied current lattice and write `G` for the current form matrix, `H=pi^{delta_cur}G^{-1}`, and `A_i` for the integral adjoint matrices. They have trace zero because the nondegenerate invariant form makes them skew-transpose over the fraction field. Thus

\[
\operatorname{Kill}_{ii}=\operatorname{Tr}(A_i^2)
=-2e_2(A_i)\in2R.
\]

Both `H` and the Killing matrix are symmetric. Pairing their off-diagonal terms contributes a factor of two as well, so `Tr(H Kill)` lies in `2R`. This gains one dyadic integer factor without any assumption of a unimodular metric.

A complementary alternating-tensor bound is also available. The tensor

\[
t_{ijk}=\kappa([e_i,e_j],e_k)\in R
\]

is fully alternating by invariance. Contracting the actual structure constants gives

\[
\Xi=-\sum_{ijk,abc}t_{ijk}t_{abc}
(G^{-1})_{ia}(G^{-1})_{jb}(G^{-1})_{kc}.
\]

Grouping each triple into increasing indices proves the exact finite formula

\[
\boxed{
\pi^{3\delta_{\rm cur}}\Xi
=-6\sum_{\substack{I,J\text{ increasing}\\|I|=|J|=3}}
t_I t_J\det(H_{I,J})\in6R.}
\tag{14a}
\]

The coefficient is `3!`: the column permutations form the minor determinant and the six row permutations give identical contributions. In particular, an actually unimodular current metric implies `Xi in 6R`. No unimodularity is inferred for the canonical metric. The bounds (14) and (14a) retain the original scalar `c` unchanged; neither supplies universal integrality of `Xi` when the metric is nonperfect. The two-step vacuum scalar can therefore retain a current denominator through `Xi`, even though the one-step scalar cancels the current inverse Gram completely.

## 4. Complete fused scalar and norm

Write

\[
\begin{aligned}
X_1&=\sum_{r\in\mathscr D}\psi_rq_r,&
X_2&=\sum_{r\in\mathscr D}\psi_r^2,\\
X_3&=\sum_{r\in\mathscr D}\psi_r^2q_r,&
X_*&=\sum_{r\in\mathscr D}(\psi*\psi)_r q_r.
\end{aligned}
\tag{15}
\]

The complete fused return is

\[
\boxed{
\begin{aligned}
A:=\ell_0(\mathscr C_1\mathscr C)
=c^2\bigg[&\frac{nD^2(m^2-1)}{72m}
+\frac{Dd_1}{3m^3}X_1
+\frac{d_1(m^2-1)}{6m^5}X_2\\
&-\frac{\Xi}{m^5}X_3
+\frac{2d_1}{m^5}X_*\bigg].
\end{aligned}}
\tag{16}
\]

Indeed, `omega_U{}_1S=S_1omega_U=2S`, so

\[
\mathscr C_1\mathscr C=c^2(2a^2\omega_U+4aS+S_1S).
\tag{17}
\]

Equations (9) and (12) now give all five terms of (16). The sign `epsilon` disappears only because the original source occurs twice. The norm is

\[
\boxed{
\mathcal B:=B_U(\mathscr C,\mathscr C)
=c^2\left[\frac{nmD^2}{12}+\frac{d_1}{m^3}X_2\right].}
\tag{18}
\]

This uses the actual orthogonal tensor multidegrees,
`B_U(omega_U,omega_U)=12nm` and `B_U(K_r,K_s)=m d_1 delta_{rs}` for half-distance representatives. Neither formula discards a nonconformal current component.

## 5. Finite rational evaluation

Let

\[
b_\ell=\ell\sum_{k=1}^{\lfloor n/\ell\rfloor}\dim V_{n-k\ell},
\qquad s=\sum_{\ell=1}^n b_\ell,
\qquad u_\ell=\ell(m-\ell),
\tag{19}
\]

so that

\[
\Psi(z)=D\left(\frac1{12}+q(z)\right)
+\sum_{\ell=1}^n b_\ell(z^\ell+z^{-\ell}-2).
\tag{20}
\]

All sums in (16) have exact rational expressions:

\[
\boxed{X_1=\frac{D(m^2-1)(m^2+6)}{1440}
+\frac12\sum_{\ell=1}^n b_\ell u_\ell,}
\tag{21}
\]

\[
\boxed{
\begin{aligned}
X_2={}&\frac{D^2(m^4+5m-6)}{1440}
+D\sum_{\ell=1}^n b_\ell u_\ell-\frac{Dm}{6}s\\
&+m\left(\sum_{\ell=1}^n b_\ell^2+2s^2\right),
\end{aligned}}
\tag{22}
\]

\[
\boxed{
\begin{aligned}
X_3={}&-\frac{D^2(m^2-1)(2m^4+9m^2+72)}{120960}\\
&-\frac D{12}\sum_{\ell=1}^n b_\ell u_\ell(u_\ell+1)
-m\sum_{\ell,k=1}^n\min(\ell,k)b_\ell b_k.
\end{aligned}}
\tag{23}
\]

For completeness, put `chi_l=z^l+z^{-l}`. Root orthogonality and `m>2n` give

\[
\begin{aligned}
\sum_{r\in\mathscr D}(\chi_\ell(\zeta_m^r)-2)&=-m,\\
\sum_{r\in\mathscr D}
\left(\sum_\ell b_\ell(\chi_\ell(\zeta_m^r)-2)\right)^2
&=m\left(\sum_\ell b_\ell^2+2s^2\right),\\
\sum_{r\in\mathscr D}q_r^2(\chi_\ell(\zeta_m^r)-2)
&=-\frac{u_\ell(u_\ell+2)}{24},\\
\sum_{r\in\mathscr D}q_r
(\chi_\ell(\zeta_m^r)-2)(\chi_k(\zeta_m^r)-2)
&=-m\min(\ell,k).
\end{aligned}
\tag{24}
\]

The last identity follows by expanding its two factors into
`(chi_{l+k}-2)+(chi_{|l-k|}-2)-2(chi_l-2)-2(chi_k-2)` and using
`sum q_r(chi_t-2)=t(m-t)/2`; here `l+k<m`. For the preceding identity the full Fourier sum `Q_t^{(2)}=sum_{r ne0}q_r^2 zeta_m^{rt}` obeys the second-difference equation coming from `q(z)(z+z^{-1}-2)=1`, giving

\[
Q_t^{(2)}-Q_0^{(2)}
=-\frac{t(m-t)(t(m-t)+2)}{24}.
\tag{25}
\]

The pure half-root moments are

\[
\begin{aligned}
\sum_{r\in\mathscr D}q_r&=-\frac{m^2-1}{24},\\
\sum_{r\in\mathscr D}q_r^2&=\frac{(m^2-1)(m^2+11)}{1440},\\
\sum_{r\in\mathscr D}q_r^3
&=-\frac{(m^2-1)(2m^4+23m^2+191)}{120960}.
\end{aligned}
\tag{26}
\]

These follow successively from the same finite Fourier recurrence, with zero mean over all frequency indices fixing its additive constant. Expanding `Psi` with (24)–(26) proves (21)–(23).

The convolution has a finite rational expression of length `m`. For `0<=t<m`, define

\[
\begin{aligned}
Q_t&=-\frac{m^2-1}{12}+\frac{t(m-t)}2,\\
P_t&=D\left[-\frac{m^2}{12}+\frac{t(m-t)}2\right]
+m\left(\frac D{12}-2s\right)\mathbf1_{t=0}\\
&\hspace{16mm}+m\sum_{\ell=1}^n b_\ell
(\mathbf1_{t=\ell}+\mathbf1_{t=m-\ell}).
\end{aligned}
\tag{27}
\]

Then

\[
\boxed{X_* =\frac1{2m}\sum_{t=0}^{m-1}Q_tP_t^2.}
\tag{28}
\]

Indeed, `Q_t` and `P_t` are the discrete Fourier transforms of the zero-extended `q_r` and `psi_r`. The transform of convolution is `P_t^2`. Fourier orthogonality gives the full-residue sum, and the factor `1/2` converts it to the half-root sum; evenness identifies opposite indices. Thus no unspecified cyclotomic cancellation remains in (16) or (18).

## 6. All complete two-step returns and the exact arithmetic test

For an integer `ell>=1`, let `J_ell` be the scalar on the physical vacuum line of the complete raise-and-return operator

\[
J_\ell=\mathscr C_{\ell+1}\mathscr C_{1-\ell}\big|_{\rm vac}.
\tag{29}
\]

The rightmost mode raises the lowest grade by `ell`; the reverse product is zero because its rightmost mode lowers the lowest grade. For a quasiprimary weight-two state, skew symmetry gives

\[
\mathscr C_2\mathscr C=0,\qquad
\mathscr C_0\mathscr C=\frac12T(\mathscr C_1\mathscr C),
\qquad\mathscr C_3\mathscr C=\mathcal B\mathbf1.
\tag{30}
\]

The mode commutator and `o(Tv)=-wt(v)o(v)` therefore give

\[
\boxed{J_\ell=\ell A+\binom{\ell+1}{3}\mathcal B.}
\tag{31}
\]

Specifically the `0`-product contributes `-A`, and the `1`-product contributes `(ell+1)A`. Equation (30) is a fraction-field identity for the actual original state. Equation (31) introduces no denominator in the observed return. In particular,

\[
\boxed{A=J_1,\qquad\mathcal B=J_2-2J_1.}
\tag{32}
\]

Consequently, for every ideal `I` of the original DVR,

\[
\boxed{J_\ell\in I\text{ for all }\ell\ge1
\quad\Longleftrightarrow\quad A,\mathcal B\in I.}
\tag{33}
\]

This is an exact finite criterion at both two and three, using actual original returns and no division by two or three. Both scalar entries retain `c^2`.

As a normalization check, when `V_1=0` the complete formula becomes

\[
J_\ell=\frac{n(cD)^2}{72m}\,\ell(m^2\ell^2-1),
\tag{34}
\]

the exact stress excursion obtained directly from the Virasoro commutator. For a nonzero current algebra, (16) includes the shared-edge convolution, the identical-edge one-slot return, and the full Killing contraction; their sum can cancel a stress contribution.

## 7. The same scalar is an explicit full-circle endpoint

For the original three-term OPE tail, write

\[
T_j(a,b)=\sum_{i\ge0}(-1)^i(i+1)
\partial^{[j+i]}(a_i b),\qquad j\ge2.
\tag{35}
\]

The finite full-circle comparison for symmetric weight-two inputs requires only quasiprimary inputs. Indeed `[L_1,a_1]=a_2`, while `[L_2,a_1]=2a_3+(L_2a)_1` has zero last term because `L_2a` is a vacuum scalar. For a symmetric input tensor its fused state `v=sum a_1b` therefore has `L_1v=0` and `L_2v=2sum a_3b`. The actual `mathscr C` in (5) satisfies this hypothesis, without a primary projector.

Consequently the companion [finite circle witnesses](coupled-circle-endpoint.md) apply to the original tensor `mathscr C tensor mathscr C` and give

\[
\boxed{
\mathscr C_1\mathscr C\equiv_\circ
-T_2(\mathscr C,\mathscr C)-T_4(\mathscr C,\mathscr C),
\qquad
T_j(\omega,\mathscr C_1\mathscr C)
=2T_j(\mathscr C,\mathscr C).}
\tag{36}
\]

Here the circle comparison is the explicit full vacuum-circle presentation, with the actual fused labels and original coefficients retained. It uses endpoint coefficients `2` and `-3`, rather than cancellation of either prime in a quotient. Its zero-mode consequence on the physical vacuum is

\[
\boxed{
\ell_0(T_2(\mathscr C,\mathscr C))=2A,\qquad
\ell_0(T_4(\mathscr C,\mathscr C))=-3A.}
\tag{37}
\]

Thus (16) evaluates the exact fused endpoint appearing in those source-preserving witnesses. Every term in (36)–(37) retains the original two-insertion scalar `c^2`; no assertion of circle vanishing or of integrality of `A` is added.

## 8. Precise scope

The complete two-step vacuum-return problem for the actual contracted weight-two state is reduced to the explicit finite dimension data in (19), the original invariant `Xi`, and the two scalars (16) and (18). This uses no family scan, primary projector, replacement dual lattice, or hidden saturation step.

It does not establish integrality of `A` or `mathcal B` from the stated hypotheses. The auxiliary-prime congruence which clears the preceding one-step vacuum scalar does not by itself clear these two-step formulas. Nor does the calculation exclude cancellation with higher neutral states in the full charged source. Other `C_d`, marked higher-grade observations, and fusion of more than two original insertions still require their own source-preserving control.

## Reproducible verification

The [retained verifier](../script/check-contact-circle-casimir.py) implements actual current modes `-1,0,1` on tensor-loop \(\mathfrak{sl}_2\) states and rewrites their negative modes to PBW form. It independently checks disjoint, shared-vertex and identical-edge fusion, the actual structure-constant Killing contraction, and the complete observed weighted edge sum. It covers levels `1,2,3` and cycle lengths `5,7`, retaining the nonunit inverse current metric. The factor-two bound and the alternating-minor formula (14a) are checked at both arithmetic primes using that original metric. The same [record](../output/contact-circle-casimir-check.json) verifies all four root moments, comparing direct cyclic multiplication and convolution to (21)–(28). These are exact algebra checks; no holomorphic VOA realization is claimed for the coefficient fixtures.

