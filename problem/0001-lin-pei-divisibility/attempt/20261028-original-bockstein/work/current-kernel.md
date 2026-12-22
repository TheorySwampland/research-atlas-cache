# The actual skew creator kernel is a current-moment orthogonal lattice

Research date: 2026-10-29 UTC. This note makes the remaining skew creator domain explicit, using the original current zero modes and the new integral half-trace pairing. On the hard dyadic branch, it also gives an exact integral criterion for correcting a specified skew endomorphism into that domain. It does not assert that the remaining exchange congruence is satisfied or identify a new ordinary sphere character with the physical half-cap.

The original critical lattice is \(P=S_n\), its integral physical form is \(B_P\), and \(E=\operatorname{End}_R(P)\). All physical duals, state lattices, grades, and the fixed clearing factor remain. The root input \(R\) is a characteristic-zero dyadic DVR, possibly ramified.

## An integral current moment on the full skew lattice

Write
\[
\mathfrak o=E\cap\{Y\in\operatorname{End}_K(P_K):Y^\star=-Y\},
\qquad
\mathfrak j=S_1,
\qquad j(x)=x_0|_P.
\tag{1}
\]
The original current adjoint gives \(j(x)\in\mathfrak o\) for each actual \(x\in\mathfrak j\). By [skew-conductor.md](skew-conductor.md), the form
\[
b_{\mathrm{sk}}(Y,Z)=-\tfrac12\operatorname{Tr}_P(YZ)
\tag{2}
\]
is integral on the full original \(\mathfrak o\), without assuming that \(B_P\) is perfect or that a skew operator is a primal wedge.

Consequently the following is an actual integral map to the original functional dual:
\[
\boxed{
\mathfrak m:\mathfrak o\longrightarrow\mathfrak j^\vee,
\qquad
\mathfrak m(Y)(x)
=b_{\mathrm{sk}}(Y,j(x))
=-\tfrac12\operatorname{Tr}_P(Yx_0).
}
\tag{3}
\]
The half is an evaluated integral characteristic of the original operator lattice, proved in the cited note. It is not a division of a torsion value, a replacement of the physical form, or a redefinition of the marked scalar.

Let \(\beta_1:\mathfrak j_K\to\mathfrak j_K^*\) be the original physical current pairing, and retain the complete weight-two OPE adjoint
\[
B(\Phi Y,a)=\operatorname{Tr}_P(Y\rho(a)),
\qquad \rho(a)=a_1|_P.
\tag{4}
\]
Then
\[
\boxed{
B(\Phi Y,a)=\mathfrak m(Y)(L_1a),
\qquad
\Phi Y=T\beta_1^{-1}\mathfrak m(Y),
\qquad Y\in\mathfrak o.
}
\tag{5}
\]

To prove this, use the complete positive-coordinate adjoint
\(\rho(a)^\star=\rho(a-TL_1a)\), not a quasiprimary approximation. Taking a transpose inside the finite trace gives
\[
2\operatorname{Tr}(Y\rho(a))
=\operatorname{Tr}\bigl(Y\rho(TL_1a)\bigr)
=-\operatorname{Tr}\bigl(Y(L_1a)_0\bigr).
\]
Equation (3) gives the first identity in (5), and the original adjunction \(T^\star=L_1\) gives the second. These are equalities over \(K\) whose values on original states are integral by (3); no integer is canceled in a coefficient torsion module.

The state \(\beta_1^{-1}\mathfrak m(Y)\) belongs to the original physical current dual \(S_1^\#\). Its translation in (5) belongs to the original weight-two dual because its pairing with \(a\in S_2\) is the integral functional \(\mathfrak m(Y)(L_1a)\). Neither of these dual states is promoted to a primal current.

Since \(L_1T=2I\) on \(S_{1,K}\), \(T\) is injective there. Thus the actual skew creator kernel has the exact description
\[
\boxed{
\mathfrak k:=\mathfrak o\cap\ker\Phi
=\ker\mathfrak m
=j(\mathfrak j)^{\perp_{b_{\mathrm{sk}}}}\cap\mathfrak o.
}
\tag{6}
\]
Its trace-zero condition is automatic for physically skew integral endomorphisms. The full weight-two condition therefore reduces precisely to current-moment orthogonality on this domain. It does not set the current Casimir sandwich in \(\mathsf K\) to zero.

## The critical current Gram is known at the original normalization

Put \(d_\ell=\operatorname{rank}_R S_\ell\), \(D=d_n\), and
\[
A_n=\sum_{m=1}^n\sigma_1(m)d_{n-m}.
\tag{7}
\]
The original normal-product trace and the actual critical trace \(\Phi(I)=D\omega/12\) give
\[
\operatorname{Tr}_P(x_0y_0)
=\left(2A_n-\frac D{12}\right)B(x,y).
\tag{8}
\]
All positive-current returns are included in \(A_n\). An independent derivation is retained in [exchange-trace.md](exchange-trace.md). This is also the existing critical trace formula of [current-quadratic-arithmetic.md, equation (1)](https://github.com/TheorySwampland/research-atlas-cache/blob/9b24c4c3987d0169b05fe0c430371b2c59965fd1/problem/0001-lin-pei-divisibility/attempt/20261027-selected-source/work/current-quadratic-arithmetic.md), with its current convention \(\kappa=-B|_{S_1}\). That source is used read-only and under the same original critical-trace hypotheses.

Combining (2) and (8) gives the Gram of the actual embedding into the skew operator lattice:
\[
\boxed{
b_{\mathrm{sk}}(j(x),j(y))
=\left(\frac D{24}-A_n\right)B(x,y).
}
\tag{9}
\]
In particular the complete bilinear form \((D/24)B|_{S_1}\), not just its diagonal values, is integral whenever the original current form is integral. This follows because both \(b_{\mathrm{sk}}(j(x),j(y))\) and \(A_nB(x,y)\) are integral. It does not assert that \(D/24\) itself is integral.

Now specialize to \(D=2d\) with \(d\) odd. Define
\[
u_n=\frac{d-12A_n}{3}\in R^\times.
\tag{10}
\]
The numerator is an odd integer, so this is a unit even when \(R\) is ramified. Equation (9) is exactly
\[
\boxed{
b_{\mathrm{sk}}(j(x),j(y))=u_n h_1(x,y),
\qquad h_1(x,y):=B(x,y)/4.
}
\tag{11}
\]
Integrality of \(h_1\) follows from (9)–(11); it is also already part of the supplied simultaneous seed's stronger form divisibility. Here \(h_1\) denotes the matrix of a calculated existing operator pairing, after removing its unit factor. The original physical current form remains \(B\).

Since \(B\) is generically nondegenerate on \(S_1\), (11) proves that \(j_K\) is injective on this branch. In particular
\[
\dim_K\mathfrak k_K
=\frac{D(D-1)}2-d_1.
\tag{12}
\]
This rank statement concerns the actual critical representation, rather than a chosen abstract copy of the current algebra. For \(S_1=0\), the moment map is zero and \(\mathfrak k=\mathfrak o\).

## An actual current correction and its exact obstruction

Let \(\beta_{h_1}:\mathfrak j\to\mathfrak j^\vee\) be the integral map defined by (11). For a specified \(Y\in\mathfrak o\), ask whether an actual current \(v\in S_1\) can correct it to the original creator kernel:
\[
Y^\circ=Y-j(v)\in\mathfrak k.
\tag{13}
\]
This is equivalent to the exact original-lattice equation
\[
\boxed{
u_n\beta_{h_1}(v)=\mathfrak m(Y).
}
\tag{14}
\]
Thus the complete obstruction to this particular correction is the computed class
\[
\boxed{
[\mathfrak m(Y)]\in
\mathfrak j^\vee/u_n\beta_{h_1}(\mathfrak j).
}
\tag{15}
\]
No extra clearing is permitted or needed to state this test. If the class is nonzero, no integral current zero-mode correction of the form (13) exists. If it is zero, the solution is unique because \(\beta_{h_1}\) is injective, and (13) is an actual integral physically skew creator-kernel endomorphism. Its ordinary creator is obtained from its original matrix coefficients. This does not yet certify its full exchange cap.

If \(h_1\) is unimodular on the *actual* current lattice, (14) is solvable for every \(Y\in\mathfrak o\). It gives an integral orthogonal projector
\[
\Pi_{\rm cur}(Y)
=j\bigl((u_n\beta_{h_1})^{-1}\mathfrak m(Y)\bigr),
\qquad
\boxed{\mathfrak o=j(S_1)\mathbin\perp\mathfrak k.}
\tag{16}
\]
The stated inverse is integral precisely under this verified hypothesis. If \(h_1\) is nonunimodular, only the pointwise image test (15) is available; the projector over \(K\) cannot be used as an integral source map. This retains the original current Gram conductor rather than replacing it by a perfect lattice.

The kernel condition (6) kills \(\operatorname{Tr}(Yx_0)\). It does not kill the higher terms of \(\kappa_{n,Y}(x)\) in [decorated-period.md](decorated-period.md), nor their translation and Virasoro transport cycles. The correction (13) therefore removes exactly the actual weight-two moment, not every incoming contact.

## The full linear exchange test still has a current component

For \(Y\in\mathfrak k\), the new cap theorem in [skew-conductor.md](skew-conductor.md) reduces the complete skew creator-face cap condition to
\[
A_Y=Y-\mathsf K(Y)\in2\mathfrak o.
\tag{17}
\]
Even when (16) exists, \(\mathsf K\) has not been proved to preserve \(\mathfrak k\). In that case the exact two components of (17) are
\[
\boxed{
\Pi_{\rm cur}\mathsf K(Y)\in2j(S_1),
\qquad
Y-(I-\Pi_{\rm cur})\mathsf K(Y)\in2\mathfrak k.
}
\tag{18}
\]
The projectors are evaluated over \(K\) when applied to a possibly fractional exchange value; both displayed landing conditions are required. The first is equivalently
\[
\mathfrak m(\mathsf K(Y))
\in2u_n\beta_{h_1}(S_1),
\tag{19}
\]
where \(\mathfrak m\) is extended rationally. For unimodular \(h_1\), the right side is \(2S_1^\vee\).

The original trace self-adjointness of \(\mathsf K\) gives the useful exact evaluation
\[
\mathfrak m(\mathsf K(Y))(x)
=b_{\mathrm{sk}}\bigl(Y,\mathsf K(j(x))\bigr).
\tag{20}
\]
Orthogonality to \(j(S_1)\) cannot be substituted for orthogonality to the different actual matrices \(\mathsf K(j(x))\). Thus (18) does not assume an unproved invariant current block for the exchange operator.

## The conformal summand can be split without changing the original seed

There is a separate integral splitting useful on odd \(n\). The supplied original weight-two form satisfies \(B(S_2,S_2)\subset4R\) and \(B(\omega,\omega)=12n\). Since \(3n\) is a dyadic unit, the actual map
\[
p_\omega(a)=\frac{B(\omega,a)}{12n}\omega
=\frac{(B/4)(\omega,a)}{3n}\omega
\tag{21}
\]
is an integral self-adjoint idempotent on the original \(S_2\). Therefore
\[
\boxed{S_2=R\omega\mathbin\perp U,
\qquad U=S_2\cap\omega^\perp.}
\tag{22}
\]
No perfect Gram condition is imposed on \(U\). This particular splitting does not justify the further rational projector \(TL_1/2\) on \(S_2\); its integrality remains a separate question.

Keep the original physical dual on \(U\), and denote its complete exchange contraction by \(\mathsf K_U\). Since \(\rho(\omega)=nI\) on \(P\), (22) gives the exact original decomposition
\[
\boxed{
\mathsf K(Y)=\frac n{12}Y+\mathsf K_U(Y),
\qquad
C_\Phi=\frac{nD}{12}+C_U,
\quad C_U=\operatorname{Tr}_P\mathsf K_U(I).
}
\tag{23}
\]
It follows that the unscaled skew condition (17) requires
\[
\boxed{
\mathsf K_U(Y)-\frac{12-n}{12}Y\in2E.
}
\tag{24}
\]
For a primitive actual skew \(Y\) and odd \(n\), its coefficient \((12-n)/12\) has exactly the original quarter denominator at two. An integral nonconformal contraction cannot satisfy (24) for that direction; the necessary cancellation must be computed with the original fractional duals. This is a condition on the specified coefficient prescription, not a proof that the VOA branch itself is impossible.

The complete selected creator separately requires \(C_\Phi-3s\in4R\), with \(s=nD^2/12\). Its equivalent nonconformal condition is
\[
\boxed{
C_U\equiv 3s-\frac{nD}{12}\pmod{4R}.
}
\tag{25}
\]
On \(D=2d\), odd \(n,d\), the right side is \(nd(6d-1)/6\), a unit divided by two. Thus the selected cap closure needs an actual fractional nonconformal contribution. Calling that contribution integral without proof would obstruct this prescribed comparison rather than complete it.

## Remaining physical input

Equations (5)–(6) identify the actual skew creator kernel; (14)–(16) construct a legitimate current correction whenever its original Gram image test permits it. Equations (18)–(20) retain the full exchange mixing, and (23)–(25) state its required nonconformal conductor at the original normalization.

None of these equations proves the exchange obstruction vanishes, constructs the full incoming current and merge coherences, or supplies the missing selected physical Bockstein. The scalar sphere obstruction from [source-relation.md](source-relation.md) remains in force. The original fixed \(\alpha\), full secondary cap and all dual conductors remain unchanged; the hard dyadic branch, universal \(\mathcal T_2\) integrality and the complete Lin–Pei proposition remain unresolved.
