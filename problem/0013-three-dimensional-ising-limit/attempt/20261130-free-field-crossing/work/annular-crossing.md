# Detecting a low angular state on a prescribed radial interval

Fix \(0<r_-<r_+<1\). Assume positive conformal radial quantization for a
scalar \(\sigma\) in three dimensions with covariance \(|x-y|^{-2\delta}\),
\(1/2<\delta<1\), and the four-point Lebowitz inequality for positive
test functions. Suppose the antipodal pair couples to a spin-two state
of energy three. A finite list of radii **inside \([r_-,r_+]\)** and
four disjoint smooth positive packets at each orientation suffice to
force a strictly positive Wick deficit in one of the listed geometries.
Both the number of samples and the resulting lower bound can be specified.
The lattice implication requires convergence of the corresponding smeared
second and fourth moments and a positive spectral weight in the limit.

## A pair of positive packets

Let \(f_\pm\) be nonnegative unit-mass smooth bumps supported in balls of
radius \(a\) about \(\pm c n\), \(n\) a unit vector. Choose them axially
symmetric and exchanged by rotations taking \(n\) to \(-n\) (radial
bumps centered at the indicated points suffice). Take
\(0<a<c,\ c+a<1\). Put
\[
 v=\int f_+(x) f_-(y)|x-y|^{-2\delta}\,dx\,dy,\quad
 \Psi_n=v^{-1}\sigma(f_+)\sigma(f_-)|0\rangle .
\]
The state is prepared inside the radial unit sphere and has vacuum
overlap one. Define
\(F(r,u)=\langle\Psi_n,r^D\Psi_m\rangle,\ u=n\cdot m\).
This is a four-point function with four smooth positive weights. For
\(\rho=\sqrt r\), each inner variable is \(\rho x\) and each outer one
is \(x'/(\rho |x'|^2)\). In the integral over the two unscaled outer
variables include the factors \(|x'|^{-2\delta}\), in addition to the
bumps and \(v^{-2}\). These factors follow by dilation and radial
adjunction. The within-pair covariance product is one. All four
supports are separated, since \(c>a\) and \(\rho(c+a)<1\).
The same construction with a Wick hierarchy defines \(W\). Write
\(D(r,u)=W(r,u)-F(r,u)\ge0\).

The aligned-minus-perpendicular contrast \(Q(r)=F(r,1)-F(r,0)\)
has the positive spectral expansion
\[
 Q(r)=\int r^\lambda\,d\nu(\lambda),\qquad
 d\nu=\sum_{j\ge2,\ j\ {\rm even}}(1-P_j(0))\,d\mu_j .
\]
Axial symmetry selects magnetic number zero, and the reversal symmetry
selects even spin. Rotating the axis produces the matrix coefficient
\(P_j(u)\). The angular contrast annihilates the entire scalar sector.
For the Wick contrast \(Q_W\), the preparation creates only a vacuum
and two particles in the generalized-free scalar Fock realization.
Spin at least two requires at least two translation derivatives shared
between the particles, so its angular spectral measure is supported on
\([h,\infty)\), \(h=2\delta+2\). This applies to the thick packets
themselves. Equivalently expand the one-particle radial kernel as
in [gaussian-entropy.md](gaussian-entropy.md). [Radial expansion](https://arxiv.org/abs/1303.1111)

The positive Wick background \(M=Q_W(r_+)\) is computed entirely from
two-point functions. A coarse explicit cap is
\[
 M\le \frac{2r_+^{2\delta}[2(c+a)]^{4\delta}}
                {[1-r_+(c+a)^2]^{4\delta}} .
\]
Each crossed kernel after radial normalization is \(r^\delta
(1-2r x\cdot y+r^2|x|^2|y|^2)^{-\delta}\), and
\(v\ge[2(c+a)]^{-2\delta}\). The estimate drops the nonnegative
perpendicular crossed Wick terms.

The usual local stress Ward identity gives an explicit overlap with
these finite packets. In the conventions of
[angular-wick-gap.md](angular-wick-gap.md), define
\[
 B=\int f_+(x) f_-(y)|x-y|^{3-2\delta}
              P_2\!\left(n\cdot\widehat{x-y}\right)\,dx\,dy .
\]
The scalar-scalar-stress matrix element at radial infinity is
\(C_{\sigma\sigma T}|x-y|^{3-2\delta}
 \widehat{x-y}_{\langle i}\widehat{x-y}_{j\rangle}\).
Axial averaging and contraction with the spin-two projector therefore
give the stress weight in \(Q\)
\[
 S=\tfrac32\,\tfrac23\,\frac{C_{\sigma\sigma T}^2}{C_T}(B/v)^2
   =\frac{C_{\sigma\sigma T}^2}{C_T}(B/v)^2 .
\]
Every allowed difference vector lies in a ball of radius \(2a\) about
\(2cn\), and its sine to \(n\) is at most \(a/c\). For \(a/c<\sqrt{2/3}\),
\[
  B/v\ \ge [2(c-a)]^3[1-3a^2/(2c^2)]>0 .
\]
In the point limit \(a\to0,c\to1\), this gives angular weight
\(64 C_{\sigma\sigma T}^2/C_T\). The free scalar gives 24 in this
normalization; the total free weight at energy three is 32.
A directly established mass of the angular spectral measure below a
threshold \(\lambda_0<h\) can also supply the input \(S\) below.

## A polynomial of the radial evolution operator

More generally assume \(\nu([0,\lambda_0])\ge S>0\) with \(\lambda_0<h\).
For any integer \(m\ge1\) set
\[
 q=(r_-/r_+)^{1/(2m)},\quad x_*=q^{\lambda_0},\quad b=q^h,\quad
 p_m(x)=\frac{T_m(2x/b-1)}{T_m(2x_*/b-1)},\qquad
 p_m(x)^2=\sum_{k=0}^{2m}c_k x^k .
\]
The spectrum of the Wick angular pair under \(q^D\) lies in \([0,b]\).
The square preserves positivity of all angular states in the measured
theory, and \(p_m^2\ge1\) on \([x_*,1]\). Write
\(H_m=T_m(2x_*/b-1)>1\). Then
\[
 \sum_k c_k[Q(r_+ q^k)-Q_W(r_+ q^k)]
 \ge S r_+^{\lambda_0}-M/H_m^2=:\eta_m .                  \tag{1}
\]
One can insert any certified upper bound on \(M\). This uses only the
bound \(|T_m|\le1\) on \([-1,1]\) and its increasing hyperbolic-cosine
form on \([1,\infty)\).

On this fixed radial interval write \(L=\log(r_+/r_-)>0\). Exactly,
\[
 H_m=\cosh\!\left[m\,\operatorname{arcosh}
           (2e^{(h-\lambda_0)L/(2m)}-1)\right],
 \quad
 \log H_m=\sqrt{2(h-\lambda_0)Lm}+O(1) .
\]
Hence a finite \(m\) gives \(\eta_m>0\), without sending either
physical radius to zero. Here the intermediate states arise from radial propagation of the
same pair in the two orientations.
The signed combination is used only to infer a deficit in a single
four-point observable with positive insertions.

Indeed \(Q-Q_W=D(r,0)-D(r,1)\). The roots of \(p_m\) are all strictly
between 0 and \(b\), so \(c_{2j}>0,c_{2j+1}<0\). Choose the
perpendicular geometry at even \(k\) and the aligned one at odd \(k\).
Nonnegativity of the other deficits gives
\[
 \max_{0\le k\le2m}D(r_+q^k,u_k)
 \ \ge\ \frac{\eta_m}{\sum_k|c_k|},\qquad
 \sum_k|c_k|=\frac{T_m(1+2/b)^2}{H_m^2}.                   \tag{2}
\]
The coefficient norm can be very large. For an error at most
\(\epsilon\) in each measured \(Q-Q_W\), the absolute error in the
filtered sum is at most \(\epsilon\sum|c_k|\). This cost is part
of the bound.

## Using the measured Wick moments

For a known atom \(\nu(\{\lambda_0\})\ge S\) there is an exact minimum
Wick background among degree-\(m\) square filters with
\(p(x_*)=1\). Set \(H_{ij}=Q_W(r_+q^{i+j})\) and
\(v_*=(1,x_*,\ldots,x_*^m)^{\mathsf T}\). With positive definite \(H\),
\[
 \min_{v_*^{\mathsf T}a=1}a^{\mathsf T}Ha
       =(v_*^{\mathsf T}H^{-1}v_*)^{-1},\qquad
 a=\frac{H^{-1}v_*}{v_*^{\mathsf T}H^{-1}v_*}.              \tag{3}
\]
This is the Christoffel variational principle by square completion.
If \(H\) is singular, first check whether its kernel contains a
polynomial nonzero at \(x_*\), giving zero cost. Otherwise invert on
its range. A filter obtained from (3) applies (2) with the sign of
each actual coefficient of \(p^2\) and with its actual Wick cost.
For a general band one needs a lower bound for \(p^2\) on the band.
The Chebyshev choice supplies that bound directly. With entrywise
error \(\epsilon\) in the contrasts, \(H+(m+1)\epsilon I\) in (3)
bounds the background plus error by
\(\|{\rm coeff}(p^2)\|_1\le\|a\|_1^2\le(m+1)\|a\|_2^2\).
[Christoffel variational formula](https://mathworld.wolfram.com/ChristoffelFunction.html)

For an ordinary free scalar in the point-pair normalization, \(h=3\)
and the Wick atom at energy three has angular weight 32. Every filter
with \(p(q^3)=1\) therefore retains at least \(32r_+^3\) of the Wick
background. This is the endpoint at which the stress contribution
ceases to distinguish the two angular spectra. The finite verification
also contains a rationally certified three-dimensional point-pair example
at \(\delta=259/500\). With nine radii between \(0.1246\ldots\) and \(1/4\),
the Wick cost divided by \(r_+^3\) drops from above 36 to at most 3.267.
A hypothetical angular atom of mass \(9/2\) then guarantees a
normalized deficit above \(4.5\times10^{-13}\). The coefficient norm
is about \(4.24\times10^{10}\); this is a conditioning benchmark.

## Three radii in the solved planar Ising model

For an interacting test with known spectral input, take the bulk
critical planar Ising spin, \(\delta=1/8\). The spectral filter uses
only reflection positivity, so the replacement of \(P_j(\cos\theta)\)
by \(\cos(j\theta)\) in two dimensions is immediate for these
reflection-even pair probes. In the point-pair geometry the exact
normalized four-spin correlator is
\[
 F(r,u)=\frac{1+r}{[(1+r^2)^2-4r^2u^2]^{1/4}}.
\]
Indeed, writing \(A,B,C\) for the three possible products of the two
paired Euclidean distances, the full-plane formula gives
\(S_4^2=(A+B+C)/(2\sqrt{ABC})\). Substituting \(A=4\),
\(B=(1+r^2-2ru)/r\), \(C=(1+r^2+2ru)/r\) gives the expression above.
[Bulk formula (1.6)](https://arxiv.org/pdf/1202.2838#page=6)

Here \(Q(r)=(1+r)[(1-r^2)^{-1/2}-(1+r^2)^{-1/2}]\).
Its expansion starts with \(r^2\) of coefficient one and all
remaining coefficients are nonnegative by the binomial series.
Thus the angular spectral weight at energy two is one. It also
follows from the two stress components in the Ising identity family.
Keep *only* this atom in the measured channel and evaluate the exact
Wick background with \(h=9/4\). Take \(r_+=1/2,\ q=7/10\) and
\(p(x)=x-1/3\). Equations (1)–(2) before normalization give
\[
 \max\{D(1/2,0),D(7/20,1),D(49/200,0)\}
 \ \ge\ \frac{r_+^2(q^2-1/3)^2
                -\sum_{j=0}^2 c_j Q_W(r_+q^j)}{16/9}
 \ >\ 1.23\times10^{-4},
 \qquad (c_0,c_1,c_2)=(1/9,-2/3,1).
\]
At each of these three individual radii the unfiltered Wick background
exceeds the energy-two contribution. The previous two-radius test
\(Q(r_-)-(r_-/r_+)^{9/4}Q(r_+)>0\) also fails at the endpoints.
The finite filter thus gives a strictly positive stress-only certificate
in a range where those lower bounds vanish. The full planar answer
also contains a scalar-channel deficit, which this projection discards.
The test is an application of the known planar solution, with no
transfer of planar spectral weights to three dimensions.

## Original source weights on the lattice

At each geometry approximate the four packets (including reflection
weights) with positive lattice smears. Write \(b_i(x)\) for their
weights, \(G(x,y)=\langle\sigma_x\sigma_y\rangle\), and divide the
four-point function and its Wick sum by the actual product
\(V=G(b_1,b_2)G(b_3,b_4)>0\). For disjoint supports the
switching identity gives exactly
\[
 D_a=\frac{W_{4,a}-S_{4,a}}{V}
     =2\sum_{x_1,\ldots,x_4}
       \frac{\prod_i b_i(x_i)G(x_1,x_2)G(x_3,x_4)}{V}
       \mathbf P^{12,34}(x_1\leftrightarrow x_3
                          \text{ in }{\bf n}_1+{\bf n}_2).           \tag{4}
\]
The currents have independent source sets \(\{x_1,x_2\}\) and
\(\{x_3,x_4\}\). The displayed summation weights add to one. The
event refers to connectivity in the union, including all its current
components. [Random-current identity, §4.3, Eq. (24)](https://www.unige.ch/~duminil/publi/2016EMS_proceedings.pdf)

For any coefficients and finite lattice spacing, the left side of
(1), evaluated using the actual normalized \(Q_a,Q_{W,a}\), is at
most \(\sum |c_k|D_a(r_k,u_k)\). This algebraic step needs no lattice
radial spectrum. Under smeared second and fourth moment convergence,
each of the finitely many terms tends to its continuum value for the
fixed probes. In one fixed chosen geometry, the limiting source-weighted
connection probability is at least \(\eta_m/(2\sum|c_k|)\) whenever (1)
is positive. The normalized weights and the near/far ratio stay fixed
in continuum units. A finite lattice measurement alone does not give
a uniform bound along the critical scaling sequence.

[Finite verification](../script/verify_annular_crossing.py) ·
[Result](../output/annular-crossing-verification.json)
