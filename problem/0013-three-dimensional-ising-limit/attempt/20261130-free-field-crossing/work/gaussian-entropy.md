# A Gaussian scalar's radial rank and a conditional Ising test

In a reflection-positive three-dimensional CFT, let \(\sigma\) be a real
scalar primary of dimension \(\delta>1/2\), with unit two-point
coefficient. If its full correlation hierarchy is Wick, its cyclic
radial Hilbert space contains the bosonic Fock space over its long
one-particle multiplet, with the same dilation energies. In particular,
writing \(D_{\rm phys}(E)=\operatorname{rank}\mathbf1_{[0,E]}(D)\),
\[
 \liminf_{E\to\infty}\frac{\log D_{\rm phys}(E)}{E^{3/4}}
 \ \ge\ 4\bigl(\zeta(4)/27\bigr)^{1/4}.                              \tag{1}
\]
Violation along one unbounded energy sequence excludes this Gaussian
hierarchy. A sufficient condition is
\(\log D_{\rm phys}(E)\le (C+o(1))E^{2/3}\) with \(C<\infty\).
Below, the number of insertions needed for this last dimension
comparison is calculated explicitly.

## Local descendants and the line towers

In radial quantization the kernel of the one-insertion vectors is
\((1-2x\cdot y+|x|^2|y|^2)^{-\delta}\). Resolve its Taylor coefficient
at degree \(n=\ell+2k\) into spherical harmonics of spin \(\ell\).
Use the normalized area measure on \(S^2\), so the addition kernel
is \((2\ell+1)P_\ell(\hat x\cdot\hat y)\). The eigenvalue per magnetic
component is
\[
 \lambda_{\ell k}=
 \frac{(\delta)_{\ell+k}(\delta-1/2)_k}
 {(3/2)_{\ell+k}k!}.                                                  \tag{2}
\]
Indeed the coefficient of \((|x||y|)^n\) is
\(C_n^{(\delta)}(\hat x\cdot\hat y)\); the Gegenbauer connection
formula with target parameter \(1/2\) gives (2).
[DLMF 18.18.16](https://dlmf.nist.gov/18.18.E16)

All these eigenvalues are positive for \(\delta>1/2\). At
\(\delta=1/2\), only \(k=0\) survives. More quantitatively, for
\(\ell+2k\le K\), \(K\ge1\), the ratio
\((\delta)_{\ell+k}/(3/2)_{\ell+k}\) is at least
\(1/(2K+1)\), and \((\delta-1/2)_k/k!\ge(\delta-1/2)/k\) for
\(k\ge1\). Hence \(\lambda_{\ell k}\ge
\min(1,\delta-1/2)/[(2K+1)K]\) throughout the finite long multiplet
window. Whitening these Taylor and angular coefficients uses inverse
square roots of (2). Obtaining Taylor coefficients from noisy values
at separated positions would impose an additional conditioning cost.

There are \(g_n=\binom{n+2}{2}\) states at energy \(\delta+n\) in the
long one-particle module. The same modes have an intrinsic organization
under the collinear conformal algebra and transverse rotations. Along
an axis, the three commuting translations have transverse charges
\(0,+1,-1\). In each fixed-charge space the longitudinal translation
is injective in the long module by (2). Its orthogonal complement at
the next level is the kernel of the longitudinal special conformal
generator, by radial adjunction. The multiplicity of line primaries
therefore has generating function
\((1-qx)^{-1}(1-q/x)^{-1}\), after removing the longitudinal
descendant factor \((1-q)^{-1}\) and the primary's \(q^\delta\).
There is one tower with starting energy \(\delta+|m|+2j\) for each
transverse charge \(m\in\mathbb Z\) and \(j\ge0\).
For the ordinary scalar the level-two trace is null and the tower
character acquires a factor \(1-q^2\), leaving only \(j=0\).
This recovers the multiplicities in the [ordered-field construction](tower-crossing.md).
The identification describes the graded module. The dual field used
in that construction also uses its Fock creation and annihilation
operators. [Radial adjunction and scalar shortening](https://arxiv.org/abs/1602.07982)

There is also a direct limit on that construction's Laurent coefficient
method. A line two-point kernel with exponent \(\nu=2\delta\) has
boundary values \((x\pm i0)^{-\nu}\). For noninteger \(\nu\), no
nonzero polynomial multiplier and no constant relative phase can
make their difference supported at \(x=0\). On \(x>0\) both
functions are \(x^{-\nu}\), fixing the relative phase to one.
On \(x<0\) the phases differ by \(2i\sin(\pi\nu)\) up to sign.
A nonzero polynomial leaves an open subinterval of that cut.
Transverse primary shifts and longitudinal derivatives change
\(\nu\) by integers, so they do not remove the branch. Even when a
multi-pair exponent happens to be integral, labels using towers
\((X,Y)\) and \((X,Z)\) with only \(X\) in common leave a one-pair
contraction times the unmatched normal product. The unmatched towers
can be chosen distinct with the same starting energy. This obstructs
the finite-polynomial cancellation of that branch in the two-order
method. It allows other analytic projections or additional channels.

## Gaussian multiparticle entropy

The equality with Fock inner products follows by Wick contraction
of normal products. Pairing their insertions on opposite sides
of a radial sphere gives the symmetric tensor powers of the
one-insertion inner product. Equivalently, the map on polynomials
in radially smeared fields is isometric by equality of all moments
and respects dilations. Completing their cyclic span gives the
generalized-free Fock module. Additional fields in the ambient CFT
can only increase the dimension bound.

The one-particle heat trace is \(z_1(t)=e^{-\delta t}(1-e^{-t})^{-3}\),
hence
\[
 \log Z(t)=\sum_{r\ge1}z_1(rt)/r\sim\zeta(4)t^{-3},\quad
 \mathbb E_t D\sim3\zeta(4)t^{-4},\quad
 \operatorname{Var}_t D\sim12\zeta(4)t^{-5}.
\]
Termwise differentiation is justified by exponential convergence at
each \(t>0\). For the asymptotic limits, \(v^{3+j}|z_1^{(j)}(v)|\)
is bounded for \(j=0,1,2\), so the rescaled summands are dominated
by a constant times \(r^{-4}\). Minimizing \(tE+\log Z(t)\) gives
the upper bound for the cumulative free-field count with the
coefficient in (1). For the lower bound choose the tilted mean
\((1-\epsilon)E\); the variance bound places probability \(1-o(1)\)
in \([(1-2\epsilon)E,E]\). Count that interval and then let
\(\epsilon\downarrow0\). This proof uses a cutoff and also applies
when \(\delta\) is irrational. At the endpoint \(\delta=1/2\) the
one-particle character is \(q^{1/2}(1+q)/(1-q)^2\) and the Fock
count has the previously derived \(E^{2/3}\) logarithmic growth.

## How many insertions the rank test needs

Let \(D_{\le p}(E)\) count the free Fock states of energy at most
\(E\) using at most \(p\) particles. Uniformly along integer
sequences \(1\le p=o(E^{3/4})\),
\[
 \log D_{\le p}(E)=p\log(E^3/p^4)+O_\delta(p).                        \tag{3}
\]
For the lower bound choose \(p\) distinct modes from the
\(\binom{\lfloor E/p-\delta\rfloor+3}{3}
 \asymp_\delta (E/p)^3\) available below \(E/p\). This single
family obeys the cutoff and has \(\binom{M}{p}\ge (M/p)^p\)
elements for \(M\ge p\). For the upper bound insert
\(t=p/E\) and fugacity \(y=p^4/E^3=o(1)\):
\[
 D_{\le p}(E)\le y^{-p}e^{tE}
 \exp\!\left(\sum_{r\ge1}\frac{y^r}{r}z_1(rt)\right).
\]
The sum is bounded by \(y z_1(t)/(1-y)=O_\delta(p)\).
It follows that for \(p\sim a E^{2/3}/\log E\),
\[
 \log D_{\le p}(E)=(a/3+o(1))E^{2/3}.                                \tag{4}
\]
All logarithms are natural. Against an upper budget
\((C+o(1))E^{2/3}\) with \(C>0\), any \(a>3C\) already wins
using distinct modes. For \(a<3C\) the dimension of the entire
Gaussian sector at that arity is below the proposed budget. Thus
\(3C\) is the threshold to beat this particular *upper budget by
dimension alone*; a particular physical theory can have fewer states.
Each inner product here uses at most \(2p\) insertions.

For an error statement, let \(N=\binom Mp\) and use orthonormal
Gaussian occupation labels in this distinct-mode family. Suppose
\(N\) proposed physical test vectors lie in the actual subspace
\(D\le E\), or have first been projected there. Their Gram \(G\)
has rank \(r\le D_{\rm phys}(E)\). Projection onto its kernel gives
\[
 \frac{\|G-I_N\|_F^2}{N}\ge(1-r/N)_+ .
\]
At \(a>3C\) this normalized defect is at least \(1-o(1)\).
The comparison is conditional on the energy projection and the
normalized Gram, not merely on convergence of unprojected,
fixed-order correlators. Individual entries need not have an
order-one defect.

## A four-point consequence for ferromagnetic Ising limits

Suppose a zero-field ferromagnetic Ising scaling subsequence has
distributional convergence of the normalized Schwinger moments, a
reflection-positive conformal radial reconstruction, and global covariance
\(S_2(x,y)=c|x-y|^{-2\delta}\), \(c>0,\ 1/2<\delta<1\).
Normalize \(\sigma\) to set \(c=1\) in the Hilbert-space discussion.
Suppose further that the radial state count violates (1), for instance
through the \(O(E^{2/3})\) log bound. Then this same subsequence has a
strict fourth-order Wick deficit on four disjoint nonnegative smooth
compact tests, and on one nonnegative smooth compact test repeated
four times.

Write \(W_{2n}\) for the sum of all products of two-point functions
over pairings, \(S_{2n}\) for the Ising moment and \(D_4=W_4-S_4\).
At the lattice level, the Gaussian domination and switching inequality
give
\[
 0\le W_{2n}-S_{2n}
 \le \tfrac32\sum_{I\subset[2n],\,|I|=4}
             D_4(x_I)\,S_{2n-4}(x_{I^c}),\qquad n\ge2 .
 \tag{5}
\]
This is the correlation inequality used by Aizenman and
Duminil-Copin in their marginal-triviality paper. Its switching
proof is dimension independent. The four-dimensional scale bounds
later in that paper are separate. Normalizing the lattice spin by
a positive constant on each scale multiplies every term by the
same power. [Aizenman–Duminil-Copin, Eq. (5.43), p. 40](https://www.ihes.fr/~duminil/publi/20194dising.pdf)

Here is the passage to the subsequential limit. Griffiths positivity
and (5) make \(S_{2n}\), \(W_{2n}-S_{2n}\), and \(D_4\)
nonnegative measures. Each product in (5) is a tensor product on
disjoint *variable indices*. It factors exactly on a test of the
form \(\prod_i f_i(x_i)\), regardless of overlaps among the spatial
supports. Convergence of every smeared moment therefore gives (5)
on such tests. Equivalently, local boundedness of the positive
measure masses and tensor-product convergence give the measure
inequality on compact sets. In the limit \(0\le S_{2n}\le W_{2n}\).
Because \(2\delta<3\), the global two-point kernel is locally
integrable. Each Wick pairing is a product of these kernels on
disjoint pairs and is absolutely continuous. Domination thus rules
out residual masses on all coincidence diagonals. The specified
global covariance matters here; off-diagonal pointwise convergence
alone would not control contacts.

If the limiting \(D_4\) vanished on distinct points as a measure,
domination by \(W_4\) would give \(D_4=0\) everywhere. Equation (5)
would then force every even moment to equal its Wick sum. Spin flip
makes all odd moments zero, so the Wick isometry above would imply
(1), contradicting the state count. Consequently \(D_4\) has
positive mass away from coincidences. Covering that open set by
countably many products of four pairwise separated balls yields one
product of positive mass. By regularity choose smooth nonnegative
bumps \(f_1,\ldots,f_4\) inside its factors with
\(D_4(f_1,f_2,f_3,f_4)>0\). For \(f=\sum_i f_i\) all mixed
terms are nonnegative, so
\[
 D_4(f,f,f,f)\ge24\,D_4(f_1,f_2,f_3,f_4)>0 .
\]
The Riesz covariance makes the variance of this \(f\) finite and
positive. The normalized deficit therefore stays bounded below by
a positive constant along the convergent lattice subsequence for
all sufficiently large indices. This existence result does not
give the constant in terms of \(C,\delta\) alone.

There is a finite quantitative version for a prescribed
nonnegative test: put \(X=\sigma(f)/\sqrt{S_2(f,f)}\).
Integrating (5) and using Gaussian domination at \(2n-4\) gives
\[
 0\le 1-\frac{\mathbb E X^{2n}}{(2n-1)!!}
 \le \frac{n(n-1)}4\,\bigl(3-\mathbb E X^4\bigr),\qquad n\ge2 ,
 \tag{6}
\]
where \((-1)!!=1\). The coefficient follows from
\((3/2)\binom{2n}4(2n-5)!!/(2n-1)!!=n(n-1)/4\).
The same estimate holds for the normalized positive lattice smears.

The spectral-dimension hypothesis, conformal radial reconstruction
and the physical upper entropy bound remain inputs to the Ising
test. The
[verifier](../script/verify_gaussian_entropy.py) checks the exact jet
coefficients, branching multiplicities and bounded-order state
counts, with the [results](../output/gaussian-entropy-verification.json)
recorded separately.
