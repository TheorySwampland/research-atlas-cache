# Ordered spectrum and recoverable quantum code from the finite screen

## Result

The [finite-environment screen](finite-flavor-coherent-screen.md) has an exact Stinespring isometry with a record whose logarithmic dimension is o(n^2). This has two concrete consequences beyond the earlier mean-energy/min-entropy comparison.

First, one obtains an ordered eigenvalue comparison with an explicit index divisor. It needs no Markov window-probability factor and no auxiliary positive energy slack beyond the channel's own energy error. The divisor is subexponential in n^2, not equal to one.

Second, every source energy window of positive extensive counting rate contains a quantum code with the same leading logarithmic dimension that is recoverable from the actual physical output. The recovery is in entanglement-transmission error for a chosen code, not diamond-norm recovery of the entire source space. All encoded states obey the physical mean-energy budget. No hard target spectral-support claim is inferred from that mean.

The source low-energy entropy is not evaluated by either result. They do not prove the 9/14 counting asymptotic, select a unique planar thermal limit, or change the original order of limits.

## Fixed channel and record

Retain fixed 0<m<=1, 0<=a<1/5, c>0 and E_*>0. The source Hamiltonian is
\[
\widehat H_n=H_{n,m}^{\rm amb}+cn^{-a}\mathcal C_n,
\qquad \mathscr E_n=\mathbf1_{[0,E_*n^2]}(\widehat H_n)\mathscr H_n^{\rm amb}.
\]
The target is the original physical Hamiltonian at
\[
M_n=n+q_n,\qquad q_n=O(n^{(1+a)/2}),\qquad
\gamma=(1-5a)/14>0.
\tag{1}
\]
Use the fixed finite-average channel from the companion, denoted Phi, and its finite Kraus record E_rec of dimension D_n. Its exact coherent isometry V satisfies
\[
\begin{gathered}
\Phi(\rho)=\operatorname{Tr}_{E_{\rm rec}}V\rho V^*,\qquad V^*V=I,\\
\Phi(I)\preceq\Gamma_n I,\qquad
V^*(H_{M_n,m}^s\otimes I)V
\preceq H_E+\epsilon_n n^2 I
\preceq\widehat H_n|_{\mathscr E_n}+\epsilon_n n^2 I,\\
\epsilon_n\le Cn^{-\gamma},\qquad
D_n\le s_n\Gamma_n,\quad s_n=O(n^7),\quad
\log\Gamma_n=O(n^{1+a}\log n).
\end{gathered}
\tag{2}
\]
Every output Kraus vector lies in the actual physical form domain. There is no replacement of the signed interaction, no fermion deletion, and no energy subtraction. The record is not added to the definition of the physical trace.

The same channel and record can be restricted to any smaller source spectral window x<=E_*. The construction does not have to be rerun at each x.

## Ordered eigenvalue comparison

Let \(\widehat E_j^{(n)}\), j=1,...,dim E_n, be the source penalized eigenvalues in nondecreasing order, with multiplicity. Let \(E_k^{s,(M_n)}\) be the complete ordered physical target spectrum. Positive mass makes the spectra discrete with finite counts.

The spectrum of H_(M_n)^s tensor I_(D_n) is the physical target spectrum with each multiplicity multiplied by D_n. Apply min--max to the isometric source trial space V E_n and to (2). This proves
\[
\boxed{E_{\lceil j/D_n\rceil}^{s,(M_n)}
\le\widehat E_j^{(n)}+\epsilon_n n^2,
\qquad1\le j\le\dim\mathscr E_n.}
\tag{3}
\]
The argument applies to the closed quadratic form; it does not assume that the trial space is invariant under the target Hamiltonian. In particular, it has no dependence on adjacent eigenvalue spacing.

Writing energy-density counting functions as in the previous batch gives, simultaneously for 0<=x<=E_*,
\[
\boxed{\mathcal N_{M_n}^s\!\left[
(n/M_n)^2(x+\epsilon_n)\right]
\ge\left\lceil\widehat{\mathcal N}_n(x)/D_n\right\rceil.}
\tag{4}
\]
A zero source count has ceiling zero. Formula (4) has no additional inverse-window probability loss, and remains meaningful when the count has no extensive rate. The logarithm of the index divisor remains o(n^2).

The companion's stronger unpenalized reference H_E gives (3) also with the j-th ordered eigenvalue of H_E in place of widehat E_j. It is important that H_E is the unpenalized Hamiltonian restricted to the penalized source window, not the entire ungauged Hamiltonian.

Equation (3) is not a level-by-level multiplicity-preserving embedding into the original physical target. The record factor is explicit. It cannot be omitted, even though its logarithm is subextensive.

## A finite-record decoupling lemma

The following finite-dimensional lemma is proved here to specify the quantum-information conclusion precisely. Let Phi:A_d -> B be a CPTP map with an isometric dilation V:A_d -> B tensor E_D, where dim E_D=D<infinity. Assume
\[
\Phi(I_{A_d})\preceq\Gamma I_B.
\tag{5}
\]
Only the span of the finite Kraus images is relevant, so B can be replaced by a finite-dimensional subspace even when the physical target Hilbert space is infinite.

Let T=Phi^c be the complementary channel to E_D. For a Haar random isometry W:C^k -> A_d, send one half of a normalized maximally entangled state through W and then V. Let rho_RE(W) be its reference/record marginal, and set
\[
\sigma_E=T(I_d)/d,\qquad \pi_R=I_k/k.
\]
For d>=2,
\[
\boxed{\mathbb E_W\|\rho_{RE}(W)-\pi_R\otimes\sigma_E\|_1
\le\sqrt{2kD\Gamma/d}.}
\tag{6}
\]
Here no approximate-design assumption or numerical Haar sample is required.

To prove (6), let E_ab be source matrix units and define
\[
S_1=\operatorname{Tr}[T(I)^2],\qquad
S_2=\sum_{a,b}\operatorname{Tr}[T(E_{ab})T(E_{ba})].
\]
The pure Choi state of V has complementary marginals on A tensor E and B. Thus
\[
S_2=d^2\operatorname{Tr}[\Phi(I/d)^2]\le d\Gamma,
\tag{7}
\]
where (5) and unit trace give the last inequality.

If w_i are the orthonormal columns of W, the exact second moments are
\[
\begin{aligned}
\mathbb E\bigl[|w_i\rangle\langle w_i|^{\otimes2}\bigr]
 &=\frac{I+F}{d(d+1)},\\
\mathbb E\bigl[|w_i\rangle\langle w_j|\otimes
 |w_j\rangle\langle w_i|\bigr]
 &=\frac{F-I/d}{d^2-1},\qquad i\ne j.
\end{aligned}
\tag{8}
\]
Conjugation invariance leaves only I,F; their traces and swap traces determine these coefficients. Expanding the reference matrix units in rho_RE gives
\[
\mathbb E\operatorname{Tr}\rho_{RE}^2
=\frac{d-k}{kd(d^2-1)}S_1
+\frac{kd-1}{kd(d^2-1)}S_2.
\]
Since the mean is pi_R tensor sigma_E, subtraction of its purity yields exactly
\[
\mathbb E\|\rho_{RE}-\pi_R\otimes\sigma_E\|_2^2
=\frac{kd-1}{kd(d^2-1)}(S_2-S_1/d)
\le\frac{d\Gamma}{d^2-1}.
\tag{9}
\]
Use ||X||_1<=sqrt(kD)||X||_2, Jensen, and d/(d^2-1)<=2/d to prove (6).

This is the usual second-moment decoupling mechanism. Primary background is Dupuis, Berta, Wullschleger and Renner, [One-shot decoupling](https://arxiv.org/abs/1012.6044). The dimension estimate actually used here is (6)-(9), with all factors displayed.

## A recoverable physical low-energy code

Fix a nonempty smaller source window
\[
\mathscr E_n(x)=\mathbf1_{[0,xn^2]}(\widehat H_n)\mathscr H_n^{\rm amb},
\quad d_n(x)=\dim\mathscr E_n(x),\quad0\le x\le E_*.
\tag{10}
\]
Restriction of the fixed channel to this space still satisfies Phi(I)<=Gamma_n I and has record dimension at most D_n. For 0<eta<1 and d_n(x)>=2, choose any integer
\[
1\le k\le\left\lfloor
\frac{\eta^2d_n(x)}{4D_n\Gamma_n}\right\rfloor
\tag{11}
\]
when the right side is nonzero. Equation (6) supplies an encoder W:C^k -> E_n(x) for which the record/reference trace distance is at most eta.

Purification equivalence, followed by the trace-distance/fidelity inequalities, gives a decoding channel R from the physical output to the logical k-dimensional register such that
\[
\boxed{\|({\rm id}\otimes\mathcal R\Phi W)
 (|\Omega_k\rangle\langle\Omega_k|)
-|\Omega_k\rangle\langle\Omega_k|\|_1
\le2\sqrt\eta.}
\tag{12}
\]
Here Phi W denotes the encoded channel rho -> Phi(W rho W*). To spell out the step: pi_R tensor sigma_E has a purification equal to the logical maximally entangled state tensored with a purification of sigma_E. Uhlmann's isometry on the purifying physical factor, with an auxiliary decoding space if needed, aligns it with the actual pure encoder output. Tracing the auxiliary space produces R. Standard primary context for this decoupling-to-decoding step is Dupuis, Szehr and Tomamichel, [A decoupling approach to classical data transmission over quantum channels](https://arxiv.org/abs/1207.0067); no property of BFSS is imported from that work.

For every logical input density, not only the maximally mixed code state, the original physical mean energy obeys
\[
\boxed{\operatorname{Tr}H_{M_n,m}^s\,
\Phi(W\rho W^*)\le n^2(x+\epsilon_n).}
\tag{13}
\]
This follows directly from the operator inequality (2) and the hard source window. The decoder is a mathematical recovery channel; no low-energy implementation or complexity bound is claimed for it.

For any fixed s>0 take eta=n^(-2s). If d_n(x)/(D_n Gamma_n n^(4s)) diverges, one may choose k with
\[
\log k\ge\log d_n(x)-\log D_n-\log\Gamma_n
-4s\log n-O(1),
\tag{14}
\]
and recovered maximally entangled trace distance at most 2n^(-s). Consequently every positive extensive source counting rate is retained as a recoverable logical rate:
\[
\frac{\log k}{n^2}
=\frac{\log d_n(x)}{n^2}-o(1),
\qquad \frac{M_n^2}{n^2}\longrightarrow1.
\tag{15}
\]
This is not the assertion that all d_n(x) source dimensions are recoverable. The encoder and decoder are chosen subcode maps, may depend on x,n,m,a,c, and are not supplied as efficient algorithms. The errors in (12) are entanglement-transmission errors for that code, not a dimension-independent diamond-norm error over the full source window.

No assumption of a positive extensive rate is needed for (3)-(4); it is only needed to interpret (14)-(15) as a nonzero asymptotic quantum rate. In a parity-superselected interpretation one can work on the larger of the two source fermion-parity sectors, costing at most log 2 in the source logarithmic dimension. The full original fermion module and interaction are not replaced by a bosonic model.

## Evidence boundary and effect on the research target

The finite-record statement is stronger than an entropy inequality for a single density. It identifies how much information the explicit screen can leak and shows that a leading-rate quantum subcode can avoid that leakage. It does not make the old continuous-average channel reversible, and finite flavor selection was not claimed to approximate that channel in trace norm or diamond norm.

The coherent dilation uses an ancillary record. Formula (3) retains its multiplicity explicitly; formula (12) removes its information leakage only on a smaller chosen code. Neither is a multiplicity-preserving physical isometry on the entire source spectrum. The output code states have bounded mean physical energy; they are not claimed to have exact support below the threshold appearing in the independent spectral comparison (4).

All inherited screening geometry and whole-window energy estimates keep their previous status. The additional matrix averaging, finite Kraus description, min--max argument and second-moment decoupling calculation are given explicitly. No numerical examples, sampling run, independent subagent audit or formal verification was performed.

The actual corner charge bound O(rN^2) and the mismatch between downward deletion and upward screening scales remain unresolved. This batch does not manufacture the missing fixed-parameter rank limit, a regulator-uniform estimate, or the target 9/14 state-counting coefficient. It supplies a controlled coherent object for subsequent cross-rank arguments, rather than only a classical entropy/counting recovery.
