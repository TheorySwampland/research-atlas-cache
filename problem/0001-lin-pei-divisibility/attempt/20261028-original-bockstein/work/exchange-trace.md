# The exchange trace and its quartic Casimir remainder

Research date: 2026-10-29 UTC. This note computes the original identity-decorated exchange cap in terms of ordinary character data and one specified weight-four Casimir trace. It also separates the original exchange operator into conformal, current, and nonconformal weight-two parts. All physical dual conductors remain; no integrality claim is made for the remaining quartic trace.

The input is [full-exchange-cap-defect.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/full-exchange-cap-defect.md), especially equations (1)–(7), (21), and (26)–(28), including the original trace-adjoint value \(\Phi(I)=D\omega/12\). The current sign and complete adjoint are those of [selected-endpoint-gram-distribution.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/selected-endpoint-gram-distribution.md); the integral trace convention and state Hasse identities are those of [theta-period-trace-source.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/theta-period-trace-source.md).

## Exact result

Write \(c=24n\), \(d_j=\dim V_j\), \(D=d_n\), and
\[
\mathscr P(q)=\sum_{j\ge0}d_jq^j,\qquad
Z(v;q)=\operatorname{Tr}_V(o(v)q^{L_0}),\qquad
Z_n(v)=[q^n]Z(v;q).
\]
Here \(o(v)=v_{\operatorname{wt}v-1}\). These are ordinary physical state traces, not the sphere-extension trace functionals from the scalar character route. Retain \(P=S_n\), \(W=S_2\), and the original current space \(S_1\).

Choose original bases \(e_a\) of \(W\) and \(x_i\) of \(S_1\), with their original physical duals \(e^a,x^i\). Define
\[
\nu_4=\sum_a(e_a)_{-1}e^a,\qquad
\nu_2=\sum_a(e_a)_1e^a,\qquad
\gamma_4=\sum_i(Tx_i)_{-1}(Tx^i),
\]
and the actual quartic remainder
\[
\boxed{\Xi_4=2\nu_4-L_{-2}\nu_2-\gamma_4.}
\tag{1}
\]
The states are basis independent rational contractions of the original physical coevaluations. This is not a promotion of the physical duals to primal integral sphere currents.

Let
\[
A_n=\sum_{m=1}^n\sigma_1(m)d_{n-m},\qquad
\sigma_j(m)=\sum_{d\mid m}d^j.
\tag{2}
\]
Then the complete original exchange cap is
\[
\boxed{
C_\Phi:=\operatorname{Tr}_{W_K}(\Phi\rho)
=\frac12Z_n(\Xi_4)
+\frac{nD(d_2-d_1)}{12}
+d_1A_n-\frac{d_1D}{24}.
}
\tag{3}
\]
The state \(\Xi_4\) is quasiprimary: \(L_1\Xi_4=0\). It arises entirely from the nonconformal primary weight-two sector below. It is generally not Virasoro primary. No modular weight-two vanishing argument has been applied to this weight-four trace.

Formula (3) isolates one specified quartic physical one-point trace from ordinary character data. Its one-half remains part of the exact original value.

## The weight-two decomposition and the operator

Over \(K\), with the original physical form,
\[
W_K=K\omega\ \perp\ TS_{1,K}\ \perp\ Q_2,\qquad
Q_2=\ker L_1\cap\ker L_2.
\tag{4}
\]
Indeed \(L_1T=2I\) on weight one, \(B(Tx,Ty)=2B(x,y)\), and \(B(\omega,\omega)=12n\). Adjointness gives the orthogonality. The rational projection is
\[
\Pi_Q=I-\tfrac12TL_1-\frac{\omega B(\omega,-)}{12n}.
\]
An integral orthogonal splitting is not asserted. Put \(m_2=\dim Q_2=d_2-d_1-1\). Its elements are Virasoro primaries of weight two.

Writing \(\sum_\alpha a_\alpha\otimes a^\alpha\) for its physical coevaluation, the original tensor decomposes as
\[
\sum_a e_a\otimes e^a
=\frac{\omega\otimes\omega}{12n}
+\frac12\sum_i Tx_i\otimes Tx^i
+\sum_\alpha a_\alpha\otimes a^\alpha.
\tag{5}
\]
The last tensor can be obtained by applying \(\Pi_Q\) to one leg of the original tensor. No replacement self-dual lattice is introduced.

Since \(\rho(\omega)=nI\) and \(\rho(Tx)=-x_0\), the original exchange operator satisfies
\[
\boxed{
\mathsf K(Y)
=\frac n{12}Y
+\frac12\sum_i(x_i)_0Y(x^i)_0
+\sum_\alpha(a_\alpha)_1Y(a^\alpha)_1.
}
\tag{6}
\]
Its conformal contribution to \(C_\Phi\) is \(nD/12\). The current term is its actual representation Casimir sandwich; its trace, computed below, does not determine its full matrix.

For a physically skew \(Y^\star=-Y\), the modes \(\rho(\omega)\) and \(\rho(a)\), \(a\in Q_2\), are physically self-adjoint. Characteristic-zero trace adjunction therefore gives
\[
\boxed{
\Phi Y=0
\quad\Longleftrightarrow\quad
\operatorname{Tr}_P(Yx_0)=0\ \text{for every }x\in S_1.
}
\tag{7}
\]
Skewness already gives \(\operatorname{Tr}Y=0\). The argument uses the original nondegenerate form over \(K\), not a perfect integral Gram reduction. The orthogonality in (7) does not set either sandwich term in (6) to zero.

## The complete current Ward calculation

For original currents,
\[
x_1y=-B(x,y)\mathbf1.
\]
The exact normal-product zero mode, with both returned terms, is
\[
o(x_{-1}y)=y_0x_0+
\sum_{m\ge1}(x_{-m}y_m+y_{-m}x_m).
\tag{8}
\]
Define the integral formal series
\[
H_j(q)=\sum_{m\ge1}\frac{m^jq^m}{1-q^m}
=\sum_{r\ge1}\sigma_j(r)q^r.
\]
Original rectangular cyclicity and the current commutator yield
\[
\operatorname{Tr}_V(x_{-m}y_mq^{L_0})
=-B(x,y)\frac{mq^m}{1-q^m}\mathscr P(q).
\tag{9}
\]
The extra commutator current has zero zero-mode trace by the original adjoint trace lemma; the same calculation applies to the other return in (8). Thus
\[
\operatorname{Tr}_V(x_0y_0q^{L_0})
=Z(x_{-1}y;q)+2B(x,y)H_1(q)\mathscr P(q).
\tag{10}
\]
Only formal-series units \(1-q^m\) have been inverted.

The existing identity \(\Phi(I)=D\omega/12\) applies to the actual weight-two state \(x_{-1}y\). Since
\[
B(\omega,x_{-1}y)=L_2(x_{-1}y)=-B(x,y),
\]
the critical coefficient is
\[
\boxed{
\operatorname{Tr}_{P}(x_0y_0)
=B(x,y)\left(2A_n-\frac D{12}\right).
}
\tag{11}
\]
Consequently the entire derivative-current contribution is
\[
\boxed{
\frac12\sum_i\operatorname{Tr}_{P}((x_i)_0(x^i)_0)
=d_1A_n-\frac{d_1D}{24}.
}
\tag{12}
\]
The current trace identity is first proved on the original lattice and then extended to its physical duals. Neither a current-free hypothesis nor a perfect Gram form has been used.

## The primary-sector trace with every mode return

For the coevaluation of \(Q_2\), set
\[
U_4=\sum_\alpha(a_\alpha)_{-1}a^\alpha,\quad
U_3=\sum_\alpha(a_\alpha)_0a^\alpha,\quad
U_2=\sum_\alpha(a_\alpha)_1a^\alpha,\quad
U_1=\sum_\alpha(a_\alpha)_2a^\alpha.
\]
Symmetry of the physical coevaluation and full state skew symmetry give
\[
U_1=0,\qquad 2U_3=TU_2,\qquad
\sum_\alpha(a_\alpha)_3a^\alpha=m_2\mathbf1.
\tag{13}
\]
In particular \(o(U_3)=-o(U_2)\). These are characteristic-zero physical-state calculations; no torsion-character value is divided.

Let
\[
\mathscr C_Q(q)=
\sum_\alpha\operatorname{Tr}_V((a_\alpha)_1(a^\alpha)_1q^{L_0}).
\]
The complete normal-product identity is
\[
\sum_\alpha(a_\alpha)_1(a^\alpha)_1
=o(U_4)-o(U_2)
-2\sum_{m\ge1}\sum_\alpha
(a_\alpha)_{1-m}(a^\alpha)_{m+1}.
\tag{14}
\]
The exceptional mode-pair \((2,0)\) commutator is
\(o(U_3)+2o(U_2)+o(U_1)=o(U_2)\); it is included explicitly in (14).

For every returned mode pair, rectangular cyclicity and the literal commutator give
\[
\begin{aligned}
&(1-q^m)\sum_\alpha
\operatorname{Tr}_V((a_\alpha)_{1-m}(a^\alpha)_{m+1}q^{L_0})\\
&\qquad=q^m\left(
mZ(U_2;q)+\frac{m^3-m}{6}m_2\mathscr P(q)\right).
\end{aligned}
\tag{15}
\]
The coefficient \((m^3-m)/6=\binom{m+1}{3}\) is its original integer coefficient. Therefore
\[
\boxed{
\mathscr C_Q
=Z(U_4)-(1+2H_1)Z(U_2)
-\frac{m_2}{3}(H_3-H_1)\mathscr P.
}
\tag{16}
\]
All traces and sums are coefficientwise finite on the actual grades.

## A Virasoro Ward identity packages the return

The primary commutator and (13) imply
\[
L_1U_2=0,\qquad L_2U_2=2m_2\mathbf1.
\tag{17}
\]
For any rational quasiprimary weight-two state \(u\) with \(L_2u=\gamma\mathbf1\), the same ordinary-mode calculation gives
\[
\boxed{
Z(L_{-2}u;q)
=\left(q\frac d{dq}+2+4H_1\right)Z(u;q)
+\frac\gamma3(H_3-H_1)\mathscr P(q).
}
\tag{18}
\]
The diagonal term is \(q\frac d{dq}Z(u)\). The exceptional commutator contributes \(2Z(u)\). Each of the two returned mode families contributes
\[
\frac{q^m}{1-q^m}
\left(2mZ(u)+\frac{m^3-m}{6}\gamma\mathscr P\right).
\]
These give every term of (18); no modular one-point vanishing is assumed.

Applying (18) to (17) and substituting into (16), the full central return cancels with its displayed coefficient:
\[
\boxed{
\mathscr C_Q(q)
=\frac12Z(2U_4-L_{-2}U_2;q)
+\frac12q\frac d{dq}Z(U_2;q).
}
\tag{19}
\]
The original trace-adjoint formula gives
\[
Z_n(U_2)=\frac D{12}B(\omega,U_2)=\frac{m_2D}{6},
\]
and hence
\[
\boxed{
[q^n]\mathscr C_Q
=\frac12Z_n(2U_4-L_{-2}U_2)
+\frac{nm_2D}{12}.
}
\tag{20}
\]

## The projection denominators cancel from the remainder state

Equation (5) gives
\[
\nu_4=\frac1{12n}L_{-2}\omega+\frac12\gamma_4+U_4.
\tag{21}
\]
The derivative-current contribution to \(\nu_2\) is exactly zero:
\[
\sum_i(Tx_i)_1(Tx^i)
=-T\sum_i(x_i)_0x^i=0.
\]
The last contraction vanishes by antisymmetry of the current bracket and symmetry of its original coevaluation. Its conformal contribution is \(\omega/(6n)\), so
\[
\nu_2=\frac1{6n}\omega+U_2.
\tag{22}
\]
The same conformal descendant cancels in (21)–(22), proving
\[
\boxed{
2U_4-L_{-2}U_2
=2\nu_4-L_{-2}\nu_2-\gamma_4=\Xi_4.
}
\tag{23}
\]
Thus the final state (1) has no added \(1/(12n)\) or projection half. In fact its current term can be written using only the original weight-two coevaluation:
\[
\boxed{
\sum_i Tx_i\otimes Tx^i
=\sum_a e_a\otimes TL_1e^a,\qquad
\gamma_4=\sum_a(e_a)_{-1}(TL_1e^a).
}
\tag{23a}
\]
This is original coevaluation naturality for \(T^\star=L_1\). More explicitly, pairing the first tensor with \(u\otimes v\) gives \(B(L_1u,L_1v)=B(u,TL_1v)\), which is the pairing of the second tensor. Nondegeneracy over \(K\) proves the identity without an integral self-dual replacement or division by two. The operator \(TL_1:W\to W\) is an original integral endomorphism.

Consequently the remainder has the single-coevaluation expression
\[
\boxed{
\Xi_4=\sum_a\left(
(e_a)_{-1}\bigl((2I-TL_1)e^a\bigr)
-L_{-2}\bigl((e_a)_1e^a\bigr)\right).
}
\tag{23b}
\]
Every map applied to this coevaluation is an original integral mode or the original integral operator \(TL_1\). Therefore any already specified scalar that clears the original weight-two coevaluation into \(W\otimes_R W\) also clears \(\Xi_4\) into \(S_4\). No separate current-dual clearing is required. This conditional clearing statement neither enlarges that scalar nor identifies it with the distinct holomorphic coefficient \(\alpha\).

Also \(L_1U_4=3U_3\), whence
\[
L_1(2U_4-L_{-2}U_2)=6U_3-3TU_2=0.
\tag{24}
\]
Combining (20), the conformal contribution \(nD/12\), and (12), using \(m_2+1=d_2-d_1\), proves (3). This computation does not assume \(S_1=0\).

## Full-coevaluation formula without the rational splitting

A second exact expression keeps the original full weight-two coevaluation throughout. Write \(\nu_3=\sum(e_a)_0e^a\), \(\nu_1=\sum(e_a)_2e^a\). Then
\[
\nu_1=0,\qquad 2\nu_3=T\nu_2,\qquad
\sum_a(e_a)_3e^a=(d_2+2d_1)\mathbf1.
\tag{25}
\]
The last coefficient retains the positive-\(L_1\) contact of the complete adjoint. Its extra trace is
\[
\operatorname{Tr}_W(TL_1)
=\operatorname{Tr}_{S_1}(L_1T)=2d_1.
\]
Repeating (14)–(15) with this full coevaluation gives
\[
\boxed{
\operatorname{Tr}_V(\mathsf K(I)q^{L_0})
=Z(\nu_4)-(1+2H_1)Z(\nu_2)
-\frac{d_2+2d_1}{3}(H_3-H_1)\mathscr P.
}
\tag{26}
\]
Here \(\mathsf K(I)\) on each grade uses that grade's original weight-two zero-mode action.

The original adjoint also gives
\[
B(\omega,\nu_2)
=\operatorname{Tr}_W(2I-TL_1)=2(d_2-d_1).
\]
Indeed \(a_1\omega=2a-TL_1a\), and the additional current zero-mode adjoint term kills \(\omega\). Thus the exact critical form of (26) is
\[
\boxed{
\begin{aligned}
C_\Phi={}&Z_n(\nu_4)-\frac{D(d_2-d_1)}6
-2\sum_{m=1}^n\sigma_1(m)Z_{n-m}(\nu_2)\\
&-\frac{d_2+2d_1}{3}
\sum_{m=1}^n(\sigma_3(m)-\sigma_1(m))d_{n-m}.
\end{aligned}}
\tag{27}
\]
This expression retains all lower-grade one-point returns explicitly. It is available when arithmetic control of the original full coevaluation is more accessible than control of the single remainder state (1).

## The exact arithmetic boundary

The original selected creator condition on the stated odd-n, even-D branch is \(C_\Phi-3s\in4R\), where \(s=nD^2/12\). Formula (3) rewrites that same condition as
\[
\boxed{
\frac12Z_n(\Xi_4)
+\frac{nD(d_2-d_1)}{12}
+d_1A_n-\frac{d_1D}{24}
-\frac{nD^2}{4}\ \in4R.
}
\tag{28}
\]
This remains an equality in the original \(K/4R\). Neither \(\Xi_4\in S_4\) nor integrality or evenness of \(Z_n(\Xi_4)\) follows from the calculation. The one-half is retained. If a fixed original scalar already clears the required physical-dual product orders, only that scalar with its actual valuation may be used; it is not enlarged or identified with the separate holomorphic coefficient \(\alpha\).

For a physically skew original creator kernel, the original pair of operator conditions is
\[
Y-\mathsf K(Y)\in2\operatorname{End}_R(P),\qquad
\operatorname{Tr}(Y(Y-\mathsf K(Y)))\in4R.
\]
The new original-lattice trace-even lemma in [skew-conductor.md](skew-conductor.md) proves that the second condition follows from the first on this physically skew domain, without a perfect Gram hypothesis. The first condition is still unproved. Equation (6) identifies the exact conformal term and the actual current and primary representation terms that must cancel it. Formula (11) determines the trace of the current Casimir; it does not turn that operator into a scalar matrix. The quartic trace in (3) likewise does not replace the matrix-decorated primary sandwich. The actual integral current-moment description of its kernel and the correction conductor are given in [current-kernel.md](current-kernel.md).

The new bounded result is the specified state (1), complete trace formula (3), full-contact Ward form (27), and original operator decomposition (6)–(7). The remaining arithmetic input is a concrete quartic physical one-point trace and, for decorated kernels, the actual current and primary matrix actions. No universal congruence in (28), original incoming filling, or Lin–Pei divisibility theorem has been proved.

