# A four-window Wick deficit from two magnetic transmission modes

On a square prism, two transverse magnetic fluctuations can propagate
across a separating slice even when the alternating product of these
fluctuations has no state of the required symmetry on that slice.
The magnetic two-point functions then give a positive four-point
deficit with the original Gibbs weights. This tests the tensor paper's
comparison of intermediate spaces in a finite nearest-neighbor model.

## Exact finite prism

Use the free graph \(\{0,1\}^2\times\{0,\ldots,2h-1\}\), \(h\ge3\),
with the four transverse edges of a square in each layer, zero field,
and one coupling \(\beta>0\) on every edge. Label the four corners
cyclically \(0,1,2,3\). Let \(t_i,s_i\) be the spins on the outermost
two lower layers. Fix \(0<e<1\) and use the positive packets
\(X_i=t_i+e s_i,\ Y_i=e t_i+s_i\). Reflection \(\Theta\) exchanges
the two ends. Each ordinary four-window observable below uses
different transverse corners within each pair and disjoint layers
across the cut. An entire unused layer lies between each pair and
the central bond plane.

For any such profile \(A\) write \(v_A=(A_0-A_2,A_1-A_3)\). These
two components form the vector representation of the square symmetry
group. Write \(K_{AB}=\langle v_A^1\Theta v_B^1\rangle\) for the
two-by-two Gram indexed by \(X,Y\). Square symmetry gives the same
Gram on the second components and zero between distinct components.
Let
\[
 U=v_X^1v_Y^2-v_X^2v_Y^1
   =\sum_{i\bmod4}(X_iY_{i+1}-X_{i+1}Y_i)
   =\sum_{\alpha=1}^8 s_\alpha P_\alpha ,
\]
where \(P_\alpha\) are positive-weight spin pairs and \(s_\alpha=\pm1\).
This observable is spin-flip even, invariant under rotations, and
changes sign under each transverse mirror.

Every function of the four spins on a single layer expands in square-free
spin monomials. Each even subset (empty, a pair, or all four corners)
is stabilized by a mirror of the square, so its coefficient in a
function with this last symmetry must vanish. Conditioning \(U\) on
a separating spin layer preserves both symmetries. Its conditional mean
therefore vanishes identically. Conditional independence of the two
sides gives \(\langle U\Theta U\rangle=0\). This proof uses the boundary
degrees of freedom, with no bound on an interior packet amplitude.

Wick contraction with the true magnetic covariance gives instead
\[
 \langle U\Theta U\rangle_{\rm Wick}=2\det K .
\]
The within-side contractions vanish by the transverse symmetries.
Let \(W_{\alpha\gamma}\) be the ordinary three-pair Wick sum of
\(P_\alpha\Theta P_\gamma\) and let
\(D_{\alpha\gamma}=W_{\alpha\gamma}-
\langle P_\alpha\Theta P_\gamma\rangle\). The Lebowitz inequality
gives \(D_{\alpha\gamma}\ge0\). The signed sum of these deficits is
\(2\det K\). Consequently one of 32 ordinary positive-weight
configurations satisfies
\[
 \max_{s_\alpha s_\gamma=1}\frac{D_{\alpha\gamma}}{W_{\alpha\gamma}}
 \ \ge\
 \frac{2\det K}{\sum_{s_\alpha s_\gamma=1}W_{\alpha\gamma}} .         \tag{1}
\]
All quantities on the right are two-point data. With the within-pair
products used instead as denominators, the analogous estimate gives
twice the connection probability in the original source-weighted
two-current measure. [Switching convention](annular-crossing.md) ·
[Lebowitz sign and currents, §4.3](https://www.unige.ch/~duminil/publi/2016EMS_proceedings.pdf#page=15)

## Strict positivity for every finite positive coupling

Put \(v=e^{2\beta}>1\), \(w(s)=v^{\#\text{equal edges in }s}\),
\(V(t,s)=v^{\#\{i:t_i=s_i\}}\), and \(T=\sqrt w\,V\sqrt w\) in the
spin-configuration basis. The factors \(\sqrt w\) are diagonal.
The vertical kernel is the fourth tensor power of the positive
definite two-spin matrix with diagonal \(v\) and off-diagonal one.
Thus \(T\) is positive definite. Write
\[
 b_A(s)=\sqrt{w(s)}\sum_t w(t)V(t,s)\,v_A^1(t,s),\qquad
 b_1(s)=\sqrt{w(s)}\sum_t w(t)V(t,s).
\]
With \(m=2h-3\) and \(Z=b_1^{\mathsf T}T^m b_1\), one has
\(K_{AB}=b_A^{\mathsf T}T^m b_B/Z\). The two unmixed dipoles
\(t_0-t_2\) and \(s_0-s_2\) give independent vectors. For an explicit
check condition the outer layer on \(s=(1,1,-1,\pm1)\). The conditional
mean of \((t_0-t_2)/2\) has respectively the values
\[
 \frac{v(v-1)(v+1)}{v^4-v^3+4v^2-v+1},\qquad
 \frac{(v-1)(v+1)}{3v^2-2v+3}.
\]
They differ for \(v>1\), since subtracting \(v(3v^2-2v+3)\) from
the first denominator gives \((v-1)^4\). Meanwhile
\((s_0-s_2)/2=1\) on both rows. Mixing the two dipoles costs the
nonzero determinant \(1-e^2\). This proves \(\det K>0\), including
at the true three-dimensional critical coupling on this *finite*
prism. One does not need its numerical value.

The two preparation vectors lie in the two-dimensional space
\(E_1=\mathrm{span}\{s_0-s_2,(s_0-s_2)s_1s_3\}\). Indeed a spin-odd
function antisymmetric under \(0\leftrightarrow2\) and symmetric under
\(1\leftrightarrow3\) has this form. The transfer preserves \(E_1\).
This gives the exact dependence on the number of separating layers,
\[
 \det K = \det\big[(b_A,b_B)\big]_{A,B=X,Y}
        \,\frac{\det(T|_{E_1})^m}{Z^2}.                               \tag{2}
\]
On its support \(s_0\ne s_2\), the horizontal weight satisfies
\(\sqrt{w(s)}=v\). The basis functions in \(E_1\) have Walsh degrees
one and three. Consequently \(\det(T|_{E_1})=v^4(v^2-1)^4\).
For \(e=1/4\) the two boundary responses above give
\(\det[(b_A,b_B)]=225[v(v^2-1)]^{10}\), hence
\[
                     \det K=225[v(v^2-1)]^{8h-2}/Z^2 .
\]
The two basis functions have squared counting norm 32 and are
orthogonal; the verifier implements (2) independently of the
conditional-response simplification.
The right side of (1) can decay with the separation. Strict positivity
here concerns each finite geometry.

## A fixed-window limit in continuous time

The determinant survives temporal refinement at fixed spatial section.
Take the quantum Ising square in its spin-flip-even ground state,
with Euclidean evolution generated before normalization by
\[
 B=J\sum_{i\bmod4} Z_iZ_{i+1}+\Gamma\sum_{i\bmod4} X_i^{\rm flip},
 \qquad J,\Gamma>0 .
\]
Here \(X_i^{\rm flip}\) flips the \(i\)-th spin and is separate from
the magnetic packet notation above. Denote the largest eigenvalue by
\(\Lambda\), and the positive normalized ground vector by \(\Omega\).
This is the continuous-time limit of ordinary anisotropic ferromagnetic
Ising cylinders: use horizontal coupling \(aJ\), vertical coupling
\(K_v\) given by \(e^{-2K_v}=\tanh(a\Gamma)\), and take infinite time
at each mesh \(a\). Up to a scalar the row transfer is
\(e^{aJ\sum ZZ/2}e^{a\Gamma\sum X^{\rm flip}}e^{aJ\sum ZZ/2}\).
Its logarithm divided by \(a\) converges to \(B\) in this finite
matrix space, so its positive ground projector and transmissions at
fixed times converge. Positive smeared moment convergence here follows
by Riemann sums (coincidence times are a null set). The spin-flip-even
mirror-odd separator space is still empty.

For the dipole \(D_z=Z_0-Z_2\), the two vectors
\((s_0-s_2)/\sqrt{32}\) and \((s_0-s_2)s_1s_3/\sqrt{32}\) are
eigenvectors of \(B\) with eigenvalues \(2\Gamma\) and \(-2\Gamma\).
The horizontal interaction vanishes on their common support;
the spin-flip sum acts by Walsh degree. The components of
\(D_z\Omega\) on these vectors are \(c_1=\sqrt8(b+c)\) and
\(c_3=\sqrt8(b-c)\), where \(b,c\) are the positive ground-state
amplitudes of a three-against-one row and an adjacent two-against-two
row. Flipping a spin in the latter connects it to four rows of the
former type, giving \(c=4\Gamma b/\Lambda\). The uniform vector has
Rayleigh quotient \(4\Gamma\) and is not an eigenvector when \(J>0\),
so \(\Lambda>4\Gamma\) and both magnetic amplitudes are nonzero.

Prepare the first nonnegative unit-mass time packet \(f(t)\) in
a closed interval of strictly positive depths; the second uses
\(g(t)=f(t-d)\), \(d>0\). Write
\(m_1=\Lambda-2\Gamma,\ m_3=\Lambda+2\Gamma\) and
\(L_f(m)=\int f(t)e^{-tm}\,dt\).
The magnetic covariance is a sum of two positive rank-one matrices.
Their determinant gives the exact formula
\[
 \det K=(c_1c_3)^2 L_f(m_1)^2L_f(m_3)^2
                       (e^{-d m_1}-e^{-d m_3})^2>0 .
\]
Consequently (1) gives a positive lower bound at fixed, separated,
positive-width time windows, uniformly for sufficiently fine temporal
meshes. The right side needs only the magnetic spectrum or its
two-point values. For unit-mass packets each measured two-point
function is at most one by its diagonal variance, so
\(\det K/48\) is a convenient conservative relative bound. This
normalization also holds in the matched Gaussian comparison. At
\(J=\Gamma=1\), \(f\) supported in \([1/16,1/8]\), and \(d=1/4\),
one obtains \(\Lambda=\sqrt{16+8\sqrt2}\), \(b^2=1/32\), and
\(c_1c_3=(\sqrt2-1)/4\). These follow by diagonalizing the four
row orbits, or from the Perron equations for the all-equal and
alternating amplitudes \(4b/(\Lambda-4)\) and \(4b/(\Lambda+4)\).
Using \(L_f(m)\ge e^{-m/8}\) in the determinant bounds the relative
deficit below by
\((3-2\sqrt2)(e^{1}+e^{-1}-2)e^{-\Lambda}/768
>1.303915290\times10^{-6}\). Here \(e^{1}\) denotes the exponential
of one. The finite-mesh liminf obeys this bound. This
quantum limit refines one direction and holds the four-site square
fixed; it does not widen either transverse spatial dimension.

## A test on larger separators

For \(k\) distinct depth profiles form the same two vector components
for each profile. For every \(a<b\) take the alternating product
\(U_{ab}=v_a^1v_b^2-v_a^2v_b^1\). The reflected Wick Gram on these
rows equals \(2\bigwedge^2 K\), whose eigenvalues are
\(2\lambda_i(K)\lambda_j(K)\), \(i<j\). This is the Gaussian
intermediate space. The measured reflected Gram is positive and
factors through the spin-flip-even, mirror-odd, rotation-invariant
functions on the separator, by the Gibbs specification. If their
dimension is \(b\), its rank is at most \(b\).

In particular let \(\gamma>0\) be the \((b+1)\)-st largest eigenvalue
of the Wick Gram. Some unit vector in its first \(b+1\) eigenvectors
annihilates the physical Gram. Write its linear combination of the
\(U_{ab}\) in ordinary positive packet pairs. The sum of the absolute
values of its coefficients is at most \(8\sqrt{\binom{k}{2}}\).
Using the Lebowitz sign as in (1), at least one ordinary four-packet
deficit is at least \(\gamma/[64\binom{k}{2}]\). If the physical Gram
is within operator norm \(\epsilon\) of a matrix of rank \(b\), the
same statement holds with \((\gamma-\epsilon)_+\).
Thus a bound on the *effective* transmitted even space can replace an
exact selection rule. The corresponding lower bound on a relative
deficit follows by dividing by the largest tested Wick sum.

## A macroscopic magnetic determinant in three dimensions

Here is a fixed, positive-width geometry on which the *magnetic*
side of the test remains large under refinement. Suppose the actual
two-point scaling kernel is \(|x-y|^{-2\delta}\), \(1/2\le\delta\le1\),
with the same normalization on all four probes. Use transverse
vertices \((1/2,0),(0,1/2),(-1/2,0),(0,-1/2)\) and time reflection
at zero. Put the \(X\) packet centers at depth one and the \(Y\)
centers at depth two. Use the same radial, nonnegative, smooth
unit-mass bump at all centers, supported in radius \(1/20\).
Then
\[
                         \det K>\frac{3}{25}K_{XX}K_{YY}.              \tag{3}
\]
Thus the Gaussian reflected alternating-product norm exceeds
\(0.24 K_{XX}K_{YY}\) throughout the dimension interval. No stress
tensor or four-point spectral gap enters this particular threshold.

For point packets the three entries are \(g(2),g(3),g(4)\), with
\[
 g(t)=2[t^{-2\delta}-(t^2+1)^{-\delta}]
     =2\delta\int_0^1(t^2+u)^{-\delta-1}\,du .
\]
On \(2\le t\le4,\ 0\le u\le1\) the log curvature of the integrand is
\(2(\delta+1)(t^2-u)/(t^2+u)^2\ge45/289=:\kappa\).
The quotient on the left decreases with \(t^2\) for \(t^2>3u\)
and with \(u\) in this range. The same log curvature bound holds
for the integral by the variance term in its logarithmic second
derivative. Consequently \(g(3)^2/[g(2)g(4)]\le e^{-\kappa}\).

For packet radius \(b=1/20\), translating the equal radial tests
adds a radial displacement supported in the ball of radius \(2b\).
For \(p=2\delta\in[1,2]\), \(\Delta |x|^{-p}=p(p-1)|x|^{-p-2}\)
off the origin. The spherical mean formula (integrate the Laplacian
over concentric balls) bounds the nonnegative change in each cross
kernel of separation \(d\) by
\((2b)^2p(p-1)(d-2b)^{-p-2}/6\). In the dipole difference the two
changes have the same sign, so its absolute error is at most twice
their maximum. Since \(g(t)\ge p(t^2+1)^{-(p+2)/2}\), the relative
error in each entry is at most
\[
 \eta=\frac{4b^2}{3}\left(\frac{\sqrt5}{2-2b}\right)^4<0.00640 .
\]
The ratio of squared mixed entry to diagonal product for the thick
packets is thus at most
\([(1+\eta)/(1-\eta)]^2/(1+\kappa+\kappa^2/2)<22/25\).
This proves (3) for every radial packet of the stated width and
for simultaneous dilations of the entire configuration.

On a general three-dimensional lattice the exact numerator in (1)
is \(2\det K-\langle U\Theta U\rangle\). A sufficient upper bound
for the last term is the variance of the alternating sum of conditional
two-point responses at a lower separator, by the contractivity proved
in [response-without-contact.md](response-without-contact.md).
For example, a limsup of that ratio to \(K_{XX}K_{YY}\) strictly
below \(6/25\), together with the stated two-point convergence on
the same scales, would give a fixed relative Wick deficit. The Wick
denominators and \(K_{XX}K_{YY}\) are strictly positive finite
quantities in that normalization. Multiplying the packet functions
by a common factor does not affect the test. It is the alternating
conditional *pair* response, including all eight terms under the
original measure, which must now be controlled on widening slices.

On a \(3\times3\) transverse square the corner and the adjacent side
midpoint have no common stabilizing mirror. The signed symmetry orbit
of their spin product already realizes the missing representation.
The four-spin layer proof therefore gives no uniform lower bound on
widening critical three-dimensional windows. A bound on this transmitted
even Gram relative to the magnetic determinant is the outstanding input.

An exact comparison on \(3\times3\times6\) open prisms illustrates
this distinction. At uniform equal-spin edge weight ratio two, the
physical chiral norm is \(3.2820\ldots\) times the Wick norm, so the
same-sign bound in (1) gives zero. Keeping every
transverse and corner vertical edge at ratio two while setting the
five noncorner vertical ratios to \(201/200\) gives a nonzero
conditional pseudoscalar on 296 of the 512 boundary rows. Its
conditional variance is only \(0.14280\) times the Wick norm as
an upper bound, and the original relative four-window deficit is
certified above \(4.36\times10^{-12}\).

## A lower bound from bond responses at several depths

There is a second use of the same signed identity when the physical
alternating norm exceeds its Gaussian value. At each selected lower
depth choose a perimeter edge from a corner to the adjacent side
midpoint and form its signed orbit
\[
 B_i=\sum_{g\in D_4}\det(g) Z_{g x,i}Z_{g y,i}.
\]
Both \(U\) and \(B_i\) have zero mean. In the reflected inner product
write \(R_i=\langle U\Theta B_i\rangle\) and
\(H_{ij}=\langle B_i\Theta B_j\rangle\).
Reflection positivity and orthogonal projection onto the span of the
\(B_i\) give \(R^{\mathsf T}H^+ R\le\langle U\Theta U\rangle\), including
singular \(H\). Here \(H^+\) is the Moore–Penrose inverse. Since each
ordinary deficit is nonnegative, the expansion over the opposite signs
now gives
\[
 \max_{s_\alpha s_\gamma=-1}\frac{D_{\alpha\gamma}}{W_{\alpha\gamma}}
 \ \ge \frac{[R^{\mathsf T}H^+R-2\det K]_+}
      {\sum_{s_\alpha s_\gamma=-1} W_{\alpha\gamma}} .                \tag{4}
\]
All input to (4) can be measured without the target quartet. Adding
\(t_i\Theta B_i\) to the Gibbs exponent differentiates the signed sum
of ordinary pair means \(\langle U\rangle\) to give \(R_i\).
Mixed derivatives of the log partition function in a lower and an upper
edge perturbation give \(H_{ij}\). These perturbations involve only
ordinary nearest-neighbor exchange couplings.

For the homogeneous \(3\times3\times6\) slab with \(e^{2\beta}=3/2\),
the three individual depth projections divided by \(2\det K\) are
approximately \(0.845,0.813,0.772\), in order from the outside.
Using just the outer two depths gives a ratio exceeding \(1.23476\)
and certifies \(D/W>1.01595\times10^{-6}\) on at least one of 32
ordinary positive configurations. For homogeneous edge ratio two,
the projection of the single perimeter orbit on the near-cut layer
certifies \(D/W>2.8595\times10^{-7}\) on six layers and
\(D/W>2.13469\times10^{-9}\) on eight layers. The exact records give
both sign tests, all bond susceptibility matrices, and separate
four-point checks. A bound uniform in both growing transverse
dimensions at criticality is still open. [Wider-section verification](../script/verify_wide_separator.py) ·
[Wider-section record](../output/wide-separator-verification.json)

[Exact verification](../script/verify_separator_determinant.py) ·
[Results](../output/separator-determinant-verification.json)
