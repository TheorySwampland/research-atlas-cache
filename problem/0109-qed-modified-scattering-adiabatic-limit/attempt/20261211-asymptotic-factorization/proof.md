# Modified scattering with a uniform test domain

This is a proposed affirmative solution of [Atlas 109](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/109-qed-modified-scattering-adiabatic-limit.md), version `a722fedb`, 16 November 2026. It is a mathematical research draft for review. The [source comparison](source.md) and [review record](review.md) distinguish earlier results from the argument here. The statement concerns a formal series at fixed perturbative orders.

## Setup

Use the free Feynman-gauge Krein fields and spinor normalization of that entry. We recall the conventions that affect the proof. The metric is \(g_{\mu\nu}=\operatorname{diag}(1,-1,-1,-1)\), the Fourier phase is \(e^{ip\cdot x}\), and
\[
 p=(\sqrt{M^2+|P|^2},P)\in H_M,\qquad
 d\mu_M(p)=\frac{d^3P}{(2\pi)^3\,2p^0},\qquad M=0,m,\quad m>0 .
\]
The pairing is antilinear on the left. The star is its adjoint. Suppressing the delta for the shell measure, the photon commutator is \([a_\mu,a_\nu^*]=-g_{\mu\nu}\), the ghost anticommutator is \(\{c_i,c_j^*\}=i\epsilon_{ij}\) with \(\epsilon_{12}=1\), and the electron and positron CAR have the positive spin identity. All odd species anticommute across species. In the real photon field \(A_\mu\) the creation term has phase \(e^{ik\cdot x}\). In the Dirac field \(\psi\) the two terms are \(b\,u\,e^{-ip\cdot x}\) and \(d^*v\,e^{ip\cdot x}\), with the ordinary canonical boosts and \(\bar u u=-\bar v v=2m\) at equal spin and momentum. Put \(J^\mu={:}\bar\psi\gamma^\mu\psi{:}\) and \(\mathcal L={:}J^\mu A_\mu{:}\).

On a massive configuration with momenta \(p_i\), let \(q_i=1\) for an electron and \(-1\) for a positron. The charge measure is \(d\rho=\sum_i q_i\delta_{p_i}\), and \(Q=\sum_i q_i\). The input consists of two compactly supported finite signed measures \(\varrho_0,\varrho_1\) on \(H_m\) of masses 0 and 1, respectively. Write \(\nu=\varrho_0+Q\varrho_1\), \(\lambda=d\rho-\nu\). These notations are fiberwise. The ordinary square of a charge measure includes diagonal pairs. Wick ordering of \(d\rho\,d\rho\) deletes precisely the terms with identical particle label.

Take the finite-particle span with the required Bose and Fermi symmetries. In each component write \(P\) for all massive spatial momenta, \(r_j=k_j^0,\ \omega_j=\vec k_j/|\vec k_j|\) for **all** massless variables, including ghosts. The domain \(\mathcal D_1^{\rm u}\) uses smooth extensions to \(r_j\in\mathbb R\), Schwartz in \(P,r\) with every smooth angular derivative. For \(\mathcal D_2^{\rm u}\) require an extension vanishing on one open neighborhood of the massive coincidences \(P_i=P_j,\ i\ne j\), independent of every \(r,\omega\). The neighborhood can depend on the vector and can narrow at infinity. This includes electron-positron coincidences. The condition is empty with fewer than two massive particles.

## Cutoff and comparison operators

A scheme is a full system of Epstein-Glaser products satisfying A.1 through A.10 of the entry. In particular we use the graded Wick expansion determined by the ordinary product at separated points, with the precise left-derivative convention in [the scheme proof](scheme.md#convention-and-source). For every real Schwartz switch \(g\), \(g(0)=1\), write \(g_R(x)=g(x/R)\), \(R>1\). For a general switch \(a\) the microscopic series is
\[
 S^T(a)=\sum_{n\ge0}\frac{(ie)^n}{n!}
   \int T(\mathcal L(x_1),\ldots,\mathcal L(x_n))
                   \prod_i a(x_i)\,d^4x_i .
\]
With \(s=+\) for outgoing and \(s=-\) for incoming, put \(v=p/m\) and
\[
 j_s(f,p;x)=\int_0^\infty f(x-s u v)\,du,\qquad
 D(x)=\frac{\delta(x^2)}{4\pi}.
\]
A profile \(\eta\) is real Schwartz of integral one. Integrating \(v^\mu j_s(\eta,p;x)\) against \(d\rho\) gives \(J_s^\mu\), and with \(s=-\) against \(\nu\) gives \(\underline J^\mu\). Write \(A_s(a)=\int a J_s^\mu A_\mu\), \(A_c(a)=\int a\underline J^\mu A_\mu\), with spacetime integration. Put
\[
 C_s(a,a)=\int d^4x\,d^4y\,a(x)a(y)D(x-y)
                  {:}J_s^\mu(x)J_{s,\mu}(y){:}.
\]
Both cutoff Coulomb signs are positive. The three operators and their order are
\[
 \begin{split}
 D_s(a)&=\exp(-ie A_s(a))\exp(ie^2 C_s(a,a)/2),
 \qquad U(a)=\exp(-ie A_c(a)),\\
 M_\eta(a)&=U(a)D_+(a)S^T(a)D_-(a)U(a)^{-1}.
 \end{split}
\]
All products are taken at finite order, using the prescribed CAR and CCR and testing the numerical distributions before the remaining ordinary integrations.

For profiles \(\alpha,\beta\) let \(K_f(k)=\widetilde f(k)\int\lambda(dp)\,p/(p\cdot k)\),
\(L(F)=\int (F^\mu a_\mu^*-\overline F^\mu a_\mu)d\mu_0\) and
\[
 w(\alpha,\beta)=\int
    \left(K_\alpha\cdot\overline K_\beta-
                      \overline K_\alpha\cdot K_\beta\right)d\mu_0 .
\]
Take the difference within the integral. Denote by \(B_s(\alpha-\beta,\alpha+\beta)\) the limit of the Wick Coulomb bilinear form with switches \(g_R\) and profiles \(\alpha-\beta,\alpha+\beta\) on its first and second leg. The comparison series is
\[
 V_s(\alpha,\beta)=
 \exp(eL(K_{\alpha-\beta}))\exp(e^2 w(\alpha,\beta)/2)
 \exp\!\left(\frac{s i e^2}{2} B_s(\alpha-\beta,\alpha+\beta)\right).
\]
These are exactly the kernels of the merged entry. The BRST and ghost charges are
\[
 \begin{split}
 Q_B&=\int k^\mu(a_\mu^*c_1+a_\mu c_1^*)\,d\mu_0,\\
 Q_{\rm gh}&=i\int(c_1^*c_2+c_2^*c_1)\,d\mu_0 .
 \end{split}
\]
The quotient uses closed vectors at ghost number zero modulo exact vectors there.

## Main assertion

**Theorem.** For each \(m>0\) one can choose a single complete scheme, independent also of the admissible sector input, for which the following hold jointly for all profiles, switches, orders and pairs of vectors in \(\mathcal D_2^{\rm u}\).

* (0) Every coefficient of \(V_s\) acts on the stated domain, with \(V_s(\alpha,\beta)V_s(\beta,\gamma)=V_s(\alpha,\gamma)\) and \(V_s(\alpha,\beta)^*=V_s(\beta,\alpha)=V_s(\alpha,\beta)^{-1}\) in the prescribed sense.
* (1) The finite-cutoff pairings exist in the stipulated order of testing and integration. Each \([e^n](\Psi\mid M_\eta(g_R)\Psi')\) has a finite limit \(B_\eta^{[n]}(\Psi,\Psi')\) independent of \(g\).
* (2) For the series of forms \(B_\eta\), one has \(B_{\eta'}=V_+(\eta',\eta)B_\eta V_-(\eta,\eta')\) by pullback on the original test domain.
* (3) Each limiting form obeys \(B_\eta^{[n]}(Q_B\Psi,\Psi')=B_\eta^{[n]}(\Psi,Q_B\Psi')\) and descends on closed ghost-number-zero states to their physical classes.

The central quantitative assertion is that a variation by \(h(x/R)\), with \(h(0)=0\), of a coefficient of the **whole** modified series is \(O(R^{-\gamma})\) on every fixed test pair for some \(\gamma>0\). This includes the derivative in \(\log R\), which makes the estimate integrable. The argument addresses neither summability in the coupling nor a nonperturbative scattering operator.

## Structure of the argument

* [Uniform domain](domain.md) proves (0), the finite-cutoff realization and the relative modifier bounds without a scattering theorem.
* [Neutral scaling](neutral.md), [one charged line](line.md) and [normalization](scheme.md) form one induction on vertex count. At a new order the causal cut uses only lower coefficients. Neutral jets are fixed first. Ward, adjoint and reflection conditions are imposed before the finite mass value on the line. Residual diagonal terms in the line scaling are removed by that value, parity and the conserved current. There is no assignment depending on a wave packet.
* [Fixed-total estimate](photon-norm.md) and [neutral decomposition](photon.md) control cross contractions at successively smaller relative distances. In particular the intermediate photon wave functions can have arbitrarily fine angular structure. The energy windows for different connected factors need not all have the width of the total injection.
* [Position estimate](position.md) removes long charged continuations from the two external sides. After that step the remaining long massive cut phases have one sign under a common dilation. At a remote exterior cell the positive photon bounds give a gain from a soft leg, angular restriction, symmetrization of the two-point jet, or metric and Ward contraction.
* [Timelike comparison](timelike.md) identifies the leading evolution on the external rays, including the self contraction and the different-particle phase. [Removal of the switching](limit.md) uses the causal relative product to cancel a remote timelike variation. The sector commutator has a separate soft current insertion. The same packet bounds pass the two profile brackets through the pairing and make the BRST switching term vanish.

In the neutral scaling and photon norm arguments, \(R\) can denote an energy parameter. In the large-position and limit arguments \(R\) always denotes the switching radius. The lowercase \(t\) denotes a momentum width, often the inverse of a position scale. The sign \(s\) on the half-lines is independent of a local positive width also denoted \(s\) in the photon estimates.

All proofs below use the same \(e\)-coefficient convention. The indices in parentheses such as (L3), (P6), (T2) and (V1) identify local estimates. The unprefixed equation numbers in the neutral and fixed-total arguments are local to their respective sections.
