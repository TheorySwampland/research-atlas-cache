# The complete second coefficient on the original charged top

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 8. The read-only source remains fixed at `adaae4f7dae63e75d0921576afbdae399a83a47b`. This note applies the actual top pencils from [physical adjunction and top return](physical-adjunction-top-return.md) to the **whole second coefficient** of the original mixed convolution. It therefore includes the physical, exterior and secondary contributions belonging to that coefficient, rather than only its equal-grade physical square.

The complete coefficient has an exact finite expression on the original charged top. Its two polynomial tails have disjoint exceptional supports under the original extraction, so no product of two exceptional returns survives. An integer Vandermonde convolution collects the remaining polynomial part, including both endpoints. Actual adjunction identifies its matrices directly with the original traced matrices, without a charged form transpose.

This is a scalar evaluation of a specified part of the unchanged source. It does not replace the separately marked source tuple, erase its first or secondary records, or establish the final divisibility target.

## 1. The entire original coefficient

Put \(h=nm\), \(N=2h\), \(\epsilon=(-1)^h\), \(H=P^+_h\), and \(H^-=P^-_h\). Keep the original invariant-form dual bases \(u_i,v^i\), the original one-dual scalar \(c\), and the neutral reflection \(r\). The complete [exterior norm source](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-exterior-norm-return.md#actual-complete-mode-carrier) uses the actual block

\[
(K_{a,i})_{jk}=\epsilon(v^j)_{N-a+i-1}(u_k)_{a-i-1}\big|_{U_a}
\]

and the two \(H\)-matrix series

\[
\mathcal C(x,y)=\sum_{a,i}x^ay^i\operatorname{Tr}_{U_a}K_{a,i},
\qquad
\mathcal R(x,y)=\sum_{a,i}x^ay^i\operatorname{Tr}_{U_a}(rK_{a,i}).
\]

Its exact full scalar is

\[
\frac{E_0}{m}=
\bigl([x^{2h}y^{2h}]-[x^{4h}y^0]\bigr)
\operatorname{Tr}_{H}(\mathcal C\mathcal R)
=\mathcal P+\mathcal O+2\Psi.
\tag{1}
\]

All coefficients of \(y\) are nonnegative. Consequently the second extraction uses exactly the original level-zero blocks. Write

\[
\mathbf C_a=c\operatorname{Tr}_{U_a}K_{a,0},\qquad
\mathbf R_a=c\operatorname{Tr}_{U_a}(rK_{a,0}),
\]

\[
\boxed{\mathcal D_0=
\sum_{a+b=4h}\operatorname{Tr}_H(\mathbf C_a\mathbf R_b)
=c^2[x^{4h}y^0]\operatorname{Tr}_H(\mathcal C\mathcal R).}
\tag{2}
\]

The contribution to (1) is **minus** \(\mathcal D_0\). Every pair \(0\le a,b\le4h\) in (2) is retained. In particular (2) is not the isolated term \(\operatorname{Tr}_{U_{2h}}(rE_{2h}^2)\).

## 2. Rectangular partial traces remove the large neutral carriers

On the single space \(L=H\otimes_KH^-\), define for every \(a\ge0\)

\[
\begin{aligned}
A_a:U_a&\longrightarrow L,
&A_az&=\sum_i u_i\otimes(cv^i)_{a-1}z,\\
B_a:L&\longrightarrow U_a,
&B_a(x\otimes y)&=x_{2h-a-1}y,\\
Y_a&=A_aB_a,&X_a&=A_arB_a.
\end{aligned}
\tag{3}
\]

These are literal mode maps, including \(a=0\). Their two tensor factors are the original charged tops. A partial trace over \(H^-\) is an ordinary matrix trace, not an insertion of a new VOA state coevaluation. Denote it by a bar.

Both original top states are primary. Set \(p=2h-a-1\), \(q=a-1\); their opposite-mode indices satisfy \(2h-p-2=q\) and \(2h-q-2=p\). Taking the invariant-form adjoint of the original product on \(U_a\) therefore gives

\[
\bigl(\epsilon(cv^j)_p(u_k)_q\bigr)^\dagger
=\epsilon(u_k)_p(cv^j)_q.
\]

The two primary adjunction signs cancel. Trace is unchanged by this adjunction, and rectangular trace cyclicity then moves the trace from \(U_a\) to \(H^-\). With a reflection present, \(r^\dagger=r\) leaves it between the two maps after that same cyclic move. Thus the exact matrix identities are

\[
\boxed{\mathbf C_a=\epsilon\overline Y_a,
\qquad \mathbf R_a=\epsilon\overline X_a.}
\tag{4}
\]

For example \((\overline Y_a)_{jk}=\operatorname{Tr}_{H^-}((cv^j)_{a-1}(u_k)_{2h-a-1})\), with the same original row and column indices. The reflected entry is \((\overline X_a)_{jk}=\operatorname{Tr}_{H^-}((cv^j)_{a-1}r\circ(u_k)_{2h-a-1})\). This proof requires no identification of an independently reflected endpoint functional.

The two remaining overall signs cancel in their product. Therefore

\[
\boxed{\mathcal D_0=
\sum_{a+b=4h}\operatorname{Tr}_H(\overline Y_a\,\overline X_b).}
\tag{5}
\]

The adjunction is an identity over the original fraction field; it does not assume an integral adjoint operation on an arbitrary lattice. The final constructions use the original \(\mathbf C_a,\mathbf R_a\) directly and acquire no transpose conductor. The intermediate large neutral spaces have disappeared from (5) without any inverse neutral Gram matrix.

## 3. The two polynomial tails and their actual boundary supports

The complete top-return theorem gives fixed maps on \(L\)

\[
(W_s)_{ij}=o((cv^i)_su_j)|_{H^-},\qquad 0\le s\le2h-1,
\qquad W_{2h-1}=\epsilon cI_L,
\tag{6}
\]

Let \(\sigma\) denote the charged reflection over the original coefficient field. The fixed reflected maps are

\[
(V_l)_{ij}y=
\bigl((cv^i)_l\sigma u_j\bigr)_{2h-l-2}\sigma y,
\qquad0\le l\le h-1.
\tag{7}
\]

The upper limit in (7) is the actual charge \(-2\) gap: its state of weight \(2h-l-1\) vanishes when this weight is below \(h\). The mode commutator, with both orders retained, gives for every \(a,b\ge0\)

\[
\begin{aligned}
Y_a&=\sum_{s=0}^{2h-1}\binom{a-1}{s}W_s+Y_a^{\rm bd},
&Y_a^{\rm bd}&=0\quad(a>h),\\
X_b&=\sum_{l=0}^{h-1}\binom{b-1}{l}V_l+X_b^{\rm bd},
&X_b^{\rm bd}&=0\quad(b>2h).
\end{aligned}
\tag{8}
\]

The first reverse branch has intermediate charge \(-2\) and weight \(2h-a\); it vanishes only when \(a>h\). The second reverse branch has intermediate neutral weight \(2h-b\), so it vanishes only when \(b>2h\). The endpoints \(a=h\) and \(b=2h\) must remain. Negative upper binomials at \(a=0\) or \(b=0\) have their ordinary integral meaning \(\binom{-1}{s}=(-1)^s\).

At the second endpoint, \(X_{2h}^{\rm bd}=\epsilon c\Sigma_\sigma\), where
\(\Sigma_\sigma(x\otimes y)=\sigma y\otimes\sigma x\), \(\Sigma_\sigma^2=1\) and \(\operatorname{Tr}_L\Sigma_\sigma=\dim H\). This rank-one vacuum branch in each matrix block is part of the source, not a same-charge singular term. Its partial trace is \(\overline\Sigma_\sigma=I_H\).

Transfer (8) to the **original traced matrices** by (4). Define

\[
M_s=\epsilon\overline W_s,\qquad
N_l=\epsilon\overline V_l,
\]

\[
P_a=\sum_{s=0}^{2h-1}\binom{a-1}{s}M_s,\qquad
Q_b=\sum_{l=0}^{h-1}\binom{b-1}{l}N_l,
\]

\[
\boxed{\mathbf C_a=P_a+\mathsf U_a,
\quad\mathsf U_a=0\ (a>h);
\qquad
\mathbf R_b=Q_b+\mathsf V_b,
\quad\mathsf V_b=0\ (b>2h).}
\tag{9}
\]

Here \(\mathsf U_a,\mathsf V_b\) denote the actual retained reverse branches after the displayed partial traces. In particular

\[
\boxed{\mathsf V_{2h}=cI_H.}
\tag{10}
\]

The two factors \(\epsilon\) in (4) and the endpoint in (8) cancel in (10). Each matrix in (9) contains exactly one original cleared dual.

### Integer reconstruction in the original traced matrices

Even the charged reflection in (7) is not needed for an integral reconstruction. A polynomial \(P(a)=\sum_{s=0}^{d}\binom{a-1}{s}M_s\) satisfies

\[
\boxed{M_s=
\sum_{t=s}^{d}\binom{-b}{t-s}\Delta^tP(b+1).}
\tag{11}
\]

This follows by Newton expansion at \(b+1\) and
\(\binom{a-b-1}{t}=\sum_s\binom{a-1}{s}\binom{-b}{t-s}\).
Both transformations have integer coefficients. For \(M_s\), take \(b=h,d=2h-1\), using only the actual \(\mathbf C_{h+1},\ldots,\mathbf C_{3h}\). For \(N_l\), take \(b=2h,d=h-1\), using only \(\mathbf R_{2h+1},\ldots,\mathbf R_{3h}\). All anchors belong to the original \(a\le4h\) source carrier.

Consequently the \(R\)-spans of the coefficients and these finite anchor families are exactly equal. This remains true with signed costs and nonunimodular top pairings. The boundaries in (9) are computed by subtracting these integer polynomials from the actual lower matrices. Thus (9) requires no additional lattice premise on a charged reflection or a form transpose.

For odd \(h\), the stronger partial-trace result of the companion note gives \(\overline V_{h-1}=0\), and hence \(N_{h-1}=0\). Indeed each state \(x=(cv^i)_{h-1}\sigma u_j\in P^{-2}_h\) is primary by the charged gap. On \(H^-\), the original symmetric nondegenerate form \(F_-(y,z)=B(y,\sigma z)\) makes \(x_{h-1}\sigma\) skew-adjoint when \(h\) is odd. Its trace vanishes entry by entry. No integrality or positivity of \(F_-\) is used, and the untraced \(V_{h-1}\) need not be zero. Thus the \(l=h-1\) terms in the entire formula below vanish on the odd branch.

## 4. Collect the whole coefficient before taking valuations

Under the exact extraction \(a+b=4h\), a product \(\mathsf U_a\mathsf V_b\) is zero: both possible supports would imply \(a+b\le h+2h=3h\). Therefore the whole second coefficient is

\[
\mathcal D_0=
\sum_{a+b=4h}\operatorname{Tr}_H(P_aQ_b)
+\sum_{a=0}^{h}\operatorname{Tr}_H(\mathsf U_aQ_{4h-a})
+\sum_{b=0}^{2h}\operatorname{Tr}_H(P_{4h-b}\mathsf V_b).
\tag{12}
\]

Both boundary sums are retained, including their endpoints and original reflected positions. There is no assertion that a boundary is a native circle or an even coefficient.

The polynomial convolution in (12) is explicit. Put

\[
\boxed{\nu_{sl}=
\binom{4h-1}{s+l+1}
+(-1)^s\binom{4h-1}{l}
+(-1)^l\binom{4h-1}{s}.}
\tag{13}
\]

Indeed the sum over \(1\le a\le4h-1\) is the integer Vandermonde identity
\(\sum_a\binom{a-1}{s}\binom{4h-a-1}{l}=\binom{4h-1}{s+l+1}\).
The separate terms at \(a=0,4h\) give exactly the other two terms in (13). They must not be omitted when using a nonnegative-binomial convolution formula.

We obtain the complete original coefficient

\[
\boxed{
\begin{aligned}
\mathcal D_0={}&
\sum_{s=0}^{2h-1}\sum_{l=0}^{h-1}
\nu_{sl}\operatorname{Tr}_H(M_sN_l)\\
&+\sum_{a=0}^{h}\sum_{l=0}^{h-1}
\binom{4h-a-1}{l}\operatorname{Tr}_H(\mathsf U_aN_l)\\
&+\sum_{b=0}^{2h}\sum_{s=0}^{2h-1}
\binom{4h-b-1}{s}\operatorname{Tr}_H(M_s\mathsf V_b).
\end{aligned}}
\tag{14}
\]

Every scalar in (14) is on \(H\), of dimension \(D\). Each factor is an explicitly reconstructed original one-dual matrix. All source contributions have been collected without a new inverse Gram, a half-projector, a saturation or a discarded higher output. Equation (14) replaces the entire second mixed coefficient, not just its equal-grade part.

Its contribution to the total original scalar remains \(-\mathcal D_0\). The first extraction \([x^{2h}y^{2h}]\), with all its positive charged-level partners, has not been replaced by (14).

## 5. Original costs and source records

On the fixed original top lattice, let \(d(A)\) be the least signed exponent such that \(\pi^{d(A)}A\) is integral; zero maps have cost \(-\infty\). Write

\[
w_s=d(M_s),\quad v_l=d(N_l),\quad
u_a=d(\mathsf U_a),\quad z_b=d(\mathsf V_b).
\]

The exact integer reconstruction (11) identifies \(\max_s w_s\) with the best uniform cost of the first anchor family, and \(\max_l v_l\) with that of the second. Partial form transpose is not separately charged. The trace of a product of integral matrices is integral, so (14) gives

\[
\boxed{
v_\pi(\mathcal D_0)\ge\min\left\{
\begin{array}{l}
\displaystyle\min_{s,l}\{v_\pi(\nu_{sl})-w_s-v_l\},\\
\displaystyle\min_{a\le h,l}\{v_\pi\binom{4h-a-1}{l}-u_a-v_l\},\\
\displaystyle\min_{b\le2h,s}\{v_\pi\binom{4h-b-1}{s}-w_s-z_b\}
\end{array}\right\}.}
\tag{15}
\]

The sign convention allows negative costs recording actual divisibility. More cancellation can be retained by evaluating each complete trace combination in (14) before taking its valuation. If every original traced matrix \(\mathbf C_a,\mathbf R_a\) in the required finite range is integral, (11) and (9) show that every coefficient and boundary matrix here is integral at the same original \(c\). No claim is made that this premise always holds, or that it gives the extra factor required by Lin–Pei.

Equation (5), the exact mode commutators, and the finite polynomial convolution are comparison identities for the original complete evaluator. They leave the marked tuple \((c^2\mathsf Q,c^2q_C,c^2q_J,c^2q)\) fixed. In particular, this note does not substitute (14) for one source component and silently alter its first or secondary record. It evaluates the combination of physical, exterior and secondary terms attached to the original second extraction as a whole. A subsequent native state witness must still retain the original separate marks and costs.

## 6. The reflected polynomial has an integral odd-coordinate compression

There is a further actual relation on the partial-trace coefficients. For the state \(x_l=(cv^i)_l\sigma u_j\), primarity of the two inputs gives
\(L_1^{[k]}x_l=\binom{2h-l-2}{k}x_{l+k}\).
Apply the complete opposite-coordinate adjunction to \(o(x_l)\sigma\) on \(H^-\), using \(F_-(y,z)=B(y,\sigma z)\). Its weight sign is \((-1)^{l+1}\). Taking the trace, with every \(L_1\) term retained, proves entrywise

\[
\boxed{N_l=(-1)^{l+1}
\sum_{s=l}^{h-1}\binom{2h-l-2}{s-l}N_s.}
\tag{16}
\]

This is an identity of the original matrices, with integer coefficients. In particular it recovers \(N_{h-1}=0\) for odd \(h\). It does not assert that the corresponding untraced same-charge map vanishes.

Substituting (16) into the definition of \(Q_a\) and using the coefficient identity

\[
\sum_{l=0}^{s}(-1)^l\binom{a-1}{l}\binom{2h-l-2}{s-l}
=\binom{2h-a-1}{s}
\]

gives

\[
\boxed{Q_a=-Q_{2h-a}.}
\tag{17}
\]

For a direct proof of the coefficient identity, take \([x^s]\) in
\((1+x)^{2h-2}\sum_l\binom{a-1}{l}(-x/(1+x))^l=(1+x)^{2h-a-1}\).
Thus \(Q_{h+x}\) is an odd matrix polynomial of degree at most \(h-1\). This property is derived from the actual reflected pairing, rather than enforced by taking a half-difference of two sources.

Put \(q=\lfloor h/2\rfloor\) and
\(B_j(x)=\binom{x+j-1}{2j-1}\), \(1\le j\le q\).
Each \(B_j\) is odd and integer-valued on integers. Moreover \(B_j(i)=0\) for \(1\le i<j\), while \(B_j(j)=1\). Integer forward substitution at \(x=1,\ldots,q\) therefore produces actual matrices \(D_j\) with

\[
\boxed{Q_a=\sum_{j=1}^{q}B_j(a-h)D_j.}
\tag{18}
\]

To prove equality, subtract the constructed sum. The difference is odd, of degree at most \(2q-1\), and vanishes at \(0,\pm1,\ldots,\pm q\); hence it is identically zero. The values used in the integer substitution are evaluations of the already reconstructed polynomial \(Q\), not a substitution of the lower actual \(\mathbf R_a\) with its boundary omitted.

Conversely,
\[
B_j(a-h)=\sum_{l=0}^{2j-1}
\binom{j-h}{2j-1-l}\binom{a-1}{l}
\]
expresses every \(N_l\) as an integer combination of the \(D_j\). Both directions are integral, so

\[
\boxed{\operatorname{span}_R\{N_0,\ldots,N_{h-1}\}
=\operatorname{span}_R\{D_1,\ldots,D_q\}.}
\tag{19}
\]

The actual reflected coefficient family is thus generated by \(\lfloor h/2\rfloor\) matrices, in place of \(h\), with no additional denominator and the same exact best uniform signed cost. They are still obtained from the original high anchors in (11).

The complete source formula (14) can be compressed accordingly. Its first coefficient becomes

\[
\boxed{\widetilde\nu_{sj}=
\sum_{l=0}^{2j-1}\binom{j-h}{2j-1-l}\nu_{sl},}
\tag{20}
\]

and the second boundary line becomes
\(\sum_{a=0}^{h}\sum_{j=1}^{q}B_j(3h-a)\operatorname{Tr}_H(\mathsf U_aD_j)\).
The third line of (14), with every \(\mathsf V_b\) and \(\mathsf V_{2h}=cI\), stays intact. This is an integer transformation of the whole original coefficient tensor; no boundary or source record has been projected away. The cost bound (15) has the same form after replacing \(N_l,\nu_{sl}\) and its second-line binomial by \(D_j,\widetilde\nu_{sj}\) and \(B_j(3h-a)\), respectively.

The [checker](../script/check-complete-second-source.py) and [record](../output/complete-second-source-check.json) check the partial-trace normalization, both integer polynomial reconstructions, the exact whole-coefficient convolution and the two retained endpoint terms, and the odd-coordinate compression. The finite matrix checks test those algebraic identities; they are not holomorphic VOA realizations. The charged-gap support statements are proved from the actual mode grades in (8). The universal Lin–Pei target remains open.
