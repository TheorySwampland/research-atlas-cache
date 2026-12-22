# The complete weight-two period is a top-functional source class

Research date: 2026-10-29 UTC. This note proves an unconditional original-source reduction that closes the proposed conformal sphere-character route: every complete weight-two period \(\Theta_{k,a}\) is an explicitly computable integer multiple of its actual vacuum top cycle \(q_a\), modulo a specified finite original two-current boundary. In particular, the canonical conformal \(W_n\) is a multiple of \(q_\omega\) in the original sphere \(H_1\). Any genuine character satisfying physical grading therefore has \(\chi(W_n)=0\), without an added endpoint Hasse lift.

The proof uses the original complete collision formula, both endpoint sums, literal coevaluation, and divided translations of an actual state. It does not multiply the selected source by two, divide a nonunit, change physical grade, introduce a different homology group, or enlarge the clearing coefficient. This is a source obstruction to the requested character construction; it does not prove the physical selected half-cap equals that character or settle Lin–Pei.

## Original source and the full collision row

Fix the complete original sphere complex
\[
C=C_\bullet^{\mathrm{sp}}(S;S^\vee,S),\qquad H=H_1(C),
\]
with all original Hasse relations, unit and actual residue boundaries. Write
\[
Q(u,m;\varphi)=[u;m;\varphi;\mathbf1]\qquad(m\ge0)
\]
for a total-degree-zero vacuum-right cycle.

The inherited seed hypotheses used in the proof are explicit: \(R\) is the original characteristic-zero DVR; the nonnegative grades \(S_m\) are finite free, \(S_0=R\mathbf1\); all displayed state modes and \(T^{[j]}\) preserve the original integral seed; \(L_1S_1=0\); and the original invariant form is generically nondegenerate on each grade. No perfect integral pairing or rationality-to-integral-vanishing assertion is added. “Without an endpoint hypothesis” below is under these fixed original seed assumptions, not a statement about arbitrary vertex algebras with those inputs removed.

The original full two-current collision identity is
\[
\begin{aligned}
d_2\!\left(
\frac{z_2^\mu}{z_1-z_2}\,
u\otimes v\otimes\eta\otimes\mathbf1
\right)
={}&-Q(u_{-1}v,\mu;\eta)\\
&+\sum_{j\ge0}Q(v,\mu+j;\eta u_{-j-1})\\
&+\sum_{j\ge0}Q(u,j;\eta v_{\mu-j-1}).
\end{aligned}
\tag{1}
\]
The collision has its original minus sign. The last two sums are the two retained endpoint families. Every sum is finite on the stated original state and dual. Equation (1) is [holomorphic-cycle-period.md, equation (10)](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/holomorphic-cycle-period.md); its integral Hasse relation is
\[
Q(T^{[h]}u,m;\varphi)
=(-1)^h\binom mh Q(u,m-h;\varphi).
\tag{2}
\]
For \(0\le m<h\), the coefficient in (2) is literally zero. No negative-index vacuum defect is introduced.

The exact current functional needed below is
\[
\kappa_k(x)
=\sum_i\eta_i\bigl((v_i)_0x\bigr)
=\operatorname{Tr}_{S_k}\bigl(v\longmapsto v_0x\bigr),
\quad x\in S_1,
\tag{3}
\]
where \(v_i,\eta_i\) is the full original frame of \(S_k\). The complete integral current-trace lemma proves
\[
\boxed{\kappa_k=0\quad\text{as an original }R\text{-linear functional}.}
\tag{4}
\]
This is [theta-period-trace-source.md, equations (6)–(9)](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/theta-period-trace-source.md). Its short proof can be retained here. Since \(L_1S_1=0\), the original generically nondegenerate form gives \(x_0^\dagger=-x_0\). Thus \(\operatorname{Tr}_{S_k}x_0=0\) in the torsion-free ring \(R\), with no perfect integral Gram assumption. Put
\[
A_\ell(q)=\operatorname{Tr}_S(T^{[\ell]}x_\ell q^{L_0}).
\]
The full current commutator \([x_m,T]=m x_{m-1}\), integral state divided translations, and rectangular trace cyclicity give
\[
x_\ell T^{[\ell]}
=\sum_{j=0}^{\ell}\binom{\ell}{j}T^{[j]}x_j,\qquad
(1-q^\ell)A_\ell
=q^\ell\sum_{j<\ell}\binom{\ell}{j}A_j.
\]
Since \(A_0=0\), induction gives \(A_\ell=0\). Finally, the complete skew-symmetry identity is
\[
v_0x=\sum_{\ell\ge0}(-1)^{\ell+1}T^{[\ell]}x_\ell v.
\]
Each coefficient is a finite sum; taking its actual grade trace proves (4). Every divided translate and the entire current endpoint have been retained. Only formal-series units \(1-q^\ell\) are inverted. Equation (4) is therefore a proved zero of the whole endpoint functional, not a chosen deletion of an endpoint.

## Actual return cycles for an arbitrary weight-two state

Let \(a\in S_2\), with no quasiprimary or current-free assumption, and set
\[
q_a=Q(a,1;\varphi_0).
\tag{5}
\]
For \(r\ge2\), \(m\ge r\), use an original full frame \(w_j,\psi_j\) of \(S_m\) and define
\[
\boxed{
\mathfrak e_{a;r,m}
=\sum_j Q(w_j,r-1;\psi_j a_{1-r}).
}
\tag{6}
\]
This is an actual cycle. The mode \(a_{1-r}\) maps \(S_{m-r}\) into \(S_m\), so the dual in (6) is the literal dual of the correct original grade. Set \(\mathfrak e_{a;r,m}=0\) when \(m<r\). The contraction in (6) is independent of the frame.

On any genuine normalized extension,
\[
\chi([\mathfrak e_{a;r,m}])
=[q^m]\operatorname{Tr}_S(a_{1-r}X_rq^{L_0}),
\qquad X_r(v)=v_{r-1}e.
\tag{7}
\]
Equation (7) is a useful interpretation, but the chain calculation below does not rely on constructing a universal extension.

The original period itself has the literal coevaluation identity
\[
\boxed{
\Theta_{k,a}
=\sum_i Q(a_{-1}v_i,1;\eta_i)
=\mathfrak e_{a;2,k+2}.
}
\tag{8}
\]
The second equality follows by expanding \(a_{-1}:S_k\to S_{k+2}\) in the two actual dual frames. It is rectangular coevaluation in the original lattices, not a scalar trace replacement.

## A descending physical-grade boundary

Put
\[
a^{(r)}=T^{[r-2]}a\in S_r.
\tag{9}
\]
The original state Hasse identity gives
\[
(a^{(r)})_{-1}=a_{1-r},\qquad
(a^{(r)})_{-j-1}
=\binom{r+j-2}{r-2}\,a_{1-r-j}.
\tag{10}
\]
In particular, no rational derivative or factorial denominator has been introduced: \(T^{[r-2]}a\) is already an original integral state.

For \(k\ge1\), define the explicit original two-current chain
\[
\boxed{
\mathcal B_{a;r,k}
=\sum_i
\frac{z_2^{r-1}}{z_1-z_2}\,
a^{(r)}\otimes v_i\otimes\eta_i\otimes\mathbf1.
}
\tag{11}
\]
It uses the complete grade-\(k\) coevaluation. Apply (1) with \(\mu=r-1\).

The collision is
\[
-\sum_iQ(a_{1-r}v_i,r-1;\eta_i)
=-\mathfrak e_{a;r,k+r},
\tag{12}
\]
by literal rectangular coevaluation.

The first endpoint sum, using (10), is exactly
\[
\sum_{s=r}^{k}\binom{s-2}{r-2}\mathfrak e_{a;s,k}.
\tag{13}
\]
Terms with \(s>k\) have negative original dual grade, so are zero. No state or dual conductor is replaced.

The second endpoint sum is retained before simplifying:
\[
\sum_{i,j\ge0}
Q(a^{(r)},j;\eta_i(v_i)_{r-j-2}).
\tag{14}
\]
For \(j<r-2\), (2) makes the term zero. For \(j=r-2\), it is
\[
(-1)^r Q(a,0;\kappa_k).
\]
For \(j=r-1\), it is
\[
(-1)^r(r-1)d_kq_a,\qquad d_k=\operatorname{rank}_R S_k.
\]
For \(j\ge r\), the functional would have grade \(r-j-1<0\), so it is zero by its original support. The current contribution is then zero by (4), after its full expression has been retained.

Consequently
\[
\boxed{
d_2\mathcal B_{a;r,k}
=-\mathfrak e_{a;r,k+r}
+\sum_{s=r}^{k}\binom{s-2}{r-2}\mathfrak e_{a;s,k}
+(-1)^r(r-1)d_kq_a.
}
\tag{15}
\]
The right side contains every actual collision and endpoint term of (11). This is a chain equality in the original \(C_1\), with its original Hasse quotient.

The vacuum case is handled directly, retaining the unit:
\[
\begin{aligned}
\mathfrak e_{a;r,r}
&=Q(a_{1-r}\mathbf1,r-1;\varphi_0)\\
&=Q(T^{[r-2]}a,r-1;\varphi_0)
=(-1)^r(r-1)q_a.
\end{aligned}
\tag{16}
\]
It needs no new unit relation and no auxiliary filling. One may put \(\mathcal B_{a;r,0}=0\) for the recursion below, with (16) as its separate literal base case.

The essential new feature of (15) is its strict decrease in the original coevaluation grade: the left return uses grade \(k+r\), whereas every return on the right uses grade \(k\). This is an actual relation between two original graded source expressions. It is not a change to the homological degree, physical grading, or chosen target.

## Explicit coefficient and finite primitive

Define integers \(b_{r,m}\), independent of the particular \(a\), by
\[
b_{r,m}=0\quad(m<r),\qquad
b_{r,r}=(-1)^r(r-1),
\tag{17}
\]
and, for \(m>r\),
\[
\boxed{
b_{r,m}
=(-1)^r(r-1)d_{m-r}
+\sum_{s=r}^{m-r}\binom{s-2}{r-2}b_{s,m-r}.
}
\tag{18}
\]
Every term on the right has lower physical grade. Thus (17)–(18) are a finite, exact integer recursion using only the original graded ranks.

Define original two-chains \(\mathcal P_{a;r,m}\) by zero for \(m\le r\), and for \(m>r\) by
\[
\boxed{
\mathcal P_{a;r,m}
=\sum_{s=r}^{m-r}\binom{s-2}{r-2}
\mathcal P_{a;s,m-r}
-\mathcal B_{a;r,m-r}.
}
\tag{19}
\]
Induction using (15) and (16) gives the chain-level identity
\[
\boxed{
\mathfrak e_{a;r,m}
=b_{r,m}q_a+d_2\mathcal P_{a;r,m}.
}
\tag{20}
\]
This is a specified finite original primitive; its existence is not inferred from a choice of character or from generic rationality.

Set
\[
\lambda_k=b_{2,k+2},\qquad
\mathcal L_{a,k}=\mathcal P_{a;2,k+2}.
\tag{21}
\]
Equations (8) and (20) now prove the full weight-two result:
\[
\boxed{
\Theta_{k,a}=\lambda_kq_a+d_2\mathcal L_{a,k}.
}
\tag{22}
\]
The scalar \(\lambda_k\) depends on the actual rank sequence \(d_0,d_1,\ldots,d_k\). It is not an independently assigned physical value. The same integers work for every actual weight-two \(a\) because every mode-dependent contribution has been kept in the explicit primitive, and the remaining current functional (3) is identically zero.

For the conformal choice \(a=\omega\), the earlier source-defect cycles therefore all reduce to multiples of \(q_\omega\). Their actual endpoint-lift interpretation remains valid, but they cannot detect the selected conformal half-value after physical grading has been imposed. Higher endpoint existence is no longer needed for this selected vanishing statement.

## The complete selected incoming period

Retain the canonical full-coevaluation period
\[
W_n=\frac D6\sum_{k=0}^{n-2}(n-k-1)\Theta_{k,\omega}.
\tag{23}
\]
The weights in (23) are those of the original trace-adjoint incoming chain, with every original lower dual and opposite-endpoint reflection preserved. They are not chosen here.

On the requested branch \(D=2d\) with odd \(d\), \(D/6=d/3\in R^\times\). Define
\[
\Lambda_n=\frac D6\sum_{k=0}^{n-2}(n-k-1)\lambda_k,
\qquad
\mathcal B_n^{\mathrm{sel}}
=\frac D6\sum_{k=0}^{n-2}(n-k-1)\mathcal L_{\omega,k}.
\tag{24}
\]
The original local coefficient \(D/6\) is retained unchanged. Then
\[
\boxed{
W_n=\Lambda_nq_\omega+d_2\mathcal B_n^{\mathrm{sel}}.
}
\tag{25}
\]
This is an explicit finite original-source relation. For \(n=1\), the sum is empty and the statement has the literal empty-sum interpretation.

The actual stress boundary \(2q_\omega=d_2B_\omega^{(2)}\) remains a separate relation. Nothing in (25) divides it by two or declares \(q_\omega\) to be a boundary.

For every genuine character of the original sphere source,
\[
\boxed{\chi(W_n)=\Lambda_n\chi(q_\omega).}
\tag{26}
\]
Consequently physical grading alone, meaning the actually proved condition \(\chi(q_\omega)=0\), forces
\[
\boxed{\chi(W_n)=0.}
\tag{27}
\]
This applies to arbitrary coefficient modules, not only characters killed by two, and does not depend on the torsion exponent of the entire character. It requires no \(D_2\), no higher endpoint state, and no current-free or weight-two strong-generation premise.

## Consequence for the requested Bockstein construction

Suppose an integral original cochain \(c_{\mathrm{phys}}:C_2\to R\) and rational primitive \(f:C_1\to K\) respect the complete original source and satisfy \(fd_2=c_{\mathrm{phys}}\). If the actual physical stress calculation gives \(f(q_\omega)\in R\), evaluating (25) gives
\[
\boxed{
f(W_n)
=\Lambda_nf(q_\omega)+c_{\mathrm{phys}}(\mathcal B_n^{\mathrm{sel}})
\in R.
}
\tag{28}
\]
Thus this entire ordinary-sphere Bockstein format cannot simultaneously yield
\[
\chi(q_\omega)=0,\qquad
\chi(W_n)=\frac{n^2D^2}{24}\pmod R
\]
on odd \(n\), \(D=2d\) with odd \(d\): the required right side is
\[
\frac{n^2d^2}{6}\pmod R\ne0.
\]
The obstruction is (25), including its specified integral two-chain, rather than an assertion that every sphere character is zero. Other original classes and nonconformal top functionals may still be detected.

The retained opposite physical cap \(n^2D^2/24\) is not set to zero by this proof. Its identification with a physically graded ordinary-sphere character on \(W_n\) is precisely what (28) excludes on the stated branch. Neither the secondary cap nor the complete mixed wedge/exchange packet is removed.

## Scope of the route change

The new relation is proved entirely in the complete original sphere source. It diagnoses a failure of the proposed passage from the retained physical half-cap to the specified ordinary \(H_1\) character. A construction that supplies a nonzero value on (23) must fail at least one concrete original requirement: the full collision identity (1), its original Hasse relation, the proved current endpoint (4), integrality of \(fd_2\), or the physical stress condition. Changing the coefficient conductor cannot repair (25).

For a different weight-two state \(a\), the surviving ordinary period is exactly the actual top-functional value \(\chi(q_a)\) in (22). Thus replacing the conformal state by another weight-two scalar observation does not create a new higher trace mechanism; its full source is already reduced to that top row. Any successful new mechanism must be supplied by genuinely additional physical source data and evaluated at the original normalization. This note does not choose an auxiliary character, redefine a selected value, move the target to another homological degree, or assume that such a new mechanism exists.

The fixed holomorphic \(\alpha\) row, all incoming corrections, original dual and Gram lattices, physical vacuum normalization, full wedge/exchange and secondary cap remain. No new universal integral evaluation of \(\mathcal T_2=nD^2/12\) has been obtained. The original Lin–Pei divisibility conjecture remains unresolved.

