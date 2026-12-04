# Choosing the rectangular code sites by energy

Let \(d(e)=\dim H_e\) be the exact shell dimension of the three-dimensional
scalar, \(W_L=\bigoplus_{e\le L}H_e\), and \(\Gamma\) the transpose on the
external leg. There are positive exact identities on \(H_L\otimes W_L\)
\[
 T^\dagger T-\Gamma Z=I,\qquad T(H_L\otimes H_e)\subset H_{L+e},
 \qquad
 \limsup_{L\to\infty}\frac{\log\operatorname{rank} Z}{\log d(L)}
 \le 4-2^{2/3}-\log_2(8/5)=1.73452704\ldots .                  \tag{1}
\]
The [previous mixed-alphabet construction](ordered-transport.md) gave
\(1.73905654\ldots\) uniformly and (1) on \(e=L\) alone. Tiling some
of the external leg into orthogonal groups extends that balanced upper
bound to the entire physical cutoff. The original native norm bounds
continue to hold:
\[
 \|T^\dagger T\|\le d(L)^{1+o(1)},\qquad
 \|Z\|\le d(L)^{\,3-2^{2/3}+o(1)}.                              \tag{2}
\]
The second cut uses an abstract graded output. The estimates concern
on-shell linear maps; there is no imposed spacetime locality.

## Finite rank budgets

Put \(M=\lceil\log_2d(L)\rceil\), \(N=\lceil\log_2d(e)\rceil\le M\),
\(V=2^{M+N}\) and \(D=d(L+e)\). For \(2N<M\) keep the low-energy
construction of [ordered-transport.md](ordered-transport.md), including
its norm refinement. Suppose \(2N\ge M>0\). Choose \(j\) four-symbol
sites and \(N-j\) two-symbol sites with \(0\le j\le M-N\). The external
leg on one block has \(N+j\) bits. Take the orthogonal direct sum over
\(2^{M-N-j}\) blocks to cover the padded external space. Use the same
local code on every block. Both positive Grams are direct sums, so the
native ranks add and the norms take the maximum. Coordinate compression
to the actual input dimensions preserves the identity and positivity.

The code on one block is a binary subspace of dimension \(K\) in
\(\mathbb F_2^{N+j}\). The mean rank bounds after summing all blocks
follow by multiplying (5) of [ordered-transport.md](ordered-transport.md)
by the number of blocks:
\[
 \mathbb E r_A \le F(j)+ V 2^{-K}(7/4)^j,\qquad
 \mathbb E r_Z \le V 2^{K-N-j}(5/4)^{N-j}(17/8)^j,\qquad
 F(j)=2^{M-N}3^N(5/6)^j.                                         \tag{3}
\]
Choose the least admissible \(j\) with \(F(j)\le D/6\), and then set
\[
 K=\left\lceil\log_2[6V(7/4)^j/D]\right\rceil .
\]
If either choice is unavailable, use ordinary Fock multiplication
in this energy block. For a good choice take a code with both ranks
at most three times the right sides of (3), by Markov's inequality.
Then \(r_A\le D\), so a physical factor \(T_e\) exists by isometric
embedding into \(H_{L+e}\). Codes can be chosen by finite enumeration.
Distinct \(e\)'s have orthogonal output shells.

## The worst energy ratio

Let \(N/M\to t\in[1/2,1]\) along a sequence of growing cutoffs and
\(g(t)=(1+t^{3/2})^{2/3}\). The scalar shell asymptotics give
\(\log_2 D/M\to g(t)\). With \(a=\log_2 3-1\) and
\(b=\log_2(6/5)\), the minimum choice satisfies
\[
 j/M\to u(t)=\max\{0,(1+at-g(t))/b\}.
\]
Indeed at the upper endpoint \(j=M-N\) the exponent of \(F(j)\) is
\((2t-1)\log_2 3+(1-t)\log_2 5\), strictly below \(g(t)\) on the
entire compact interval as proved in the previous construction.
The geometric step factor \(5/6\) then gives the asserted minimum.
The rate \(K/M\) tends to
\(1+t-g(t)+u(t)\log_2(7/4)\). It is positive since \(g(t)<1+t\),
and is strictly below \(t+u(t)\) since \(g(t)>1\). Compactness
ensures the finite tests hold for all \(2N\ge M\) once \(L\) is
sufficiently large.

Substituting \(K\) in the second rank bound of (3) gives the exponent
\[
 R(t)=2+(1+\log_2(5/4))t-g(t)+\log_2(119/80)u(t).                \tag{4}
\]
This is the maximum of two strictly increasing functions. For the
branch with \(u=0\), the derivative is at least
\(1+\log_2(5/4)-2^{-1/3}>0\). For the affine correction before the
positive part in \(u\), the derivative is at least
\[
 1+\log_2(5/4)-2^{-1/3}
  +\frac{\log_2(119/80)}{\log_2(6/5)}(a-2^{-1/3})>0.07 .
\]
These estimates use \(g'(t)=\sqrt t/(1+t^{3/2})^{1/3}\le2^{-1/3}\).
Since \(u(1)=0\), the upper bound (4) takes its maximum at the
balanced endpoint. On \(2N<M\), the original rank bound after
compression is \(d(L)d(e)\le d(L)^{3/2+o(1)}\). The polynomial
number of input energies does not change the exponent. This proves
(1). This endpoint maximizes the estimate; an optimality statement
for positive crossing would require a lower bound.

The code-block norms satisfy \(\|A\|\le2^K\),
\(\|Z\|\le2^K 2^{N-j}(4/3)^j\), by the local projector norms.
The latter upper exponent is \(1+2t-g(t)+\log_2(7/6)u(t)\).
Its two branches are increasing by the same derivative test, with
lower bound \(2-2^{-1/3}+
[\log_2(7/6)/b](a-2^{-1/3})>1\) for the corrected branch.
At \(t=1\) the upper exponent equals \(3-2^{2/3}\), and \(K\le M\).
Together with the unchanged low-energy sector this proves (2).

The [verifier](../script/verify_adaptive_transport.py) enumerates small
mixed codes and block multiplicities, checks both exact expectation
bounds and the endpoint estimates, and exercises the finite choice of
rectangle size. Its [record](../output/adaptive-transport-verification.json)
includes the numerical constants of (1) and (2).
