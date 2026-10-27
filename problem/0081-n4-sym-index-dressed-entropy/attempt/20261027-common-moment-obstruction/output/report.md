# Research report

Updated: 2026-10-28 (Asia/Shanghai). Status: **fourth continuation completed; the original proposition remains unresolved**. The current signed results are in [signed-continuation.md](signed-continuation.md). The following cumulative record preserves the first two continuations. The first batch supplied the common-moment witness, the fixed-radius obstruction, and two exact certificates. This continuation closes the arbitrary rank-dependent-radius gap, includes phase-integrated total variation, gives an explicit charge neighborhood, and adds a quantitative equilibrium-residual theorem for the signed contour route. The new finite arithmetic certificate reports PASS.

## Fourth continuation: sharper signed pressure and first-moment rigidity

The exact third-moment positivity inequality and a refined complete-source contour remainder now prove, on the same four-independent-phase box,
\[
2.03<V(\omega)<2.0712,\qquad
|\mathcal I_N(\omega)|\le
\exp\left\{N^2[V(\omega)-6.7\cdot10^{-8}]+187N+185\right\}
\quad(N\ge2).
\]
This is a stronger full signed-integral bound, **not** an original coefficient-window result. The fourth continuation also proves uniqueness of the full real higher-mode optimizer at each fixed first moment, a weighted near-optimizer rigidity inequality, and an $O(\epsilon^2)$ first-moment reduction for the complete signed variational functional. Full proof: [fourth-continuation.md](fourth-continuation.md); [real/signed cap](../work/sharper-phase-box-pressure.md); [fiber rigidity](../work/fiber-pressure-rigidity.md); [exact certificate](sharper-signed-certificate.json).

## Previous third signed result

The third continuation proves, on a specified closed box of four independent physical phases, \(2.03<V(\omega)<2.083543\) and the actual finite-rank signed bound
\[
|\mathcal I_N(\omega)|\le\exp\{N^2[V(\omega)-2\times10^{-9}]+187N+185\},\quad N\ge2.
\]
The complete source, SU factor, and contour remainder are retained. On the entire deep exceptional phase set, a separate Green-capacity argument gives the explicit positive decrement \(\exp[-50000e^{100}]\). The exact real-equilibrium density also follows from a Herglotz quadratic equation. Full proofs, verification, and limitations are in [the third report](signed-continuation.md). These results quantify cancellation but remain above the gravitational target; they do not improve the inherited complete coefficient benchmark.

## Second-continuation result

Let \(M_N(\lambda)\) be the joint phase-and-gauge integral of the absolute value of the full original SU integrand. For \(\alpha_A=(A,3,3,0)\), optimize its complete Cauchy cost at each finite rank:
\[
\mathcal U_N^M(\alpha_A)=\inf_{\lambda\in\mathcal C}
\left\{A\lambda_1+3\lambda_2+3\lambda_3+N^{-2}\log M_N(\lambda)\right\}.
\]
The strongest current conclusion is
\[
\boxed{\mathcal U_N^M(\alpha_A)\ge
\left(1-\frac{116}{N}\right)6.15327079
-\frac{138+\log N}{N}-\frac{4\log(4N+1)}{N^2},
\qquad A\ge4,\ N\ge116.}
\]
It holds uniformly over all physical interior radii, including arbitrary rank-dependent approaches to the convergence boundary. Thus \(\mathcal U_N^M(\alpha_A)>6.11\) for every \(N\ge20000\), and its large-rank lower limit is at least \(6.15327079\), strictly above the gravitational plateau \(\pi\sqrt{15}/2\).

On the explicit four-dimensional cube \(\|\alpha-(5,3,3,0)\|_\infty\le10^{-3}\), the same optimized modulus estimator exceeds the gravitational entropy by more than \(0.01778\), uniformly for all \(N\ge20000\). This strengthens the first batch's qualitative fixed-radius neighborhood. The [combined theorem](../work/adaptive-radius-window-obstruction.md) states the finite-rank, lattice-point, and original-window qualifications in full.

The second continuation supplied an unconditional real-equilibrium deficit bound and a centered covariance constraint for the complete imaginary force. The third continuation evaluates a full-source certificate on a four-dimensional phase box and includes the complete contour remainder, as recorded above. A useful target-crossing bound on the entire phase torus remains open.

All these obstruction bounds are **lower bounds on an upper estimator**. They are not lower bounds on the signed index, its coefficients, or its local-window entropy.

## First-batch foundation

The source's batch 65 introduced the complete common-eigenvalue-measure functional \(J(t)\) and a decreasing Toeplitz moment hierarchy \(U_M(t)\downarrow J(t)\). It left open whether evaluating that sharper envelope could settle the finite dressed benchmark.

This attempt proves that it cannot. At \(\alpha=(5,3,3,0)\),

\[
\boxed{
\inf_{0<t<1}\{-6\log t+J(t)\}
>6.15327079
>\widehat s_{\mathrm{dress}}(5,3,3,0)
=\frac{\pi\sqrt{15}}2.
}
\tag{1}
\]

The conclusion survives independent optimization of all transverse fugacity radii, selection of any single electric scalar boundary, and optimization over every fixed fugacity torus strictly inside the original convergence chamber. It applies to every \((A,3,3,0)\) with \(A\ge4\), where the source's exact gravitational plateau has the same value. The fixed-interior method's gap also persists on an open four-dimensional neighborhood of \((5,3,3,0)\).

Moreover, \(J(t)\) is the exact large-rank pressure of the original gauge-integrand total variation on these tori, with the complete scalar normalization and SU quotient included. The excess therefore cannot be repaired by sharpening the passage from finite-rank eigenvalues to a common probability measure.

Equation (1) is a **lower bound on an upper-bounding expression**. It gives no lower bound on the signed index or its coefficients and is not a counterexample to the entropy proposition.

## Baseline

The read-only source is the research unit at commit **fa83ee2114784bf15feb4deebdc192b9a7d71d37**, whose latest report records batch 65. The target repository already contains the same problem as **0081-n4-sym-index-dressed-entropy**; its statement and other attempts are untouched.

The source report records ordinary-core and high-density scalar-dressed equality regions, but no solution throughout the prescribed interior. Those earlier equality proofs are not re-certified in this attempt. Its strongest evaluated complete benchmark coefficient upper bound is \(8.133312\), while the fixed gravitational benchmark is \(6.0836680139604178\ldots\). The present work does not improve that coefficient upper bound.

The directly used inputs are the full physical scalar/SU factorization, the coefficient support and window transfer, the common-moment regulator limit, and the exact geometric plateau. Every input is pinned in [the source record](../source.md). The final fixed-interior theorem uses the exact original index directly and does not require the earlier scalar-numerator support or finite-head assembly results.

## Complete physical energy

Write the original four variables as \((x,u,v,p)\), with \(q=xuv/p\), and retain

\[
f=1-\frac{(1-x)(1-u)(1-v)}{(1-p)(1-q)}
=x+g,\qquad
g=(1-x)\frac{u+v-uv-p-q+pq}{(1-p)(1-q)}.
\]

On \(|x|=1\) and \(|u|=|v|=|p|=|q|=t\), all Adams modes are powers of one physical phase vector. For a probability measure \(\rho\) on the eigenvalue circle, let \(z_m=\int e^{im\phi}\,d\rho(\phi)\). Then

\[
\mathcal E_t(\theta,\rho)
=\sum_{m\ge1}\frac{\operatorname{Re}g_m}{m}|z_m|^2
-\sum_{m\ge1}\frac{1-\cos(m\theta_x)}m|z_m|^2,
\qquad
J(t)=\sup_{\theta,\rho}\mathcal E_t(\theta,\rho).
\tag{2}
\]

The regular source series is absolutely and uniformly convergent at each strict transverse radius. The negative scalar series is retained and may be infinite, giving energy \(-\infty\). No independent selection of phases or moments at separate modes is used.

The inherited complete-window estimate at the benchmark is

\[
s_+(\alpha):=
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}L_{N,\epsilon}(\alpha)
\le \inf_{0<t<1}\{-6\log t+J(t)\}.
\tag{3}
\]

## Finite-moment witness

Use the fixed nonnegative probability density

\[
d\rho(\phi)=\frac{|1+e^{i\phi}|^8}{140\pi}\,d\phi,
\qquad
(z_1,z_2,z_3,z_4)=
\left(\frac45,\frac25,\frac4{35},\frac1{70}\right),
\qquad z_m=0\quad(m>4).
\tag{4}
\]

All finite Toeplitz moment matrices are therefore positive semidefinite. Every mode after the fourth, including the negative scalar tail, vanishes exactly for this measure.

Along the permissible physical phase family

\[
c(t)=\frac{1-it}{1+it},\qquad
x=c(t)^2,\quad u=v=-it,\quad p=q=itc(t),
\tag{5}
\]

one has \(pq=xuv\). If \(a_m=\operatorname{Re}(f_m-1)\), its complete energy is

\[
E(t)=\frac{16}{25}a_1+\frac{2}{25}a_2
+\frac{16}{3675}a_3+\frac1{19600}a_4,
\qquad J(t)\ge E(t).
\tag{6}
\]

Set \(s=t^2\) and \(R(s)=E(\sqrt s)\). Direct exact polynomial algebra gives

\[
R(s)=\frac{N(s)}{(1-s)^2H_2(s)^2H_3(s)^2H_4(s)^2},
\]

where

\[
H_2=1+6s+s^2,\quad
H_3=1+5s+24s^2+5s^3+s^4,\quad
H_4=1+14s^2+s^4.
\]

Every nonconstant coefficient of \(N\) is strictly positive. For \(F(s)=-3\log s+R(s)\),

\[
F'(s)=
-\frac{P(s)}
{1225s(1-s)^3H_2(s)^3H_3(s)^3H_4(s)^3}.
\tag{7}
\]

The degree-33 polynomial \(P\) has positive coefficients in degrees 0 through 8 and negative coefficients in degrees 9 through 33. It has exactly one coefficient sign change. Since \(P(0)>0>P(1)\), Descartes' rule proves a unique positive root, lying in \((0,1)\). Equation (7) proves that this root is the unique global minimum.

The certificate proves

\[
\frac{2290655170101747}{10^{16}}
<s_*<
\frac{2290655170101748}{10^{16}},
\]

and the exact outward enclosures

\[
6.153270791320763295<F(s_*)<6.153270791320773699,
\]

\[
6.083668013960417845<
\frac{\pi\sqrt{15}}2<
6.083668013960417847.
\tag{8}
\]

Thus the gap exceeds \(0.06960\). The witness is deliberately simple; no claim is made that it attains \(J(t)\) or minimizes the full expression.

The full mode formula and derivative polynomial are in [the proof](../work/common-moment-obstruction.md). The [certificate program](../script/certificate.py) derives and checks the physical rational identities, the moment values, the derivative factorization, the sign pattern, the root bracket, and the logarithm and gravitational comparisons using only integer and rational arithmetic. There is no floating-point optimization or truncated Fourier tail in the proof.

## Exact total-variation pressure

For \(r_N=e^{-\tau/N^2}\), put \(x_N=r_Ne^{i\theta_x}\) and preserve \(q_N=x_Nuv/p\). The scalar-normalized original SU numerator is

\[
\mathscr P_N=
\left[\prod_{j=2}^N(1-x_N^j)\right]\mathcal I_{SU(N)}
=(x_N;x_N)_N\operatorname{PE}[-g_N]\mathcal I_{U(N)}.
\]

Let \(\mathcal T_N(t,\theta)\) be the absolute value of this full prefactor times the integral of the absolute value of its Weyl integrand. Then

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log\mathcal T_N(t,\theta)
=\sup_\rho\mathcal E_t(\theta,\rho),\qquad
\lim_{N\to\infty}\frac1{N^2}\log\sup_\theta\mathcal T_N(t,\theta)=J(t).
}
\tag{9}
\]

The new lower direction follows from an exact product-measure calculation. For a finite Fourier probability density \(w\), Jensen's inequality gives

\[
\begin{aligned}
\log\mathcal T_N\ge{}&
\log|(x_N;x_N)_N\operatorname{PE}[-g_N]|-\log N!\\
&+N(N-1)\sum_m\frac{\operatorname{Re}f_{m,N}-1}{m}|\widehat w_m|^2\\
&+N\operatorname{Re}\sum_{m\ge1}\frac{f_{m,N}}m-NH(w).
\end{aligned}
\tag{10}
\]

The diagonal source term, SU factor, scalar normalization, Weyl factor, and entropy have all been retained. Their lower cost is \(O(N\log N)\). Fejér convolution then exhausts every admissible probability measure while handling the scalar penalty by monotone convergence. The source's smoothed Vandermonde inequality and compact regulator limit give the matching upper direction. The order of limits is explicit: fix the trial density, take all integer ranks, then increase its Fourier degree.

The same proof applies whenever \(r_N\to1\) and \(-\log(1-r_N)=o(N)\). This concerns total variation, so equation (9) cannot be transferred to a signed-index lower bound. The complete proof is in [total-variation-pressure.md](../work/total-variation-pressure.md).

## Radial symmetry

Allow independent transverse logarithmic decays

\[
\beta_u,\beta_v,\beta_p>0,\qquad
\beta_q=\beta_u+\beta_v-\beta_p>0,
\]

and define \(J_{\mathrm{an}}(\beta)\) by the same complete energy with these four moduli. For fixed scalar phase and any measure of finite scalar penalty, the regular-source exponential is holomorphic on the associated logarithmically convex Reinhardt domain. The three-lines theorem makes its torus-maximum logarithm convex in \(\beta\). Subtracting the fixed scalar penalty and taking the remaining suprema preserves convexity.

The exchanges \(u\leftrightarrow v\) and \(p\leftrightarrow q\) act by commuting linear involutions. Their group average is

\[
(\beta_u,\beta_v,\beta_p)\longmapsto(b,b,b),
\qquad b=\frac{\beta_u+\beta_v}{2}.
\]

Both the full energy and the symmetric transverse charge cost are invariant. Hence

\[
J_{\mathrm{an}}(\beta)\ge J(e^{-b}),
\]

\[
\boxed{
\inf_\beta\{3(\beta_u+\beta_v)+J_{\mathrm{an}}(\beta)\}
=\inf_{0<t<1}\{-6\log t+J(t)\}.
}
\tag{11}
\]

Thus independent fugacity radii do not evade (1). If a different electric scalar is placed on the boundary, permuting the zero decay onto the largest charge preserves the energy and lowers the Cauchy cost. Therefore the conclusion covers every choice of a single electric scalar boundary at \((A,3,3,0)\), \(A\ge4\).

The companion note proves the corresponding complete original-window transfer, including scalar denominator convolution, in [radial-symmetry.md](../work/radial-symmetry.md).

## Full interior extension

Let all five logarithmic decays be strictly positive, with
\(\lambda_1+\lambda_2+\lambda_3=\lambda_p+\lambda_q\).
At these fixed radii define the complete phase-maximal Haar energy \(K(\lambda)\) using the regular source \(\sum_m\operatorname{Re}f_m|z_m|^2/m\) and the full negative Haar penalty \(-\sum_m|z_m|^2/m\). The same Jensen and Fejér argument identifies \(K\) with the exact total-variation pressure of the original SU integral.

Its logarithmic convexity and the two exchange symmetries reduce the complete benchmark radial optimization to

\[
\lambda=(a,b,b,a/2+b,a/2+b),\qquad a,b>0.
\]

Set \(s=e^{-a/2-b}\), \(t=e^{-b}\), so \(0<s<t<1\), and use

\[
c(s)=\frac{1-is}{1+is},\quad
u=v=-it,\quad p=q=is\,c(s),\quad
x=(s/t)^2c(s)^2.
\]

The same degree-four positive density now has an exact two-variable energy \(E(s,t)\). A new rational certificate proves on the entire triangle

\[
\boxed{2+t\partial_tE(s,t)\ge0.}
\tag{12}
\]

After clearing a positive denominator and substituting \(t=s+(1-s)v\), the numerator has a positive factor \(1-s\) times a polynomial of bidegree \((51,16)\). Its **884 exact tensor Bernstein coefficients consist of 847 positive and 37 zero values**. Both inverse basis transforms and the denominator sign are checked exactly.

For \(\alpha_A=(A,3,3,0)\), its complete Cauchy cost plus trial energy is

\[
F_A(s,t)=-2A\log s+(2A-6)\log t+E(s,t).
\]

Equation (12) gives \(t\partial_tF_A\ge2A-8\ge0\) for every \(A\ge4\). Hence

\[
F_A(s,t)\ge F_A(s,s)=-6\log s+E(s,s),
\]

which is precisely the previously certified boundary witness. Consequently

\[
\boxed{
\inf_{\lambda\ \mathrm{interior}}
\{A\lambda_1+3\lambda_2+3\lambda_3+K(\lambda)\}
>6.15327079,\qquad A\ge4.
}
\tag{13}
\]

This proves a floor for the full optimized expression; it does not assert that the unknown optimal interior modulus pressure equals the optimal boundary pressure.

For general \(\alpha\in\mathscr D\), this optimized fixed-interior expression is finite, nonnegative, and concave in \(\alpha\), hence continuous. The source proves continuity of the gravitational entropy. Their strict gap therefore persists on some four-dimensional neighborhood of \((5,3,3,0)\), with gap exceeding \(0.03480\). The first batch claimed no quantitative radius; the finite-rank explicit cube below is the new continuation result.

The [full proof](../work/interior-radius-obstruction.md), [certificate program](../script/interior_certificate.py), and [exact output](interior-certificate.json) preserve the argument. This extension was checked specifically for the Adams derivative factor, positive denominator, triangle substitution, and exact Bernstein basis conversion.

## Uniform control of moving radii

The first batch left a real gap: a term that is lower order for a fixed fugacity radius need not remain lower order if the radius approaches a singular boundary with \(N\). This continuation controls that term uniformly before taking the limit.

For the adapted phase family and the same finite Fourier density, let
\[
H(s,t)=\operatorname{Re}\sum_{m\ge1}\frac{f_m}{m},\qquad
V_N(s,t)=\int_{SU(N)}|F_N(s,t,U)|\,dU.
\]
The exact full-SU Jensen formula is
\[
\log V_N\ge N(N-1)E+(N-1)H-\log N!-N\mathcal H(w).
\tag{14}
\]
The full diagonal source and SU subtraction are present. The new ingredient is
\[
H(s,t)\ge-\log2-\frac{23s}{(1-s)^2}
\ge-116-115\max\{E(s,t),0\}.
\tag{15}
\]
The first inequality uses the exact cancellation of the real plethystic logarithm of \(2u-u^2\) at \(u=-it\), followed by a complete-source geometric tail estimate. For \(s\ge1/2\), the second uses the elementary estimate
\[
E(s,t)\ge\frac1{5(1-s)^2}-1.
\]
The energy and the one-body loss are allowed to diverge; equation (15) compares their magnitudes instead of assuming either is uniformly bounded.

Since the charge cost is nonnegative, both \(E\) and \(E_+\) are at most \(F_A=C_A+E\). Substitution in (14), using \(\mathcal H(w)<2\), \(\log N!\le N\log N\), and the inherited floor \(F_A\ge m_0=6.15327079\), proves
\[
C_A+N^{-2}\log V_N\ge
\left(1-\frac{116}{N}\right)m_0-\frac{118+\log N}{N},
\qquad N\ge116.
\tag{16}
\]
Every inequality holds for every \(0<s<t<1\). Exponential and faster boundary approaches therefore satisfy the same estimate. The full proof is in [uniform-rank-radius-obstruction.md](../work/uniform-rank-radius-obstruction.md).

## Finite-rank phase averaging

Write \(T_N\) for the phase supremum of the gauge total variation and \(M_N\) for its phase mean. Banach-valued three-lines interpolation proves that \(\log T_N\) and \(\log M_N\) are convex at every finite rank. The original integrand's vacuum grading gives \(1\le M_N\le T_N\), and both norms decrease along positive physical decay increments. The two physical exchange symmetries consequently reduce the radial optimization to \((a,b,b,a/2+b,a/2+b)\) before any large-rank limit. Equation (16) thus applies to the infimum of the phase-supremum estimator over all physical radii.

The new uniform phase comparison is
\[
\boxed{T_N(\lambda+\tau\omega)
\le\coth(\tau/4)^4 M_N(\lambda),
\qquad\omega=(2,2,2,3,3).}
\tag{17}
\]
Four annular Cauchy representations prove (17). A logarithmic half-width \(\tau/2\) around the shifted torus keeps all sixteen corner tori within positive physical decay increments of \(\lambda\); even the dependent \(q\) increment is at least \(\tau\). Hence the constant is independent of \(N\) and the original distance to a convergence face.

At \(A=4\), the shift \(\tau=1/N\) costs \(20/N\). The Cauchy cost increases with \(A\), so for every \(A\ge4\),
\[
\mathcal U_N^M(\alpha_A)\ge
\left(1-\frac{116}{N}\right)m_0
-\frac{138+\log N}{N}
-\frac{4\log(4N+1)}{N^2}.
\tag{18}
\]
At \(N=20000\), its certified conservative lower value is \(6.110181699418>6.11\), and the error decreases thereafter. This applies to the joint phase-and-gauge modulus in the actual Cauchy integral, not merely to a separately maximized phase envelope. The detailed finite-rank proof, including an optional coercivity statement, is in [finite-rank-total-variation.md](../work/finite-rank-total-variation.md).

## Explicit charge neighborhood

For arbitrary \(\alpha\in\mathscr D\), the finite-rank optimized estimator \(\mathcal U_N^M(\alpha)\) is finite, nonnegative, and concave. The sup-norm cube of radius one around \(\alpha_0=(5,3,3,0)\) lies inside \(\mathscr D\). Concavity therefore gives
\[
\mathcal U_N^M(\alpha_0+h)\ge
(1-\|h\|_\infty)\mathcal U_N^M(\alpha_0)
\quad(\|h\|_\infty\le1).
\]
The source's exact global geometric supporting plane is
\[
\widehat s_{\mathrm{dress}}(\alpha)\le
\frac{\pi}{\sqrt{15}}(\alpha_2+\alpha_3+\alpha_4+3/2).
\]
Thus, throughout \(\|\alpha-\alpha_0\|_\infty\le10^{-3}\) and for every \(N\ge20000\),
\[
\mathcal U_N^M(\alpha)>6.10389,
\qquad
\widehat s_{\mathrm{dress}}(\alpha)<6.086101481167,
\]
\[
\boxed{\mathcal U_N^M(\alpha)-\widehat s_{\mathrm{dress}}(\alpha)>0.01778.}
\tag{19}
\]
For literal original coefficients the charges are \(\alpha=a/N^2\); every such lattice point in the cube satisfies (19), including rank-dependent choices. Direct common-radius window estimates add a nonnegative supremum of charge costs, and a polynomial lattice count cannot remove the exponential floor. These statements still concern the modulus estimator, not the actual coefficient values. The [combined proof](../work/adaptive-radius-window-obstruction.md) records the exact scope.

## Quantitative residual for the signed contour

The source's batch 58 constructs an admissible small complex displacement of the original gauge cycle and proves a signed upper estimate of the form
\[
\limsup_NN^{-2}\log|\mathcal I_N|
\le\sup_\rho\{E(\rho)-\epsilon L(\rho)\}+\epsilon^2C(\epsilon).
\tag{20}
\]
The present continuation improves the finite variational part; its contour hypotheses, scalar accounting, and remainder remain inherited inputs.

At a fixed strict physical source, write \(f_m=A_m+ib_m\), set \(\mathcal A_1=\sum_m m|A_m|\), and let \(z_m\) be the moments of a genuine circle probability measure. Define
\[
E=\sum_m\frac{A_m-1}{m}|z_m|^2,\quad V=\sup_\rho E(\rho),
\]
\[
B_n=z_n+\sum_{k=1}^{n-1}z_kz_{n-k},\qquad
C_{n,m}=z_mz_{n-m}-\overline{z_m}z_{n+m},
\]
\[
R_n=B_n-\sum_m A_mC_{n,m},\qquad
D_n=\sum_m b_mC_{n,m}.
\]
Actual circle transports give the loop equation \(R_n=0\) at a real-energy maximizer. More usefully, a bounded second derivative along those transports yields the unconditional deficit
\[
\boxed{V-E(\rho)\ge\frac{|R_1|^2}{8(1+\mathcal A_1)}.}
\tag{21}
\]
It holds for every measure of finite logarithmic energy. The Haar collision singularity cancels in the pair difference before integration, so neither a smooth density nor an assumed saddle is required. The proof also gives an explicit piecewise quadratic/linear deficit for every higher residual.

The complete imaginary force \(v_\rho\) has zero mean and satisfies \(\int e^{in\theta}v_\rho\,d\rho=-iD_n\). With \(L=\int v_\rho^2d\rho\), its centered covariance therefore obeys
\[
\begin{pmatrix}G&-id\\id^*&L\end{pmatrix}\succeq0,
\quad G_{jk}=z_{n_j-n_k}-z_{n_j}\overline{z_{n_k}},
\quad d_j=D_{n_j}.
\tag{22}
\]
In particular, \(L\ge|D_1|^2/(1-|z_1|^2)\). This retains correlations and cancellations between all imaginary source modes.

For a certified real-energy cap \(U\ge V\) and a threshold \(a\ge0\), one may now minimize the sum of a justified real-energy deficit and \(\epsilon\) times the force-square lower bound over the high-energy moment set. If a lower certificate is \(\delta\), then
\[
\sup_\rho(E-\epsilon L)\le\max\{a,U-\delta\}.
\tag{23}
\]
The note supplies finite Toeplitz and centered Gram conditions, exact source-tail uncertainty disks, and the corresponding semialgebraic objective. Multiple real residual deficits combine by their maximum, not their sum. A pure first-mode example illustrates strict positivity, while the physical application retains the complete bath.

At the end of the second continuation, the [full residual proof](../work/transport-residual-signed-bound.md) had no evaluated physical certificate. The third report now gives a certified high-energy debit on a four-phase box. In particular, it does not bypass the source's batch-61 obstruction to a single global-curvature constant. A useful signed bound must still include the actual contour remainder or a separately certified directional/terminal-energy improvement, and must cover the physical phases needed by the coefficient integral. No gravity crossing is claimed from (21)--(23) alone.

## Consequence

The following distinctions are essential:

| Quantity | Established statement | What remains unproved |
| --- | --- | --- |
| Fixed gravitational comparison | \(\widehat s_{\mathrm{dress}}(A,3,3,0)=\pi\sqrt{15}/2\), \(A\ge4\), inherited from the source's global geometry proof | Universal equality with the exact signed coefficients |
| Common-moment variational envelope | Its optimized value exceeds \(6.15327079\) | Its exact numerical optimum |
| Original gauge total variation | Its fixed-radius pressure is exactly \(J\) | The pressure of the signed gauge integral |
| Anisotropic single-boundary extension | Its optimized benchmark value equals the balanced expression | Bounds on other contour classes |
| Fully interior fugacity optimization | Uniform finite-rank control of all radius sequences, including arbitrarily fast boundary approaches | Bounds on deformed gauge cycles or a separately normalized coefficient transfer |
| Joint phase-and-gauge total variation | Same optimized large-rank limits as the phase supremum; explicit rank threshold and four-dimensional neighborhood | Cancellation before either absolute-value step |
| Signed contour variational problem | Exact residual and force constraints; evaluated four-phase-box debit with complete contour remainder; explicit positive decrement throughout the deep exceptional set | A useful complete target-crossing upper bound on the whole physical phase torus |
| Original coefficient window | The previously established upper transfer remains valid | A matching upper or lower rate at this benchmark |

Increasing the hierarchy order or evaluating its global phase grid more accurately cannot close the comparison at this benchmark. The obstruction is present for an actual nonnegative degree-four density, persists under arbitrary rank-dependent radius optimization, and applies to the actual joint phase-and-gauge modulus integral.

The remaining objective requires control of the signed gauge integral or exact coefficient assembly. The third continuation certifies the residual mechanism on a concrete full-source energy band and phase box. The next useful step is a stronger multimode or directional contour certificate near the gravitational target, with the appropriate phase-domain coverage and complete remainder. Separate boundary normalizations and coefficient-transfer constructions still require their own analysis; the theorem does cover their radius sequences whenever the estimator remains the original full-integrand modulus defined in the combined theorem.

## First-two-continuation reproduction

The three additional programs and their new outputs are listed in [the third report](signed-continuation.md).

From the attempt directory:

~~~sh
UV_CACHE_DIR=/tmp/n4-uv-cache uv run --no-project python script/certificate.py --output output/certificate.json
UV_CACHE_DIR=/tmp/n4-uv-cache uv run --no-project python script/interior_certificate.py --output output/interior-certificate.json
UV_CACHE_DIR=/tmp/n4-uv-cache uv run --no-project python script/uniform_radius_certificate.py --output output/uniform-radius-certificate.json
~~~

All three saved outputs report PASS. The first two are inherited unchanged from the first published batch. This continuation ran the third script, which checks the new first-mode derivative identity, absorption constants, rank threshold, and exact outward neighborhood comparison. It explicitly records the inherited floor and the hash of its prior certificate; it does not pretend to re-prove that input by reading its output.

The scripts use only Python's standard library, exact fractions, and Gaussian integers. Their assertions constitute finite arithmetic certificates; analytical positivity, compactness, Jensen, three-lines, annular Cauchy, transport differentiation, and covariance arguments are written in the linked proofs. Targeted internal cross-review checked the new uniform-rank absorption, the annular bridge, the charge-domain and concavity argument, and the finite-rank constants. This is not an external peer-review claim.

No exhaustive re-test of the source's other 65 batches was performed. Checks were confined to the new algebraic certificate and the hypotheses used by the new argument.

