# Attempt: Free-field crossing

**Target.** Develop the continuum crossing route associated with problem
0013, beginning with exact free-field tests of the transfer from Euclidean
tensor spectral geometry. The main target is the spin-two primary weight
seen by mixed identical-pair probes; the crossed odd pair is retained as
an essential positive control.

**Route.** Keep the tensor cuts and pairing metric explicit. Develop an
exact free-boson commutator model of the source paper's two crossed cuts,
and use the realigned even-channel spectrum for physical mixed crossing.
Control selected external-defect preparations by actual four-point
derivatives and radial energy tails.

**Status.** The previous unweighted even/odd rank bound is withdrawn:
realignment changes rank, and an exact Gaussian fixture violates that
bound with zero tails. The replacement is a norm-sensitive spectral
witness. A separate bosonic CCR identity has the source paper's correct
two crossed cuts and exact intermediate energies \(E+h,E-h\). For
\(\epsilon=:\!\sigma^2\!:/\sqrt2\), the full local trace-leg sewing
map is unbounded, but the selected mixed Laplacian defect has a uniform
\(O(\delta-1/2)\) squared norm and a squared-norm tail of the same order.
The interacting realigned even block remains uncontrolled. All ten
current exact verifiers were executed successfully; their records are
generated from the actual runs.

**Conclusion.** The tensor-inspired construction now has an exact free
two-cut identity, a valid metric-dependent finite crossing witness, and
a matching-order prepared-defect tail. Neither a raw sum of channel
ranks nor a bounded full local product is a valid substitute. No new
Ising exclusion or non-Gaussianity theorem is asserted.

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
11. **Earlier construction retained.** The sharp compensated Gaussian
   sewing domain, global tree threshold, finite-bond bound, correct
   primary Ward composition, exact Wick residue separation and the
   original tensor-paper source audit remain in their detailed notes.

## Reading map

* [Current report and next target](output/report.md).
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

Run from this attempt directory. The ten current verifiers use SymPy
1.14.0 and the Python standard library; no numerical SDP solver is used:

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
```

If SymPy is absent, add `--with sympy==1.14.0` after `--no-project`.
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
and [composite-sewing-verification.json](output/composite-sewing-verification.json).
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
* The bosonic identity is exact free oscillator algebra. Its shell size
  and state-count exponent do not establish the source paper's
  asymptotic Euclidean-price theorem for three-dimensional CFTs.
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
