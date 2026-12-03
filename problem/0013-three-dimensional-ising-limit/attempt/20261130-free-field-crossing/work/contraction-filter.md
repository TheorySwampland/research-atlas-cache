# Central contraction filtering: exact recovery and its cost

## Result

Gaussian attenuation extracts the central full contraction of a whole
degree-\(p\) bosonic family and retains an exact identity in two crossed
cuts. Counting the signed sum after every cancellation gives a concrete
obstruction: for \(m=p,\ k=2p,\ p\ge6\), its regrouped first term has
rank strictly greater than three quarters of \(D_pD_{2p}\).
The same rank floor survives operator-norm error less than \(3/5\) in
the central identity metric. Factoring this term through the original
physical creation space requires auxiliary multiplicity at least
\[
\exp[p\log(729/256)-O(\log p)].
\]

There is a separate exact extrapolation cost. Extracting the constant
coefficient from attenuation parameters in \([a,1]\), \(a>0\), has
minimum signed-weight total variation
\[
T_{p-1}\!\left(\frac{1+a}{1-a}\right).
\]
At \(a=1/4\), this is \((3^{p-1}+3^{-(p-1)})/2\).
Both costs use the original orthonormal occupation metric.

These conclusions apply to the specified attenuation and regrouping
class. They do not exclude every possible composite central relation.
The direct positive Wick remainder is treated separately in
[composite-spectrum.md](composite-spectrum.md), and variable-degree
energy shells in [composite-crossing.md](composite-crossing.md).

## Normalized composite family

Let \(V=\mathbb C^m\), \(H_j=\operatorname{Sym}^j V\), and
\(D_j=\binom{m+j-1}{j}\). Set
\[
M_\alpha=\frac{a^\alpha}{\sqrt{\alpha!}},\qquad|\alpha|=p,
\]
\[
C_p(e_\alpha\otimes\psi)=M_\alpha^\dagger\psi,\qquad
A_p(e_\alpha\otimes\psi)=M_\alpha\psi.
\]
The creation domain is \(H_p\otimes H_k\); the annihilation label
transforms in \(\overline H_p\). Real occupation bases identify their
coordinates, and \(\Gamma\) transposes this external index. Write
\(G_+=C_p^\dagger C_p\), \(G_-=A_p^\dagger A_p\).
The full-contraction contribution to \(G_+-\Gamma(G_-)\) is \(I\),
but proper contractions remain when \(p>1\). Already for one oscillator,
\[
\frac{a^2(a^\dagger)^2-(a^\dagger)^2a^2}{2}=I+2N.
\]

## Attenuation and the full signed identity

Introduce an independent vacuum ancilla \(c_i\) with the same
frequencies as \(a_i\), and put
\[
b_i^\dagger(t)=\sqrt t\,a_i^\dagger+\sqrt{1-t}\,c_i^\dagger,
\qquad 0\le t\le1.
\]
The creation map
\[
B_{p,t}(e_\alpha\otimes\psi)
=\frac{(b^\dagger(t))^\alpha}{\sqrt{\alpha!}}
(\psi\otimes|0\rangle)
\]
has positive Gram \(G_p(t)\). Normal ordering gives the exact
operator-valued polynomial
\[
G_p(t)=I+\sum_{s=1}^{p-1}t^s C_s+t^p\Gamma(G_-).       \tag{1}
\]
Here the \(C_s\) are the grouped proper contractions in this cut;
their separate positivity is not assumed. In the reversed product,
annihilating on the ancilla vacuum leaves \(\sqrt t\,a_i\), so its
native Gram is \(t^pG_-\). Hence
\[
K_p(t)=G_p(t)-t^p\Gamma(G_-)
\]
has degree at most \(p-1\) and constant term \(I\).

For real weights and nodes satisfying
\[
\sum_iw_it_i^s=\delta_{s0},\qquad 0\le s<p,             \tag{2}
\]
the full signed identity is
\[
\boxed{I=Q_\gamma-\gamma\Gamma(G_-),\qquad
Q_\gamma=\sum_iw_iG_p(t_i)=I+\gamma\Gamma(G_-),\qquad
\gamma=\sum_iw_it_i^p.}                               \tag{3}
\]
Thus two crossed cuts remain. The first matrix is now \(Q_\gamma\),
which need not be positive and need not factor through the original
creation range. All rank statements below concern the signed sum
itself, after cancellation. With \(p+1\) distinct nodes in any
nondegenerate interval, the Vandermonde system for moments \(0,\ldots,p\)
can realize any prescribed real \(\gamma\).

For \(t<1\), the branch in which every new particle enters the ancilla is
\[
(1-t)^{p/2}|\psi\rangle_a\otimes|\alpha\rangle_c.
\]
It is an isometry on the central product space and orthogonal to every
other ancilla-particle sector. Consequently
\[
G_p(t)\succeq(1-t)^pI.                                \tag{4}
\]
Individual attenuation samples have full central rank. This alone
does not bound the rank of their signed sum. The branch argument uses
fixed external particle degree. If both the external and physical
particle numbers vary, an all-ancilla branch can overlap another
input's partial-ancilla branch. For one mode, the two inputs
\((\alpha=0,\psi=|1\rangle)\), \((\alpha=1,\psi=|0\rangle)\)
have Gram
\[
\begin{pmatrix}1&\sqrt t\\\sqrt t&1\end{pmatrix}.
\]
Its smaller eigenvalue \(1-\sqrt t\) is below \(1-t\) for \(0<t<1\).
Thus a uniform bound \((1-t)^PI\) for a mixed-degree family of maximum
degree \(P\) does not follow on \(W_E\). The matched frequencies make
energy accounting explicit, but the intermediate space remains a
doubled Fock space.

## Spectrum after regrouping

Assume \(m\ge2,\ k\ge p\). The multiplicity-free decomposition is
\[
H_p\otimes H_k
=\bigoplus_{j=0}^pS_{(p+k-j,j)}V.
\]
The partial-transposed annihilation Gram has eigenvalue
\[
\boxed{\mu_j=(-1)^j\binom{k-j}{p-j}}                  \tag{5}
\]
on the \(j\)-th summand. For completeness, in Bargmann coordinates
the operator is
\[
\Gamma(G_-)
=\frac{1}{(k-p)!}\left(\sum_i y_i\partial_{x_i}\right)^{k-p}S,
\qquad (Sf)(x,y)=f(y,x).
\]
On the highest weight
\((x_1y_2-x_2y_1)^jx_1^{p-j}y_1^{k-j}\), the swap gives
\((-1)^j\), while the transfer derivative kills the determinant
factor and supplies the binomial coefficient. Unitary covariance and
multiplicity freeness prove (5). The independent finite checks are
also recorded in [composite-spectrum.md](composite-spectrum.md).

The eigenvalues of \(Q_\gamma\) are \(1+\gamma\mu_j\). If \(k>p\),
the magnitudes \(\binom{k-j}{p-j}\) strictly decrease with \(j\).
At most one summand can therefore be killed. If \(k=p\), the
eigenvalues repeat by parity, \(\mu_j=(-1)^j\); that swap case is
excluded from the distinct-spectrum argument.

For \(m=3,p=2,k=3\), the spectrum of \(\Gamma(G_-)\) is
\[
3^{[21]},\qquad(-2)^{[24]},\qquad1^{[15]}.
\]
The minimum rank of \(Q_\gamma\) is \(36\), attained at \(\gamma=1/2\),
while the physical creation target has dimension \(D_5=21\).
The native annihilation rank is only \(D_1=3\).

## Sharp rank obstruction

Take \(m=p,\ k=2p,\ p\ge6\), and let \(d_j\) be the dimension of
\(S_{(3p-j,j)}\mathbb C^p\). The two-row dimension formula gives
\[
d_j=
\frac{(3p-2j+1)(4p-j-1)!(j+p-2)!}
{(3p-j+1)!\,j!\,(p-1)!\,(p-2)!}.
\]
For \(0\le j<p\),
\[
\frac{d_{j+1}}{d_j}
=\frac{3p-2j-1}{3p-2j+1}
 \frac{j+p-1}{j+1}
 \frac{3p-j+1}{4p-j-1}.                              \tag{6}
\]
All three factors decrease with \(j\). The smallest ratio is
\[
\frac{4(p-1)(p+1)^2}{3p^2(p+3)}>1.
\]
The numerator minus denominator is \(p^3-5p^2-4p-4\), equal to
\(q^3+13q^2+44q+8>0\) at \(p=6+q\). Thus \(d_j\) increases,
and direct cancellation of factorials yields
\[
\frac{d_p}{D_pD_{2p}}=\frac{p^2-1}{4p^2-1}.
\]
At most one summand can be removed, and
\(\gamma=(-1)^{p+1}\) removes the last one. Therefore
\[
\boxed{\min_\gamma\operatorname{rank}Q_\gamma
=\frac{3p^2}{4p^2-1}D_pD_{2p}
>\frac34D_pD_{2p}.}                                  \tag{7}
\]

Suppose this first-cut matrix is written as a sum of \(r\) maps
factoring through \(H_{3p}\). Rank subadditivity in that same cut gives
\[
r\ge\frac{3p^2D_pD_{2p}}{(4p^2-1)D_{3p}}.
\]
Stirling's formula gives
\[
\log(D_pD_{2p})=p\log27+O(\log p),\qquad
\log D_{3p}=p\log(256/27)+O(\log p).
\]
The required auxiliary multiplicity is consequently exponential,
with logarithm \(p\log(729/256)+O(\log p)\).
Allowing the cumulative physical target does not change the exponent:
for these \(m=p\) equal-energy modes,
\(\dim W_{3p}=\binom{4p}{3p}=4D_{3p}\), in single-mode energy units.

## Stability and the positive version

Put \(s=p-j\) and \(a_s=\binom{p+s}{s}\). Consecutive magnitude
ratios are at least two, while same-parity ratios are strictly greater
than four. If a complex \(\gamma\) satisfies
\[
|1+\gamma\mu_j|\le\eta<3/5,
\]
then \(\operatorname{Re}(\gamma\mu_j)<0\), so every qualifying \(j\)
has the same parity. Also
\[
1-\eta\le|\gamma\mu_j|\le1+\eta.
\]
Two qualifying magnitudes would have ratio at most
\((1+\eta)/(1-\eta)<4\), which is impossible. At most one summand
has singular value at most \(\eta\). Since \(Q_\gamma\) is normal,
any matrix \(Z\) with \(\|Q_\gamma-Z\|_{\rm op}\le\eta\) must retain
all the other singular directions. Thus
\[
\boxed{\operatorname{rank}Z
\ge\frac{3p^2}{4p^2-1}D_pD_{2p}>\frac34D_pD_{2p},
\qquad\eta<3/5.}                                    \tag{8}
\]
This covers a central operator-norm tail of size \(1/2\) when the
second term of (3) is kept. It does not cover arbitrary simultaneous
changes of both cuts.

For real \(\gamma\), positivity imposes a stronger constraint:
\[
Q_\gamma\succeq0
\quad\Longleftrightarrow\quad
-1/\mu_0\le\gamma\le1/|\mu_1|.
\]
If \(\gamma G_-\) must also be positive, then \(\gamma\ge0\).
The only nontrivial rank drop is at \(\gamma=1/|\mu_1|\), killing
the \(j=1\) summand. Since
\[
d_1=\frac{(p-1)(3p-1)}{4p-1}D_{3p},
\]
the positive two-Gram version has minimum rank \(D_pD_{2p}-d_1\):
it retains all but an exponentially small fraction of the central
directions.

## Optimal coefficient cost

Restrict the accessible nodes to \([a,1]\), \(0<a<1\), and put
\(n=p-1,\ c=(1+a)/(1-a)\). Testing (2) against
\[
P(t)=T_n\!\left(\frac{2t-1-a}{1-a}\right)
\]
gives
\[
\boxed{\sum_i|w_i|\ge T_n(c),}                        \tag{9}
\]
because \(|P(t)|\le1\) on the node interval and
\(|P(0)|=T_n(c)\).

For \(p\ge2\), equality is attained at the Chebyshev extrema
\[
t_j=\frac{1+a}{2}+\frac{1-a}{2}\cos\frac{j\pi}{n},
\qquad j=0,\ldots,n,
\]
using the Lagrange evaluation weights at zero. In descending node
order, their signs are \((-1)^{n-j}\), while \(P(t_j)=(-1)^j\);
all terms \(w_jP(t_j)\) therefore have the same sign. For \(p=1\),
a single weight of one suffices.

With \(\rho=(1+\sqrt a)/(1-\sqrt a)\), the exact cost is
\[
T_{p-1}(c)=\frac{\rho^{p-1}+\rho^{-(p-1)}}2.           \tag{10}
\]
This is the worst-case amplification of separate operator-norm
errors on the sampled \(K_p(t_i)\), not a claim that every structured
error family saturates it.

For minimal \(p\)-node interpolation, comparing \(t^p\) with the
monic node polynomial gives
\[
\gamma=(-1)^{p+1}\prod_jt_j.                          \tag{11}
\]
For \(p\ge2\), the optimal-node Chebyshev-Lobatto product yields
\[
|\gamma|=\sqrt a\left[
\left(\frac{(1+\sqrt a)^2}{4}\right)^{p-1}
-\left(\frac{(1-\sqrt a)^2}{4}\right)^{p-1}\right].     \tag{12}
\]
In particular, at \(a=1/4\) the coefficient cost is
\((3^{p-1}+3^{-(p-1)})/2\). For \(k=2p\), the largest magnitude
in (5) is \(\binom{2p}{p}\), so this optimal-node filter also obeys
\[
\|Q_\gamma\|_{\rm op}
\ge|\gamma|\binom{2p}{p}-1
=\exp[p\log(9/4)-O(\log p)]
\]
as a positive lower bound for sufficiently large \(p\).
Its output norm cost is exponential independently of the rank floor.

## Verification and scope

The [verifier](../script/verify_contraction_filter.py) independently
constructs all ancilla occupation branches and the physical annihilation
map. It checks their full polynomial identity, exact signed regrouping,
the three-mode degree-two spectrum, Schur dimension ratios, the sharp
rank fraction, the same-parity spectral separation, and optimal
Chebyshev weights, including the mixed-degree ancilla counterexample.
Its 480 exact checks are recorded in
[contraction-filter-verification.json](../output/contraction-filter-verification.json).
The asymptotic and uniform stability statements have the analytic
proofs above.

Attenuation isolates a central tensor but does not supply the source
paper's inexpensive shifted factorization. New central relations,
different operator families, and controlled additional cuts remain
possible. No interacting CFT oscillator algebra or Ising conclusion
is assumed.

The later output reweighting in
[crossing-deformation.md](crossing-deformation.md) changes both native
Grams and has a finite positive, energy-preserving rank improvement.
It is outside the one-parameter attenuation regrouping (3).
