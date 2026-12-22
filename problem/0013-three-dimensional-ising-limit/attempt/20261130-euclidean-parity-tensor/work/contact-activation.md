# Full-current activation and a source-weighted quotient

Date: 2026-11-30; source-input clarification 2026-12-01. Status: exact finite-volume coupling and connection certificates. The thick-window substitution in Section 7 uses TH's proved containment for a Gaussian source profile and its selected SQ/source-comparison estimates. It does not assume a Gaussian scaling limit. No improved critical exponent or scale-uniform connection lower bound is claimed.

The principal extension is to collapse components of the revealed red odd graph together with an independent, correctly priced completion of the **full two-current union**. The blue affine cycle law remains uniform if its FK graph is sampled through a separate auxiliary coupling. This produces a larger valid quotient event and an original-source-weighted lower bound. The auxiliary FK in this construction is not the FK graph obtained by supplementing the positive current support.

## 1. Three probabilities in the exact current coupling

Work on a finite free nearest-neighbor graph \(\Gamma\), with all present edges at the actual coupling \(\beta=\beta_c\). For the derivation keep any fixed \(\beta>0\), and put
\[
 t=\tanh\beta,\qquad
 u=\tanh(\beta/2),\qquad
 v=1-\operatorname{sech}\beta=tu,\qquad
 a=1-(1-v)^2=t^2.
 \tag{CA1}
\]
The constant \(a\) is an activation probability; it is not a source vertex in the formulas below.

For a single integer current with a prescribed even source set, let \(\eta_e=n_e\bmod2\). Conditional on its entire native parity, the edge counts are independent: at even edges the count is even-Poisson with normalizer \(\cosh\beta\), while at odd edges it is odd-Poisson with normalizer \(\sinh\beta\). Therefore
\[
 P(n_e>0\mid\eta_e=0)=v,
 \qquad P(n_e>0\mid\eta_e=1)=1.
\]
One may realize the positive support as \(\eta\cup\zeta_i\), with \(\zeta_i\) an independent Bernoulli-\(v\) graph on **all** physical edges; its values on odd edges are redundant. For two independent source currents, the two completion graphs are independent. Their union is an independent Bernoulli-\(a\) graph. Thus the exact support-union law is
\[
 \boxed{
 \operatorname{supp}(n_r+n_b)
 \ \stackrel{\rm law}{=}\ \eta_r\cup\eta_b\cup\zeta,
 \qquad
 \zeta\sim\operatorname{Ber}(\tanh^2\beta)^{\otimes E(\Gamma)},
 }
 \tag{CA2}
\]
where \(\zeta\) is independent of both native source-parity fields. The statement is about positive support, which suffices for the switching connection event.

There is also the positive-support-to-FK coupling used in [ladder-obstruction.md](ladder-obstruction.md). In that coupling an FK-open even edge has positive current count with probability \(u\); it is not \(v\). Its FK presence probability conditional on the native parity is \(t\), and \(tu=v\). Using \(u\) without paying that FK presence would be incorrect. Equation (CA2) integrates both parts exactly.

## 2. An independent auxiliary FK graph keeps the blue affine law

The marginal native parity law is
\[
 P_A(\eta)\ \propto\ t^{|\eta|}\mathbf1_{\{\partial\eta=A\}}.
\]
Given \(\eta\), supplement each edge outside it independently with opening probability \(t\), obtaining \(\omega\). The joint weight, up to a factor independent of \(\eta,\omega\), is
\[
 t^{|\omega|}(1-t)^{|E(\Gamma)|-|\omega|}
 \mathbf1_{\{\eta\subseteq\omega,\ \partial\eta=A\}}.
\]
Hence conditional on \(\omega\), the compatible parity class is exactly uniform. Summing over that class gives the FK-Ising marginal with
\[
 p=\frac{2t}{1+t}=1-e^{-2\beta},
\]
conditioned on source compatibility. For two sources this is their FK connection event.

For the present construction, draw these auxiliary FK supplements independently in the two colors and independently of \(\zeta\) in (CA2). Equivalently:

1. draw the two original independent native source parities;
2. draw their two independent auxiliary FK supplements;
3. independently draw \(\zeta\) on all physical edges.

The resulting FK marginals and conditional affine parity laws are the usual ones, and (CA2) remains the exact full-current union law. Conditional on both auxiliary FK graphs, the complete red parity, and \(\zeta\), the unrevealed blue parity is still uniform in its compatible affine cycle class.

**The joint coupling is different from positive-support FK.** This auxiliary FK need not contain the full current. In particular, a \(\zeta\) edge can leave an auxiliary FK component. The fixed-full-support-FK ladder bound (LO5) cannot be applied after conditioning on an auxiliary FK ladder in this construction; such an application would change the conditioning law.

## 3. Collapse the actual red-plus-completion background

Fix sources \(s_r,t_r,s_b,t_b\). Condition on the two auxiliary FK graphs, reveal the red native parity, and reveal \(\zeta\). Let
\[
 B_0=\eta_r\cup\zeta.
\]
Let \(Q\) sum physical vertex coordinates modulo two over the connected components of \(B_0\). Denote by \(o\) the component containing the red source pair. The pair lies together because the red odd source component connects it.

Every component of \(B_0\) is a union of complete red odd components. Therefore every actual red source-separating marked cut has
\[
                         QT_r\eta_r=e_o.                            \tag{CA3}
\]
The proof is the same component handshaking as (AR1) of [source-quotient.md](source-quotient.md): neutral red components contribute even trace, and the red source component contributes odd trace. The additional graph \(\zeta\) need not have even degrees; it is used only to merge components that are already physically connected in the full support union.

Let \(K_b\) be the auxiliary blue FK source component and choose a source path \(\gamma_b\) there. On \(K_b\), write
\[
              \eta_b=\gamma_b\mathbin\triangle\xi_b,
              \qquad \xi_b\sim\operatorname{Unif}Z(K_b).
\]
Choose a blue source-separating marked cut \(T_b\), depending on the conditioned data but before the blue parity draw. The event
\[
                            QT_b\eta_b=e_o
\]
forces the four sources to be connected in \(B_0\cup\eta_b\), hence in the full integer-current union. To check this, every component of \(B_0\cup\eta_b\) is a union of whole \(Q\)-cells. Summing the equality over such a component says that it contains the red source pair if and only if it contains the blue source pair. The blue odd graph retains every neutral component inside \(K_b\); omitting unrevealed blue components outside \(K_b\) only makes this a sufficient event.

Its exact conditional probability is
\[
 \boxed{
 q_{\rm full}(\omega_r,\omega_b,\eta_r,\zeta;T_b)
 =\mathbf1_{\{e_o+QT_b\gamma_b\in QT_bZ(K_b)\}}
      2^{-\operatorname{rank}(QT_b|_{Z(K_b)})}.
 }
 \tag{CA4}
\]
One may maximize over all permitted blue cuts after the conditioning above. A conditional family of blue cuts, a signed Gram certificate, or the independent-block construction in [normalized-gluing.md](normalized-gluing.md) can also be used at this stage. Every such choice must precede the blue draw.

For a fixed cut, this event contains the earlier event formed by collapsing only red odd components. Indeed \(Q\) is a further quotient of that component partition, and it sends the earlier red-root unit vector to \(e_o\). Thus
\[
                     q_{\rm full}(T_b)\ge q_{\rm odd}(T_b)             \tag{CA5}
\]
pointwise in the auxiliary FK and red records, for every completion realization. The inequality concerns enlargement of a sound event, not exact compression of the old event.

## 4. The actual source-weighted average

Let \(w_{s_rt_rs_bt_b}\ge0\) be the original prescribed source coefficients and define
\[
 \mathcal N_\Gamma
 =\sum w_{s_rt_rs_bt_b}
           G_\Gamma(s_r,t_r)G_\Gamma(s_b,t_b)>0.
\]
Sample endpoints with precisely these normalized two-point weights, then sample the native parities and the independent auxiliary variables of Sections 1--2. Denote this law by \(\widetilde{\mathbf P}_\Gamma\). Write \(\bar p_\Gamma\) for the original source-weighted probability that two integer currents join their source pairs. Equations (CA2)--(CA4) give
\[
 \boxed{
 \bar p_\Gamma
 \ge
 \widetilde{\mathbf E}_\Gamma
       \left[\max_{T_b}q_{\rm full}
         (\omega_r,\omega_b,\eta_r,\zeta;T_b)\right].
 }
 \tag{CA6}
\]
All red and completion records are averaged, including unsuccessful ones. No postselection denominator is removed.

The original switching identity consequently gives
\[
 -\frac12\sum w_{s_rt_rs_bt_b}
                   U_4(s_r,t_r,s_b,t_b)
 =\mathcal N_\Gamma\bar p_\Gamma
 \ge\mathcal N_\Gamma\widetilde{\mathbf E}_\Gamma
                   [\max_{T_b}q_{\rm full}].                         \tag{CA7}
\]
For the profiles and pairing \(ac\mid bd\) of the read-only thick-window experiment, merely relabel the source positions. Its already-paid positive Wick-normalization fraction \(w_*\) is retained, giving the corresponding Binder lower bound \(B_R\ge w_*\widetilde{\mathbf E}_R[\max q_{\rm full}]\). This equation has not been estimated below by a scale-independent constant.

## 5. Direct contacts have an explicit activation probability

Here it is more economical to condition only on the two original native parities. Let \(S_r,S_b\) be their complete source components. If they intersect, physical joining already occurs. If they are disjoint, every physical nearest-neighbor edge between them is even in both colors: an odd edge in either color would place its opposite endpoint in that color's source component, giving an intersection.

Let \(J_W\) be the number of such cross-edges with both endpoints in a chosen finite window \(W\). By (CA2), their activation indicators are independent Bernoulli-\(a\). Therefore
\[
 \bar p_R\ge
 \mathbf P_R(S_r\cap S_b\ne\varnothing)
 +\mathbf E_R\!\left[
       \mathbf1_{\{S_r\cap S_b=\varnothing\}}
           \{1-(1-a)^{J_W}\}\right].                                \tag{CA8}
\]
The expectation is under the unchanged source-weighted native law. Other paths through neutral components can also join the currents, so (CA8) is a lower bound, not an equality for full joining.

For comparison with existing moment estimates, define the finite-range contact count
\[
 Z_W=\sum_{\substack{x,y\in W\\|x-y|_1\le1}}
                \mathbf1_{\{x\in S_r\}}\mathbf1_{\{y\in S_b\}}.
\]
On the disjoint-source-component event, this counts each cross-edge exactly once; on the complementary event physical joining has probability one. Consequently
\[
 \bar p_R\ge\mathbf E_R[1-(1-a)^{Z_W}]
       \ge\mathbf E_R\frac{aZ_W}{1+aZ_W}.
\]
Writing \(\mu_Z=\mathbf E_R Z_W\), weighted Cauchy--Schwarz yields
\[
 \boxed{
 \bar p_R\ge
       \frac{\mu_Z^2}
            {\mathbf E_R Z_W^2+a^{-1}\mu_Z}.
 }
 \tag{CA9}
\]
Indeed \((\mathbf EZ)^2\le\mathbf E[Z/(1+aZ)]\,\mathbf E[Z(1+aZ)]\). The nonlinear expression preceding (CA9) retains the gain from many parallel actual contacts without paying a separate probability for one selected contact.

## 6. General short paths and their overlap cost

Again condition on both native parities, before \(\zeta\). Their full odd union is a known connected-component background. A path between the two source components can travel along that background at zero completion cost. Let \(F_\gamma\) be the set of physical edges of a chosen path that are absent from the odd union. Its opening event has probability \(a^{|F_\gamma|}\).

If the sets \(F_{\gamma_j}\) are pairwise disjoint, their completion events are independent, giving the conditional bound
\[
 P(\text{joining}\mid\eta_r,\eta_b)
      \ge1-\prod_j(1-a^{|F_{\gamma_j}|}).                             \tag{CA10}
\]
For arbitrary finitely many paths and a probability prior \(\nu\) chosen before \(\zeta\), the normalized path witness has mean one and second moment
\[
 \sum_{\gamma,\gamma'}\nu_\gamma\nu_{\gamma'}
                   a^{-|F_\gamma\cap F_{\gamma'}|}.
\]
Hence
\[
 P(\text{joining}\mid\eta_r,\eta_b)
 \ge
 \left[\sum_{\gamma,\gamma'}\nu_\gamma\nu_{\gamma'}
                   a^{-|F_\gamma\cap F_{\gamma'}|}\right]^{-1}.
 \tag{CA11}
\]
This is a path-overlap capacity bound for the actual independent completion. The paths may depend on the native record, but not on unrevealed completion outcomes. Their missing physical edges need not be in the auxiliary FK: their cost in (CA10)--(CA11) already uses the full-current law (CA2). If one instead conditions on the positive-support FK, a path must lie in the appropriate FK support and its remaining completion cost uses \(u\); the two conditional calculations must not be mixed.

## 7. What the already-paid thick-window estimates actually yield

Use exactly the source law, fixed near/far proportions, and source-free window \(W_H\) in [native-thick-overlap.md](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-non-gaussian-tangent/work/native-thick-overlap.md), with \(H=\lfloor\epsilon R\rfloor\), on its selected SQ sequence. TH10 transfers NMT4's proved native containment for a Gaussian source profile to the fixed lower-source auxiliary law \(Q_{g,R}\), choosing a fixed sufficiently large \(M\) so that
\[
                 Q_{g,R}(S\subset Q_{MR})\ge 3/4.
\]
Together with TH's source comparison \(\alpha_R\ge\alpha_0>0\), this containment theorem and the traversal estimate TH11 give the lower bound \(\mathbf E_RN_H\ge c/R\) on that SQ sequence. Here “Gaussian” describes the source template \(w_R(x)=\exp(-|x|_2^2/(2R^2))\), not the scaling limit of the Ising field. NMT4 supplies containment in the original critical law for all sufficiently large real scales; TH's transfer to separated compact source profiles uses its SQ normalizer comparisons. The earlier wording “Gaussian-containment hypothesis” was inaccurate and is corrected here. In this inherited context, the estimates used below are
\[
 \mathbf E_R N_H\ge c/R,
 \quad q_i(x)\le Ch_R,
 \quad q_i(x,y)\le Ch_RG_c(x-y),
 \quad A_R=R^{3/2}h_R\ge c,
 \quad \mathcal L_R=1+\log_+(R/A_R^2).
\]
No lower bound of order \(R^{3/2}\) for native mass in this window is among the paid inputs.

Since \(Z_{W_H}\) includes the same-vertex count \(N_H\), its first moment satisfies
\[
                  c/R\le\mu_Z\le CA_R^2.                            \tag{CA12}
\]
The second moment has only finitely many additional shifts. For \(e,f\in\{0,\pm e_1,\pm e_2,\pm e_3\}\), a typical term is
\[
 \sum_{x,y}q_r(x,y)q_b(x+e,y+f)
 \le Ch_R^2\sum_{x,y\in W_H}
                  G_c(x-y)G_c(x-y+e-f).
\]
Terms are restricted to shifts that remain inside the window. GKS along a nearest-neighbor edge gives \(G_c(z+h)\le t^{-|h|_1}G_c(z)\); here \(|e-f|_1\le2\). Thus the same positive diagram from TH14--TH18 gives
\[
                   \mathbf E_R Z_{W_H}^2
                     \le CA_R^4\mathcal L_R.                        \tag{CA13}
\]
Because \(Z\) is integer-valued, \(\mu_Z\le\mathbf EZ^2\). On the inherited SQ sequence with the stated source comparisons and proved containment, substituting (CA12)--(CA13) into (CA9), and retaining the old Wick-normalization fraction, proves only
\[
 \boxed{
 \bar p_R\ge\frac{c}{R^2A_R^4\mathcal L_R},
 \qquad
 B_R\ge\frac{c}{R^2A_R^4\mathcal L_R}.
 }
 \tag{CA14}
\]
At bounded SQ height this is \(c/(R^2\log R)\). On the same SQ sequence, the older direct native-intersection certificate \(cR^{-2}\) remains stronger. The present finite-range activation has therefore not improved the best inherited scale floor.

The logarithm here is a property of the positive upper comparison diagram, not a proved lower bound on the actual contact second moment. Adding the finitely many shifted diagrams does not remove the existing zero-shift diagram. The actual first-moment input is still only \(c/R\). No independent-layer assumption, event-sensitive replacement of the coefficient \(h_R\) by \(q_i(x)\), or unproved window-mass growth has entered this substitution.

## 8. Which large-contact statement can be used

The read-only [parity-opposite-direct-contact.md](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/parity-opposite-direct-contact.md) gives rich direct contact for source-plus-vacuum magnetic bridges under its additional Riesz-branch hypotheses. Those are augmented bridges. They are not the two native source components used in (CA8)--(CA14). Their contact mass cannot be inserted into the native first moment without a separate change-of-law estimate. The extra independent completion in (CA2) is the actual even support of the original currents; it is not an added critical vacuum current.

The exact amplified quotient (CA4)--(CA7) can use the whole red-plus-completion component and many blue cuts or source blocks. This is a broader certificate than finite-range contacts. No lower estimate for its favorable original source-weighted mass is proved here. Equations (CA12)--(CA14) identify what the currently available native-window data pay when used directly.

## 9. Finite box and the full exterior

Every coupling and affine calculation above is first on the full finite free graph \(\Gamma\). The auxiliary Bernoulli completion is sampled on every physical edge of that graph. It is not truncated to the observation window. Restricting to specified finite completion paths or contacts gives sufficient events and therefore valid lower bounds. It does not justify an upper bound obtained by declaring the unobserved exterior closed.

For fixed probes, exhaust the free boxes as in the original current construction. Finite-window contact moments pass by the native-record convergence used in TH; spin moments and switching pass by free exhaustion. General quotient lower bounds may be retained through their finite-volume expectations and a justified limiting lower bound, without asserting an infinite tensor or an independently chosen infinite FK/posterior realization. Only after this step is the scale sent along the same SQ sequence.

## Source

* [Actual red-component quotient](source-quotient.md), especially AR1--AR3.
* [Positive-support FK completion](ladder-obstruction.md), LO4--LO5; this is a different joint coupling from the auxiliary FK of Section 2.
* [Original affine source/FK law](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/shared-parity-routing.md).
* [Native thick-window measure, paid mass, and two-visit diagram](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-non-gaussian-tangent/work/native-thick-overlap.md), TH1, TH10--TH11 (containment transferred from a Gaussian source profile), TH13--TH18, TH23--TH26.
* [Native mass lower tail and containment](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md), NMT1--NMT4. The Gaussian source profile and the original critical measure are stated separately.

The substantive extension is the full-current component quotient under an independent auxiliary FK coupling, with its original source-weighted average. The direct-contact calculation separately shows that available finite-range native data still leave the old power and logarithmic deficit.
