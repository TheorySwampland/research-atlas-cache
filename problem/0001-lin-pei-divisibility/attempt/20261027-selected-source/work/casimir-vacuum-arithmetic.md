# Exact weight-two Casimir arithmetic on the physical vacuum deck

Research date: 2026-10-27 (UTC). This continuation uses the read-only source `TheorySwampland/lin-pei-divisibility` at `adaae4f7dae63e75d0921576afbdae399a83a47b`, together with the [contracted neutral return](contracted-neutral-return.md) proved in the preceding continuation. The universal Lin–Pei proposition remains open. The new result here is the **complete** weight-two contracted neutral state, its exact canonical state cost, and an explicit physical-vacuum contraction in which the current Gram inverse cancels. A permitted congruence choice of the auxiliary prime makes this entire weight-two vacuum channel integral. Actual stress excursions show why that gain does not supply a bound for all return channels. The complete two-step weight-two family is compressed to two exact scalars; the companion [current fusion calculation](current-fusion-return.md) evaluates the remaining scalar in actual affine-current data.

## 1. Inputs, normalization, and what is already known

Retain the canonical fully coordinate-stable seed order `S`, its integral invariant form `B_V`, and the original one-dual scalar `c=pi^delta` over a characteristic-zero DVR `R` of residue characteristic `p=2` or `3`. The symbol `c` always denotes this original clearing scalar; the central charge of `V` is `24n`. No perfect seed pairing is assumed. An allowed unramified extension contains the required roots of unity.

Put

\[
n\ge1,\qquad m>\max(2n,3)\text{ prime},\qquad h=nm,\qquad
D=\dim V_n,\qquad d_1=\dim V_1,\qquad \epsilon=(-1)^h.
\tag{1}
\]

The physical vacuum deck has sector-one grades `h-n/m+j`, canonically the seed grades `V_{mj}`. Its lowest line is the seed vacuum. Write `ell_0(a)` for the scalar by which the zero mode of a neutral homogeneous state acts on this line.

Use the actual original top duals `u_i,v^i`, and define

\[
C_2=\sum_i(cv^i)_{2h-3}u_i\in U_2,
\qquad U=(V^{\otimes m})^{C_m}.
\tag{2}
\]

The relevant pinned dependencies are:

- [permutation-top-lattice.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/permutation-top-lattice.md): the canonical order and coordinate-stable twisted seed modules.
- [permutation-neutral-state-transpose.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/permutation-neutral-state-transpose.md), equation (19a): the actual original-coevaluation transpose, including all `L_1` corrections.
- [charged-low-neutral-return.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-low-neutral-return.md), equations (16)–(21): the entire physical weight-two multidegree decomposition and its exact root actions.
- [charged-current-trace.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-current-trace.md), equations (17)–(19): the critical current two-point trace identity, with its primary reference [Dong–Mason, equation (3.7)](https://arxiv.org/html/math/0201318#S3).

The modular weight-two constant-term argument and the current trace identity are inherited mathematical inputs, not new claims of this continuation. The new calculation combines them with the *actual canonical neutral transpose*, evaluates the entire resulting `C_2`, and distinguishes its state denominator from its observable vacuum return.

## 2. The complete one-slot component is stress

For every ordinary weight-two seed state `a`, the critical trace is

\[
\boxed{\operatorname{Tr}_{V_n}o(a)
=\frac D{12}B_V(\omega,a).}
\tag{3}
\]

Here is a direct reduction to the standard modular input. The seed is of strong CFT type, so `L_1V_1=0`. Over the fraction field, the state

\[
a-\frac12 T L_1a-\frac{B_V(\omega,a)}{12n}\omega
\tag{4}
\]

is primary of weight two: `L_1 T x=2x` for `x in V_1`, `L_2Ta=0` for a weight-one input, and `L_2 omega=12n 1`. Its one-point trace is a weakly holomorphic modular form of weight two for the full modular group, by the usual holomorphic VOA trace modularity. Every such form has zero Fourier constant. One proof views `f(tau)d tau` as a meromorphic differential on the compact modular curve: it has no poles in the upper half-plane, and its only possible residue is at the cusp. Equivalently it is `(q d j/dq) R(j)`, whose constant term is zero. The trace of the derivative term in (4) vanishes because `o(Tx)=-x_0` and every current zero mode has trace zero, by skew-adjointness for the nondegenerate invariant pairing on `V_n`. Finally `Tr_{V_n}L_0=nD`, giving (3). No integral meaning is assigned to the rational projections in (4).

For `Ja=sum_t a^{(t)}`, the pinned coordinate action is

\[
\rho_m(Ja)=\frac1m
\left(o(a)+\frac{1-m}{2}o(L_1a)
+\frac{m^2-1}{12}B_V(a,\omega)I\right).
\tag{5}
\]

Its trace on the original charged top `H=V_n` is therefore

\[
\operatorname{Tr}_H\rho_m(Ja)
=\frac{mD}{12}B_V(\omega,a).
\tag{6}
\]

The transpose of the *original* top coevaluation says

\[
B_U(C_2,x)=\epsilon c\,
\operatorname{Tr}_H\rho_m(e^{L_1}x).
\tag{7}
\]

For `x=Ja`, the extra current term has trace zero. Since `B_U(Ja,Jb)=mB_V(a,b)`, equations (6)–(7) prove

\[
\boxed{C_2^{\mathrm{one\ slot}}
=\epsilon c\,\frac D{12}\omega_U,
\qquad\omega_U=J\omega.}
\tag{8}
\]

Thus all one-slot nonconformal weight-two components cancel in the contracted state. This is stronger than computing only its projection onto the conformal line. The two-slot current components below remain and cannot be discarded.

## 3. All two-slot current components

Let `mathscr D` contain one representative of each nonzero residue modulo `r~−r` in `Z/mZ`. Write

\[
B_r(x,y)=\sum_t x^{(t)}y^{(t+r)},\qquad
K_r=\sum_a B_r(e_a,e^a),
\tag{9}
\]

where `e_a,e^a` are actual `B_V`-dual bases of `V_1`. Thus `K_r` contains exactly one current inverse Gram. The current form is

\[
x_1y=\kappa(x,y)\mathbf1,\qquad \kappa(x,y)=-B_V(x,y).
\tag{10}
\]

The pinned multidegree decomposition is an orthogonal direct sum

\[
U_2=JV_2\ \perp\ \bigoplus_{r\in\mathscr D}B_r(V_1,V_1),
\qquad
B_U(K_r,B_r(x,y))=mB_V(x,y).
\tag{11}
\]

It also splits the canonical order into the corresponding orbit-sum lattices. No factor `1/2` is used: `m` is odd, and each unordered two-slot orbit is represented once by a choice of `r modulo ±` with its two ordered seed inputs.

Put `d_s=dim V_s` and define the integers

\[
b_\ell=\ell\sum_{q=1}^{\lfloor n/\ell\rfloor}d_{n-q\ell},\qquad
S_n=\sum_{\ell=1}^n b_\ell
=\sum_{q=1}^n\sigma_1(q)d_{n-q}.
\tag{12}
\]

The critical current trace from the pinned input gives

\[
\operatorname{Tr}_{V_n}x_0y_0
=\frac{\kappa(x,y)}{12}(D-24S_n).
\tag{13}
\]

For positive `ell`, rectangular trace cyclicity and the current commutator give the equally exact identities

\[
\operatorname{Tr}_{V_n}x_{-\ell}y_\ell
=\operatorname{Tr}_{V_n}y_{-\ell}x_\ell
=\kappa(x,y)b_\ell.
\tag{14}
\]

Indeed, moving the first factor through the trace changes the trace space from `V_n` to `V_{n-ell}`. The commutator contributes `ell kappa(x,y)d_{n-ell}`; its current zero-mode term has zero trace. Iteration terminates below weight zero and gives (12).

Set

\[
q(z)=\frac{z}{(1-z)^2},\qquad
\Psi(z)=D\left(\frac1{12}+q(z)\right)
+\sum_{\ell=1}^n b_\ell(z^\ell+z^{-\ell}-2).
\tag{15}
\]

The rational function `Psi` is invariant under `z -> z^{-1}`. The exact two-slot root operator is

\[
\begin{aligned}
\mathsf T_z(x,y)={}&x_0y_0
+\sum_{\ell=1}^n\left(z^{-\ell}x_{-\ell}y_\ell
+z^\ell y_{-\ell}x_\ell\right)\\
&+\frac z{1-z}[x,y]_0+q(z)\kappa(x,y)I,
\qquad
\rho_m(B_r(x,y))=m^{-1}\mathsf T_{\zeta_m^r}(x,y).
\end{aligned}
\tag{16}
\]

Equations (13)–(14) yield `Tr_H T_z(x,y)=kappa(x,y)Psi(z)`. Every two-slot current state is primary of weight two, so no `L_1` term is lost in (7). Combining this trace with (10)–(11) proves the full state formula

\[
\boxed{
C_2=\epsilon c\left[
\frac D{12}\omega_U
-\frac1{m^2}\sum_{r\in\mathscr D}\Psi(\zeta_m^r)K_r
\right].}
\tag{17}
\]

The minus sign comes from `kappa=-B_V`; the two powers of `m` come respectively from the actual root action and the orbit Gram. Reversing the root convention has no effect, since `Psi(z^{-1})=Psi(z)` and `K_{-r}=K_r`. Formula (17) retains all of `C_2`, including its nonconformal two-slot components. When `V_1=0`, its second term is absent.

## 4. Exact state cost and a concrete circularity test

For a nonzero integral state `x`, let its content be the greatest integer `e` for which `x in pi^e S`. Define

\[
e_\omega=\max\{e:\omega\in\pi^eS_2\}.
\tag{18}
\]

Then

\[
\boxed{0\le e_\omega\le v_\pi(2).}
\tag{19}
\]

To prove this, set `a=pi^{-e_omega}omega`, primitive in `S_2`. The order is mode-closed and

\[
a_1a=2\pi^{-e_\omega}a.
\tag{20}
\]

Primitivity forces the scalar on the right to lie in `R`. In particular, the conformal vector is automatically primitive in residue characteristic three. This uses the actual multiplication, not an assumption about the Gram determinant.

Let `delta_cur` be the least nonnegative exponent clearing the current coevaluation in `S_1 tensor S_1`; equivalently it is the maximal pole of the inverse current Gram. The exact signed state loss of (17), relative to the canonical order `L=(S^{tensor m})^{C_m}`, is

\[
\boxed{
\gamma_2=
\max\left\{
v_\pi(12)-\delta-v_\pi(D)-e_\omega,
\ \delta_{\rm cur}-\delta-
\min_{r\in\mathscr D}v_\pi(\Psi(\zeta_m^r))
\right\}.}
\tag{21}
\]

Omit the second entry when `V_1=0`, and omit zero components using valuation `+infinity`. Here a signed loss means the least integer `g` such that `C_2 in pi^{-g}L_2`; a nonnegative denominator cost is `max(0,gamma_2)`. Formula (21) is exact because the tensor multidegrees in (11) are integral direct summands, and each `K_r` has the same coefficient content as the current inverse Gram. There is no cancellation between different summands of (11).

Consequently, the previous all-state sufficient condition `gamma<=0` already forces

\[
v_\pi(cD)\ge v_\pi(12)-e_\omega.
\tag{22}
\]

At `p=3`, with the original `c` a unit, this requires `3|D`; when `3` does not divide `n`, that is precisely the missing ternary divisibility. At `p=2`, a primitive conformal vector and unit `c` require `4|D`, again the full dyadic target when `n` is odd. If the conformal vector has nonzero dyadic content, keep the exact bound (22); it is not legitimate to silently replace it by primitivity.

There is also an operator-level version which avoids any content discussion. If `V_1=0`, then on the original charged top `H`, equation (17) gives

\[
\boxed{o(C_2)|_H=\epsilon c\,\frac{mnD}{12}I.}
\tag{23}
\]

For unit `c`, integrality of this operator is exactly the target local divisibility, since `m` is a unit. Thus it cannot be taken as an automatic intermediate arithmetic fact without proving the desired divisibility. This is a precise dependence statement, not a counterexample to the conjecture or an impossibility theorem for the complete source.

## 5. Full physical-vacuum contraction and cancellation of the current dual

On the physical vacuum line the conformal zero mode is `h-n/m`. Hence

\[
\ell_0(C_2^{\mathrm{one\ slot}})
=\epsilon c\,\frac{nD(m^2-1)}{12m}.
\tag{24}
\]

Because every prime `m>3` satisfies `24|(m^2-1)`, this stress contribution is automatically integral at two and three; it even carries a factor of two before any contribution from `c,n,D`. The denominator visible in the state (8) has disappeared from this specific observed channel.

For the current part, apply the same root operator (16) to the *seed vacuum*, not to `V_n`. All mode terms vanish except the central rational tail. Since `sum_a kappa(e_a,e^a)=-d_1`,

\[
\ell_0(K_r)=-\frac{d_1}{m}q(\zeta_m^r).
\tag{25}
\]

The entire current inverse Gram has cancelled in this scalar. Combining (17), (24), and (25) gives

\[
\ell_0(C_2)=\epsilon c\left[
\frac{nD(m^2-1)}{12m}
+\frac{d_1}{m^3}\sum_{r\in\mathscr D}
\Psi(\zeta_m^r)q(\zeta_m^r)\right].
\tag{26}
\]

The relevant finite root sums are

\[
\begin{aligned}
\sum_{r\in\mathscr D}q(\zeta_m^r)&=-\frac{m^2-1}{24},\\
\sum_{r\in\mathscr D}q(\zeta_m^r)^2
&=\frac{(m^2-1)(m^2+11)}{1440},\\
\sum_{r\in\mathscr D}q(\zeta_m^r)
(\zeta_m^{r\ell}+\zeta_m^{-r\ell}-2)
&=\frac{\ell(m-\ell)}2\quad(1\le\ell\le n<m/2).
\end{aligned}
\tag{27}
\]

For completeness, `sum_{r=0}^{m-1}q(z zeta_m^r)=m^2q(z^m)` follows by expanding `q(z)=sum_{k>=1}kz^k`. Substitute `z=e^x`, subtract the `r=0` term, and use

\[
q(e^x)=x^{-2}-\frac1{12}+\frac{x^2}{240}+O(x^4),
\qquad
(z\partial_z)^2q=q+6q^2.
\tag{28}
\]

The constant and quadratic coefficients give the first two full root sums; divide by two because `q(z)=q(z^{-1})`. For the third identity,

\[
q(z)(z^\ell+z^{-\ell}-2)
=z^{1-\ell}(1+z+\cdots+z^{\ell-1})^2.
\tag{29}
\]

The constant coefficient is `ell`, its value at one is `ell^2`, and every exponent has absolute value below `m`; summing over the nonidentity `m`th roots gives `m ell-ell^2`. This is a polynomial identity, with no evaluation of a divergent series at a root of unity.

We obtain the explicit full scalar

\[
\boxed{
\begin{aligned}
\ell_0(C_2)=\epsilon c\bigg[
&\frac{nD(m^2-1)}{12m}
+\frac{d_1D(m^2-1)(m^2+6)}{1440m^3}\\
&+\frac{d_1}{2m^3}
\sum_{\ell=1}^n\ell(m-\ell)b_\ell
\bigg].
\end{aligned}}
\tag{30}
\]

The first and third terms are automatically integral at two and three: `24|(m^2-1)` for the first, while `ell(m-ell)` is even for odd `m`. At either arithmetic prime `m^2+6`, `m`, and `5` are units. It follows that the *exact* integrality condition for the full vacuum scalar is

\[
\boxed{\ell_0(C_2)\in R
\quad\Longleftrightarrow\quad
c\,d_1D(m^2-1)\in288R.}
\tag{31}
\]

The equivalence also covers `V_1=0`, when its right side is automatic. It asserts integrality, not an exact positive valuation: once the middle term is integral, cancellation with the other terms can increase the scalar valuation.

### An automatic finite-channel gain from the permitted auxiliary prime

The source only requires `m` prime and `m>max(2n,3)`. If it is additionally chosen with

\[
m\equiv1\text{ or }-1\pmod{144},
\tag{32}
\]

then `v_2(m^2-1)>=5` and `v_3(m^2-1)>=2`. Thus `288|(m^2-1)`, and (31) holds for every `D,d_1` and the original integral scalar `c`. Arbitrarily large primes in either of these coprime residue classes exist by Dirichlet's theorem. This choice is compatible with the source's unrestricted auxiliary-prime premise; if a subsequent construction imposes additional restrictions, compatibility must be retained explicitly.

Therefore **the entire actual `C_2` vacuum zero-mode channel, with every current component included, is integral for this permissible auxiliary-prime choice, without assuming the Lin–Pei divisibility**. This is a genuine observable improvement over the state bound (21). It concerns one finite channel and does not imply that `C_2` is an integral state or that all its return modes preserve the canonical lattices.

## 6. Actual stress excursions retain an arithmetic obstruction

Let `ell>=1`, and go from the physical vacuum to its sector-one grade `ell`, namely the seed grade `m ell`, and back. For nonzero integral mode index,

\[
L_r^{\mathrm{tw}}=m^{-1}L^V_{mr}.
\tag{33}
\]

Thus the two one-slot stress modes from (8) have the returned scalar

\[
\begin{aligned}
Q_\ell
&=\left(\frac{cD}{12m}\right)^2
\langle\mathbf1^*,L^V_{m\ell}L^V_{-m\ell}\mathbf1\rangle\\
&=\boxed{\frac{n(cD)^2}{72m}\,
\ell(m^2\ell^2-1).}
\end{aligned}
\tag{34}
\]

This uses the actual Virasoro commutator at central charge `24n`:
`L_k L_{-k}1=2n(k^3-k)1`. The two occurrences of the original scalar are exactly `c^2`; no extra clearing or dual tensor has been inserted. If `V_1=0`, these are full `C_2` modes. In general (34) is the stress–stress part of the complete two-mode return, whose mixed and current terms must still be retained.

For every odd `m` prime to three,

\[
\min_{\ell\ge1}v_2\bigl(\ell(m^2\ell^2-1)\bigr)=1,
\qquad
\min_{\ell\ge1}v_3\bigl(\ell(m^2\ell^2-1)\bigr)=1.
\tag{35}
\]

For the first assertion, even `ell` contributes at least one factor of two and has an odd second factor; `ell=2` attains one. Odd `ell` instead gives `m^2ell^2-1` divisible by eight. For the second, an `ell` divisible by three contributes its own factor of three, with a unit second factor; `ell=3` attains one. If `3` does not divide `ell`, the second factor is divisible by three. Consequently,

\[
\boxed{
\begin{array}{ll}
Q_\ell\in R\text{ for every }\ell\ge1
&\Longleftrightarrow\ n(cD)^2\in4R,\qquad p=2,\\[2mm]
Q_\ell\in R\text{ for every }\ell\ge1
&\Longleftrightarrow\ n(cD)^2\in3R,\qquad p=3.
\end{array}}
\tag{36}
\]

These ideal conditions are valid in a ramified DVR as written; equivalently use `v_pi(4)` and `v_pi(3)` rather than normalizing `v_pi(p)=1`. The same necessity already occurs in any finite return window containing `ell=2,3`, including the previous `22h+1` window. Choosing `m` closer to `±1` in the arithmetic topology does not improve these minima.

When `c` is a unit, `3` does not divide `n`, and `V_1=0`, integrality of all these actual full `C_2` excursions already requires `3|D`. The condition is precisely the conjectural ternary factor in that case. At two it requires `4|nD^2`, which is weaker than `4|nD` for odd `n`; the distinction is retained. This proves that the automatic direct-vacuum gain in Section 5 cannot be promoted to an automatic bound for every neutral return merely by changing the auxiliary prime.

## 7. Every complete weight-two excursion depends on two scalars

The full state (17) is quasiprimary. Write

\[
\mathcal A=\ell_0\bigl((C_2)_1C_2\bigr),\qquad
\mathcal B=B_U(C_2,C_2).
\tag{37}
\]

For the *entire* `C_2`, including all stress–current and current–current terms, define

\[
\mathcal Q_\ell=
\langle\mathbf1^*,(C_2)_{\ell+1}(C_2)_{1-\ell}\mathbf1\rangle,
\qquad \ell\ge1.
\tag{38}
\]

These are the actual positive-return and negative-creation modes on the physical vacuum deck. Then

\[
\boxed{\mathcal Q_\ell
=\ell\mathcal A+\binom{\ell+1}{3}\mathcal B.}
\tag{39}
\]

This is an exact VOA identity. For any quasiprimary weight-two state `a`, self-skew symmetry and the vacuum grading imply

\[
a_2a=0,\qquad a_0a=\frac12 T(a_1a),\qquad
a_3a=B_U(a,a)\mathbf1.
\tag{40}
\]

The last equality uses the invariant adjoint of a quasiprimary weight-two state, with its positive sign. In the mode commutator

\[
[a_{\ell+1},a_{1-\ell}]
=\sum_{i=0}^3\binom{\ell+1}{i}(a_i a)_{2-i},
\tag{41}
\]

the `i=0` contribution equals `−(a_1a)_1`, since `(Tb)_2=−2b_1`. The `i=1` contribution is `(ell+1)(a_1a)_1`, and the `i=3` term is the displayed central scalar. The positive mode kills the physical lowest vector, so the commutator gives (39). No unitarity or adjoint relation between two charged sectors is needed.

As a consequence, the infinite family of complete `C_2` excursions has the exact finite integrality test

\[
\boxed{\mathcal Q_\ell\in R\ (\ell\ge1)
\quad\Longleftrightarrow\quad
\mathcal A,\mathcal B\in R
\quad\Longleftrightarrow\quad
\mathcal Q_1,\mathcal Q_2\in R.}
\tag{42}
\]

Indeed `mathcal Q_1=mathcal A`, `mathcal Q_2=2mathcal A+mathcal B`, and every binomial coefficient in (39) is integral. The full coefficient-weighted sum of any finite family also stays intact:

\[
\sum_\ell z_\ell\mathcal Q_\ell
=\left(\sum_\ell\ell z_\ell\right)\mathcal A
+\left(\sum_\ell\binom{\ell+1}{3}z_\ell\right)\mathcal B.
\tag{43}
\]

This permits genuine cancellation among complete excursion channels; taking their individual worst valuation beforehand is unnecessary.

### The full norm contains no inverse current Gram

The actual multidegree Gram factors give

\[
B_U(K_r,K_s)=m d_1\delta_{rs},\qquad
B_U(\omega_U,\omega_U)=12nm.
\tag{44}
\]

Consequently,

\[
\boxed{\mathcal B
=c^2\left[\frac{nmD^2}{12}
+\frac{d_1}{m^3}\sum_{r\in\mathscr D}\Psi(\zeta_m^r)^2\right].}
\tag{45}
\]

Both the original top contraction and the remaining current inverse Gram have cancelled in this full norm. Only the prescribed `c^2` occurs. To eliminate the roots as well, put

\[
S=\sum_{\ell=1}^n b_\ell,\qquad
T=\sum_{\ell=1}^n\ell(m-\ell)b_\ell,\qquad
W=\sum_{\ell=1}^n b_\ell^2.
\tag{46}
\]

Then

\[
\boxed{
\sum_{r\in\mathscr D}\Psi(\zeta_m^r)^2
=\frac{D^2(m^4+5m-6)}{1440}
+D\left(T-\frac{mS}{6}\right)
+m(2S^2+W).}
\tag{47}
\]

For the derivation, write `f_ell(z)=z^ell+z^{-ell}−2`. In addition to (27), use

\[
\begin{aligned}
\sum_{r\in\mathscr D}(1/12+q_r)^2
&=(m^4+5m-6)/1440,\\
\sum_{r\in\mathscr D}(1/12+q_r)f_\ell(\zeta_m^r)
&=\ell(m-\ell)/2-m/12,\\
\sum_{r\in\mathscr D}f_\ell(\zeta_m^r)f_k(\zeta_m^r)
&=m(2+\delta_{\ell k}).
\end{aligned}
\tag{48}
\]

The last equality uses `ell+k<=2n<m`, so no additional cyclic zero exponent occurs. Expanding the square in (15) gives exactly the cross term `D(T−mS/6)` in (47).

Thus `mathcal B` is now determined by `n,m` and the seed dimensions through grade `n`. The companion [current-fusion-return.md](current-fusion-return.md) evaluates `mathcal A` completely by the actual affine-current weight-two product, including its stress–current and current–current terms. Besides the same character coefficients and finite root sums, its only additional parameter is

\[
\Xi=\operatorname{Tr}_{V_1}(\kappa^{-1}\operatorname{Kill}_{V_1}),
\tag{49}
\]

the actual contraction of the current Killing form with the current form. This is neither an arbitrary matrix parameter nor unspecified higher OPE data. The five terms of that complete scalar must be added before valuation; no extra current clearing scalar is absorbed into `c`. No integrality of `mathcal A` or `mathcal B` is inferred from the compression alone. When `V_1=0`, (39) and (45) reduce exactly to the stress formula (34).

## 8. Consequence for the complete original source

The preceding continuation reconstructs each paired charged return from a finite set of the actual neutral modes of `C_d`, and retains the full original four-field coefficient tensor before valuation. Formula (17) makes its weight-two inputs explicit; formulas (30)–(32) provide an actual integral observed channel, while (34)–(36) describe an actual surviving family of two-step stress returns.

Neither a denominator in one multidegree component nor a denominator in one entry `Q_ell` is by itself a denominator of the complete `c^2 ell_0(F_h-X_h)`. The source can cancel between its contracted channels, and with higher `C_d`. The complete coefficient tensor and all singular corrections must remain in the final Smith pairing. Conversely, replacing all those channels by the direct scalar (30) would lose the excursions (34) and cannot prove a uniform return bound.

For its complete weight-two two-step subfamily, equation (43) reduces that coefficient-weighted combination to two moments multiplying `mathcal A,mathcal B`; the full norm moment has the explicit dimension formula (45)–(47). The higher-Casimir and mixed-weight entries must still be retained. No universal nonpositive value of the state cost `gamma`, and no universal integrality of the entire original four-field scalar, is claimed here.

## Reproducible verification

The retained [batch verifier](../script/check-contact-circle-casimir.py) uses exact rational arithmetic in the cyclic algebra at primes `m=5,7,11,13,17`. It independently compares the full root moments with their rational formulas, including the complete convolution evaluated by a separate discrete Fourier expression. Its [record](../output/contact-circle-casimir-check.json) also contains 1,360 comparisons of the full vacuum scalar with (31), including the permitted congruence primes `431,433`, and the exact stress-excursion minima and two-scalar specialization. Deleting the regular current sum is detected. The dimension vectors are explicitly algebra fixtures, not asserted VOA characters; the proof of the universal identities is the calculation above.

