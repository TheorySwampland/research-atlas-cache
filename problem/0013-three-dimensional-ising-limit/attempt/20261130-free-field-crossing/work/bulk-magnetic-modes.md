# Magnetic transmission in three-dimensional bulk geometry

Consider a scalar covariance in three Euclidean dimensions whose separated
two-point kernel has a nonzero positive Källén–Lehmann measure. This
hypothesis permits massive spectra, a continuum of masses and an anomalous
dimension. It holds for the separated covariance of a nontrivial
reconstructed Euclidean scalar, with a possible constant vacuum term
subtracted by clustering or spin flip with a unique vacuum. A pure
contact field is excluded. No local stress tensor is assumed.
For an Ising subsequential limit with this covariance, assume convergence
of the separated smeared moments used below. The Ising switching inequality
then gives a lower bound on the *actual* number of transmitted alternating
modes. It determines a regime where the four-site separator selection
rule cannot persist.

## Positive balls at one reflection plane

Put four centers at the ends of two perpendicular transverse diameters
of length \(L\), cyclically labeled. At each depth \(a\) use a translate
of the same radial, smooth, nonnegative unit-mass packet at each center.
Take its supporting radius small enough for the distinct windows of a
quartet to be disjoint and for every ball to lie strictly on its own
side of the reflection plane. Write \(v_a=(X_{a,0}-X_{a,2},
X_{a,1}-X_{a,3})\). Index the reflected two-point Gram \(K\) by a finite
list of depths and use just the first vector component. The two components
have identical Gram and zero mutual covariance. Then, with \(t=a+b\),
\[
 K_{ab}=2\{C_f(t)-C_f(\sqrt{t^2+L^2})\},\qquad
 C_f(r)=r^{-1}\int_0^\infty e^{-mr}\,d\nu_f(m).                     \tag{1}
\]
In three dimensions a free mass contributes a Yukawa kernel. Its average
over the sphere of radius \(u\), disjoint from the pole at distance \(r>u\),
is the value at the center times \(\sinh(mu)/(mu)\). This follows by the
radial average equation \(F''+2F'/u=m^2 F\), with \(F(0)\) the central
value and \(F'(0)=0\). Smearing both insertions multiplies the positive
mass measure by the square of the radial average of that factor against
the packet. This proves (1) on every separated pair, even for a field
with possible contact terms in its covariance. The \(4\pi\) is absorbed
in the measure. Thus both finite packet thickness and a change of spectral
measure leave the following constants valid. [Euclidean spectral representation, Appendix D](https://doi.org/10.1007/JHEP02(2022)186) · [Spherical mean identity](https://arxiv.org/abs/2105.09916)

## Two depths in the original compact geometry

Use \(a=1,b=2,L=1\) and packet radius \(1/20\), as in the
[power-law comparison](separator-determinant.md). For every spectral
measure in (1),
\[
             \det K>\tfrac9{100}K_{11}K_{22}.                          \tag{2}
\]
The earlier \(0.12\) remains available for the stated Riesz family.
For (2) it suffices to check one mass. Indeed a uniform bound
\(K_{12}(m)\le\sqrt{.91 K_{11}(m)K_{22}(m)}\) integrates by
Cauchy–Schwarz. For a single mass set
\[
 h_t=1-\frac{t}{\sqrt{1+t^2}}\exp[-m(\sqrt{1+t^2}-t)] .
\]
The squared correlation coefficient is \(8h_3^2/(9h_2h_4)\).
Here is a reproducible rational certificate for the uniform inequality.
Set \(z=e^{-m/1000}\). Enclose \(t/\sqrt{1+t^2}\) between consecutive
multiples of \(10^{-6}\) and \(1000(\sqrt{1+t^2}-t)\) between consecutive
integers. These bounds follow by integer squaring. Since \(0\le z\le1\),
round the multiplicative factor up and the exponent down for lower
bounds on \(h_2,h_4\), and in the opposite directions for an upper bound
on \(h_3\). The resulting polynomial
\((91/100) h_{2,\mathrm{lo}} h_{4,\mathrm{lo}}
 -(8/9)h_{3,\mathrm{hi}}^2\)
has all its Bernstein coefficients at degree 1795 greater than \(1/4000\).
The identity for the coefficient of \(z^k\) in this conversion is
\(b_j=\binom jk/\binom{1795}k\). The verifier checks every coefficient
as a rational number. Conversely the mass with \(z=49/50\) gives
\(\det K/(K_{11}K_{22})<0.10\). Thus the bound for the full spectral
class cannot be raised to the earlier Riesz threshold.

## What the physical alternating channel transmits

For \(a<b\) write \(U_{ab}=v_a^1v_b^2-v_a^2v_b^1\).
Its expansion has eight positive-window pairs with coefficients
\(\pm1\), four of each sign. The Gaussian reflected norm is \(2\det K\)
on these two depths. The corresponding signed expansion of
\(2\det K-\langle U_{ab}\Theta U_{ab}\rangle\) uses 32 positive and 32
negative coefficients. For any four nonnegative spin windows the source
switching identity gives
\[
   0\le D_{1234}=W_{1234}-F_{1234}\le2G_{12}G_{34}.                  \tag{3}
\]
For single sites the expression on the right is multiplied by a
connection probability to obtain equality. Positive smearing and a
separated-moment limit preserve the inequality. The two sites of each
pair in \(U_{ab}\) are at **adjacent** vertices of the transverse square.
Their full separation is \(d_*=\sqrt{L^2/2+(a-b)^2}\). Consequently
\[
 |2\det K-\langle U_{ab}\Theta U_{ab}\rangle|\le64 C_f(d_*)^2 .       \tag{4}
\]
This keeps both signs under the original law, including their possible
cancellation. [Switching identity, §2.2](https://arxiv.org/abs/1912.07973)

For \(r\ge t\), (1) gives \(C_f(r)\le(t/r)C_f(t)\). Cauchy–Schwarz on
the mass measure also gives
\[
 C_f(a+b)^2\le q C_f(2a)C_f(2b),\qquad q=4ab/(a+b)^2 .
\]
For \(L>2b\), set \(A=(1-2a/L)(1-2b/L)\). The diagonal dipole
covariances are at least \(2(1-2a/L)C_f(2a)\) and its partner for \(b\).
The off-diagonal is at most \(2C_f(a+b)\). Thus if \(A>q\) and
\(d_*\ge a+b\), (4) implies
\[
 \left|\frac{\langle U_{ab}\Theta U_{ab}\rangle}{2\det K}-1\right|
 \le\frac{32ab}{d_*^2(A-q)} .                                       \tag{5}
\]
For \(a=1,b=4,L=128\), the bound on the right is
\(3276800/59383441<0.0552\).
All aspect ratios and packet widths in this example are fixed during
lattice refinement. At fixed depths the discrepancy of the whole
alternating channel from its Wick norm is at most \(O(L^{-2})\) in
relative units, uniformly in the mass distribution. This conclusion
allows a non-Gaussian four-point function. Wide transverse separation
itself enforces almost Wick transmission of these particular products.

## Any prescribed number of depth modes

Choose \(k\ge2\) depths \(a_i=289^{i-1}a_1\), \(T=a_k\),
\(N=\binom{k}{2}\), and \(L\ge64T\sqrt N\). Write
\(D=\mathrm{diag}(K_{ii})\), \(\widehat K=D^{-1/2}KD^{-1/2}\), and
normalize each \(U_{ij}\) by \(\sqrt{K_{ii}K_{jj}}\). In this basis the
Wick Gram is \(2\bigwedge^2\widehat K\). For \(L\ge4T\), \(K_{ii}\ge
C_f(2a_i)\). Equation (1) gives
\[
 0\le\widehat K_{ij}\le4\sqrt{a_i a_j}/(a_i+a_j)
 \le4\cdot17^{-|i-j|}\quad(i\ne j).
\]
The off-diagonal row sum is at most \(8/(17-1)=1/2\), so
\(\tfrac12 I\preceq\widehat K\preceq\tfrac32 I\). Every eigenvalue
of the normalized Wick Gram is at least \(1/2\).

For two different rows the same 32 signs of each type in (3) bound the
unnormalized entry error by \(64 C_f(d_{ij})C_f(d_{mn})\), where
\(d_{ij}=\sqrt{L^2/2+(a_i-a_j)^2}\). Since \(d_{ij}\ge a_i+a_j\),
\[
 \frac{C_f(d_{ij})}{\sqrt{K_{ii}K_{jj}}}
 \le \frac{2\sqrt{a_i a_j}}{d_{ij}}\le \frac{2\sqrt2 T}{L}.
\]
The operator norm of the error is at most its maximum absolute row
sum, bounded by \(512NT^2/L^2\le1/8\). In particular the normalized
physical reflected Gram satisfies
\[
    [\langle \widehat U_{ij}\Theta \widehat U_{mn}\rangle]
                         \succeq\tfrac38 I_N .                        \tag{6}
\]
For every fixed \(k\) these are finitely many fixed smooth windows.
In a lattice approximation converging to this limit the same Gram
eventually has least eigenvalue at least \(1/3\). Markov factorization
at a separating slice therefore requires at least \(N\) transmitted
directions in the spin-even, rotation-invariant, mirror-odd sector
tested by the packets. The separation \(L\) and depth range grow with
\(k\). Equation (6) does not assert an estimate on an increasing
number of modes in one bounded aspect-ratio interval.

The finite prism gave a discrepancy through the absence of this
representation. In the geometries of (5)–(6) a bulk Ising limit carries
the representation with a quantitative lower bound. To detect a bulk
Wick deficit by projected bond responses one must compare the actual
size to the magnetic determinant, at aspect ratios for which (5) allows
a substantial discrepancy. Equation (2) supplies the magnetic side of
that comparison on a compact geometry even when the scaling exponent
and the mass spectrum are unknown. [Exact checks](../script/verify_bulk_magnetic_modes.py) · [Record](../output/bulk-magnetic-modes-verification.json)

## A common subsequence of the infinite critical lattice

The two-point inputs above can be realized directly on the cubic
nearest-neighbor Ising model at \(\beta_c\). In particular (6) gives
arbitrarily many independent reflected modes along **one sequence of
scales of the original Gibbs state**. Neither an OS limit of the entire
spin field nor a conformal scaling law is needed for this conclusion.

Let \(Q_R=[-R,R]^3\), \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^f\)
and \(\chi_R=\sum_{Q_R\cap\mathbb Z^3}G(x)\).
The pointwise infrared bound gives \(\chi_R\le C R^2\).
The critical finite-set sharpness inequality on every cube gives
a fixed lower bound for the sum of its boundary correlations with
the center. Passing to the full state by GKS and summing disjoint
sup-norm shells gives \(\chi_R\ge cR\). The factors from the at most
three outward bonds per boundary site are harmless.
[Critical two-point and sharpness bounds, §1](https://arxiv.org/html/2404.05700v2#S1.SS1)

For each \(M\ge1\) maximize over positive integers \(n\) the quantity
\[
                 \frac{\chi_n}{n^{1/2}(1+n/M)^2}.
\]
A maximizer \(R=R(M)\) exists by the upper growth bound. The value at
\(n=\lfloor M\rfloor\) tends to infinity by the lower bound, so \(R(M)\)
escapes to infinity. By maximality,
\(\chi_j/\chi_R\le (j/R)^{1/2}\) for \(1\le j\le R\) and
\(\chi_j/\chi_R\le(j/R)^{5/2}\) for \(j\ge R\).
Apply Qiu's two-point compactness and rotation theorem to these scales.
Along a single subsequence \(\mu_R=\chi_R^{-1}\sum G(x)\delta_{x/R}\)
has a radial tangent \(\mu\) of unit cube mass. The growth bounds give
\(\mu(Q_r)\le r^{1/2}\) for \(0<r<1\) and
\(\mu(Q_s)\le s^{5/2}\) for \(s>1\), using floors or ceilings and
continuity at the nonzero cube boundaries. The first bound excludes
a position-space contact atom. The second excludes a positive constant
in the position-space density.
[Qiu, Theorem A and Proposition 3.1](https://arxiv.org/html/2611.35889v1#S1.SS2)

For clarity, the mass representation can be obtained from that same
two-point theorem without invoking any four-point rotation symmetry.
The Fourier transform of \(\mu\) is a positive tempered measure by
translation positivity, inherited by testing against convolutions.
Away from zero it is a radial continuous density. Qiu's Stieltjes
line representation at transverse momentum zero gives precisely
\(b+\int_{[0,\infty)}(|p|^2+s)^{-1}\,d\xi(s)\) for this density, with
\(b\ge0\), \(\int(1+s)^{-1}d\xi(s)<\infty\). This function is locally
integrable also at \(p=0\) in three dimensions. The remaining part
of the positive measure can only be an atom at \(p=0\). Inverting
the Fourier transform gives a contact atom, a nonnegative constant,
and the positive Yukawa superposition (1) before smearing, with
\(m=\sqrt{s}\). The small- and large-cube estimates exclude the first
two pieces. Unit cube mass ensures nonzero Yukawa measure.
[Qiu, Proposition 3.3, Lemma 4.2 and Theorem 4.3](https://arxiv.org/html/2611.35889v1#S4.SS1)

Evaluate the smooth packets on the mesh \(1/R\), using one common
field factor \((R^3\chi_R)^{-1/2}\) on their spin sums. Their two-point
functions converge to the smearing of \(\mu\) by translation invariance
and Riemann summation. The dipole diagonals therefore have positive
limits. For (4) and (6), apply the switching upper bounds **before**
passing to the limit. The upper bounds on all entry errors contain
only two-point data. In particular
\[
 \liminf_{R}\frac{\det K(1,2;L=1)}{K_{11}K_{22}}\ge0.09,\qquad
 \limsup_{R}
 \left|\frac{\langle U_{1,4}\Theta U_{1,4}\rangle}{2\det K(1,4;L=128)}
                  -1\right| <0.0552 ,
\]
and the physical least eigenvalue in the \(N\)-row bank of (6) has
liminf at least \(3/8\). The same extracted scales work for every
fixed \(k\) because the extraction used only the two-point measure.
These results do not require convergence of the true quartet on those
scales. They verify what the original critical model can transmit
through a wide section and leave the positive lower bound on a
normalized four-window deficit open.
