# Charge-level Hermite localization with an explicit tail budget

Date: 2026-10-28. Cache batch: 007. Status: analytic deductions for the original undeformed physical operator; independent review remains outstanding. No numerical example, BFSS eigenvalue, or exclusion interval is computed.

## Scope and normalization

Fix a rank N >= 2, let d=N^2-1 and D=9d, and retain the whole physical Hilbert space, including both fermion parities and all rotation types. Let Q be any one real-unit-spinor massless supercharge in the normalization Q^2=H_N on gauge singlets. Its kinetic symbol squares to |p|^2/2. Write

\[
Q=Q_{\rm kin}+V_Q(X),\qquad
H_N=-\tfrac12\Delta+V_B+V_F,\qquad V_B\ge0.
\tag{1}
\]

The exact charge formula, the pointwise identity V_Q(X)^2=V_B(X)I, and the closed physical charge domain are those of the source [charge algebra](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/input/openai/threshold-bound-state/sections/02-algebra.tex), equation `eq:deformed-charge` at h=1,m=0, Proposition `prop:square`, and Lemma `lem:domains`. Only this canonical algebra/domain framework is used, not any claimed ground-state existence, positive-state existence, or higher-rank decay theorem.

Let \(\mathcal N\) be total bosonic oscillator occupation and set

\[
\mathcal O=-\Delta+|X|^2+1=2\mathcal N+D+1,
\qquad E_q=\mathbf1_{\{q\}}(\mathcal N),\quad
P_m=\sum_{q=0}^m E_q.
\tag{2}
\]

Every projection is tensored with the complete Clifford module and then restricted to exact gauge singlets. Some individual physical grades may vanish; no grade is replaced by selected scalar or fermion components. Q is gauge invariant and odd. The chosen single charge need not commute with the full rotation group, and no such commutation is used.

## Basis-independent bound on the full Yukawa operator

This replaces the coarse c_F=2688 used for SU(3) in batch 006 by a much smaller analytic upper bound. It is not asserted optimal.

In the trace-orthonormal color normalization, \(K_I=\operatorname{ad}(X_I)\) is real skew and

\[
\|K_I\|_{\rm HS}^2=2N\operatorname{Tr}(X_I^2).
\tag{3}
\]

The coefficient 2N follows from the adjoint Casimir in this normalization: on all complex matrices the trace of \((L_X-R_X)^*(L_Y-R_Y)\) is \(2N\operatorname{Tr}(XY)-2\operatorname{Tr}(X)\operatorname{Tr}(Y)\); the scalar subspace is annihilated and both matrices here are traceless. Restriction to the traceless real Hermitian space gives (3).

Use Majoranas \(\gamma=\sqrt2\psi\), with \(\{\gamma_j,\gamma_k\}=2\delta_{jk}\), and the real skew matrix

\[
\mathsf M_X=\sum_{I=1}^9 K_I\otimes\Gamma^I.
\]

Up to the irrelevant overall sign set by the real-bracket convention, the full Yukawa operator is \(-i\gamma^t\mathsf M_X\gamma/4\). Orthogonally block-diagonalize the real skew matrix into two-by-two blocks with nonnegative singular parameters \(\mu_j\). The corresponding commuting Clifford bilinears have eigenvalues \(\pm\mu_j/2\). On the entire irreducible Clifford module, all occupation choices are present. Therefore

\[
\|V_F(X)\|=\tfrac14\operatorname{Tr}|\mathsf M_X|.
\tag{4}
\]

The dimension of \(\mathsf M_X\) is 16d, and \(\operatorname{Tr}(\Gamma^I\Gamma^J)=16\delta_{IJ}\). Equations (3) and (4), followed by the trace/Frobenius inequality, give

\[
\|\mathsf M_X\|_{\rm HS}^2=32N|X|^2,
\qquad
\boxed{\|V_F(X)\|\le c_N|X|,\quad c_N=4\sqrt{2N(N^2-1)}.}
\tag{5}
\]

This is a pointwise ambient-fiber operator bound and consequently a valid bound on physical fields. No vacuum expectation, chosen fermionic state, or numerical Clifford truncation enters it. In particular c_3=16\sqrt3, instead of 2688.

If a normalized physical vector lies in D(Q) and obeys \(\|\rho u\|\le C\), \(\rho=(1+|X|^2)^{1/2}\), the separate nonnegative kinetic and quartic forms satisfy

\[
\tfrac12\|\nabla u\|^2+\langle u,V_Bu\rangle
\le\|Qu\|^2+c_N C.
\tag{6}
\]

For domain justification, first use compact radial cutoffs on u. The constant principal symbol gives \(Q(\chi_Ru)=\chi_RQu+[Q,\chi_R]u\) with commutator norm O(R^{-1}). Local ellipticity permits the compactly supported form identity. The negative Yukawa term is bounded by (5); weak lower semicontinuity and Fatou then prove (6). This argument does not subtract two divergent nonnegative forms.

Consequently an actual eigenvector \(H_Nu=eu\), e<=M, with the same moment bound has

\[
\boxed{\langle u,\mathcal O u\rangle\le
K_{N,M,C}:=2M+2c_N C+C^2.}
\tag{7}
\]

The same bound holds with M replaced by \((|a|+\epsilon)^2\) when \(\|(Q-a)u\|\le\epsilon\). In SU(3), the band budget conditional on the inherited first moment becomes

\[
K_M^{\rm new}=2M+32\sqrt3\,C_M+C_M^2.
\tag{8}
\]

The constant C_M itself is not made quantitative here. The earlier coefficient 5376 remains a valid coarse bound; (8) improves it without changing that premise.

## Two extra output shells for a charge residual

The kinetic term in Q is linear in momenta and its bracket term is quadratic in positions. The exact ladder identities immediately imply

\[
\boxed{E_rQE_q=0\quad\text{if }|r-q|>2,\qquad
(1-P_{m+2})QP_m=0.}
\tag{9}
\]

The identity survives physical gauge projection because both Q and the oscillator commute with the gauge action. This statement concerns Q, not H_N: the four-shell full Hamiltonian bandwidth proved in [batch 006](hermite-full-residual.md) is unchanged.

A useful explicit block norm is

\[
\boxed{\|QE_q\|\le (D+1)(q+2).}
\tag{10}
\]

Here is a proof which avoids enumerating color or Clifford coefficients. The elementary Hilbert--Schmidt commutator bound \(\|[A,B]\|_{\rm HS}\le2\|A\|_{\rm HS}\|B\|_{\rm HS}\) gives

\[
V_B=\tfrac12\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2
\le |X|^4.
\]

Since \(V_Q^2=V_B I\), \(\|V_Q(X)\|\le|X|^2\). Put \(t_q=2q+D\). For \(u\in\operatorname{Ran}E_q\), the scalar oscillator identity yields

\[
\|Q_{\rm kin}u\|=\tfrac12\sqrt{t_q}\|u\|,
\qquad
\||X|^2u\|^2\le(t_q^2+2D)\|u\|^2
\le(t_q+1)^2\|u\|^2.
\tag{11}
\]

For the second estimate, expand \(\|(-\Delta+|X|^2)u\|^2\); its mixed real part is \(2\int|X|^2|\nabla u|^2-2D\|u\|^2\). The first estimate follows from the kinetic symbol and \(\langle u,-\Delta u\rangle=t_q\|u\|^2/2\) on one total grade. Thus

\[
\|Qu\|\le\left(t_q+1+\tfrac12\sqrt{t_q}\right)\|u\|
\le\tfrac54(t_q+1)\|u\|
\le(D+1)(q+2)\|u\|,
\]

where D>=27. This proves (10). The bound is deliberately coarse but uniform over the whole physical grade and all unit-spinor charges.

## Smooth occupation partition and its full commutator

Fix an integer n>=2 and define a scalar angle on nonnegative integers by

\[
\vartheta_n(q)=
\begin{cases}
0,&q\le n,\\
\pi(q-n)/(2n),&n<q<2n,\\
\pi/2,&q\ge2n.
\end{cases}
\qquad
\chi_n=\cos\vartheta_n(\mathcal N),\quad
\xi_n=\sin\vartheta_n(\mathcal N).
\tag{12}
\]

Then \(\chi_n^2+\xi_n^2=1\), \(\chi_n\mathcal H\subset\operatorname{Ran}P_{2n}\), and \(\xi_n\) vanishes on occupations at most n. Both functions are Lipschitz with constant at most \(\pi/(2n)\). Let

\[
\mathcal E_n=\mathbf1_{[n-2,2n+2]}(\mathcal N),\qquad
A_N=512\pi^2(D+1)^2,\qquad L_n=2n+D-3.
\tag{13}
\]

The bounded commutators satisfy

\[
\boxed{
\|[Q,\chi_n]u\|^2+\|[Q,\xi_n]u\|^2
\le A_N\|\mathcal E_nu\|^2
\le\frac{A_N}{L_n}\langle u,\mathcal O u\rangle.
}
\tag{14}
\]

Indeed, a commutator block is \((f(q)-f(r))E_rQE_q\). It vanishes unless |r-q| is 1 or 2 and the input q lies in the displayed enlarged transition band. In that band q+2<=2n+4<=4n. Equations (9)--(10) therefore bound each block by \(4\pi(D+1)\). For each fixed shift r-q, input grades and output grades are respectively orthogonal, so the corresponding band operator has the same bound. There are precisely four off-diagonal shifts, not a number growing with n. Hence each full commutator has norm at most \(16\pi(D+1)\) on \(\mathcal E_n\), and is zero on its orthogonal complement. Squaring and summing the two commutators proves the first inequality in (14). On \(\mathcal E_n\), \(\mathcal O\ge L_n\), proving the second.

Boundedness of these commutators implies that the cutoffs preserve D(Q); they also preserve D(\(\mathcal O^{1/2}\)) because they commute with \(\mathcal O\). All estimates first hold on the finite physical Hermite span and extend by closure. This retains both upward and downward charge transitions and all physical fermionic output. It is not a scalar cutoff-current argument in physical position.

## Explicit approximation of a compact charge eigenvector

Suppose \(Qu=au\), \(\|u\|=1\), and \(\langle u,\mathcal O u\rangle\le K\). Set \(L_n^+=2n+D+3\). For \(L_n^+>K\),

\[
\|\chi_nu\|^2\ge1-K/L_n^+,
\qquad
\|(Q-a)\chi_nu\|^2
\le A_N K/L_n.
\tag{15}
\]

The lost mass is supported on occupations at least n+1, and the residual is exactly \([Q,\chi_n]u\). Thus the normalized finite physical vector \(v_n=\chi_nu/\|\chi_nu\|\) obeys

\[
\boxed{
\|(Q-a)v_n\|^2\le
\frac{A_N K}{L_n(1-K/L_n^+)},\qquad
\langle v_n,\mathcal O v_n\rangle\le
\frac{K}{1-K/L_n^+}.
}
\tag{16}
\]

Unlike the Hamiltonian-degree-four sharp truncation, this uses only the oscillator form moment. It supplies an explicit charge-residual O(n^{-1/2}) upper bound once K is known, with no second or fourth spatial moment. The trial vector itself is not numerically available from this existence argument.

For an actual positive-energy eigenspace, Q has eigenvalues \(\pm\sqrt e\). Another normalized supercharge interchanges the signs. Hence both signs occur whenever that eigenspace is nonzero. If a moment bound holds on the whole energy eigenspace, it applies to these charge eigenvectors too. This is the precise bridge from the physical point-spectrum question to (16).

## Use and boundary

The [compact charge certificate](compact-charge-certificate.md) uses (14) to give a two-sided finite-dimensional enclosure for a compactness-penalized full charge residual. The algebraic constants in (5), (10), and (14) are explicit at every fixed rank and use no inherited eigenstate moment constant. Only the application of a prescribed K to every SU(3) band eigenvector uses the old qualitative C_M.

No scalar compression energy, finite penalty eigenvalue, or isolated small residual is identified with an original BFSS eigenvalue. No example calculation or numerical spectral test was needed for this batch. The new progress is the complete-domain localization estimate and the first-principles Yukawa bound; the original point-spectrum assertion remains unresolved.
