# Exact scalar heat filter of the signed SU(N) index

Date: 2026-10-28. Ninth continuation. This note realizes the mixed localized norm directly through the original holomorphic index on a strict torus. It also identifies what is lost by taking a modulus before the new scalar Fourier integral. No matrix-integral coefficient or source mode is replaced by its absolute value in the exact identities.

## Strict-torus formula

Use n=N², τ>0, u∈R and λ∈K⊥ from [the coefficient bridge](scalar-gaussian-coefficient-bridge.md). For any b>0, let β=(b,λ)∈K and abbreviate
\[
 I_{N,\beta}(\theta)=\mathcal I_N(e^{-\beta+i\theta}),\qquad
 \theta\in\mathbb T^4.
\]
The four coordinates remain (x₁,x₂,x₃,p), and q=x₁x₂x₃/p throughout. Define the filtered amplitude
\[
 \mathcal J_{N,\tau,u,\lambda}(\theta)
 =\sum_a c_N(a)e^{-\lambda\cdot a_\perp}
       e^{-\tau(a_1-nu)^2/n} e^{ia\cdot\theta}.
 \tag{1}
\]
Its series is absolutely convergent. In fact, compare with the original absolute coefficient sum on β and use
\[
 \sup_{k\in\mathbb R}\{bk-\tau(k-nu)^2/n\}
 =nbu+\frac{nb^2}{4\tau}.
\]

**Exact identity.** With normalized angular Haar measure on T⁴,
\[
 \boxed{\begin{split}
 \mathcal J_{N,\tau,u,\lambda}(\theta)
 ={}&e^{nbu+nb^2/(4\tau)}\sqrt{\frac{n}{4\pi\tau}}\,
 \int_{\mathbb R}e^{-ny^2/(4\tau)}
 e^{-in(u+b/(2\tau))y}\,
 I_{N,\beta}(\theta+ye_1)\,dy,\\
 \|\mathcal J_{N,\tau,u,\lambda}\|_2^2
 ={}&Z_{N,\tau}(u,\lambda).
 \end{split}}
 \tag{2}
\]
The first equality is scalar Gaussian Fourier inversion; the second is Parseval. To check the normalization, a Fourier coefficient a acquires
\[
 e^{nbu+nb^2/(4\tau)}e^{-ba_1}
 \exp\left[-\frac{\tau}{n}
      \left(a_1-nu-\frac{nb}{2\tau}\right)^2\right]
 =e^{-\tau(a_1-nu)^2/n}.
 \tag{3}
\]
There is no rounding of nu and no assumption that it is integral. The real-line kernel is not required to be periodic; only I_{N,β} is periodic. Absolute convergence on the strict torus and integrability of the Gaussian justify termwise integration. Fubini also permits the original finite-rank gauge integral to remain inside (2).

In particular the entire right side of (2), including its exponentially large scalar factor, is exactly independent of b>0. This is not a boundary limit at x₁=1. Varying b remains an analytic freedom, but rank-uniform estimates when b tends to a chamber face require a separate proof.

## Exact autocorrelation representation

Define a one-variable autocorrelation of the **fully integrated** index by
\[
 \mathcal A_{N,\beta}(y)=\int_{\mathbb T^4}
 I_{N,\beta}(\theta+ye_1)\overline{I_{N,\beta}(\theta)}\,d\theta
 =\sum_a|c_N(a)|^2e^{-2\beta\cdot a}e^{ia_1y}.
\]
The same Fourier calculation with twice the Gaussian strength gives
\[
 \boxed{\begin{split}
 Z_{N,\tau}(u,\lambda)
 ={}&e^{2nbu+nb^2/(2\tau)}\sqrt{\frac{n}{8\pi\tau}}\,
 \int_{\mathbb R}e^{-ny^2/(8\tau)}
 e^{-in(u+b/(2\tau))y}\mathcal A_{N,\beta}(y)\,dy.
 \end{split}}
 \tag{4}
\]
This is an exact representation for the positive number Z, not a pointwise-positive representation of its integrand. The autocorrelation is positive definite as a function of y, but is not generally real or nonnegative at each y. If its two indices are expanded into gauge integrals, their gauge variables remain independent; the common four-phase integral matches original charge labels and does not identify eigenvalue configurations.

Equations (2) and (4) preserve the complete original SU factor. There is no substitution of a U(N) index with its decoupled abelian factor removed or an unsigned cohomology partition function.

## The exact loss under an early modulus

The real Gaussian in (2) has normalized integral one. Translation is an L² isometry on the four-torus. Minkowski's inequality therefore gives the exact finite-rank upper bound
\[
 \boxed{G_{N,\tau}(u,\lambda)
 \le F_N(b,\lambda)+bu+\frac{b^2}{4\tau},}
 \tag{5}
\]
where
\[
 F_N(\beta)=\frac1{2n}\log\int_{\mathbb T^4}|I_{N,\beta}|^2d\theta
\]
is the inherited strict canonical squared-norm pressure. Equation (5) also follows immediately by completing the square coefficientwise. It has no lower-bound counterpart from this argument.

For example, inserting the eighth continuation's exact graph-pressure upper estimate gives only
\[
 \limsup_NG_{N,\tau}(u,\lambda)
 \le bu+\frac{b^2}{4\tau}
   +\sup_\omega\inf_{0\le\eta\le\eta_0}V_{(b,\lambda),\omega,\eta},
 \tag{6}
\]
with the inherited strict tube restriction. The rank-linear constants vanish after division by n. This is a valid analytic upper criterion, but it is still an absolute-value estimate. In particular, the matching total-variation limit proved in batch eight cannot be used as the lower norm bound in the new tangent criterion.

The scalar oscillatory factor in (2) or (4) carries the localization information. Discarding it via (5) reduces the present calculation to ordinary canonical data plus the displayed elementary cost. Thus merely relabeling a total-variation pressure as a localized pressure would not establish the original coefficient result.

## An exact one-dimensional heat equation

At fixed λ, introduce t>0 and
\[
 R_N(t,u;\lambda)=1+\sqrt{\frac{n}{\pi t}}
 \sum_a|c_N(a)|^2e^{-2\lambda\cdot a_\perp}
       e^{-n(a_1/n-u)^2/t},\qquad
 U_N=\frac1{2n}\log R_N.
 \tag{7}
\]
Here τ=1/(2t). The normalization in (7) is the heat kernel with diffusion coefficient 1/(4n). The majorant in the companion note justifies differentiation on every compact positive-time parameter set. Consequently
\[
 \partial_tR_N=\frac1{4n}\partial_u^2R_N,
\]
\[
 \boxed{\partial_tU_N=
 \frac1{4n}\partial_u^2U_N+\frac12(\partial_uU_N)^2.}
 \tag{8}
\]
This is the elementary logarithmic heat/Cole–Hopf identity, specialized to the exact signed-coefficient norm. It is not a new general PDE theorem.

The added one in (7) is a genuine constant solution of the heat equation. At fixed positive t its normalized-kernel prefactor changes logarithmic rates only by O(log n/n), so any limiting value of U is the positive part of the corresponding raw G pressure. The scalar-ray target pressure in the next note is strictly positive, hence that floor does not affect the target.

Equation (8) is **not** an asymptotic solution: its initial data are Lebesgue measure plus a discrete coefficient measure
\[
 du+\sum_{k\ge0}\left(\sum_{a_1=k}|c_N(a)|^2e^{-2\lambda\cdot a_\perp}\right)
          \delta_{k/n},
\]
which contains the same unresolved cancellation-sensitive coefficients. At fixed N the limit t↓0 away from those atoms is not interchangeable with N→∞. No unjustified initial condition, viscosity limit, or pressure value is deduced from (8) alone.

## Source and scope

Gaussian Fourier inversion, Parseval and the logarithmic heat identity are standard and are derived here with the problem's exact factors. The upstream `envelope.md` already introduced a four-charge Gaussian localization with strength tending to infinity. The present construction uses only the scalar dressing direction and a fixed finite strength, leaves the three other charges recoverable by their independent canonical derivatives, and realizes the norm on an arbitrary strict physical torus. Its use in the original coefficient theorem still requires the actual pressure hypotheses, not the positivity of Z alone. See [the provenance record](scalar-gaussian-source.md).
