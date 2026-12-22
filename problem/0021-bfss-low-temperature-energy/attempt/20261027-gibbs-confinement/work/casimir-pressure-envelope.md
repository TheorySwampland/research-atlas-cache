# Pressure and thermal consequence of a vanishing Gauss penalty

## Result

The [vanishing-Casimir screening theorem](vanishing-casimir-screening.md) gives a concrete relation between the original physical trace at rank N+o(N) and an explicit ambient trace at rank N. This note extracts its consequences without assuming a planar limit.

At every fixed positive mass and temperature, the penalized ambient pressure and the original full-singlet pressure have **exactly the same all-rank limsup and liminf**. Thus existence of their respective full pressure limits is equivalent, with the same value. The pressure discrepancy also tends to zero on a set of ranks of natural density one, locally uniformly in inverse temperature. A separate convex-secant argument gives an averaged energy and entropy comparison, and an almost-every-temperature density-one version. None of these statements asserts same-rank Gibbs-state convergence or energy convergence at every temperature.

This is an application of actual Gibbs screening, not the conditional inverse-moment rank certificate from the eleventh batch. It still does not prove that either pressure sequence converges.

## Input and notation

Fix 0 < m <= 1, 0 <= a < 1/5, and c>0. Let
\[
\widehat H_N(c)=H_{N,m}^{\rm amb}+cN^{-a}\mathcal C_N,
\quad
\widehat p_N(\beta,c)=N^{-2}\log\operatorname{Tr}_{\rm amb}e^{-\beta\widehat H_N(c)},
\]
\[
p_N(\beta)=N^{-2}\log Z_{N,m}^s(\beta),
\qquad
\Delta_N(\beta,c)=\widehat p_N(\beta,c)-p_N(\beta)\ge0,
\qquad \gamma=\frac{1-5a}{14}.
\tag{1}
\]
The companion proves, uniformly on any fixed compact positive temperature interval and compact positive c interval,
\[
0\le\Delta_N(\beta,c)
\le p_{r(N)}(\beta)-p_N(\beta)+C N^{-\gamma},
\qquad r(N)=N+q_N,
\tag{2}
\]
\[
q_N=\lceil A N^{(1+a)/2}\rceil
\tag{3}
\]
for a fixed A>0 chosen on those intervals. It also gives uniform bounds on all normalized pressures and on the first two normalized moments of the appropriate Hamiltonians. In particular their beta derivatives are bounded on a larger compact interval, independently of N and c there.

The only additional rank input for the envelope assertion is the already recorded [singlet rank continuity](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/singlet-rank-continuity.md), equation (20). Its bounded-additive-rank consequence is
\[
(p_n-p_{n+j})_+\longrightarrow0
\quad\text{uniformly for }j\in\{1,2\}
\tag{4}
\]
on a fixed positive mass/temperature compact set. No two-sided rank continuity is assumed. The geometric recovery theorem underlying the companion and this source modulus retain their stated research-record evidence status.

## All-rank pressure envelope

The map r(N) is strictly increasing. Since the power in (3) is smaller than one, q_(N+1)-q_N is eventually zero or one. Thus the image r(N) has gaps at most two.

For every sufficiently large integer M, choose r(N) <= M <= r(N+1). Equation (4), applied from the preceding image rank and then from M to the following image rank, gives
\[
p_{r(N)}-o(1)\le p_M\le p_{r(N+1)}+o(1).
\tag{5}
\]
Consequently the pressure sequence restricted to r(N) has the same lower and upper envelopes as the sequence over every integer rank.

Taking limsup and liminf in (2), using both Delta_N>=0 and (5), now proves
\[
\boxed{
\begin{aligned}
\limsup_{N\to\infty}\widehat p_N(\beta,c)
 &=\limsup_{N\to\infty}p_N(\beta),\\
\liminf_{N\to\infty}\widehat p_N(\beta,c)
 &=\liminf_{N\to\infty}p_N(\beta).
\end{aligned}}
\tag{6}
\]
All values are finite by the elementary fixed-mass heat bounds. Therefore a full-sequence pressure limit for the concrete ambient operator family exists if and only if the original physical pressure limit exists, and the limits agree.

Equation (6) holds at each fixed positive mass. Taking a mass limsup or liminf **after** these rank limits preserves the equalities. No mass-uniform screening coefficient, arbitrary diagonal mass path, or interchange of limits is required or asserted.

This conclusion is stronger than equality along a subsequence, but weaker than the pointwise assertion Delta_N -> 0. Equality of two upper and lower envelopes does not itself make the two envelopes equal, nor does it remove possible exceptional ranks from a same-rank comparison.

## Quantitative mean pressure loss

Let B bound |p_n(beta)| on a fixed compact inverse-temperature interval. The two index sets
\[
\{N,N+1,\ldots,2N-1\},\qquad
\{r(N),r(N+1),\ldots,r(2N-1)\}
\]
have the same cardinality, and their symmetric difference has cardinality at most 2q_(2N). Indeed the second set is injectively indexed, lies above N, and at most q_(2N) of its entries can lie above 2N-1. Hence
\[
\left|\sum_{n=N}^{2N-1}(p_{r(n)}-p_n)\right|
\le2Bq_{2N}.
\tag{7}
\]
Summing (2), and noting that (1-a)/2 > gamma, gives the actual nonnegative mean bound
\[
\boxed{
\sup_{\beta\in I,\,c\in[c_-,c_+]}
\frac1N\sum_{n=N}^{2N-1}\Delta_n(\beta,c)
\le C N^{-\gamma}.
}
\tag{8}
\]
No supremum was passed inside the telescoping sum in (7); it is taken after the bound, whose constants are uniform. In particular, for each fixed beta,c, the proportion of ranks with Delta_n>epsilon tends to zero for every epsilon>0.

There is a locally uniform version. Choose I in the interior of a larger compact J. Each Delta_n is nonnegative, uniformly bounded, and uniformly Lipschitz on J, because its two pressure derivatives are uniformly bounded by the elementary energy estimates. The elementary triangular-area bound for such functions gives
\[
\bigl(\sup_{\beta\in I}\Delta_n(\beta,c)\bigr)^2
\le C_J\int_J\Delta_n(\beta,c)\,d\beta.
\]
For values larger than the Lipschitz-scale distance to the boundary, the same bound follows by using a fixed interior width and the uniform upper bound; the constant is enlarged once. Averaging, applying Cauchy-Schwarz, and then (8) yields
\[
\boxed{
\frac1N\sum_{n=N}^{2N-1}\sup_{\beta\in I}\Delta_n(\beta,c)
\le C N^{-\gamma/2}.}
\tag{9}
\]
This produces a density-one set of ranks on which the pressure difference tends to zero uniformly on the chosen I. For example, declaring a dyadic-block rank exceptional when its supremum exceeds n^(-gamma/4) gives a proportion O(N^(-gamma/4)). This is an analytic threshold argument, not a parameter scan.

For an exact statistical interpretation, embed the physical Gibbs state rho_N^s into the ambient space and let widehat rho_N(c) be the full penalized Gibbs state. Since the penalty vanishes on physical states,
\[
\boxed{
N^{-2}D(\rho_N^s\|\widehat\rho_N(c))=\Delta_N(\beta,c).}
\tag{10}
\]
Thus (8)-(9) also control a relative-entropy density. They do not control the unnormalized relative entropy or the trace distance; the latter would require a stronger error scale.

## Vanishing mean penalty energy

At fixed beta define f_n(c)=widehat p_n(beta,c). Strong commutation of H and the Casimir makes this an ordinary log-Laplace function of c, so it is decreasing and convex, and
\[
f_n'(c)=-\frac{\beta n^{-a}}{n^2}
                    \langle\mathcal C_n\rangle_{\widehat\rho_n(c)}.
\]
The backward convex secant gives
\[
\frac{\beta}{2}\,\chi_n(\beta,c)
\le f_n(c/2)-f_n(c)\le f_n(c/2)-p_n,
\qquad
\chi_n=\frac{c n^{-a}}{n^2}
                  \langle\mathcal C_n\rangle_{\widehat\rho_n(c)}\ge0.
\tag{11}
\]
Apply the screening estimate uniformly on an interval of c values containing both c/2 and c. Equations (8) and (11) imply
\[
\boxed{
\sup_{\beta\in I}\frac1N\sum_{n=N}^{2N-1}\chi_n(\beta,c)
\le C N^{-\gamma}.}
\tag{12}
\]
The locally uniform density-one conclusion follows as well from (9) at c/2 and the pointwise domination (11). Equivalently the charge mean, normalized by n^(2+a), is negligible in this density-one sense.

This is not a vanishing nonsinglet probability statement. The minimum nonzero Casimir is only 2n, and (12) does not reduce the mean Casimir to o(n). The ambient thermal state may have locally or globally charged support even when its pressure and energy densities agree with physical quantities.

## Energy comparison without differentiating a limiting pressure

Write
\[
u_n^s=\frac{\langle H_{n,m}\rangle_{\rho_n^s}}{n^2},\qquad
\widehat u_n=\frac{\langle\widehat H_n(c)\rangle_{\widehat\rho_n(c)}}{n^2},
\qquad
u_n^{\rm amb}=\frac{\langle H_{n,m}^{\rm amb}\rangle_{\widehat\rho_n(c)}}{n^2}
=\widehat u_n-\chi_n.
\tag{13}
\]
Then -p_n'=u_n^s and -widehat p_n'=widehat u_n. The unpenalized energy in the penalized state must be distinguished from the derivative of its pressure.

Here is a finite-function estimate that avoids an N-dependent variance loss. Let f>=g be smooth convex functions on J, with uniformly bounded derivatives, and set delta=f-g. Whenever beta+/-h lie in J, convex forward and backward secants give
\[
|f'(\beta)-g'(\beta)|
\le\frac{\delta(\beta)}h+f'(\beta+h)-f'(\beta-h).
\tag{14}
\]
For example, g'(beta) <= [g(beta+h)-g(beta)]/h <= [f(beta+h)-f(beta)+delta(beta)]/h; the backward inequality gives the other side. Integration over I, using monotonicity and bounded range of f', yields
\[
\int_I|f'-g'|\le\frac1h\int_I\delta+C_Jh.
\tag{15}
\]
This bound uses total variation of the first derivative, not a uniform pointwise bound on the second derivative.

Apply (15) separately at every rank with f=widehat p_n and g=p_n, average over a dyadic rank block, and use (8). Choosing h=N^(-gamma/2), eventually within the fixed buffer from I to J, proves
\[
\frac1N\sum_{n=N}^{2N-1}\int_I|\widehat u_n-u_n^s|\,d\beta
\le C N^{-\gamma/2}.
\]
Using (12) to subtract the penalty gives the original-interaction energy comparison
\[
\boxed{
\frac1N\sum_{n=N}^{2N-1}\int_I|u_n^{\rm amb}-u_n^s|\,d\beta
\le C N^{-\gamma/2}.}
\tag{16}
\]
No limiting pressure or differentiability assumption enters this assertion.

For almost every fixed beta in I, the dyadic rank average of this absolute difference tends to zero. Indeed the bounds in (16) are summable over N=2^k; Tonelli's theorem then gives convergence to zero of those nonnegative dyadic averages almost everywhere. Markov's inequality, followed by summation of dyadic blocks, yields convergence in natural rank density at such beta. It does **not** establish an all-rank energy limit, or cover every temperature rather than almost every temperature.

Let s_n^s=S(rho_n^s)/n^2 and widehat s_n=S(widehat rho_n)/n^2. The exact canonical identities
\[
s_n^s=p_n+\beta u_n^s,\qquad
\widehat s_n=\widehat p_n+\beta\widehat u_n
\]
combine with (8) and (16) before subtraction of the penalty to give the same O(N^(-gamma/2)) integrated mean bound for |widehat s_n-s_n^s|. This is an entropy-density statement, not a construction of an entropy-preserving map between the two Gibbs states.

## What would follow from a pressure limit

Suppose, as an additional unproved input, the physical pressure converges on an open inverse-temperature interval. Equation (6) gives convergence of the penalized ambient pressure to the identical convex function p on that interval, for every fixed positive c and the chosen a.

At every differentiability point of p, finite-rank convex secants imply convergence of both -p_n' and -widehat p_n' to -p'. Also (11) and pressure convergence at c and c/2 give chi_n -> 0 along the full rank sequence. Thus the unpenalized H energy in the penalized Gibbs state has the same limit there. This is a conditional implication and does not supply the every-temperature regularity required by the original problem.

Conversely, a proof of pressure convergence for the explicit ambient family at one fixed a,c already proves physical pressure convergence by (6). This removes an exact singlet projector from the *definition of the pressure-limit problem*, replacing it by a specified polynomial operator family and a proved screening comparison. It does not solve that remaining ambient problem by itself.

The ordered mass/low-temperature pressure envelopes are also identical. The twelfth-batch [ordered counting-pressure bridge](ordered-counting-pressure.md) and [all-rank coefficient bridge](all-rank-coefficient-bridge.md) can therefore use a matching pressure asymptotic for this concrete ambient family as input. No such matching asymptotic is evaluated here. In particular the 9/5 pressure exponent, the 14/5 energy exponent and the specified coefficient are not obtained merely by rewriting the constraint.

## Evidence and boundary

This note uses the actual screening inequality proved in its companion and the pinned bounded-additive physical rank modulus. The companion's only substantial inherited geometric input is the stated moment-screen recovery theorem; the thermal budgets are elementary ambient oscillator bounds and one physical Gaussian trial. Neither this batch's pressure-envelope result nor its mean energy result requires the source's long extensive heat covering or dilute-block lower bound.

The proof is analytic. No examples, numerical calibration, parameter sweeps, old-script reruns, independent subagent audit or formal verification were performed. The new theorems retain the proof-status boundary of their inherited geometric inputs.

The endpoint a=1/5 is not covered. Constants and screening buffers may deteriorate as m decreases. Exact charge-sector projection, same-rank trace-distance convergence, equality of fixed-temperature energy envelopes without a pressure limit, and the original every-temperature ordered energy limits remain unproved.

The next substantive target is the planar pressure or low-temperature pressure asymptotic of H_(N,m)^amb+cN^(-a) sum_A(G_N^A)^2. Its Gauss constraint is explicit and polynomial; its interacting thermodynamics and the possible exceptional-rank energy behavior still require new control. The earlier conditional inverse-moment route remains available, but is not needed for this new additive-rank comparison.
