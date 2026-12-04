# Resolving two-particle multiplicity with four positive insertions

The presence of a state at the Gaussian two-particle energy alone need
not account for the full four-point matrix. We give a finite test for
its *multiplicity visible to pairs*. It works in a prescribed radial
interval and permits arbitrary physical spectral weight below and above
the band being tested. In three dimensions, twelve positive pair probes
resolve twelve independent states at energy \(2\delta+2\) of a long
generalized-free scalar. The ordinary free scalar retains eleven.

## Transfer matrix of the pair

Use positive conformal radial quantization, scalar dimension
\(\delta>1/2\), two-point normalization \(|x-y|^{-2\delta}\), and
the Lebowitz sign in the candidate theory. Take \(d\) real pair states
\(\Psi_i\) prepared by two nonnegative disjoint smooth bumps strictly inside
the unit sphere, away from the origin. Normalize their common vacuum
overlap to one separately for each pair. Subtract the vacuum from
their radial Gram. Let \(F_{ij}(r)\) and \(W_{ij}(r)\) denote the resulting
physical and Wick matrices. Equivalently use the construction and
positive Kelvin weights in [annular-crossing.md](annular-crossing.md)
with different pairs at the two ends. The difference
\(D_{ij}(r)=W_{ij}(r)-F_{ij}(r)\ge0\) is an entrywise assertion
about four ordinary nonnegative test functions. Each matrix separately
has a positive spectral measure in the radial energy.

Fix \(0<r_-<r_+<1\). Let \(M_F,M_W\) denote these positive matrix
measures *including* the weight \(r_+^\lambda\), so
\(F(r_+)=M_F([0,\infty))\). In particular
\(\|M_F([0,\infty))\|\le C=\operatorname{Tr}W(r_+)\), by diagonal
Lebowitz and positivity. Fix a target atom \(\lambda_*>0\) of the Wick
measure with weight matrix \(A=M_W(\{\lambda_*\})\), and a band
\(B=[\lambda_*-g,\lambda_*+g]\) with \(0<g<\lambda_*\).
All entries of \(A\) and \(C\) are supplied by two-point data of
the Gaussian reference, including the packet normalizations.

## A positive filter for an interior band

For \(N\ge2\) set \(q=(r_-/r_+)^{1/(N-1)}\),
\(t(\lambda)=\arccos(2q^\lambda-1)\), \(t_*=t(\lambda_*)\), and
\[
 f_N(u)=N^{-2}\left|\sum_{j=0}^{N-1}e^{iju}\right|^2,\qquad
 p_N(q^\lambda)=
 \frac{f_N(t(\lambda)-t_*)+f_N(t(\lambda)+t_*)}{1+f_N(2t_*)}
 =\sum_{j=0}^{N-1} c_j q^{j\lambda}.
\]
The cosine expansion of the two Fejér kernels cancels the sine terms
and gives a polynomial of degree at most \(N-1\) in \(q^\lambda\).
It is nonnegative throughout the spectrum and equals one at the atom.
Write \(d_N=\min\{t_*-t(\lambda_*-g),t(\lambda_*+g)-t_*\}\). On all
energies the filter is bounded by \(U_N=1+
 [N^2\min\{\sin^2(t_*/2),\cos^2(t_*/2)\}]^{-1}\). Outside \(B\) it
is at most \(\epsilon_N=2/[N^2\sin^2(d_N/2)]\). These follow from
\(f_N(u)\le\min(1,[N\sin(u/2)]^{-2})\) and
\(\sin((t+t_*)/2)\ge|\sin((t-t_*)/2)|\) for \(t,t_*\in[0,\pi]\).
For a fixed band of positive width, \(d_N\) is a positive constant
times \(N^{-1/2}(1+o(1))\), since
\(t(\lambda)=2\arcsin\sqrt{1-q^\lambda}\).
Thus \(\epsilon_N=O(1/N)\) and \(U_N=1+O(1/N)\) on the fixed
physical radial interval.

Suppose every measured deficit at the \(N\) radii \(r_+q^j\) is at
most \(b\). With the native packet coordinates above, the following
matrix inequality holds:
\[
 U_N M_F(B)\ \succeq\ A-
       [C\epsilon_N+d\,b\sum_j|c_j|] I_d.                         \tag{1}
\]
To prove it, evaluate the filter on both measures. The filtered Wick
Gram dominates \(A\); the filtered physical Gram is bounded above by
\(U_N M_F(B)+C\epsilon_N I_d\). The difference has operator norm at
most \(d b\sum |c_j|\), using the entrywise sign and the assumed
bound on each measured deficit. No positivity of the difference as
a matrix is needed.

For descending eigenvalues \(\lambda_k\), (1) gives the explicit test
\[
 \max_{i,j,l}D_{ij}(r_+q^l)\ \ge\
 \frac{[\lambda_k(A)-U_N\lambda_k(M_F(B))-C\epsilon_N]_+}
      {d\sum_l |c_l|}.                                               \tag{2}
\]
A rank bound below \(k\) makes the second eigenvalue term zero. A
smaller measured \(k\)-th eigenvalue suffices even for an infinite-rank
band. The bound tracks precision: the right side can be small when
the band is narrow, and the coefficient norm must be computed at the
actual \(N\). If the physical measure has smaller \(k\)-th eigenvalue
at the atom alone, finite matrix-measure continuity from above gives
some band with this same strict inequality; then choose \(N\) sufficiently
large. No gap surrounding the atom is needed. With exact positive
moments and zero deficits on the whole interval, each Wick atom's
visible multiplicity must therefore occur in the physical matrix.
The comparison is stable only at the finite costs in (1).

## The first double angular multiplet

For the generalized-free field put the point pair at \(a n,b n\)
and another at \(a'n',b'n'\), \(u=n\cdot n'\). Divide each pair by
its within-pair covariance, so its normalization factor is
\(|a-b|^{2\delta}\). The cross Wick terms follow by multiplying two
one-particle kernels \((1-2r a a' u+r^2 a^2a'^2)^{-\delta}\) and
adding the exchanged contraction, with an overall \(r^{2\delta}\)
and the two normalizations. In the coefficient of \(r^{2\delta+2}\)
write \(s=|a-b|^{2\delta}(a^2+b^2)\), \(t=|a-b|^{2\delta}ab\).
Its matrix element is
\[
 ss'\,[2\delta(\delta+1)u^2-\delta]+8\delta^2tt'u^2.                \tag{3}
\]
Choose the two profiles \((a,b)=(1/2,-1/2),(1/2,1/4)\) and the
six lines through opposite vertices of a regular icosahedron, with
one unit representative per line. Distinct representatives have
\(|u|=1/\sqrt5\). The matrix of \(P_2(u)\) has zero constant
eigenvalue and eigenvalue \(6/5\) on the five-dimensional complement.
Since \(u^2=(1+2P_2(u))/3\), the constant sector of (3) consists
of the two-by-two matrix
\[
 6[\delta(2\delta-1)ss^{\mathsf T}/3
          +8\delta^2tt^{\mathsf T}/3].
\]
On each of the other five angular directions the matrix is
\[
 (6/5)[4\delta(\delta+1)ss^{\mathsf T}/3
             +16\delta^2tt^{\mathsf T}/3].
\]
Here \(s,t\) are the two-component profile vectors and are independent.
The total rank is twelve for \(\delta>1/2\). At \(\delta=1/2\) the
first constant-sector term vanishes and the exact rank drops to eleven.
In the normalization of (3) the least eigenvalue has right derivative
\(81/2080\) at \(\delta=1/2\). Divide the derivative of the scalar
block determinant by its nonzero eigenvalue at the endpoint.
This resolves two spin-two copies, as well as the available scalar
copies. The weight matrix \(A\) in (1) includes the additional factor
\(r_+^{2\delta+2}\). Using small fixed smooth positive bumps at the
same centers preserves the positive least eigenvalue in the long
case by continuity of the finite Taylor coefficient. Each of the four
packets in a tested correlator has disjoint support from the other three.

## Higher shells

More generally the degree \(k\) part of the two-particle long scalar
space has dimension
\[
 N_k=[z^k]\,\tfrac12\big[(1-z)^{-6}+(1-z^2)^{-3}\big].
\]
This counts the symmetric square of the graded one-particle space,
whose level \(j\) has \(\binom{j+2}{2}\) independent translation
descendants. For the short scalar replace \((1-z)^{-3}\) by
\(a(z)=(1+z)/(1-z)^2\) in the character
\([a(z)^2+a(z^2)]/2\).
To realize \(N_k\) independent pair probes, choose the two positions
in disjoint open balls compactly inside the radial sphere. A dual
degree-\(k\) two-particle vector paired with the unnormalized insertion
gives a symmetric polynomial in the two independent positions. It is
nonzero for a nonzero vector since the one-particle Taylor coefficients
span each level; the short scalar uses the harmonic components.
A polynomial vanishing on the product of open balls vanishes identically.
Point evaluations there therefore span the full dual. Choose a finite
basis of them and thicken into positive bumps by continuity. The
additional positive within-pair normalization preserves this rank.
[Scalar Taylor eigenvalues and character](gaussian-entropy.md)

Thus exact four-point Wick behavior alone forces the indicated
two-particle multiplicities in radial quantization. Other sectors,
or arbitrary weight immediately outside the band, are allowed.
Transferring (2) to a three-dimensional critical spin subsequence
requires the stated radial reconstruction, estimated band weight
and smeared moment convergence. The finite separator result uses
ordinary transfer data instead. [Prism determinant](separator-determinant.md)

[Filter and shell verification](../script/verify_band_multiplicity.py) ·
[Results](../output/band-multiplicity-verification.json)
