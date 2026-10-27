# Integral reflection reduction of the complete Casimir block below h

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 6. The original source remains read-only at `adaae4f7dae63e75d0921576afbdae399a83a47b`. This extends [Native physical-square placement](native-low-casimir-placement.md) from the two input weights two and three to the entire original block with both input weights below \(h\). It uses the original physical compiler, original scalar \(c\), and ordinary reflected trace on \(U_h\).

**Result.** There is an integral, triangular reflection reduction of every Casimir coefficient, with literal one-dual native vacuum-circle errors. Every such Hasse error propagates through the original higher-Zhu product by explicit integer kernels. This yields a finite state comparison for the full block below \(h\), including its undivided odd-square residues and its original source records. It also shows a concrete limitation of the preceding factor-four observation: for every odd \(h\ge5\) with \((h-1)/2\) not a power of two, the full reduced coefficient of the fourth-weight even coordinate is odd. This is an actual coefficient obstruction to that extension of the argument, not a VOA counterexample or a claim that the evaluated full source is odd.

## 1. The exact integral reflection transform

Retain
\[
C_d=\sum_i(cv^i)_{2h-d-1}u_i,\quad
C_0=(-1)^hcD\mathbf1,\quad C_1=0,\qquad A_d=o(C_d)|_{U_h}.
\tag{1}
\]
Every \(C_d\) contains one original dual. The actual all-weight state identity is
\(rC(t)=e^{tT}C(-t)\). Since a state \(a\) of weight \(k\) satisfies
\(o(T^{[j]}a)=(-1)^j\binom{k+j-1}{j}o(a)\), this gives
\[
rA_dr=(-1)^d\sum_{k=1}^d\binom{d-1}{k-1}A_k\quad(d>0),
\qquad rA_0r=A_0.
\tag{2}
\]
Equivalently, if \(A(t)=\sum_{d\ge0}A_dt^d\), then
\[
rA(t)r=A\!\left(-\frac{t}{1+t}\right).
\tag{3}
\]

Introduce the invariant coordinate \(u=t^2/(1+t)\). The identity \(t^2=u(1+t)\) gives a unique integral formal decomposition
\[
A(t)=E(u)+tO(u),\qquad E(u)=\sum_{j\ge0}E_ju^j,\quad O(u)=\sum_{j\ge0}O_ju^j.
\tag{4}
\]
Its coefficients are explicit:
\[
\boxed{
\begin{aligned}
E_0&=A_0,\quad O_0=A_1=0,\\
E_j&=\sum_{d=j+1}^{2j}\binom{j-1}{d-j-1}A_d,\qquad j\ge1,\\
O_j&=\sum_{d=j+1}^{2j+1}\binom j{d-j-1}A_d,\qquad j\ge1.
\end{aligned}}
\tag{5}
\]
These formulas follow by reducing powers of \(t\) using its quadratic relation, or by comparing coefficients in (4). Because each new coordinate has leading coefficient one on \(A_{2j}\) or \(A_{2j+1}\), the interleaved transformation is triangular and unimodular on every finite prefix. It does not halve a reflection eigenspace.

Under the involution in (3), \(u\) is fixed and \(t\) goes to \(u-t\). Consequently
\[
\boxed{rO_jr=-O_j,\qquad rE_jr=E_j+O_{j-1}\quad(j\ge1).}
\tag{6}
\]
Thus the \(E_j\) are not generally reflection-even operators; their transformation is stated exactly. Define actual inhomogeneous states \(\mathsf E_j,\mathsf O_j\) by the same integer combinations of \(C_d\). They still carry exactly one original \(c\), and their highest weights are \(2j\) and \(2j+1\).

The inverse coefficient arrays are
\[
\alpha_{d,j}=(-1)^d\binom{d-j-1}{j-1}\quad(d\ge2j),\qquad
\beta_{d,j}=(-1)^{d-1}\binom{d-j-2}{j-1}\quad(d\ge2j+1),
\tag{7}
\]
zero outside those ranges, with \(\alpha_{d,0}=\mathbf1_{d=0}\). Thus
\(C_d=\sum_j\alpha_{d,j}\mathsf E_j+\sum_j\beta_{d,j}\mathsf O_j\) as an exact state identity, not merely after taking zero modes.

## 2. Literal native errors for the state reflection

For any homogeneous original state \(a\) of positive weight \(k\), put
\[
V_{k,j}(a)=T^{[j]}a-(-1)^j\binom{k+j-1}{j}a,\qquad V_{k,0}(a)=0.
\tag{8}
\]
For a weight-zero vacuum output, extend the definition by \(V_{0,j}(\lambda\mathbf1)=0\); zero output states contribute nothing. This is a full native vacuum-circle sum with integer coefficients:
\[
\boxed{V_{k,j}(a)=\sum_{s=0}^{j-1}
(-1)^{j-1-s}\binom{k+j-s-2}{j-1-s}
C_s^{\rm phys}(a,\mathbf1).}
\tag{9}
\]
Indeed the generating full-circle identity is
\((1+t)^k\sum_jt^jT^{[j]}a=a+t\sum_st^s C_s^{\rm phys}(a,\mathbf1)\); multiply by its integral inverse series. This proves (9) without dividing a translation relation.

For \(d>0\), the exact difference between state reflection and (2) is
\[
R_d:=rC_d-(-1)^d\sum_{k=1}^d\binom{d-1}{k-1}C_k
=\sum_{k=1}^{d-1}(-1)^kV_{k,d-k}(C_k).
\tag{10}
\]
The absent vacuum derivative and \(C_1=0\) cause no added term. Combining (10) with (5) gives the literal native errors
\[
\boxed{
\begin{aligned}
Z_j&:=r\mathsf O_j+\mathsf O_j
=\sum_{d=j+1}^{2j+1}\binom j{d-j-1}R_d,\\
r\mathsf E_j-\mathsf E_j-\mathsf O_{j-1}
&=\sum_{d=j+1}^{2j}\binom{j-1}{d-j-1}R_d.
\end{aligned}}
\tag{11}
\]
All errors are finite one-dual vacuum-circle combinations, with no weight above the original coordinate. For \(j=1\), this specializes to \(\mathsf O_1=C_2+C_3\), \(Z_1=(T+2)C_2\), exactly the preceding result.

## 3. Every Hasse error propagates through the original product

Keep the original higher-Zhu kernel
\[
P_{H,d}(z)=(1+z)^{d+H}S_H(z),\qquad
S_H(z)=\sum_{q=0}^H(-1)^q\binom{H+q}{q}z^{-H-q-1},
\]
and let \(\partial^{[i]}=\partial_z^i/i!\). For integers \(k,j\ge1\), define
\[
\begin{aligned}
L_{H,k,j}(z)&=(-1)^j\sum_{i=0}^j\binom{k+j+H}{j-i}
(1+z)^i\partial^{[i]}S_H(z)
-(-1)^j\binom{k+j-1}{j}S_H(z),\\
R_{H,k,j}(z)&=\sum_{i=0}^j\binom{H-k+1}{j-i}
(1+z)^i\partial^{[i]}S_H(z)
-(-1)^j\binom{k+j-1}{j}S_H(z).
\end{aligned}
\tag{12}
\]
Generalized binomials here have integer upper entries and are integers. Both Laurent kernels have integer coefficients and are supported in the permitted range
\[
L_{H,k,j},R_{H,k,j}\in
\bigoplus_{s=0}^{j-1}\mathbb Z z^{-2H-2-s}.
\tag{13}
\]
To see the upper support bound, expand at infinity:
\(S_H(z)=(1+z)^{-H-1}+O(z^{-2H-2})\).
For the untruncated first term, each difference in (12) is zero. The left identity follows by differentiating \((1+z)^{k+j-1}\); the right follows by the affine change \(z\mapsto z+t(1+z)\). Differentiation multiplied by \((1+z)^i\) preserves the error order. The lowest possible power is \(-2H-j-1\), proving (13).

Write \(L_{H,k,j}=\sum_s\lambda_s z^{-2H-2-s}\) and \(R_{H,k,j}=\sum_s\rho_s z^{-2H-2-s}\). For states \(a,b\) of weights \(k,d\), integration by parts gives the literal left identity
\[
\boxed{V_{k,j}(a)*_H b=\sum_{s=0}^{j-1}\lambda_s C_{H,s}(a,b).}
\tag{14}
\]
For the right product write \(P_{H,d}(z)=\sum_ep_ez^e\). The full identity is
\[
\boxed{
\begin{aligned}
b*_H V_{k,j}(a)={}&
\sum_{i=0}^{j}\sum_e p_e\binom ei
V_{d+k-e+i-1,j-i}(b_{e-i}a)\\
&+\sum_{s=0}^{j-1}\rho_s C_{H,s}(b,a).
\end{aligned}}
\tag{15}
\]
It follows by expanding
\(Y(b,z)e^{tT}a=e^{tT}Y(b,z-t)a\), integrating each divided derivative, and retaining the vacuum-circle error (8) on each actual output. The remaining scalar kernel is
\[
[t^j](1+t)^{-(d+k-1)}P_{H,d}((1+t)z+t)
-(-1)^j\binom{k+j-1}{j}P_{H,d}(z),
\]
which factors as \((1+z)^{d+H}R_{H,k,j}(z)\). No denominator is introduced. Finally every higher circle has the original integer native transfer
\[
C_{H,s}(a,b)=\sum_{v=0}^H\binom Hv C^{\rm phys}_{2H+s-v}(a,b).
\tag{16}
\]
Equations (9), (14)–(16) give a finite native witness for every product containing an error in (11). Their largest output weight is \(d+k+j+2H\), exactly the bound of the original product with that Hasse input. The actual input, output and original-dual costs must still be retained. The individual native-circle columns in these sums need not have zero return on \(U_H\); the complete weighted combination does.

## 4. The entire original block below h

Let \(K=h-1\), \(M=4h-1\), and retain the whole original normalized physical-state block
\[
Q_{<h}=\sum_{d,e=0}^{h-1}\binom M{d+e}C_d*_hC_e.
\tag{17}
\]
This is an actual part of \(c^2\mathsf Q_h(q)\): the coefficient follows from the unchanged original compiler and its complete sum over the original index \(i\). No extra \(c^2\) is multiplied into (17). The opposite placement has no block with both input weights below \(h\), since its inputs begin at weight \(2h\). Every other block of both placements remains.

Let \(J=\lfloor(h-1)/2\rfloor\). The integer basis (7) gives a symmetric coefficient matrix on the actual states \(\mathsf E_i,\mathsf O_j\). Its even-coordinate submatrix is explicitly
\[
\boxed{L_{ij}^{(h)}=
\sum_{d,e=0}^{h-1}\binom M{d+e}\alpha_{d,i}\alpha_{e,j},
\qquad 0\le i,j\le J.}
\tag{18}
\]
Because each \(O_j\) anticommutes with reflection, its symmetrized product with any operator has zero reflected trace, and its square has zero reflected trace over the characteristic-zero coefficient field. Hence the **entire** block (17) obeys
\[
\boxed{
\operatorname{Tr}_{U_h}(r\,o(Q_{<h}))
=\sum_{i,j=0}^{J}L_{ij}^{(h)}\operatorname{Tr}_{U_h}(rE_iE_j).}
\tag{19}
\]
The ordered double sum is intentional: the \(E_i\) need not commute with reflection or with one another. The vacuum row is \(L_{00}=1\), \(E_0=(-1)^hcD\,I\), so its term remains \((cD)^2\operatorname{Tr}_{U_h}r\).

There is a closed finite boundary formula for all entries of (18). For \(i\ge1\), set
\[
P_{h,i}(t)=\sum_{v=0}^{i-1}\binom{h-i-1}{i-1-v}(-t)^v(1+t)^{i-1-v},
\quad P_{h,i}(t)=\sum_a p_{i,a}t^a.
\tag{20}
\]
Then
\(\sum_{d<h}\alpha_{d,i}t^d=
[t^{2i}-(-1)^ht^hP_{h,i}(t)]/(1+t)^i\).
For \(i,j>0\), writing \(s=i+j\), this gives
\[
\boxed{
\begin{aligned}
L_{ij}^{(h)}={}&\binom{M-s}{s}
-(-1)^h\sum_a p_{i,a}\binom{M-s}{h+j-i+a}
-(-1)^h\sum_b p_{j,b}\binom{M-s}{h+i-j+b}\\
&+\sum_{a,b}p_{i,a}p_{j,b}\binom{M-s}{2h+a+b-s},\\
L_{0i}^{(h)}={}&\binom{M-i}{i}
-(-1)^h\sum_a p_{i,a}\binom{M-i}{h+a-i}.
\end{aligned}}
\tag{21}
\]
The proof is the elementary coefficient functional, for the occurring nonnegative integers with \(M\ge b\),
\(\sum_r\binom Mr[t^r]t^a/(1+t)^b=\binom{M-b}{a-b}\).
Thus (21) evaluates the complete transformed coefficients, including their finite-cutoff boundary, rather than discarding the last original inputs.

## 5. Exact dyadic obstruction to a blanket low-block gain

Symmetry of the original Hankel matrix gives, modulo two,
\[
\boxed{
L_{jj}^{(h)}\equiv
\sum_{d=2j}^{h-1}\binom{2h-1}{d}
\binom{d-j-1}{j-1}\pmod2.}
\tag{22}
\]
The off-diagonal pairs in (18) cancel modulo two, and Lucas gives
\(\binom{4h-1}{2d}\equiv\binom{2h-1}{d}\).
For \(j=1\), (22) is always zero because
\(\binom{2h-2}{h-1}\) is even. For the next coordinate, \(\mathsf E_2=C_3+C_4\), it is
\[
\boxed{
L_{22}^{(h)}\equiv
\binom{h-2}{\lfloor(h-1)/2\rfloor}+h\pmod2.}
\tag{23}
\]
Indeed \(\alpha_{d,2}\equiv d-3\) is one precisely for even \(d\); the remaining partial binomial sum satisfies
\(\sum_{a=0}^s\binom Na\equiv\binom{N-1}s\pmod2\).

For even \(h\ge6\), (23) is zero. For odd \(h=2s+1\ge5\), it is
\[
\boxed{L_{22}^{(h)}\equiv1+\mathbf1_{s\text{ is a power of two}}\pmod2.}
\tag{24}
\]
Here \(\binom{2s-1}s=\tfrac12\binom{2s}s\) is odd precisely when \(s\) has one nonzero binary digit. This proves an infinite family of odd actual coefficients in the complete block (17), including the admissible \(n=1,m=h=7\) and the earlier allowed auxiliary congruence examples \(m=431,433\).

Consequently reflection and the original Hankel coefficients alone do not extend the preceding factor-four conclusion to all inputs below \(h\). The state \(\mathsf E_2\) is an actual original combination and its evaluated quadratic trace may have additional arithmetic; higher input blocks can also cancel with (19). Neither possibility is excluded. The conclusion is precisely that the coefficient gain does not follow from the already supplied reflection mechanism.

## 6. The full finite state comparison and unchanged source records

Write the complete transformed symmetric matrix of (17) as \(L_{ij}\) on \(\mathsf E_i,\mathsf E_j\), \(M_{ij}\) on the symmetrized pair \(\mathsf E_i,\mathsf O_j\), and \(N_{ij}\) on \(\mathsf O_i,\mathsf O_j\). All entries are the literal integer sums using (7). Define
\[
\mathscr K_h(x,y)=x*_hy-y*_h(rx),\qquad Z_j=r\mathsf O_j+\mathsf O_j.
\]
Each mixed pair becomes
\(\mathsf E_i*_h\mathsf O_j+\mathsf O_j*_h\mathsf E_i
=\mathscr K_h(\mathsf O_j,\mathsf E_i)+\mathsf E_i*_h Z_j\).
Each distinct odd pair has the same identity with \(\mathsf E_i\) replaced by \(\mathsf O_i\), using its chosen order. On the diagonal write
\(N_{jj}=2b_j+e_j\), \(e_j\in\{0,1\}\), and retain
\[
\boxed{
N_{jj}\mathsf O_j*_h\mathsf O_j
=b_j\mathscr K_h(\mathsf O_j,\mathsf O_j)
+b_j\mathsf O_j*_hZ_j+e_j\mathsf O_j*_h\mathsf O_j.}
\tag{25}
\]
Thus (17) minus its even-coordinate state is exactly a finite integer sum of reflected-trace commutators, native-circle combinations supplied by (9) and (14)–(16), and the displayed undivided odd-square residues. No two is canceled in a state quotient. The residues need not vanish even for odd \(h\): the complete \(h=7\) block has an odd \(N_{22}\), in addition to its odd \(L_{22}\).

All these displayed classes have zero specified reflected scalar; the complete native combinations have their actual weighted cancellation, not an asserted zero row on each constituent native circle. Append this comparison column only to the physical-state component of the already normalized augmented tuple
\((c^2\mathsf Q(q),c^2q_C,c^2q_J,c^2q)\), keeping its latter entries and every original mark fixed. Its actual records are
\[
\Delta\sigma_1=0,\qquad\Delta\sigma_2=0.
\tag{26}
\]
This does not rename the altered physical representative as a new canonical tuple \(\mathcal T(q)\). Reflected-trace commutators and undivided odd-square terms remain separate outputs unless an allowed native witness is independently supplied. All state weights are at most \(4h-2\), the original bound for this below-\(h\) block. All terms retain exactly the original two duals and their actual costs.

The other physical input blocks, the complete opposite placement, positive partners and exterior/secondary comparison still remain. Nothing in this note proves universal Lin–Pei divisibility or turns a formal coefficient example into a holomorphic VOA realization.

## 7. Exact retained verification

The [checker](../script/check-integral-reflection-block.py) independently checks the actual Hasse reflection versus (5)–(7), the finite native kernels (14)–(16), the closed full coefficient matrix (21) against the literal original Hankel contraction, and (19) against exact noncommuting reflection matrices. It checks (22)–(24) as consequences of the actual complete coefficient sums, including the permitted large auxiliary-prime cases. Its [record](../output/integral-reflection-block-check.json) reports the boundary and undivided residues explicitly. The proof above, not the finite list of checks, establishes the all-weight statements.
