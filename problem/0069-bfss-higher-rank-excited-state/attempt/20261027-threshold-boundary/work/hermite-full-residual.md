# Full BFSS residuals from four additional Hermite shells

Date: 2026-10-28. Cache batch: 006. **Status:** an exact finite residual representation for the specified full BFSS Hamiltonian, a convergent fixed-height least-squares route, and an evaluated physical SU(3) test column. No BFSS eigenvalue, full detector matrix or exclusion interval has been computed.

## Full operator and physical truncation

Use precisely the [problem's](../../../problem.md) undeformed relative gauge-singlet operator. For SU(N), put \(D=9(N^2-1)\) and retain the complete Clifford module \(F_N\). Let \(P_m\) denote the bosonic Hermite total-occupation cutoff \(q\le m\), tensored with \(F_N\), then restricted to exact gauge singlets. The bosonic oscillator is \(-\Delta+|X|^2+1\), with eigenvalues \(2q+D+1\). This finite projection commutes with gauge transformations, rotations and parity. It does not commute with the BFSS Hamiltonian or its supercharges.

On global Schwartz vectors, H is the sum of kinetic differential terms of degree two, quartic bosonic multiplication terms, and linear coordinate multiplication with bounded fermion matrices. Creation and annihilation formulas therefore prove the **exact** support relation

\[
\boxed{(1-P_{m+4})HP_m=0.}
\tag{1}
\]

Each factor of \(x_j\) or \(p_j\) changes total oscillator occupation by at most one. Quartic multiplication changes it by at most four. Gauge projection does not enlarge that range because H and the oscillator cutoff are equivariant. This holds at every fixed rank and retains every Clifford state and every Gauss-law coupling. It is not a large-radius approximation.

## Rectangular residual, not a compressed equation

Choose physical orthonormal frames \(U_m\) and \(U_n\) for the ranges of \(P_m\) and \(P_n\), with \(m\ge n\). Set \(z=E+i\eta\), \(\eta>0\), and form

\[
\mathsf L_m(z)=U_{m+4}^*(H-z)U_m,
\qquad \mathsf J_{m+4,n}=U_{m+4}^*U_n.
\tag{2}
\]

For any trial matrix \(Y:\mathbb C^{d_n}\to\mathbb C^{d_m}\), the global-domain column \(X=U_mY\) has the full residual

\[
\boxed{(H-z)X-U_n
=U_{m+4}\,[\mathsf L_m(z)Y-\mathsf J_{m+4,n}].}
\tag{3}
\]

Thus its Hilbert-space operator norm is exactly the finite residual matrix norm. The four added output shells cannot in general be omitted. All Hermite functions are global Schwartz functions, so there is no unmatched Dirichlet normal derivative or exterior boundary distribution. A merely square solve using \(U_m^*HU_m\) does not give (3) unless its omitted output shells are separately retained.

For Hermitian H on this core,

\[
\|\mathsf L_m(z)y\|^2
=\|(H-E)U_my\|^2+\eta^2\|y\|^2
\ge\eta^2\|y\|^2.
\tag{4}
\]

The rectangular least-squares problem is therefore injective and has a unique minimizer for each input column. QR or certified singular-value methods may be used; no numerical stability claim for forming normal equations is intended.

The same construction can be made in the full finite ambient Hermite/Clifford basis when the supplied input is gauge invariant. The finite least-squares problem is gauge covariant and its minimizer is unique, so its solution is gauge invariant. This is an alternative to constructing an explicit singlet basis, not permission to discard fermions or to replace physical inputs by nongauge-singlets. Symmetry-adapted bases are likely indispensable for tractable sizes.

## Normalized response and Gram error

Let

\[
S=\eta(H-z)^{-1}U_n,
\qquad \widehat S=\eta U_mY,
\qquad \|\mathsf L_m(z)Y-\mathsf J_{m+4,n}\|\le r.
\tag{5}
\]

Self-adjointness implies \(\|\eta(H-z)^{-1}\|\le1\). Equation (3) consequently gives

\[
\|S-\widehat S\|\le r.
\tag{6}
\]

If \(\|\widehat S\|\le a\) and finite integration/rounding has error \(\epsilon_G\), then

\[
\boxed{\|R_\eta(E)-\widehat R\|
\le2ar+r^2+\epsilon_G,\qquad
R_\eta(E)=S^*S,\quad\widehat R\approx\eta^2Y^*Y.}
\tag{7}
\]

There is no extra inverse-height factor in this normalized response error. Small height can nevertheless make the least-squares system extremely ill-conditioned and require large trial spaces. If the assembled rectangular matrix has a certified error \(\epsilon_L\), add \(\epsilon_L\|Y\|\) to the computed residual bound; input-frame and coefficient errors must also be included. A residual from rounded coefficients alone is not automatically a certified full residual.

With \(\delta=2ar+r^2+\epsilon_G\), one may use
\(\lambda_{\max}(\widehat R)+\delta\)
as a true norm upper bound and
\(\operatorname{Tr}\widehat R+d_n\delta\)
as a trace upper bound in the [complete-frame exclusion criteria](complete-hermite-atom-detector.md). The large trace error factor must not be dropped.

## Why the fixed-height procedure converges

The union of physical Hermite spaces is an operator core for H. Here is a direct justification consistent with the problem's domain prescription.

The coefficients of H are polynomial and the Clifford matrices are finite. Ladder estimates give, on Schwartz functions,

\[
\|Hf\|\le C_N\|(-\Delta+|X|^2+1)^2f\|.
\tag{8}
\]

For a physical compactly supported smooth \(f\), its Hermite projections converge in the oscillator-squared graph norm. They remain physical because \(P_m\) commutes with the compact gauge group. Equation (8) implies \(P_mf\to f\) in the H graph norm. Since the problem fixes the self-adjoint closure on physical compactly supported smooth functions, the finite Hermite span is a core for that same realization.

For a fixed finite input frame and fixed nonreal z, each exact resolvent column belongs to \(D(H)\) and can therefore be approximated in H graph norm by finite Hermite columns. Their full residuals tend to zero. The best rectangular least-squares residual is no larger and also tends to zero; summing finitely many column errors proves convergence in the input operator norm. Thus every fixed-height finite-frame response can in principle be approximated to any prescribed accuracy by the full residual test. This proves convergence, not a useful complexity bound or a rate uniform as \(\eta\to0\).

This is an application of the established rectangular-resolvent approach of Colbrook, [*Computing Spectral Measures and Spectral Types* (2021), Theorem 2.1](https://doi.org/10.1007/s00220-021-04072-4). The specific simplification here is the exact BFSS occupation bandwidth four, which removes an unknown omitted-row tail from the residual.

## Explicit SU(3) normalization and a linear Yukawa bound

Take \(t^a=\lambda_a/\sqrt2\), where \(\lambda_a\) are the Gell-Mann matrices. Write \([t^a,t^b]=i\sqrt2 f^{abc}t^c\), with standard real SU(3) constants \(f^{abc}\). Then

\[
V_B=\sum_{I<J,c}\left(\sum_{a,b}f^{abc}x_I^ax_J^b\right)^2.
\tag{9}
\]

Let the 128 Hermitian Majoranas \(\gamma_{a\alpha}\) satisfy \(\{\gamma_j,\gamma_k\}=2\delta_{jk}\); the problem's fermions are \(\psi=\gamma/\sqrt2\). The exact Yukawa term is

\[
V_F=\sum_{I,b}x_I^bF_{I,b},\qquad
F_{I,b}=-\frac{i\sqrt2}{4}
\sum_{a,c,\alpha,\beta}f^{abc}\Gamma^I_{\alpha\beta}
\gamma_{a\alpha}\gamma_{c\beta}.
\tag{10}
\]

The script supplies nine real symmetric signed-permutation \(16\times16\) gamma matrices and verifies every Euclidean Clifford relation. Each has 16 nonzero entries of magnitude one. The color sum has at most 56 ordered pairs with \(a\ne c\), and \(|f^{abc}|\le1\). Thus

\[
\|F_{I,b}\|\le224\sqrt2,
\qquad
\|V_F(X)\|\le\sqrt{72}\,224\sqrt2\,|X|
=2688|X|.
\tag{11}
\]

This is the global bound used in the companion visibility theorem. It keeps the whole operator norm; the much smaller vacuum column norm below does not replace it.

## An evaluated actual physical column

Let

\[
g_0(X)=\pi^{-18}e^{-|X|^2/2},\qquad
\Omega=g_0\otimes|0_F\rangle,
\tag{12}
\]

where \(|0_F\rangle\) is the vacuum of the 64 complex fermions
\((\gamma_{a,2j}+i\gamma_{a,2j+1})/2\), \(a=0,\ldots,7\), \(j=0,\ldots,7\). The color action preserves this polarization, and every color generator annihilates the vacuum. The bosonic Gaussian is also color invariant. Hence \(\Omega\) is a genuine normalized physical SU(3) Schwartz vector. It need not be a Spin(9) singlet, which the problem does not require at positive energy.

The executed script evaluates the full column moments exactly:

\[
\boxed{\langle\Omega,H\Omega\rangle=234,\qquad
\|H\Omega\|^2=60579,\qquad
\|(H-234)\Omega\|^2=5823.}
\tag{13}
\]

Here is the independently inspectable calculation. In \(|g_0|^2\), every real coordinate has variance \(1/2\). For one spatial pair, write its summand of (9) as \(V_{IJ}\). Exact Wick contraction with the verified SU(3) constants gives

\[
\mathbb E V_{IJ}=6,\qquad
\mathbb E V_{IJ}^2=135/2.
\tag{14}
\]

The conditional mean given one of its color vectors x is \((3/2)|x|^2\). Two distinct pairs sharing one spatial index therefore have covariance 9; disjoint pairs are independent. There are 36 spatial pairs and 252 unordered pairs of spatial pairs with one index in common. Consequently

\[
\mathbb E V_B=216,\qquad
\mathbb E V_B^2=216^2+36(135/2-36)+2\cdot252\cdot9=52326.
\tag{15}
\]

Since \(Tg_0=(36-|X|^2/2)g_0\),

\[
\mathbb E T=18,\quad\|Tg_0\|^2=333,\quad
2\operatorname{Re}\langle Tg_0,V_Bg_0\rangle=7344.
\tag{16}
\]

The last equality uses quartic homogeneity: \(\mathbb E[|X|^2V_B]=38\mathbb EV_B\). The script acts every bilinear in (10) on the full 64-mode fermion vacuum by exact Jordan–Wigner bit arithmetic, without enumerating or truncating the Clifford module. It gives

\[
\|V_F\Omega\|^2=576.
\tag{17}
\]

The bosonic and Yukawa outputs have respectively even and odd bosonic parity, so their cross term is zero. Equations (15)–(17) give \(333+7344+52326+576=60579\), proving (13).

The four-shell padding is sharp even on the physical space. The potential contains \((x_1^1)^2(x_2^2)^2\) with coefficient one. On the oscillator vacuum its component with two excitations in each of these coordinates has amplitude \(1/2\), with the fermion vacuum unchanged. No kinetic or Yukawa term reaches bosonic occupation four. Thus \(P_4H\Omega-P_3H\Omega\ne0\). Individual occupation components need not be gauge invariant, but their total grade-four sum is, because H and the grade projector preserve gauge invariance.

## A concrete warning against square truncation

The one-dimensional compression onto \(\mathbb C\Omega\) has eigenvalue 234. It is **not** evidence for a full BFSS eigenvalue. At \(z=234+i\eta\), the square-compression inverse uses \(X=(i/\eta)\Omega\), whose full residual norm is \(\sqrt{5823}/\eta\).

If instead one minimizes the full residual on the same trial line, the optimal scalar is \(i\eta/(5823+\eta^2)\), and

\[
\boxed{\min_c\|(H-234-i\eta)c\Omega-\Omega\|^2
=\frac{5823}{5823+\eta^2}.}
\tag{18}
\]

At \(\eta=1/16\), this is \(1490688/1490689\), not a small certificate. This is a calculation in the actual BFSS operator, not only an abstract spectral-pollution example. It demonstrates the necessity of retaining the physical residual and more trial columns.

## Reproducibility and remaining task

[check-hermite-detector.py](../script/check-hermite-detector.py) was run with `uv run --offline` and SymPy 1.14.0. Its [certificate](../output/hermite-detector-certificate.json) verifies the color/gamma normalization, the exact physical column (13), the four-shell witness, and a separately labelled rational synthetic finite-frame test of monotonicity and atom isolation. The synthetic example is not a BFSS spectral calculation.

The present script does not assemble the enormous complete physical frames from the visibility theorem or solve their resolvent systems. The uniform moment constant \(C_M\), actual full-matrix enclosures, and any original-model spectral conclusion remain unevaluated. The progress is an exact residual representation and a checked original-model starting column, not a completed eigenvalue certificate.
