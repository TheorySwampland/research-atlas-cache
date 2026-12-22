# Native Ward placement in the original physical square

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 5. The source is read only at `TheorySwampland/lin-pei-divisibility@adaae4f7dae63e75d0921576afbdae399a83a47b`. This note uses the original [marked source tuple](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-paired-source-tuple.md), its [mode-state compiler](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-reflection-circle-source.md), and the [relative state kernels](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/circle-relative-state-witness.md).

**Result.** There is an actual one-dual native Ward correction for the first odd Casimir. It can be transported through the original higher-Zhu products by an explicit integer circle identity. In the specified original physical-square compiler, the entire block whose two input weights are at most three has a closed coefficient matrix. Its reflected physical trace reduces to a vacuum term, a weight-two linear term with coefficient divisible by four, and a weight-two quadratic term with coefficient divisible by four. No three-current component is discarded to obtain this reduction.

This calculation concerns the ordinary physical grades used in the complete marked square. It is distinct from the permutation-twisted seed-vacuum observations in the previous batch. The unreduced mixed and higher-input blocks, exterior source, canonical costs, and original first and secondary records remain. The coefficient gains below do not prove that the quantities multiplying them are integral.

## 1. A one-dual native correction

Retain $h=nm\ge5$, $N=2h$, $\epsilon=(-1)^h$, the original opposite top bases, and the same scalar $c$. Let

\[
C_d=\sum_i(cv^i)_{2h-d-1}u_i,
\qquad C_0=\epsilon cD\mathbf1,
\qquad C_1=0,
\qquad D=\dim V_n.
\tag{1}
\]

Each $C_d$ has one original dual insertion. The [actual odd-state identity](neutral-odd-source.md) supplies

\[
rC_2=C_2,\qquad C_3+rC_3=TC_2.
\]

Define the inhomogeneous actual states

\[
B=C_3+C_2,\qquad Z=(T+2)C_2.
\]

Then

\[
\boxed{B+rB=Z=C^{\rm phys}_0(C_2,\mathbf1).}
\tag{2}
\]

This is a literal native invariant-label vacuum circle. It uses one original dual, in contrast to the two-dual fused labels in the preceding coupled-tail witness. It uses no half of the primary $Q_3=2C_3-TC_2$.

For zero modes on every ordinary grade, $o(Ta)=-\operatorname{wt}(a)o(a)$. Write

\[
A=o(C_2),\qquad B_0=o(B).
\]

The exact operator relations are consequently

\[
\boxed{rAr=A,\qquad rB_0r=-B_0.}
\tag{3}
\]

The same equations hold after restriction to the original ordinary physical grade $U_h$. They use the actual reflection, not a rational eigenspace projector. If $M$ is any endomorphism on that finite grade, ordinary trace cyclicity gives

\[
\boxed{\operatorname{Tr}\bigl(r(B_0M+MB_0)\bigr)=0,
\qquad \operatorname{Tr}(rB_0^2)=0.}
\tag{4}
\]

The second equality follows from the first over the characteristic-zero coefficient field. It is an exact scalar identity; it does not cancel two in an integral state quotient. The state-level distinction is retained in Section 5.

## 2. Literal propagation through the original higher product

For any homogeneous neutral state $a$ of weight $d$, put $Z(a)=(T+d)a$, extended componentwise to inhomogeneous states. Use exactly the original higher-Zhu kernel

\[
a*_H b=\operatorname{Res}_z(1+z)^{d+H}S_H(z)Y(a,z)b,
\qquad
S_H(z)=\sum_{q=0}^H(-1)^q\binom{H+q}{q}z^{-H-q-1}.
\]

Define the integer

\[
k_H=(-1)^H(2H+1)\binom{2H}{H}.
\]

There are exact state identities

\[
\boxed{
\begin{aligned}
Z(a)*_H b&=k_H C_{H,0}(a,b),\\
b*_H Z(a)&=Z(b*_H a)-k_H C_{H,0}(b,a).
\end{aligned}}
\tag{5}
\]

Here $C_{H,0}(a,b)=\operatorname{Res}_z(1+z)^{d+H}z^{-2H-2}Y(a,z)b$, and every $Z$ on an inhomogeneous product uses its actual weight decomposition.

For the first line, integrate the derivative field $Y(Ta,z)=\partial_zY(a,z)$. After removing $(1+z)^{d+H}$, the kernel is

\[
-(H+1)S_H-(1+z)S_H'=k_H z^{-2H-2}.
\tag{6}
\]

All consecutive coefficients cancel, because
$(q+1)(-1)^{q+1}\binom{H+q+1}{q+1}=-(H+q+1)(-1)^q\binom{H+q}{q}$.
The last coefficient is $k_H$. For the second line, the derivation rule for $T$ and the weight of each mode output show that the difference from $Z(b*_H a)$ has kernel

\[
(1+z)^{\operatorname{wt}b+H}
\bigl[(H+1)S_H+(1+z)S_H'\bigr].
\]

This is the negative of (6), proving (5).

Both right sides are literal finite native-circle sums. The $Z$ of each homogeneous output is its vacuum circle. The higher circle has the unit transfer

\[
\boxed{
C_{H,0}(a,b)=\sum_{j=0}^{H}\binom Hj
C^{\rm phys}_{2H-j}(a,b).}
\tag{7}
\]

It is just the expansion of the extra numerator $(1+z)^H$. Thus (5) is not an assertion based only on a zero-mode test. It supplies the native circle inputs and their integer coefficients at the original higher-product slot.

No output weight exceeds $\operatorname{wt}a+\operatorname{wt}b+2H+1$, the bound for the product containing the Ward input itself. No coevaluation is added: when both original inputs carry one dual, every product, circle and fused Ward output in (5) has exactly the original two duals. A use in the canonical integral source still retains the actual costs of those supplied inputs and products.

## 3. The actual marked physical-square coefficients

Use the literal state representatives $\ell_{a,i}^{jk}=\epsilon\mathsf L_{a,i}(v^j,u_k)$ of the original mode compiler, and $s_{a,i}=\sum_j\ell_{a,i}^{jj}$. The physical state row is

\[
\mathsf Q_h(q)=\sum_{i=0}^{2h}s_{h,i}*_h s_{h,2h-i},
\qquad \mathsf Q_{2h}(q)=-s_{2h,0}*_{2h}s_{2h,0}.
\tag{8}
\]

The notation below projects the **two input labels** to their actual homogeneous weights. It is not a projection of the final higher-product output, whose weight can be much larger.

For $0\le d<h$, the exact weight-$d$ component is

\[
\boxed{
(c s_{h,i})_{[d]}
=\epsilon a_i^{(d)}C_d,
\qquad a_i^{(d)}=\binom{h+i-1}{2h-d-1},
\quad0\le i\le2h.}
\tag{9}
\]

The formula also gives zero at $i=0$. Indeed, the $i=0$ representative $v*_h u$ has no output below weight $h$. For $i>0$ the compiler is

\[
\mathbf1_{i\le h}D_{h,i}(u,v)
+\sum_{\ell=0}^{2h-1}\binom{h+i-1}{\ell}v_\ell u.
\]

The cross-level kernel has no output below weight $h+i$, so the displayed commutator is the only contribution to (9). The state $s_{2h,0}$ is a $D_{2h,h}$ return and has no output below $2h$. In particular the second placement in (8) contributes nothing to the block whose two input weights are at most three. No second-placement term has been deleted outside that block.

For any $d,e<h$, the complete ordered coefficient sum of this fixed compiler is

\[
\boxed{
\sum_{i=0}^{2h}a_i^{(d)}a_{2h-i}^{(e)}
=\binom{4h-1}{d+e}.}
\tag{10}
\]

To prove it, use the exact coefficient series

\[
\sum_{i\ge0}a_i^{(d)}t^i
=t^{h-d}(1-t)^{-(2h-d)}.
\]

The $t^{2h}$ coefficient of the product is (10). Thus the low-input coefficient matrix is a concrete Hankel matrix of the original physical-state presentation, not an arbitrary matrix model.

Put $M=4h-1$ and $k_j=\binom Mj$. Let $Q_{\le3}$ denote the original normalized $c^2\mathsf Q_h(q)$ block in which both input weights are at most three. Since $C_1=0$, equations (9)–(10) give the exact state identity

\[
\boxed{
\begin{aligned}
Q_{\le3}={}&C_0*_hC_0
+k_2(C_0*_hC_2+C_2*_hC_0)
+k_3(C_0*_hC_3+C_3*_hC_0)\\
&+k_4 C_2*_hC_2
+k_5(C_2*_hC_3+C_3*_hC_2)
+k_6 C_3*_hC_3.
\end{aligned}}
\tag{11}
\]

The sign $\epsilon$ from the two mode compilers cancels. All $C_d$ in (11) already include the prescribed $c$, so no further $c^2$ is multiplied into this formula. Its state weights are at most $2h+6$, within the original $10h$ bound of the first physical-square placement.

Equation (11) does not make this block invariant under replacing the original mode-state compiler with another legal one. The previous batch already exhibited such presentation dependence in the charged vacuum compiler. Here the original physical compiler is fixed explicitly, and all other input-weight blocks remain in its full source.

## 4. Reflected return and exact coefficient gains

Define

\[
\eta_h=k_2-k_3,
\qquad \kappa_h=k_4-2k_5+k_6,
\qquad \alpha_h=\operatorname{Tr}_{U_h}r.
\]

On $U_h$ the original higher product has the exact action
$o(a*_h b)=o(a)o(b)$. Substitute $o(C_3)=B_0-A$ and apply (4). The complete block (11) has the exact reflected return

\[
\boxed{
\operatorname{Tr}_{U_h}(r\,o(Q_{\le3}))
=(cD)^2\alpha_h
+2\eta_h\epsilon cD\operatorname{Tr}_{U_h}(rA)
+\kappa_h\operatorname{Tr}_{U_h}(rA^2).}
\tag{12}
\]

No abelian-current or unimodular-current-form assumption is used. In particular, (12) retains the complete nonabelian part of $C_3$ through (2); it is the reflection trace, rather than a deletion of that state, that removes its extra contribution.

The two coefficients factor as

\[
\boxed{
\begin{aligned}
\eta_h&=-\frac23(4h-1)(2h-1)(2h-3),\\
\kappa_h&=\frac2{45}(h-2)(h-1)(2h-1)(4h-1)(4h-3)(4h-15).
\end{aligned}}
\tag{13}
\]

They are integers by their binomial definitions. Their exact dyadic valuations are

\[
\boxed{
v_2(2\eta_h)=2,
\qquad v_2(\kappa_h)=1+v_2(h-1)+v_2(h-2)\ge2.}
\tag{14}
\]

Consequently, if the actual original-cleared operator $A$ preserves the specified canonical $U_h$ lattice, the two positive terms in (12) lie in $4R$ at two. More generally their precise tests are

\[
\begin{aligned}
v_2\!\left(2\eta_h\epsilon cD\operatorname{Tr}(rA)\right)&\ge2,\\
v_2\!\left(\kappa_h\operatorname{Tr}(rA^2)\right)&\ge2.
\end{aligned}
\tag{15}
\]

The exact coefficient valuations in (14) may be used in these tests. They do not establish the valuations of the actual traces. Integrality of the previously computed twisted-vacuum scalar $\ell_0(C_2)$ is not an integrality statement for $A$ on $U_h$.

For reference, $\kappa_h$ is a ternary unit exactly when $h\equiv0,4,8\pmod9$. This follows either from the integer binomial expression modulo three or directly from (13). The general exact ternary valuation is the sum of valuations of the six displayed factors minus two. No new auxiliary-prime congruence is imposed here.

The vacuum term in (12) is still $(cD)^2\alpha_h$. Its underlying physical state augmentation is $(cD)^2$, exactly as in the original paired tuple. The native correction has positive weight and has not removed this constant row.

## 5. A finite state/source comparison, with the dyadic residual retained

Define the explicit reduced state

\[
Q_{\rm red}=C_0*_hC_0
+\eta_h(C_0*_hC_2+C_2*_hC_0)
+\kappa_h C_2*_hC_2.
\]

For actual states $x,y$, let

\[
\mathscr K_h(x,y)=x*_h y-y*_h(rx).
\tag{16}
\]

This is the original reflected-trace commutator at physical grade $h$. Its reflected zero-mode trace is exactly zero on $U_h$, by ordinary matrix cyclicity and $o(rx)=r\,o(x)r$. No field mode is moved through an internal mark.

Write $k_6=2b_h+e_h$ with $b_h\in\mathbb Z$ and $e_h\in\{0,1\}$. Then (2) gives the literal finite state identity

\[
\boxed{
\begin{aligned}
Q_{\le3}-Q_{\rm red}={}&
k_3\mathscr K_h(B,C_0)
+(k_5-k_6)\mathscr K_h(B,C_2)
+b_h\mathscr K_h(B,B)\\
&+W_h+e_h B*_hB,\\
W_h={}&k_3C_0*_hZ+(k_5-k_6)C_2*_hZ+b_hB*_hZ.
\end{aligned}}
\tag{17}
\]

Each term of $W_h$ has the explicit native-circle witness (5)–(7). Its only extra operations are products of the original one-dual states and vacuum circles on their actual two-dual fused outputs. The maximal physical weight is $2h+6$, the bound already present in (11).

Moreover

\[
\boxed{v_2(k_6)=v_2(h-1),\qquad
e_h=0\text{ for odd }h,\quad e_h=1\text{ for even }h.}
\tag{18}
\]

For odd $h$, (17) is entirely an integer combination of the retained reflected-trace commutators and explicit native circles. For even $h$, the single actual $B*_hB$ residual stays. Its reflected trace is zero by (4), but its state is not removed by cancelling two in
$2B*_hB=\mathscr K_h(B,B)+B*_hZ$. At residue three that division is a unit operation; at residue two its distinction is material.

To place (17) in the complete marked tuple, append the displayed comparison as a column supported in the physical-state entry of the **already normalized** tuple $(c^2\mathsf Q(q),c^2q_C,c^2q_J,c^2q)$. Leave its latter three components and all original grade and matrix marks as supplied. This compares two physical-state representatives; it does not call the modified representative a new canonical $\mathcal T(q)$ with the same $q$. Its first record is the actual reflected trace of (17): each displayed reflected commutator, each complete higher-product Ward term in $W_h$, and the retained odd square have zero trace. Its secondary record is zero because the original paired input $q$ is unchanged. Thus the calculated records are

\[
\Delta\sigma_1=0,\qquad \Delta\sigma_2=0.
\tag{19}
\]

This supplies the requested placement of the one-dual Ward correction in an actual original physical-state slot, with its paired bookkeeping retained. It does not assert that every reflected-trace commutator, or the undivided residual in the even-$h$ case, is a native physical circle. Those are explicit remaining state/source terms, even though their specified reflected scalar is zero. A relation matrix restricted to native circles must retain them as separate outputs until an actual allowed witness is supplied.

Likewise, the individual ordinary native-circle columns in (7) need not have zero return on the higher physical grade $U_h$. Their original first rows must be evaluated and retained. Equations (5) and (17) prove cancellation for the complete weighted Ward combination, not a vanishing rule for each circle column separately.

## 6. What remains and what is checked

The full original tuple still contains the low/high and high/high input blocks, the opposite physical placement, every positive charged-level partner, the exterior terms, and the secondary record. The original scalar $c$ is not reinterpreted as a seed or current-form clearing. In particular (14) is a coefficient gain in a fully specified portion of the source; it is not a universal canonical integrality result.

The [checker](../script/check-native-low-casimir.py) verifies the Laurent-kernel telescoping and native transfer in (5)–(7), extracts (9) from the original star and cross-level kernels, checks the full sums (10)–(14), and tests (12) and the removal of an odd component against independent exact reflected matrix products. Its [record](../output/native-low-casimir-check.json) labels the matrix fixtures as algebraic checks, not holomorphic VOA realizations. The written proofs above are valid for the actual states and original finite grades.

The useful new data are the one-dual native correction (2), its literal propagation through the original higher-product slot (5), the actual Hankel coefficients (10), the complete low-input reflected return (12), and the finite source comparison (17) with its unchanged original records. The universal Lin–Pei target remains open.
