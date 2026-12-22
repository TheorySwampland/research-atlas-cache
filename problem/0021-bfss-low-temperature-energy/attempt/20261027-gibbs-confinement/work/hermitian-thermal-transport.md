# Hermitian thermal transport and a cross-rank moment certificate

## Result and distinction

The companion [Hermitian inverse-moment hierarchy](hermitian-inverse-moment-hierarchy.md) replaces the earlier nonlinear root hierarchy by ordinary positive matrices and by actual singlet subspace compressions. This note gives an honest canonical consequence: in a low-temperature, fixed-small-positive-mass regime where the explicitly inherited heat inputs imply an extensive low-energy tail, logarithmic hierarchy order gives arbitrarily high inverse-power accuracy for the original pressure, the actual Gibbs state, and normalized energy.

A separate theorem identifies a sufficient cross-rank certificate in the joint moment Gram and energy forms. It handles their kernel and the noncommuting target Gauss projection. Its required maps and form inequalities are NOT yet proved for BFSS. The conditional theorem is a precise continuation target, not a claimed pressure limit.

All statements preserve the prescribed coupling, full ordinary singlet trace, energy zero, and rank-first order of limits. The positive penalty used in the intermediate ambient construction vanishes exactly on physical states; its full ambient Gibbs trace is never substituted for the original trace.

## Spectral comparison with the uncut model

Fix q>=2 and 0<m<=1. Let kappa=kappa_q be the previous local-singlet gap, and choose the three fixed density thresholds
\[
e_0=\kappa/4,\qquad e_*=\kappa/2,\qquad e_1=3\kappa/4.
\tag{1}
\]
The sixth-batch [high-number spectral tail](high-number-spectral-tail.md) supplies a sufficiently large fixed Fock coefficient K=K(m,e_0), enlarged once to absorb its guard band, such that along M=qn the physical finite-window eigenvalue densities obey
\[
0\le e_j^L-e_j^{\rm full}\le\varepsilon_M,
\quad e_j^{\rm full}\le e_0,
\qquad \varepsilon_M\le C e^{-cM^{3/2}}.
\tag{2}
\]
This is the earlier whole-subspace/Ritz theorem, with multiplicity retained. For large M the relevant e_j^L are below e_*.

Use precisely this K in the companion construction. For p>=2 let E_p=1_[0,e_1](h_p), let V_p denote its actual singlet polar isometry, and define the ordinary physical Hamiltonian
\[
\mathfrak H_{M,p}=M^2\mathfrak h_p
=M^2 V_p^*hV_p.
\tag{3}
\]
It is the full original H_(M,m) form compressed to the finite physical range of V_p, represented in an isometric coordinate space. Its embedded Gibbs state is V_p exp(-beta mathfrak H_(M,p)) V_p*/Z_(M,p). No nonlinear eigenvalue parameter remains in this definition.

The companion's ordered physical inequality, together with its rational eigenvalue estimate, gives
\[
\boxed{0\le\mu_j^{(p)}-e_j^{\rm full}\le\eta_{M,p},
\quad e_j^{\rm full}\le e_0,\qquad
\eta_{M,p}=\varepsilon_M+\frac{\kappa}{2}\,2^{-2p+2}.}
\tag{4}
\]
Here mu_j^(p) are densities of (3). The upper density bound is e_*+kappa/8<e_1, so every matched model level is in E_p. There is no assumption that the physical reconstruction's range is invariant under the full Hamiltonian. Compression min-max supplies the lower inequality in (4).

For any r>0, the combined logarithmic order
\[
p(M)=2+\left\lceil\frac{(r+2)\log M}{2|\log(3/4)|}\right\rceil
\tag{5}
\]
gives eta_(M,p)<=C M^(-r)+epsilon_M and also the near-identity physical Gram bound of the companion. None of (1)-(5) uses the extensive heat-covering or dilute-block bound. These spectral statements do not establish that this particular low-energy window carries most of the canonical trace.

## Canonical transfer with its necessary tail hypothesis

Let J=[b_0,B_0] be a compact positive inverse-temperature interval, and I a compact subinterval of its interior. Assume that at the fixed mass under consideration, for all sufficiently large M,
\[
\tau_M(\beta):=\operatorname{Tr}\rho_{M,\beta,m}
\mathbf1_{(e_0M^2,\infty)}(H_{M,m})\le e^{-aM^2},
\qquad \beta\in J,
\tag{6}
\]
for some a>0. Keep K, p(M), and the model subspace fixed across J. This temperature independence is needed for the energy comparison.

Ordered eigenvalue pairing in (4) proves
\[
Z_{M,p}(\beta)
\ge e^{-\beta M^2\eta_{M,p}}(1-\tau_M(\beta))Z_M(\beta).
\]
Since the model is an actual physical compression, Z_(M,p)<=Z_M. Hence
\[
\boxed{0\le\log Z_M-\log Z_{M,p}\le\Delta_M,
\quad \Delta_M=B_0M^2\eta_{M,p}+2e^{-aM^2}.}
\tag{7}
\]
The factor counting low states cancels in this relative comparison. The full hierarchy trace before its low spectral restriction need not be physical, and is not used in (7).

The embedded model Gibbs state rho_(M,p) satisfies exactly
\[
D(\rho_{M,p}\|\rho_M)=\log Z_M-\log Z_{M,p}.
\tag{8}
\]
Both energy and entropy are finite because the model has finite physical support in the original form domain. Quantum Pinsker gives
\[
\boxed{\|\rho_{M,p}-\rho_M\|_1\le\sqrt{2\Delta_M}.}
\tag{9}
\]
This is a comparison of actual physical states, not a formal density matrix assigned to polynomial roots.

Energy is not inferred from trace norm. The elementary oscillator upper bound and Gaussian trial lower bound in [finite Fock rank reduction](finite-fock-rank-reduction.md) imply, at each fixed positive mass,
\[
\sup_{\beta\in J}\langle H_{M,m}^2\rangle/M^4\le C_2<\infty.
\tag{10}
\]
For clarity, those bounds give log[Z(beta/2)/Z(beta)]<=A M^2; the spectral tail is at most min{1,exp[(A-beta u/2)M^2]} at density u. Integrating twice proves (10), without ordering powers of a form inequality.

Let f=M^(-2)log Z_M and g=M^(-2)log Z_(M,p). They are convex, and 0<=f''<=C_2M^2 on J. From (7), forward and backward convex secants give, whenever beta+/-h lie in J,
\[
|f'(\beta)-g'(\beta)|\le\frac{\Delta_M}{M^2h}
+\frac{C_2M^2h}{2}.
\]
The choice h=sqrt(2Delta_M/C_2)/M^2 is admissible for sufficiently large M in the regime below. Therefore
\[
\boxed{M^{-2}|\langle H_{M,m}\rangle_{\rho_M}
-\langle\mathfrak H_{M,p}\rangle_{\rho_{M,p}}|
\le\sqrt{2C_2\Delta_M}.}
\tag{11}
\]
The model expectation in (11) is taken in its intrinsic Gibbs state, equivalently in its physical embedding. No limiting differentiability is assumed.

For any desired s>0, use r=2s+2 in (5). Equations (4) and (7)-(11) then show
\[
\boxed{\begin{aligned}
0\le M^{-2}(\log Z_M-\log Z_{M,p})&\le C M^{-2s-2},\\
\|\rho_{M,p}-\rho_M\|_1&\le C M^{-s},\\
M^{-2}|\langle H\rangle-\langle\mathfrak H_{M,p}\rangle|&\le C M^{-s},
\end{aligned}}
\tag{12}
\]
uniformly on I. Exponentially small remainders from (2) and (6) are absorbed at large M. The order p is logarithmic; dimensions and moment evaluation costs are not thereby polynomial. These approximation errors are summable along geometric rank sequences.

## Where the low-energy tail is available

The spectral hierarchy and the implication (6) -> (12) are separate from the assertion that (6) holds for BFSS at low temperature. To obtain that assertion, adopt exactly the earlier source-record inequalities, not numerical evidence or a gravity prediction:
\[
\log Z_{M,m}(\gamma)\le C_1M^2+9(M-1)\log(1/m),
\qquad\gamma\ge1,\quad0<m\le1,
\tag{13}
\]
\[
\liminf_{m\downarrow0}\liminf_{M\to\infty}
M^{-2}\log Z_{M,m}(\beta)
\ge\frac{16}{531441}\beta^{-6}>0,
\qquad\beta\ge2/9.
\tag{14}
\]
The provenance and research-record status are those of [low-temperature extreme weight](low-temperature-extreme-weight.md), [source record](source.md), and [tensor amplification gap](tensor-amplification-gap.md). This batch does not reprove or independently certify their covering and dilute-block dependencies.

Choose
\[
\beta_*=\max\{2,\,2(C_1+2)/e_0\},\qquad
J\Subset(\beta_*,\infty).
\tag{15}
\]
At the cold endpoint B_0, (14) supplies m_0(J)>0 such that each fixed 0<m<m_0(J) has log Z_(M,m)(B_0)>=0 for all sufficiently large M. Nonnegativity of the physical Hamiltonian then gives log Z(beta)>=0 throughout J. For this fixed m, the last term in (13) divided by M^2 is eventually at most one. Hence
\[
\tau_M(\beta)
\le e^{-\beta e_0M^2/2}\frac{Z_M(\beta/2)}{Z_M(\beta)}
\le e^{[C_1+1-\beta e_0/2]M^2}\le e^{-M^2}.
\tag{16}
\]
This proves (6) with a=1 on J under (13)-(14). All quantities are taken with the original ordinary singlet trace. The choice of rank threshold may depend on the fixed mass, and K may diverge when mass is removed. Thus (12) applies to every fixed sufficiently small mass in this ordered regime, not to arbitrary diagonal mass paths or to an unregulated massless Gibbs trace. The high-order spectral theorem itself remains independent of (13)-(14).

## An explicit cross-rank certificate

The following theorem is a sufficient algebraic certificate; its BFSS hypotheses remain a new target. It is designed to compare the inner product and energy together, rather than infer energy transport from a success probability.

Fix the target M=qn and its moment forms (7)-(8) in the companion note, denoted here by mathbb G_p and mathbb H_p, with coefficient map mathcal T_p. Let F be any finite reference Hilbert space with a positive density-normalized reference Hamiltonian R satisfying
\[
0\le R\le e_s I,\qquad e_s<\kappa.
\]
Suppose a linear map L:F -> Q^(p+1) obeys
\[
(1-\epsilon_G)I\le G_L:=L^*\mathbb G_pL\le(1+\epsilon_G)I,
\quad0\le\epsilon_G<1,
\tag{17}
\]
\[
L^*\mathbb H_p L\le R+\epsilon_H I,\qquad\epsilon_H\ge0.
\tag{18}
\]
Put
\[
\epsilon=\frac{e_s\epsilon_G+\epsilon_H}{1-\epsilon_G},
\qquad e_s+\epsilon<\kappa.
\tag{19}
\]
Then there exists an isometry W:F -> target physical finite-window space such that
\[
\boxed{W^*hW\le R+\epsilon I.}
\tag{20}
\]
It preserves every reference state's entropy exactly. The isometry need not preserve the original local-singlet marginal support; it is allowed to introduce the local charges required by the preceding obstructions.

To prove this, first normalize the moment realization:
\[
U=\mathcal T_p L G_L^{-1/2},\qquad U^*U=I,
\qquad T=U^*h_\sharp U\ge0.
\]
Equation (18) and expansion of G_L^(-1/2) around I imply
\[
T\le R+\epsilon I.
\tag{21}
\]
Indeed ||G_L^(-1/2)-I||<=(1-epsilon_G)^(-1/2)-1, so the difference in the R term is at most e_s epsilon_G/(1-epsilon_G); the epsilon_H term is at most epsilon_H/(1-epsilon_G). There is no commutation assumption.

The true physical Gram G_s=U*Pi U is bounded below by 1-(e_s+epsilon)/kappa. It is therefore invertible. With A_s=U*Pi h Pi U one has
\[
A_s\le T-\kappa(I-G_s).
\tag{22}
\]
Let t_j be the ordered eigenvalues of T and r_j those of R. On the first j eigenspaces of T, A_s-t_jG_s is nonpositive, since t_j<kappa. Generalized min-max gives
\[
\lambda_j(G_s^{-1/2}A_sG_s^{-1/2})\le t_j\le r_j+\epsilon.
\tag{23}
\]
Pair the two ordered orthonormal eigenbases and compose that unitary pairing with the polar isometry Pi U G_s^(-1/2). This produces W and proves (20) as an operator inequality on F. The spectral relabelling is part of this existence proof; it is not claimed to be a cheap algorithm. In particular no fixed O(e_s^2/kappa) projection penalty is paid in (20).

A more direct but stronger certificate replaces (18) by L*mathbb H_p L <= G_L^(1/2)(R+epsilon I)G_L^(1/2), together with G_L>0 and e_s+epsilon<kappa. The same proof applies without the normalization-error step. Neither form of the certificate follows solely from a bound on ||B||, positivity of the moments, or the spectral approximation theorem.

## Entropy amplification if the certificate can be constructed

Here is the precise connection to the desired multiplier comparison. Fix positive m and beta. Let E_n=1_[0,e_s n^2](H_(n,m)) on the physical source space, assumed nonzero, and let Z_n^lo be its partial trace. This spectral space is finite at positive mass. On F=E_n^(tensor q^2), define
\[
R=\frac1{q^2n^2}\sum_{\nu=1}^{q^2}H_{n,m}^{(\nu)}.
\tag{24}
\]
Then 0<=R<=e_s. The product of the normalized partial Gibbs states has exactly q^2 times the source entropy and total reference free entropy q^2 log Z_n^lo at the target inverse temperature beta.

If (17)-(19) can be proved for this reference and the target moments, the physical variational principle and (20) give
\[
\log Z_{qn,m}(\beta)\ge q^2\log Z_n^{\rm lo}(\beta)
-\beta(qn)^2\epsilon_n.
\]
Writing p_n=n^(-2)log Z_n and tau_n=Tr rho_n 1_(e_s n^2,infinity)(H_n), this is
\[
\boxed{p_{qn}\ge p_n-\beta\epsilon_n
+\frac{\log(1-\tau_n)}{n^2}.}
\tag{25}
\]
It has the correct squared-rank entropy, keeps the target Gauss constraint, and allows arbitrary necessary local-charge correlations. The reference uses actual source spectral states, not formal moment budgets. The source spectral cutoff can alternatively be approximated with the already controlled Fock construction, but that is not needed for this conditional implication.

For q=2 and q=3 simultaneously, choose e_s below both gaps. If the unknown certificate errors epsilon_n have summable geometric tails and tau_n<=exp(-a n^2), (25), together with the separately established one-sided relative-rank continuity, would prove full-sequence pressure convergence by the source [two-multiplier criterion](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/singlet-rank-continuity.md). The source tail is available in the ordered regime under (13)-(14), with e_s in place of e_0.

No such L or vanishing epsilon_n has been constructed here. In particular, (17) is an injectivity statement on the reference thermal space and explicitly contains the remaining Gram-kernel problem. An absolute approximation to the moment entries is insufficient when the moment Gram has small eigenvalues. The required joint relative form estimate is precisely the part not supplied by generic Krylov approximation. This conditional pressure conclusion would still not by itself establish energy convergence at every temperature or the required mass-removal regularity.

## Evidence boundary

The proof of the ordinary Hermitian hierarchy and physical reconstruction is in the companion. The full-space spectral step inherits the sixth-batch Fock theorem. Equations (7)-(12) are a direct finite-rank trace, relative-entropy, and convex-secant argument. Only the assertion that the small density window dominates the actual low-temperature trace uses the additional heat-covering and dilute-block hypotheses (13)-(14). All dependencies retain their existing status.

This batch performed no numerical example, parameter scan, old-script rerun, independent subagent review, or formal verification. The new analytical deductions are subject to independent review. Standard Krylov and Feshbach provenance is given in the companion; no general model-reduction method is claimed as novel.

What has been obtained is a positive, ordinary physical approximation with arbitrary rank-power accuracy, and an explicit finite inverse-moment certificate whose proof would supply the missing cross-rank comparison. The certificate itself, the all-rank energy limits, regulator removal in energy, and the t^(14/5) exponent and exact coefficient are still unproved.
