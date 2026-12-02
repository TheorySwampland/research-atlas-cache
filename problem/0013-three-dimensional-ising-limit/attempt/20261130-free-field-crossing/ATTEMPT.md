# Attempt: Free-field crossing

**Target.** Develop the continuum crossing route associated with problem
0013, beginning with exact free-field tests of the transfer from Euclidean
tensor spectral geometry. The main target is the spin-two primary weight
seen by mixed identical-pair probes; the crossed odd pair is retained as
an essential positive control.

**Route.** Control prepared radial states with the correct pairing metric,
realize primary moments and external shortening by actual four-point
derivatives, and combine finite positive Gram constraints with explicit
crossing identities. Use conformal-generator energy shifts to turn an
outer-radius pair norm into a positive finite-bond completion for the
external-defect jet.

**Status.** The current continuation adds an exact reproducing-kernel
formula for the full external trace ideal and a level-uniform GFF sewing
bound. The trace-ideal mass of a radial coherent leg is (O(\delta-1/2))
at every fixed radius; in GFF the sewing Gram splits into the direct
Shapovalov pairing and a crossed rank-one evaluation term. Six exact
symbolic verifiers pass. The interacting connected four-point kernel
remains uncontrolled, so no Ising exclusion has been computed or
certified.

**Conclusion.** The external null ideal is now controlled exactly in the
free/GFF benchmark: its radial reproducing kernel is (O(\delta-1/2)),
and the direct/crossed Fock sewing has a cutoff-uniform norm on that
ideal. The interacting transfer reduces to a sharply defined problem:
control the connected four-point Gram compressed to the trace ideal.
Crossing permutes this connected kernel but does not make it positive by
itself. This is the remaining tensor-inspired step; no interacting
Ising result is asserted.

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
   The unitary representation bounds imply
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
7. **Exact null-ideal kernel and GFF sewing.** The radial scalar-module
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
   At the crossing frame this is at most
   \((3+\sqrt2)\varepsilon/4\). In GFF the two-particle sewing Gram is
   exactly direct Shapovalov plus crossed rank-one evaluation, giving a
   cutoff-uniform sewing bound on the external null ideal. The interacting
   connected four-point term is the remaining obstruction. See
   [external-null-ladder.md](work/external-null-ladder.md).
8. **Mixed identity-pairing factorization.** The exact
   \(\sigma\sigma|\epsilon\epsilon\) identity exchange is
   \(S_\sigma\otimes S_\epsilon\), while the crossed
   \(\sigma\epsilon|\sigma\epsilon\) channel has no identity. After
   finite external descendant insertion,
   \[
   S_\sigma\otimes S_\epsilon
   =F_{\rm odd}-F_{\rm even}^{\rm off},
   \]
   with the odd term positive and the even mixed term an off-diagonal
   block of the full positive \(2\times2\) even OPE factorization.
   Restricting the \(\sigma\) leg to its trace ideal gives a central
   matrix whose finite-cutoff singular values are \(O(\Delta_\sigma-1/2)\).
   A conditional finite-rank bound follows once both OPE tails are below
   that least singular value. See
   [mixed-identity-crossing.md](work/mixed-identity-crossing.md).
9. **Earlier construction retained.** The sharp compensated Gaussian
   sewing domain, global tree threshold, finite-bond bound, correct
   primary Ward composition, exact Wick residue separation and the
   original tensor-paper source audit remain in their detailed notes.

## Reading map

* [Current report and next target](output/report.md).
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

Run from this attempt directory. The seven current verifiers use SymPy
1.14.0 and the Python standard library; no numerical SDP solver is used:

```sh
uv run --no-project python script/verify_external_null.py
uv run --no-project python script/verify_crossing_jet.py
uv run --no-project python script/verify_crossing_frame.py
uv run --no-project python script/verify_radial_tail.py
uv run --no-project python script/verify_conformal_descendant_bound.py
uv run --no-project python script/verify_external_null_ladder.py
uv run --no-project python script/verify_mixed_identity_pairing.py
```

If SymPy is absent, add `--with sympy==1.14.0` after `--no-project`.
Recorded exact results are
[external-null-verification.json](output/external-null-verification.json),
[crossing-jet-verification.json](output/crossing-jet-verification.json),
[crossing-frame-verification.json](output/crossing-frame-verification.json),
and [radial-tail-verification.json](output/radial-tail-verification.json),
plus [conformal-descendant-verification.json](output/conformal-descendant-verification.json)
and [external-null-ladder-verification.json](output/external-null-ladder-verification.json)
and [mixed-identity-pairing-verification.json](output/mixed-identity-pairing-verification.json).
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
* The exact (O(\delta-1/2)) trace-ideal kernel and the cutoff-uniform
  sewing estimate are established only for the free/GFF Fock map. The
  interacting connected four-point kernel is not separately positive;
  a crossing-controlled bound on its null-ideal compression remains open.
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
