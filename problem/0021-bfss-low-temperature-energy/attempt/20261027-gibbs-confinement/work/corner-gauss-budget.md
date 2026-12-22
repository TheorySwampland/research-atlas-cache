# Actual corner Gauss charge after deleting colors

## Result and scope

The preceding screening theorem transports a sufficiently charge-controlled ambient state upward in rank. A reverse comparison requires a quantitative estimate of the charge created by taking a corner of a genuine physical state. Gauge invariance of the reduced density is not the same as singlet support. This note bounds the actual **total** corner Gauss Casimir, including the bosonic orbital current and every retained fermion.

Let N >= 4, n=N-r >= N/2, and 1 <= r <= N/2. At every fixed positive scalar mass and on compact positive inverse-temperature intervals, the dilated rank-n corner marginal of the original rank-N singlet Gibbs state satisfies

\[
\boxed{\operatorname{Tr}(\mathcal C_n\tau_n)\le C_{m,I}\,rN^2.}
\tag{1}
\]

The same estimate holds uniformly for normalized physical spectral densities supported below E_* N^2, with a constant depending on m,E_*. It does not count their eigenvectors. It is not a claim that the corner is a singlet, that its charge is small in absolute units, or that its charged probability tends to zero.

The proof keeps the sum of all nine orbital currents together before Haar averaging. Estimating them separately would destroy the Gauss-law cancellation used below. It yields a more precise finite-state bound, including an explicit weighted kinetic quantity. No screen geometry or thermal large-rank limit is needed for this estimate.

## Corner convention

Retain the prescribed trace-orthonormal generators, full fermion module and original Hamiltonian

\[
H_{N,m}=T+V+F+m^2W,\qquad W=N R^2/2,
\quad R^2=\sum_I\operatorname{Tr}X_I^2.
\]

Choose a fixed fundamental rank-n projector P and put Q=1-P. The real color space splits orthogonally as

\[
\mathfrak{su}(N)=\mathfrak{su}(n)\oplus B,
\qquad \dim_{\mathbb R}B=N^2-n^2.
\tag{2}
\]

This induces an ordinary boson tensor factorization and a compatible graded fermion factorization. For an even physical density rho, take its partial trace over B, and apply the unitary coordinate dilation

\[
Y_I=\sqrt{N/n}\left(PX_IP-\frac{\operatorname{Tr}(PX_I)}nP\right),
\qquad p_Y=\sqrt{n/N}\,p_A.
\tag{3}
\]

Denote the resulting density by tau_n. It is an actual state of the complete ambient rank-n model and is SU(n)-invariant. The dilation changes neither the angular generators nor their Casimir. It also identifies the frequency-one corner oscillator number exactly with the rank-n frequency-one oscillator number. In particular this is not restriction of arbitrary L2 functions to a lower-dimensional configuration set.

For a positive trace-class rho define the weighted kinetic form

\[
\mathcal K_N(\rho)=\sum_{I,a}\operatorname{Tr}
 \rho\,(p_I^a R^2 p_I^a)
 =\sum_j w_j\int R^2|\nabla\psi_j|^2\,dX,
\tag{4}
\]

where rho=sum_j w_j |psi_j><psi_j| and the second expression is the positive form interpretation. Initially the argument can be made on smooth physical vectors. The finite-K form completion is described below.

## A Haar projector identity with vector-valued coefficients

For a Haar rank-r orthogonal projector Q on C^N set

\[
a_{N,r}=\frac{r(Nr-1)}{N(N^2-1)},\qquad
b_{N,r}=\frac{r(N-r)}{N(N^2-1)}.
\tag{5}
\]

Conjugation invariance, Tr Q=r and Tr Q^2=r give

\[
\mathbb E(Q_{ij}\overline{Q_{kl}})
=a_{N,r}\delta_{ij}\delta_{kl}
+b_{N,r}\delta_{ik}\delta_{jl}.
\tag{6}
\]

One can obtain the two coefficients by taking the squared trace and the Hilbert--Schmidt trace of this covariance. Thus, for every complex linear map L from M_N(C) to any finite-dimensional Hilbert space,

\[
\boxed{\mathbb E\|L(Q)\|^2
=a_{N,r}\|L(I)\|^2+b_{N,r}\|L\|_{\rm HS}^2.}
\tag{7}
\]

The statement extends by completion to Hilbert-valued coefficients. This is just a second Haar moment; general Haar integration is standard, for example Collins and Sniady, [math-ph/0402073](https://arxiv.org/abs/math-ph/0402073). No asymptotic freeness or random-state assumption is made.

Fix a point X and a spinor wavefunction psi. Write

\[
Y_I(X)=\sum_a t^a p_I^a\psi(X),\qquad
L_{X,\psi}(Z)=\sum_{I=1}^9(X_IZY_I-Y_IZX_I).
\tag{8}
\]

The matrices Y_I have values in the complete fermion space. In (8) each momentum has already acted on psi; it does not act on the X standing to its right. This normal-order convention avoids a spurious scalar term in the matrix Gauss current. In particular

\[
L_{X,\psi}(I)=i\sum_a t^aG_{N,b}^a\psi(X),
\]

where G_{N,b} is the total bosonic color generator, summed over all nine matrices. The Hilbert--Schmidt norm of Z -> XZY is ||X||_HS ||Y||_HS, also for Hilbert-valued Y. Consequently

\[
\|L_{X,\psi}\|_{\rm HS}
\le2\sum_I\|X_I\|_{\rm HS}\|Y_I\|_{\rm HS}
\le2R\,|\nabla\psi|.
\tag{9}
\]

Equations (7)-(9) retain the cancellations in L(I), rather than replace its norm by a sum of nine squared current norms.

## Boundary orbital current

For t in the embedded su(n), decompose its full generator into corner and boundary factors:

\[
G_N(t)=G_A(t)+G_B(t),\qquad
G_B=G_{B,b}+G_{B,f}.
\tag{10}
\]

The spectator adjoint and the relative scalar color coordinate are trivial under SU(n). The boundary bosonic generator comes only from the cross matrices. Its matrix-valued normal-ordered expression is the traceless part on P C^N of

\[
-iP\,L_{X,\psi}(Q)P.
\tag{11}
\]

This follows by splitting the upper-left block of the full normal-ordered commutator into its corner commutator and the two cross products. Both compression to P and removal of its scalar trace are Hilbert--Schmidt contractions.

The expectation of the squared boundary orbital generator is the same for every orientation of P when rho is a physical state: global simultaneous color conjugation acts trivially on its support. Average (11), then use (7)-(9), to obtain the finite-state inequality

\[
\boxed{\langle\mathcal C_{B,b}\rangle_\rho
\le a_{N,r}\langle\mathcal C_{N,b}\rangle_\rho
+4b_{N,r}\mathcal K_N(\rho).}
\tag{12}
\]

Haar averaging is an evaluation of a fixed invariant state's expectation. The original physical state is not replaced by a distribution of independent matrix entries or by a semiclassical state.

## Fermion bound and exact use of Gauss' law

The complete N-rank fermion module is Lambda(C^8 tensor sl_N C). Its Casimir obeys

\[
\mathcal C_{N,f}\le24N(N^2-1)I.
\tag{13}
\]

Here is the normalization check. For q complex adjoint species each positive root has occupation at most q. Every dominant weight in the exterior algebra is dominated by 2q rho_W, with rho_W the Weyl vector. Casimir monotonicity on dominant weights and rho_W^2=N(N^2-1)/12 give q(q+1)N(N^2-1)/3. Taking q=8 gives (13). This is also the estimate derived in [boson-number-barrier.md](boson-number-barrier.md); its proof does not impose a separate fermion singlet condition.

The boundary fermions, as an SU(n) module, are

\[
\Lambda\left(\mathbb C^{8r}\otimes
  (\mathbb C^n\oplus(\mathbb C^n)^*)\right)
\tag{14}
\]

up to SU(n)-trivial factors. A U(n) highest weight mu occurring in (14) has -8r <= mu_i <= 8r. Its SU(n) Casimir is

\[
\sum_i\mu_i^2-\frac{(\sum_i\mu_i)^2}{n}
+\sum_i(n+1-2i)\mu_i.
\]

Since sum_i |n+1-2i| <= n^2/2, this proves the full boundary-module bound

\[
\boxed{\mathcal C_{B,f}\le(64nr^2+4rn^2)I.}
\tag{15}
\]

It is unnecessary to assume that the boundary is center neutral or separately invariant. The corner's actual support is center neutral, but enlarging the boundary module in (15) is harmless.

For a physical vector, G_N^a psi=0 for every full color generator. Hence G_{N,b}^a psi=-G_{N,f}^a psi, and, for each embedded su(n) generator, G_A^a psi=-G_B^a psi. These are equalities on the original vector, not identities on arbitrary ambient states. Thus

\[
\langle\mathcal C_{N,b}\rangle_\rho
=\langle\mathcal C_{N,f}\rangle_\rho,
\qquad
\langle\mathcal C_n\rangle_{\tau_n}
=\langle\mathcal C_B\rangle_\rho.
\tag{16}
\]

Combining ||u+v||^2 <= 2||u||^2+2||v||^2 with (12)-(16) gives the main finite-state estimate

\[
\boxed{\begin{aligned}
\operatorname{Tr}(\mathcal C_n\tau_n)
\le{}&48r(Nr-1)+128nr^2+8rn^2\\
&+\frac{8rn}{N(N^2-1)}\mathcal K_N(\rho).
\end{aligned}}
\tag{17}
\]

All terms are actual total-charge quantities. The only analytic input in (17) beyond physical support is finiteness of (4). For r<=N/2 and K_N(rho)<=K_0 N^4, (17) gives (1), for example with the conservative constant 200+16K_0.

## The weighted kinetic quantity in actual thermal and spectral states

This step verifies the missing moment for the actual states, rather than assuming it from a product of mean kinetic energy and mean radius. Put D=9(N^2-1). For a normalized positive-mass H eigenfunction of energy E, integration by parts with the scalar weight R^2 gives

\[
\frac1{2N}\int R^2|\nabla\psi_E|^2
=E\langle R^2\rangle_E+\frac D{2N}
-\langle R^2(V+F+m^2W)\rangle_E.
\tag{18}
\]

For an inequality it is enough to use bounded smooth concave truncations g_L(R^2) increasing to R^2, with 0<=g_L'<=1 and Delta g_L<=2D. Dropping positive V and mass terms gives a bound uniform in L. Monotone convergence then proves finite weighted kinetic form and the inequality below. The eigenfunction radius estimate in [gibbs-radius-tail.md](gibbs-radius-tail.md) supplies all needed polynomial position moments. No product of noncommuting form inequalities is squared.

The pointwise full Yukawa estimate is

\[
\|F(X)\|\le\sqrt{32N(N^2-1)}\,R.
\tag{19}
\]

For a density rho commuting with H, average the eigenfunction inequality and apply Cauchy--Schwarz to its spectral mixture. One obtains

\[
\boxed{\begin{aligned}
\mathcal K_N(\rho)\le{}&
2N\sqrt{\langle H^2\rangle_\rho\langle R^4\rangle_\rho}+D\\
&+2N\sqrt{32N(N^2-1)}\langle R^4\rangle_\rho^{3/4}.
\end{aligned}}
\tag{20}
\]

For the physical Gibbs state at fixed positive m, the elementary oscillator heat upper bound and invariant Gaussian lower bound give <H^2> <= C N^4. The actual radial exponential moment, summed with the same elementary heat ratio, gives <R^4> <= C N^2. These are the inputs already used in [finite-fock-rank-reduction.md](finite-fock-rank-reduction.md), not the later extensive heat-covering or dilute-block hypotheses. Equation (20) therefore yields K_N <= C N^4 uniformly on compact positive inverse-temperature intervals.

For any nonempty physical spectral window [0,E_* N^2], its normalized uniform spectral density has <H^2> <= E_*^2 N^4. The individual radius estimate

\[
\langle e^{NmR^2/2}\rangle_E\le2e^{8E/(3m)}
\]

implies <R^4> <= C_{m,E_*} N^2 after integrating its tail. Averaging normalized probabilities does not introduce a factor equal to the number of eigenvectors. Thus (17) applies uniformly to every such spectral density, including at thresholds with degenerate levels.

The heat and spectral arguments fix m>0 first. None of their constants is asserted uniform as m decreases to zero.

## Domain, provenance, and remaining boundary

The algebra of currents is first applied to smooth compact physical spinors and their color rotations. Radial compact cutoffs commute with all gauge generators, and gauge averaging preserves compact smooth cores. Formula (20) supplies the weighted-gradient control for the physical eigenfunction mixtures used here. Cutoff approximation, the closed positive Casimir forms, and finite-rank spectral approximation then extend (12), (16), and (17) to those mixtures. The fixed corner dilation commutes with the representation and does not alter these forms.

The new ingredient is the joint-current covariance (12) and its application to the actual total charge of a reduced physical thermal or spectral state. The basic corner factorization, color isotropy, and entropy bookkeeping already occur in the source's [complete defect rank comparison](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/complete-defect-rank-comparison.md), especially its fresh charge/entropy interface. They are not claimed as new here. The scalar Haar identity and representation bounds needed for (17) have been included explicitly.

The companion [downward soft-Gauss comparison](downward-soft-gauss-comparison.md) combines (17) with the existing exact corner interaction identity. It produces an actual downward thermal and spectral comparison, not a successful closed cycle back to the same physical rank. In particular the estimate O(rN^2) is an upper budget, not an assertion of its sharpness or a lower bound on boundary charge. No numerical examples, independent audit, or formal verification were performed in this batch.
