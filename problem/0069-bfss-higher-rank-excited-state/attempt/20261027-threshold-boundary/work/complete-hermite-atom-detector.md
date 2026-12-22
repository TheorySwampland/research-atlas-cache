# A complete finite-frame test for positive spectral atoms

Date: 2026-10-28. Cache batch: 006. **Status:** a conditional, point-spectrum-complete detection and exclusion framework for the actual SU(3) operator. It does not evaluate the unknown moment constant or a BFSS detector matrix, and it establishes neither a new eigenvalue nor an exclusion interval.

## Why change the observable

The [frozen-preparation theorem](frozen-preparation-energy-selection.md) controls selected low-response directions at selected energies. Every positive eigenvector might lie in its discarded directions. This note does not attempt to delete that possibility. It replaces the prepared packet space by a full physical Hermite frame which, under an inherited uniform moment estimate, captures every positive eigenvector below a fixed energy ceiling with a uniform lower bound.

The normalized resolvent at a shrinking height then distinguishes atoms rather than selecting around them. The atom limit and the Poisson-kernel convolution below are standard spectral-calculus mechanisms. The BFSS-specific bridge here is the complete physical finite frame, its explicit occupation cutoff in terms of one moment constant, and the residual implementation in [the companion note](hermite-full-residual.md). Resolvent computation with rectangular, rather than merely square, truncations is established general methodology; see M. J. Colbrook, *Computing Spectral Measures and Spectral Types*, Communications in Mathematical Physics 384 (2021), 433–501, [Theorem 2.1 and Section 1.2](https://doi.org/10.1007/s00220-021-04072-4). The needed statements are proved below and in the companion note.

## Exact model and inherited premise

Use the undeformed, gauge-singlet SU(3) Hamiltonian in [the read-only problem statement](../../../problem.md), with 72 Cartesian bosonic coordinates and the full Clifford fiber of dimension \(2^{64}\). Equivalently, the statement is at `../../problem.md` relative to the attempt root. In the trace-orthonormal color basis \(t^a=\lambda_a/\sqrt2\),

\[
H=-\tfrac12\Delta_X+V_B(X)+V_F(X),\qquad V_B\ge0.
\tag{1}
\]

For the real symmetric gamma representation and color normalization verified in the companion script,

\[
\|V_F(X)\|\le c_F|X|,\qquad c_F=2688
\tag{2}
\]

is a valid deliberately coarse bound. The constant is proved in the companion note, not inferred from a vacuum expectation.

The substantive inherited input is equation (3) of [SU(3) exclusion of zero accumulation](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-zero-accumulation.md): for each fixed \(M\ge1\), a finite \(C_M\ge1\) satisfies

\[
H\psi=e\psi,\quad0<e\le M
\quad\Longrightarrow\quad
\|\rho\psi\|\le C_M\|\psi\|,
\qquad \rho=(1+|X|^2)^{1/2}.
\tag{3}
\]

This includes every rotation type, parity and charge partner. Its source proof is inherited and not independently audited here. **Its numerical constant is not supplied by this batch.** The source derives this estimate after proving qualitative bounded-band point finiteness; the present argument is not an independent replacement for that source chain.

## Complete physical Hermite visibility

Let

\[
\mathcal O=-\Delta_X+|X|^2+1.
\tag{4}
\]

On total bosonic Hermite occupation \(q\), its eigenvalue is \(2q+73\). Let \(P_n\) retain every bosonic occupation \(q\le n\), the entire Clifford fiber, and the exact SU(3)-singlet condition. The oscillator commutes with the gauge action, physical rotations and fermion parity, so this is a finite-rank orthogonal projector on the actual physical space. No superspin, Clifford or valley truncation is imposed. Write \(d_n=\operatorname{rank}P_n\); the coarse ambient bound is

\[
d_n\le2^{64}\binom{n+72}{72}.
\tag{5}
\]

For a normalized eigenvector in (3), scalar form localization and (1)–(2) give

\[
\tfrac12\|\nabla\psi\|^2+\langle\psi,V_B\psi\rangle
\le M+c_F C_M.
\tag{6}
\]

To justify the separate nonnegative terms, first apply the eigenvector localization identity to \(\chi_R\psi\), where \(\chi_R\) is one on \(B_R\) and its gradient is \(O(R^{-1})\). The negative Yukawa contribution is at most \(c_F\int |X||\chi_R\psi|^2\le c_F C_M\). The cutoff-current term tends to zero. Weak lower semicontinuity of the kinetic term and Fatou for \(V_B\) prove (6); no cancellation of two infinite forms is used.

Consequently

\[
\langle\psi,\mathcal O\psi\rangle\le
K_M:=2M+5376C_M+C_M^2.
\tag{7}
\]

On \(1-P_n\) the oscillator is at least \(2n+75\). Thus

\[
\|(1-P_n)\psi\|^2\le\frac{K_M}{2n+75}.
\tag{8}
\]

Fix, for the entire energy band, an integer

\[
n\ge\max\{0,\lceil(4K_M-75)/2\rceil\},\qquad
c:=1-\frac{K_M}{2n+75}\ge\frac34.
\tag{9}
\]

Then every actual positive eigenspace in the band has the same quantitative visibility:

\[
\boxed{\Pi_eP_n\Pi_e\ge c\Pi_e,
\qquad\Pi_e=\mathbf1_{\{e\}}(H),\quad0<e\le M.}
\tag{10}
\]

The inequality applies to every linear combination within a single eigenspace because (3) does. It does not assume the same moment estimate for a combination of different energies. In particular any finite orthonormal family of band eigenvectors has size at most \(d_n/c\), by summing \(\|P_n\psi_j\|^2\ge c\). This recovers finiteness conditionally on (3), not independently of the source's proof of (3).

Choose an isometry \(U_n:\mathbb C^{d_n}\to\mathcal H_{\rm phys}\) with \(U_nU_n^*=P_n\). For the finite atomic Gram

\[
A_e=U_n^*\Pi_eU_n,
\tag{11}
\]

the nonzero eigenvalues coincide with those of \(\Pi_eP_n\Pi_e\) on \(\operatorname{Ran}\Pi_e\). Hence

\[
\boxed{\operatorname{rank}A_e=\dim\ker(H-e),\qquad
\sigma(A_e)\subset\{0\}\cup[c,1].}
\tag{12}
\]

Unlike the earlier packet map, this fixed complete frame cannot miss a band eigenvector. This assertion requires a frame satisfying (9); the unevaluated \(C_M\) cannot be silently replaced by a guessed cutoff.

## Shrinking-height detection of the discarded direction

For \(\eta>0\), define the full physical response matrix

\[
R_\eta(E)=U_n^*\frac{\eta^2}{(H-E)^2+\eta^2}U_n.
\tag{13}
\]

At a fixed real \(E\), spectral calculus gives

\[
0\le R_{\eta'}(E)\le R_\eta(E)\le I\quad(0<\eta'<\eta),
\qquad
\boxed{R_\eta(E)\longrightarrow A_E\text{ in matrix norm as }\eta\downarrow0.}
\tag{14}
\]

Indeed the scalar multiplier decreases pointwise to \(\mathbf1_{\{E\}}\); dominated convergence proves every matrix entry converges, and the input dimension is fixed and finite. The physical Hilbert space is not truncated in (13).

For \(0<E\le M\), equations (12)–(14) imply

\[
\boxed{\dim\ker(H-E)=\lim_{\eta\downarrow0}
\operatorname{rank}\mathbf1_{[1/2,\infty)}(R_\eta(E)).}
\tag{15}
\]

The integer stabilizes at sufficiently small height for each fixed \(E\). If \(E\) is an eigenvalue, its visible eigenvalues are at least \(3/4\) at every height. If it is not, the entire matrix tends to zero. The pointwise stabilization height is not evaluated and is not claimed uniform in energy.

More generally, if \(E_j\to e\in(0,M]\), \(\eta_j\downarrow0\), and \(\|R_{\eta_j}(E_j)\|\ge a>0\) for every \(j\), then \(\Pi_e\ne0\). To see this, remove the atom at \(e\). On every remaining spectral value the varying-center multiplier tends to zero and is bounded by one; finite-dimensional dominated convergence makes this part tend to zero in norm. The atom's multiplier is at most one. Thus the hypothesis implies \(\|A_e\|\ge a\). This is an infinite-scale persistence statement, not a certificate from finitely many observed peaks.

The full sixteen-charge algebra makes every positive physical multiplicity a multiple of 256. The stabilized rank in (15) is therefore in \(256\mathbb N_0\). The finite-height matrix does not in general commute with normalized supercharges: no 256-divisibility of its finite-height rank or of each atomic Gram eigenvalue multiplicity is asserted.

## A rigorous single-height exclusion and count

No limiting background estimate is needed to get a one-sided exclusion certificate. Each actual band atom contributes the positive matrix

\[
R_\eta(E_0)\ge
\frac{\eta^2}{(e-E_0)^2+\eta^2}A_e.
\tag{16}
\]

If a certified upper bound \(\|R_\eta(E_0)\|\le b<c\) is available, then there is no band eigenvalue in the open interval

\[
\boxed{|e-E_0|<\eta\sqrt{c/b-1}.}
\tag{17}
\]

Equivalently, a strict bound
\(\|R_\eta(E_0)\|<c\eta^2/(r^2+\eta^2)\)
excludes every eigenvalue in the closed interval \([E_0-r,E_0+r]\cap(0,M]\).

Retaining all atoms and taking a trace gives a multiplicity bound

\[
\boxed{
\sum_{\substack{0<e\le M\\|e-E_0|\le r}}\dim\ker(H-e)
\le\frac{r^2+\eta^2}{c\eta^2}\operatorname{Tr}R_\eta(E_0).
}
\tag{18}
\]

Here different atom Grams need not be orthogonal; positivity and the additive spectral measure suffice. In the full physical model the left side is a multiple of 256. In particular an upper bound on the right side strictly below 256 excludes the whole interval. The complete frame and both parities are essential for this use of supersymmetry.

## An energy-integrated atom observable

The first energy integral in batch 005 is insensitive to spectral type. Its *quadratic matrix response* is different. Let \(w\ge0\) be continuous with compact support in \((0,M)\), and put

\[
\mathcal W_\eta(w)=\frac{2}{\pi\eta}
\int_{\mathbb R}w(E)\operatorname{Tr}(R_\eta(E)^2)\,dE.
\tag{19}
\]

Then

\[
\boxed{\lim_{\eta\downarrow0}\mathcal W_\eta(w)
=\sum_e w(e)\operatorname{Tr}(A_e^2).}
\tag{20}
\]

Both absolutely continuous and singular continuous contributions disappear. The BFSS visibility bound consequently gives

\[
\boxed{
c^2\sum_{0<e<M}w(e)\dim\ker(H-e)
\le\lim_{\eta\downarrow0}\mathcal W_\eta(w)
\le\sum_{0<e<M}w(e)\dim\ker(H-e).
}
\tag{21}
\]

In particular the limit is zero exactly when there is no eigenvalue where \(w>0\). Applied to a sequence of bounded high-energy bands with their corresponding complete frames, this tests the rank-three part of the original unbounded-point-spectrum question. No such limit has been evaluated for BFSS here.

For completeness, write the finite positive matrix measure as
\(d\mathsf M(\lambda)=U_n^*d\mathbf1_\lambda(H)U_n\).
Relative to its scalar trace measure it has a positive matrix density. Thus
\(\operatorname{Tr}(d\mathsf M(\lambda)d\mathsf M(\mu))\)
defines a positive finite product measure, of total mass \(d_n\). The elementary convolution is

\[
\int_{\mathbb R}
\frac{\eta^2}{(\lambda-E)^2+\eta^2}
\frac{\eta^2}{(\mu-E)^2+\eta^2}\,dE
=\frac{2\pi\eta^3}{(\lambda-\mu)^2+4\eta^2}.
\tag{22}
\]

It follows either by residues or convolution of two normalized Cauchy kernels. After multiplication by \(2/(\pi\eta)\), this is bounded by one, tends to zero off the diagonal, and equals one on it. With the continuous weight \(w\), the diagonal limit is \(w(\lambda)\); concentration of the squared kernel proves that assertion. Dominated convergence on the finite positive product measure proves (20). Its diagonal mass is exactly the sum of squared atomic Grams, not the mass of a continuous spectral density.

There is also a finite-height version useful for exclusion. Let \(I=[a,b]\subset(0,M]\), and integrate (19) with indicator weight over \(I_\eta=[a-\eta,b+\eta]\). Positivity of all trace cross terms and (12) give

\[
\boxed{
\frac{2}{\pi\eta}\int_{I_\eta}\operatorname{Tr}(R_\eta(E)^2)dE
\ge\left(\frac12+\frac1\pi\right)c^2
\sum_{e\in I}\dim\ker(H-e)
>\frac9{11}c^2\sum_{e\in I}\dim\ker(H-e)
}
\tag{23}
\]

when the sum is nonzero; replace the last strict inequality by a weak one when it is zero. For each atom integrate its squared Lorentzian just on \([e-\eta,e+\eta]\), which is contained in \(I_\eta\). Its normalized integral is \(1/2+1/\pi>9/11\). A certified upper bound on the left strictly below \((9/11)c^2\cdot256\) therefore excludes *all* positive point spectrum in \(I\), without assuming a limiting absorption principle. This requires a certified full-matrix integral, not an unchecked energy grid.

## Certification boundary

The companion note gives finite rectangular Hermite residuals for (13) with no missing spatial boundary term: for a trial in occupation \(\le m\), the entire residual lies in occupation \(\le m+4\). This removes an infinite residual-tail obligation, but does not evaluate the matrices or make them small.

A single finite-height large response, or several stable-looking responses, does not prove an atom. Replacing an atomic scalar measure by an atomless measure in an interval of width \(\epsilon\) changes the normalized Lorentzian matrix at a fixed height by at most \(C\epsilon/\eta\), since the scalar kernel has derivative at most \(1/\eta\). Thus any finite list of positive heights can be mimicked arbitrarily closely by a sufficiently narrow continuous component. A lower atom certificate needs a proved continuum-leakage/tail bound or a genuine infinite-scale argument. None is supplied for BFSS here.

What is now complete, conditionally on (3), is the **visibility quantifier**: all positive band eigenspaces, rather than a response-selected fraction of one packet space, are tested with atomic singular values bounded below by \(3/4\). What is still missing is a numerical bound for \(C_M\), construction and enclosure of the required finite physical matrices, and a verified inequality in (17), (18), or (23), or a nonzero limiting result in (20). The original all-rank assertion remains unresolved.
