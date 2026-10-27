# Exact ordinary reflected current traces and a quadratic trace congruence

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 6. The source remains read-only at `adaae4f7dae63e75d0921576afbdae399a83a47b`. This note evaluates the actual ordinary physical trace left in [Native physical-square placement](native-low-casimir-placement.md). The ordinary space is \(U_N=(V^{\otimes m})^{C_m}_N\), and its reflection is the original tensor permutation. It is not the permutation-twisted seed-vacuum line used by the low-return calculations.

The result is a closed character/current-trace formula for \(\operatorname{Tr}_{U_N}(r\,o(C_2))\), valid on every grade. A current contraction in this trace has an additional factor two at its original inverse-metric cost. A separate exact permutation-trace congruence can weaken the previous sufficient premise that \(o(C_2)\) itself be integral. Both improvements keep their explicit hypotheses; neither removes the other physical blocks, the fixed vacuum row or the secondary source.

## 1. Original data and the reflection cycle index

Retain \(m>\max(2n,3)\) prime, \(h=nm\), \(\epsilon=(-1)^h\), and the original scalar \(c\). Write \(d_s=\dim V_s\), \(D=d_n\), and use the unshifted seed character

\[
\chi(q)=\sum_{s\ge0}d_sq^s.
\tag{1}
\]

The original current form is \(\kappa(x,y)=x_1y=-B_V(x,y)\), with matrix \(G\) in the supplied current lattice. Let

\[
K_s(x,y)=\operatorname{Tr}_{V_s}x_0y_0,\qquad
\Lambda_s=\operatorname{Tr}(G^{-1}K_s),\qquad
\Lambda(q)=\sum_{s\ge0}\Lambda_sq^s.
\tag{2}
\]

In particular \(\Lambda_0=0\). These are actual seed trace forms on the indicated grades; no critical-grade identity is imposed at other grades. The finite coefficient of degree \(N\) below uses \(\Lambda_s\) only for \(s\le\lfloor N/2\rfloor\), which can exceed the original critical grade \(n\).

Put \(s_m=(m-1)/2\). The ordinary reflected character is

\[
\boxed{\alpha_N:=\operatorname{Tr}_{U_N}r
=[q^N]\chi(q)\chi(q^2)^{s_m}.}
\tag{3}
\]

To prove this, use the actual cyclic projector \(m^{-1}\sum_jg^j\). All \(rg^j\) are conjugate by powers of \(g\), since two is invertible modulo the odd cycle length. If an operator \(X\) commutes with \(g\), the same conjugation gives

\[
\operatorname{Tr}_{U_N}(rX)
=\frac1m\sum_j\operatorname{Tr}_{(V^{\otimes m})_N}(rg^jX)
=\operatorname{Tr}_{(V^{\otimes m})_N}(rX).
\tag{4}
\]

The last reflection has one fixed tensor slot and \(s_m\) transposed pairs, proving (3). The factor \(m^{-1}\) is an allowed unit, and it cancels in (4); no half-projector is used.

## 2. One exact reflected edge trace

For each half-distance \(a\), retain the original state

\[
K_a^{\rm edge}=\sum_{p\in\mathbb Z/m\mathbb Z}\sum_i
e_i^{(p)}e^{i\,(p+a)},
\tag{5}
\]

where the upper current is the \(B_V\)-dual, hence carries the minus sign relative to the \(\kappa\)-dual. The exact edge return is independent of \(a\):

\[
\boxed{
\operatorname{Tr}_{U_N}\bigl(r\,o(K_a^{\rm edge})\bigr)=-z_N,}
\tag{6}
\]

where

\[
\boxed{
\begin{aligned}
\mathcal Z_m(q)
&=\chi(q)\chi(q^2)^{s_m-1}
\left\{\Lambda(q^2)+2d_1\chi(q^2)A_{\rm odd}(q)\right\},\\
z_N&=[q^N]\mathcal Z_m(q),\qquad
A_{\rm odd}(q)=\sum_{k\ge1}\frac{kq^k}{1-q^{2k}}.
\end{aligned}}
\tag{7}
\]

All series are formal with finite coefficient extractions. In particular
\([q^j]A_{\rm odd}=\sigma_1(j)-\mathbf1_{2\mid j}\sigma_1(j/2)\) is integral.

For the proof, the zero mode of a two-slot current state is the complete sum \(\sum_k(e_i)_k^{(p)}(e^i)_{-k}^{(p+a)}\). A reflected tensor trace vanishes unless the two occupied slots belong to the same reflection transposition. Every other configuration contains a one-current trace, which is zero, including its zero mode. In the original orbit sum there is exactly one matched transposition: its initial slot solves \(2p=-a\pmod m\).

On that transposition the ordinary tensor-trace identity is

\[
\operatorname{Tr}_{V\otimes V}
\bigl(\operatorname{swap}(x_k\otimes y_{-k})q^{L_0\otimes1+1\otimes L_0}\bigr)
=q^k\operatorname{Tr}_V(x_ky_{-k}q^{2L_0}).
\tag{8}
\]

For \(k>0\), rectangular cyclicity and the actual current commutator give

\[
\operatorname{Tr}_V(x_ky_{-k}u^{L_0})
=\frac{k\kappa(x,y)}{1-u^k}\chi(u).
\tag{9}
\]

The bracket zero-mode trace is zero. For \(k<0\), the same expression is interpreted by \((1-u^{-a})^{-1}=-u^a/(1-u^a)\). At \(k=0\), keep the original trace form (2). Contracting (8) with the original \(B_V\)-dual gives \(-\Lambda(q^2)\) at zero and two equal negative contributions \(-d_1kq^k\chi(q^2)/(1-q^{2k})\) from the positive and negative modes. The remaining cycles contribute the prefactor in (7), proving (6). Thus neither the zero-mode part nor the nonzero-mode tail is omitted.

## 3. The complete ordinary \(C_2\) observation

The complete state from [Casimir vacuum arithmetic](casimir-vacuum-arithmetic.md) is

\[
C_2=\epsilon c\left\{\frac D{12}\omega_U
-\frac1{m^2}\sum_{a\in\mathscr D}\Psi(\zeta_m^a)K_a^{\rm edge}\right\}.
\tag{10}
\]

With \(b_\ell=\ell\sum_{j\ge1}d_{n-j\ell}\), set

\[
S_n=\sum_{\ell=1}^{n}b_\ell,
\qquad \sigma_m=\frac{D(m-1)}{24}+S_n.
\tag{11}
\]

The exact elementary root sum is
\(\sum_{a\in\mathscr D}\Psi(\zeta_m^a)=-m\sigma_m\).
It follows from \(\sum_{a\ne0}q(\zeta_m^a)=-(m^2-1)/12\) and root orthogonality for \(0<\ell<m\). Combining (3), (6) and (10) gives

\[
\boxed{
F_N^{\rm ref}:=\operatorname{Tr}_{U_N}(r\,o(C_2))
=\epsilon c\left\{\frac{DN}{12}\alpha_N
-\frac{\sigma_m}{m}z_N\right\}.}
\tag{12}
\]

This is an actual ordinary-grade observation. It has one original \(c\), no additional coevaluation and no norm estimate substituted for the value. At the physical grade \(N=h\), it computes the entire linear trace in the original low-input physical-square formula. The previously proved odd Ward identity also gives
\(\operatorname{Tr}_{U_N}(r\,o(C_3))=-F_N^{\rm ref}\), since the reflected trace of its anti-commuting odd operator vanishes.

## 4. A factor two in the observed current cost

Let \(\delta_{\rm cur}\ge0\) be the least exponent making \(H=\pi^{\delta_{\rm cur}}G^{-1}\) integral. Every \(K_s\) is symmetric integral, with even diagonal. Invariant adjunction gives \(x_0^\dagger=-x_0\) on each nondegenerate seed weight space \(V_s\), so \(\operatorname{Tr}_{V_s}x_0=0\) on every grade. Order closure makes its second elementary symmetric function integral, and the integer identity \(\operatorname{Tr}(x_0^2)=-2e_2(x_0)\) gives the even diagonal. Paired off-diagonal entries in the symmetric matrix contraction therefore prove

\[
\boxed{\pi^{\delta_{\rm cur}}\Lambda_s\in2R
\quad(s\ge0).}
\tag{13}
\]

Together with the explicit factor two in the nonzero-mode part of (7), this gives

\[
\boxed{z_N\in2\pi^{-\delta_{\rm cur}}R
\quad(N\ge0).}
\tag{14}
\]

This is an observed trace gain; it does not say that the edge operator itself has an extra factor two. The original magnetic scalar remains distinct from \(\delta_{\rm cur}\).

For a concrete dyadic consequence, put \(e=v_\pi(2)\), \(\delta=v_\pi(c)\), and assume \(D\ne0\). At \(N=h=nm\), (12)–(14) show

\[
\boxed{
v_\pi(F_h^{\rm ref})\ge
\min\left\{
\delta+v_\pi(D)+v_\pi(n)-2e,
\delta+v_\pi(\sigma_m)+e-\delta_{\rm cur}
\right\}.}
\tag{15}
\]

Zero terms are interpreted as having infinite valuation. If desired, the allowed prime choice \(m\equiv1\pmod{144}\) makes \(\sigma_m\in R\); the original costs are otherwise unchanged. With \(\eta_h\) from the physical-square formula, its complete linear term is exactly

\[
2\eta_h\epsilon cD F_h^{\rm ref}
=2\eta_hc^2D\left\{\frac{Dh}{12}\alpha_h
-\frac{\sigma_m}{m}z_h\right\}.
\tag{16}
\]

Since \(v_\pi(2\eta_h)=2e\), a sufficient condition for (16) to lie in \(4R\) is

\[
2\delta+2v_\pi(D)+v_\pi(n)\ge2e,
\qquad
2\delta+v_\pi(D)+v_\pi(\sigma_m)+e\ge\delta_{\rm cur}.
\tag{17}
\]

When \(D=0\), the entire linear term is zero. Conditions (15)–(17) are sufficient estimates of the full explicit scalar; cancellations in (12) can improve them. They are not assumed for every VOA or original order.

## 5. An integral trace-square congruence for the actual reflection

The canonical \(U_N\) lattice has the cyclic-orbit-sum basis inherited from the tensor basis of the original seed order. Reflection permutes these basis elements in one-cycles and two-cycles. Let \(M\) be an integral matrix on this lattice commuting with reflection. Then

\[
\boxed{\operatorname{Tr}(rM^2)-(\operatorname{Tr}(rM))^2\in2R.}
\tag{18}
\]

This remains valid over a ramified DVR; reduction to a field of characteristic two is not required. For a direct integral proof, denote the basis involution by \(\rho\). The summands of \(\operatorname{Tr}(rM^2)\) are
\(M_{\rho(i),j}M_{j,i}\). The map \((i,j)\mapsto(j,\rho(i))\) preserves this product because \(M\) commutes with \(r\). Its orbits have size four except for pairs of reflection-fixed indices; the off-diagonal fixed-index pairs have size two, and the one-element orbits are \(i=j=\rho(i)\). Thus the trace is congruent modulo \(2R\) to \(\sum_{i=\rho(i)}M_{ii}^2\). On the other hand \(\operatorname{Tr}(rM)\) is congruent to \(\sum_{i=\rho(i)}M_{ii}\), and squaring gives the same sum modulo \(2R\). This proves (18) without imposing any characteristic-two identity on a nonreduced coefficient ring.

Apply this to the actual \(A=o(C_2)|_{U_h}\), which commutes with reflection. If \(a\ge0\) is any actual exponent with \(\pi^aA\) integral, then

\[
\boxed{
\operatorname{Tr}_{U_h}(rA^2)
\in(F_h^{\rm ref})^2+2\pi^{-2a}R.}
\tag{19}
\]

Let \(w_h=v_\pi(\kappa_h)\), where
\(w_h=e\{1+v_2(h-1)+v_2(h-2)\}\ge2e\)
is the exact original quadratic coefficient valuation. The quadratic positive term in the low physical block consequently lies in \(4R\) provided

\[
\boxed{
w_h+2v_\pi(F_h^{\rm ref})\ge2e,
\qquad 2a\le w_h-e.}
\tag{20}
\]

In particular, if \(F_h^{\rm ref}\in R\), only the second condition remains. In an unramified dyadic DVR, \(h\equiv1,2\pmod4\) gives \(w_h\ge3\), so (20) permits \(a=1\). Thus the observed quadratic term can have the required factor four even when only \(2A\), rather than \(A\), has been shown integral. This is an allowance in a sufficient criterion, not a proof that the actual conductor always has that value.

An explicit available bound on \(a\) follows from (10). Let
\(\nu_\Psi=\min_{a\in\mathscr D}v_\pi\Psi(\zeta_m^a)\), retaining its actual value. Then, on the canonical physical grade,

\[
a\ge\max\left\{0,
v_\pi(12)-v_\pi(cDh),
\delta_{\rm cur}-\delta-\nu_\Psi\right\}
\tag{21}
\]

is sufficient. The current mode closure supplies the edge operator bound; it requires no new current-dual normalization. Formula (21) is only an upper bound for the needed clearing exponent, and direct cancellation in the complete operator may improve it. If \(V_1=0\), omit the current term and use the exact scalar stress operator.

## 6. Scope and retained verification

The useful new quantities are the actual coefficient series \(\mathcal Z_m\), the full ordinary trace (12), the factor-two estimate (14), and the conditional quadratic improvement (20). They address the scalar operators that really occur in the original physical-square low block. They neither change its vacuum augmentation \((cD)^2\), nor replace the higher-input blocks, the opposite physical placement, the exterior contribution or the secondary row. The complete weighted native-circle rows from the previous batch remain intact.

The [checker](../script/check-reflected-current-trace.py) evaluates the reflected edge trace directly in tensor affine-current PBW bases and compares it with (7), including nonzero current zero-mode traces. Independent exact permutation matrices check (18)–(20) with integral and fractionally cleared operators. The [record](../output/reflected-current-trace-check.json) separates these normalization checks from any holomorphic VOA claim. All computations use exact rational arithmetic.
