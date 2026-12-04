# An ordered positive identity with exact physical energy transport

Let \(H_e\) be the exact energy-\(e\) Fock space of the ordinary 3D
free scalar, \(d(e)=\dim H_e\), and \(W_L=\bigoplus_{e\le L}H_e\).
For every half-integer \(L\) there are maps \(T_L\) and positive
operators \(Z_L\) on the indicated input with
\[
 T_L^\dagger T_L-\Gamma Z_L=I_{H_L\otimes W_L},
 \qquad T_L(H_L\otimes H_e)\subset H_{L+e}.
 \tag{1}
\]
Here \(\Gamma\) transposes the external occupation basis. The first
rank is bounded by \(\sum_{e\le L}d(L+e)\); on each exact physical
input shell it is at most \(d(L+e)\), with no prefactor. The second
rank satisfies
\[
 \limsup_{L\to\infty}\frac{\log\operatorname{rank} Z_L}{\log d(L)}
 \le 1.739057 .
 \tag{2}
\]
The unmodified central space has exponent two in these units. The
shifted physical rank target for the second cut has exponent
\(2^{2/3}=1.587401\ldots\). The construction supplies exact energy
transport and positivity; the isometries between code coordinates
and states of a shell depend on the cutoff. It gives an abstract
graded second factor through \(\operatorname{ran}Z_L^{1/2}\).
Its derivation does not identify local field operators or a prescribed
physical energy shift for the second factor.

## Two elementary positive pairs

Use one local space with external dimension \(q\) and physical dimension
two for \(q\in\{2,4\}\). Enumerate the external basis by occupations of
\(q-1\) bosons in two oscillator modes. The physical label is the
single inserted mode. Thus the local creation map is
\[
 C(\alpha,i)=\sqrt{\alpha_i+1}\,|\alpha+e_i\rangle.
\]
Write \(A_0=C^\dagger C\). Rows of \(C\) are orthogonal, and their
squared norm equals \(q\), the outgoing total occupation. Thus
\(A_0=qP\) for a projection of rank \(q+1\). The oscillator
commutator gives \(\Gamma(A_0-I)=G_0\succeq0\): in this real basis
it is the Gram of the corresponding annihilation map
\((\alpha,i)\mapsto\sqrt{\alpha_i}|\alpha-e_i\rangle\).
That map is onto the occupancies of \(q-2\) bosons, hence has rank
\(q-1\). These are finite auxiliary spaces.

Set \(B=(A_0-I)/(q-1)\). Its eigenvalues are \(1\) and
\(-1/(q-1)\), with positive-sector fraction
\(a_q=(q+1)/(2q)\). Its partial transpose is positive with support
fraction \(b_q=(q-1)/(2q)\). At \(q=2\), \(B\) is the swap of
two qubits. At \(q=4\) the two legs have dimensions four and two.

## One binary linear code for two local dimensions

Use \(n_2\) two-symbol sites and \(n_4\) four-symbol sites. A symbol
at a site of size \(q\) is an element of \(\mathbb F_2^{\log_2 q}\).
The additive code ambient space has binary dimension
\(M=n_2+2n_4\). The physical leg has \(N=n_2+n_4\) bits, and the
two-leg dimension is \(V=2^{M+N}\). For a word \(u\), let \(B(u)\)
be the tensor product with \(B\) on its nonzero sites and the identity
on the others. For a \(K\)-dimensional binary subspace \(\mathcal C\)
of the ambient space, set
\[
 A=\sum_{u\in\mathcal C}B(u),\qquad
 Z=\sum_{u\in\mathcal C\setminus\{0\}}\Gamma B(u).
 \tag{3}
\]
Then \(A-\Gamma Z=I\) and \(Z\succeq0\) term by term.
To see \(A\succeq0\), fix a simultaneous sign sector of the local
\(B\)'s, with negative set \(S\). Draw an auxiliary binary word
\(y\), zero off \(S\), with each \(y_i\) uniform over all \(q_i-1\)
nonzero symbols on \(S\), independently. Its Fourier expectation
\(\mathbb E(-1)^{u_i\cdot y_i}\) at a negative site takes values
\(1,-1/(q_i-1)\) depending on whether \(u_i=0\) or \(u_i\ne0\).
Summing characters over the subspace in (3), the eigenvalue there is
\[
 2^K\,\Pr\{y\in\mathcal C^\perp\mid S\}.
 \tag{4}
\]
The full support of \(y\) is exactly \(S\). A positive sign-sector
eigenvalue therefore requires that some dual word has support \(S\).
The crossed Gram is supported on the union, over nonzero codewords,
of the local crossed support on all their active sites.

For a uniformly random dimension-\(K\) code the two rank expectations
obey
\[
\begin{aligned}
 \mathbb E\operatorname{rank}A
 &\le 3^{n_2}5^{n_4}+V 2^{-K}(7/4)^{n_4},\\
 \mathbb E\operatorname{rank}Z
 &\le V 2^{K-M}(5/4)^{n_2}(17/8)^{n_4}.                \tag{5}
\end{aligned}
\]
Indeed the all-positive sector always contributes the first term.
For any nonzero \(y\), the probability of membership in the dual is
\((2^{M-K}-1)/(2^M-1)\le2^{-K}\). The number of possible nonzero
values of \(y\) on a given support is \(\prod_{i\in S}(q_i-1)\).
Average the resulting union bound using local sign multiplicities.
The local factor is \(a_q+(1-a_q)(q-1)\), equal to \(1\) and \(7/4\)
for \(q=2,4\). For a nonzero primal word, code membership probability
is at most \(2^{K-M}\). Summing its crossed support over words yields
local factors \(1+(q-1)b_q=5/4,17/8\). These computations give (5).
Markov's inequality provides a single code for which both ranks
are bounded by three times their respective right sides. A finite
exhaustive selection in a fixed order of binary subspaces suffices.

## Fitting the creation output one energy at a time

Fix \(e\le L\), put \(m=d(L),n=d(e)\), and let
\[
 M=\lceil\log_2m\rceil,\quad N=\lceil\log_2 n\rceil,\qquad
 D=d(L+e).
\]
The ground occupation gives an injection from every lower exact shell
to every higher exact shell, so \(N\le M\). On \(2N\ge M>0\), use
\(n_2=2N-M,\ n_4=M-N\). On the padded qubit coordinates choose
\[
 K=\left\lceil\log_2\frac{6V(7/4)^{n_4}}{D}\right\rceil .               \tag{6}
\]
Use the code when \(0\le K\le M\) and \(3^{n_2}5^{n_4}\le D/6\).
Equation (5) and the simultaneous choice now give
\(\operatorname{rank}A\le D\). Embed the actual two input bases into
the padded external and physical bases by real coordinate injections
and take the product compression of both Grams. Partial transpose
commutes with this compression. Realizing the compressed \(A^{1/2}\)
in \(H_{L+e}\) by any isometry of its range gives \(T_e\).
If any of these tests fails, use the original exact normalized
bosonic shell multiplication and its crossed Gram on \(H_L\otimes H_e\);
this includes the vacuum. The original map lands in \(H_{L+e}\)
by energy conservation, with crossed rank at most \(mn\).
Since different \(e\)'s land at distinct energies, direct summation
gives (1) on the entire physical cutoff.

To estimate the output rank budgets uniformly, write \(g(t)=(1+t^{3/2})^{2/3}\).
On every large-shell subsequence with \(N/M\to t\in[1/2,1]\),
the [Fock asymptotics](energy-shell-rank.md) imply
\(\log_2D/M\to g(t)\) and \(e/L\to t^{3/2}\).
The exponent of the first creation term is
\[
 a(t)=(2t-1)\log_2 3+(1-t)\log_2 5 .
\]
On this interval \(g'(t)\le2^{-1/3}<\log_2(9/5)=a'(t)\);
the smallest gap is \(g(1)-a(1)=2^{2/3}-\log_2 3>0\).
The limit of \(K/M\) is \(1+t-g(t)+(1-t)\log_2(7/4)\).
It is positive since \(g(t)<1+t\), and smaller than one since
\(t+(1-t)\log_2(7/4)\le1<g(t)\).
Compactness therefore ensures the two finite budget tests hold
uniformly for \(2N\ge M\) at sufficiently large \(L\).

Substitute (6) into the second inequality of (5). With
\(\ell=\log_2(5/4)\), \(v=\log_2(119/32)\), and
\(b=2+2\ell-v\), the upper exponent on a code shell is
\[
 1-\ell+v+b t-g(t).
\]
For \(0<b<1\), Hölder's inequality pairs
\(((1-b^3)^{1/3},b)\) with \((1,t)\) to give
\(g(t)\ge(1-b^3)^{1/3}+bt\). Thus the code-shell exponent is at most
\[
 \boxed{\kappa=1-\ell+v-(1-b^3)^{1/3}
             =1.73905653628844\ldots.}                                  \tag{7}
\]
On \(2N<M\), the original Gram costs exponent at most \(3/2\).
There are at most \(2L+1\) input energies, so their sum keeps the
upper exponent (7). The base of the logarithm cancels in (2).

For comparison, on \(e=L\) alone (5) uses only swaps, and (6) gives
the smaller crossed upper exponent
\(4-2^{2/3}-\log_2(8/5)=1.734527\ldots\).
Using the physical size \(d(L+e)\) at intermediate \(e\) requires
the rectangular four-symbol sites in this estimate. The encoded
creation map and the output isometry can vary with \(e,L\). It is a
positive identity of the same two cuts as in the tensor paper, with
the symmetry of ordinary bosonic multiplication replaced by code
symmetries.

## Uniform native norm control

One can also choose the maps in (1) to obey
\[
 \|T_L^\dagger T_L\|_{\rm op}\le d(L)^{1+o(1)},\qquad
 \|Z_L\|_{\rm op}\le d(L)^{3-2^{2/3}+o(1)} .                     \tag{8}
\]
For the code shells, (4) gives \(\|A\|=2^K\) before compression.
The annihilation rows are orthogonal with squared norm \(q\), by
summing \(\beta_i+1\) over the two possible inserted particles at
each output \(\beta\). Thus \(\Gamma B\) equals \(q/(q-1)\) times
a projection. The largest eigenvalue in the commuting positive sum
for \(Z\) occurs when every site is in its local support, giving
\[
 \|Z\|=\sum_{u\ne0,\ u\in\mathcal C}
       \prod_{i:u_i\ne0}q_i/(q_i-1)
 \le 2^K\,2^{n_2}(4/3)^{n_4}.
\]
After (6) the exponent on the right, per external bit, is
\[
 k(t)+(2t-1)+(1-t)\log_2(4/3),\qquad
 k(t)=1+t-g(t)+(1-t)\log_2(7/4).
\]
Its derivative is \(3-\log_2(7/3)-g'(t)>0\), so its maximum is
\(3-g(1)\). Real input compression preserves both norm bounds.

Here is a low-energy choice implementing (8). Keep the original
multiplication for \(e\le\sqrt L\). Its creation Gram has trace at
most \(d(L)d(e)\binom{2L+2e}{2e}=d(L)^{1+o(1)}\) uniformly there:
each occupation multiplier squared is at most the binomial counting
all assignments of the physical particles, using the bounds \(2L,2e\)
on particle numbers. The positive crossed Gram has smaller trace by
(1). Finite initial shells can likewise use the original choice.

For \(e>\sqrt L\) and \(2N<M\), set \(q_* = m^{1/N}\), \(q=\lfloor
q_*\rfloor\ge4\). Use \(N\) two-mode bosonic sites of external
dimensions \(q_j\in\{q,q+1\}\) and physical dimension two. Choose
as few \(q+1\)'s as necessary to make \(P=\prod_j q_j\ge m\);
then \(P\le(1+1/q)m\). On their tensor product use
\[
 A=\bigotimes_j A_{0,j},\qquad Z=\bigotimes_j(I+G_{0,j})-I .
\]
The local commutator proof works for every integer \(q_j\ge2\).
Both Grams are positive, \(\|A\|=P\),
\(\|Z\|=\prod_j(1+q_j)-1\), and
\[
 \operatorname{rank}A=\prod_j(q_j+1)\le m(1+1/q)^{N+1}.          \tag{9}
\]
The native rank is at most \(mn\) after coordinate compression.
If (9) fits \(D\), use these maps. Otherwise use the original maps.

To verify that (9) always fits at sufficiently large \(L\), the
[local partition estimate](adaptive-marker.md) gives the refinement
\(\log d(x)=c_3x^{2/3}+O(\log(x+2))\). Indeed, in doubled units
\(\log F(e^{-\beta})=\sum_{r\ge1}S(r\beta)/r
=\zeta(3)/(2\beta^2)+O(\log(1/\beta))\): expand
\(S(z)=1/(2z^2)+O(1)\) for \(z\le1\) and sum its exponential tail.
Taking the canonical upper bound at the leading saddle gives the
upper estimate. At the exact mean saddle \(\beta\asymp x^{-1/3}\),
the probability of the mean lattice point is inverse polynomial
by the Fourier proof in that note. The lower estimate follows by
bounding \(2x\beta+\zeta(3)/(2\beta^2)\) below by its infimum.

Write \(t'=N/\log_2m\le1/2\). For a fixed positive ratio limit \(t\),
the logarithmic overhead in (9) per external bit stays strictly
below \(g(t)-1\). To check the small constant gap, for all \(t'\le1/2\)
one has \(g(t')-1\ge 0.6(t')^{3/2}\) by the derivative of
\((1+s)^{2/3}\) on \(0\le s\le2^{-3/2}\). When \(t'\ge0.3\),
\(\log_2(1+1/q)\le\log_2(5/4)<0.6\sqrt{0.3}\).
When \(t'\le0.3\), use \(q\ge2^{1/t'}/2\) to bound this logarithm
by \(2\,2^{-1/t'}/\log 2<0.53\sqrt{t'}\); the ratio to \(\sqrt{t'}\)
increases on this interval. For a sequence \(t'\to0\), (9) costs
only \(o((t')^{3/2}\log m)\) above \(\log m\).
The refined count gives \(t'\sim(e/L)^{2/3}\) and
\[
 \log[D/m]\sim (2c_3/3)e L^{-1/3}
\]
on those sequences, since \(e>\sqrt L\) makes the \(O(\log L)\)
remainder negligible. This proves the uniform fit by subsequences.
The low-shell \(\|Z\|+1\le D\) has exponent at most
\(g(1/2)<3-2^{2/3}\). Combining the three regimes proves (8)
without changing (2). Both estimates are in the orthonormal
central metric.

The [verifier](../script/verify_ordered_transport.py) checks the local
commutator and output ranks, exact mixed-code spectra, finite counting
bounds and the physical shell embedding in small dimensions. The
[record](../output/ordered-transport-verification.json) distinguishes
the finite examples from the asymptotic estimate.
