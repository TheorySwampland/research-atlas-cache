# Extensive coupling out of the local singlet sector

## Result and scope

The preceding [charged transport budget](charged-tensor-transport-budget.md#finite-window-support-change-bound) used the full finite-window Hamiltonian norm, of order `M^3`, to estimate departure from local singlet support. That estimate only forced a charged probability of order `M^{-2}`. The full norm is unnecessarily large: the same-copy quartic terms responsible for that bound preserve local singlet support and do not enter the off-diagonal block.

This note proves that the actual off-diagonal block is only `O_{q,K}(M^2)` in a fixed extensive Fock window. The proof uses exact local Haar averaging of scalar mixed quartic words, not random-state assumptions, a large-rank factorization, a replacement of the Hamiltonian, or numerical examples. Arbitrary correlations between source copies and the auxiliary factor are allowed.

Keep the prescribed BFSS Hamiltonian, all fermions, the original coupling and energy zero. The estimate holds before target Gauss projection, for every scalar mass `m>=0`. It is a statement about a finite compression at zero mass; it does not give a massless Gibbs trace.

## Coordinate map and projection

Let `n,q>=2`, `M=qn`, and use exactly the tensor coordinate identification of [local singlet tensor gap](local-singlet-tensor-gap.md):
\[
X_I=q^{-1/2}\sum_{\mu=0}^{q^2-1}A_I^\mu\otimes s_\mu
       +I_n\otimes B_I/\sqrt n,
\quad \operatorname{Tr}_q(s_\mu s_\nu)=\delta_{\mu\nu},
\quad s_0=I_q/\sqrt q.
\tag{1}
\]
The `A^mu` are traceless Hermitian rank-`n` nine-tuples, and `B` is a traceless Hermitian rank-`q` nine-tuple. The fermions are assigned to the complete orthonormal tensor color basis without rescaling. All Hilbert-space identifications are unitary, including the bosonic dilation in (1).

Let
\[
P=\left(\bigotimes_{\mu=0}^{q^2-1}\Pi_{n,\mu}^{s}\right)\otimes I_{\rm aux}
\tag{2}
\]
be the product of the source-copy physical singlet projections. This is not the target singlet projection. Write
\[
R^2=\sum_I\operatorname{Tr}_M X_I^2
=q^{-1}\sum_\mu |A^\mu|^2+|B|^2,
\quad W_M=MR^2/2,
\]
\[
\mathcal N_M=T_M+W_M-D_M/2,
\quad D_M=9(M^2-1),
\quad \mathsf P_L=\mathbf1_{\{\mathcal N_M\le L\}}.
\tag{3}
\]
Independent local gauge rotations are orthogonal in these oscillator coordinates and act unitarily on the fermions. Consequently `[P,mathsf P_L]=0`. No claim that `P` commutes with the Hamiltonian is made.

On the finite ambient space `mathscr E_L=Ran mathsf P_L`, let
\[
K_L=\mathsf P_L H_{M,m}^{\rm amb}\mathsf P_L|_{\mathscr E_L}.
\]
Below `P` and `Q=I-P` also denote their restrictions to this finite space. Every vector in it is a finite Hermite vector with the full finite fermion module; it belongs to the polynomial Hamiltonian's operator domain.

For `K>=1`, define the deliberately conservative constants
\[
C_q=144(q^2+1)^4,
\qquad
\Lambda_{q,K}=C_q q^2(2K+10)^2+8\sqrt{K+5}.
\tag{4}
\]

**Off-diagonal theorem.** Uniformly over the auxiliary orthonormal basis, every `n,q>=2`, every `m>=0`, and `L=ceil(KM^2)`,
\[
\boxed{\|QK_LP\|\le\Lambda_{q,K}M^2.}
\tag{5}
\]
Only `q,K`, not `n,m`, enter the displayed coefficient. No estimate on the full norm of `K_L` of this order is asserted.

## Exact Haar second moment

For complex `n`-by-`n` matrices `C,D`, normalized Haar measure on `SU(n)` gives
\[
\int|\operatorname{Tr}(CU D U^*)|^2\,dU
=\frac{|\operatorname{Tr}C\operatorname{Tr}D|^2}{n^2}
+\frac{\bigl(\|C\|_{\rm HS}^2-|\operatorname{Tr}C|^2/n\bigr)
       \bigl(\|D\|_{\rm HS}^2-|\operatorname{Tr}D|^2/n\bigr)}{n^2-1}.
\tag{6}
\]
A self-contained justification is to split each matrix into its scalar and traceless parts. The complex conjugation representation on traceless matrices is irreducible. Schur averaging sends the rank-one operator associated with the traceless part of `D` to its squared Hilbert--Schmidt norm times the identity divided by `n^2-1`; the scalar/traceless cross term has zero average. Apply the resulting covariance to the traceless part of `C^*`. This proves (6), also for non-Hermitian `C,D`.

In particular, for positive matrices `C,D`,
\[
\int|\operatorname{Tr}(CU D U^*)|^2\,dU
\le\left(\frac1{n^2}+\frac1{n^2-1}\right)
       (\operatorname{Tr}C)^2(\operatorname{Tr}D)^2
\le\frac7{3n^2}(\operatorname{Tr}C)^2(\operatorname{Tr}D)^2.
\tag{7}
\]
Here `Tr(C^2)<=(Tr C)^2` and `n^2/(n^2-1)<=4/3` for `n>=2` were used. No asymptotic Haar formula is required.

## Mixed-word lemma

Let `A_1,...,A_4` be traceless Hermitian matrices, each assigned a source label. All matrices with the same label are conjugated by the same Haar unitary; different labels have independent Haar unitaries. If the four labels are not all identical, then
\[
\boxed{
\left\|\operatorname{Tr}_n(A_1^{U}A_2^{U}A_3^{U}A_4^{U})\right\|_{L^2(d\mathbf U)}
\le\frac{\sqrt{7/3}}n\prod_{j=1}^4\|A_j\|_{\rm HS}.
}
\tag{8}
\]
Superscripts refer to the assigned label, not to four necessarily different unitaries.

If a label occurs once, cyclically move that matrix to the last position and condition on every other unitary. Its matrix is traceless, so (6) bounds the second moment by the product of the four squared Hilbert--Schmidt norms divided by `n^2-1`. The norm of the remaining three-factor product is at most the product of their Hilbert--Schmidt norms. Integrating the other unitaries leaves this bound unchanged. This handles the multiplicity patterns `3+1`, `2+1+1`, and `1+1+1+1`.

The only remaining pattern is `2+2`. When equal labels are adjacent cyclically, apply (6) to `C=A_1A_2` and `D=B_1B_2`. Both `|Tr C|` and `||C||_HS` are at most `||A_1||_HS ||A_2||_HS`, and similarly for `D`; the coefficient in (7) again suffices.

For the alternating order, trace Cauchy--Schwarz gives the pointwise inequality
\[
|\operatorname{Tr}(A_1B_1^U A_2B_2^U)|^2
\le \operatorname{Tr}(A_1^2(B_1^2)^U)
      \operatorname{Tr}(A_2^2(B_2^2)^U).
\]
Apply Cauchy--Schwarz to the Haar integral and (7) separately to the two nonnegative trace factors. This proves (8) without assuming that the two matrices of either label commute.

The same singleton argument for a three-matrix word with at least two different labels gives
\[
\left\|\operatorname{Tr}_n(A_1^{U}A_2^{U}A_3^{U})\right\|_{L^2}
\le\frac1{\sqrt{n^2-1}}\prod_{j=1}^3\|A_j\|_{\rm HS}.
\tag{9}
\]

## Mixed quartic multiplication

Put
\[
a_\mu=q^{-1}\operatorname{Tr}_q s_\mu^4,
\qquad
V_{\rm mix}(A,B)=V_M(X)-\sum_\mu a_\mu V_n(A^\mu)-V_q(B).
\tag{10}
\]
This scalar multiplication function is not asserted to be nonnegative. It differs from the nonnegative mixed-square remainder obtained *after compression* in the previous batch.

Define the locally rotation-invariant radius
\[
r_*^2=\sum_\mu|A^\mu|^2+|B|^2\le qR^2.
\tag{11}
\]
We claim the pointwise orbit estimate
\[
\boxed{
\left(\int|V_{\rm mix}(\mathbf U A\mathbf U^*,B)|^2d\mathbf U\right)^{1/2}
\le C_q r_*^4.
}
\tag{12}
\]
The unitary average here is a proof device at a fixed actual configuration, not a change of the physical state.

To prove (12), use the exact Hermitian-matrix identity
\[
V_M=M\sum_{I<J}\left[\operatorname{Tr}_M(X_I^2X_J^2)
                    -\operatorname{Tr}_M(X_IX_JX_IX_J)\right].
\tag{13}
\]
There are 36 spatial pairs, two traces per pair, and at most `(q^2+1)^4` tensor-label terms in each expansion. Remove the all-one-source terms and the all-auxiliary terms, which are exactly the two terms subtracted in (10).

There is one group of mixed terms to cancel before taking absolute values: terms with three entries from one source label and one auxiliary entry. In the commutator-square expansion their sum is the cross term between
\[
E_{\mu,IJ}=-i[A_I^\mu,A_J^\mu]\otimes s_\mu^2/q
\]
and
\[
D_{\mu B,IJ}=-i\bigl(A_I^\mu\otimes[s_\mu,B_J]
                         -A_J^\mu\otimes[s_\mu,B_I]\bigr)/\sqrt{qn}.
\]
It is identically zero because `Tr_q(s_mu^2[s_mu,B_I])=0`. This cancellation is pointwise and does not require a centered auxiliary state. Terms with one source entry and three auxiliary entries vanish because `Tr_n A_I^mu=0`.

Every remaining monomial has one of the following three forms. With four source entries its coefficient outside the tensor traces is `n/q`; its source labels are not all equal. Equation (8) cancels the factor `n`, and `|Tr_q(s_mu1...s_mu4)|<=1`. With three source entries and one auxiliary entry the coefficient is `sqrt(n/q)`; at least two source labels occur, so (9) applies and leaves a coefficient at most two for `n,q>=2`. With two source and two auxiliary entries the coefficient is exactly one; use `|Tr_n(A_1A_2)|<=||A_1||_HS||A_2||_HS` and the corresponding product bound on the auxiliary trace. These last bounds hold whether or not the two source labels coincide.

Each retained monomial therefore has Haar `L^2` norm at most twice the product of its four matrix norms, hence at most `2r_*^4`. The triangle inequality in Haar `L^2`, with at most `72(q^2+1)^4` terms, proves (12) with (4). Grouping the identically zero cubic-source terms before this triangle inequality is essential.

## From the orbit estimate to an operator column

Let `psi` be any locally singlet vector in the finite Hermite window. Its pointwise spinor norm satisfies
\[
\|\psi(\mathbf U A\mathbf U^*,B)\|_{\rm ferm}
=\|\psi(A,B)\|_{\rm ferm}.
\tag{14}
\]
The simultaneous rotation of the fermions is unitary; no separate bosonic singlet condition is needed. This holds for arbitrary entanglement and an arbitrary auxiliary factor.

Average the integral defining `||V_mix psi||^2` over the local groups, using their unit Jacobian and (14). Equation (12) then proves
\[
\|V_{\rm mix}\psi\|\le C_q\|r_*^4\psi\|\le C_q q^2\|R^4\psi\|.
\tag{15}
\]
Thus the estimate is valid on the actual invariant Hilbert space, not merely for a Haar-random collection of matrices.

The oscillator identities in [boson number barrier](boson-number-barrier.md#bandwidth-and-a-full-column-norm) give the full multiplication-column bound
\[
\|R^4\mathsf P_L\|
\le\frac{(2L+D_M+5)(2L+D_M+1)}{M^2}
\le(2K+10)^2M^2,
\quad L=\lceil KM^2\rceil.
\tag{16}
\]
For completeness, `R^2=(2 mathcal N_M+D_M+A_pair+A_pair^*)/(2M)`, and the creation/annihilation row bounds imply `||R^2 mathsf P_j||<=(2j+D_M+1)/M`. Since `R^2` raises number by at most two, apply this twice to get the first inequality in (16). The last inequality is an elementary rounding bound with `M>=4`.

The Yukawa column already has the required extensive order without local projection. Its imaginary-skew one-particle coefficient `h_X` has `16(M^2-1)` rows and
`||h_X||_HS^2=32MR^2`. Clifford normal form gives
\[
\|F_M(X)\|\le\tfrac14\|h_X\|_1,
\qquad \|F_M(X)\|^2\le64(M^2-1)W_M(X).
\]
These are the original normalization's adjoint-Casimir and gamma-trace identities. Since `T_M+W_M=mathcal N_M+D_M/2` and `T_M>=0`,
\[
\|F_M\mathsf P_L\|
\le8\sqrt{(M^2-1)(L+D_M/2)}
\le8\sqrt{K+5}\,M^2.
\tag{17}
\]
This uses a scalar pointwise square bound followed by a form expectation; no squaring of a noncommuting operator inequality is involved.

The kinetic and scalar mass terms commute with `P`. So do `sum a_mu V_n(A^mu)` and `V_q(B)`. Therefore, after restricting to the finite window,
\[
QK_LP=Q\mathsf P_L(V_{\rm mix}+F_M)\mathsf P_LP.
\tag{18}
\]
Equations (15)--(17) prove (5). In particular the mass coefficient disappears from the off-diagonal estimate because the entire mass term is in the commuting part; it has not been neglected in the Hamiltonian.

## Provenance and boundary

The tensor identification and source/target projection distinction are the eighth-batch results at [f218fb5](https://github.com/TheorySwampland/research-atlas-cache/commit/f218fb57c3e82ecbdaa6a93b12f54524a43033a3). The fixed-window oscillator identities and Yukawa normalization were recorded in earlier notes; their needed estimates are reproduced above. The new input is the mixed-word estimate and its use to bound the genuine local-singlet off-diagonal block, rather than the whole quartic operator.

The Haar integration framework is standard; a primary reference is B. Collins and P. Sniady, [Integration with respect to the Haar measure on unitary, orthogonal and symplectic group, arXiv:math-ph/0402073](https://arxiv.org/abs/math-ph/0402073). The special second-moment identity needed here has a complete Schur proof in (6). No large-rank Weingarten expansion or asymptotic freeness is an input.

The companion [charged low-energy Gram estimate](charged-low-energy-gram.md) combines (5) with the previously proved local gap. This note alone does not assign a low-energy probability, construct a target physical trial state, prove an upper transported-energy inequality, or establish a planar limit. The constants grow with `q,K`; no uniform conclusion at diverging cutoff or diverging multiplier is made. The new argument is analytic and has not received independent review or formal verification.
