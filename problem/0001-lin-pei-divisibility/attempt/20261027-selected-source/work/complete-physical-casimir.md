# Complete physical-square reduction from the actual charged gap

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 7. The read-only source is fixed at `adaae4f7dae63e75d0921576afbdae399a83a47b`. This note continues [the full integral reflection block](integral-reflection-block.md), and now uses the actual magnetic charged gap to include **every input weight in both physical placements**. It does not identify the physical source with the primitive twisted-vacuum source.

The result is an exact finite formula for the entire ordinary reflected physical scalar. All Casimir coordinates above the ordinary grade vanish as operators in the required finite window, with a unit triangular witness that divides by neither two nor a Gram determinant. The formula leaves one explicit higher square on the second physical grade. It also proves that a weight-four coefficient is a dyadic unit for every odd allowed \(h\), even after all the original high inputs have been included.

## 1. Actual inputs, coordinates and source scope

Retain the source's actual magnetic extension \(A=\bigoplus P^c\), \(P^0=U\), primary opposite tops \(u_i,v^i\) of weight \(h=nm\), and \(\epsilon=(-1)^h\). Every nonzero magnetic charge starts at weight \(h\), as specified in [the complete selected source](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-selected-square-state.md#complete-selected-source). This is the integral-weight magnetic extension, not a replacement of the fractional lower seed decks used by \(\ell_0\).

Use the original one-dual scalar \(c\), and set

\[
C_d=\sum_i(cv^i)_{2h-d-1}u_i,\qquad
C_0=\epsilon cD\mathbf1,\qquad C_1=0.
\tag{1}
\]

All positive and regular Casimir coefficients in the following finite ranges are retained. Define the actual inhomogeneous states

\[
\begin{aligned}
\mathsf E_0&=C_0,\\
\mathsf E_j&=\sum_{d=j+1}^{2j}\binom{j-1}{d-j-1}C_d,\\
\mathsf O_j&=\sum_{d=j+1}^{2j+1}\binom j{d-j-1}C_d,
\qquad j\ge1,\qquad\mathsf O_0=0.
\end{aligned}
\tag{2}
\]

Write \(E_j^{(a)}=o(\mathsf E_j)|_{U_a}\), \(O_j^{(a)}=o(\mathsf O_j)|_{U_a}\), suppressing the grade when no ambiguity is possible. The preceding integral reflection theorem gives

\[
rE_jr=E_j+O_{j-1},\qquad rO_jr=-O_j.
\tag{3}
\]

At the state level these identities have the already explicit one-dual native Ward errors
\(R_j^E=r\mathsf E_j-\mathsf E_j-\mathsf O_{j-1}\) and
\(R_j^O=r\mathsf O_j+\mathsf O_j\).
Their complete weighted circle presentations are retained. These particular errors are sums of vacuum circles, whose zero modes vanish individually. After propagation by higher products, general native-circle columns must still be kept with their complete dictated weights; individual general circle rows cannot be discarded without their own zero-action certificate.

No ordinary reflected trace below is identified with \(\ell_0\). Every \(\mathsf E_j,\mathsf O_j\) has one original \(c\), so each quadratic expression is already at the original \(c^2\) normalization.

## 2. The full cross-level states have a unit triangular expansion

For integers \(a\ge h\) and \(0\le s\le a\), let

\[
\mathfrak D_{a,s}=\sum_i\operatorname{Res}_z
(1+z)^{h+a}\sum_{q=0}^{a-s}(-1)^q
\binom{a+s+q}{q}z^{-a-s-q-1}Y(cv^i,z)u_i.
\tag{4}
\]

For \(s=0\) this is the actual higher-Zhu product sum. For \(s>0\) it is the source's actual cross-level product. The [relative state compiler](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/circle-relative-state-witness.md#actual-state-family) gives, on ordinary physical grades through \(a\),

\[
o(\mathfrak D_{a,s})
=\sum_i(cv^i)_{h-s-1}(u_i)_{h+s-1}.
\tag{5}
\]

The exact state decomposition of the **entire** kernel (4) is

\[
\boxed{
\mathfrak D_{a,s}
=\sum_{t=0}^{a-s}(-1)^t
\left\{
\binom{2s+2t}{t}\mathsf E_{h+s+t}
+\binom{2s+2t-1}{t}\mathsf O_{h+s+t-1}
\right\}.}
\tag{6}
\]

The convention \(\binom{-1}{0}=1\) includes \(s=t=0\). This is an integer identity of actual states, without a reflection projection or state quotient.

Here is a direct coefficient proof. The inverse coordinate coefficient of \(\mathsf E_j\) in \(C_d\) is
\((-1)^d\binom{d-j-1}{j-1}\) for \(d\ge2j\). For fixed original kernel index \(q\), convolution with \((1+z)^{h+a}\) gives
\(\binom{h+a-j}{2h+a+s+q-2j}\).
It is zero unless \(j\ge h+s\). Put \(t=j-h-s\) and \(b=h+a-j\). The remaining complete sum is

\[
\sum_{q=0}^{t}(-1)^q\binom{a+s+q}{q}\binom b{t-q}
=\binom{-2s-t-1}{t}
=(-1)^t\binom{2s+2t}{t}.
\tag{7}
\]

The odd inverse array gives the same convolution with one lower output index, yielding \((-1)^t\binom{2s+2t-1}{t}\). The original maximum Casimir weight is \(2h+2a\), so (6) contains all terms and stops at \(t=a-s\).

## 3. The actual charged gap kills all higher coordinates in this window

For \(s>a-h\), the rightmost mode in (5) sends the neutral grade \(U_a\) to the nonzero-charge grade \(P^+_{a-s}\), which is zero. Thus

\[
\boxed{o(\mathfrak D_{a,s})|_{U_a}=0,
\quad o(r\mathfrak D_{a,s})|_{U_a}=0,
\qquad a-h+1\le s\le a.}
\tag{8}
\]

These are individual specified charged-gap annihilators, not an inference from a zero trace. They also vanish on all lower ordinary grades through \(a\).

Use the \(h\) values of \(s\) in (8), beginning with \(s=a\) and descending. In (6), the leading coordinate pair is
\((\mathsf E_j,\mathsf O_{j-1})\), \(j=h+s\), with coefficients \((1,1)\). Reflection (3) changes those leading coefficients to \((1,0)\), and all other terms involve strictly larger coordinate pairs. Hence the diagonal two-by-two block is

\[
\begin{pmatrix}1&1\\1&0\end{pmatrix},\qquad\det=-1.
\tag{9}
\]

Starting at the top pair, (8) first gives \(E_j=0\) from the reflected row, and then \(O_{j-1}=0\) from the original row. Downward substitution proves the finite operator theorem

\[
\boxed{E_j^{(a)}=O_{j-1}^{(a)}=0
\quad\text{for every }a<j\le a+h,
\qquad a\ge h.}
\tag{10}
\]

There is no cancellation of a factor two in this argument. At the state level perform the same descending substitution using (6), its reflected identity, and the explicit \(R^E,R^O\). This expresses every state in (10) as an integer combination of the original \(\mathfrak D_{a,s},r\mathfrak D_{a,s}\) and those whole native Ward errors. All labels keep one original dual, and no state exceeds weight \(2h+2a\). This supplies a concrete finite witness for the asserted zero operator, rather than merely recording the operator equation after the fact.

The gap annihilators are not declared to be ordinary native circles. Their separate certified zero action on the specified ordinary grade is part of the comparison. Nor does (10) say anything about their action on charged or fractional lower-seed modules.

## 4. The complete first placement

Retain the actual source states \(s_{a,i}\) and both original physical placements from [the marked tuple](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-paired-source-tuple.md#actual-physical-state-row):

\[
c^2\mathsf Q_h=\sum_{i=0}^{2h}(cs_{h,i})*_h(cs_{h,2h-i}),
\qquad c^2\mathsf Q_{2h}=-(cs_{2h,0})*_{2h}(cs_{2h,0}).
\tag{11}
\]

For \(i\ge1\), define the complete commutator state

\[
\mathfrak F_i=\sum_{\ell=0}^{2h-1}\binom{h+i-1}{\ell}C_{2h-\ell-1}.
\tag{12}
\]

The original compiler is
\(cs_{h,0}=\epsilon\mathfrak D_{h,0}\) and
\(cs_{h,i}=\epsilon(\mathfrak F_i+\mathbf1_{i\le h}\mathfrak D_{h,i}^{\rm opp})\), where the opposite state exchanges the charged inputs in (4). Every opposite cross-level term here is zero on \(U_h\) by exactly the same gap test: its rightmost mode lowers that ordinary grade by \(i\ge1\).

The full integer coordinate decomposition of (12) has even coefficients

\[
f_{ij}=\binom{h+i-j-1}{2h-2j-1},\qquad0\le j<h,
\tag{13}
\]

and odd coefficients
\(\binom{h+i-j-1}{2h-2j-2}\), \(1\le j<h\).
For (13), put \(d=2j+k\) in the inverse coordinate sum. Its generating convolution is
\([x^{2h-2j-1}](1+x)^{h+i-1}(1+x)^{-j}\).
The odd formula follows with one lower exponent. Thus no component of (12), including its endpoint, has been dropped.

By (6) and (10), the remaining original \(i=0\) state has the exact ordinary action

\[
o(\mathfrak D_{h,0})|_{U_h}=E_h+O_{h-1}.
\tag{14}
\]

Define actual reduced input states

\[
X_0=\mathsf E_h,
\qquad X_i=\sum_{j=0}^{h-1}f_{ij}\mathsf E_j
\quad(1\le i\le2h).
\tag{15}
\]

Each \(cs_{h,i}/\epsilon-X_i\) has a reflection-odd zero-mode operator on \(U_h\), with all gap and Ward errors explicitly retained. For any such operator \(Y\) and any \(M\),
\(\operatorname{Tr}(r(YM+MY))=0\); also \(\operatorname{Tr}(rY^2)=0\) over the characteristic-zero coefficient field. Consequently the **entire** symmetric sum in (11), not merely its below-\(h\) input block, has reflected trace equal to that of \(\sum_iX_i*_hX_{2h-i}\).

For \(j<h\), the coefficient sequence in (13) has generating series

\[
\sum_{i\ge0}f_{ij}t^i
=t^{h-j}(1-t)^{-2h+2j}.
\tag{16}
\]

Its \(i=0\) coefficient is zero. Convolution gives
\(\sum_{i=0}^{2h}f_{ij}f_{2h-i,k}=\binom{4h-j-k-1}{j+k}\) for \(j,k<h\). The two endpoint terms in (15) give the same formula when exactly one index is \(h\); the \((h,h)\) coefficient is zero. Therefore

\[
\boxed{
c^2\operatorname{Tr}_{U_h}(r\,o(\mathsf Q_h))
=\sum_{j,k=0}^{h}\binom{4h-j-k-1}{j+k}
\operatorname{Tr}_{U_h}(rE_j^{(h)}E_k^{(h)}).}
\tag{17}
\]

The ordered double sum is retained. The operators \(E_j\) generally do not commute with reflection or with one another.

## 5. The complete second placement and the full physical scalar

The original opposite placement has
\(cs_{2h,0}=\epsilon\mathfrak D_{2h,h}\).
Using (6) and the actual grade-\(2h\) instance of (10) gives

\[
o(\mathfrak D_{2h,h})|_{U_{2h}}
=E_{2h}^{(2h)}+O_{2h-1}^{(2h)},
\qquad
o(r\mathfrak D_{2h,h})|_{U_{2h}}=E_{2h}^{(2h)}.
\tag{18}
\]

Reflection cyclicity, or the complete odd-square identity, now evaluates the entire second placement. Combining both gives

\[
\boxed{
c^2\mathcal P=
\sum_{j,k=0}^{h}\binom{4h-j-k-1}{j+k}
\operatorname{Tr}_{U_h}(rE_j^{(h)}E_k^{(h)})
-\operatorname{Tr}_{U_{2h}}\bigl(r(E_{2h}^{(2h)})^2\bigr).}
\tag{19}
\]

This is the full original physical scalar, with every original input included. It is not the complete first-plus-secondary source scalar: \(c^2\mathcal O\) and \(2c^2\Psi\) remain in their specified original placements.

One may use reduced physical states

\[
\mathsf R_h=\sum_{j,k=0}^{h}\binom{4h-j-k-1}{j+k}
\mathsf E_j*_h\mathsf E_k,
\qquad
\mathsf R_{2h}=-\mathsf E_{2h}*_{2h}\mathsf E_{2h}.
\tag{20}
\]

Their maximal output weights are respectively \(6h-2\) and \(12h\). The first bound uses the absent \((h,h)\) term. The exact vacuum augmentations remain \((cD)^2\) and zero. Lower weights of the reduced representative alone do not erase the canonical costs of the original comparison labels.

## 6. Literal comparison columns and the undivided residues

There is a finite state comparison behind (17)–(20). Put
\(Y_i=cs_{h,i}/\epsilon-X_i\), \(Z_i=rY_i+Y_i\), and
\(\mathscr K_a(x,y)=x*_a y-y*_a(rx)\).
Every complete \(Z_i\) has zero operator on \(U_h\), with the unit triangular gap/Ward witness of Sections 2–4. Then the exact first-placement difference is

\[
\begin{aligned}
c^2\mathsf Q_h-\mathsf R_h
={}&\sum_{i=0}^{2h}
\{\mathscr K_h(Y_i,X_{2h-i})+X_{2h-i}*_h Z_i\}\\
&+\sum_{0\le i<h}
\{\mathscr K_h(Y_i,Y_{2h-i})+Y_{2h-i}*_h Z_i\}
+Y_h*_hY_h.
\end{aligned}
\tag{21}
\]

The second-placement comparison is the negative of
\(\mathscr K_{2h}(Y,X)+X*_{2h}Z+Y*_{2h}Y\), with
\(X=\mathsf E_{2h}\), \(Y=\mathfrak D_{2h,h}-X\), \(Z=rY+Y\).
Both undivided square residues are kept. Their specified reflected traces vanish because their zero modes are odd; no division of a state relation by two is made.

Append these actual comparison columns only to the physical component of the already normalized tuple
\((c^2\mathsf Q,c^2q_C,c^2q_J,c^2q)\).
All its other entries, source marks and original coevaluations remain fixed. The comparison's first and secondary records are

\[
\Delta\sigma_1=0,\qquad\Delta\sigma_2=0.
\tag{22}
\]

The changed physical representative is not renamed a new canonical \(\mathcal T(q)\). The gap annihilators, reflected-trace commutators and odd-square residues are distinct certified outputs, not unproved ordinary-circle identities. The largest comparison state weights remain within the original \(10h\) and \(16h\) bounds, and every term contains the original two duals. All actual canonical costs must accompany a later integral extraction.

## 7. Exact coefficient consequences and remaining arithmetic

The complete first-placement coefficient depends only on \(s=j+k\):
\(K_s=\binom{4h-s-1}{s}\), \(0\le s<2h\), with \(K_{2h}=0\).
For the actual weight-four coordinate \(\mathsf E_2=C_3+C_4\),

\[
\boxed{K_4=\binom{4h-5}{4},\qquad v_2(K_4)=v_2(h-2).}
\tag{23}
\]

Thus \(K_4\) is a dyadic unit for every odd allowed \(h\). This is a statement about the **complete first placement**, stronger than the earlier finite below-\(h\) block calculation. It does not say that the corresponding actual trace is a unit, or rule out further relations with other terms of (19).

Indeed the four numerator factors in \(K_4\) have two-adic valuations \(0,1,0,2+v_2(h-2)\), while \(v_2(4!)=3\); this proves the equality in (23) without a parameter scan.

For completeness, the whole first coefficient polynomial has the elementary mod-two identity

\[
\boxed{
\sum_{s=0}^{2h-1}\binom{4h-s-1}{s}x^s
\equiv
\left(\sum_{t=0}^{\lfloor(h-1)/2\rfloor}
\binom{h-t-1}{t}x^t\right)^4\pmod2.}
\tag{24}
\]

One proof uses the polynomial recurrence \(F_{r+1}=F_r+xF_{r-1}\), \(F_0=0,F_1=1\), whose coefficients are the displayed binomials. The addition law gives \(F_{2r}=F_r(F_{r+1}+xF_{r-1})\equiv F_r^2\pmod2\); apply it twice. Thus only \(j+k\equiv0\pmod4\) can have odd coefficient. For odd \(h\), a further lowest-digit carry check shows \(4\mid K_s\) when \(s\equiv2,3\pmod4\), while \(2\mid K_s\) for \(s\equiv1\pmod4\). No observation with an unknown denominator is discarded on the strength of these coefficient congruences.

The new exact reduction replaces the previously unspecified collection of higher physical input blocks by (19), its explicit comparison and its original costs. The low-return calculation of \(U\) remains a separate twisted-vacuum computation; knowing all six such scalars does not evaluate the ordinary traces in (19). In particular the last square has coefficient minus one, and the fourth-weight first-placement coefficient is a unit for odd \(h\). Their actual arithmetic and the unchanged exterior/secondary combination are still required for universal Lin–Pei divisibility.

The [checker](../script/check-complete-physical-casimir.py) checks the full Laurent kernels and both integer coordinate arrays, the unit triangular gap reconstruction, every original input of both placements against independent noncommuting reflected matrices, the exact coefficient convolution and the finite state comparisons (21). Its [record](../output/complete-physical-casimir-check.json) treats these as algebraic normalization checks, not holomorphic VOA examples. The proof of the gap step uses the actual magnetic extension and its specified charged bottoms.
