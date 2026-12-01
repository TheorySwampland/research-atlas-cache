# Attempt: Free-field crossing

**Target.** Develop the continuum crossing route associated with problem
0013, beginning with exact free-field tests of the proposed transfer from
Euclidean tensor spectral geometry. The target channel is the
\(\mathbb Z_2\)-even spin-two sector of mixed identical-pair probes. The
lattice-to-continuum construction and the separate non-Gaussianity attempt
are outside this attempt's result.

**Route.** Fix the radial Hilbert metric, compute mixed Wick Gram kernels,
resolve primaries from energy-degenerate descendants, test regulated OPE
tensors and their sewing metric, and replace ideal-projector approximation
by a direct positive spectral-atom constraint.

**Status.** First free-field benchmark completed. Exact identities,
counterexamples, low-energy primary residues, and a finite rational atom
certificate are proved and checked. A crossing optimization over unknown
interacting CFT data has not yet been implemented or certified.

**Conclusion.** Norm and sewing data are indispensable in this transfer:
algebraically equivalent regulated tensors have different Schmidt tails,
and ordinary contraction after damping can break Gaussian associativity.
The concrete continuation is the mixed moment constraint
\(H_N-(v_*\otimes I)W(v_*\otimes I)^\dagger\succeq0\), with \(W\succeq0\),
inside a valid crossing feasible set.

## Result

1. The free scalar with \(\epsilon=:\phi^2:/\sqrt2\) has the exact
   mixed kernel \(K=\bigl(\begin{smallmatrix}A&2A\\2A&4A+B\end{smallmatrix}\bigr)\),
   where \(A\) and \(B\) are positive two- and four-particle kernels.
   A null species direction in the bilinear sector has nonzero norm in
   the full pair-state space.
2. Explicit Fock projections separate stress and scalar descendants at
   energy three. They give the even spin-two primary residues
   \(16(1,2)(1,2)^{\mathsf T}\) at dimension three and
   \((1024/3)e_\epsilon e_\epsilon^{\mathsf T}\) at dimension four, in the
   stated radial/Legendre normalization. A generalized-free control has
   positive residue \((336/5)(1,2)(1,2)^{\mathsf T}\) at dimension \(7/2\).
3. The scalar-power three-point tensor has an exactly solvable regulated
   Hilbert norm and geometric Schmidt spectrum. An explicit tuple detects
   the incorrect internal metric after damping, before any cutoff.
4. A degree-eight rational polynomial and a rigorous infinite-tail bound
   certify normalized free-field **energy** mass at \(7/2\) below
   \(8.17538\times10^{-8}\). This validates the moment machinery on known
   data; it is not an interacting primary-gap certificate.
5. The source paper's one-fermion pairing already has inverse Euclidean
   norm at least \(\binom{2N}{N}\). Its integral invertibility alone cannot
   supply the bounded-Hilbert-metric transfer. The chiral and three-dimensional
   Fock counting exponents also differ.

## Reading map

* [Result, interpretation, and next problem](output/report.md).
* [Mixed radial kernel and primary resolution](work/wick-gram.md).
* [Regulated Wick tensor, exact Schmidt tail, and sewing obstruction](work/wick-tensor.md).
* [Finite atom inequality and exact free-field certificate](work/spectral-atom.md).
* [Audit of the original shifted-crossing construction](work/shifted-crossing-audit.md).
* [Source and attribution](reference.md).

## Reproduction

From this attempt directory, the exact rational certificate requires only
the Python standard library:

```sh
uv run --no-project python script/certify_atom.py
```

The broader analytic/numeric regression uses NumPy, SymPy and mpmath:

```sh
uv run --no-project python script/verify.py
```

The recorded run used NumPy 2.3.5, SymPy 1.14.0 and mpmath 1.3.0. If those
packages are absent, a standalone reproducible invocation is:

```sh
uv run --no-project --with numpy==2.3.5 --with sympy==1.14.0 --with mpmath==1.3.0 python script/verify.py
```

The latter command may install these packages. The checked output is
[verification.json](output/verification.json); the exact witness is
[atom-certificate.json](output/atom-certificate.json).

## Boundary

* Only this attempt directory is written; the problem statement and the
  parallel Euclidean parity-tensor attempt are read-only.
* Empty \((3,4)\) refers to the even pair-probe primary sector of the
  ordinary free scalar. The full theory has an odd primary
  \(:\phi T_{\mu\nu}:\) at dimension \(7/2\).
* A projected-channel null, a full Hilbert null, and a small numerical
  Gram eigenvalue are distinct claims.
* The Hermite sewing test is a Gaussian polynomial-algebra benchmark
  using genuine scalar-power three-point coefficients; it is not the full
  cross-ratio-dependent three-dimensional OPE.
* No exact Ising decoupling, isolated Ising solution, new certified Ising
  exclusion region, or resolution of problem 0013 is asserted.
