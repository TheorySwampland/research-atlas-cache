# A Pauli-weight absorption hierarchy and a sharper difference-current bound

Date: 2026-10-31 (Asia/Shanghai); attempt started 2026-10-30. Status: analytic derivation, not independently reviewed. No numerical calculation is used. This note continues the source and contact estimates at reference commit `7b7fd2ff9a22eb2d646826bff4c6f459dd502062`. It does not prove the original stationary KPZ limit.

## Result

Let an interval contain \(L\geq1\) physical qubits, let \(c=s+1/2\) be the size of each fresh spin-\(s\) carrier, and let \(\Gamma_{r,c,I}\) be the complete auxiliary source after \(r\geq1\) carrier rows and physical trace. All Hilbert–Schmidt norms and traces are normalized. Two bounds hold, with absolute constants whose displayed dependence on the minimum Pauli weight is harmless:

\[
\boxed{\|\Gamma_{r,c,I}(P)\|_2^2
\leq C_m\left(\frac{L^4r}{c^2}\right)^m\|P\|_2^2}
\tag{1}
\]

if every Pauli word in \(P\) has weight at least \(m\). The right side may always be replaced by its minimum with \(\|P\|_2^2\).

There is an additional, non-weight condition with the same order as weight three. Set
\(Q_I^\alpha=\sum_{x\in I}\sigma_x^\alpha\). If \(P\) is odd under simultaneous physical spin time reversal and
\(\langle Q_I^\alpha,P\rangle=0\) for all three components, then

\[
\boxed{\|\Gamma_{r,c,I}(P)\|_2^2
\leq C\frac{L^{12}r^3}{c^6}\|P\|_2^2.}
\tag{2}
\]

Thus, for the actual \(r\)-probe physical-qubit channel \(\mathcal E_{r,c}\) and one-spin source \(R_{r,c}^\alpha\),

\[
\boxed{\|(\mathcal E_{r,c}-I)R_{r,c}^\alpha\|_2
\leq C\frac{r^{3/2}}{c^3}.}
\tag{3}
\]

This improves the earlier \(r^{5/2}/c^3\) bound and is valid without a restriction \(r\leq c\).

For a fixed target charge size \(a>1\), set

\[
K_a=Q_a(0)/(2a^3\gamma_a),\qquad
\gamma_a=(4a^2-1)/(3a^2),\qquad D_a=H-K_a.
\]

The infinite extensive symbols specify the commuting tracial charge groups constructed in [stationary-quantum-tangent.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/stationary-quantum-tangent.md), with their strong commutation recorded in [commuting-current-resolvent.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/commuting-current-resolvent.md); they are not asserted to be bounded infinite-volume operators. Let \(\delta_{D_a}=i[D_a,\cdot]\) denote their difference generator on the established joint core and its skew-adjoint closure. Let \(j_{D_a}\) be the fixed-target quasilocal spin current, using the conventions in [current-weight-source-lift.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/current-weight-source-lift.md) and [difference-current-fejer.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/difference-current-fejer.md). Define its full, unprojected positive response by

\[
G_{D_a}(k,z)=\operatorname{Re}\langle
j_{D_a}(k),(z-\delta_{D_a}(k))^{-1}j_{D_a}(k)\rangle_k,
\qquad z>0.
\]

The complete current covariance, including its overlap/contact part, gives

\[
\left\|\frac1N\sum_{r=0}^{N-1}\theta_c(k)^rj_{D_a}(k)\right\|_k^2
\leq C_a\left[
\frac1N+\frac{N^3}{c^6}+\frac{k^2N}{c^2}
+e^{-\gamma_a\sqrt c}+k^2\right].
\tag{4}
\]

The final \(k^2\) term restores the physical current from its anchored representative. Consequently, choosing an allowed \(c\asymp N^{2/3}\) proves

\[
\boxed{\left\|\frac1N\sum_{r<N}\theta_c(k)^rj_{D_a}(k)\right\|_k^2
\leq C_a(N^{-1}+k^2).}
\tag{5}
\]

At zero physical momentum the positive difference-current response therefore satisfies

\[
\boxed{zG_{D_a}(0,z)\leq C_a z^{6/17},
\qquad G_{D_a}(0,z)\leq C_a z^{-11/17}.}
\tag{6}
\]

The corresponding integrated-current norm squared is \(O_a(t^{28/17})\). These are bounds for the commuting difference dynamics. The original Hamiltonian current does not have the canceled quadratic source, so this argument does not replace its previously proved \(12/7\) second-moment upper exponent.

## Exact row and block estimate

Use

\[
U_x=\frac{\frac12+\boldsymbol\sigma_x\cdot\boldsymbol S}{c},
\qquad W_I=\prod_{x\in I}U_x,
\qquad \mathscr VP=W_I^\dagger(P\otimes I)W_I.
\]

The row map \(\mathscr V\) is an isometry from physical operator Hilbert space to physical times auxiliary operator Hilbert space. At each site split the local physical operator space into its identity and Pauli-vector subspaces. The block-diagonal compression of local conjugation is a contraction. Its two off-diagonal blocks change physical Pauli weight by one.

The exact one-probe formula from [physical-channel-rank-bound.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/physical-channel-rank-bound.md) or [parity-source-contraction.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/parity-source-contraction.md) gives, on auxiliary operator ranks at most \(J\),

\[
\|\text{identity}\leftrightarrow\text{Pauli block}\|\leq C(J+1)/c.
\tag{7}
\]

Starting a row with the fresh auxiliary identity, every gate raises its auxiliary tensor rank by at most two. Thus throughout an \(L\)-site row the cutoff \(J\leq2L\) applies. Physical weight projections do not change auxiliary rank. Earlier carrier records are spectators; (7) is unchanged by their dimension or their entanglement with the physical operator.

Expand the row into paths selecting the diagonal or off-diagonal block at each physical site. A path with \(q\) off-diagonal blocks has norm at most \((CL/c)^q\), and there are at most \(\binom Lq\) choices. In particular a net weight change of magnitude at least \(d\) requires at least \(d\) such blocks. For \(CL^2/c\leq1\), sums with at least \(d\) blocks are bounded by \(C_d(CL^2/c)^d\). No physical Pauli-coefficient \(\ell^1\) expansion is taken.

## Weighted operator-state recursion

Let \(\mathsf N\) count physical Pauli weight and let \(0<\lambda\leq1\). Conjugate the row by \(\lambda^{\mathsf N}\) on the physical input and output. Each local off-diagonal block costs at most an additional \(\lambda^{-1}\). Write

\[
\delta_\lambda=CL^2/(c\lambda).
\]

For \(\delta_\lambda\leq1\), the sum of even paths has norm at most
\(1+C\delta_\lambda^2\), and the sum of odd paths has norm at most \(C\delta_\lambda\). For a physical input of definite time-reversal parity, these two outputs have opposite physical parities and are orthogonal. Therefore

\[
\|\lambda^{\mathsf N}\mathscr V\lambda^{-\mathsf N}P\|_2^2
\leq(1+CL^4/(c^2\lambda^2))\|P\|_2^2
\tag{8}
\]

on each physical parity subspace. The zero-off-diagonal path is a product of contractions, which supplies the leading constant one in this inequality; estimating it by a large fixed constant would not suffice for many rows.

To iterate (8), expand \(\mathscr VP=\sum_\nu K_\nu P\otimes F_\nu\) in a parity-adapted orthonormal Hermitian auxiliary basis. The reduced operator-state channel is exactly

\[
\rho\mapsto\mathfrak T(\rho)=\sum_\nu K_\nu\rho K_\nu^*.
\tag{9}
\]

This density matrix is a covariance of operator coefficients, not a physical quantum state. The full conjugation is equivariant under simultaneous physical and auxiliary spin time reversal. Consequently \(K_\nu\) has the parity of \(F_\nu\), and (9) preserves block diagonality between the two physical parity sectors. This is why (8) can be iterated without assuming that different Pauli weights decohere.

For any positive parity-block-diagonal \(\rho\), (8) gives

\[
\operatorname{Tr}(\lambda^{2\mathsf N}\mathfrak T(\rho))
\leq(1+CL^4/(c^2\lambda^2))
\operatorname{Tr}(\lambda^{2\mathsf N}\rho).
\tag{10}
\]

If \(P\) has minimum weight \(m\), the initial weighted norm squared is at most \(\lambda^{2m}\|P\|_2^2\). The final physical-identity population is the squared norm of the complete source, and is at most the final weighted trace. Hence

\[
\|\Gamma_{r,c,I}(P)\|_2^2
\leq \lambda^{2m}
\exp(CL^4r/(c^2\lambda^2))\|P\|_2^2.
\]

Choose \(\lambda^2=A L^4r/c^2\) with a sufficiently large absolute \(A\). Whenever this is at most one, the path bound condition holds and the exponential is an absolute constant. Otherwise the desired bound follows from ordinary contraction. This proves (1). An input with both parities is split into its two parity components; their auxiliary sources have opposite auxiliary parities and are orthogonal. Thus (1) is also valid for complex, parity-mixed input.

The weighted trace handles every coherence inside a physical parity block, including identity–centered-even coherence. It does not discard such coherence or require a population-only recursion. Each row starts with a new auxiliary identity, so its rank bound remains \(2L\), rather than growing with \(r\).

## A collective-spin filtration

For (2) replace Pauli weight by the four-level degree \(\mathsf D\):

- degree zero: the physical identity;
- degree one: \(\mathcal Q_I=\operatorname{span}\{Q_I^x,Q_I^y,Q_I^z\}\);
- degree two: the entire centered even physical operator space;
- degree three: the odd physical operator space orthogonal to \(\mathcal Q_I\).

All four spaces are orthogonal. Their degree parity agrees with physical time-reversal parity. Here parity means the real involution on the Hermitian Pauli basis, extended complex linearly; the row conjugation has real coefficients in that basis and intertwines the product parity, so no complex-antilinear projection is being used. It suffices to prove that a one-row block changing degree by \(d\) has norm at most \(C L^{2d}/c^d\), for the possible nonzero \(d\). Diagonal blocks are contractions. Degree differences of one follow from the generic odd-path bound \(CL^2/c\). Identity input is exactly preserved, so all degree-zero outgoing blocks vanish.

The degree-two to zero bound is the even source bound: every centered even Pauli word has weight at least two, and reaching the physical identity requires two off-diagonal blocks. Its norm is \(O(L^4/c^2)\).

Consider degree three to one and its reverse. An odd Pauli word of weight at least three needs at least two off-diagonal blocks to reach physical weight one, and a one-body input needs the same number to reach odd weight at least three. Their total amplitudes are \(O(L^4/c^2)\).

It remains to compare the collective and zero-sum one-body subspaces. Along the zero-off-diagonal path a one-body input at site \(j\) remains at that site. Before its occupied site all identity blocks act on the auxiliary identity. At that site its vector-to-vector block produces an auxiliary operator of ranks zero and two; subsequent physical-identity blocks act by

\[
E_c=I-\mathscr C/(2c^2),
\]

where \(\mathscr C\) is the auxiliary adjoint-spin Casimir. On ranks zero and two, \(\|(E_c^m-I)X\|_2\leq3m c^{-2}\|X\|_2\). Replacing these at most \(L\) trailing blocks by the identity makes the one-body map the same at every physical site. That common map preserves the collective and zero-sum one-body subspaces exactly. Restoring the blocks costs \(O(L/c^2)\), in the norm on the complete one-body space; the normalization \(Q_I^\alpha/\sqrt L\) and Cauchy–Schwarz control the site sum. Paths with two or more off-diagonal steps cost \(O(L^4/c^2)\). This proves both degree-one/three bounds.

Finally consider degree three to zero. The part of minimum Pauli weight three requires three off-diagonal blocks and costs \(O(L^6/c^3)\). Write the one-body remainder as \(P_1=\sum_jv_j\cdot\sigma_j\), where \(\sum_jv_j=0\). A one-row source at position \(j\) is exactly, up to orientation,

\[
E_c^{m_j}R_c(v_j),\qquad
R_c^\alpha=2S^\alpha/c^2,
\qquad E_cR_c^\alpha=(1-c^{-2})R_c^\alpha,
\qquad 0\leq m_j<L.
\]

The coefficient sum cancels the common \(R_c\) term. Thus the source norm is at most
\(CL^{3/2}c^{-3}(\sum_j|v_j|^2)^{1/2}\), which is bounded by the claimed \(CL^6/c^3\) norm. This proves all nonzero degree-changing block estimates.

Conjugate the four-level row by \(\lambda^{\mathsf D}\). Its even part is its diagonal contraction plus degree-two transitions of norm \(O(L^4/(c^2\lambda^2))\); its odd part is \(O(L^2/(c\lambda))\) when \(CL^2/(c\lambda)\leq1\). The same parity-block argument proves (8)–(10) with \(\mathsf D\) in place of \(\mathsf N\). An odd input orthogonal to \(\mathcal Q_I\) starts entirely at degree three. The choice \(\lambda^2=A L^4r/c^2\) proves (2).

On two sites take \(P=\sigma_0^\alpha-\sigma_1^\alpha\). It is odd, orthogonal to all components of \(Q_I\), and has squared norm two. Reordering the finite rectangle of \(r\) carrier rows and two physical columns gives exactly

\[
\Gamma_{r,c,I}(P)
=\pm(\mathcal E_{r,c}-I)R_{r,c}^\alpha.
\]

The sign depends only on which site is processed first. Equation (2) proves (3).

## Full canceled-current source

The anchored quadratic difference-current coefficients from [current-weight-source-lift.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/current-weight-source-lift.md) are

\[
(j_{D_a}^{\rm an})^{[2]}
=\sum_{d\geq1}c_{a,d}(\sigma_0\times\sigma_d)^\alpha,
\qquad
c_{a,d}=\frac{\mathbf1_{d=1}}4-
\frac{d(1-a^{-2})^{d-1}}{4a^4},
\]

\[
\sum_dc_{a,d}=0,
\qquad
\sum_d(d-1)|c_{a,d}|=(a^2-1)/2.
\tag{11}
\]

Using contraction of \(\mathcal E_{r,c}\), telescoping \(\mathcal E^{d-1}-I\), and (3) gives

\[
\left\|\sum_dc_{a,d}\mathcal E^{d-1}R^\alpha\right\|_2
\leq C_a r^{3/2}/c^3.
\tag{12}
\]

A unit Fourier phase \(\zeta=e^{ik}\) adds at most
\(C_a|1-\zeta|\sqrt r/c\), since
\(\|R^\alpha\|_2^2=1-t_c^r\leq Cr/c^2\).

For an exact-span piece \(A_L\) of the higher even-weight current, retain its endpoint Pauli factor in the physical divergence lift. Every coefficient left after removing that endpoint has Pauli weight at least three. Equation (1), with \(m=3\), gives

\[
\|F[A_L]\|_2
\leq C L^6 r^{3/2}c^{-3}\|A_L\|_2.
\tag{13}
\]

At fixed target \(a\), the current's exact-span norms decay exponentially. Their sixth range moment is finite, so (13) sums directly over the full current. No cutoff depending on \(r/c\) and no exponentially small residual in that ratio is needed. Both source orientations, with their reanchoring phases, therefore admit lifts with

\[
\boxed{\|F_{a,c,r}(k)\|_2
\leq C_a\left[r^{3/2}/c^3+|k|\sqrt r/c\right].}
\tag{14}
\]

The reference's exact physical-trace-zero dilation subtraction bounds the entire nonoverlap source–detector pairing by twice the product of lift norms. Thus its absolute value is at most

\[
C_a\left[r^3/c^6+k^2r/c^2\right].
\tag{15}
\]

To specify that partition, anchor a source word at its left endpoint zero and let its last occupied site be \(d\). For a detector word whose left endpoint is \(x>d\), contraction of the intervening identity sites gives a power \(\mathcal E^{x-d-1}\) between the source and reversed detector. Summing these translates with Fourier phase gives the common inverse \((I-e^{-ik}\mathcal E)^{-1}\), and a source phase \(e^{-ik(d+1)}\). This phase is kept before summing the source words. For quadratic words it is exactly the phase controlled after (12); for higher weights it has modulus one. A detector interval entirely to the left gives zero by right-half-chain causality. All remaining translates have overlapping intervals and are kept in the contact term below. This is the reference's per-span source/detector partition, now stated explicitly; it does not shift the lower endpoint of a spatial tail without retaining the resulting phase.

## Contact contraction and complete average

Every exact-span current piece is a total-spin-rank-one operator, including all multiplicities and all even Pauli weights. The finite-interval theorem in [fixed-carrier-current-bound.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/fixed-carrier-current-bound.md) gives

\[
\|\Phi_{I,c}^r|_{\mathrm{rank}\,1}\|_{2\to2}\leq2^{-r}
\quad\text{if}\quad |I|\leq\varepsilon_0\sqrt c.
\tag{16}
\]

For two span pieces of lengths \(L,M\), an overlapping translate has union length at most \(L+M-1\), and there are at most that many overlapping translates. Hence their complete contact contribution is bounded by
\((L+M-1)2^{-r}\|A_L\|_2\|A_M\|_2\) whenever \(L+M\leq\varepsilon_0\sqrt c\). The larger-span contribution is \(O_a(e^{-\gamma_a\sqrt c})\): use the ordinary contraction bound and the exponentially summable span norms. Fourier phases have unit modulus and do not alter either estimate.

Adding (15) to the contact estimate yields, for the full anchored fiber covariance,

\[
\left|\langle j_{D_a}^{\rm an}(k),\theta_c(k)^rj_{D_a}^{\rm an}(k)\rangle_k\right|
\leq C_a\left[2^{-r}+r^3/c^6+k^2r/c^2+e^{-\gamma_a\sqrt c}\right].
\tag{17}
\]

Insert (17) into the exact Cesàro norm identity. The weighted sums satisfy
\(N^{-2}\sum_{r<N}(N-r)r^3=O(N^3)\) and
\(N^{-2}\sum_{r<N}(N-r)r=O(N)\). This proves (4) for the anchored current without its final \(k^2\). The reference's anchoring gauge
\(j_{D_a}^{\rm phys}(k)=j_{D_a}^{\rm an}(k)+(e^{-ik}-1)g_a(k)\), with \(\sup_k\|g_a(k)\|\leq C_a\), adds only \(C_a k^2\) after averaging, by fiber unitarity. Choosing \(c\asymp N^{2/3}\) proves (5), including all finite \(N\) after enlarging the fixed-\(a\) constant.

## Consequence for the difference dynamics

The adopted fixed-target tracial graph identities are

\[
\delta_{D_a}S_x^z=j_{D_a,x-1}-j_{D_a,x},\qquad
\delta_{D_a}B_{c,x+1}^z=(I-\theta_c)j_{D_a,x}.
\]

They hold first on finite trains/the joint smooth core and then in the fixed-parameter graph closure described in [commuting-current-resolvent.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/commuting-current-resolvent.md). The charge flow and \(\theta_c\) commute strongly. These are the local/current and domain inputs needed here; the proof does not differentiate a merely formal extensive sum or claim a uniform-in-\(a\) graph estimate. Telescoping the second identity gives

\[
j_{D_a}-\frac1N\sum_{r<N}\theta_c^rj_{D_a}
=\delta_{D_a}b_{N,c},
\qquad
b_{N,c}=\frac1N\sum_{r=0}^{N-2}(N-1-r)\theta_c^rB_c^z,
\]

\[
\sup_k\|b_{N,c}(k)\|_k^2\leq N^2c^4/6.
\tag{18}
\]

These are finite-parameter domain identities inherited from the reference, before choosing an observation scale. With \(c\asymp N^{2/3}\), the primitive norm squared is \(O(N^{14/3})\). The spectral contraction
\(z(z^2+\mathcal L_{D_a}^2)^{-1/2}\) gives

\[
zG_{D_a}(k,z)
\leq C_a[N^{-1}+k^2+z^2N^{14/3}].
\tag{19}
\]

Choose \(N\asymp z^{-6/17}\). At \(k=0\) this proves (6); at general momentum it gives
\(zG_{D_a}(k,z)\leq C_a[z^{6/17}+k^2]\).

The direct time-domain identity from (18) gives

\[
\left\|\int_0^t e^{s\delta_{D_a}}j_{D_a}(k)\,ds\right\|_k
\leq C_a[tN^{-1/2}+t|k|+N^{7/3}].
\]

Choosing \(N\asymp t^{6/17}\) yields \(O_a(t^{14/17}+t|k|)\). In particular the associated spin second moment, when defined through the same continuity identity, is \(O_a(t^{28/17})\). The Fourier defect obeys

\[
0\leq1-F_{D_a}(k,t)
\leq C_a[k^2t^{28/17}+k^4t^2],
\tag{20}
\]

with the trivial bound two also available. Thus the difference-flow profile freezes on every length scale \(\ell(t)\gg t^{14/17}\).

At the original corner scale \(k=\delta^2p\), \(z=\delta^3\zeta\), (19) bounds the positive freezing defect only by

\[
\rho_{D_a}\leq C_{a,p,\zeta}[\delta^{-16/17}+\delta^2].
\]

This does not tend to zero. The improved exponent is therefore a quantitative advance in the difference-current bound, not a completion of the fundamental-to-giant comparison. Its constants are fixed-target constants; uniform growth in \(a\) is also unproved here. The other remaining problem, the stationary KPZ shape of the selected Ishimori flow, is unaffected.

## Source dependence

The fresh-row weighted argument and the collective-spin filtration are new in this note. The following reference results are used as explicit input, without claiming a fresh independent review:

- [physical-channel-rank-bound.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/physical-channel-rank-bound.md): exact one-gate identity/vector blocks and auxiliary-rank bookkeeping;
- [parity-source-contraction.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/parity-source-contraction.md): operator-state channel, parity covariance, and fresh-row interpretation;
- [current-weight-source-lift.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/current-weight-source-lift.md): calibrated quadratic coefficients, fixed-target exact-span locality, physical divergence lift, source/detector partition, and restoration of the physical current;
- [fixed-carrier-current-bound.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/fixed-carrier-current-bound.md): finite-interval full rank-one contraction;
- [iterated-current-gauge.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/iterated-current-gauge.md) and [difference-current-fejer.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/difference-current-fejer.md): finite-parameter height/current gauge and primitive norm;
- [stationary-quantum-tangent.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/stationary-quantum-tangent.md) and [commuting-current-resolvent.md](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/commuting-current-resolvent.md): the fixed-target infinite-volume tracial charge groups, strong commutation, and local/current graph identities.

The result reduces a specifically recorded source/contact obstacle. Further progress must reduce the remaining carrier primitive cost, improve current averaging beyond the present cubic emission estimate, or exploit cancellation in the final positive difference-flow resolvent. None of those is silently assumed in (6).
