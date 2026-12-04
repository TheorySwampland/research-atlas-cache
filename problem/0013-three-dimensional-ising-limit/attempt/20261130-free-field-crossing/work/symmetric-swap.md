# Exact signed rank tradeoff for permutation-invariant partial swaps

Give both legs \(n\) qubits, so each has dimension \(2^n\).
Let \(F_i\) swap the two qubits at site \(i\), and let \(\Gamma\)
transpose the external leg. Consider \(A-\Gamma Z=I\), where \(A\)
is in the real span of products of the \(F_i\) and is invariant
under simultaneous site permutations. All coefficients may have either
sign. Equivalently, \(A\) commutes with independent local actions
\(U_i\otimes U_i\) and simultaneous site permutations: the two-qubit
representation splits multiplicity-free into its symmetric and
alternating summands, and the symmetries act separately at each site.
This is a symmetry of the artificial qubit labels.

In this class, even allowing both native cuts to be signed, the
smallest common asymptotic rank exponent in base \(2^n\) is
\[
 \boxed{\beta_{\mathrm{sym}}=1.7387234373\ldots .}                   \tag{1}
\]
At first exponent \(2^{2/3}\), the optimal second exponent in the
same signed class is \(1.8449857162\ldots\). Positivity strengthens the
common lower bound to \(1.79248125\ldots\), and the second lower bound
at the physical first-cut budget to \(1.95533\). The [positive code construction](adaptive-transport.md)
uses site-dependent coefficients and has a smaller second upper bound.
The signed matching upper bounds below use real interpolation.

## A binary form for each native spectrum

For one site, the eigenvalues of \(A\) on the symmetric and
alternating exchange sectors are \(a_0,a_1\), with multiplicities
three and one. Thus \(A=(a_0+a_1)I/2+(a_0-a_1)F/2\). Since
\(\Gamma F=2|\Phi\rangle\langle\Phi|\) for the unit Bell vector,
the eigenvalues of \(\Gamma A\), off and on the Bell line respectively,
are \((a_0+a_1)/2,(3a_0-a_1)/2\).

For \(n\) sites let \(a_j\) depend on the number \(j\) of alternating
pairs. Likewise \(z_j\) is the eigenvalue of \(Z\) on exactly \(j\)
Bell lines. Each level has dimension \(v_{n,j}=\binom nj3^{n-j}\).
Set \(P_f(X,Y)=\sum_j\binom nj f_j X^{n-j}Y^j\).
Applying the one-site map on all sites and collecting the symmetric
coefficients gives the exact crossing identity
\[
 P_a\big((X+3Y)/2,(X-Y)/2\big)-P_z(X,Y)=(X+Y)^n .                  \tag{2}
\]
Every real vector \(a\) gives a real Hermitian symmetric swap operator
by using its spectral projectors, so (2) is equivalent to the
original identity in this class. Each rank equals the sum of \(v_{n,j}\)
over the nonzero levels of the corresponding vector.

## Finite support criterion

Suppose the spectrum on each side is allowed only on the levels
below or above a consecutive forbidden interval. Let \(s_A,s_Z\)
be the respective **numbers** of allowed levels, counting both
ends, with \(n+1\) levels in all. There is an exact signed solution
with the allowed supports if and only if
\[
                         s_A+s_Z\ge n+1.                              \tag{3}
\]
To prove this, levels \(0\le j\le l\) in a binary form span
\(X^{n-l}\operatorname{Sym}^l\); levels \(k\le j\le n\) span
\(Y^k\operatorname{Sym}^{n-k}\). An empty end contributes nothing.
After the substitution in (2), the two ends for \(A\) are spanned
by the corresponding spaces at \(X+3Y,X-Y\); the ends for \(Z\)
are at \(X,Y\).

For any linear form \(L\), the annihilator of
\(L^{n-r}\operatorname{Sym}^r\) under degree-\(n\) differential
pairing consists of dual forms with a root of multiplicity at least
\(r+1\) at the point \(L\) of the projective line. Indeed
\(H(\partial_X,\partial_Y)L^n/n!\) is evaluation at that point.
Varying \(L\) and taking the first \(r\) derivatives gives the
other pairings. Multiplicities at distinct points add, so the four
spaces together have dimension \(\min(n+1,s_A+s_Z)\). If this
dimension is smaller than \(n+1\), there is an annihilating dual
form nonzero at the fifth point \(X+Y\): multiply the prescribed
linear vanishing factors and fill any remaining degree by a linear
factor nonzero there. The right side of (2) is then outside their
span. If they span the full space, (2) has a real solution. In the
case of no forbidden levels on one side, that side alone spans the
space. This proves (3).

At a finite rank allowance \(R_i\), any level with \(v_{n,j}>R_i\)
is forbidden. The \(v_{n,j}\) are log-concave in \(j\), so these
levels form a single interval. Criterion (3) is necessary at
allowances \(R_A,R_Z\). When it holds for these allowed levels,
the interpolation solution has ranks at most \((n+1)R_A,(n+1)R_Z\).
This polynomial loss disappears in the exponent.

## Sharp asymmetric exponents

For \(0\le\delta\le2\) write
\[
 w(\delta)=\big|\{p\in[0,1]:D_2(p\Vert1/4)<\delta\}\big|,\quad
 D_2(p\Vert1/4)=p\log_2(4p)+(1-p)\log_2(4(1-p)/3).
\]
Here vertical bars denote interval length. Uniformly in \(j\),
\(\log_2 v_{n,j}=
n[2-D_2(j/n\Vert1/4)]+O(\log(n+1))\), by the binomial bounds.
At an exponent allowance \(\beta\) the forbidden fraction of levels
therefore tends to \(w(2-\beta)\).
For simultaneously attainable signed upper exponents
\(\beta_A,\beta_Z\in[0,2]\) the complete boundary is
\[
                  w(2-\beta_A)+w(2-\beta_Z)\le1 .                    \tag{4}
\]
Necessity follows by applying (3) at arbitrarily small positive
exponent slack. For strict inequality (3) holds at large \(n\)
and gives the desired exponents. At equality one may allow slack
tending to zero sufficiently slowly, by diagonal selection. At the
endpoints one can also take \(A=I,Z=0\) or \(A=0,Z=-I\), with a
zero cut satisfying any rank budget. No PSD assertion is
needed for the interpolation construction.

For equal allowances the forbidden width is one half. The solution
of \(D_2(p\Vert1/4)=D_2(p+1/2\Vert1/4)\) is
\(p=0.0320465269\ldots\). Thus \(\beta_{\rm sym}
=2-D_2(p\Vert1/4)\), which gives (1).
At \(\beta_A=2^{2/3}\) the forbidden interval for the first cut has
endpoints \(0.0002008871\ldots,0.6079920411\ldots\). The complementary
width gives \(2-\beta_Z=0.1550142838\ldots\) on the boundary of (4).

## A stronger constraint when both cuts are positive

If \(a_j,z_j\) are nonnegative, let \(A_n(p),Z_n(p)\) be their
expectations under \(\operatorname{Bin}(n,p)\). Evaluate (2) with
\(X=1-q,Y=q\) to obtain the Bernstein polynomial identity
\[
       A_n(p)=1+Z_n(q),\qquad p+q=1/2.                              \tag{5}
\]
For \(0<p<1/2\), assign mass proportional to
\(a_j\binom njp^j(1-p)^{n-j}\) at \(u=j/n\), and analogously assign
mass using \(z_j,q\) at \(v=j/n\). The two rank allowances restrict
the supports of all subsequential weak limits to the corresponding
closed sets \(h(u)\le\beta_A,\ h(v)\le\beta_Z\), where
\(h(u)=2-D_2(u\Vert1/4)\). A zero crossed cut forces \(A=I\) and
is immaterial to the nontrivial bounds below.

Pass to any subsequence along which the probability measures and
\(c_n=1/A_n(p)\in[0,1]\) converge. Divide (5) at \(p+x/n\) by
\(A_n(p)\). Uniformly in \(j\), the log likelihood ratio of the two
binomial weights equals \(x(u-p)/(p(1-p))+O_x(1/n)\). The crossed
side has the opposite shift. Uniqueness of the Laplace transform on
compact support shows that the limiting law of \((u-p)/(p(1-p))\)
equals the mixture of a mass \(c=\lim c_n\) at zero and weight
\(1-c\) on the law of \(-(v-q)/(q(1-q))\). In particular if
\(h(p)>\beta_A\), then \(c=0\), and some allowed \(u,v\) satisfy
\[
           v=q+\frac{q(1-q)}{p(1-p)}(p-u).                           \tag{6}
\]
All mass on the first side must admit this matching.

At \(p=q=1/4\), (6) gives \(u+v=1/2\) when both cuts have
exponents strictly below two. On \(0\le u\le1/2\) at least one
of \(u,1/2-u\) belongs to \([1/4,1/2]\). Since \(h\) decreases
there, a positive pair must have common exponent at least
\(h(1/2)=1+\tfrac12\log_2 3=1.79248125\ldots\).

At \(\beta_A=2^{2/3}\) let \(l,k\) be the two endpoints of its
forbidden interval, as specified above. Take \(p\) just below
\(p_*=k/(3-2k)=0.34079967\ldots\). Since \(0\le v\), (6) gives
\(u\le 3p/(1+2p)<k\). The only admissible first levels then have
\(0\le u\le l\). As \(p\uparrow p_*\), at least one limiting allowed
second level lies in
\[
 [v_*-q_*(1-q_*)l/(p_*(1-p_*)),v_*],\qquad
 q_*=1/2-p_*,\quad v_*=(3/4-k)/(1-k).
\]
This interval is contained in \([0.361,0.363]\), where \(h\)
decreases. Thus \(\beta_Z\ge h(v_*)\), numerically \(1.95533882\ldots\).
The verifier certifies the weaker rounded bound \(\beta_Z>1.95533\)
using \(l<0.000202\), \(0.6079920<k<0.6079921\) and rational interval
evaluation of the logarithms. In particular \(p_*(1-p_*)>1/5\)
and \(q_*(1-q_*)\le1/4\) give the asserted coarse interval on \(v\).
These two positive lower bounds need no bound on native operator
norms. The matching signed constructions for (4) do not establish
sharpness within the positive class.

As a consequence a positive partial-swap construction with both
exponents at most \(2^{2/3}\) would need exponentially many distinct
site permutations of its cuts. Indeed averaging over \(D_n\) distinct
permutation translates preserves the crossing identity and positivity
and multiplies each rank by at most \(D_n\). The common positive
bound then forces \(\liminf n^{-1}\log_2 D_n\ge
1+\tfrac12\log_2 3-2^{2/3}\) whenever the original rank bounds hold
asymptotically.

The [verifier](../script/verify_symmetric_swap.py) checks the
native tensor transform directly, exhausts finite pairs of rank
thresholds by exact linear algebra, constructs a signed solution
on the first spanning support at each tested size, and computes
the two exponent benchmarks. See the
[verification record](../output/symmetric-swap-verification.json).
