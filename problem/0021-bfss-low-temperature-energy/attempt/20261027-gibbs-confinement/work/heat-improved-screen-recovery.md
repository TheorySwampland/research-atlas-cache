# Heat-improved charged screen recovery

## Result

The [heat-averaged spectator gap](heat-averaged-spectator-gap.md) replaces the old rectangular inertia scale `Lambda^2 q/n` by `Lambda^2 n^(-2/9)`, uniformly over every corner tuple. Inserting this gap into the *unspecialized* cutoff, derivative, orbit and multiplication estimates gives a new actual physical recovery range:
\[
\boxed{q=o(n^{41/63}),}
\tag{1}
\]
for the same hard charge range `C_lambda<=32 n q^2`. The preceding growing-rank proof supplied `q=o(n^(3/5))`. No change of the source Hamiltonian, normal-coordinate dimension, fermion module, or target Gauss law is made.

For the concrete ambient Hamiltonian
\[
\widehat H_{n,m}^{a,c}=H_{n,m}^{\rm amb}+c n^{-a}\mathcal C_n,
\qquad \mathcal C_n=\sum_A(G_n^A)^2,
\tag{2}
\]
the allowed range consequently extends from `0<=a<1/5` to
\[
\boxed{0\le a<19/63,\qquad
\eta_a=\frac{19-63a}{126}>0.}
\tag{3}
\]
The energy-density error is `O(n^(-eta_a))`. This improves a geometric scale limitation; it does not prove that the original thermodynamic upper and lower rank limits coincide. In particular the downward comparison from batch sixteen still does not fit the necessary upward buffer.

## Pinned input and what is changed

The source repository is read only at `104716666422a5bb310d009b335baf713fea58a5`. Its relevant building blocks are [fixed spectator reach](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/fixed-spectator-reach.md), [mesoscopic screen cutoff](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/mesoscopic-screen-cutoff.md), [mesoscopic corner derivative](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/mesoscopic-corner-derivative.md), [mesoscopic orbit kinetic estimate](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/mesoscopic-orbit-kinetic.md), and [mesoscopic screen potential](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/mesoscopic-screen-potential.md).

Their formulas with independent cross gap `c_x`, spectator gap `g_s`, and tube radius are used below **before** substituting the old `c_x~Lambda^2q/n`. Merely inserting a new exponent into the old growing-rank theorem would not be justified. The new finite translation family and its partition replace that theorem's translation/localization step. The normal frame, exact Gram normalization, equivariant orbit isometry and full Hamiltonian bounds remain inherited inputs with their existing research-record status.

Fix `m>0`. For the recovery statement, inputs are invariant ambient rank-`n` states with finite radial support, charge support `C_lambda<=32nq^2`, finite entropy, and the separate positive moment bounds
\[
\langle T_n\rangle\le C_0 n^2,\qquad
\langle V_n+m^2W_n\rangle\le C_0n^2,\qquad
\langle R_A^2\rangle\le C_0 n.
\tag{4}
\]
Their finite support radius need not have a rank-independent coefficient. All constants below can be chosen independently of that radius using (4). The last assertion is verified through the pointwise multiplication estimate, not assumed from a theorem whose constant depends on a hard radius.

## Geometric and carrier parameter

Let `1<=9q<=n`, `M=n+q`, and put
\[
b_{nq}=1+q^2/n,\qquad
\mathcal A_{nq}=n^{2/9}(q/n)b_{nq},\qquad
z_{nq}=(q/n)\mathcal A_{nq}^2
=q^3 n^{-23/9}(1+q^2/n)^2.
\tag{5}
\]
Assume `z_(nq)<=1`, and define
\[
\theta=z_{nq}^{1/7},\qquad
\kappa_{\rm geo}=\delta_{\rm geo}=\eta_{\rm geo}=\theta/4,
\qquad \Lambda^2=\mathcal A_{nq}\theta^{-3}.
\tag{6}
\]
In particular
\[
\Lambda^2=n^{20/63}q^{-2/7}(1+q^2/n)^{1/7}
\ge n^{11/63}\ge1.
\tag{7}
\]

The companion supplies `J_n=O(n)` fixed translated spectators, with bounded unscaled norms, and a gauge-invariant partition with at least the following fixed cross gap on every occupied branch:
\[
c_x=\Lambda^2 r_0^2n^{-2/9},\qquad
 g_s=g_0\Lambda^2,\qquad c_x\le g_s,
\qquad
u=\frac{\kappa_{\rm geo}\sqrt{c_x}}{24}.
\tag{8}
\]
Here `u` is the physical full-normal operator-norm width. The fixed spectator and relative-center blocks have operator norm at most `v<=C Lambda`. The companion's localization adds at most `C/(n Lambda^2 r_0^2 n^(-2/9))` to source kinetic energy and loses at most `log J_n` entropy.

The hard charge condition supplies the original clipped carriers with
\[
L_*=64q^2,\qquad D_{\rm normal}=16nq+8(q^2-1)+9,
\qquad D_{\rm normal}/2+L_*\le Cnq.
\tag{9}
\]
The complete source fermion module is untouched. The full-normal oscillator uses one common physical frequency
\[
\omega=\frac{32}{u^2}
\left(\frac{L_*}{n}\log3+2\log9+4\right)
\le C b_{nq}/u^2.
\tag{10}
\]
This is the same occupation-band cutoff theorem at an arbitrary finite degree, not an assumed degree-independent Gaussian tail. The resulting branch Gram satisfies `1-exp(-2n)<=G<=1`; its matrix inverse square root is retained.

## Unspecialized kinetic budget

The following estimates are evaluated on the same compact, Gram-normalized state, before averaging the complete flavor distribution. Flavor averaging is retained where required for the corner derivative.

The vertical kinetic bound from the common oscillator and its cutoff is
\[
\frac{\mathcal E_{\rm vert}}{n^2}
\le C\frac{(q/n)b_{nq}}{\kappa_{\rm geo}^2\Lambda^2r_0^2n^{-2/9}}
\le C\frac{\mathcal A_{nq}}{\kappa_{\rm geo}^2\Lambda^2}.
\tag{11}
\]
The source's averaged corner derivative is bounded by
`C n C_lambda/(q c_x)` before its physical kinetic factor. Since `C_lambda<=32nq^2`, its density allowance after the factor `1/(2M)` and Young's inequality is at most
\[
C(1+\eta_{\rm geo}^{-1})\frac{q}{n c_x}
\le C\frac{\mathcal A_{nq}}{\kappa_{\rm geo}^2\Lambda^2}.
\tag{12}
\]
The unaveraged degree-squared bound is used only in the exponentially small inverse-Gram correction, exactly as in the pinned derivative proof. In the present range `q<=n`, `L_*=O(n^2)`, and every inverse gap or geometric parameter is polynomial in `n`. Those corrections remain a polynomial times `exp(-2n)` and are absorbed in (12). No scalar differentiation rule for a noncommuting Gram is used.

The complete orbit bound, including *all* corner and spectator fermions and the full normal connection, has the unspecialized form
\[
\mathcal E_{\rm orb}\le C\left[
\frac{Mq}{c_x}+\frac{Mq}{g_s}
+\frac{L_*(L_*+M)}{M c_x}+\frac1{M c_x}\right].
\tag{13}
\]
After division by `n^2`, this is at most `C A_(nq)/Lambda^2`. For the largest term, use `q^4/n^3 <= q^3/n^2`, while `A_(nq)=n^(2/9)(q/n+q^3/n^2)`. The positive half-density/Jacobian allowance has inverse-inertia trace `2nq/c_x+(q^2-1)/g_s`; its geometric factors are absorbed in `C kappa_geo^(-2)`. It therefore has the bound in (11). The improved localization allowance is smaller as well.

The corner kinetic coefficient retained by the source is
\[
k=\frac{1+\delta_{\rm geo}}{(1-\kappa_{\rm geo})^2}(1+\eta_{\rm geo})
=1+O(\theta).
\]
Combining these terms and (4) yields the normalized kinetic increase
\[
\Delta T/n^2\le C\left[\theta+
\frac{\mathcal A_{nq}}{\theta^2\Lambda^2}\right].
\tag{14}
\]

## Complete multiplication budget and the mixed-width term

It is essential to keep the mixed term involving `u^2`: after improving the gap, it is no longer legitimate to use the old bound `u^2<=C Lambda^2q/n`.

The original pointwise block estimates, averaged using the exact pointwise screen isometry, give
\[
\begin{aligned}
\Delta\langle V+m^2W+F\rangle\le{}&
(q/n)\langle V_n+m^2W_n\rangle
+144M u^2\langle R_A^2\rangle
+8q\sqrt n\langle R_A\rangle\\
&+Mq[72v^4+2592u^2v^2+162u^4
+9m^2(u^2+v^2)+144(u+v)].
\end{aligned}
\tag{15}
\]
The full corner Yukawa term retains coefficient one. This formula uses the actual compact state, not moments from a discarded Gaussian. Since `u<=C Lambda`, `v<=C Lambda`, `Lambda>=1`, (4) implies
\[
\Delta\langle V+m^2W+F\rangle/n^2
\le C\left[\kappa_{\rm geo}^2\Lambda^2n^{-2/9}
+(q/n)\Lambda^4\right].
\tag{16}
\]
All constants are independent of the finite hard radial support.

Equations (14) and (16) prove the complete density budget
\[
\Delta H/n^2\le C\left[
\theta+\frac{\mathcal A_{nq}}{\theta^2\Lambda^2}
+\theta^2\Lambda^2n^{-2/9}+(q/n)\Lambda^4\right].
\tag{17}
\]
The first, second and fourth terms are `O(theta)` by (5)--(6). The third term is also of that size; it must be checked separately. Its ratio to `theta`, up to a fixed constant, is
\[
\frac{(q/n)b_{nq}}{\theta^2},\qquad
\left[\frac{(q/n)b_{nq}}{\theta^2}\right]^7
=q n^{-17/9}b_{nq}^3.
\tag{18}
\]
If `q<=sqrt(n)`, the last expression is at most `8 n^(-25/18)`. If `q>=sqrt(n)`, it is at most `8q^7n^(-44/9)<=8z_(nq)n^(-1/3)<=8`. This proves
\[
\boxed{\langle H_{M,m}^s\rangle_{\Phi(\sigma)}
\le\langle H_{n,m}^{\rm amb}\rangle_\sigma+C n^2 z_{nq}^{1/7}.}
\tag{19}
\]
This is an estimate for an actual equivariant physical recovery. All source closures use finite radial support at each rank, the positive-gap localization, the zero-trace normal cutoff and the established geometric isometry. No change of domain or discarded interaction is hidden in the scaling argument.

The map can keep the full flavor average and representation-factor partial trace, rather than choose a favorable branch separately for each input. Its identity-image bound is
\[
\Phi(I)\preceq\Gamma_{nq}I,\qquad
\Gamma_{nq}\le J_n(64q^2+1)^n n^{64q^2},
\quad \log\Gamma_{nq}=O(n\log(nq+2)+q^2\log n).
\tag{20}
\]
Indeed `ell_lambda<=C_lambda/n<=32q^2`, there are at most `(64q^2+1)^n` possible dominant weights, and `d_lambda<=n^(2ell_lambda)`. Each subsequent normalized branch is an isometry; the continuous flavor measure is a probability measure. This is the same actual channel-norm argument as [min-entropy screening](min-entropy-screening.md), not a new counting of physical degrees of freedom.

For `q<=sqrt(n)`, `z_(nq)<=4q^3n^(-23/9)` tends to zero. For `q>=sqrt(n)`, it is comparable to `q^7n^(-41/9)`. Therefore (19) proves (1), and (20) is subextensive throughout that range. The endpoint `q~n^(41/63)` is not included in a vanishing-error conclusion; optimality is not claimed.

## The actual penalized low-energy space

Fix `0<m<=1`, `0<=a<19/63`, `c` in a fixed compact positive interval, and `E_*<infinity`. Let
\[
\mathscr E_n=\mathbf1_{[0,E_*n^2]}(\widehat H_{n,m}^{a,c})\mathscr H_n^{\rm amb},
\quad R=\max\{1,E_*/c_-\},
\quad q_n=\lceil\sqrt{R+1}\,n^{(1+a)/2}\rceil,
\quad M_n=n+q_n.
\tag{21}
\]
Ambient positivity and strong commutation with total Casimir give
`C_lambda<=Rn^(2+a)<=32nq_n^2` on this whole space. Direct substitution into (5) gives
\[
z_{n,q_n}^{1/7}\le C_R n^{-\eta_a},\qquad
\eta_a=(19-63a)/126.
\tag{22}
\]
The inequality is uniform over the fixed `c` interval. For `a=0` the factor `1+q_n^2/n` is bounded and gives the same exponent.

The [whole-space radial polar construction](uniform-spectral-screen-channel.md) applies unchanged with radial coefficient `K_n=K_0 n^(eta_a)`. It gives an isometry on `E_n`, intertwines the color representation and changes unpenalized source energy by at most `C n^(2-eta_a)`. Its image has finite radial support and obeys (4) uniformly. These facts follow from `m^2W<=H^amb`, scalar IMS and the ambient Yukawa coercivity estimate, not from an eigenvector count. Composing it with the fixed recovery above and the source twirl gives one completely positive trace-preserving map satisfying
\[
\boxed{\Psi_n^*(H_{M_n,m}^s)
\preceq H_{n,m}^{\rm amb}|_{\mathscr E_n}
+C n^{2-\eta_a}I,\qquad
\Psi_n(I_{\mathscr E_n})\preceq\Gamma_nI,}
\tag{23}
\]
\[
\log\Gamma_n=O(n^{1+a}\log n)=o(n^2).
\]
The same map acts on all inputs in the window and is independent of temperature. Its range is physical at the original target coupling `1/M_n`, with the original energy zero. The target energy is an unbounded form, whose pullback is bounded on the finite source space by (23). The source reference is the unpenalized Hamiltonian, so the penalty is not consumed as part of the recovery error.

## Actual heat and count consequence

On a compact positive inverse-temperature interval, choose the same `E_*` large enough using the elementary ambient oscillator upper bound and the invariant Gaussian physical lower bound. The omitted probability and energy-weighted Gibbs tail of (2) are exponentially small in `n^2`. Applying (23) to its conditional Gibbs density, and the entropy consequence of the identity-image bound, proves
\[
\boxed{Z_{n,m}^s\le\widehat Z_{n,m}^{a,c},\qquad
\log\widehat Z_{n,m}^{a,c}
+\beta c n^{-a}\langle\mathcal C_n\rangle_{\widehat\rho_n}
\le\log Z_{M_n,m}^s+C n^{2-\eta_a}.}
\tag{24}
\]
The `log Gamma_n` cost is absorbed into the displayed error. The proof is the actual-state variational calculation of [Renyi/Riesz transport](renyi-riesz-screen-transport.md), now with (23). No low-temperature assumption, extensive heat-covering theorem, or dilute-block lower bound is needed.

For actual spectral counts, let `epsilon_n=C n^(-eta_a)` be a sufficient error in (23), and use the uniform density on a nonempty penalized spectral window below `xn^2`, `0<=x<=E_*`. Its output has norm at most `Gamma_n/Nhat_n(x)` and energy at most `n^2(x+epsilon_n)`. Positivity and the spectral Markov inequality yield
\[
\boxed{\mathcal N_{M_n}^s\left[(n/M_n)^2(x+2\epsilon_n)\right]
\ge\frac{\epsilon_n}{\Gamma_n(x+2\epsilon_n)}
\widehat{\mathcal N}_n^{a,c}(x),\qquad
\mathcal N_n^s(x)\le\widehat{\mathcal N}_n^{a,c}(x).}
\tag{25}
\]
The empty source case is trivial. The logarithmic loss in (25) is `O(n^(1+a) log n)`. These are counts of the original uncut operators, not of the rectangular inertia matrices used in the companion.

Since the image ranks `M_n` eventually have gaps at most two, the earlier bounded-addition physical comparison transfers (24) to equality of the all-integer-rank pressure limsup and liminf of the two models, separately. The bounded-addition spectral recovery similarly transfers (25) to equality of their right-regularized microcanonical upper and lower envelopes, separately. These deductions are exactly the arguments in [pressure-envelope comparison](casimir-pressure-envelope.md) and [spectral-envelope comparison](casimir-spectral-counting.md), with the new exponent; they do not identify the upper envelope with the lower one. The corresponding ordered leading-counting-coefficient equivalence therefore holds throughout (3), with the same fixed-positive-mass restrictions and the separate warm-temperature hypothesis needed for the earlier counting-to-energy bridge.

## Remaining scale obstruction and evidence boundary

The actual corner theorem still gives `C_n=O(rN^2)` after deleting `r` colors. Its penalized density allowance is `O(r n^(-a))`, so that downward proof requires `r=o(n^a)`. The new upward buffer remains `q_n~n^((1+a)/2)`. Even in the enlarged range (3), setting `r=q_n` makes the available downward allowance `n^((1-a)/2)`, not a vanishing quantity. Thus this batch improves a genuine geometric bottleneck but does not close the physical rank loop.

All thermal and uncut spectral statements fix positive mass first; constants are not mass-uniform. The new rectangular gap is deterministic and mass-independent, but that does not create a massless full-space Gibbs state. The target energy zero, complete singlet trace and original order of limits are unchanged.

The new contribution is the stronger heat-averaged geometric input and its complete energy accounting, including the mixed-width term in (16), the enlarged recovery range and the actual-state consequences (23)--(25). The source normal geometry and operator estimates retain their existing status and were not independently recertified. No numerical example, parameter scan, Monte Carlo evaluation, old-script rerun, independent subagent audit, or formal verification was performed. The original fixed-parameter full-sequence energy limit, subsequent mass removal, matched low-energy entropy and exact `t^(14/5)` coefficient remain unproved.
