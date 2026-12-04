# Native norm and Schmidt rank in positive crossing

Let \(A-\Gamma Z=I\) on a \(D\)-dimensional bipartite space, with
\(A,Z\succeq0\). First we give two inequalities applying to every
such identity. Then we bound the native norms in the positive
[energy-shell construction](adaptive-transport.md), retaining its
crossed rank exponent \(1.73452705\) and exact physical first output
at every energy.

## Universal lower bounds

Write \(r=\operatorname{rank}A\). One always has
\[
 \|A\|\ge D/r,\qquad
 \|Z\|\ge\frac{2}{r}\big[D-r+\sqrt{D(D-r)}\big].                    \tag{1}
\]
Indeed \(\operatorname{Tr}A=D+t\) and
\(\operatorname{Tr}A^2=D+2t+\operatorname{Tr}Z^2\), where
\(t=\operatorname{Tr}Z\). The second equality uses the Hilbert–Schmidt
isometry of partial transpose. Use
\((D+t)^2/r\le\operatorname{Tr}A^2\) and
\(\operatorname{Tr}Z^2\le t\|Z\|\). If \(t>0\) the resulting lower
bound on \(\|Z\|\) is
\([D(D-r)/t+2(D-r)+t]/r\). Minimize over \(t>0\).
If \(t=0\), \(A=I\). The second inequality is attained at \(D=4,r=3\)
by the qubit swap \(A=I+F,\ Z=2|\Phi\rangle\langle\Phi|\) for the
normalized Bell vector. In particular both norms cost at least
\(d(L)^{2-2^{2/3}+o(1)}\) on balanced scalar shells at the physical
first-rank upper exponent.

There is also a necessary condition on the entanglement of the
individual output rows. Suppose \(A-\Gamma Z=I+H\) with
\(\|H\|\le\eta<1\), and write
\(A=\sum_i|u_i\rangle\langle u_i|\),
\(Z=\sum_j|v_j\rangle\langle v_j|\).
For Schmidt ranks \(s_i=\mathrm{SR}(u_i),t_j=\mathrm{SR}(v_j)\),
\[
 \sum_i\binom{s_i+1}{2}\ \ge\ (1-\eta^2)D,\qquad
 \sum_j\binom{t_j}{2}\ \ge\ D-r .                                   \tag{2}
\]
A partially transposed rank-one outer product of Schmidt rank \(s\)
has \(s(s+1)/2\) positive and \(s(s-1)/2\) negative eigenvalues.
This follows by diagonalizing the exchanged pairs in its Schmidt
basis. Positive and negative inertia are each subadditive under
addition. The compression of \(\Gamma Z=A-I-H\) to \(\ker A\) is
strictly negative. Also \(\Gamma A=I+Z+\Gamma H\); on its
nonpositive spectral subspace the Hermitian compression of
\(\Gamma H\) is at most \(-I\), and
\(\|\Gamma H\|_F\le\eta\sqrt D\). Its dimension is at most \(\eta^2D\).
This proves (2). For \(A=I+F\) on two equal \(d\)-dimensional legs
and \(Z=d|\Phi_d\rangle\langle\Phi_d|\), the second bound is exact
for every \(d\ge2\). At two rank budgets \(d(L)^{2^{2/3}+o(1)}\), any
factorization with this many rows on each side needs root-mean-square
Schmidt ranks at least \(d(L)^{1-2^{-1/3}+o(1)}\) on both sides.

## Full-shell construction with smaller native norms

Put \(m=d(L)\), \(g(t)=(1+t^{3/2})^{2/3}\), and
\(M=\lceil\log_2m\rceil,\ N=\lceil\log_2d(e)\rceil,\ t=N/M\)
at physical input energy \(e\). All large-shell exponents below
are per external bit. Our maps satisfy uniformly on \(e\le L\),
and hence on their orthogonal direct sum,
\[
 \|A\|\le m^{0.498247+o(1)},\qquad
 \|Z\|\le m^{\,2+\log_2(3/2)-2^{2/3}+o(1)}
          =m^{0.99756145\ldots+o(1)} .                                \tag{3}
\]
The first cut maps into \(H_{L+e}\). The total second rank retains
the bound of [adaptive-transport.md](adaptive-transport.md).

At site \(i\) use the two-mode CCR tensor of external dimension
\(q_i\) and physical dimension two from
[ordered-transport.md](ordered-transport.md), with \(q_i\ge2\) a power
of two. Use \(N\) sites, \(b_0=\sum_i\log_2q_i\le M\) external bits
per block, and \(2^{M-b_0}\) identical external blocks. Write
\[
 \Lambda=\sum_i\log_2(1+1/q_i),\qquad
 B=-\sum_i\log_2(1-1/q_i+2/q_i^2),\qquad k=b_0-\Delta .
\]
For a uniform binary code of dimension \(k\) on one block, the rank
mean on the full tiled space and the norms obey
\[
 \mathbb E r_A\le 2^M(2^\Lambda+2^{\Delta-B}),\quad
 \|A\|=2^k,\quad
 \mathbb E\|Z\|\le 2^{k+\Lambda}.                                     \tag{4}
\]
The all-positive local sector fraction is \((q_i+1)/(2q_i)\); the
remaining dual-word count contributes the local factor
\((q_i^2-q_i+2)/(2q_i)\), exactly as in the mixed-code first moment.
Each nonzero codeword with support \(S\) contributes
\(\prod_{i\in S}q_i/(q_i-1)\) to the largest crossed eigenvalue.
All these local support projections commute and have a common
maximizer. Averaging the codeword indicator costs at most
\(2^{k-b_0}\); the complete word sum factorizes with site factors
\(1+q_i\). These are the last estimates in (4). A direct sum adds
ranks and preserves the maximum norm.

Physical input compression can use any product isometry \(U\otimes V\).
Compress \(A\) by \(U\otimes V\) and \(Z\) by
\(\bar U\otimes V\) when \(\Gamma\) transposes the external leg.
The Gram identity follows by transposing its external matrix units,
and both compressions decrease or preserve the rank and norm.

Let \(D_e=d(L+e)\). Ensure \(2^{M+\Lambda}\le D_e/8\) and use
\(\Delta=\min(b_0,\lfloor\log_2(D_e/(8\,2^M))+B\rfloor)\) when
nonnegative. Some code obeys each of the three bounds on \(r_A\),
\(r_Z\), and \(\|Z\|\) within a factor four of its mean upper bound.
In particular \(r_A\le D_e\). For \(r_Z\) use the same codeword
support sum as before whenever \(t\ge0.3\); on other shells use the
dimension bound \(m d(e)\) after real coordinate compression. Embed
the first range isometrically into \(H_{L+e}\). Finite failures of
the budget tests can use ordinary Fock multiplication, since all
tests eventually pass in the regimes specified below.

### At \(0.3\le t\le1\)

Use the least number \(j\) of four-symbol sites that meets the floor
test, with the other sites two-symbol. The asymptotic fraction of
four-symbol sites per external bit is the earlier
\[
 u(t)=\max(0,[1+at-g(t)]/b),\quad
 a=\log_2(3/2),\ b=\log_2(6/5).
\]
For \(t\ge1/2\) the availability of these sites was proved in
[adaptive-transport.md](adaptive-transport.md). On \(0.3\le t\le1/2\)
one may use up to \(j=N\) sites. The all-four floor fits with strict
exponential slack since \(g(t)-1\ge0.6t^{3/2}\) there and
\(\log_2(5/4)<0.6\sqrt{0.3}\). The limiting \(k/M\) is
\[
 k(t)=1+t-g(t)+\log_2(7/4)u(t).
\]
It lies between zero and \(t+u(t)\), so the finite choices fit the
block. The previous increasing crossed-rank estimate holds over
this extended range. For the native norm, (4) gives upper exponent
\[
  1+(1+a)t-g(t)+\log_2(35/24)u(t).
\]
Both branches increase: the derivative on the corrected branch
is at least \(1+a-2^{-1/3}+
(\log_2(35/24)/b)(a-2^{-1/3})>0\).
At the balanced endpoint this gives the second exponent of (3).
For the creation norm, the uncorrected branch \(1+t-g(t)\) is at
most \(2-g(1)\). On the corrected branch let
\(C=\log_2(7/4)/b,\ v=(1+Ca)/(1+C)\).
Hölder gives \(g(t)\ge(1-v^3)^{1/3}+vt\). Thus \(k(t)\) is at most
\((1+C)(1-(1-v^3)^{1/3})=0.49824671\ldots\).

### At \(0.12\le t<0.3\)

Use four-symbol and eight-symbol sites, taking the fewest eight-symbol
sites allowed by the floor. Their maximum possible block size is
\(3N\le0.9M\). Put \(\lambda_q=\log_2(1+1/q)\) and
\(b_q=-\log_2(1-1/q+2/q^2)\).
The all-eight floor fits since \(\lambda_8<0.6\sqrt{0.12}\). The
limiting eight-symbol count divided by \(M\) is
\(w=(1+\lambda_4 t-g(t))_+/(\lambda_4-\lambda_8)\).
The creation norm exponent is bounded by the positive part of
\[
 1-g(t)+(2-b_4)t+(1+b_4-b_8)w .
\]
The branch \(w=0\) is increasing and at \(t=0.3\) is below \(0.44\).
On the corrected branch take
\(C=(1+b_4-b_8)/(\lambda_4-\lambda_8)\) and
\(v=(2-b_4+C\lambda_4)/(1+C)\). The same Hölder argument gives
\((1+C)(1-(1-v^3)^{1/3})<0.366\).
The crossed norm exponent is bounded by this creation estimate
(using \(0.44\) for both branches) plus \(0.3\lambda_4<0.097\).

### At \(t<0.12\)

If \(e>\sqrt L\), use the common symbol size
\(q=2^{\lceil\log_2(5/(2\sqrt t))\rceil}\).
Then \(b_0/M\le t\log_2(5/\sqrt t)<0.463\). The floor overhead
\(\Lambda/M=t\log_2(1+1/q)\le [2/(5\log 2)]t^{3/2}<0.578t^{3/2}\).
For positive limiting \(t\), strict floor slack follows again from
\(g(t)-1\ge0.6t^{3/2}\). For \(t\to0\), the quantitative shell
estimate of [ordered-transport.md](ordered-transport.md) gives
\(\log_2(D_e/2^M)=(2/3+o(1))t^{3/2}M\), which tends to infinity
since \(e>\sqrt L\). The floor therefore fits uniformly by
subsequences. If \(\Delta<b_0\) then \(\Delta\ge\Lambda-O(1)\)
eventually, so both native norms cost at most \(O(2^{b_0})\)
after simultaneous code selection. If \(\Delta=b_0\), \(Z=0,A=I\).

Finally all \(e\le\sqrt L\) may use ordinary Wick multiplication.
Each creation row of the monomial coefficient matrix has disjoint
column support from all other rows. Its squared norm counts assignments
of physical particles inside a combined occupation with at most
\(2(L+e)\) particles. Thus
\(\|A\|\le\sum_{j\le2e}\binom{2(L+e)}j\).
For the partial transpose on two legs,
\(\|\Gamma A\|\le d(e)\|A\|\), since transposing on the smaller
leg has operator-norm amplification at most that leg's dimension.
Indeed each physical block has norm at most \(\|A\|\), their
transposition preserves this bound, and block row and column sums
cost at most \(d(e)\). Transposing the other leg amounts to an
additional full transpose with the same norm.
As \(I+Z=\Gamma A\) and \(Z\succeq0\), both norms here are
\(d(L)^{o(1)}\). Direct sums complete (3).

The [verifier](../script/verify_positive_rank_gap.py) checks (1)–(2)
in exact examples, enumerates mixed alphabets and simultaneous
code budgets, and evaluates the constants of (3). The
[record](../output/positive-rank-gap-verification.json) gives the checks.
