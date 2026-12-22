# Actual threshold monopole and critical flux

Date: 2026-10-27. Status: new analytic deduction, conditional on the explicitly listed inherited physical-column estimates; not independently reviewed. The original all-rank positive-point-spectrum assertion remains unresolved.

## Result and difference from the inherited statement

For one fixed actual positive binary column, the retained exact-threshold coefficient has a canonical monopole at the inverse-radius scale. Its coefficient is the total of the complete projected physical source, the complete finite-window force, and the actual inner current. A derivative-free shell flux recovers that coefficient with an explicit error. The critical weighted norm has an exact logarithmic divergence coefficient.

This improves the local harmonic replacement in [binary threshold momentum extraction, equations (18)–(19)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-threshold-momentum-extraction.md): fixing one global column and using its entire exterior equation selects the leading decaying monopole, rather than an arbitrary harmonic function with two independently retained annular traces. The proof needs only the global column and its full weak defect estimate. It assumes no high-superspin sector, finite angular decomposition, parent moment bootstrap, or reconstruction of the complete parent eigenvector.

The older [threshold multipole filtration](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/threshold-multipole-filtration.md) already gives a stronger full-eigenvector multipole classification in its different scope: exact superspin with \(\kappa_3>6\), and the older extraction/reconstruction hypotheses. This note does not claim that classification as new. Its new content is the endpoint profile, quantitative flux, and critical logarithmic coefficient for the later actual normalized finite column, without those superspin or reconstruction assumptions.

## Inherited hypothesis

Fix a finite sum \(P\) of complete positive physical SU(2) eigenspaces, including all center Clifford multiplicities. Fix the onset \(R_*\) and the global isometry \(I=I_{R_*}\) of [binary positive exterior column](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-positive-exterior-column.md). It has coefficient Hamiltonian

\[
h=T_C+E_P+a(C)M_P,\qquad
T_C=-\tfrac12\Delta_C,\qquad
E_P=H_2|_P,\qquad M_P=P\mathcal MP,
\tag{1}
\]

where \(C\in\mathbb R^9\), \(r=|C|\), and \(a(C)=m(C)^{-5}\) for \(r>R_*\), with \(m(C)=\sqrt{3/2}\,r\). All inner modifications are fixed once.

For compact smooth coefficients supported in \(r>R_*\), the complete physical defect

\[
D=H_{\mathrm{phys}}I-Ih
\]

obeys

\[
\|Dg\|\le C\sum_{|\mu|\le J}
\|r^{-\gamma}p_C^\mu g\|,\qquad \gamma>5,
\tag{2}
\]

with a fixed finite \(J\). The source has the entire physical output; in particular no complementary child or fast part is removed.

Let \(H_{\mathrm{phys}}\Psi=e\Psi\), with \(e\) one of the retained child energies. Put

\[
f=I^*\Psi,\qquad f_e=P_ef,\qquad \|f\|\le\|\Psi\|,
\tag{3}
\]

where \(P_e\) is the complete energy-\(e\) block. The accepted weak extraction equation, from [binary stationary channel extraction, equation (6)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-stationary-channel-extraction.md), is

\[
T_C f_e=\sigma_e-aP_eM_Pf,\qquad
\sigma=-D^*\Psi.
\tag{4}
\]

The force on the right contains the complete retained vector \(f\), including the off-diagonal threshold-to-other-energy entries. The complete physical complement remains inside \(D^*\Psi\). The validity of (1)–(4) is inherited, not reproved here.

Take a smooth radial \(\zeta\), zero for \(r<2R_*\) and one for \(r>3R_*\), and a scalar \(\theta\in C_c^\infty(\mathbb R^9)\) equal to one on a neighborhood of zero. Define the fixed-map bounded-momentum coefficient

\[
v=\theta(p_C)\zeta f_e.
\tag{5}
\]

Only after \(\zeta\) is applied is the exterior coefficient extended by zero. No comparison between columns with different onsets occurs.

## Complete source at the fifth weight

The exact global distributional equation is

\[
T_Cv=F,\qquad
F=\theta(p_C)\left(
\zeta\sigma_e-\zeta aP_eM_Pf+[T_C,\zeta]f_e
\right).
\tag{6}
\]

It satisfies

\[
\boxed{\|\langle C\rangle^5F\|\le C\|\Psi\|.}
\tag{7}
\]

Here and below constants can depend on the fixed column, finite window, cap, collar, and energy.

To prove (7), first apply the Riesz extension theorem to the functional \(g\mapsto-\langle\Psi,Dg\rangle\) and the finite graph in (2). On the exterior, it has a distributional representation

\[
\sigma=\sum_{|\mu|\le J}p_C^\mu(r^{-\gamma}b_\mu),
\qquad
\sum_\mu\|b_\mu\|^2\le C\|\Psi\|^2.
\tag{8}
\]

This is a representation of the complete functional, not of separately projected pieces of \(D\). Multiplication by \(\zeta\) and the product rule write \(\zeta\sigma_e\) as a finite sum of derivatives of functions with \(L^2_\gamma\) norm bounded by \(C\|\Psi\|\). The compact momentum multipliers \(p^\nu\theta(p)\) have Schwartz kernels; convolution with each kernel is bounded on every fixed polynomially weighted \(L^2\) space. Thus

\[
\|\langle C\rangle^\gamma\theta(p_C)\zeta\sigma_e\|
\le C\|\Psi\|.
\tag{9}
\]

Second, \(a=O(r^{-5})\), so

\[
\|\langle C\rangle^5\zeta aP_eM_Pf\|
\le C\|\Psi\|.
\tag{10}
\]

The same weighted convolution bound applies after \(\theta(p_C)\).

Third, the exact current can be written without derivatives of \(f_e\):

\[
[T_C,\zeta]f_e
=-\sum_j\partial_j((\partial_j\zeta)f_e)
+\tfrac12(\Delta\zeta)f_e.
\tag{11}
\]

Its coefficients have compact support and are in \(L^2\). After \(\theta(p_C)\), this source has every fixed polynomial weight. This proves (7). The argument needs neither ordinary derivatives of the extracted coefficient nor the parent's derivative ladder.

## Canonical source integral

Since \(5>9/2\), (7) implies \(F\in L^1\). Define the vector

\[
Q=\int_{\mathbb R^9}F(C)\,dC\in\operatorname{Ran}P_e.
\tag{12}
\]

It is linear in \(\Psi\) and satisfies \(\|Q\|\le C\|\Psi\|\). In terms of the unsmoothed full source,

\[
\boxed{
Q=
\langle\sigma_e,\zeta\rangle_{\mathrm{dist}}
-\int\zeta aP_eM_Pf\,dC
+\tfrac12\int(\Delta\zeta)f_e\,dC.
}
\tag{13}
\]

The distributional pairing in (13) is defined by smooth compact exhaustion of \(\zeta\) in the weighted graph of (2). This is legitimate because \(r^{-\gamma}\zeta\in L^2\), as \(\gamma>9/2\), and the differentiated exhaustion tails tend to zero in every term of that finite graph. Thus the first term in (13) can equivalently be computed by applying the full defect \(D\) to the extended weighted test \(\zeta u\), for each constant vector \(u\in\operatorname{Ran}P_e\).

The identity \(\theta(0)=1\) implies that smoothing does not change the source integral. This can be seen from (8): derivatives of positive order have zero integral after smoothing, while the zeroth-order term has its unchanged integral.

The vector \(Q\) is independent of the collar \(\zeta\) and of the cap \(\theta\), provided both caps equal one near zero. For two collars, the difference of their unsmoothed sources is \(T_C[(\zeta_1-\zeta_2)f_e]\), the Laplacian of a compactly supported \(L^2\) function, whose distributional total integral is zero. For two caps the multiplier difference vanishes near zero and consequently has zero effect on the total integral. The column \(I\) remains fixed: no independence under changing \(I\) is asserted.

## Weighted Newtonian lemma

Write \(\omega_8=|S^8|=32\pi^4/105\), and let

\[
G_9(C)=c_9r^{-7},\qquad
c_9=\frac{2}{7\omega_8}=\frac{15}{16\pi^4}.
\tag{14}
\]

The normalization gives \(T_CG_9=\delta_0\). Let \(\kappa\) be a smooth cutoff, zero near zero and one at large radius.

**Lemma.** If \(v\in L^2(\mathbb R^9;\mathfrak h)\), \(\mathfrak h\) is finite dimensional, and \(T_Cv=F\) with \(F\in L^2_5\), then

\[
\boxed{
v=c_9\kappa(r)r^{-7}Q+\mathcal R,
\qquad
\|\langle C\rangle^3\mathcal R\|
\le C\|\langle C\rangle^5F\|,
\qquad Q=\int F.
}
\tag{15}
\]

The proof is elementary and includes the borderline responsible for the new conclusion. Consider

\[
K(C,Y)=
\langle C\rangle^3
\left(G_9(C-Y)-\kappa(|C|)G_9(C)\right)
\langle Y\rangle^{-5}.
\tag{16}
\]

The integral operator with this kernel is bounded on \(L^2\). Use the Schur weight \(h(C)=\langle C\rangle^{-9/2}\). For radii larger than the fixed cutoff scale, split into three regions.

* If \(|Y|<|C|/2\), the mean-value estimate gives a kernel bounded by \(C|C|^{-5}\langle Y\rangle^{-4}\). The first Schur integral gains \(|C|^{1/2}\) before its \(|C|^{-5}\) factor; the second gains \(\langle Y\rangle^{-1/2}\) before its \(\langle Y\rangle^{-4}\) factor. Both are bounded by a constant times \(h\).
* If \(|Y|>2|C|\), the subtracted term bounds the kernel by \(C\langle C\rangle^{-4}|Y|^{-5}\), with a smaller direct Newtonian term. The two Schur integrals again have the required half-power margin.
* If the two radii are comparable, the weight ratio is bounded and the direct singular part is \(O(R^{-2}|C-Y|^{-7})\). Its integral over \(|C-Y|\lesssim R\) is \(O(1)\), since the dimension is nine. The subtracted part has the same bound.

The bounded-radius regions are controlled by the local integrability of \(|C-Y|^{-7}\) and the same far-radius estimates. Consequently

\[
\left\|\langle C\rangle^3
\int\bigl(G_9(C-Y)-\kappa(|C|)G_9(C)\bigr)F(Y)\,dY
\right\|
\le C\|\langle C\rangle^5F\|.
\tag{17}
\]

This constructs \(w=G_9*F\) as an \(L^2\) function with expansion (15). Distributionally \(T_Cw=F\). The difference \(v-w\) is an entire harmonic \(L^2\) function and hence zero: its \(L^2\) Fourier transform is supported at the single point zero. This proves the lemma without a radiation assumption.

The same argument works for source weight \(s\in(9/2,11/2)\) and remainder weight \(s-2\). The present application uses exactly \(s=5\); no extra source weight is inferred.

## Actual endpoint profile

Applying (15) to (6) yields

\[
\boxed{
v=c_9\kappa(r)r^{-7}Q+\mathcal R,\qquad
\|\langle C\rangle^3\mathcal R\|\le C\|\Psi\|.
}
\tag{18}
\]

Let \(\mathcal A\Subset\mathcal A_+\) be two fixed annuli separated from the origin. For sufficiently large \(R\), the rescaled field obeys

\[
\boxed{
\|R^7v(R\,\cdot)-c_9|\cdot|^{-7}Q\|_{H^2(\mathcal A)}
\le C_{\mathcal A,\mathcal A_+}R^{-1/2}\|\Psi\|.
}
\tag{19}
\]

Indeed the \(L^2(\mathcal A_+)\) difference is bounded by \(R^{7-9/2}R^{-3}\|\mathcal R\|_{L^2_3}=O(R^{-1/2})\). Its scaled Laplacian is \(R^9F(R\,\cdot)\), with \(L^2(\mathcal A_+)\) norm at most \(R^{9-9/2}R^{-5}\|F\|_{L^2_5}=O(R^{-1/2})\). The interior elliptic estimate gives (19).

Thus a nonzero \(Q\) supplies the actual profile at the inverse-radius scale. Equation (19) also identifies the decaying branch; it makes no choice of an arbitrary annular harmonic replacement. If \(Q=0\), it gives a definite extra half-power in this rescaling.

For example, the physical shell mass of the coefficient has the quantitative limit

\[
R^5\int_{R<|C|<2R}|v(C)|^2\,dC
=
\frac{4(1-2^{-5})}{245\omega_8}\|Q\|^2
+O(R^{-1/2})\|\Psi\|^2.
\tag{20}
\]

This is a statement about the fixed bounded-momentum coefficient, not the full parent shell mass.

## Critical logarithmic norm

The critical center weight is \(5/2\). Formula (18) gives the sharper identity

\[
\boxed{
\int_{r_0<|C|<L}|C|^5|v(C)|^2\,dC
=
\frac{4}{49\omega_8}\|Q\|^2\log L+O(1)\|\Psi\|^2,
\qquad L\longrightarrow\infty.
}
\tag{21}
\]

Here \(r_0\) is any fixed positive radius beyond the cutoff transition, and the constant term may depend on \(r_0\). In fact, after subtracting the displayed logarithm, a finite limit exists.

The pure monopole contributes \(c_9^2\omega_8\|Q\|^2\int r^{-1}dr\). The remainder square is integrable with weight five because it has weight six. The mixed term is absolutely integrable by

\[
\int r^5|\kappa r^{-7}\mathcal R|
\le
\|r^3\mathcal R\|_{r>r_0}
\|r^2\kappa r^{-7}\|_{r>r_0}.
\tag{22}
\]

The second norm is finite in dimension nine. Hence

\[
\boxed{
Q=0
\quad\Longleftrightarrow\quad
\langle C\rangle^{5/2}v\in L^2.
}
\tag{23}
\]

When it vanishes, the stronger weight \(\langle C\rangle^3v\in L^2\) is available immediately. For \(Q\ne0\), all weights strictly below \(5/2\) hold and the critical one fails. The coefficient \(4/(49\omega_8)=15/(56\pi^4)\) records the exact canonical kinetic normalization.

## Derivative-free finite-radius recovery

Choose \(\chi\in C_c^\infty(\mathbb R^9)\), equal to one on the unit ball, and put \(\chi_R(C)=\chi(C/R)\). Define

\[
Q_R=\int\chi_RF\,dC
=\int v\,T_C\chi_R\,dC.
\tag{24}
\]

The second equality follows directly from the distributional equation; no derivative of the unknown extraction is taken. It uses the coefficient only in the fixed-ratio shell supporting \(\Delta\chi_R\). Its error is

\[
\boxed{
\|Q_R-Q\|
\le C R^{-1/2}\|\langle C\rangle^5F\|
\le C R^{-1/2}\|\Psi\|.
}
\tag{25}
\]

This is Cauchy–Schwarz on the exterior:

\[
\int_{r>R}|F|
\le
\|\langle C\rangle^5F\|
\left(\int_{r>R}\langle C\rangle^{-10}\,dC\right)^{1/2}
\le C R^{-1/2}\|F\|_{L^2_5}.
\]

Thus \(Q\) has both a complete-source formula (13) and a convergent shell observation (24). The two descriptions retain the same inner current and complementary forcing; they are not separate closure hypotheses.

## Flux error budget

Suppose an approximation \(\widetilde v_R\) to this exact coefficient is available on the shell \(\mathcal K_R=\operatorname{supp}T_C\chi_R\), together with a certified bound

\[
\|\widetilde v_R-v\|_{L^2(\mathcal K_R)}\le\varepsilon_R,
\qquad
B\ge\|\langle C\rangle^5F\|.
\tag{26}
\]

Define \(\widetilde Q_R=\int\widetilde v_R T_C\chi_R\). The exact scaling
\(\|T_C\chi_R\|_2=R^{5/2}\|T_C\chi\|_2\), followed by Cauchy–Schwarz, gives

\[
\boxed{
\|\widetilde Q_R-Q\|
\le C_\chi R^{-1/2}B
+R^{5/2}\|T_C\chi\|_2\,\varepsilon_R.
}
\tag{27}
\]

Thus an observed flux larger than the entire right side certifies \(Q\ne0\) for the specified exact eigenvector. Accuracy \(\varepsilon_R=o(R^{-5/2})\) makes the approximation error vanish; accuracy \(O(R^{-3})\) preserves the analytic \(R^{-1/2}\) rate. A fixed absolute shell error does not give a convergent flux certificate.

This is an error specification, not an asserted numerical certificate. An application must supply the bound \(B\), the exact-eigenvector identification, and the shell error in (26); no approximate eigenvector is identified with an exact one here.

## Limitation and next use

The theorem is conditional on the stated physical column and weak extraction estimates inherited from the pinned source unit. The weighted Newtonian lemma and all deductions from those hypotheses are proved here.

No value, vanishing, injectivity, or nonzero rank of the map \(\Psi\mapsto Q\) has been established. In particular a nonzero monopole is fully compatible with square integrability in nine center dimensions. This theorem supplies no positive parent eigenvector, and it excludes no parent point spectrum.

No positive eigenvalue at any new rank has been established in this note.

The nonlocal high-frequency complement \((1-\theta(p_C))\zeta f_e\), the other retained child blocks, omitted child windows, and the whole physical complement remain. Although \(Q\) is independent of the cap, (18)–(23) are coefficient statements for the bounded-momentum extraction. Their conversion to full-parent weighted statements requires a separate reconstruction theorem.

The useful next step is to evaluate or constrain this canonical finite-fiber source/flux map using a genuine BFSS identity or a controlled matching calculation. A symmetry exclusion of the monopole would give weight three for this coefficient, but would not eliminate higher multipoles or the complementary parent vector. The older restricted high-superspin filtration remains the appropriate existing result when its stronger hypotheses apply.
