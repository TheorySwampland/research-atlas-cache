# Downward soft-Gauss thermal and spectral comparison

## Result

There is an explicit comparison in the direction opposite to the previous screening construction. Delete r colors from an actual rank-N physical Gibbs or uniform spectral state, retain the complete rank-n corner with n=N-r, and use its actual total Gauss charge budget. The output is a state of the smaller-rank **ambient Casimir-penalized** model, not a smaller-rank singlet.

At fixed positive mass, for 1<=r<=N/2, n=N-r, and a fixed a>=0, c>=0, the thermal conclusion is

\[
\boxed{\log Z_{N,m}^s(\beta)
\le\log\widehat Z_{n,m}^{a,c}(\beta)
+C_{m,I,a,c_+}\,[Nr+c\,rN^2n^{-a}],}
\tag{1}
\]

uniformly on compact positive beta intervals and 0<=c<=c_+, where

\[
\widehat H_{n,m}^{a,c}=H_{n,m}^{\rm amb}+cn^{-a}\mathcal C_n.
\tag{2}
\]

The added charge is the **total** corner Gauss charge, not its fermion part. In normalized form,

\[
\boxed{p_{N,m}^s(\beta)
\le(n/N)^2\widehat p_{n,m}^{a,c}(\beta)
+C[\,r/N+c\,rn^{-a}\,].}
\tag{3}
\]

In particular, for 0<a<1/5 and r=O(N^b) with 0<=b<a, this is an actual downward rank comparison with a vanishing density error. This is the same soft model already compared upward to the physical model in earlier batches.

A second result compares actual cumulative counts in the same direction. Its proof uses a finite external occupation subspace to bound the reduced density's largest eigenvalue. Importantly, this external restriction need not commute with the Hamiltonian: after partial trace its good branch is a positive subdensity of the unconditioned marginal, which is enough to control energy.

Neither conclusion proves a physical-to-physical downward comparison with vanishing error at the buffer size required by the earlier upward screen. That remaining scale mismatch is quantified at the end.

## Input and exact interaction bookkeeping

Use the corner partial trace and unitary dilation in [corner-gauss-budget.md](corner-gauss-budget.md), with x=n/N and

\[
\alpha=\frac{n^2-1}{N^2-1},\qquad
\tau_n=\mathcal D_{N,n}\operatorname{Tr}_B\rho_N
\mathcal D_{N,n}^*.
\tag{4}
\]

For physical even states with the indicated finite moments, the existing exact corner identity is

\[
\boxed{\langle H_{n,m}^{\rm amb}\rangle_{\tau_n}
=\alpha\,[\langle H_{N,m}\rangle_{\rho_N}
+\langle K_{N,n}\rangle_{\rho_N}],}
\tag{5}
\]

\[
K_{N,n}=(1-x)(W_{\rm br}-V_N)-(1-\sqrt x)F_N,
\]
\[
W_{\rm br}=
\frac{N^2}{N^2-4}\sum_{I<J}
\left[\operatorname{Tr}X_I^2\operatorname{Tr}X_J^2
-(\operatorname{Tr}X_IX_J)^2\right]
-\frac{2V_N}{N^2-4}.
\tag{6}
\]

W_br is a bracket-quartic expression and is not the scalar mass observable W_N. Equations (5)-(6) are inherited algebra, not a new result claimed here. They are stated as E_A=alpha(E+<K>) in the source [complete defect rank comparison](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/complete-defect-rank-comparison.md), in its retained upper comparison, with K defined in equation (1). Its rank-pair notation is also explicit in [complete-defect canonical rank interface](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/msg/full-defect-canonical18.md), equation (1). Only the exact statewise corner algebra is used, not that source's label-dependent measurement, modular estimate or summability assertion. The algebra applies for every N>n>=2; no fixed-deletion asymptotic is used to extend it.

In separate terms the color twirls give

\[
\langle T_n+m^2W_n\rangle=\alpha\langle T_N+m^2W_N\rangle,
\quad \langle F_n\rangle=\alpha\sqrt x\langle F_N\rangle,
\]
\[
\langle V_n\rangle=\alpha[\,x\langle V_N\rangle+(1-x)\langle W_{\rm br}\rangle\,].
\tag{7}
\]

These formulas preserve the original signed Yukawa term and the original rank-n coupling. The bound on its centered corner variance in the source [uniform Yukawa corner variance](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/uniform-yukawa-corner-variance.md) is not needed here.

Suppose the source states obey

\[
\langle H_{N,m}\rangle\le E_0N^2,\quad
\langle R^4\rangle\le R_4N^2,\quad
\langle\mathcal N_N\rangle\le A_0N^2,\quad
\mathcal K_N(\rho_N)\le K_0N^4,
\tag{8}
\]

where mathcal N_N=T_N+W_N-9(N^2-1)/2 is the frequency-one boson number. These are verified, with uniform constants, for both actual source families below. The pointwise bound ||F_N(X)||<=sqrt(32N(N^2-1))R gives <|F_N|>=O(N^2), and V_N>=0 gives <V_N><=<H_N>+<|F_N|>=O(N^2). Moreover

\[
|\langle W_{\rm br}\rangle|
\le\frac{N^2}{2(N^2-4)}\langle R^4\rangle
+\frac{2\langle V_N\rangle}{N^2-4}=O(N^2).
\]

Since 1-sqrt(x)<=1-x=r/N, (5) implies

\[
\langle H_{n,m}^{\rm amb}\rangle_{\tau_n}
\le\langle H_{N,m}\rangle_{\rho_N}+C Nr.
\tag{9}
\]

The new total-charge theorem gives, for the same actual marginal,

\[
\langle\mathcal C_n\rangle_{\tau_n}\le C rN^2.
\]

Thus the joint energy estimate is

\[
\boxed{\langle\widehat H_{n,m}^{a,c}\rangle_{\tau_n}
\le\langle H_{N,m}\rangle_{\rho_N}
+N^2\varepsilon_{N,r},\qquad
\varepsilon_{N,r}=C[\,r/N+c\,rn^{-a}\,].}
\tag{10}
\]

The constant can be chosen uniformly over 0<=c<=c_+. This is an estimate on an actually constructed reduced state, not a source-moment ansatz.

## Deleted-factor entropy

Put l=N^2-n^2, the real dimension of B. The source's color invariance and adjoint irreducibility give

\[
\langle\mathcal N_B\rangle
=\frac{l}{N^2-1}\langle\mathcal N_N\rangle
\le\frac43A_0l.
\tag{11}
\]

There are 9l external real oscillators and 8l external complex fermion modes. Maximizing the oscillator entropy at its given mean occupation, or comparing to an oscillator Gibbs state, gives

\[
S(\rho_B)\le l\left[9g\left(\frac{4A_0}{27}\right)+8\log2\right],
\qquad g(u)=(1+u)\log(1+u)-u\log u.
\tag{12}
\]

Evenness supplies the compatible ordinary tensor realization of the CAR factors. Subadditivity then gives

\[
\boxed{S(\tau_n)\ge S(\rho_N)-C l\ge S(\rho_N)-2C Nr.}
\tag{13}
\]

All these entropies are finite by the oscillator moment bound. This standard entropy interface already appears in equation (14) of the pinned complete-defect source and is not newly claimed. Background for quantum entropy inequalities is Araki and Lieb, [Entropy inequalities](https://doi.org/10.1007/BF01646092), Commun. Math. Phys. 18 (1970), 160-170.

## Actual Gibbs application

Take rho_N=e^{-beta H_(N,m)^s}/Z_N^s. Fixed positive m and a compact positive beta interval give (8): the elementary heat ratio bounds H^2, the radius estimate bounds R^4, coercivity bounds mathcal N_N, and the companion's weighted integration-by-parts estimate bounds mathcal K_N. No extensive heat covering or dilute-block lower bound enters.

Apply the ambient Gibbs variational principle at rank n to the state tau_n, using (10) and (13). Since S(rho_N)-beta<H_N>=log Z_N^s, this gives (1)-(3). The penalized Gibbs operator has finite heat trace because the positive penalty strongly commutes with H^amb and only decreases its heat trace; its singlet sector provides the unchanged Gaussian lower trial.

The target state used in this proof is not claimed to be its Gibbs state. The pressure comparison does not establish trace-norm closeness, an energy limit, or equality of pressure derivatives. After absorbing the bounded pressure normalization correction, (3) also reads

\[
p_N^s-\widehat p_n^{a,c}
\le C[\,r/N+c\,rn^{-a}\,].
\tag{14}
\]

For fixed 0<a<1 and r=O(N^b), 0<=b<a, its error is O(N^{b-a}). The case a=0 does not give a vanishing penalty allowance even for r=1. No smaller penalty-free physical rank is silently substituted in (14).

## A finite-external-space subdensity lemma

Let rho be a density on A tensor B with ||rho||_infinity<=1/d, and let P_B be a finite-rank projection of rank D_B with Tr rho(I-P_B)<=delta<1. Write

\[
\tau=\operatorname{Tr}_B\rho,\qquad
\tau_{\rm good}=\operatorname{Tr}_B(P_B\rho P_B).
\]

The off-diagonal B blocks have zero partial trace. Therefore

\[
\boxed{0\le\tau_{\rm good}\le\tau,\quad
\operatorname{Tr}\tau_{\rm good}\ge1-\delta,\quad
\|\tau_{\rm good}\|_\infty\le D_B/d.}
\tag{15}
\]

The last inequality follows by partially tracing P_B rho P_B <= I_A tensor P_B/d. For any positive target Hamiltonian K_A, possibly unbounded, positivity also gives

\[
\operatorname{Tr}(K_A\tau_{\rm good})
\le\operatorname{Tr}(K_A\tau).
\tag{16}
\]

One proves (16) first for bounded positive spectral truncations and then uses monotone convergence. There is no commutation assumption between P_B and the original coupled Hamiltonian. This is why no uncontrolled projection-energy commutator is incurred in the next construction. The good branch is kept subnormalized until the final trace estimate.

## Downward actual spectral counting

Fix m>0 and E_*<infinity. Let

\[
\mathcal N_N^s(e)=\operatorname{Tr}_s\mathbf1_{[0,eN^2]}(H_{N,m}),
\quad
\widehat{\mathcal N}_n^{a,c}(u)
=\operatorname{Tr}_{\rm amb}\mathbf1_{[0,un^2]}(\widehat H_{n,m}^{a,c}).
\tag{17}
\]

For d_e=mathcal N_N^s(e)>0, take the uniform source density rho_e=d_e^{-1}1_[0,eN^2](H_N), with 0<=e<=E_*. It is physical, even and invariant. The companion proves (8) uniformly for this family; coercivity also directly supplies its oscillator bound. Thus (10) gives

\[
\operatorname{Tr}(\widehat H_n\tau_n)\le N^2(e+\varepsilon_{N,r}).
\tag{18}
\]

For arbitrary delta in (0,1/2), choose

\[
L_B=\left\lceil\frac{4(A_0+1)l}{3\delta}\right\rceil,
\quad P_B=\mathbf1_{[0,L_B]}(\mathcal N_B)\otimes I_{\mathcal F_B},
\]
\[
D_B=2^{8l}\binom{9l+L_B}{L_B}.
\tag{19}
\]

Equation (11) and Markov's inequality ensure the probability requirement in (15). The fixed corner dilation can be applied after forming the subdensity and does not affect its norm or order. Equations (15)-(18) consequently provide a target subdensity of mass at least 1-delta, norm at most D_B/d_e, and total energy at most N^2(e+epsilon_(N,r)).

For any eta>0 set

\[
U=\frac{N^2(e+\varepsilon_{N,r}+\eta)}{1-\delta}.
\]

The target positive-energy Markov bound retains mass at least
(1-delta)eta/(e+epsilon_(N,r)+eta) below U. Bounding that mass above by the subdensity norm times the actual target spectral count proves

\[
\boxed{
\widehat{\mathcal N}_n^{a,c}\left(
\left(\frac Nn\right)^2
\frac{e+\varepsilon_{N,r}+\eta}{1-\delta}\right)
\ge
\frac{(1-\delta)\eta}{D_B(e+\varepsilon_{N,r}+\eta)}
\mathcal N_N^s(e).
}
\tag{20}
\]

When the source count is zero, (20) holds trivially. All projections are actual spectral or oscillator projections; neither side is a formal density of states. No entropy concavity, microcanonical equivalence, or spectral spacing has been assumed.

From (19) and the elementary binomial entropy bound,

\[
\log D_B\le C_{A_0}l[1+\log(1/\delta)].
\tag{21}
\]

In particular fix 0<a<1/5 and 0<=b<a, take r=O(N^b), and set delta=eta=N^{-(a-b)}. For sufficiently large N, uniformly for 0<=e<=E_*, (20) gives a target density threshold e+O(N^{-(a-b)}) and a count loss whose logarithm is

\[
O(N^{1+b}\log N)=o(N^2).
\tag{22}
\]

This is a genuine downward spectral comparison into the same Casimir-penalized ambient family used by the earlier upward screen. It loses a subexponential count factor and is not a multiplicity-preserving isometry of individual eigenvectors.

## Why the rank loop is not closed

The earlier upward map for a fixed 0<=a<1/5 uses a buffer

\[
q_n\asymp n^{(1+a)/2}.
\]

The new downward penalty allowance is proportional to r n^{-a}. Substituting r=q_n into that allowance gives n^{(1-a)/2}, which does not vanish. Thus these two proven estimates cannot be composed to claim a same-rank physical pressure or energy comparison. The exponent calculation is a limitation of the available upper budgets, not a theorem that every better construction must fail.

The new contribution is a verified total-charge budget of actual reduced physical states, and the resulting evaluated downward thermal and count comparisons. The corner interaction identity and entropy bound were already available and have been credited explicitly. The source screen theorem is not needed to prove (1), (17), or (20); it appears only when comparing their scope with the earlier upward route.

All results fix a strictly positive mass before increasing rank. No diagonal mass statement, ungauged/physical thermodynamic equivalence at zero penalty, full-sequence pressure convergence, full-sequence energy convergence, or target 14/5 coefficient follows. No examples, numerical calibration, independent subagent audit, or formal verification were performed. The unresolved step is now concrete: improve the coupled charge/interaction budget enough for compatible downward and upward scales, or find a different global rank construction.
