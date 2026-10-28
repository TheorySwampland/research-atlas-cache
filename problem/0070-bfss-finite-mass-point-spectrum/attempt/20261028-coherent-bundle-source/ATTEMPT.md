# A common sixteen-charge coherent bundle source

**Goal.** Decide whether the exact positive point spectra of the original relative SU(N) BFSS Hamiltonians admit a finite strictly positive accumulation under 2N epsilon along increasing ranks.

**Route.** Differentiate the actual selected fast ground line using its frozen charge inverse; remove Clifford coordinate-count losses by two covariance contractions; use the variance structure of the sixteen-line Gram mismatch to build a smooth coherence gate; project the actual physical source onto one common line, retaining the induced Berry connection.

**Status.** Two forward analytical derivations are recorded on the pinned original slice and preceding source interfaces. They have not received an independent proof audit. The original point-spectrum question remains open.

**One-sentence conclusion.** A single changed coefficient now satisfies all sixteen compressed slow charge equations, retains existing exterior norm and its full canonical slow-form control, and pays the actual Berry geometry at R>>N^8; neither positive exterior mass nor a point-spectrum conclusion is supplied.

## Main advance

The preceding attempt established unprojected fast/slow separation and measurable coherent-line observation at the sufficient scale R>>N^(17/2). It did not justify passing a slow differential equation through a moving fast projection.

This batch supplies that missing operation with a different, smooth choice: use one actual selected line P_*(b), multiply by a smooth cutoff in the mismatch Delta(b), and preserve the same resulting left map for every original charge label. It does not differentiate the predecessor's discontinuous top-eigenvalue projector.

Let A_{R,L} be the unchanged physical binary source map, including its shrinking fast gate, exact slice unitary, continuous labels and relative center. For the sixteen actual admissible fast ground lines, set

\[
 \mathcal B(b)=\frac1{16}\sum_\beta P_\beta(b),\qquad
 \Delta(b)=1-\operatorname{Tr}_{\rm fast}\mathcal B(b)^2,
\]
\[
 C_{R,L,\theta}=f(\Delta/\theta)P_*A_{R,L},
\]

where f is smooth, equals one below one, and vanishes above two. The fast trace does not include slow multiplicity.

At the original mass cutoff P_{N,B}=1_[0,B/(2N)](H_N), choose

\[
 R_N=N^8\ell_N,\qquad \ell_N\to\infty,\qquad
 L_N=16\log N,\qquad\theta_N=N^{-1}.
\]

The [common-source theorem](work/coherent-bundle-source.md) proves

\[
 \boxed{\max_\alpha\| (\mathscr D_\alpha C_N
                      -C_NQ_{N,\alpha})P_{N,B}\|
    \le C_B(N^{-1/2}\ell_N^{-1}+N^{-1})
    =o_B(N^{-1/2}).}
\]

The target mathscr D_alpha is the actual compressed slow charge on the moving line. In a local section it contains the Berry covariant derivative, the original interacting-block potential, and the free relative center. The connection is not discarded. The same map C_N and the original right Clifford matrices work for all sixteen labels.

Its norm capture is

\[
 \boxed{\|C_Nu\|^2\ge\|\eta_{R_N}u\|^2
  -C_B(N^{-5/2}\ell_N^{-3}+N^{-7/2}\ell_N^{-1}+N^{-8})\|u\|^2.}
\]

This holds on the complete spectral band, including continuous packets. The original eta_R equals one outside 2R and vanishes inside R; its norm is not assumed bounded below.

For an exact normalized original point multiplet of energy epsilon_N<=B/(2N), w=C_N Psi satisfies the full canonical slow-form estimate

\[
 \boxed{\mathfrak s[w]\le\varepsilon_N\|w\|^2
                      +C_B(N^{-1}\ell_N^{-1}+N^{-3/2}).}
\]

This is not just a bound for the projected derivative: the positive normal-derivative energy of the moving line has been included.

## New geometric input

The [fast-line geometry theorem](work/fast-line-geometry.md) works on the actual ordered binary backgrounds, with s=|b| and gap g>=s/(16N^(3/2)). For each admissible selected line it gives

\[
 \boxed{\sum_\mu\|\partial_\mu P_*\|_{\rm HS}^2
        \le C N^{14}/s^2,\qquad
        \|[D_\alpha,P_*]\|\le C N^7/s.}
\]

The first proof differentiates the real noncommuting missing-momentum expression and sums its color derivatives with the adjoint Casimir. The actual Gaussian times fermion-vacuum structure permits a Clifford covariance contraction, avoiding a factor counting fast fermions.

A second covariance contraction, this time on the slow Clifford factor, removes the apparent extra factor N in the slow charge commutator. It gives the genuine positive geometric energy

\[
 0\le\mathcal V_{\rm geom}\le C N^{14}s^{-2}I.
\]

The Berry curvature has Hilbert--Schmidt coordinate norm at most C N^14/s^2. It need not vanish, and no phase-dependent bound for the connection itself is substituted for this statement.

The Gram variance also gives a stronger scalar derivative estimate:

\[
 \boxed{|\nabla\Delta|^2\le C N^{14}s^{-2}\Delta,
 \qquad\|[D_\alpha,f(\Delta/\theta)]\|
                  \le C N^7/(s\sqrt\theta).}
\]

This theta^(-1/2) cost, rather than theta^(-1), is essential to the displayed radius improvement.

## Why the common source closes

Projection onto P_* alone does not kill the other fifteen fast charges. The exact source keeps that term. On the coherence gate, the original line overlaps give

\[
 \|f(\Delta/\theta)P_*E_\beta v\|^2
                    \le512\theta\|E_\beta v\|^2
\]

in the admissible spinor basis. Rotating back by the fixed orthogonal basis change preserves the sixteen-row norm. Thus the previously controlled fast energy pays the noncommon-kernel term; no operator E_beta P_* is assumed small.

The projected equation also retains the original physical source, the normal-to-tangential derivative coupling, and the derivative of the coherence gate. All four terms are explicit in the proof. The normal coupling even has an s^(3/2)-weighted bound, obtained from the preceding positive half-radius norm of the fast complement.

At R=N^8 ell_N the inherited unprojected fast-energy budget contains ell_N^(-2), which can exceed the mass scale N^(-1). The gate with theta=1/N converts it to a charge source N^(-1/2)ell_N^(-1), while paying its own derivative at the same order. Hence the new result does not assume the older unprojected energy separation at this smaller radius.

## Remaining boundary

This is a controlled first-order bundle source and form result, not an exact eigenstate or an adiabatic spectral-type theorem. The compressed charges retain Berry curvature and are not identified with the unmodified canonical child supersymmetry algebra. Their second-order realization is not asserted by differentiating the source.

Fast projection generally destroys the shrinking spatial tube. Only the actual slow-background support and gap are retained. The projected field is not claimed to belong to every original fast-charge domain; the proof uses E_beta on the unprojected vector where its domain is established.

Most importantly, norm capture is not a quantitative lower bound on exterior norm. A normalized approximate source follows only when the captured norm can be kept away from zero, or when its error is separately compared with that actual norm. The original interacting-core versus exterior-mass problem is still unresolved.

## Record

The two proof notes and [source ledger](source.md) contain the complete covariance, derivative, domain, rank and source accounting. Only this new attempt directory is written. No numerical example, rank scan, routine executable certificate, or independently commissioned review was added. Operational publication checks are separate from mathematical certification.
