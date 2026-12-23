# Full conformality of every tangent need not imply uniqueness

**Result.** There is a single fixed, cubic-symmetric Gaussian lattice
law with nonnegative correlations, association, and coordinate and
diagonal reflection positivity, whose variance-normalized tangent set
is a whole interval of conformal Gaussian laws with different scaling
dimensions. Every tangent is fixed by all normalized dilations.
Consequently local vanishing of scale drift, even through *all* large
scales, cannot by itself identify one continuum law. This is a
countercheck to a proposed argument for comparator C, not a model of
Ising spins or a claim that Ising has nonunique limits.

The [log-periodic comparison](gaussian-spectral-cycle.md) had an
orbit of nonfixed Gaussian tangents. The distinction here is that
there is no nonfixed tangent to eliminate: the comparison takes
place within the fully scale- and conformally covariant class.

## A single reflection-positive lattice law

Choose \(0<a_-<a_+<1/2\). We may take
\[
 \alpha(t)=\frac{a_-+a_+}{2}
           +\frac{a_+-a_-}{2}\sin(\log(2+t)),
 \qquad
 g(t)=\int_0^t\alpha(v)\,dv,\qquad t\ge0.
\]
Write \(-\Delta_{\rm lat}\) for the standard cubic nearest-neighbor
Laplacian, with symbol \(\omega(\xi)=2\sum_i(1-\cos\xi_i)\).
For \(m>0\) its massive Green function is
\(G_m=(-\Delta_{\rm lat}+m^2)^{-1}\). Define the covariance
\[
 C(z)=\int_0^1 G_m(z)\exp[-g(\log(1/m))]\,\frac{dm}{m}.
 \tag{1}
\]
The measure is finite since \(g(t)\ge a_-t\), and the integral at
the origin is bounded by a finite constant times the three-dimensional
massless Green function at zero. Each massive Green function has
nonnegative entries by the heat-kernel formula. The spectral
multiplier in (1) is nonnegative, so it defines one centered
stationary Gaussian lattice field. It is associated by
[Pitt's theorem](https://projecteuclid.org/euclid.aop/1176993872)
and is cubic symmetric.

For any lattice coordinate plane or a diagonal swap plane, there
are no nearest-neighbor bonds directly joining the two strict
sides. In each symmetric finite box with Dirichlet boundary,
the massive Gaussian Markov law therefore gives for a linear
combination \(X\) on one side
\(\mathbb E X\theta X=\mathbb E(\mathbb E[X\mid
\text{plane}]^2)\ge0\). Exhaustion preserves the covariance
inequality. Mixtures in (1) preserve positive semidefiniteness of
the reflected covariance; in a Gaussian law this implies reflection
positivity of polynomial observables by the Wick expansion into
symmetric powers. No assertion that this mixed Gaussian law has
the Ising specification is intended.

## Every subsequence is locally a pure power

Let \(R\to\infty,\ t=\log R\). For any fixed \(u>0\),
along every sequence on which \(\alpha(t)\to a\) one has
\[
 \exp\{g(t)-g(t-\log u)\}\ \longrightarrow\ u^a,
 \tag{2}
\]
because \(\alpha'(v)\to0\), and the argument spans a bounded
interval in \(v\). The ratio is bounded by \(u^{a_-}\) for
\(0<u\le1\) and by \(u^{a_+}\) for \(1\le u\le R\),
uniformly in \(R\). Use \(m=u/R\) in the spectral multiplier
of (1). For every \(p\ne0\),
\[
 \frac{\widehat C(p/R)}{R^2e^{-g(t)}}
  =\int_0^R
    \frac{\exp\{g(t)-g(t-\log u)\}}{R^2\omega(p/R)+u^2}\,\frac{du}{u}
  \ \longrightarrow\
    \int_0^\infty\frac{u^{a-1}}{|p|^2+u^2}\,du
   = c_a |p|^{a-2}.
 \tag{3}
\]
Throughout the rescaled Brillouin cube the integrand can be
majorized using \(R^2\omega(p/R)\gtrsim |p|^2\).
Extending the integral with the two indicated power bounds gives
\(C(|p|^{a_--2}+|p|^{a_+-2})\), a locally integrable majorant.
Schwartz tails control large momenta in all covariance probes.

More explicitly, use the lattice field smeared by
\(\sum_x f(x/R)X_x\) and normalization
\((R^5 e^{-g(t)})^{-1/2}\).
In its covariance, changing Fourier variable \(\xi=p/R\)
gives \(R^3\widehat C(p/R)\) times the product of the discrete
transforms \(R^{-3}\sum_x f(x/R)e^{ipx/R}\).
On the translated central Brillouin cube these transforms converge
to their continuum Fourier transforms and are bounded by
\(C_L(1+|p|)^{-L}\) for every fixed \(L\), via the Schwartz
alias sum. Dominated convergence in (3) now gives convergence
against all Schwartz test pairs with a common continuity seminorm.
The Gaussian characteristic functionals converge on the strong
Schwartz dual by the nuclear-space Lévy theorem, and all mixed
moments converge by Wick. Replacing the displayed normalization
by exact unit variance on one positive Gaussian probe divides
by a factor converging to a finite positive constant on the
same sequence.

The inverse Fourier kernels are positive constants times
\(|x|^{-1-a}\). Every \(a\in[a_-,a_+]\) occurs along a sequence
since \(\alpha\) has exactly that cluster interval. Conversely
any tangent sequence has a subsequence with a limit of
\(\alpha(\log R)\), so there are no other tangents. Different
\(a\)'s give inequivalent fields even modulo constant rescaling.
Every one of these laws is scale covariant, has positive
reflected one-field norm, and is conformally covariant on
distinct-point tests: under inversion each Wick pair contributes
one factor \(|x|^{1+a}\) for each insertion it uses. Local
integrability and Gaussian moments give the ordinary OS growth
bound.

## Consequence for an actual uniqueness proof

The example has a connected set of fixed points. Nearby scales
asymptotically trace the same fixed law, yet over far-separated
scales the exponent travels through a nontrivial interval.
In particular the [Gaussian-shell curvature
test](gaussian-shell-curvature.md) goes to zero through all
large comparison-lattice scales for every fixed width interval:
every subsequence admits a further covariance limit of pure
power, which has exactly zero curvature; the uniform Gaussian
tail bounds above also give convergence of the required moment
derivatives. The precise missing information for the Gaussian
uniqueness strategy is **selection of one exponent**, not
merely selection of the collection of dilation-fixed laws.

For the real Ising model, a sufficient input *once* every
normalized tangent is Gaussian and homogeneous is that its set
of possible exponents be totally disconnected. Indeed the
[exact normalized flow](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/normalization-flow.md#exact-normalized-flow)
has connected tangent set; on Gaussian homogeneous profiles the
exponent is a continuous injective coordinate, recovered as a
ratio of Gaussian-shell variances at two fixed widths. Thus
excluding a continuous interval of exponent drift already gives
C in this branch. Neither all-tangent homogeneity/Gaussianity
nor the exponent selection is proved for the actual lattice
model by (1). For interacting tangents a common exponent alone
also need not fix the higher moments.
