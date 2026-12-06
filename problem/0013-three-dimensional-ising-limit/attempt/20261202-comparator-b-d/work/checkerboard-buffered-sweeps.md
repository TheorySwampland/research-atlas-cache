# Local checkerboard sweeps for a buffered metric response

This continues the [one-step metric calculation](checkerboard-metric-score.md)
on the original three-dimensional Ising law, without choosing an
effective pair action. It provides a local way of smoothing the
candidate score for a number of steps growing with \(R\). The bound
uses the variance **after** smoothing, not that of the bare score.

## Exact locality of the joint transport

In a finite free box let \(P_E,P_O\) be conditional expectation onto the
even and odd spins, respectively, under the original law. Conditional
spins on the other color are independent Bernoulli variables, whose
means use only the original nearest neighbors. This implements the
two exact effective actions on \(E,O\), without truncating either.
A local observable's support after one projection is within one
lattice step of its original support. Moreover
\[
    P_C\!\left[\prod_{i=0}^m F_i\right]=\prod_{i=0}^m P_C F_i,
    \quad C=E,O,                                             \tag{1}
\]
if the \(F_i\)'s supports are mutually disjoint (only disjointness
of their eliminated spins is needed). Retained spins are fixed in
this conditioning.

Let \(S_R\) be a centered score supported in an actual collar, and let
\(X_i=X_R(f_i)=\sum_x f_i(x/R)\sigma_x/A_R\), with fixed smooth bounded
compactly supported \(f_i\) and \(A_R^2=R^3\chi_R\).
Assume that all probe supports and the score support are mutually
separated by at least \(dR\) in graph distance. Put
\[
 Q=P_E P_O P_E,\quad S_{R,k}=Q^kP_E S_R,\quad
 X_{i,k}=Q^kP_E X_i
\]
for \(4k+2<dR\). The products here are ordinary observables, not
independent copies. Iterating (1) within its support margin gives the
exact identity
\[
  \mathbb E[S_R\prod_i X_i]=\mathbb E[S_{R,k}\prod_i X_{i,k}].    \tag{2}
\]
The score remains even if it was even originally, and it stays in
the \(2k+1\)-neighborhood of the original collar. One can make the
same construction on any given finite family by taking the smallest
of the buffers and one common \(k\). This does not treat unbuffered
source contacts as zero.

## \(L^p\) control of the transported magnetic legs at a growing time

Uniformly in the outer box containing the probes and their swept
supports, for every fixed finite \(p\ge2\) the estimate is
\[
   \|X_{i,k}-X_i\|_p \le C_{p,f_i}\sqrt{(k+1)/\chi_R}.          \tag{3}
\]
First, for \(g=P_E X_i\), the difference \(g-X_i\) has conditional
sub-Gaussian scale \(C/\sqrt{\chi_R}\) by summing the independent
centered odd spins with their original coefficients. Also \(g\) is
an explicit linear sum of even spins and of the conditional
\(\tanh\) means of neighboring odd spins. Changing one even spin
changes \(g\) by at most \(C/A_R\); only \(O(R^3)\) even sites matter.

On even functions \(Q\) is the transition that samples all odd spins
from their conditional law and then all new even spins from theirs.
With the original even marginal it is stationary and reversible:
two consecutive even configurations are independent with the same
conditional law given the intervening odd configuration. Write
\(Z_0,\ldots,Z_k\) for this stationary chain. Given \(Z_j\), the next
\(g(Z_{j+1})\) is a function of independent uniforms for the odd and
even updates. Changing one even update changes \(g\) by at most
\(C/A_R\). Changing one odd update changes at most six of those
even samples under the same uniforms, so the same bound with a
larger constant holds for it. Only \(O(R^3)\) uniforms in the
one-step dependency neighborhood can matter. The bounded-difference
exponential inequality therefore gives
\[
 g(Z_{j+1})-Qg(Z_j)
 \quad\text{conditional sub-Gaussian scale }C/\sqrt{\chi_R}.
\]
The reversed chain has exactly the same property. The forward and
backward martingale sums \(M_+,M_-\) over \(k\) edges have \(L^p\)
norm at most \(C_p\sqrt{k/\chi_R}\) after iterating the conditional
exponential estimates. Their exact difference is
\[
  M_+-M_-=(g+Qg)(Z_k)-(g+Qg)(Z_0).
\]
At any stationary one-step time, \(g(Z_{j+1})-g(Z_j)\) also has
sub-Gaussian scale \(C/\sqrt{\chi_R}\): conditional on the
intervening odd spins it is the difference of two independent
identically distributed bounded-difference functions of even spins.
Conditional Jensen onto \(Z_j\) shows
\(\|Qg-g\|_p\le C_p/\sqrt{\chi_R}\). Subtract the endpoint
coboundaries in the martingale identity and use conditional Jensen
onto \(Z_0\). This gives
\(\|Q^k g-g\|_p\le C_p\sqrt{(k+1)/\chi_R}\), proving (3). It
uses no mixing rate or time-scale exponent of the original dynamics.

## A local variance criterion with the probes held fixed

All original and transformed probes have uniform moments of each
fixed order, by the original ferromagnetic moment bound and Jensen.
Using (3) and Hölder on the finitely many legs of (2) gives
\[
 \left|\operatorname{Cov}(S_R,\prod_i X_i)
        -\operatorname{Cov}(S_{R,k},\prod_i X_i)\right|
     \le C\,\|S_{R,k}\|_2\sqrt{(k+1)/\chi_R}.                 \tag{4}
\]
This is an estimate for fixed original probes, not a redefinition
of the Ward test after every layer. All finite-volume identities
and estimates pass to the critical free state by first exhausting
at fixed \(R,k\); the needed observable neighborhoods remain finite.
Along the actual SQ scales \(\chi_R\gtrsim R^{3/2}\), so \(k\) a
sufficiently small positive multiple of \(R\) is allowed and the
factor in (4) is \(O(R^{-1/4})\). In particular a bounded smoothed
score recovers the same buffered responses with the same magnetic
normalization. Even \(o(R^{1/4})\) norm suffices for the error to
vanish. No corresponding bound on the variance of the bare score
is needed. The covariance with a single nontrivial product also
gives a lower bound for the smoothed norm by (2).

The exact variance to estimate is
\[
      \|S_{R,k}\|_2^2
       =\big\langle P_E S_R,Q^{2k}P_E S_R\big\rangle .
\]
It is an original even-score autocovariance. For a compact bounded
per-bond score the previous Lebowitz bound gives
\(\|P_E S_R\|_2\le C R^2\). Since \(Q\) is a positive self-adjoint
contraction on even functions, the contribution of eigenvalues
\(\lambda\le 1-4\log R/k\) to the *norm* of \(S_{R,k}\) is
\(O(R^{-2})\) for \(k\asymp R\). The spectral cutoff is only an
analysis of the required variance, not part of the construction:
\(Q^kP_E S_R\) itself, unlike a sharp spectral projection, has the
stated support. Thus the remaining estimate concerns the actual
even score's spectral weight within \(O(\log R/R)\) of one. It is
not supplied by (3). In particular this smoothing neither proves
the Ward normalization of the bare score nor implies magnetic
inheritance of a bounded local limit.
