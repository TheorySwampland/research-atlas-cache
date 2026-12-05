# Which local tensors transmit two alternating magnetic gradients?

In the three-dimensional massless free scalar, the alternating product of
two magnetic gradient probes at different depths is orthogonal to every
scalar insertion. The fraction of its reflected norm carried by the
entire stress-tensor family is strictly less than one. For depths
\(a,b\) and \(t=(b-a)/(a+b)\), the lost fraction is
\(5t^4/12+O(t^6)\). A single curl of the momentum density at the midpoint
loses \(13t^4/12+O(t^6)\). These give two benchmarks for selecting
bond probes in the [signed four-window test](separator-determinant.md).

## Finite windows and the invisible scalar channel

Use \(\langle\phi(x)\phi(y)\rangle=|x-y|^{-1}\), reflection at time
zero and two transverse coordinates. Let
\(X_i(a)=\partial_i\phi(-a,0)\) and
\(U=X_1(a)X_2(b)-X_2(a)X_1(b)\), \(0<a<b\).
Each differentiated field can be smeared against a radially symmetric
smooth unit-mass bump in a spacetime ball of radius
\(h<\min(a,(b-a)/2)\). Integration by parts expresses it as the
difference of two nonnegative spin packets. Every ordinary quadruple
in the reflected expansion then has four disjoint positive-width supports.
The spherical mean property of the harmonic free covariance gives
exactly the point-packet covariance for each pairing between disjoint
balls, including after differentiation of their centers. Equivalently
each smeared linear field gives the same reflected one-particle vector
as its point version. All Wick norms below hold exactly for these
positive-width tests.

The magnetic covariance is \(g(a+b)\delta_{ij}\), \(g(s)=s^{-3}\).
Hence the alternating norm in the Wick comparison is
\[
 W_U=2\{(4ab)^{-3}-(a+b)^{-6}\}>0.
\]
The full conditional pair response on the time-zero free-field slice
has precisely this squared norm. Indeed its linear legs propagate
from that slice by the Poisson multipliers \(e^{-a|k|},e^{-b|k|}\);
the two halves are conditionally independent and the cross-component
contraction inside \(U\) vanishes by reflection symmetry.

The single-insertion response \(\langle U O(s,x)\rangle\) vanishes
for every parity-even local scalar \(O\) in any transversely
\(O(2)\)-invariant state: the transverse mirror fixing the line
through \(0,x\) changes the sign of \(U\) and fixes \(O(s,x)\).
The same holds after any smearing, translation or differentiation of
the scalar probe at a positive separation. In particular, sampling the
scalar energy density at arbitrarily many locations and depths leaves
its linear projection zero. Using the free field or the original
interacting law makes no difference to this selection rule whenever
the stated symmetry holds. It applies to the rotation-covariant
gradient pair and parity-even scalars; an individual square of point
dipoles need only have the discrete square symmetry.

## A local stress observable

Write \(c=(a+b)/2\), \(d=b-a\), \(s=2c\), \(t=d/s\).
In the free field the limit of
\([X_1(c)X_2(c+h)-X_2(c)X_1(c+h)]/h\) in the reflected Hilbert space
is a local observable \(B\) proportional to
\(\partial_1T_{02}-\partial_2T_{01}\).
The off-diagonal tensor is proportional to
\(:\partial_0\phi\partial_i\phi:-\xi\partial_0\partial_i:\phi^2:\);
the improvement drops out in the curl. Product differentiation gives
the asserted limit with an overall convention for the sign and tensor
normalization. Fix that normalization by the displayed difference.
Its reflected response and norm follow by differentiating the
two-by-two Wick determinant,
\[
 R=\langle U\Theta B\rangle
   ={6d\over[(a+c)(b+c)]^4},\qquad H=\langle B\Theta B\rangle
   ={6\over(2c)^8}.
\]
In particular
\[
 {R^2\over H W_U}
 ={3t^2(1-t^2/4)^{-8}\over(1-t^2)^{-3}-1}
 =1-\frac{13}{12}t^4+O(t^6).                                      \tag{1}
\]
At \(t=1/4\) this single descendant carries more than 99.55 percent
of the free Wick norm. Here and below these are fractions of the
alternating-product norm, not deficits of an ordinary four-point function.

## The optimal stress projection

In the positive-energy two-particle representation let
\(P=(E,\mathbf p)\) be total momentum, \(p=|\mathbf p|\), and
\(M=(E^2-p^2)^{1/2}\). For \(E>p>0\) point the spatial first axis
along \(\mathbf p\). Denote by \(\theta\) the angle of one particle
in the center-of-mass frame. Boosting its null momentum
\((M/2)(1,\cos\theta,\sin\theta)\) to the lab gives lab energy
\((E+p\cos\theta)/2\) and spatial momentum
\(((p+E\cos\theta)/2,M\sin\theta/2)\). The second lab momentum is
determined by subtraction from \(P\). The determinant of the two
spatial momenta is consequently \(-pM\sin\theta/2\). Symmetrizing
their two distinct depth factors produces the following wavefunction,
up to a constant common to all harmonics,
\[
 e^{-cE}pM\,\sin\theta\,\sinh(z\cos\theta),
 \qquad z=dp/2.
\]
The invariant two-body measure at fixed \(P\) is proportional to
\(d\theta/M\): insert the total-momentum delta function in the product
of the two measures \(d^2k/(2|k|)\) and perform the radial integral
in the rest frame. The excluded null fibers have zero measure.

The angular factor has the orthogonal expansion
\[
 \sin\theta\sinh(z\cos\theta)=
 \sum_{m\ge1}\frac{4m}{z} I_{2m}(z)\sin(2m\theta).                 \tag{2}
\]
This follows by differentiating the Fourier series of
\(\cosh(z\cos\theta)\). In the rest frame conservation removes the
temporal stress components and tracelessness removes the spatial trace.
The remaining two tensor components are the angular harmonics
\(\cos 2\theta,\sin 2\theta\), as also follows by inserting the two
opposite rest momenta in the free bilinear stress tensor. Derivatives
of the tensor multiply by total momentum. Smearing or taking any
linear combination of local stress insertions can access only this
second harmonic for each \(P\).

Conversely, the second harmonic of \(U\) belongs to the closed span of
stress descendants at the **single** Euclidean spacetime point
\((-c,0)\). The vector \(dB\) is proportional to the leading harmonic
\(e^{-cE}pM(z/2)\sin 2\theta\), with the same constant as in (2).
Multiply it by
\[
 8 I_2(z)/z^2=1+z^2/12+O(z^4).
\]
The partial Taylor polynomials are polynomials in \(-\Delta_\perp\)
applied to that local vector. They converge in reflected norm by
monotone domination by the squared second-harmonic weight, finite
since \(0<d<2c\). This proves optimality of the second-harmonic
projection. Already the finite observable
\(d(B-d^2\Delta_\perp B/48)\) has the correct projected wavefunction
through order \(d^3\).

For every \(0<t<1\) an irreducible part of the Wick norm remains
outside this entire stress family. The first omitted term has spin
four in the rest frame. Its coefficient divided by the spin-two
coefficient in (2) starts at \(z^2/24=d^2p^2/96\).
The squared leading spin-two amplitude has radial weight proportional
to \(e^{-2cE}p^5\sqrt{E^2-p^2}\,dp\,dE\). Integrating its next four
powers of \(p\) costs precisely
\[
 {11!\over7!(2c)^4}
 \frac{\mathrm B(5,3/2)}{\mathrm B(3,3/2)}=
 {3840\over(2c)^4}.
\]
Thus the omitted fraction is
\[
 1-\frac{\|\Pi_T U\|^2}{W_U}
 =\frac{5}{12}t^4+O(t^6).                                           \tag{3}
\]
Taylor remainders may be integrated for \(t\) in compact subintervals
of \((-1,1)\) by the exponential bound in the two-body integral.
The degree-one Laplacian correction above realizes (3) through order
\(t^4\). The exact verification bounds the optimal fraction at
\(t=1/4\) between 0.998266499837 and 0.998266499838 and at
\(t=1/2\) between 0.966294313668 and 0.966294313669. It uses the
positive Bessel coefficients through degree 80 and the exact Wick
norm to enclose the remainder.

## Projection onto a finite tower of conserved currents

The higher harmonics in (2) can themselves be measured by local
tensors. Let \(k,l\) be the on-shell particle momenta in Lorentz
signature, \(P=k+l\), \(Q=k-l\), so \(P\cdot Q=0\) and
\(Q^2=-P^2\). For each even \(j\ge2\), take the traceless part of
\(Q^{\otimes j}\) in the plane perpendicular to \(P\). This is a
polynomial in \(k,l\): each trace subtraction supplies a factor
\(Q^2(g_{\mu\nu}-P_\mu P_\nu/P^2)\) with the denominator canceled.
The tensor is symmetric in \(k,l\) and therefore defines a local
conserved traceless bilinear Wick current \(J^{(j)}\). Conservation
follows by contraction with \(P\), shell by shell. In its rest frame
this tensor has only the two harmonics of order \(j\), with common
factor \(M^j\).

Form the local curl
\(\epsilon_{ih}\partial_i J^{(j)}_{h0\ldots0}\) at depth \(c\).
With the first spatial axis along the laboratory \(\mathbf p\), the
curl supplies \(p\) and selects the second spatial tensor index.
When transformed into the rest frame, each of the remaining \(j-1\)
lab time covectors has spatial part of size \(p/M\) along the first
axis. The resulting angular dependence of the curl is proportional to
\[
 e^{-cE}p^j M\sin(j\theta).
\]
Its radial scaling is exactly the lowest term of the \(j\)-th harmonic
of \(U\) in (2). The ratio to the full Bessel weight is corrected by
a convergent series of powers of \(-\Delta_\perp\), just as for spin
two. Thus the orthogonal projection onto all local conserved-current
families of even spin at most \(2L\) recovers precisely the harmonics
\(2,4,\ldots,2L\) of this response. Arbitrary sampling of the supplied
currents in spacetime cannot recover the missing harmonics.

For \(m=L+1\), let
\[
 b_m={4m\over 2^{4m-1}(2m)!},\qquad
 I_n={(n+5)!\over2}\,\mathrm B(2+n/2,3/2).
\]
The first coefficient of the \(2m\)-th angular harmonic multiplying
\((dp)^{2m-1}\) is \(b_m\); \(I_n\) is the radial integral of
\(p^n\) against the common weight \(e^{-E}p^3 M\,dp\,dE\).
The resulting irreducible fraction is
\[
 1-\frac{\|\Pi_{\le 2L} U\|^2}{W_U}
   ={b_m^2 I_{4m-2}\over b_1^2 I_2}\, t^{4L}
   +O(t^{4L+2}).
\]
In particular the successive leading losses for current cutoffs
two, four and six are \(5t^4/12\), \(21t^8/256\) and
\(3t^{12}/256\). At fixed \(0<t<1\) the complete tower exhausts the
alternating norm, by the convergent orthogonal decomposition (2).

In a physical crossing test the same signed expansion can be measured
with the original spin weights. The opposite-sign inequality requires
a physical reflected projection exceeding the Wick norm built with the
*physical* magnetic covariance. Equations (1)–(3) quantify how close a
tensor probe comes to that threshold in the Gaussian reference. An
application to bulk Ising requires control of the physical tensor
response and susceptibility on matching separated windows.

[Exact coefficient and interval calculation](../script/verify_plane_bond_projection.py) ·
[Verification record](../output/plane-bond-projection-verification.json)
