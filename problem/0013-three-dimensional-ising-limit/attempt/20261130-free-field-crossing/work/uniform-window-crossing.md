# A sparse interface at every critical length

For the nearest-neighbor zero-field Ising model on the simple cubic
lattice at its critical coupling, there are four fixed smooth positive
packet shapes with mutually separated supports for which every
sufficiently large integer dilation \(R\) satisfies
\[
        D_R/W_R\ \ge\ c R^{-5}/\sqrt{\log(2+R)} .                     \tag{1}
\]
Here \(W_R\) sums the three products of physical two-point functions,
and \(D_R=W_R-\langle X_1X_2X_3X_4\rangle\) in the infinite-volume
free state. The proof estimates the partition cost of retaining sparse
crossing bonds. A single crossing bond already gives \(cR^{-6}\).
The native four-source bound from the companion attempt gives stronger
all-scale rates: \(cR^{-3}\) on arbitrary fixed, separated windows
and \(cR^{-2}\) on a specified collinear geometry, as derived below.
It also gives \(c/\log R\) on a common subsequence of scales. The
sparse interface construction supplies an independent estimate of
the mass transmitted in a specified crossing sector.

## Comparison graph and an ordinary finite window

In zero field \(D=-u_4\) pointwise. The Camia–Jiang–Newman theorem
gives \(\partial_{J_e}D\ge0\) for each ferromagnetic edge. Summing
against four nonnegative packet weights and taking free-box limits
preserves the comparison. A subgraph certificate bounds the **absolute**
deficit on the full graph. Use the full-graph Wick denominator for a
relative bound. The comparison applies after localizing a signed test
into nonnegative ordinary deficits.
[Monotonicity, Theorem 1](https://arxiv.org/abs/2207.12247) ·
[Corrected proof](https://arxiv.org/abs/2611.09151)

For example, the open \(3\times3\times6\) prism embeds in the cubic
lattice. Its two-depth bond test at \(e^{2\beta}=3/2\) bounds the sum
of 32 opposite-sign ordinary deficits below by \(1.38203\times10^{-7}\).
This is its certified relative margin times its opposite-sign Wick
denominator, with the physical packet weights. Since \(\tanh\beta=1/5\),
the calibration is at or below the critical coupling: the
high-temperature path bound \(1+6\sum_{n\ge1}5^{n-1}\tanh^n\beta\)
bounds the susceptibility at every smaller coupling. Each packet has
mass \(5/4\), so each ambient Wick denominator is at most \(3(5/4)^4\).
At least one of the 32 ordinary configurations has
\(D/W>5.8966\times10^{-10}\) in the infinite critical model.
All positions here are fixed in lattice units. The separate eight-layer
scalar test used a periodic transverse graph and needs a different
comparison. [Finite open-prism test](separator-determinant.md#a-lower-bound-from-bond-responses-at-several-depths) ·
[Exact input](../output/wide-separator-verification.json)

## Critical face mass

Write \(t=\tanh\beta_c\), \(H=\mathbb Z^2\times\{0,1,\ldots\}\),
and \(g_H\) for its free two-point function. For each integer \(r\ge1\)
and every boundary site \(z\),
\[
 \sum_{\|w\|_\infty\le r}g_H(z,z+(w,r))\ \ge\ (6t)^{-1}.           \tag{2}
\]
Indeed the finite-set sharpness criterion gives
\(\varphi_{\beta_c}([-r,r]^3)\ge1\): strict reverse inequality would
persist above \(\beta_c\) by finite-volume continuity. This quantity
is \(t\sum_{x\sim y,\ x\in[-r,r]^3,\ y\notin[-r,r]^3}
G_{[-r,r]^3}(0,x)\). Each of the six oriented faces contributes one
sixth, with the correct multiplicities at edges and corners. For
each bottom-face site \((u,-r)\) translate the cube to send that
site to \(z\). Its center becomes \(z+(-u,r)\), and the translated
cube lies in \(H\). Griffiths monotonicity proves (2).
[Sharpness, §2.1](https://arxiv.org/abs/1502.03050)

Use the plane at height \(1/2\) with the two adjacent boundary layers
at heights zero and one. In depth coordinates measured from the
plane, take two fixed smooth nonnegative functions bounded below by a
positive number on \([-5,5]^2\times[1,2]\) and
\([-5,5]^2\times[3,4]\), respectively. Keep their transverse supports
in \([-6,6]^2\) and enlarge the two depth intervals by at most \(1/4\)
at either end. Use lattice dilates normalized to mass one, and
their reflections on the other side. Every port in \([-R,R]^2\)
has its entire transverse sum in (2) inside the appropriate plateau.
The plateau weight is at least \(cR^{-3}\). Summing (2) over the
eligible integer depths (the half-step loses at most two) gives
\[
                  g_H(X_i,z)\ \ge\ cR^{-2}.                          \tag{3}
\]
All four supports are separated by at least \(cR\). The pointwise
infrared bound with the Messager–Miracle-Solé inequalities gives
\(G(x,y)\le C/|x-y|\) and consequently \(W_R\le CR^{-2}\).
[Infrared bound, Eq. (1.6)](https://arxiv.org/abs/2404.05700)

## Sum over crossing bonds

Delete all interface bonds except a finite collection indexed by \(I\)
at the original strength \(\beta_c\). Write \(z_i,\bar z_i\) for the
ends of bond \(i\) in mirror coordinates. Keep all edges within both
halves. The partition multiplier relative to two independent halves,
after division by \((\cosh\beta_c)^{|I|}\), is
\[
       L_I=\sum_{\substack{S\subset I\\ |S|\ {\rm even}}}
                      t^{|S|}\langle\sigma_S\rangle_H^2 .            \tag{4}
\]
Here \(\sigma_S\) is the product of the indicated boundary spins.
First work in reflected finite boxes, then take free-volume limits;
each fixed-port expansion is a finite polynomial in half-box moments.

Take one current with sources \(a,c\) on opposite sides and another
with \(b,d\), also on opposite sides. Switching writes the deficit as
twice their unnormalized all-connected mass divided by the square of
the no-source current sum. Restrict both currents' odd interface sets
to the same singleton \(\{i\}\). In each half each restricted current
has just two odd vertices, one the required port. Both source components
use that bond. All unused interface edges retain their even counts.
Odd and even edge weights sum to \(\sinh\beta_c\) and \(\cosh\beta_c\);
the coshes cancel exactly with the partition normalization. Distinct
singletons are disjoint events. Positive smearing and comparison with
the bulk law yield
\[
 D_R\ \ge\ \frac{2t^2}{L_I^2}\sum_{i\in I}
   g_H(X_1,z_i)g_H(X_2,z_i)
   g_H(X_3,\bar z_i)g_H(X_4,\bar z_i).                              \tag{5}
\]
With one bond \(L_I=1\) and (5) is an equality on the subgraph,
since source parity forces the unique odd bond for each current.
[Switching and the four-point cumulant, §1](https://arxiv.org/abs/1912.07973)

## Partition cost of many ports

Let \(A\) be the symmetric matrix of boundary two-point functions on
\(I\), with diagonal set to zero. For \(t\|A\|<1\),
\[
 L_I\le\det(1-t^2A^2)^{-1/2},\qquad
 \log L_I\le\frac{t^2\operatorname{tr}(A^2)}
                     {2(1-t^2\|A\|^2)}.                             \tag{6}
\]
Dominate each even spin moment in (4) by the sum over pairings of
products of two-point functions. To see the Gaussian upper bound,
switch a current having all the sources against a sourceless one.
The first source connects to at least one other source, so its
correlation is at most the sum of its pair correlation times the
remaining correlation. Iterate. Symmetrize the labels of each size
\(k\) term at cost \(1/k!\). The square of the pairing sum gives two
matchings on those labels. Drop distinctness of the labels; every
term remains nonnegative since \(A\) is entrywise nonnegative. The
extended series is \(\det(1-t^2A^2)^{-1/2}\): the two matchings form
alternating cycles of length \(2m\) with logarithmic contribution
\(t^{2m}\operatorname{tr}(A^{2m})/(2m)\). Equivalently the identity
follows coefficientwise from the Gaussian moment generator for two
independent vectors with covariance \(A\). Each coefficient is a
polynomial identity and extends to the zero-diagonal matrix here.
The norm condition ensures convergence. Bounding each trace by
\(\|A\|^{2m-2}\operatorname{tr}(A^2)\) proves (6).

Choose a square grid in \([-R,R]^2\) of spacing
\(s=\lceil K\sqrt R [\log(2+R)]^{1/4}\rceil\), with a sufficiently
large fixed \(K\). It contains \(N\asymp R/\sqrt{\log(2+R)}\)
ports as \(R\to\infty\). Since \(g_H\le G\), the infrared bound gives
\(A_{ij}\le C/(s k)\) on the \(k\)-th grid shell in sup norm. Each
shell contains at most \(8k\) vertices. The row sum and sum of squares
satisfy
\[
 \|A\|\le CR/s^2,\qquad
 \operatorname{tr}(A^2)\le CR^2\log(2+R)/s^4.
\]
Thus \(t\|A\|\le1/2\) and \(L_I\le C_K\) uniformly for all sufficiently
large \(R\). Equations (3) and (5) give \(D_R\ge cNR^{-8}\);
division by the ambient Wick bound proves (1). The missing estimate
for a positive limiting deficit must capture substantially more
connected mass than the common single-bond sectors retained in (5).

## Comparison with the native four-source inequality

Use the finite-graph first-hit inequality (14) in the companion
current proof, also Eq. (2) in the four-source attempt. At a single
probe site \(x\), its \(T\) is \(p_x=\prod_{i=1}^4G(a_i,x)\);
each of its two quadratic denominators is \(4p_x\), since
\(G(x,x)=1\). Choosing \(x=a\), one of the four labeled sites, gives
\[
       D(a,b,c,d)\ \ge\ G(a,b)G(a,c)G(a,d)/16 .                     \tag{7}
\]
The native argument allows an arm of zero length. This section uses
that repository inequality as a separate input from (1)–(6).
[Native bound (14)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md#L192-L204) ·
[Companion result and its selected scales](../../20261205-four-source-bubble/four-point.md)

Suppose all six separations lie in \([\delta R,C_0 R]\). Simon's
critical lower bound and the pointwise infrared upper bound give
\(cR^{-2}\le G_{ij}\le C/R\). Relabel the largest Wick product as
\(uv\), \(u=G(a,b), v=G(c,d)\). Testing (7) at \(a\) and \(c\)
gives \(D\ge c\max(u,v)R^{-4}\). Since \(W\le3uv\) and
\(\min(u,v)\le C/R\), every such tuple has \(D/W\ge cR^{-3}\).
The pointwise inequality integrates with the original positive weights.
[Critical two-point bounds (1.6)–(1.7)](https://arxiv.org/abs/2404.05700)

For an explicit stronger geometry put \(a,b,c,d\) in balls of Euclidean
radius \(R/20\) centered at \(0,-Re_1,Re_1,4Re_1\), respectively.
For each pair of outer vertices \(i,j\in\{b,c,d\}\), the sup-norm
outer separation exceeds the smaller of \(\|a-i\|_1,\|a-j\|_1\).
Indeed the unperturbed outer distances are \(2R,5R,3R\) and the
smaller inner distance is \(R\); their perturbations cost at most
\(R/10\) and \(\sqrt{3}R/10\), respectively. The monotone axial
two-point function obeys the MMS comparisons
\(q(\|v\|_1)\le G(0,v)\le q(\|v\|_\infty)\). Hence
\(G(i,j)\le\max(G(a,i),G(a,j))\). Set \(m=\min_iG(a,i)\) over the
three outer sites. Every Wick summand is bounded by
\(G(a,b)G(a,c)G(a,d)/m\). By (7) and Simon's bound,
\[
             D/W\ \ge\ m/48\ \ge\ c R^{-2} .                         \tag{8}
\]
This holds on every large integer scale for every choice of the four
sites in the balls, hence also for fixed smooth nonnegative dilated
weights there. The sites need no exact lattice collinearity.

[Independent finite-interface check](../script/verify_uniform_window_crossing.py) ·
[Exact rational values](../output/uniform-window-crossing-verification.json)
