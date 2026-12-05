# Attempt: Free-field crossing

**Target.** Develop the continuum crossing route associated with problem
0013, beginning with exact free-field tests of the transfer from Euclidean
tensor spectral geometry. Construct central identities for large
composite external families and quantify both crossed factorizations.
The physical mixed-correlator target remains the spin-two primary weight
seen by identical-pair probes, with the crossed odd pair as a positive
control.

**Route.** Organize the scalar oscillators into towers, compare two
orders of normal products and extract the central coefficient as in
the tensor paper. Use a second construction from binary linear codes
to impose positivity while preserving the physical output energy.

**Status.** In the infinite cubic Ising model at its critical coupling,
one sequence of dilations supports any prescribed number of independent
mirror-odd alternating pair modes. For \(k\) separated depths in the
specified wide geometry, their \(\binom{k}{2}\)-row reflected Gram has
normalized least eigenvalue at least \(3/8\) in the liminf. This uses
two-point rotation and the current switching bound. For the compact
two-depth square the normalized magnetic determinant is at least 9%
on the same sequence. No spin dimension enters either bound.

**Conclusion.** A wide transverse section carries the alternating product
which disappeared on a four-site slice. With depths 1 and 4 and transverse
diameter 128, its reflected norm stays within 5.52% of the Wick value
in the limsup. A local probe sensitive to the compact geometry is the curl
of the momentum density. In the three-dimensional free scalar two magnetic
gradients have zero overlap with every parity-even scalar probe. The
leading relative loss from restricting their tensor channel to the full
stress family is \(5t^4/12\), where \(t\) is the depth difference divided
by the depth sum. A constant critical four-window deficit still needs a
quantitative comparison at a fixed geometry.

The four-site prism, its continuous-time limit and the homogeneous
\(3\times3\times8\) conditional-pair bound \(D/W>0.00285\) remain
finite-section calibrations. A separate sparse collection of ordinary
bonds gives \(D_R/W_R\ge c R^{-5}/\sqrt{\log(2+R)}\) for four fixed
smooth separated packet shapes at all sufficiently large critical scales.
For four thick windows near collinear centers, a single-site specialization
of the parallel four-source estimate gives the stronger \(cR^{-2}\)
at every sufficiently large scale.

On the generalized-free scalar, twelve positive pair probes resolve the
two-particle shell at \(2\Delta_\sigma+2\); at the ordinary free endpoint
its rank is eleven. An interior spectral filter tests the corresponding
multiplicity at ordinary four-point configurations in any fixed radial
interval. For the separate positive free-shell code construction, the
balanced crossed-rank exponent now lies between \(1.67066989\ldots\)
and \(1.73452704\ldots\) within the binary code class, including
adaptive high-entropy complex restrictions.

## Result

1. **Exact finite null certificate.** For a normalized scalar pair of
   external dimension sum \(s\), the external Laplacian defect
   \(\widehat\Xi\) has primary overlap
   \[
   \Pi_{\Delta,j}^{\mathrm{prim}}\widehat\Xi
   =c_s(\Delta,j)\Pi_{\Delta,j}^{\mathrm{prim}}\Psi,
   \qquad
   c_s=\frac{(\Delta-s)(\Delta-s+1)-j(j+1)}4.
   \]
   The Gram of \((\Psi,\widehat\Xi)\) uses four-point derivatives only
   through order four. For the ordinary free \(\phi\), its defect row is
   exactly zero and \(c_1(\Delta,2)=(\Delta-3)(\Delta+2)/4\).
   The \(\phi\phi\)-coupled weight at \(7/2\) is therefore exactly zero.
   The stress atom, the genuine crossed odd atom at \(7/2\), and the
   \(\epsilon\epsilon\)-only atom at dimension four are retained.
2. **Concrete crossing matrix.** At \(r_*=\sqrt2-1\), the primary-sensitive
   Gram for \((1,D,Q-c_*D,J^2)\), \(c_*=-3+9\sqrt2/4\), is affine in four
   moment variables. With declared support \(D\ge g>\sqrt2\delta\), its
   small-cone atom supremum is exactly
   \(\sqrt2\delta/(\Delta_*-\sqrt2\delta)\), approached by divergent
   higher moments. Even the known free four-variable matrix admits a
   spurious positive finite atom before the external-null row is added.
   This explicitly separates the weaker moment relaxation from the exact
   shortening certificate.
3. **Normalization and norm control.** A positive random-amplitude model
   exhibits the extra zero-energy state allowed by the unnormalized
   relaxation. A residual support localizer and the first crossing
   derivative give a finite atom cap. An explicit outer-radius norm cap
   bounds all four moment variables, makes that strengthened feasible
   set compact, and gives a strict analytic primary-sensitive improvement.
   The support hypothesis is an input, not a consequence of unitarity.
4. **A tail at the actual crossing frame.** The earlier global Gaussian
   preparation has \(r<1/3\), while \(r_*>1/3\); asymmetric damping does
   not close that gap. Direct radial evolution does:
   \[
   0\preceq H_{\rm aug}(r)-H_{{\rm aug},L}(r)
   \preceq(r/R)^{2L}H_{\rm aug}(R),\qquad r<R<1.
   \]
   This includes the external-null vector. For the earlier eight-column
   even free Gram, a sharper rational tail at \(L=32\) is below
   \(3\times10^{-14}\) at crossing and \(6\times10^{-9}\) at \(r=1/2\).
5. **Crossed positive control.** The finite conformal map sends mixed
   even data to the ordered odd \(\phi\epsilon,\epsilon\phi\) block.
   Its exact Wick kernel and unequal-dimension Ward action retain a
   spin-two primary at \(7/2\) with residue \(256/5\). The independent
   generalized-free \(\delta=3/4\) control retains residue \(336/5\).
   Thus the even exclusion is not an accidental exclusion of the whole
   theory's dimension-seven-halves sector.
6. **Conformal-algebra defect bound.** The symmetrized defect is
   \[
   \widehat\Xi_+
   =\tfrac14[r^2P^2+(D-2\delta)(D-2\delta+1)-J^2]\Psi.
   \]
   For \(1/2\le\delta\le1\) and \(r<1\), the unitary representation
   bounds imply
   \[
   \|\widehat\Xi_+\|^2\le\int p_{\rm def}(E)\,d\mu_\Psi(E),\quad
   p_{\rm def}(E)=\frac{256E^4+1408E^3+2928E^2+2704E+955}{128}.
   \]
   Since P^2 raises D by two, the defect tail begins at input
   energy L-2. Under g>sqrt(2)*delta, the ordinary pair-state
   outer norm gives an explicit defect bound and positive Gram
   completion in [conformal-descendant-bound.md](work/conformal-descendant-bound.md).
   This removes the need for a separate bounded bilocal multiplication
   map for a finite norm/tail certificate, but does not give an
   O(delta-1/2) estimate.
7. **Exact trace kernel and fixed-leg GFF sewing.** The radial scalar-module
   kernel decomposes into harmonic and trace towers. Its trace-ideal
   diagonal is
   \[
   K_{\mathcal N,\delta}(t)
   =(1-t)^{-2\delta}-{}_2F_1(\delta,1;\tfrac12;t),
   \]
   and for \(\delta=\tfrac12+\varepsilon\),
   \[
   K_{\mathcal N,\delta}(t)
   \le2\varepsilon\frac{t-\log(1-t)}{(1-t)^2}.
   \]
   This estimate assumes \(0\le\varepsilon\le1/2\) and controls the
   trace projection of a specified coherent vector, summed over all
   levels. At the crossing frame it is at most
   \((3+\sqrt2)\varepsilon/4\). With the second fundamental leg fixed,
   the GFF two-particle Gram is direct pairing plus a rank-one term.
   The bound is uniform in the first leg's cutoff. Generic trace and
   harmonic spaces are not conformal submodules. See
   [external-null-ladder.md](work/external-null-ladder.md).
8. **Corrected mixed identity and spectral witness.** With the actual
   transported external pair metrics, the exact equation is
   \[
   S_\sigma\otimes S_\epsilon
   =G_{\rm odd}-\mathcal R(E_{\rm even}),
   \]
   where \(\mathcal R\) changes the even matrix cut. In whitened
   coordinates, with tail error at most \(\eta<1\),
   \[
   (d-r_o)(1-\eta)^2
   \le\|[-\operatorname{Herm}\mathcal R(E_K)]_+\|_F^2
   \le\sum_i\lambda_i(A)\lambda_i(B).
   \]
   The last budget uses the full positive even block. A four-mode
   Gaussian fixture has ranks \(d=40,r_o=24,r_e=10\), disproving the
   earlier unweighted bound. The negative-spectrum witness certifies
   \(r_o\ge23\). See
   [mixed-identity-crossing.md](work/mixed-identity-crossing.md).
9. **Exact bosonic crossing with shifted energy.** Free oscillator CCR
   gives \(I=G_+-\Gamma(G_-)\), with positive native Grams in two
   crossed cuts. A mode shell of energy \(h\) acting on
   external Fock states below \(E\) factors exactly through
   \(W_{E+h}\) and \(W_{E-h}\); there is no tail. The creation output
   must be retained before compressing operators. For fixed chaos,
   one-leg mode damping gives bounded multiplication precisely when
   its weights are Hilbert–Schmidt. At damping parameter
   \(r_*=\sqrt2-1\), an explicit squared-norm bound is below \(9/4\).
   This is a mode-algebra statement, with the spacetime transport still
   separate. See [bosonic-crossing.md](work/bosonic-crossing.md).
10. **Composite GFF metric and mixed defect.** For
    \(\epsilon=:\!\sigma^2\!:/\sqrt2\), a fixed finite trace-leg Gram
    has a positive rank-two correction of relative order
    \(\varepsilon=\delta-1/2\). Its local contraction grows with cutoff,
    so the full trace-leg map is unbounded. The specified antipodal
    Laplacian vector nevertheless satisfies, for \(1/2\le\delta\le1\),
    \[
    \|\Xi_{\sigma\epsilon}(1/\sqrt2)\|^2<69642\varepsilon,
    \qquad
    \|(1-P_{\le32})\Xi_{\sigma\epsilon}(r_*)\|^2
    <1.8\times10^{-10}\varepsilon.
    \]
    The odd primary at \(\Delta=3\delta+2\) is retained, while a
    quantitative bound controls higher spin-two prepared weight. See
    [composite-sewing.md](work/composite-sewing.md).
11. **An exponentially large composite central identity.** An external
    occupation antichain, in particular an exact positive-energy shell,
    has
    \[
    I=C_h^\dagger C_h-\Gamma(R_h^\dagger R_h),\qquad
    R_h=(e^Q-I)|_{U_h\otimes W_E},\quad Q=\sum_i b_i a_i.
    \]
    A nested occupation pair gives an indefinite crossed remainder.
    The exact rank equals the rank of the first contraction \(Q\).
    For the ordinary three-dimensional free scalar,
    \[
    \operatorname{rank}R_h\ge d(h-\tfrac12)D(E-\tfrac12),\qquad
    \|C_h\|^2=\binom{2h+\lfloor2E\rfloor}{2h}.
    \]
    The rank has central leading entropy for comparable \(h,E\).
    Nevertheless the \(h=3/2\) shell has invariant spectral blocks
    with \(\lambda_-(n)\sim27/n\). Deleting the directions with
    \(n=N,\ldots,M\) has central operator-norm error at most
    \(54/\sqrt N\). This was the first, polynomial-count deletion;
    result 15 below supplies an exponential spectator amplification
    and a sharper central operator-error estimate.
    See [composite-crossing.md](work/composite-crossing.md).
12. **Complete composite spectrum and an approximation bound.** For
    \(m\) modes, external degree \(p\), physical degree \(k\), put
    \(D_j=\binom{m+j-1}{j}\). The positive crossed remainder has
    \[
    \lambda_j=\binom{m+p+k-1}{j}-1,\qquad
    d_j=D_{p-j}D_{k-j}-D_{p-j-1}D_{k-j-1},
    \]
    and rank \(R_0=D_{p-1}D_{k-1}\). With creation held exact,
    central operator-norm error \(\eta\) permits only
    \[
    \operatorname{rank}Z
    \ge R_0-\frac{\eta^2D_pD_k}{(m+p+k-2)^2}.
    \]
    The fixed-energy joint-harmonic character is
    \(Z_{\rm Fock}(x)Z_{\rm Fock}(y)\prod_\omega(1-(xy)^\omega)\),
    with one factor per distinct mode energy. See
    [composite-spectrum.md](work/composite-spectrum.md).
13. **Signed contraction-filter obstruction.** Attenuation and exact
    constant extraction give
    \(I=Q_\gamma-\gamma\Gamma(G_-)\),
    \(Q_\gamma=I+\gamma\Gamma(G_-)\), after all signed cancellations.
    For \(m=p,k=2p,p\ge6\),
    \[
    \min_\gamma\operatorname{rank}Q_\gamma
    =\frac{3p^2}{4p^2-1}D_pD_{2p}>\frac34D_pD_{2p}.
    \]
    The same floor holds for operator-norm error below \(3/5\).
    Factoring through the physical creation target requires
    exponentially many auxiliary copies. The optimal extraction
    weight cost on \([a,1]\) is
    \(T_{p-1}((1+a)/(1-a))\). These are obstructions for this specified
    filter family. See [contraction-filter.md](work/contraction-filter.md).
14. **Variable-degree approximate rank and exponential error.** Fix
    external particle number \(p\) and ground occupancies at least
    \(s,t\) on the two legs. The product compression of the crossed
    Gram \(G_h\) has dimension
    \(M=d(h-s/2,p-s)D(E-t/2)\) and gap
    \(g_{s,t}=\binom{s+t}{s}-1\). Any matrix \(Z\) satisfies
    \[
    \|\Gamma(G_h-Z)\|_{\rm op}\le\eta
    \quad\Longrightarrow\quad
    \operatorname{rank}Z\ge
    (1-\eta^2/g_{s,t}^2)_+M.
    \]
    Selecting the largest \(p\) block loses only a polynomial factor.
    Thus fixed central error leaves full leading rank entropy.
    If \(h=E=L\) and
    \(\operatorname{rank}Z_L\le\operatorname{poly}(L)D(2L)\), then
    \[
    \liminf_{L\to\infty}\frac1L
    \log\|\Gamma(G_{L,L}-Z_L)\|_{\rm op}
    \ge4(1-1/\sqrt2)\log2.
    \]
    Positivity of \(Z\) is not required. See
    [energy-shell-rank.md](work/energy-shell-rank.md).
15. **Exponentially many removable directions with vanishing error.**
    The small active block can be replicated by disjoint spectator
    occupations. Their product projectors stay orthogonal after
    partial transpose, so central error is a maximum, not a sum.
    For any fixed \(0<a<1\), a positive spectral deletion obeys
    \[
    \log\operatorname{rank}\Delta_L
    =c_3\,7^{1/3}L^{2/3}+o(L^{2/3}),\qquad
    \|\Gamma\Delta_L\|_{\rm op}=O(L^{-a}).
    \]
    Its Frobenius cost is exponentially large. The deleted exponent
    is strictly below \(2c_3\), so the remaining rank retains that
    central exponent, consistent with result 14. The exact double-shell
    count is proved by canonical concentration and lattice padding.
    See [spectator-compression.md](work/spectator-compression.md).
16. **Changing both cuts and an energy-preserving output filter.**
    Let \(A'-\Gamma Z=I+H\), \(\|H\|_{\rm op}\le\eta\),
    \(\delta A=A'-C^\dagger C\), and let a product witness have
    dimension \(M\), gap \(g\). With \(r=\operatorname{rank}Z\),
    \[
    \|P\delta AP\|_F
    \ge[g\sqrt{(M-r)_+}-\eta\sqrt M]_+.
    \]
    If both native ranks have only shifted physical entropy, the
    creation Gram must change by an operator norm exponential in
    half the central entropy difference. On balanced shells the
    binomial-gap theorem strengthens this to an exponential in
    energy, without a rank bound on the modified creation term.
    This is measured relative to the central identity, not relative
    to the original large Gram.
    A concrete positive output weight \(W\), with spectrum in
    \([1/3,1]\), nevertheless gives an exact finite identity with
    creation/crossed ranks \((32,15)\) instead of \((32,29)\).
    Every physical energy block retains its creation rank.
    Common positive subtraction is impossible for the complete
    homogeneous \(\operatorname{Sym}^pV\otimes\operatorname{Sym}^kV\)
    family with \(\dim V\ge2,\ p,k\ge1\), but succeeds in this energy antichain.
    Direct tensor powers have crossed rank \(44^q-29^q\).
    See [crossing-deformation.md](work/crossing-deformation.md).
17. **Earlier construction retained.** The sharp compensated Gaussian
   sewing domain, global tree threshold, finite-bond bound, correct
   primary Ward composition, exact Wick residue separation and the
   original tensor-paper source audit remain in their detailed notes.
18. **Exchange of equal-energy modes.** Multiplication annihilates
    the alternating two-marker input before any output operation.
    Its transposed projector bounds the positive crossed rank from
    below by \(M(1-\eta^2)_+\), where \(M\) counts the passive
    product space and \(\eta\) is the central residual norm. Target
    rank \(\operatorname{poly}(L)D(2L)\) forces limiting error at
    least one. The bound one is attainable with a strictly positive
    output weight. Allowing arbitrary occupations in the marked modes
    gives the exact shifted-shell bound at the top of this file.
    A filter on the balanced output shell supplies the complementary
    example of an exponential absolute rank saving at zero error.
19. **Ordered fields on the scalar Fock space.** One oscillator tower
    starts at \(1/2\) and two start at each \(r+1/2\), \(r\ge1\).
    Their local formal kernels and pole-order multiplier yield the
    signed cuts and shift obstruction summarized above. The two
    real diagonal entries at the normalized all-ground balanced
    input have log magnitude \(4L\log(1+\sqrt8)+O(\log L)\).
20. **Positive ordered maps.** A mixed-dimension code gives the
    earlier full-shell upper exponent \(1.739057\) and controls both operator
    norms in powers of \(d(L)\). Two rotationally equivariant
    factors fit the physical output shells on the restricted
    external entropy range above, including \(j\le\epsilon_\alpha L\)
    for a sufficiently small positive \(\epsilon_\alpha\).

21. **Full-shell positive bounds.** Allocating the number of four-symbol
    sites by energy gives the uniform upper exponent \(1.73452704\ldots\).
    The compressed weighted-swap converse also covers termwise
    partial-transpose-positive groups of quadratic Bell signs after a
    common change of basis. A separate interpolation theorem gives the
    sharp signed rank tradeoff with site permutation symmetry.
22. **Gaussian rank and angular data.** A Gaussian long scalar requires
    log state count of order \(E^{3/4}\). A physical upper count of order
    \(E^{2/3}\) would force a separated four-point Ising Wick deficit,
    given convergence of the moment hierarchy and radial reconstruction.
    Independently, comparing aligned and perpendicular antipodal pairs
    gives a finite-radius four-point test using the actual two-point function.
23. **Conditioning across two disjoint balls.** The normalized Riesz
    Gaussian has a strictly positive conditional covariance after observing
    the entire exterior for \(1/2<\delta<1\). A nearest-neighbor lattice
    Gibbs field screens the two interiors given the raw exterior. Their
    difference gives an explicit residual norm that a Gaussian scaling
    limit would have to retain under exterior polynomial prediction.

24. **Fixed radial interval.** A squared polynomial in the dilation operator
    suppresses the generalized-free angular spectrum. The resulting
    inequality specifies the radius list, signs, precision loss and
    original weighted current connection probability. Three planar
    Ising radii already suffice when each single-radius stress bound
    vanishes.
25. **Ordinary lattice response.** The anisotropic nearest-neighbor
    bond susceptibility yields a lower bound on the quadrupole norm.
    A second reflection comparison bounds the scalar norm from above.
    A version at two separated planes gives the exact loss from
    discarding the nearer four-point deficit.
26. **Rank and norm budgets.** The erasure ambiguity of a binary code
    gives its exact crossed-rank fraction. Typical exponents hold even
    under adaptive high-dimensional product compression. For all binary
    codes with standard balanced dyadic padding the second exponent
    at the physical first cap is at least \(1.65395386\ldots\).
    Explicit mixed alphabets improve both native norm upper bounds.
    The positive full-shell rank optimum remains open.

27. **Two magnetic modes and an absent alternating product.** A
    four-site slice has no spin-even rotation-invariant mirror-odd
    function. Its Gaussian comparison transmits the exterior square of
    two magnetic modes. Physical two-point functions determine the
    resulting exact positive mass on four separated windows. The
    explicit temporal-continuum bound uses fixed positive-width packets.
28. **A buffered scalar estimate.** Variances of conditional pair
    expectations and their losses as the separating layer moves give
    bounds with no measured same-half quartet. The finite calculation
    compares the bounds to the original-law deficit.
29. **Continuum multiplicity and weighted radii.** A positive Fejér
    filter can test an interior multiplet while allowing lower physical
    states. Signed sums of angular bond responses can independently
    cancel the leading Wick background through any fixed number of
    even powers. Matching to a local stress tensor remains a physical
    assumption in the near-unitarity rate estimate.
30. **Codings on arbitrary products.** A shortened-prefix erasure
    bound with a positive-rate suffix raises the all-binary-code
    crossed-rank lower exponent under the physical first budget
    to \(1.67066989\ldots\), allowing both product restrictions to see
    the selected code.

## Reading map

* [Current report and next target](output/report.md).
* [Magnetic transmission through a wide critical section](work/bulk-magnetic-modes.md) and [comparison with a sparse interface](work/uniform-window-crossing.md).
* [Resolution by free tensor currents](work/plane-bond-projection.md) and [stress-curl projection in four positive windows](work/widening-mode.md).
* [Two magnetic modes across a separating layer](work/separator-determinant.md) and [conditional two-point response across a buffer](work/response-without-contact.md).
* [Four-point spectral multiplicities](work/band-multiplicity.md) and [multi-radius angular cancellation](work/crossing-response-transfer.md).
* [Deterministic code lower bound under adaptive compression](work/deterministic-compression.md).
* [Angular spectrum on a prescribed radial interval and planar Ising calibration](work/annular-crossing.md).
* [Scalar and quadrupole lattice bond response](work/lattice-angular-response.md) and [two separated reflection planes](work/separated-reflection.md).
* [Random and deterministic code rank](work/expurgated-crossing.md) and [positive Gram norm and Schmidt rank](work/positive-rank-gap.md).
* [Energy-dependent rectangular sites and full-cutoff upper bound](work/adaptive-transport.md).
* [Weighted swaps under compression](work/compressed-swap-converse.md), [quadratic Bell signs](work/quadratic-swap.md), and [permutation-invariant signed and positive bounds](work/symmetric-swap.md).
* [Two-angle four-point Wick test](work/angular-wick-gap.md), [long-scalar state count](work/gaussian-entropy.md), and [two-ball screening and exterior prediction](work/boundary-screening.md).
* [Full signed tower identity and shifted intermediate energies](work/tower-crossing.md).
* [Native tower norms](work/tower-norm.md) and [failure of scalar shift averages](work/shift-positivity.md).
* [Positive constructions using binary codes](work/code-crossing.md).
* [Physical output energy on the full external shell](work/ordered-transport.md).
* [Rotation-equivariant positive factors and spin-resolved entropy](work/spin-shell-code.md).
* [Alternating input, spectral floor, exchange phases and error threshold](work/antisymmetric-crossing.md).
* [Unrestricted marker occupations and the exact rank fraction](work/shifted-rank.md).
* [Variable marker energy and approximate rank density](work/adaptive-marker.md).
* [Exact positive rank deletion at high energy](work/marker-deletion.md).
* [Product gap, approximate rank and exponential central-error bound](work/energy-shell-rank.md).
* [Spectator amplification and exact entropy of removable directions](work/spectator-compression.md).
* [Changing both cuts, shared positive subtraction and output reweighting](work/crossing-deformation.md).
* [Energy-shell composite identity, exact cost and small spectral deletion](work/composite-crossing.md).
* [Complete fixed-degree spectrum and robust approximate-rank bound](work/composite-spectrum.md).
* [Signed contraction filter, sharp rank floor and extrapolation cost](work/contraction-filter.md).
* [Bosonic CCR, exact shifted energy and fixed-chaos damping](work/bosonic-crossing.md).
* [Composite mixed Gram, local obstruction and matching-order tail](work/composite-sewing.md).
* [Conformal-algebra defect norm and shifted tail](work/conformal-descendant-bound.md).
* [Exact trace-ideal kernel and GFF sewing](work/external-null-ladder.md).
* [Mixed central identity-pairing factorization](work/mixed-identity-crossing.md).
* [External-null theorem and near-free transfer input](work/external-null.md).
* [Explicit four-variable crossing matrix and exact small-cone supremum](work/crossing-jet.md).
* [Crossing frame, conditional normalization cap and retained configuration](work/crossing-frame.md).
* [Direct radial tail and crossed odd primary](work/direct-radial-tail.md).
* [Vacuum degeneracy and normalization repair](work/vacuum-normalization.md).
* [Earlier primary Ward construction](work/primary-jet.md).
* [Earlier bounded sewing](work/bounded-sewing.md),
  [Gaussian tree](work/gaussian-tree.md), and
  [small-radius local bridge](work/radial-tail-completion.md).
* [Initial mixed Wick kernel](work/wick-gram.md),
  [tensor metric obstruction](work/wick-tensor.md),
  [spectral-atom principle](work/spectral-atom.md), and
  [source-paper audit](work/shifted-crossing-audit.md).
* [Source and attribution](reference.md).

## Reproduction

Run from this attempt directory. The forty-eight listed verifiers use the Python
standard library and SymPy 1.14.0. The code-rank and separated-plane
checks also use NumPy 2.3.5, and the latter uses threadpoolctl 3.6.0.

```sh
uv run --no-project python script/verify_external_null.py
uv run --no-project python script/verify_crossing_jet.py
uv run --no-project python script/verify_crossing_frame.py
uv run --no-project python script/verify_radial_tail.py
uv run --no-project python script/verify_conformal_descendant_bound.py
uv run --no-project python script/verify_external_null_ladder.py
uv run --no-project python script/verify_mixed_identity_pairing.py
uv run --no-project python script/verify_crossing_realignment.py
uv run --no-project python script/verify_bosonic_crossing.py
uv run --no-project python script/verify_composite_sewing.py
uv run --no-project python script/verify_composite_crossing.py
uv run --no-project python script/verify_composite_spectrum.py
uv run --no-project python script/verify_contraction_filter.py
uv run --no-project python script/verify_energy_shell_rank.py
uv run --no-project python script/verify_spectator_compression.py
uv run --no-project python script/verify_crossing_deformation.py
uv run --no-project python script/verify_antisymmetric_crossing.py
uv run --no-project python script/verify_shifted_rank.py
uv run --no-project python script/verify_adaptive_marker.py
uv run --no-project python script/verify_marker_deletion.py
uv run --no-project python script/verify_tower_crossing.py
uv run --no-project python script/verify_tower_norm.py
uv run --no-project python script/verify_shift_positivity.py
uv run --no-project python script/verify_code_crossing.py
uv run --no-project python script/verify_ordered_transport.py
uv run --no-project python script/verify_spin_shell_code.py
uv run --no-project python script/verify_adaptive_transport.py
uv run --no-project python script/verify_compressed_swap_converse.py
uv run --no-project python script/verify_quadratic_swap.py
uv run --no-project python script/verify_symmetric_swap.py
uv run --no-project python script/verify_gaussian_entropy.py
uv run --no-project python script/verify_angular_wick_gap.py
uv run --no-project python script/verify_boundary_screening.py
uv run --no-project python script/verify_annular_crossing.py
uv run --no-project python script/verify_lattice_angular_response.py
uv run --no-project python script/verify_separated_reflection.py
uv run --no-project python script/verify_expurgated_crossing.py
uv run --no-project python script/verify_positive_rank_gap.py
uv run --no-project python script/verify_separator_determinant.py
uv run --no-project python script/verify_wide_separator.py
uv run --no-project python script/verify_response_without_contact.py
uv run --no-project python script/verify_band_multiplicity.py
uv run --no-project python script/verify_crossing_response_transfer.py
uv run --no-project python script/verify_deterministic_compression.py
uv run --no-project python script/verify_bulk_magnetic_modes.py
uv run --no-project python script/verify_plane_bond_projection.py
uv run --no-project python script/verify_widening_mode.py
uv run --no-project python script/verify_uniform_window_crossing.py
```

If the dependencies are absent, add `--with sympy==1.14.0 --with numpy==2.3.5 --with threadpoolctl==3.6.0` after `--no-project`.
Recorded exact results are
[external-null-verification.json](output/external-null-verification.json),
[crossing-jet-verification.json](output/crossing-jet-verification.json),
[crossing-frame-verification.json](output/crossing-frame-verification.json),
and [radial-tail-verification.json](output/radial-tail-verification.json),
plus [conformal-descendant-verification.json](output/conformal-descendant-verification.json)
and [external-null-ladder-verification.json](output/external-null-ladder-verification.json)
and [mixed-identity-pairing-verification.json](output/mixed-identity-pairing-verification.json),
plus [crossing-realignment-verification.json](output/crossing-realignment-verification.json),
[bosonic-crossing-verification.json](output/bosonic-crossing-verification.json),
[composite-sewing-verification.json](output/composite-sewing-verification.json),
[composite-crossing-verification.json](output/composite-crossing-verification.json),
[composite-spectrum-verification.json](output/composite-spectrum-verification.json),
[contraction-filter-verification.json](output/contraction-filter-verification.json),
[energy-shell-rank-verification.json](output/energy-shell-rank-verification.json),
[spectator-compression-verification.json](output/spectator-compression-verification.json),
and [crossing-deformation-verification.json](output/crossing-deformation-verification.json).
The exchange and high-energy records are
[antisymmetric-crossing-verification.json](output/antisymmetric-crossing-verification.json),
[shifted-rank-verification.json](output/shifted-rank-verification.json),
[adaptive-marker-verification.json](output/adaptive-marker-verification.json)
and [marker-deletion-verification.json](output/marker-deletion-verification.json).
The analytic proofs, including inequalities that do not require symbolic
computation, are in the linked notes.

Earlier reproducible checks remain:

```sh
uv run --no-project python script/verify_sewing.py
uv run --no-project python script/verify_ward.py
uv run --no-project python script/certify_atom.py
uv run --no-project --with numpy==2.3.5 --with sympy==1.14.0 --with mpmath==1.3.0 python script/verify.py
```

Their records are [sewing-verification.json](output/sewing-verification.json),
[ward-verification.json](output/ward-verification.json),
[atom-certificate.json](output/atom-certificate.json), and
[verification.json](output/verification.json).

## Boundary

* Only this attempt directory is written. The problem statement and
  parallel attempts remain read-only.
* The free equation of motion is an explicit additional null input.
  It is not inferred from the weaker four-variable positive matrix alone.
  The familiar free-field shortening theorem is not claimed as a new
  classification theorem.
* The exact exclusion concerns the weight visible in the free
  `phi x phi` pair. It does not remove the crossed odd primary or every
  primary visible only in `epsilon x epsilon`.
* The \(O(\delta-1/2)\) kernel estimate is for a specified coherent
  trace projection, not every unit trace vector. The fixed-leg
  fundamental sewing bound does not extend to the full local composite
  map. The interacting connected kernel is not separately positive.
* The unweighted mixed even/odd rank bound is withdrawn. Its replacement
  retains realignment, negative spectrum, external metric and tails.
* The bosonic identity is exact free oscillator algebra. The composite
  shell now has exponential size, but the direct crossed factor retains
  its leading entropy. This does not establish the source paper's
  asymptotic Euclidean-price theorem for three-dimensional CFTs.
* The product-compression theorem now rules out a lower remaining-rank
  exponent at fixed central error for the original energy-shell
  creation Gram. The spectator deletion removes exponentially many
  directions with a strictly smaller exponent. Arbitrary changes of
  both cuts are governed by the separate deformation bounds.
* The reweighting theorem applies to every creation form that factors
  through ordinary multiplication on these shells. A new creation
  map that acts on the alternating input is subject to the leakage
  bound in [antisymmetric-crossing.md](work/antisymmetric-crossing.md).
* The conformal-algebra estimate controls a finite defect norm/tail from
  the ordinary pair norm under g>sqrt(2)*delta; it remains conditional.
* The conditional norm cap assumes a channel gap \(g>\sqrt2\delta\).
  Neither its numerical value nor free-field moments are substituted for
  unknown Ising data.
* The direct radial argument now covers the crossing and \(r=1/2\)
  geometries. It does not claim a bounded global CFT multiplication map
  or prove loop sewing convergence.
* No new Ising gap, isolated Ising solution, proof of non-Gaussianity,
  or resolution of problem 0013 is asserted.
