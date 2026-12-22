# Exact gauge total-variation pressure at the scalar boundary

Date: 2026-10-27. This note identifies the common-moment variational value with the exponential rate of the complete original gauge-integrand total variation, with the scalar regulator approaching its boundary at the prescribed rate. It supplies no lower bound on the signed index.

## Definition

Fix a balanced transverse radius \(0<t<1\), four physical phases \(\theta=(\theta_x,\theta_u,\theta_v,\theta_p)\), and \(\tau>0\). Set
\[
r_N=e^{-\tau/N^2},\quad x_N=r_Ne^{i\theta_x},\quad
u=te^{i\theta_u},\quad v=te^{i\theta_v},\quad p=te^{i\theta_p},\quad
q_N=x_Nuv/p.
\]
Thus \(|q_N|=r_Nt<1\), and every finite-rank integral remains in its defining chamber. All Adams modes preserve this physical relation. Write
\[
f=1-\frac{(1-x)(1-u)(1-v)}{(1-p)(1-q)}=x+g,
\qquad
g=(1-x)\frac{u+v-uv-p-q+pq}{(1-p)(1-q)}.
\]
Let \(d\lambda(\phi)=d\phi/(2\pi)\), \(z_j=e^{i\phi_j}\), and \(p_m(z)=\sum_{j=1}^Nz_j^m\). The scalar-normalized SU numerator has the exact representation
\[
\mathscr P_N=(x_N;x_N)_N\operatorname{PE}[-g_N]\,
\frac1{N!}\int_{\mathbb T^N}|\Delta(z)|^2
\exp\!\left(\sum_{m\ge1}\frac{f_{m,N}}m|p_m(z)|^2\right)d\lambda^N.
\tag{1}
\]
This is the U(N) Weyl representation of a center-invariant integrand with the full SU factor outside. Define its total variation before the gauge integration by
\[
\mathcal T_N(t,\theta)
=\frac{|(x_N;x_N)_N\operatorname{PE}[-g_N]|}{N!}
\int_{\mathbb T^N}|\Delta(z)|^2
\exp\!\left(\sum_{m\ge1}\frac{\operatorname{Re}f_{m,N}}m|p_m(z)|^2\right)d\lambda^N.
\tag{2}
\]
The integrand is positive, and \(|\mathscr P_N|\le\mathcal T_N\). The value in (2) is not a coefficient norm and is not a signed index lower bound.

At the boundary \(r=1\), for a probability measure \(\rho\) with moments \(z_m(\rho)=\int e^{im\phi}d\rho(\phi)\), put
\[
\mathcal E_t(\theta,\rho)
=\sum_{m\ge1}\frac{\operatorname{Re}g_m}{m}|z_m(\rho)|^2
-\sum_{m\ge1}\frac{1-\cos(m\theta_x)}m|z_m(\rho)|^2,
\qquad J_\theta(t)=\sup_\rho\mathcal E_t(\theta,\rho).
\tag{3}
\]
The second series is retained with its actual sign and is allowed to diverge to give energy \(-\infty\). The regular series is uniformly absolutely convergent. The joint value is \(J(t)=\sup_\theta J_\theta(t)\).

## Theorem

For every fixed \(0<t<1\), \(\tau>0\), and physical phase \(\theta\),
\[
\boxed{\lim_{N\to\infty}\frac{\log\mathcal T_N(t,\theta)}{N^2}=J_\theta(t).}
\tag{4}
\]
Moreover, through the complete integer-rank sequence,
\[
\boxed{\lim_{N\to\infty}\frac1{N^2}\log\sup_{\theta\in\mathbb T^4}\mathcal T_N(t,\theta)=J(t).}
\tag{5}
\]
The same proof allows any scalar regulator satisfying \(r_N\to1\) and \(-\log(1-r_N)=o(N)\): the terms used below are \(O(N\log N)+O(N|\log(1-r_N)|)+o(N^2)\).

No phase optimization is performed independently at different modes. Both sides retain one common eigenvalue measure and the original four physical phases. The theorem identifies the common-moment bound as the exact pressure of taking the absolute value before the gauge integral at these radii.

## Finite-rank lower bound

Let \(w\ge0\) be a nonzero trigonometric-polynomial probability density relative to \(\lambda\), of Fourier degree \(K\). Its moments \(z_m\) vanish for \(m>K\). Its relative entropy
\[
H(w)=\int w\log w\,d\lambda
\]
is finite. Zeros of the density have zero Lebesgue measure; in particular the change from \(\lambda^N\) to the product law \(w^{\otimes N}\lambda^N\) is valid almost everywhere. Logarithmic pair collisions remain integrable against this bounded density.

Define the finite sum
\[
E_{N}(\theta,w)=\sum_{m=1}^K\frac{\operatorname{Re}f_{m,N}-1}{m}|z_m|^2.
\tag{6}
\]
Under the product law, the elementary identities
\[
\mathbb E|p_m|^2=N+N(N-1)|z_m|^2,
\qquad
\mathbb E\log|\Delta|^2=-N(N-1)\sum_{m=1}^K\frac{|z_m|^2}{m}
\tag{7}
\]
hold exactly. The latter follows by integrating the log-chord Fourier series against the bounded pair density; since that pair density has finite Fourier degree, it also follows directly by Abel regularization and dominated convergence for the integrable logarithm.

Apply Jensen's inequality after changing measure to the product law. The full source series is absolutely convergent at each \(r_N<1\), so expectations and its summation may be exchanged. This gives the exact finite-rank estimate
\[
\begin{aligned}
\log\mathcal T_N(t,\theta)\ge{}&
\log|(x_N;x_N)_N\operatorname{PE}[-g_N]|-\log N!\\
&+N(N-1)E_N(\theta,w)
+N\operatorname{Re}\sum_{m\ge1}\frac{f_{m,N}}m
-NH(w).
\end{aligned}
\tag{8}
\]
This formula keeps the diagonal self-interaction term, the full scalar product, the SU factor, the Weyl normalization, and the relative entropy. None is hidden in a formal saddle approximation.

For explicit control, define the finite radius-dependent constant
\[
G(t)=\sum_{m\ge1}\frac{2\overline h(t^m)}m,
\qquad \overline h(s)=\frac{4s+2s^2}{(1-s)^2}.
\]
The original source obeys \(\sum_m|g_{m,N}|/m\le G(t)\), uniformly in \(N\) and every physical phase. Consequently
\[
\begin{gathered}
\log|(x_N;x_N)_N|\ge N\log(1-r_N),\qquad
\log|\operatorname{PE}[-g_N]|\ge-G(t),\\
\operatorname{Re}\sum_{m\ge1}\frac{f_{m,N}}m
=-\log|1-x_N|+\operatorname{Re}\sum_{m\ge1}\frac{g_{m,N}}m
\ge-\log2-G(t).
\end{gathered}
\]
Thus (8) implies
\[
\begin{aligned}
\log\mathcal T_N(t,\theta)\ge{}&N(N-1)E_N(\theta,w)
-\log N!+N\log(1-r_N)\\
&-N[H(w)+\log2+G(t)]-G(t).
\end{aligned}
\tag{9}
\]
At \(r_N=e^{-\tau/N^2}\), every error on the right is \(O_{t,\tau,w}(N\log(N+1))\). The finite sum (6) converges to \(\mathcal E_t(\theta,w\lambda)\). Hence
\[
\liminf_{N\to\infty}N^{-2}\log\mathcal T_N(t,\theta)
\ge\mathcal E_t(\theta,w\lambda).
\tag{10}
\]
In particular, this lower transfer applies immediately to a finite raised-cosine witness: no omitted Fourier tail is introduced by that density.

## Exhaustion by finite densities

For any probability measure \(\rho\), let \(\rho_K=\rho*F_K\), with the normalized Fejer kernel of degree \(K\). This is a nonnegative trigonometric-polynomial probability density, with moments
\[
z_m(\rho_K)=\left(1-\frac{|m|}{K+1}\right)_+z_m(\rho).
\tag{11}
\]
The complete regular part of (3) converges by dominated convergence. For each fixed \(m\), the square of the factor in (11) increases to one. Monotone convergence therefore applies to the nonnegative scalar penalty, including the possibility of divergence. Thus
\[
\mathcal E_t(\theta,\rho_K)\longrightarrow\mathcal E_t(\theta,\rho).
\tag{12}
\]
It follows that taking the supremum in (10) over finite trigonometric densities gives the full \(J_\theta(t)\). The density degree is fixed before taking \(N\to\infty\), so its entropy cost does not scale with rank.

## Upper bound and equality

The Poisson-smoothed Vandermonde bound used in the source's common-moment hierarchy applies to the absolute integral itself. With \(E_N^{\rm pair}=N(N-1)/2\), it gives
\[
\mathcal T_N(t,\theta)
\le\frac{2^Ne^{G(t)}}{N!\,r_N^{E_N^{\rm pair}}(1-r_N)^N}
\exp[N^2J_{r_N,\theta}(t)],
\tag{13}
\]
where
\[
J_{r,\theta}(t)=\sup_\rho\left\{
\sum_{m\ge1}\frac{\operatorname{Re}g_{m,r}}m|z_m|^2
-\sum_{m\ge1}\frac{r^m(1-\cos(m\theta_x))}m|z_m|^2\right\}.
\]
For fixed phase, the compact decreasing-maxima argument of the hierarchy gives \(J_{r,\theta}(t)\to J_\theta(t)\). The same argument on the joint compact phase-and-measure space gives \(\sup_\theta J_{r,\theta}(t)\to J(t)\). The regular source converges uniformly in its absolutely summed norm; the negative scalar tail is handled by monotone compact maxima, not by an invalid assertion of uniform convergence.

The prefactor in (13) has logarithm \(O_{t,\tau}(N\log(N+1))\). Combining (10)--(13) proves (4). For (5), (13) supplies the uniform upper direction, while (4) at any fixed phase supplies the lower direction after taking a supremum over phases. This does not interchange an uncontrolled rank limit with a phase supremum.

## Scope

The established coefficient-window upper transfer uses \(J(t)\), and this theorem shows that no exponentially sharper estimate of the unchanged total variation in (2) can replace it. A uniform lower obstruction for \(-6\log t+J(t)\) is therefore an obstruction to taking the modulus before gauge integration on these scalar-boundary tori. Cancellation in the complete gauge integral, another contour, or a coefficient method retaining its phase remains possible. In particular, (4)--(5) provide no lower bound on \(|\mathcal I_{SU(N)}|\), \(|c_N(a)|\), or the requested coefficient-window entropy.

## Source

The exact scalar/SU factorization and smoothed Haar inequality are taken from [the physical Haar transfer](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-haar-physical-coefficient-transfer-63.md); the boundary variational definition and compact regulator-limit argument are taken from [the common-moment hierarchy](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-common-moment-hierarchy-65.md), both in the source unit at commit `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. The product-measure lower estimate, Fejer exhaustion, and resulting equalities (4)--(5) are the new derivation in this note.

## Fixed interior radius

The same reasoning gives an exact pressure statement for every fixed physical fugacity torus strictly inside the convergence chamber. Let all five logarithmic decays be positive and satisfy
\(\lambda_1+\lambda_2+\lambda_3=\lambda_p+\lambda_q\). Define the complete original SU total variation by

\[
\mathcal V_N(\lambda,\theta)
=\int_{SU(N)}dU\,
\exp\left\{\sum_{m\ge1}\frac{\operatorname{Re}f_m}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)\right\}.
\]

The integrand is center invariant, so its normalized SU integral equals its U integral. At a fixed torus the SU subtraction has rank-independent logarithm. The regular source series is absolutely summable. Set

\[
\mathcal K_{\lambda,\theta}(\rho)
=\sum_{m\ge1}\frac{\operatorname{Re}f_m}{m}|\widehat\rho_m|^2
-\sum_{m\ge1}\frac{|\widehat\rho_m|^2}{m},
\qquad
K(\lambda)=\sup_{\theta,\rho}\mathcal K_{\lambda,\theta}(\rho).
\]

The negative Haar series may diverge, giving energy \(-\infty\). Product-measure Jensen gives the lower direction exactly as in (8): the diagonal term is now \(O(N)\), with no scalar singularity. Fejér convolution exhausts every finite-energy measure.

For the upper direction apply the same Vandermonde smoothing at an auxiliary radius \(h_N=e^{-\tau/N^2}\), without changing the physical fugacity radii. The resulting functional is
\(\sum_m(\operatorname{Re}f_m-h_N^m)|z_m|^2/m\).
The regular source stays fixed and absolutely summable, while the smoothed negative Haar penalty increases to the full one. Compact decreasing maxima give its limiting supremum \(K(\lambda)\), including the physical phase supremum. All prefactors cost \(O(N\log N)\). Thus

\[
\boxed{
\lim_{N\to\infty}N^{-2}\log\sup_\theta\mathcal V_N(\lambda,\theta)=K(\lambda).
}
\]

The fixed-phase analogue also holds. This supplies the exact total-variation interpretation used by [the full interior obstruction](interior-radius-obstruction.md).

For the original coefficient window, ordinary four-variable annular Cauchy extraction directly gives

\[
s_+(\alpha)\le
\inf_{\lambda}
\{\alpha_1\lambda_1+\alpha_2\lambda_2+\alpha_3\lambda_3
+\alpha_4\lambda_p+K(\lambda)\}.
\]

The \(-1\) SU term has been kept in \(\mathcal V_N\); the number of coefficients is polynomial and the window error vanishes in the prescribed order of limits. This fixed-interior transfer uses the original exact index directly and does not need the source's scalar-numerator support theorem. The radius is fixed before the rank limit; no uniform statement for arbitrary rank-dependent fugacity radii is asserted.


