# Exponentially accurate finite Fock reduction

## Result

At each fixed positive mass and on every compact positive inverse-temperature interval, a **single fixed normalized bosonic cutoff** retains the original full-singlet pressure, Gibbs state, and normalized energy with stretched-exponential error in rank. No limit of the cutoff coefficient is needed after choosing it sufficiently large.

The source [planar variational route](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/planar-variational-route.md) established the uniform error `C(1+log K)/K`. The present statement improves that error to one that is summable over geometric rank sequences. This removes the fixed-cutoff-error accumulation in the source [singlet rank continuity](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/singlet-rank-continuity.md#cutoff-accounting), but **does not construct either missing multiplier comparison**.

All thermal bounds used here are derived from an elementary ambient oscillator estimate and one invariant Gaussian trial. In particular this note does not inherit the long extensive heat-covering theorem or the dilute-block lower bound. It does not upgrade the evidence status of any earlier result that did depend on those inputs.

## Precise statement

Use the conventions of [high-number spectral tail](high-number-spectral-tail.md). Fix `0<m<=1` and `I=[b,B]` with `0<b<=B<infinity`. There exist finite constants `K,c,C_0>0`, depending on `m,I` but not on rank, such that the finite form compression
\[
C_N=H_{N,m}|_{P_{\lceil K N^2\rceil+4}\mathcal H_{\rm phys}},
\quad Z_C(\beta)=\operatorname{Tr}e^{-\beta C_N},
\quad \rho_C=Z_C^{-1}e^{-\beta C_N}
\tag{1}
\]
obeys, for all sufficiently large `N`, uniformly on `I`,
\[
\boxed{
\begin{aligned}
0\le N^{-2}(\log Z_H-\log Z_C)&\le C_0e^{-cN^{3/2}},\\
\|\rho_H-\rho_C\|_1&\le C_0e^{-cN^{3/2}},\\
N^{-2}|\langle H\rangle_{\rho_H}-\langle C_N\rangle_{\rho_C}|
&\le C_0e^{-cN^{3/2}}.
\end{aligned}}
\tag{2}
\]
The finite Gibbs state is extended by zero outside the cutoff. The projection is independent of inverse temperature throughout `I` and an enclosing interval. All fermions and the full singlet projection remain present.

The proof gives explicit, very conservative cutoff parameters and error estimates below. It does not assert a rank limit for the finite matrices. The constant `K` diverges as mass vanishes, so (2) is not a uniform mass-removal theorem.

## Elementary full-trace bound

The massive confinement inequality, valid on the ambient space, is
\[
H\succeq T+(m^2/2)W-32d/m^2,\qquad d=N^2-1.
\tag{3}
\]
The scalar comparison oscillator has `D=9d` coordinates and frequency `m/sqrt(2)`. Eigenvalue comparison followed by the ambient trace gives
\[
\boxed{
Z_H(\beta)\le
2^{8d}\exp(32\beta d/m^2)
[2\sinh(\beta m/(2\sqrt2))]^{-9d}.}
\tag{4}
\]
This uses ordered eigenvalues, not operator monotonicity of the exponential. The factor `2^(8d)` is the full fermionic module dimension. Restricting to physical singlets only reduces the trace.

For a lower bound, the normalized invariant frequency-one bosonic Gaussian tensored with the vacuum of all eight complex adjoint fermion species is a physical vector. Its exact expectations are
\[
\langle T\rangle=9d/4,\quad
\langle V\rangle=9d,\quad
\langle F\rangle=0,\quad
\langle m^2W\rangle=9m^2d/4.
\]
The Yukawa expectation vanishes by bosonic parity. Scalar spectral Jensen therefore gives
\[
\boxed{Z_H(\beta)\ge e^{-\beta c_m d},
\qquad c_m=(45+9m^2)/4.}
\tag{5}
\]
The trial is not used as an approximation to the Gibbs state.

Choose an enclosing interval `J_beta=[b_0,B_0]=[b/2,2B]`. Define
\[
A=8\log2+16B_0/m^2+B_0c_m
+9\max\{0,-\log[2\sinh(b_0m/(4\sqrt2))]\},
\]
\[
e=\max\{1,2(A+1)/b_0\}.
\tag{6}
\]
Equations (4)--(5) give, for `beta in J_beta`,
\[
\log\frac{Z_H(\beta/2)}{Z_H(\beta)}\le AN^2.
\]
Using the nonnegative original Hamiltonian, not the shifted comparison oscillator, gives
\[
\boxed{\Pr_{\rho_H}\{H>eN^2\}
\le e^{-\beta eN^2/2}\frac{Z_H(\beta/2)}{Z_H(\beta)}
\le e^{-N^2}.}
\tag{7}
\]
Thus an extensive energy window carries almost all actual Gibbs weight at **every fixed positive temperature**, without a low-temperature hypothesis.

## Spectral trace transfer

Use the energy density `e` from (6) in the spectral-tail theorem. Let `kappa,L,r_N,M_L,eta_N` have precisely the meanings given there, and choose
\[
K=2\kappa+3,\qquad L=\lceil K N^2\rceil+4.
\tag{8}
\]
For large rank `r_N<1/2`. If `r=rank 1_[0,eN^2](H)`, the eigenvalue comparison, including multiplicities, gives
\[
Z_C(\beta)\ge\sum_{j=1}^r e^{-\beta\lambda_j(C)}
\ge e^{-\beta\eta_N}\sum_{j=1}^r e^{-\beta\lambda_j(H)}
\ge e^{-\beta\eta_N}(1-e^{-N^2})Z_H(\beta).
\tag{9}
\]
This also shows that the cutoff has enough dimensions; no assumed density-of-states estimate enters. The shifted compressed eigenvalues need not themselves lie below the original energy threshold.

Compression min--max gives `Z_C<=Z_H`. Hence, uniformly on `J_beta`,
\[
\boxed{0\le\log Z_H-\log Z_C\le\Delta_N,
\qquad \Delta_N=B_0\eta_N+2e^{-N^2}.}
\tag{10}
\]
Here `-log(1-e^(-N^2))<=2e^(-N^2)` for `N>=2`.

Since `L=O_(m,I)(N^2)`, `M_L=O_(m,I)(N^3)` and
`r_N=O_(m,I)(N exp(-c_kappa N^(3/2)))`. In particular
\[
\Delta_N\le C_{m,I}N^5 e^{-2c_\kappa N^{3/2}}+2e^{-N^2}
\tag{11}
\]
for sufficiently large rank. No fixed `K` error remains as rank increases.

## State and nonbounded energy

The exact relative entropy identity is
\[
D(\rho_C\|\rho_H)=\log Z_H-\log Z_C.
\tag{12}
\]
Indeed the expectation of the full quadratic form in `rho_C` equals the expectation of its finite compression. Its entropy and energy are finite. Quantum Pinsker gives
\[
\boxed{\|\rho_C-\rho_H\|_1\le\sqrt{2\Delta_N}.}
\tag{13}
\]
The reverse relative entropy generally is infinite because of the different supports.

Energy requires a separate argument. Let `Y=H/N^2`. The heat ratio in (6) bounds its tail by
\[
\Pr\{Y>x\}\le\min\{1,e^{(A-b_0x/2)N^2}\}.
\]
Integrating above the threshold `e` in (6) gives
\[
\langle Y^2\rangle\le M_2,
\qquad M_2=e^2+4e/b_0+8/b_0^2.
\tag{14}
\]
Thus for `f_N=N^(-2)log Z_H` one has `0<=f_N''<=M_2 N^2` on `J_beta`.

Put `q_N=N^(-2)log Z_C`. Both functions are smooth and convex, and their derivatives are the respective negative energy densities. Equation (10) says `0<=f_N-q_N<=Delta_N/N^2` on the larger interval. Forward and backward convex secants, with `beta +/- h` still in `J_beta`, give
\[
|f_N'(\beta)-q_N'(\beta)|
\le\frac{\Delta_N}{N^2h}+\frac{M_2N^2h}{2}.
\]
For sufficiently large rank, choose `h=sqrt(2 Delta_N/M_2)/N^2`. Consequently
\[
\boxed{N^{-2}|\langle H\rangle_{\rho_H}-\langle C_N\rangle_{\rho_C}|
\le\sqrt{2M_2\Delta_N}.}
\tag{15}
\]
This is a finite-rank derivative estimate, not an assumption of differentiability of a planar pressure. Combining (10)--(15), and absorbing polynomial prefactors into a smaller positive exponent, proves (2).

## A fixed finite model for the remaining rank problem

The finite physical space has the explicit ambient dimension bound
\[
\dim P_L\mathcal H_{\rm phys}
\le2^{8d}\binom{9d+L}{L}=e^{O_{m,I}(N^2)}.
\tag{16}
\]
This is not a claim of computational efficiency. It records a genuine finite-dimensional approximation with all physical interactions retained.

For the same `m,I`, every fixed `K'>K` can instead use the common convention `P_floor(K' N^2)` for all sufficiently large ranks. The upper-tail theorem with the same energy threshold still leaves the necessary four-level guard band; (10)--(15) have the same form with constants depending on `K'`. Therefore each of pressure and energy has exactly the same rank limsup and liminf as its finite-Fock counterpart. Existence of its full-sequence limit is equivalent to existence of the corresponding finite-Fock limit at this one sufficiently large fixed cutoff.

The equivalence does not turn pressure convergence into energy convergence at a nondifferentiable limiting pressure. Pressure and energy are separately approximated by their corresponding finite quantities.

## Removal of the cutoff-accumulation obstacle

Fix `m,beta` and one sufficient `K'` as above. Write `p_N^K` for this normalized finite pressure and `p_N` for the full pressure. The result gives
\[
0\le p_N-p_N^K\le d_N,\qquad
0\le d_N\le Ce^{-cN^{3/2}}
\tag{17}
\]
for large rank. This differs from the old rank-independent error `d_K=C(1+log K)/K`.

Suppose, as an explicitly **unproved additional input**, that finite-Fock rank maps establish
\[
p_{aN}^K\ge p_N^K-r_N^{\rm rank},\qquad a=2,3,
\]
\[
\sum_{j\ge0}\sup_{r\ge2^jn}r_r^{\rm rank}\longrightarrow0
\quad(n\to\infty),\qquad r_N^{\rm rank}\ge0.
\tag{18}
\]
Then the full pressure satisfies
\[
p_{aN}\ge p_N-r_N^{\rm rank}-d_N.
\tag{19}
\]
The added error is harmless because
\[
\sum_{j\ge0}\sup_{r\ge2^jn}d_r
\le C\sum_{j\ge0}e^{-c(2^jn)^{3/2}}\longrightarrow0.
\tag{20}
\]
Combined with the source's separately established one-sided relative-rank continuity, (18) would therefore imply convergence by its two-multiplier criterion. Here that continuity is invoked only in this conditional implication, not in the proofs of (2), (3), or (17).

Nothing in this batch proves (18), the required energy-limit regularity, mass removal, or the target low-temperature exponent and coefficient. The concrete advance is that the complete fixed-mass thermal problem can now be moved to a single finite number window with summably small error. The unresolved finite-window problem still includes the large algebraic restriction kernel and the full Hamiltonian transport after orthonormalization.
