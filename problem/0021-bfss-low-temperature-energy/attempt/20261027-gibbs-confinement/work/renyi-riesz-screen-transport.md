# Renyi, convex spectral and thermal transport by the screen channel

## Result

The companion [uniform spectral screen channel](uniform-spectral-screen-channel.md) constructs one physical cross-rank channel on an entire finite source energy window. Its two operator bounds imply more than a separate recovery for uniform spectral states: every Renyi entropy loses at most a subextensive amount, every nonnegative decreasing convex spectral test has a trace comparison, and the original Casimir penalty appears with a favorable sign in a strengthened actual Gibbs inequality.

These statements permit arbitrary input densities and, for the entropy and energy bounds, arbitrary finite reference systems. They do not assert reversible quantum information transport, fidelity control, or preservation of entanglement. In particular the source twirl can remove coherences. The target rank is n+o(n), not a squared-entropy multiplier construction.

The only BFSS-specific input in this note is the actual channel proved in the companion. Its screening geometry and energy bounds retain their explicitly pinned source dependence. All spectral/entropy deductions below are given directly, without a conjecture about planar factorization or equivalence of ensembles.

## Channel budget

Use the companion's notation, with finite source space E_n, target rank M_n=n+q_n, and channel Psi_n. Put

\[
R_n=H_{n,m}^{\rm amb}|_{\mathscr E_n},
\qquad \widehat R_n=\widehat H_n|_{\mathscr E_n}
=R_n+cn^{-a}\mathcal C_n|_{\mathscr E_n}.
\]

It is essential that the source is a low-energy space of the penalized operator, while the stronger energy reference below is unpenalized. There are budgets

\[
\Psi_n(I_{\mathscr E_n})\preceq\Gamma_n I,
\qquad
\Psi_n^*(H_{M_n,m}^s)\preceq R_n+\varepsilon_n n^2 I,
\tag{1}
\]

\[
\log\Gamma_n=O(n^{1+a}\log n),\qquad
\varepsilon_n\le Cn^{-\gamma},\qquad
\gamma=(1-5a)/14>0.
\tag{2}
\]

Take the explicit Gamma_n from the companion, which is at least one, and set B_n=ceil(Gamma_n). Replacing Gamma_n by B_n changes its logarithmic budget by at most log 2.

## A spectral majorization budget

Here is an elementary general consequence of a completely positive trace-preserving map Psi with Psi(I)<=B I, where B is a positive integer and the source has finite dimension d. Let lambda_1>=...>=lambda_d>=0 be the eigenvalues of a source density rho. Group them into blocks of length B, padding the last block with zeros:

\[
r_j=\sum_{i=(j-1)B+1}^{jB}\lambda_i.
\tag{3}
\]

For any rank-k target projection P, its adjoint image satisfies

\[
0\le\Psi^*(P)\le I,
\qquad
\operatorname{Tr}\Psi^*(P)
=\operatorname{Tr}P\Psi(I)\le Bk.
\]

Diagonalize rho. Maximizing sum_i lambda_i a_i under 0<=a_i<=1 and sum_i a_i<=Bk puts the weight on the largest Bk eigenvalues. Therefore

\[
\operatorname{Tr}P\Psi(\rho)
\le\sum_{i=1}^{\min(Bk,d)}\lambda_i
=\sum_{j=1}^{k}r_j.
\tag{4}
\]

Taking the supremum over P proves that the output eigenvalue list is majorized by the grouped probability vector r. The lists may be padded with zeros; the output may have infinite rank. Total mass remains exactly one. This argument needs no orthogonality of the screen's output charge images.

For alpha>1, convexity gives sum_j r_j^alpha<=B^(alpha-1) sum_i lambda_i^alpha. For 0<alpha<1 the inequality reverses by concavity. Majorization has the corresponding direction for the output power sum. Consequently, with natural logarithms,

\[
\boxed{
S_\alpha(\Psi_n(\rho))\ge S_\alpha(\rho)-\log B_n,
\qquad 0\le\alpha\le\infty.
}
\tag{5}
\]

For alpha=1 one can see the same bound without a limit in alpha: grouping a probability distribution loses at most the conditional entropy log B, and majorization can only increase von Neumann entropy. At alpha=0, (4) forces output rank at least ceil(rank(rho)/B). At alpha=infinity, (5) is the maximum-eigenvalue bound. The definitions at the endpoints are log rank and minus log operator norm. If an output Renyi entropy of order below one is infinite, (5) is understood in the extended sense.

The same proof applies to Psi_n tensor the identity on any finite ancillary system A, since its identity image is still bounded by Gamma_n times the joint identity. Thus (5) holds for joint input/output Renyi entropies with the same loss, independent of dim A. In particular the unchanged A marginal gives the von Neumann conditional-entropy bound

\[
S(M_n|A)_{(\Psi_n\otimes\mathrm{id})(\rho)}
\ge S(n|A)_\rho-\log B_n.
\tag{6}
\]

Equation (6) is an entropy inequality, not a recoverability or entanglement-preservation statement. It supplies no lower bound on fidelity with a chosen input encoding.

## Convex spectral tests without operator monotonicity shortcuts

Let g:[0,infinity)->[0,infinity) be finite, convex and nonincreasing, with Tr_s g(H_(M_n,m)) finite. Write

\[
A_n=\Psi_n^*(H_{M_n,m}^s).
\]

It is a positive finite matrix on E_n. By (1) and ordered eigenvalue comparison,

\[
\operatorname{Tr}_{\mathscr E_n}g(R_n+\varepsilon_n n^2)
\le\operatorname{Tr}_{\mathscr E_n}g(A_n).
\]

Choose an eigenbasis v_j of A_n. The state Psi_n(|v_j><v_j|) has mean target energy equal to its eigenvalue a_j. Scalar spectral Jensen gives

\[
g(a_j)\le\operatorname{Tr}\bigl[g(H_{M_n,m}^s)
\Psi_n(|v_j\rangle\langle v_j|)\bigr].
\]

Sum over j and use Psi_n(I)<=Gamma_n I. This proves

\[
\boxed{
\operatorname{Tr}_{\mathscr E_n}g(R_n+\varepsilon_n n^2)
\le\Gamma_n\operatorname{Tr}_s g(H_{M_n,m}^s).
}
\tag{7}
\]

Since widehat R_n>=R_n, the left side can also be replaced by Tr_E g(widehat R_n+epsilon_n n^2). No operator-monotonicity of the exponential and no operator-convexity of an arbitrary scalar g is being used: the two steps are finite eigenvalue order and scalar Jensen in actual output states.

A useful case is the first Riesz mean

\[
\mathcal R_H(t)=\operatorname{Tr}(t-H)_+.
\]

For 0<=x<=E_*, choose g(t)=(n^2(x+epsilon_n)-t)_+. Outside E_n the source penalized energy is greater than E_*n^2, so its positive part at n^2x vanishes. Equation (7) gives the uncut spectral inequality

\[
\boxed{
\operatorname{Tr}_{\rm amb}(n^2x-\widehat H_n)_+
\le\Gamma_n\operatorname{Tr}_s
\bigl(n^2(x+\varepsilon_n)-H_{M_n,m}^s\bigr)_+.
}
\tag{8}
\]

Unlike a count inferred by Markov's inequality, this integrated counting comparison pays no extra inverse-window probability factor. It still compares integrated counts, not unbuffered individual eigenvalues.

For g(t)=exp(-beta t), the same argument gives, with the actual partial source trace Z_hat,n^lo,

\[
\boxed{
Z_{M_n,m}^s(\beta)
\ge\Gamma_n^{-1}e^{-\beta\varepsilon_n n^2}
\widehat Z_n^{\rm lo}(\beta).
}
\tag{9}
\]

The channel and its source cutoff are fixed independently of beta. Formula (9) is an ordinary positive thermal trace inequality, not a trace assigned to a nonlinear pencil.

## A uniform free-entropy and relative-entropy inequality

For every source density rho on E_n, (1) and the alpha=1 case of (5) give

\[
\begin{aligned}
S(\Psi_n\rho)-\beta\langle H_{M_n,m}^s\rangle_{\Psi_n\rho}
\ge{}&S(\rho)-\beta\operatorname{Tr}(R_n\rho)
-\log B_n-\beta\varepsilon_n n^2\\
={}&S(\rho)-\beta\operatorname{Tr}(\widehat R_n\rho)
+\beta cn^{-a}\operatorname{Tr}(\mathcal C_n\rho)
-\log B_n-\beta\varepsilon_n n^2.
\end{aligned}
\tag{10}
\]

Thus the penalty is favorable, rather than merely discarded. All quantities in (10) are evaluated in actual states. Finite source dimension and the target positive-mass entropy-energy inequality ensure the relevant von Neumann entropies and energy expectations are finite.

Let rho_hat,n be the full ambient penalized Gibbs state and rho_s,M the actual target physical Gibbs state at the same beta,m. The source state rho is extended by zero outside E_n. Equation (10) is equivalently the bound

\[
\boxed{
\begin{aligned}
D(\Psi_n\rho\|\rho_{M_n}^s)
\le{}&D(\rho\|\widehat\rho_n)
+\log Z_{M_n}^s-\log\widehat Z_n
+\log B_n+\beta\varepsilon_n n^2\\
&-\beta cn^{-a}\operatorname{Tr}(\mathcal C_n\rho).
\end{aligned}
}
\tag{11}
\]

It is an upper estimate, not an assertion that its right side tends to zero. A small normalized relative entropy would still not imply trace-norm convergence. Equation (11) also holds with a finite reference system and product Gibbs references sharing its unchanged marginal, by using (6).

## Actual Gibbs application and its retained penalty energy

Fix a compact positive beta interval I and the same fixed positive mass. The elementary ambient oscillator upper bound and one invariant Gaussian singlet lower bound, as recorded in [vanishing Casimir screening](vanishing-casimir-screening.md#elementary-thermal-budget), give

\[
\log\frac{\widehat Z_n(\beta/2)}{\widehat Z_n(\beta)}\le A n^2,
\qquad
\Pr_{\widehat\rho_n}\{\widehat H_n>un^2\}
\le\min\{1,e^{(A-\beta u/2)n^2}\}.
\tag{12}
\]

Choose E_* sufficiently large using the warm endpoint of I. The same cutoff and channel then work throughout I, and for some d>0,

\[
\tau_n=\operatorname{Tr}\widehat\rho_n(1-S_n)\le e^{-dn^2},
\qquad
n^{-2}\operatorname{Tr}\widehat\rho_n\widehat H_n(1-S_n)
\le C e^{-dn^2}.
\tag{13}
\]

The weighted estimate follows by integrating the tail in (12), after decreasing d if necessary. There is no low-temperature condition and no use of the extensive physical heat-covering or dilute-block theorem.

Use the normalized partial Gibbs input rho_lo=S_n rho_hat,n S_n/(1-tau_n) in (10). Its free entropy for widehat H_n is log Z_hat,n^lo. The target Gibbs variational principle yields

\[
\log Z_{M_n}^s
\ge\log\widehat Z_n^{\rm lo}
+\beta cn^{-a}\langle\mathcal C_n\rangle_{\rho_{\rm lo}}
-\log B_n-\beta\varepsilon_n n^2.
\tag{14}
\]

The penalty is nonnegative, commutes with S_n and is at most widehat H_n in joint spectral calculus. Hence its omitted full-Gibbs expectation is bounded by the energy tail in (13), and

\[
cn^{-a}\langle\mathcal C_n\rangle_{\rho_{\rm lo}}
\ge cn^{-a}\langle\mathcal C_n\rangle_{\widehat\rho_n}
-Cn^2e^{-dn^2}.
\]

Also log Z_hat,n^lo=log Z_hat,n+log(1-tau_n). Rearranging (14) therefore proves

\[
\boxed{
\log\widehat Z_n
+\beta cn^{-a}\langle\mathcal C_n\rangle_{\widehat\rho_n}
\le\log Z_{M_n}^s+\log B_n
+\beta\varepsilon_n n^2+Cn^2e^{-dn^2}.
}
\tag{15}
\]

This controls the pressure and the actual penalty-energy budget in one constructive comparison, at the same penalty coefficient. It does not use a finite difference in that coefficient or exchange a derivative with a rank limit. The previous batch's positive penalty contribution was discarded in obtaining its basic trace inequality; here it is retained by the unpenalized reference in (1).

After division by n^2 the explicit recovery and entropy errors vanish. The pressure at the shifted rank is nevertheless still present. Without an additional all-rank convergence argument, (15) does not imply that the penalty expectation, or the same-rank pressure gap, vanishes at every integer rank. It is consistent with, and can supplement, the earlier density-one estimates.

## What is and is not gained

A common linear physical channel now supplies a uniform energy comparison, all Renyi entropy budgets, integrated spectral comparisons, and a favorable Casimir-energy term. Its estimates apply to a source family of states simultaneously, rather than only to a separately normalized uniform spectral or Gibbs state. This allows the same construction to be inserted into variational or correlated-state arguments without changing its parameters for each input.

The map is not a fixed-multiplier amplification and need not preserve individual eigenvalues or quantum coherences. No efficient construction of the spectral projector or polar Gram is claimed. The channel bounds and Riesz comparison do not evaluate the low-energy entropy or prove that its upper and lower rank envelopes coincide.

The geometric screening input remains the pinned source theorem, and the new uniform channel is the companion's analytic deduction. The majorization, convex-trace and thermal arguments above are self-contained consequences of its two operator bounds. No numerical example, scan, independent subagent audit, formal verification or unchanged-script rerun was performed. The required full-sequence fixed-temperature energy limits, regulator removal and exact t^(14/5) coefficient remain unresolved.
