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

**Status.** The fourth step is completed. In addition to the exact free
null certificate, crossing-frame matrix, and radial tails, the
symmetrized external-Laplacian defect now has an explicit polynomial
energy majorant. Under the declared channel-gap condition
g>sqrt(2)*delta, this gives a candidate-uniform defect norm and a finite
Gram tail completion using only the ordinary pair-state outer norm; no
separate bilocal multiplication-map bound is needed for this finite
estimate. Five exact symbolic verifiers pass. No interacting Ising
exclusion has been computed or certified.

**Conclusion.** The tensor-inspired transfer now has a precise
representation-theoretic form: the external defect is a finite
conformal-generator probe, and its P^2 part shifts radial energy by
exactly two. This yields an explicit polynomial tail and a positive
finite completion. The remaining Ising bottleneck is to justify a
sufficient sigma x sigma support gap or replace it by a spin-resolved
crossing functional. The present estimate is finite but does not scale
as O(delta-1/2), so it is not yet a near-shortening proof.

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
7. **Conformal-algebra defect bound.** The symmetrized defect is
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
8. **Earlier construction retained.** The sharp compensated Gaussian
   sewing domain, global tree threshold, finite-bond bound, correct
   primary Ward composition, exact Wick residue separation and the
   original tensor-paper source audit remain in their detailed notes.

## Reading map

* [Current report and next target](output/report.md).
* [Conformal-algebra defect norm and shifted tail](work/conformal-descendant-bound.md).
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

Run from this attempt directory. The five current verifiers use SymPy
1.14.0 and the Python standard library; no numerical SDP solver is used:

```sh
uv run --no-project python script/verify_external_null.py
uv run --no-project python script/verify_crossing_jet.py
uv run --no-project python script/verify_crossing_frame.py
uv run --no-project python script/verify_radial_tail.py
uv run --no-project python script/verify_conformal_descendant_bound.py
```

If SymPy is absent, add `--with sympy==1.14.0` after `--no-project`.
Recorded exact results are
[external-null-verification.json](output/external-null-verification.json),
[crossing-jet-verification.json](output/crossing-jet-verification.json),
[crossing-frame-verification.json](output/crossing-frame-verification.json),
and [radial-tail-verification.json](output/radial-tail-verification.json),
plus [conformal-descendant-verification.json](output/conformal-descendant-verification.json).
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
* The conformal-algebra estimate controls a finite defect norm/tail from
  the ordinary pair norm under g>sqrt(2)*delta. It does not turn the
  small one-particle descendant norm into an O(delta-1/2) bilocal bound;
  that sharper transfer remains open.
* The conditional norm cap assumes a channel gap \(g>\sqrt2\delta\).
  Neither its numerical value nor free-field moments are substituted for
  unknown Ising data.
* The direct radial argument now covers the crossing and \(r=1/2\)
  geometries. It does not claim a bounded global CFT multiplication map
  or prove loop sewing convergence.
* No new Ising gap, isolated Ising solution, proof of non-Gaussianity,
  or resolution of problem 0013 is asserted.
