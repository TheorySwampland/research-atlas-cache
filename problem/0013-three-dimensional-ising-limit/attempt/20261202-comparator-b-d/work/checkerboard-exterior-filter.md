# Exact exterior transport and a local diffusive spectral test

This strengthens the [buffered checkerboard sweep](checkerboard-buffered-sweeps.md)
for observables supported wholly off the enlarged score region. For
these tests the original sources need not be transported. Signed
local polynomials then improve the spectral window, and the original
interacting marginal gives a minimum-variance target.

## Keep all exterior data exactly

Work first in a finite free box of the original nearest-neighbor
model, with \(P_E,P_O\) the two color conditional expectations.
If an observable \(F\) depends on the spins in \(D\), set
\(U=D\cap C^{\mathrm c}\) for retained color \(C\). Conditional on
the retained spins, the other color has a product law.
Consequently, including the eliminated-color spins outside \(U\)
in the conditioning does not alter the mean:
\[
 P_C F = \mathbb E[F\mid \sigma_{\Lambda\setminus U}].
\]
This conditional expectation is supported within one lattice
step of \(D\). In particular it preserves the scalar product
against **any** original test supported outside \(U\). The test
need not be a product, and its separate lobes need not be
disjoint from one another.

Put \(g=P_E S_R\) for a centered bare score \(S_R\), and let
\(Q=P_EP_OP_E\), viewed on even functions. For any real polynomial
\(p\) of degree at most \(n\) with \(p(1)=1\), the score
\[
                  Z_p=p(Q)g                                      \tag{1}
\]
is supported within \(2n+1\) steps of the bare support. Each term
\(Q^j g\), \(0\le j\le n\), gives the same conditional expectation
onto the outside of this enlarged region, by the preceding
identity and the tower property. The coefficients of \(p\) sum
to one, so \(Z_p\) gives the **exact** original outside response:
\[
 \mathbb E[Z_pY]=\mathbb E[S_R Y]                                  \tag{2}
\]
for every exterior test \(Y\). Centering and parity are preserved.
No susceptibility estimate appears. The support statement
concerns (1), not a sharp spectral projection. For original
probes meeting the enlarged collar, (2) does not replace local
contact terms.

## Narrow the spectral window without increasing support

The operator \(Q=(P_OP_E)^*(P_OP_E)\) is a positive self-adjoint
contraction. Suppose \(\|g\|_2\le C R^2\), as for the bounded
per-bond compact metric score by the Lebowitz estimate.
Fix \(n\asymp R\) inside the buffer. For a cutoff \(\delta\in(0,1)\)
use the Chebyshev polynomial
\[
 p(\lambda)=
 \frac{T_n(2\lambda/(1-\delta)-1)}
      {T_n((1+\delta)/(1-\delta))}.
\]
It is bounded by one on the whole spectrum. On
\(0\le\lambda\le1-\delta\) it is bounded by
\(2\exp(-2n\sqrt\delta)\), from
\(\operatorname{arcosh}[(1+\delta)/(1-\delta)]
 =2\operatorname{artanh}\sqrt\delta\). Take
\(\delta=(L\log R/n)^2\) with fixed \(L>2\). The discarded
band contributes \(O(R^{2-2L})\) to the norm, so
\[
 \|Z_p\|_2\le
 \sqrt{\mu_g([1-\delta,1])}+O(R^{2-2L}),                     \tag{3}
\]
where \(\mu_g\) is the actual even-score spectral measure. This
improves the power-sweep window \(O(\log R/R)\) to
\(O(\log^2R/R^2)\), with exactly fixed exterior tests. In
particular, a nonzero limiting buffered response against any
uniformly \(L^2\)-bounded original test forces positive-order
weight of the bare projected score in this band, by (2) and
Cauchy–Schwarz. Bounded weight there is sufficient for bounded
variance of this filter. Neither assertion estimates that
weight in the original critical Ising state.

A positive time-averaged sufficient bound is available at the
diffusive scale without logarithms. Put
\(\lambda=(1+\cos\theta)/2\) and
\[
 F_m(\lambda)=\left[\frac{\sin(m\theta/2)}{m\sin(\theta/2)}\right]^2,
 \qquad F_m(1)=1.
\]
This is a polynomial of degree \(m-1\), by the finite Fourier
sum, and \(0\le F_m\le \min(1,[m^2(1-\lambda)]^{-1})\).
With \(p=F_m^k\), fixed integer \(k\ge1\), and \(k(m-1)\le n\),
\[
 \|Z_p\|_2^2\le 4^k \left\langle
        g,(I+m^2(I-Q))^{-2k}g\right\rangle .                 \tag{4}
\]
At \(T=m^2\), the right hand matrix element before \(4^k\)
is the weighted average of \(\langle g,Q^t g\rangle\) over
\(t\ge0\) with weights
\((1+T)^{-2k}\binom{t+2k-1}{2k-1}(T/(1+T))^t\).
The weights are nonnegative, sum to one and have mean \(2kT\).
Equivalently a cumulative bound
\(\mu_g([1-v,1])\le B(1+m^2v)^\alpha\) for \(0\le v\le1\)
makes (4) bounded for fixed \(2k>\alpha\); split into geometric
bands of \(m^2v\) and sum. The filtered score still has support
growing only by \(O(R)\) and retains (2). No stochastic path at
time \(R^2\) is being claimed to have strict radius \(O(R)\).

## The minimum-variance original score on the boundary

Let \(A\) be any finite thickened collar containing the support
of \(Z_p\) and of the bare \(S_R\). Let \(\mathcal E\) be the
sigma-field of all vertices outside \(A\). The unique
minimum-norm centered observable matching the bare score's
response to **every** exterior test is
\[
       Z_*=\mathbb E[S_R\mid\mathcal E]
           =\mathbb E[S_R\mid\sigma_{\partial_{\rm out} A}].
                                                               \tag{5}
\]
The last equality is the original nearest-neighbor domain Markov
property. The outer vertex boundary of a collar has two components
when its complement has an inner and an outer region. The
minimum statement follows because any other matching observable
has the same projection onto \(\mathcal E\), with orthogonal
residual. In particular,
\(\|Z_*\|_2\le \|Z_p\|_2\) for every allowable filter. The
difference \(\|Z_p\|_2^2-\|Z_*\|_2^2\) is its exact variance
invisible to the whole exterior, not just to two-point probes.

For an actual deformation by the density proportional to
\(\exp(t S_R)\), (5) is the derivative of the log density of
the true two-boundary spin marginal with respect to its
unperturbed law. This follows by differentiating the conditional
partition sum at \(t=0\); its Fisher information is exactly
\(\|Z_*\|_2^2\). This gives a static alternative to the spectral
bound, while keeping every inherited interaction. It does not
claim that the microscopic boundary score descends to a function
of continuum magnetic traces. Bounds (3) and (4) can be proved
in finite boxes and passed to the free state at fixed \(R\) by
locality of (1) (and uniform estimates when used on their
right-hand sides); (5) also holds directly in the free state by
the finite-volume Gibbs specification.

The exact exterior conditioning and both filter constructions
were independently proposed in a follow-up calculation; the
two-boundary variance minimizer and physical marginal
interpretation are included here. The scalar estimates for
Chebyshev and Fejér were checked from their displayed formulas;
no assumption on the critical dynamical exponent is used.
