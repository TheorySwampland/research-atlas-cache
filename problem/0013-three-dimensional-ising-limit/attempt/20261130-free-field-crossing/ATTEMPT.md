# Attempt: Free-field crossing

**Target.** Develop the continuum crossing route associated with problem
0013, beginning with exact free-field tests of the proposed transfer from
Euclidean tensor spectral geometry. The target is the
\(\mathbb Z_2\)-even spin-two primary sector of mixed identical-pair probes.

**Route.** Retain the radial Hilbert metric and corrected sewing pairing;
control finite intermediate-state approximations; realize the commuting
primary variables \((D,Q,J^2)\) as four-point derivatives; and use a direct
positive spectral-atom constraint inside a finite crossing relaxation.

**Status.** The second free-field step is completed. Corrected Gaussian
sewing is now bounded on a sharp damping domain, with explicit physical
energy tails. Actual local \(\phi\phi\) and \(\epsilon\epsilon\) radial
states have been embedded in that construction. A four-jet primary Gram
matrix, an exact false-exclusion regression, and a certified mixed
\(8\times8\) tail completion are derived and checked. A finite crossing-jet
outer relaxation is specified; no interacting Ising optimization has been
run or certified.

**Conclusion.** The tensor-inspired route works as a norm-controlled
free-field construction: the compensated preparation map can be bounded
even though the inverse metric itself is unbounded, and its energy tail
provides a safe finite primary-atom constraint. Transfer to an interacting
CFT still requires analogous analytic control or certified unknown jets.

## Result

1. For one Gaussian mode, the corrected pair map
   \(B_r(f\otimes g)=(r^Nf)(r^Ng)\) is a bounded linear Hilbert-tensor map
   exactly for \(r^2\le1/3\), compact below the threshold and noncompact
   at it. Its squared singular values are explicitly geometric.
   The compensated form is \(B_r^*B_r\), interpreted with a half-inverse
   metric on each side, not an everywhere-defined inverse operator.
2. On the complete 3D free scalar oscillator space,
   \(\mathcal B_\tau(f\otimes g)=(e^{-\tau D}f)(e^{-\tau D}g)\) is bounded
   exactly for \(\tau\ge\log3\). At \(\tau=\log4\), a proved weighted
   trace bound gives positive energy-tail error
   \(\operatorname{Tr}\mathcal R_L<7(3/4)^{2L}\).
   Corrected Gaussian trees with \(m\) external legs have the sharp global
   Hilbert condition \(\tau>\log(m-1)\), and a uniform association error.
   At fixed damping, the finite approximation bond dimension has
   \(\log R_\varepsilon=O((\log(1/\varepsilon))^{2/3})\) at fixed damping.
3. The commuting observables \(D,Q=\sum_\mu P_\mu K_\mu,J^2\) identify a
   spin-two primary by the joint value \((\Delta_*,0,6)\). The first basis
   \((1,D,Q,J^2)\) uses only four-point derivatives through order four.
   Exact free-field jets verify positivity and retain the stress atom.
   Prematurely restricting the Ward operator before composing \(Q^2\)
   instead produces a negative Gram determinant: an explicit regression
   against false exclusion.
4. At actual insertion radius \(r=1/8\), the free mixed local pair states
   admit an explicit compensated Gaussian preparation with known input
   Gram \(R_U\). Their primary-moment matrix satisfies
   \[
   0\preceq H-H_L\preceq
   84(L+1)^4(3/4)^{2L}(I_4\otimes R_U),\qquad L\ge6.
   \]
   Adding this positive tail before applying the atom inequality gives a
   certified finite-cutoff outer constraint.
5. The initial benchmark remains available: exact mixed Wick kernels,
   primary/descendant residue separation, a generalized-free positive
   control, the wrong-metric sewing counterexample, and a degree-eight
   rational certificate for a known free **energy** atom. The source
   paper's chiral pairing and state-counting assumptions were separately
   audited; no unrestricted tensor theorem is assumed to transfer to CFT.

## Reading map

* [Current result and next mathematical target](output/report.md).
* [Sharp bounded sewing, spectrum, and physical energy tail](work/bounded-sewing.md).
* [Global Gaussian tree condition and finite bond](work/gaussian-tree.md).
* [Primary moments from four-point jets and the finite relaxation](work/primary-jet.md).
* [Actual mixed radial preparation and safe tail completion](work/radial-tail-completion.md).
* [Initial mixed Wick kernel and primary residue](work/wick-gram.md).
* [Initial regulated tensor and metric obstruction](work/wick-tensor.md).
* [Spectral-atom principle and first rational certificate](work/spectral-atom.md).
* [Original shifted-crossing source audit](work/shifted-crossing-audit.md).
* [Source and attribution](reference.md).

## Reproduction

Run from this attempt directory. The new exact symbolic checks require
SymPy 1.14.0 and the Python standard library:

```sh
uv run --no-project python script/verify_sewing.py
uv run --no-project python script/verify_ward.py
```

Their recorded results are [sewing-verification.json](output/sewing-verification.json)
and [ward-verification.json](output/ward-verification.json). If SymPy is
absent, add `--with sympy==1.14.0` immediately after `--no-project`.
The Ward script optionally accepts `--output <path>`.

The earlier exact rational certificate uses only the standard library:

```sh
uv run --no-project python script/certify_atom.py
```

The earlier broader Wick/tensor regression uses NumPy, SymPy and mpmath:

```sh
uv run --no-project --with numpy==2.3.5 --with sympy==1.14.0 --with mpmath==1.3.0 python script/verify.py
```

Those checked outputs remain [verification.json](output/verification.json)
and [atom-certificate.json](output/atom-certificate.json). All rational
checks distinguish proved identities from numerical cross-checks.

## Boundary

* Only this attempt directory is written. The problem statement and
  parallel attempts remain read-only.
* Gaussian mode multiplication is not the full spacetime OPE. The local
  pair bridge is explicit and has the stated radius restriction; its
  tail bound does not cover the earlier \(r=1/2\) Ward configuration.
* Tree sewing does not establish loop convergence. Finite Hilbert norm of
  each separate cubic vertex does not ensure a globally finite sewn norm.
* The joint-atom LMI on known free data is a calibration. Unknown Ising
  jets must be varied over a valid feasible set; free values cannot be
  substituted as assumptions about the interacting theory.
* Empty \((3,4)\) refers to the ordinary free scalar's even pair-probe
  primary sector. The full theory has an odd primary at \(7/2\).
* No new Ising gap, isolated Ising solution, proof of non-Gaussianity,
  or resolution of problem 0013 is asserted.
