# Research report

Date: 2026-10-27 (Asia/Shanghai). Status: **four new analytic results and two exact arithmetic certificates completed; the original proposition remains unresolved**. The derivations are available for separate independent review.

## Result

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

For general \(\alpha\in\mathscr D\), this optimized fixed-interior expression is finite, nonnegative, and concave in \(\alpha\), hence continuous. The source proves continuity of the gravitational entropy. Their strict gap therefore persists on some four-dimensional neighborhood of \((5,3,3,0)\), with gap exceeding \(0.03480\). No quantitative radius for this neighborhood is claimed.

The [full proof](../work/interior-radius-obstruction.md), [certificate program](../script/interior_certificate.py), and [exact output](interior-certificate.json) preserve the argument. This extension was checked specifically for the Adams derivative factor, positive denominator, triangle substitution, and exact Bernstein basis conversion.

## Consequence

The following distinctions are essential:

| Quantity | Established statement | What remains unproved |
| --- | --- | --- |
| Fixed gravitational comparison | \(\widehat s_{\mathrm{dress}}(A,3,3,0)=\pi\sqrt{15}/2\), \(A\ge4\), inherited from the source's global geometry proof | Universal equality with the exact signed coefficients |
| Common-moment variational envelope | Its optimized value exceeds \(6.15327079\) | Its exact numerical optimum |
| Original gauge total variation | Its fixed-radius pressure is exactly \(J\) | The pressure of the signed gauge integral |
| Anisotropic single-boundary extension | Its optimized benchmark value equals the balanced expression | Bounds on other contour classes |
| Fully interior fugacity optimization | Every fixed physical radius has the same certified lower floor after its full charge cost; the method gap extends to an open neighborhood | Uniform control of arbitrary rank-dependent radii or deformed gauge cycles |
| Original coefficient window | The previously established upper transfer remains valid | A matching upper or lower rate at this benchmark |

Increasing the hierarchy order or evaluating its global phase grid more accurately cannot close the comparison at this benchmark. The obstruction is present for an actual nonnegative degree-four density, persists under optimization over all fixed interior physical radii, and is attained as a lower rate of the actual modulus integral.

The remaining objective requires a mechanism that keeps the signed gauge integral or exact coefficient assembly under control. A useful continuation should quantify cancellation, construct an admissible deformed gauge contour with a smaller complete variation, or obtain a coefficient estimate that does not pay this modulus pressure. Arbitrary rank-dependent radii and separate two-boundary transfer schemes lack a uniform exclusion theorem in this batch.

## Reproduction

From the attempt directory:

~~~sh
UV_CACHE_DIR=/tmp/n4-uv-cache uv run --no-project python script/certificate.py --output output/certificate.json
UV_CACHE_DIR=/tmp/n4-uv-cache uv run --no-project python script/interior_certificate.py --output output/interior-certificate.json
~~~

Both saved outputs report PASS. The scripts use only Python's standard library, exact fractions, and Gaussian integers. Their assertions constitute the finite arithmetic certificates; the analytical positivity, compactness, Jensen, and three-lines steps are written in the linked proofs.

No exhaustive re-test of the source's other 65 batches was performed. Checks were confined to the new algebraic certificate and the hypotheses used by the new argument.

