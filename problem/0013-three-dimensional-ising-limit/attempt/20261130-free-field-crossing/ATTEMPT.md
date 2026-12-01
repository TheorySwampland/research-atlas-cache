# Attempt: Free-field crossing

**Target.** Develop the continuum crossing route associated with problem
0013, beginning with exact free-field tests of the transfer from Euclidean
tensor spectral geometry. The main target is the spin-two primary weight
seen by mixed identical-pair probes; the crossed odd pair is retained as
an essential positive control.

**Route.** Control the radial norm of the prepared image, realize primary
moments and external shortening by actual four-point derivatives, and
combine their finite positive Gram constraints with explicit crossing
identities. Approximation errors enter as positive matrix completions.

**Status.** The third free-field step is completed. There is now an exact
finite null certificate, a concrete crossing frame including the odd
channel, a four-variable crossing SDP with an analytically determined
supremum, and direct radial tails valid at the crossing point. Four new
exact symbolic verifiers pass. No interacting Ising exclusion has been
computed or certified.

**Conclusion.** The useful tensor-inspired transfer is control of the
prepared map and its null direction. For the ordinary free scalar,
external harmonicity supplies a four-derivative Gram row that exactly
excludes every spin-two primary coupled to `phi x phi` away from the
stress dimension. Near the free value, the same construction gives a
quantitative primary-weight estimate if its bilocal defect norm is
uniformly bounded. Establishing that bound for interacting candidates is
the next analytic target.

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
6. **Earlier construction retained.** The sharp compensated Gaussian
   sewing domain, global tree threshold, finite-bond bound, correct
   primary Ward composition, exact Wick residue separation and the
   original tensor-paper source audit remain in their detailed notes.

## Reading map

* [Current report and next target](output/report.md).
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

Run from this attempt directory. The four current verifiers use SymPy
1.14.0 and the Python standard library; no numerical SDP solver is used:

```sh
uv run --no-project python script/verify_external_null.py
uv run --no-project python script/verify_crossing_jet.py
uv run --no-project python script/verify_crossing_frame.py
uv run --no-project python script/verify_radial_tail.py
```

If SymPy is absent, add `--with sympy==1.14.0` after `--no-project`.
Recorded exact results are
[external-null-verification.json](output/external-null-verification.json),
[crossing-jet-verification.json](output/crossing-jet-verification.json),
[crossing-frame-verification.json](output/crossing-frame-verification.json),
and [radial-tail-verification.json](output/radial-tail-verification.json).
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
* Small norm of a single-field descendant does not by itself bound its
  bilocal product. Interacting use needs a uniform preparation estimate
  or a direct certified four-point defect norm.
* The conditional norm cap assumes a channel gap \(g>\sqrt2\delta\).
  Neither its numerical value nor free-field moments are substituted for
  unknown Ising data.
* The direct radial argument now covers the crossing and \(r=1/2\)
  geometries. It does not claim a bounded global CFT multiplication map
  or prove loop sewing convergence.
* No new Ising gap, isolated Ising solution, proof of non-Gaussianity,
  or resolution of problem 0013 is asserted.
