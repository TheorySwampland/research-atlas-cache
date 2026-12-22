# Zero-average admission and suppression near the curved energy shell

Date: 2026-10-28. Cache batch: 004. Status: a new analytic coefficient-space bound, transferred to the Cartan radiation component under the explicitly inherited physical admission and isometric-intertwining hypotheses. No physical comparison estimate or higher-rank positive eigenvalue is established.

## Result and scope

Return to the original cube of side \(b=L/64\), rather than shortening it as in batches 002–003. In the direction parallel to its carrier, retain only the even-indexed Dirichlet sine functions. Their envelopes have zero longitudinal integral. Keep all original transverse modes, the complete positive free-charge fiber, and all six actual Weyl copies. Let \(T_0\) be the resulting coefficient isometry. At the unchanged parameters below,

\[
\boxed{\dim\mathscr K_0=2^{15}\lfloor N/2\rfloor N^{17}\ge2^{50},\qquad
\|B_zW_{\rm C}T_0\|^2<2^{-3200}\kappa_*p^{-1/2}.}
\tag{1}
\]

The first sine packet used for the batch-001 lower bound is excluded. Thus that lower bound on the old full space is not contradicted. This construction changes the longitudinal subspace, not the physical Hamiltonian or source. It is not a reducing subspace of the BFSS Hamiltonian.

The improvement is due to a Fourier zero at the carrier's longitudinal momentum, not another numerical optimization of the aspect ratio. The free energy sphere is curved, so this zero alone does not kill the radiation exactly. The proof pays the curvature, the transverse high-frequency mass, the negative longitudinal branch, and all Weyl interference.

## Fixed input

Keep the source snapshot [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states). The required physical inputs are [central weak admission](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-central-weak-admission.md), equations (4)–(15), [admitted radiation response](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-admitted-radiation-response.md), equations (1)–(5), and the exact complete Cartan wave operator in [complete singleton radiation](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-complete-singleton-radiation.md), equations (16)–(17). These physical results are inherited, not independently re-proved here.

Set

\[
\begin{gathered}
M\ge1,\quad p=1+M,\quad E\in[M/2,M],\quad v=\sqrt{2E},\\
L=2^{4835}p,\quad b=L/64=2^{4829}p,\\
\zeta=2^{-19500}\sqrt M\,p^{-5},\quad
\kappa_*=2^{-14672}p^{-4},\quad z=E+i\zeta,\\
s=2^{40}+8\log(2p),\quad N=\lfloor\sqrt s/2^{18}\rfloor\ge4,\\
H=H_3^{\rm phys},\quad K=-\Delta_{\mathbb R^{18}}/2,\quad
B_z=\zeta(H-z)^{-1},\quad G_z=\zeta(K-z)^{-1}.
\end{gathered}
\tag{2}
\]

Use the original isotropic regular cube center, at radius \(3L/8\), and a carrier of length \(v\) parallel to that center. Its first coordinate is the carrier direction. Positions \(x\) below are measured relative to the cube center. Translations only add Fourier phases.

On \((-b/2,b/2)\) the normalized Dirichlet sine function is

\[
\phi_j(x)=\sqrt{2/b}\sin\bigl(j\pi(x/b+1/2)\bigr).
\tag{3}
\]

Choose \(j_1\in\{2,4,\ldots,2\lfloor N/2\rfloor\}\), and \(1\le j_i\le N\) for the other seventeen indices. Every longitudinal envelope is odd about the cube center, and therefore has integral zero. Tensor with the full \(2^{15}\)-dimensional positive eigenspace of the free charge symbol at the carrier. Carrier multiplication and the normalized six-copy Weyl extension give \(T_0\). The original six position supports remain disjoint, proving its isometry and the dimension in (1).

The scalar envelope's parity is not a restriction of physical fermion parity or a claim of supersymmetry closure.

## Actual source admission is retained

This coefficient space is a subspace of the original cube space before physical lifting. In particular, for arbitrary mixtures,

\[
\|(S-\sqrt E)T_0\|\le 3\pi N/b
=192\pi N/L<2^{10}N/L,
\qquad \|T_0\|_{L^2\to\mathcal V_S}\le2\sqrt p.
\tag{4}
\]

The envelopes are in the first-order charge domain after zero extension. No second Sobolev derivative is asserted at the cube faces.

Use the original energy-shifted compact correction \(Z_E\) and define the normalization on this new coefficient space itself:

\[
U_{0,\rm pre}=(J_{\rm reg}+Z_E)T_0,\qquad
U_0=U_{0,\rm pre}(U_{0,\rm pre}^*U_{0,\rm pre})^{-1/2}.
\tag{5}
\]

The Gram is at least the identity because \(J_{\rm reg}^*Z_E=0\). This definition does not commute a full-space Gram through a coefficient restriction. The entire restricted Gram and its inverse square root remain.

The inherited correction error is less than \(2^{-100}/L\), so (4) fits inside the same original \(2^{11}N/L\) charge budget. All supports, root ratios and Gaussian estimates are unchanged. The original physical admission and coercive source-response arguments consequently give

\[
\boxed{U_0^*U_0=1,\quad
\|\mathcal C_{\rm weak}U_0-U_0\|<1/8,\quad
B_z\mathcal C_{\rm weak}U_0=B_zU_0+\mathcal E_0,
\quad\|\mathcal E_0\|<\kappa_*/256.}
\tag{6}
\]

The last estimate is a full physical source-response statement inherited at its stated scope; it is not obtained by multiplying the source-norm error \(1/8\) by the resolvent contraction.

## General free-space estimate

Write

\[
\delta=\zeta b/v,\qquad w=bv,
\qquad \Lambda_\perp=w^{1/3}/b.
\tag{7}
\]

For any cube space with this zero-average condition, with indices at most \(N\), and \(w\ge4\pi N\), the direct estimate proved below is

\[
\boxed{\|G_zT_0\|^2\le
6\zeta^2b^3/v
+6\delta(1+17\pi^2N^2)w^{-2/3}
+\frac{2^{15}N^3\sqrt\zeta}{b^3v^4}.}
\tag{8}
\]

Unlike a formal restriction to a flat tangent plane, (8) uses the exact kinetic energy \((\xi_1^2+|\xi'|^2)/2\).

### Partial transform and its zero

First take one labeled cube, a unit coefficient, and its vector-valued envelope \(f\). Fourier transform only the transverse variables, obtaining \(h(x_1,\xi')\). Put

\[
F(\xi')=\int_{-b/2}^{b/2}|h(x_1,\xi')|^2dx_1.
\]

Plancherel and the Dirichlet gradient bound give

\[
\int F=1,\qquad
\int|\xi'|^2F(\xi')d\xi'
\le17\pi^2N^2/b^2.
\tag{9}
\]

The zero integral holds for each transverse Fourier coordinate: \(\int h(x_1,\xi')dx_1=0\). With the unitary Fourier convention, subtract one from the longitudinal exponential and use \(|e^{-i\eta x}-1|\le|\eta x|\). Since \(\int_{-b/2}^{b/2}x^2dx=b^3/12\),

\[
|\widehat f(\eta,\xi')|^2
\le\frac{b^3\eta^2}{24\pi}F(\xi'),
\qquad
|\widehat f(\eta,\xi')|^2
\le\frac b{2\pi}F(\xi').
\tag{10}
\]

These are operator bounds on all mixtures, including their Clifford values, not a sum over a chosen envelope basis.

### Positive carrier branch, including curvature

Let \(q=\xi_1\in[v/2,3v/2]\), \(t_\perp=|\xi'|^2\), and

\[
u=(q^2+t_\perp-v^2)/2,
\qquad \eta=q-v=\frac{2u-t_\perp}{q+v}.
\tag{11}
\]

Because \(q+v\ge3v/2\),

\[
\eta^2\le(4u^2+t_\perp^2)/v^2,\qquad dq\le2du/v.
\tag{12}
\]

The \(u\)-interval has length exactly \(v^2\), regardless of \(\xi'\). On \(|\xi'|\le\Lambda_\perp\), apply the first inequality in (10) and

\[
\int_{u\text{ interval}}\frac{\zeta^2u^2}{u^2+\zeta^2}du\le\zeta^2v^2,
\qquad
\int_{\mathbb R}\frac{\zeta^2}{u^2+\zeta^2}du=\pi\zeta.
\]

The contribution is at most

\[
\frac{b^3\zeta^2}{3\pi v}
+\frac{b^3\zeta\Lambda_\perp^4}{12v^3}
\le\zeta^2b^3/v+\delta w^{-2/3}.
\tag{13}
\]

On the complementary transverse region, use the second inequality in (10), the same Jacobian, and (9). The contribution is at most

\[
\delta\int_{|\xi'|>\Lambda_\perp}F(\xi')d\xi'
\le17\pi^2N^2\delta w^{-2/3}.
\tag{14}
\]

Only the actual first transverse derivative was used. In particular no fourth Fourier moment, which would be unjustified for zero-extended sine functions, enters the curvature estimate.

### Outside the positive carrier interval

Here \(|\eta|=|\xi_1-v|\ge v/2\). The exact one-dimensional sine transform, including its removable singularities, has squared modulus

\[
|\widehat\phi_j(\eta)|^2
=\frac1{\pi b}\frac{(j\pi/b)^2|1-(-1)^je^{-ib\eta}|^2}
{((j\pi/b)^2-\eta^2)^2}.
\tag{15}
\]

Since \(w\ge4\pi N\), every \(j\le N\) has \(j\pi/b\le|\eta|/2\). The sum over the retained even indices is bounded by the larger sum over all indices, so

\[
\sum_{j\le N}|\widehat\phi_j(\eta)|^2
\le\frac{64\pi N^3}{9b^3\eta^4}
\le\frac{2^9N^3}{b^3v^4}.
\tag{16}
\]

For fixed \(\xi'\), Cauchy–Schwarz over the longitudinal index multiplies (16) by \(F(\xi')\), not by the transverse dimension.

The turning-point-safe integral from [the previous repair](longitudinal-radiation-repair.md), equations (11)–(12), is

\[
\int_{\mathbb R}\frac{\zeta^2}{(q^2/2-e')^2+\zeta^2}dq
\le\sqrt2\pi\sqrt\zeta<5\sqrt\zeta,
\quad e'\in\mathbb R.
\tag{17}
\]

For completeness, after \(q=\sqrt{2\zeta}\,y\), its dimensionless integral is
\(\pi\sqrt{r+A}/(\sqrt2r)\le\pi\), where \(A=e'/\zeta\) and \(r=\sqrt{1+A^2}\). This keeps both branches and is uniform when \(e'=0\).

Apply (17) with \(e'=E-|\xi'|^2/2\), then integrate (9). The outer longitudinal contribution for one cube is at most \(2^{12}N^3\sqrt\zeta/(b^3v^4)\).

Finally the resolvent commutes with the actual Weyl action. Cauchy–Schwarz on the normalized six-copy sum costs a factor six in the squared norm. It does not assume the six responses are orthogonal. Combining (13), (14), and (17), and using \(6\cdot2^{12}<2^{15}\), proves (8).

## Uniform budget at the original parameters

The following estimates hold for all \(p\ge2\):

\[
\delta\le2\kappa_*,\qquad
w\ge2^{4828}p^{3/2},\qquad
N^2\le16\sqrt p,\quad N^3\le64p^{3/4}.
\tag{18}
\]

To check the mode bounds without hiding logarithmic growth, \(\log(2p)\le2\sqrt p\) for \(p\ge2\), by differentiating their difference and checking \(p=2\). Also \(\sqrt p\ge4/3\). Thus
\(s\le2^{40}+16\sqrt p\le(3\cdot2^{38}+16)\sqrt p<2^{40}\sqrt p\), and \(N^2\le s/2^{36}\). The bound on \(w\) uses \(M\ge p/2\). These estimates also imply \(w\ge4\pi N\), as required above.

Using \(\pi^2<10\), divide each of the three terms in (8) by \(\kappa_*\):

\[
\begin{aligned}
6\zeta^2b^3/(v\kappa_*)&\le2^{-9838}p^{-5/2},\\
6\delta(1+17\pi^2N^2)w^{-2/3}/\kappa_*
&\le2^{-3202}p^{-1/2},\\
2^{15}N^3\sqrt\zeta/(b^3v^4\kappa_*)
&\le2^{-9542}p^{-5/2}.
\end{aligned}
\tag{19}
\]

For the middle line, \(1+17\pi^2N^2<2^{12}\sqrt p\), \(12<2^4\), and \(w^{-2/3}\le2^{-3218}p^{-1}\). The sum is strictly smaller than \(2^{-3200}p^{-1/2}\). This proves the free estimate in (1); exact isometric intertwining \(B_zW_{\rm C}=W_{\rm C}G_z\) proves its physical radiation version.

The extraordinarily small coefficient reflects the original enormous radius and narrow height in (2). It is not a new numerical observation about BFSS eigenstates.

## What remains in the physical response

Define \(D_0=U_0-W_{\rm C}T_0\). The full admitted response still has the exact identity

\[
B_z\mathcal C_{\rm weak}U_0
=B_zW_{\rm C}T_0+B_zD_0+\mathcal E_0.
\tag{20}
\]

A sufficient, presently unproved, comparison bound is now

\[
\boxed{\|B_zD_0\|\le\tfrac7{10}\sqrt{\kappa_*}.}
\tag{21}
\]

Indeed (1) bounds the radiation norm by \(2^{-1600}\sqrt{\kappa_*}\le\sqrt{\kappa_*}/1024\), while (6) and \(\kappa_*<1\) pay the source correction by \(\sqrt{\kappa_*}/256\). Hence (21) would imply

\[
\|B_z\mathcal C_{\rm weak}U_0\|
<\frac{3609}{5120}\sqrt{\kappa_*}<\sqrt{\kappa_*/2},
\quad
\frac12-\left(\frac{3609}{5120}\right)^2
=\frac{82319}{26214400}>0.
\tag{22}
\]

The companion [physical comparison decomposition](physical-comparison-leakage.md) identifies exactly what (21) still requires. The input complement \(B_z\mathcal C_{\rm weak}(1-U_0U_0^*)\) is also untouched.

## Verification and external lead

The arithmetic in (12), (16)–(19), and (22) is checked by [check-zero-average.py](../script/check-zero-average.py); its executed result is [zero-average-certificate.json](../output/zero-average-certificate.json). The script checks finite constants and algebra, not the inherited physical estimates or the full analytic proof.

A contemporaneous primary-source abstract, Li–Song–Wang–Wang, [arXiv:2610.31353v1](https://arxiv.org/abs/2610.31353v1), states a weighted Fourier estimate under exact vanishing restriction on a sphere. That result is not used here: (10) gives a zero on a longitudinal hyperplane, not on the curved energy sphere. Equations (13)–(14) are necessary precisely because that stronger hypothesis has not been established. Only the abstract was checked, not the paper's proof.

No higher-rank positive eigenvalue, absence theorem, scattering completeness statement, or nonzero core-tail certificate follows from this batch.