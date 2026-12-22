# A low-boson-number barrier

## Result and scope

The preceding [middle-occupation kernel](middle-occupation-kernel.md) has all eight fermion species half occupied, but only `N` bosonic oscillator quanta. Its extensive dimension alone did not determine its thermal relevance. This note controls the **whole low-boson-number space**, with every fermion retained, directly in the original low-energy spectral subspace.

Use the prescribed center-of-mass-removed BFSS Hamiltonian and full singlet space. Write
\[
d=N^2-1,\qquad D=9d,\qquad
H_m=T+V+F+m^2W,\qquad W=N|X|^2/2,
\]
\[
a_A=(\sqrt N x_A+i p_A/\sqrt N)/\sqrt2,
\quad \mathcal N=\sum_{A=1}^{D}a_A^\dagger a_A=T+W-D/2,
\quad P_k=\mathbf1_{\{\mathcal N\le k\}}.
\tag{1}
\]
Thus the boson number is defined using the same frequency-one oscillator as the determinant witness. It is an auxiliary, gauge-invariant number observable, not a conserved charge of BFSS. All its spectral projections act as the identity on the full fermion module.

**Theorem.** For `N >= 256` and `0 <= m <= 1`, put
\[
L=\lfloor N^2/1024\rfloor,\qquad k=\lfloor L/2\rfloor,
\qquad S=\mathbf1_{[0,N^2/2]}(H_m),\qquad a_*=2^{-20}.
\]
Then
\[
\boxed{\|P_k S\|\le
\min\{1,512N\exp(-a_*N^{3/2})\}.}
\tag{2}
\]
The norm is the operator norm on the **entire** low-energy space. There is no factor counting its eigenvectors. At `m=0`, the space need not be finite dimensional; the proof still applies to its bounded spectral restriction. The massless assertion does not define a finite massless Gibbs trace.

In particular, for `N >= 2048`, the entire previous determinant trial space is contained in `P_k`. Its spectral overlap obeys (2), despite its exponentially large dimension. A thermal conclusion and a compression preserving energy are proved separately in [boson-bulk-transfer.md](boson-bulk-transfer.md), with the inherited heat inputs stated explicitly there.

The proof of (2) is self-contained at the operator-estimate level. It uses neither the source extensive heat-covering theorem nor the dilute-block pressure lower bound, and does not require the previous fourteen-Majorana comparison gap. The mechanism combines a fermion Casimir estimate with accretive exponential weighting of a banded oscillator compression.

## Fermion force budget

Write the actual Yukawa term as
\[
F=\sum_{I=1}^{9}\sum_{a=1}^{d}x_I^a J_I^a,
\qquad
J_I^a=\frac{i}{2}f^{bca}\Gamma^I_{\alpha\beta}
\psi_\alpha^b\psi_\beta^c.
\tag{3}
\]
The normalization is the one in the source [operator audit](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/operator-audit.md), with `Tr(t^a t^b)=delta_ab` and adjoint quadratic Casimir `2N`. It agrees with the convention in Lin and Zheng, [Bootstrapping ground state correlators in matrix theory, Part I](https://doi.org/10.1007/JHEP01(2025)190). No bootstrap estimate or planar factorization assumption is used.

For `q` complex adjoint fermion species, the color representation is
\(\Lambda(\mathbb C^q\otimes\mathfrak{sl}_N\mathbb C)\). Its quadratic Casimir satisfies
\[
\boxed{\sum_a (G^a)^2\preceq
\frac{q(q+1)}3 N(N^2-1)I.}
\tag{4}
\]
Here is a direct all-rank proof. Each adjoint root occurs at most `q` times in a Fock weight. For any weight `mu`,
\(2q\rho-\mu\) is a nonnegative integral combination of positive roots: for a positive root its coefficient is `q - n_alpha + n_minus_alpha`. Consequently every dominant highest weight `lambda` is dominated by `Lambda=2q rho`. In the root normalization where roots have squared length two,
\[
C_2(\lambda)=\langle\lambda,\lambda+2\rho\rangle,
\quad
C_2(\Lambda)-C_2(\lambda)
=\langle\Lambda-\lambda,\Lambda+\lambda+2\rho\rangle\ge0.
\]
The inequality follows by expanding the first factor in simple roots and using dominance of the second. Finally
\(\rho^2=N(N^2-1)/12\), proving (4). The bound is attained by the highest weight `2q rho`, though only the upper bound is needed.

For each fixed `I`, diagonalize the real symmetric gamma matrix. It has eight `+1` and eight `-1` eigenvalues. The corresponding force is, up to an overall sign,
\(J_I^a=G_+^a-G_-^a\), where each factor consists of eight real, equivalently four complex, adjoint fermion species. The operator inequality
\((A-B)^2\preceq2A^2+2B^2\), followed by (4) with `q=4`, gives
\[
\sum_a(J_I^a)^2\preceq\frac{80}3NdI.
\]
Sum the nine bounds; their spin diagonalizations need not be the same. The result is the full-module estimate
\[
\boxed{\sum_{I,a}(J_I^a)^2\preceq240NdI.}
\tag{5}
\]
It is not an estimate obtained by imposing a separate singlet constraint on either eight-real-fermion factor.

Define
\(F_+=(2N)^{-1/2}\sum_A a_A^\dagger J_A\), so `F=F_+ + F_+^*`. On a bosonic degree-`b` input, the creation row map has norm `sqrt(b+1)` and the coefficient column has norm at most `sqrt(240Nd)`. Different input degrees have different output degrees. The adjoint argument gives
\[
\|F_+P_j\|\le\sqrt{120d(j+1)},\qquad
\|F_+^*P_j\|\le\sqrt{120dj}.
\]
Hence
\[
\boxed{\|FP_j\|\le\sqrt{120d}(\sqrt{j+1}+\sqrt j)
\le\sqrt{480d(j+1)}.}
\tag{6}
\]
In particular, the Yukawa coupling on the bosonic vacuum is only of norm `O(N)`, although the fermionic Hilbert space is extensive. The Casimir budget is the reason no extra fermion-dimension factor appears.

## A genuine compressed energy gap

Put `A_pair=sum_A a_A a_A`. Bosonic row-column estimates give
\[
\|A_{\rm pair}P_j\|\le\sqrt{j(j+D-2)},\qquad
\|A_{\rm pair}^\dagger P_j\|\le\sqrt{(j+2)(j+D)}.
\tag{7}
\]
For example, on degree `b`, the column `psi -> (a_A psi)_A` has norm `sqrt(b)`. The row `(v_A) -> sum_A a_A v_A`, with output degree `b-2`, has squared norm `b+D-2`. This proves the first estimate; the creation version proves the second. Orthogonality of degrees proves the direct-sum bounds.

Since
\[
T=\frac{\mathcal N}2+\frac D4-
\frac14(A_{\rm pair}+A_{\rm pair}^\dagger),
\]
its form on `P_j` obeys
\[
P_jTP_j\succeq
\left[\frac D4-\frac12\sqrt{j(j+D-2)}\right]P_j.
\tag{8}
\]
The original quartic and scalar mass potentials are nonnegative, so (6) and (8) prove
\[
P_jH_mP_j\succeq
\left[\frac{9d}4-\frac12\sqrt{j(j+9d-2)}
-\sqrt{480d(j+1)}\right]P_j.
\tag{9}
\]
This is a form compression, not a spectral restriction.

For `N >= 32` and `j=L=floor(N^2/1024)`, use
\[
d\ge\frac{1023}{1024}N^2,\quad
L+1\le N^2/512,\quad
\frac12\sqrt{L(L+9d-2)}\le N^2/16,
\quad \sqrt{480d(L+1)}\le\sqrt{15/16}\,N^2<N^2.
\]
The lower coefficient in (9) is greater than `N^2`. Thus
\[
\boxed{A:=P_LH_mP_L\succeq N^2P_L.}
\tag{10}
\]
The bound is independent of mass, including `m=0`. Keeping the positive quartic term would improve it, but is unnecessary.

## Bandwidth and a full-column norm

Every original term is polynomial of bosonic degree at most four. In the frequency-one oscillator decomposition, let \(\Pi_j=P_j-P_{j-1}\), with \(P_{-1}=0\), denote the exact-degree projector. Then
\[
\Pi_iH_m\Pi_j=0\quad\text{when the exact degrees differ by more than four}.
\tag{11}
\]
The Yukawa term changes degree by one, the quadratic terms by zero or two, and the quartic term by zero, two, or four. No bosonic normal-ordering constant is discarded in this observation.

A deliberately coarse bound on the complete column, not just its compression, is
\[
\boxed{\|H_mP_L\|\le128N^3,
\qquad N\ge32,\quad0\le m\le1.}
\tag{12}
\]
To prove it, let `r=|X|`. Equations (7) and the oscillator formula for `r^2` imply
\[
\|r^2P_j\|\le(2j+D+1)/N,
\quad
\|r^4P_j\|\le
(2j+D+5)(2j+D+1)/N^2.
\tag{13}
\]
The second estimate uses that `r^2` raises number by at most two. Direct matrix norm inequalities give
\[
0\le V(X)=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2
\le N r^4.
\tag{14}
\]
Thus `||VP_L|| <= 100N^3`, since `2L+D+5 <= 10N^2`. Fourier symmetry of the oscillator and (13) give `||TP_L||, ||WP_L|| <= 5N^2`; (6) gives `||FP_L|| <= N^2`. Adding proves (12). It is legitimate to use (14) for the column norm because both sides are scalar multiplication and `V^2 <= N^2 r^8` pointwise. No monotonicity of operator squaring is assumed.

At finite number cutoff, all bosonic states are polynomial times Gaussian. With the finite fermion module, `P_L` has finite rank, its range is in the operator domain, and the indicated columns are bounded. It preserves the singlet constraint. These facts also justify the compressed equations below for the stated self-adjoint realization at `m=0`.

## Weighted Sylvester argument

The argument is a banded-operator exponential-weight method. Decay from spectral gaps and finite bandwidth has a classical antecedent in Demko, Moss and Smith, [Decay rates for inverses of band matrices](https://doi.org/10.1090/S0025-5718-1984-0758197-9). The proof here is supplied in full and uses accretive semigroups, not an unproved extension of an entrywise inverse estimate to a whole spectral subspace.

Let `B=H_m|_{S H}`; this is bounded, with `0 <= B <= N^2/2`, including when `S H` is infinite dimensional. The bounded map `X=P_L S` obeys
\[
AX-XB=R,\qquad R=-P_LH_m(1-P_L)S.
\tag{15}
\]
By (11), the range of `R` has degrees at least `L-3`. By (12), `||R|| <= 128N^3`.

On `P_L H` define the positive invertible weight
\[
M_\tau=\exp[\tau(L-\mathcal N)],\qquad
\tau=1/(256\sqrt N),\qquad A_\tau=M_\tau A M_\tau^{-1}.
\tag{16}
\]
Write `A=sum_{s=-4}^4 A_s`, where `A_s` changes degree by `s`. Each `A_s` is a Fourier coefficient of `exp(it Ncal) A exp(-it Ncal)`, so `||A_s|| <= ||A|| <= b_N=128N^3`, and `A_s^*=A_{-s}`. Consequently
\[
\operatorname{Re}A_\tau
=A+\sum_{s=1}^4(\cosh(s\tau)-1)(A_s+A_s^*)
\succeq A-60b_N\tau^2I.
\tag{17}
\]
Here `cosh x - 1 <= x^2` for `|x| <= 1`, and `2 sum_{s=1}^4 s^2=60`. Importantly the real part changes quadratically, not linearly, in `tau`. Since
\(60b_N\tau^2=(15/128)N^2<N^2/4\),
\[
\operatorname{Re}A_\tau\succeq3N^2/4.
\tag{18}
\]

The weighted solution of (15) is the norm-convergent integral
\[
M_\tau X=\int_0^\infty
 e^{-tA_\tau}M_\tau R e^{tB}\,dt.
\tag{19}
\]
Indeed the norm of the integrand is at most
`exp(-t N^2/4)||M_tau R||`; differentiating the integrand verifies the Sylvester equation. The homogeneous equation has only the zero bounded solution, by the same semigroup estimate. Equation (19) therefore equals the actual weighted `P_L S`, not only a constructed substitute.

The boundary support of `R` implies
`||M_tau R|| <= exp(4 tau)128N^3`. On degrees at most `j <= L`, the inverse weight is at most `exp[-tau(L-j)]`. Thus
\[
\boxed{\|P_jS\|\le512N
\exp[-\tau(L-j-4)],\qquad0\le j\le L.}
\tag{20}
\]
For `j=k=floor(L/2)` and `N >= 256`,
`L-k-4 >= N^2/4096`. Substitution proves (2).

This directly controls all coherent superpositions in the low-energy subspace. Applying an individual-eigenvector estimate and then summing eigenvectors would not prove the same assertion.

## Spectral compression to higher boson number

For `m>0`, let `Q=1-P_k` and `C=H_m|_{Q H}^{form}`. The projection preserves the form domain: its removed part is finite rank and lies in the operator domain. The compressed positive-mass operator has compact resolvent by the inherited compactness of the full form embedding.

Let
\(\varepsilon=512N e^{-a_*N^{3/2}}\), and suppose `epsilon<1`. On `S H`, define
\[
T_0=QS,\qquad G=T_0^*T_0=I-SP_kS,
\qquad U=T_0G^{-1/2}.
\tag{21}
\]
Then `U` is an isometry into `Q H`. Set `M=SP_kS`, so `||M|| <= epsilon^2`. The exact compressed form identity is
\[
T_0^*H_mT_0=B-MB-BM+SP_kH_mP_kS.
\tag{22}
\]
The last term has norm at most `128N^3 epsilon^2`. Also
\(\|G^{-1/2}BG^{-1/2}-B\|
\le\|B\|\varepsilon^2/(1-\varepsilon^2)\).
It follows that
\[
\boxed{\|U^*CU-B\|\le\nu_N,
\qquad \nu_N=
\frac{(128N^3+3N^2/2)\varepsilon^2}{1-\varepsilon^2}.}
\tag{23}
\]
Here `U^*CU` means the bounded pullback of the compressed form; its matrix is well defined on the bounded-energy source. Min-max, applied to each initial low-energy spectral subspace, now gives
\[
\boxed{\lambda_j(H_m)\le N^2/2
\ \Longrightarrow\
0\le\lambda_j(C)-\lambda_j(H_m)\le\nu_N.}
\tag{24}
\]
All eigenvalues are counted with multiplicity. No gap between neighboring eigenvalues is assumed. The error is `O(N^5 exp(-2a_* N^(3/2)))`. This is another **same-rank** spectral comparison, not a proof of cross-rank equivalence.

## Consequence and limitation

The earlier middle-sector witness remains an extensive algebraic kernel. Equations (2) and (24) show that its whole low-boson environment is spectrally negligible in the specified low-energy window. Unlike the fermion-edge estimate, this conclusion is uniform down to zero scalar mass. The thermal use nevertheless preserves the original rank-first order, because its denominator still uses the inherited positive-pressure estimate.

A kernel vector of bosonic degree comparable to `N^2` is not addressed by this argument. Multiplying the determinant by further creation polynomials still generates such kernel vectors. Nothing here bounds the full kernel's thermal weight or constructs an inverse to adjacent-rank restriction. The next missing comparison lies in the sector with both middle fermion occupations and extensive bosonic occupation, and must retain the full Hamiltonian.

All new deductions in this note are research results with explicit arguments, not independently certified theorems. The accompanying script checks Casimir normalizations, oscillator constants, full-subspace Sylvester identities, and quartic norm bounds in finite models; it does not simulate the BFSS thermal state.
