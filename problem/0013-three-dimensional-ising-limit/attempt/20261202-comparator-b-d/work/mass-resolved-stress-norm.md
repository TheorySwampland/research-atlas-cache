# A vacuum stress test counts independent magnetic masses

**Scope.** This is a \(2+1\)-dimensional generalized free calibration
for the stress problem. It concerns the canonical two-derivative
pair-creation symbol with a coefficient that depends only on the two
mass labels. It does not require magnetic locality in the earlier
[sense](magnetic-locality-stress-obstruction.md). It also does not
cover arbitrary momentum-dependent stress form factors or identify
the Ising lattice candidate.

[Dütsch–Rehren, §3, especially (3.2) and (3.6)–(3.9)](https://arxiv.org/pdf/math-ph/0209035#page=10)
describe the canonical mass-diagonal kernel of their generalized
Wick stress. It gives the integrated charge but has infinite
vacuum fluctuations for the diffuse mass representation. The
test below gives an explicit scale-dependent lower bound, also
applicable to discrete towers of masses.

## The transverse traceless vacuum probe

Let the real scalar one-particle direct integral have positive
mass measure \(\eta(dm)\), with ordinary relativistic momentum
measure \(d^2\mathbf p/(2E_m)\) on each mass shell (common
\(2\pi\) conventions only affect constants). For a regular symmetric
mass-only coefficient \(a(m,n)\), take the bilinear whose traceless
transverse pair-creation symbol is
\[
  a(m,n)\,\epsilon^{\mu\nu}(P)(p_\mu q_\nu+p_\nu q_\mu),\qquad
  P=p+q.
\]
Trace terms and scalar improvements of the form
\((P_\mu P_\nu-\mathfrak g_{\mu\nu}P^2)b(m,n)\) vanish
on this probe even if they have a different mass coefficient.
This does not make any assertion about other spin-two symbols.

Choose a smooth Fourier tensor test with a nonzero scalar bump
times smooth nonzero transverse traceless polarization on a
fixed compact future timelike patch with \(4<\sqrt{P^2}<5\)
and small spatial momentum. Such a frame is obtained by smooth
boosting a rest-frame spatial frame on the patch. The conjugate
past patch makes the spacetime test real and does not contribute
to the creation norm. Define \(h_\Lambda\) by
\(\widehat h_\Lambda(P)=\widehat h(P/\Lambda)\).
This is the usual rescaling \(h_\Lambda(x)=\Lambda^3 h(\Lambda x)\).
For an ordinary dimension-three stress in three spacetime
dimensions the associated squared vacuum norm scales as
\(\Lambda^6\).

Put \(\varpi=\sqrt{P^2}\). For \(m,n\le\Lambda\) and
\(4\Lambda\le\varpi\le5\Lambda\), in the pair rest frame the
momenta have opposite spatial parts of magnitude
\[
 k^2=\frac{[\varpi^2-(m+n)^2][\varpi^2-(m-n)^2]}{4\varpi^2}
     \asymp\Lambda^2
\]
with universal comparability. The transverse traceless symbol
is a nonzero multiple of \(k^2\cos(2\theta)\) after polarization
rotation; its square integrated over the angle is
\(\asymp\Lambda^4\).
The two-shell phase space at total momentum \(P\) is
\(c\,d\theta/\varpi\): the derivative of \(E_m(k)+E_n(k)\)
in the radial delta function is
\(k(1/E_m+1/E_n)\), and the factor \(k/(E_mE_n)\) of the
two-dimensional spatial radial measure leaves \(1/\varpi\).
Integrating over a positive-measure subpatch where the bump
is bounded below gives the remaining volume factor
\(\asymp\Lambda^3\). The vacuum norm is a positive integral
of squared pair-creation amplitudes. Keeping only masses
at most \(\Lambda\) yields
\[
 \boxed{\quad
 \|T_a(h_\Lambda)\Omega\|^2
 \ \ge\ c\,\Lambda^6\,
       \|\mathbf 1_{[0,\Lambda]}a\mathbf 1_{[0,\Lambda]}\|
                                            _{\mathrm{HS}(\eta)}^2 .
 \quad}                                                           \tag{1}
\]
This is a reconstructed Hilbert-space norm, not an all-space
Euclidean random-variable variance. The latter would impose
a different ultraviolet requirement.

## Charge normalization and what the norm excludes

In the canonical mass-diagonal normalization the total
translation charge is the one-particle momentum operator
times the identity on the mass label. In a discrete tower this
means one ordinary scalar stress per normalized species, not one
stress weighted by its visibility in the magnetic two-point
function. For regularized coefficients, assume explicitly that
the compressed mass operators converge weakly to the identity
on \(L^2([0,\Lambda],\eta)\). Given any \(N\) orthonormal
vectors there, the squared Hilbert–Schmidt norm is at least
the sum of the squared diagonal matrix elements on those
vectors. The lower limit of that sum is \(N\).
Equation (1) therefore pays at least \(cN\Lambda^6\)
for the same normalized stress. It gives an infinite limiting
norm at one fixed \(\Lambda\) if that mass interval has a
diffuse component or infinitely many distinct atoms.

For a locally finite atomic spectrum the exact diagonal
coefficient at mass \(m\) is \(1/\eta(\{m\})\).
Each species gives the same unit contribution to the squared
Hilbert–Schmidt norm, independently of that weight. In this
case the estimate can also be checked from above: on the
chosen patch only masses \(m\le5\Lambda/2\) occur in diagonal
channels, and the angle-integrated square is at most
\(C\Lambda^4\), even at threshold where it goes to zero.
The other two factors are unchanged. Writing \(D(\Lambda)\)
for the number of distinct masses up to \(\Lambda\), the
squared norm of this particular vacuum probe is between
\(c\Lambda^6D(\Lambda)\) and \(C\Lambda^6D(5\Lambda/2)\).
A single free mass gives the expected order. An unbounded
locally finite tower has a well-defined norm at each fixed
test scale but fails a uniform dimension-three estimate.
For example a geometric tower with masses \(2^j\) and
positive weights \(2^{aj}\), \(0<a<1/2\), has the required
positive mass power envelopes (with lower exponent at most
\(a\)), but pays only a logarithmic species factor.
Spectral weight growth alone does not force a power rate
for the dimension of the mass-label space.

## Use in the Ising attempt

In the no-Coulomb SQ family the
[actual magnetic mass window estimates](nonlinear-plane-rank.md#inputs-and-uniform-spectral-windows)
supply at least \(N\) disjoint positive-mass windows below a
fixed \(\Lambda_N\), common to the family, for every finite \(N\).
In a Gaussian tangent these would give \(N\) orthonormal
mass packets regardless of their weights. If a lattice
matching produced this canonical mass-only quadratic channel,
its weak charge normalization and a uniform dimension-three
vacuum norm, the three properties would be incompatible
by (1). The actual Ising renormalized stress, its vacuum
norm, and the identification of this channel are not
established. The integrated Ward charge on its own does
not identify a general momentum-dependent crossed
pair-creation symbol with the canonical mass-only one.
