# A finite-environment coherent screen

## Result and scope

The [uniform spectral screen channel](uniform-spectral-screen-channel.md) retained the complete continuous flavor average. Its energy and identity-image bounds did not control the dimension of a Stinespring environment. A finite-dimensional source alone would give an environment bound whose logarithm can be extensive. That is insufficient for retaining an extensive amount of quantum information.

This note constructs a different screen channel with only a polynomial number of complete flavor assignments. It keeps the original physical branch maps, their exact Gram normalization, and the energy form estimate on the entire source window. Its number of Kraus operators has logarithm O(n^(1+a) log n)=o(n^2). Consequently an exact coherent dilation needs only a subextensive record. The physical output alone need not be reversible on the whole input space.

The finite-flavor selection is an existence proof by a matrix concentration argument, not a numerical sampling exercise or an efficient algorithm. It approximates the averaged energy matrix, not the old channel in diamond norm. All statements fix positive mass before taking rank to infinity.

## Pinned input

The attempt was read at cache commit `732f19d6164ea7f5e0e29046ac969123d0b6b1d1`. The directly inherited result is the fifteenth-batch channel and its branch construction. The sixteenth-batch downward comparison and its unresolved scale mismatch are retained, not replaced by an asserted inverse map.

The read-only source is `TheorySwampland/bfss-matrix-model@104716666422a5bb310d009b335baf713fea58a5`. In particular, the input includes its [moment screen recovery](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/moment-screen-recovery.md), the pointwise worst-flavor estimate in [mesoscopic corner derivative](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/mesoscopic-corner-derivative.md), and the full-normal orbit and multiplication bounds used there. Their existing evidence status is inherited; their geometry is not independently reaudited here.

Fix 0<m<=1, 0<=a<1/5, c>0, and E_*>0. Put
\[
\widehat H_n=H_{n,m}^{\rm amb}+cn^{-a}\mathcal C_n,
\quad S_n=\mathbf1_{[0,E_*n^2]}(\widehat H_n),
\quad \mathscr E_n=S_n\mathscr H_n^{\rm amb},
\tag{1}
\]
where the Casimir is that of the total bosonic and fermionic Gauss generators. Write d_n=dim E_n. The zero-dimensional case is vacuous. Define
\[
R=\max\{1,E_*/c\},\quad
q_n=\lceil\sqrt{R+1}\,n^{(1+a)/2}\rceil,\quad
M_n=n+q_n,\quad \gamma=(1-5a)/14>0,
\tag{2}
\]
and let H_E=H_(n,m)^amb restricted to E_n. Thus 0<=H_E<=E_*n^2. The original coupling, all fermions, the scalar regulator and the energy zero are unchanged.

For sufficiently large n the fifteenth-batch radial isometry and screening parameters give a continuous-average channel Psi with
\[
\Psi^*(H_{M_n,m}^s)\preceq H_E+C_0n^{2-\gamma}I.
\tag{3}
\]
The isometry, all geometric parameters and all flavor probability measures are fixed by this window, not by the input density or temperature.

## A finite Kraus description before averaging flavor

Decompose the source representation as
\[
\mathscr E_n=\bigoplus_{\lambda\in\mathscr L_n}
 V_\lambda\otimes\mathscr M_\lambda,
\qquad d_\lambda=\dim V_\lambda.
\tag{4}
\]
Only finitely many charges occur. The radial polar isometry intertwines the color representation and is therefore the identity on each representation factor, tensored with a multiplicity-space isometry. The invariant localization cutoffs also act on multiplicity space. Denote their composition with this radial map by F_(lambda,j). Their unnormalized branch identity is
\[
\sum_jF_{\lambda j}^*F_{\lambda j}=I_{\mathscr M_\lambda}.
\tag{5}
\]
There are at most J_n=ceil(256n/q_n) branches for each charge, after harmless zero padding.

Let W_(lambda,j,u) be the exact physical singlet isometry after charge pairing, normalized compact carrier and tube/orbit realization, with flavor u. It is isometric on the range of F_(lambda,j); its extension outside that branch domain can be taken contractive. Select an orthonormal basis {e_(lambda,b)} of V_lambda. For a complete assignment u=(u_(lambda,j)), set
\[
K_{\lambda b j}(\boldsymbol u)
=W_{\lambda j,u_{\lambda j}}F_{\lambda j}
(\langle e_{\lambda b}|\otimes I)P_\lambda.
\tag{6}
\]
Every K maps E_n into the genuine physical rank-M_n form domain. Equation (5) gives
\[
\sum_{\lambda,b,j}K_{\lambda b j}(\boldsymbol u)^*
 K_{\lambda b j}(\boldsymbol u)=I_{\mathscr E_n}.
\tag{7}
\]
Consequently every complete assignment defines a CPTP channel Xi_u. Its number of Kraus operators is at most
\[
\Gamma_n:=J_n\sum_{\lambda\in\mathscr L_n}d_\lambda.
\tag{8}
\]
Each Kraus operator is a contraction, so
\[
\Xi_{\boldsymbol u}(I)\preceq\Gamma_n I.
\tag{9}
\]
The continuous product average of Xi_u is the old channel. No finite approximation to a full color twirl is needed: representation partial trace and deletion of off-diagonal charge blocks are already realized by (6). There is one representation dimension factor d_lambda, not d_lambda squared. Coherences lost by this partial trace can instead be stored in the finite Kraus record below.

The previously proved inequalities ell_lambda=(1/2) sum_i |lambda_i|<=R n^(1+a), d_lambda<=n^(2 ell_lambda), and the elementary bound on the number of dominant integral weights give
\[
\boxed{\log\Gamma_n=O(n^{1+a}\log n).}
\tag{10}
\]
Charges absent from E_n can harmlessly be included in the upper budget. No state-count lower bound is assumed.

## Uniform energy of an individual flavor assignment

For every assignment define the positive finite source matrix
\[
A(\boldsymbol u)=n^{-2}\Xi_{\boldsymbol u}^*(H_{M_n,m}^s).
\tag{11}
\]
A polynomial upper bound on its norm is essential. It follows from the unaveraged estimates in the source, not just from (3). A conservative bound is
\[
\boxed{0\preceq A(\boldsymbol u)\preceq B_n I,
\qquad B_n\le C_1n^2.}
\tag{12}
\]
The constant depends on the fixed m,E_*,a,c but not on flavor or n.

Here is the polynomial bookkeeping. Use z_n=(q_n/n)n^(2a), the parameters kappa_geo=delta_geo=eta_geo=z_n^(1/7)/4, and Lambda^2=n^a z_n^(-3/7), exactly as in the fifteenth batch. Its radial scale is K_n=K_0 n^gamma. Denote the rectangular gap by c_geo and the normal tube width by w_n; neither is the penalty coefficient c. For sufficiently large n,
\[
\begin{gathered}
q_n\le Cn^{3/5},\quad L_*\le2Rn^{1+a}\le Cn^{6/5},
\quad\Lambda^2\le Cn^{3/14},\\
c_{\rm geo}^{-1}\le Cn^{2/7},\quad
w_n^{-2}\le Cn^{3/7},\quad
\eta_{\rm geo}^{-1},\delta_{\rm geo}^{-1}\le Cn^{1/14},\quad
\kappa_{\rm geo}^{-2}\le Cn^{1/7}.
\end{gathered}
\tag{13}
\]
These powers follow directly from q_n asymptotic to n^((1+a)/2) and gamma=(1-5a)/14. The strict inequality a<1/5 is kept.

The source's unaveraged polynomial derivative bound is
\[
\sum_j B_{j,u}^*B_{j,u}\preceq
 C\frac n{c_{\rm geo}}L_*^2 I.
\tag{14}
\]
Its right side is at most C n^(129/35). Even after multiplication by 1+eta_geo^(-1), its power is 263/70<4, before using the favorable physical kinetic factor 1/(2M_n). The cutoff and noncommuting inverse-Gram derivatives are bounded by the same source's B_0=Cnq_n/c_geo and B_h=C kappa_geo^2/w_n^2. Their Gram inverse is uniformly bounded because G>=1-e^(-2n), and their polynomial powers are smaller. Thus the full unaveraged horizontal allowance is safely O(n^4).

The vertical oscillator cost is bounded by C w_n^(-2)(1+L_*/n)(nq_n+L_*), of power at most 78/35<4. The full orbit estimate uses the complete fermion module and terms of the form M_n q_n/c_geo, M_n q_n/g_geo and (L_*^2+M_n L_*)/(M_n c_geo). These also have power below four. The scalar geometric and localization terms in the pinned recovery have the same property. All inverse shape factors (1-kappa_geo)^(-2), (1-delta_geo)^(-1) are bounded.

After radial normalization, source kinetic energy, positive multiplication energy and squared radius still have the uniform positive-moment bounds O(n^2), O(n^2), O(n). The deterministic multiplication comparison holds for every flavor separately and needs no Haar cancellation. It preserves the original signed Yukawa term. Source derivative terms involving localization are summed as unnormalized branches: (5) and the established localization IMS bound control their total. No uniform normalized energy for a rare individual branch is assumed.

These estimates hold for arbitrary invariant source densities. Formula (6) on a general source density depends only on its charge-diagonal representation partial traces. Those define precisely such an invariant density, with the same original energy and invariant positive moments. Taking a supremum over normalized source vectors gives (12). This deliberately loose bound only controls the number of flavor samples; it is not an estimate of the actual Gibbs energy.

## Matrix averaging with logarithmic dimension dependence

The source dimension is at most exponential in n^2. At inverse temperature one,
\[
d_n\le e^{E_*n^2}\operatorname{Tr}_{\rm amb}e^{-\widehat H_n}
\le e^{E_*n^2}Z_{n,m}^{\rm amb}(1)\le e^{C_2n^2},
\tag{15}
\]
by the elementary comparison oscillator bound at fixed positive mass. No extensive physical heat-covering theorem is used.

The bounded finite-matrix averaging estimate needed here has a short proof. For independent copies of a positive d-by-d matrix A with 0<=A<=B I, put X=A-EA. Then -B I<=X<=B I and EX=0. Functional calculus of the scalar chord inequality gives
\[
\mathbb E e^{tX}\preceq\cosh(tB)I\preceq e^{t^2B^2/2}I.
\]
Golden--Thompson, conditioning successively on the last independent summand, yields
\[
\mathbb E\operatorname{Tr}e^{t\sum_{i=1}^sX_i}
\le d e^{st^2B^2/2}.
\]
Apply exponential Markov to the largest eigenvalue, optimize t, and repeat for -X. This proves
\[
\Pr\!\left\{\left\|s^{-1}\sum_{i=1}^sA_i-\mathbb EA\right\|>\eta\right\}
\le2d\exp[-s\eta^2/(2B^2)].
\tag{16}
\]
Standard context for this bounded matrix Hoeffding argument is Tropp, [User-friendly tail bounds for sums of random matrices](https://arxiv.org/abs/1004.4389). No numerical concentration experiment replaces (16).

Take eta_n=n^(-gamma) and
\[
s_n=\left\lceil2B_n^2\eta_n^{-2}\log(4\max\{d_n,1\})\right\rceil.
\tag{17}
\]
For nonzero input, (16) gives positive probability of a list of assignments whose averaged energy matrix differs from EA by at most eta_n. Fix one such list. Equations (12), (15) give s_n=O(n^(6+2gamma))=O(n^7). The product probability space contains one flavor variable for every charge/localization branch and is finite at each rank. Choosing a full assignment, rather than an input-dependent favorable flavor, preserves linearity.

Define the finite-average physical channel
\[
\widetilde\Psi_n=s_n^{-1}\sum_{i=1}^{s_n}\Xi_{\boldsymbol u_i}.
\tag{18}
\]
It is exactly CPTP, independent of input and temperature, and satisfies
\[
\boxed{\widetilde\Psi_n(I)\preceq\Gamma_n I,\qquad
\widetilde\Psi_n^*(H_{M_n,m}^s)
\preceq H_E+\widetilde\varepsilon_n n^2I,\quad
\widetilde\varepsilon_n\le Cn^{-\gamma}.}
\tag{19}
\]
It has at most
\[
D_n=s_n\Gamma_n,\qquad
\boxed{\log D_n=O(n^{1+a}\log n)=o(n^2)}
\tag{20}
\]
Kraus operators. This is the new record-size conclusion; the previous identity-image bound alone did not imply it.

## Coherent realization and limitation

Enumerate the finite Kraus operators of (18), including their s_n^(-1/2) weights, as K_b. Then
\[
\mathcal V_n v=\sum_{b=1}^{D_n}K_bv\otimes|b\rangle
\]
is an exact isometry into H_(M_n)^s tensor C^(D_n), with zero padding if fewer operators occur. It obeys
\[
\boxed{\mathcal V_n^*(H_{M_n,m}^s\otimes I)\mathcal V_n
\preceq H_E+\widetilde\varepsilon_n n^2I.}
\tag{21}
\]
The record is a mathematical environment, not an extra physical field in the BFSS problem. It cannot be discarded while claiming that every input coherence survives. Its zero-energy degeneracy must not be inserted into the original canonical trace without an explicit D_n factor.

All Kraus images have finite original energy form, so the coherent isometry is in the tensor-product form domain. The [companion note](coherent-screen-spectrum-code.md) retains the record factor in an ordered spectral comparison and proves a recoverable quantum subcode with the same leading logarithmic dimension as any source window of positive extensive rate. Neither conclusion is a multiplicity-preserving isometry directly into the original physical space.

The work is analytic. No flavor samples, numerical examples, parameter scan, independent subagent review or formal verification were performed. Selecting the list may require the original exponentially large source spectral space, and no efficient algorithm is claimed. The large-rank energy limit, mass removal and the target low-temperature coefficient remain unproved.
