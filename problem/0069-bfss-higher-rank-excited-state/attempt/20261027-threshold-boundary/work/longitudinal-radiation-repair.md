# Longitudinal repair of the admitted radiation bound

Date: 2026-10-28. Batch: 002. This note replaces the packet geometry in the admitted subspace, while keeping the original physical source, energy range, observation radius, and resolvent height. A new uniform one-dimensional spectral integral pays the true Fourier tail of the zero-extended sine profiles. The resulting entire admitted coefficient space has squared radiation response below the required half-margin. The actual physical comparison and the complementary input space remain explicit.

The preceding [radiation floor](radiation-response-floor.md) proves that the old cube cannot meet that half-margin at the same parameters. The present construction changes the longitudinal side and its mode count; it does not retract that lower bound or claim a better estimate for the unchanged old space.

## Inherited physical input

The physical source and compact lift are those of [central weak admission](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-central-weak-admission.md), especially (7)–(20). The source-response comparison and the exact Cartan intertwiner are those of [admitted radiation response](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-admitted-radiation-response.md), (1)–(5) and (10)–(13). Those inherited physical statements are retained as hypotheses; the new coefficient-space estimates below are proved directly.

Keep

\[
\begin{gathered}
p=1+M,\quad M\ge1,\quad E\in[M/2,M],\quad v=\sqrt{2E},\\
z=E+i\zeta,\qquad \zeta=2^{-19500}\sqrt M\,p^{-5},\\
L=2^{4835}p,\quad b=L/64,\quad \ell=L/8,\qquad
\kappa_*=2^{-14672}p^{-4},\\
s=2^{40}+8\log(2p),\qquad
N=\lfloor\sqrt s/2^{18}\rfloor\ge4,\qquad
B_z=\zeta(H_3-z)^{-1}.
\end{gathered}
\tag{1}
\]

In particular the active height is unchanged. Write \(K=-\Delta_{\mathbb R^{18}}/2\) for the free Cartan Hamiltonian.

## New coefficient space and statement

Retain the same isotropic regular center at radius \(3L/8\), and the same carrier parallel to that center. In the orthonormal coordinate frame whose first direction is the carrier, replace the cube by a rectangular box with sides

\[
a=b/32=2^{4824}p\quad\text{in direction one},\qquad
b\quad\text{in the other seventeen directions}.
\tag{2}
\]

Use zero-extended Dirichlet sine modes with

\[
1\le n_1\le n:=\lfloor N/4\rfloor,
\qquad 1\le n_j\le N\quad(2\le j\le18).
\tag{3}
\]

Tensor with the whole positive free-charge eigenspace at the carrier, of dimension \(2^{15}\), and apply the complete normalized six-copy Weyl extension. This defines an isometry \(T_\parallel\) on a coefficient space \(\mathscr K_\parallel\) of dimension

\[
\boxed{\dim\mathscr K_\parallel=2^{15}nN^{17}\ge2^{49}.}
\tag{4}
\]

All mixtures in this space are allowed. It is a new space, not a subspace assertion about the original sine basis on the longer interval.

Let \(U_\parallel\) be the exact compact physical lift and Gram normalization described below. Then

\[
\boxed{
\begin{aligned}
U_\parallel^*U_\parallel&=1,\\
\|\mathcal C_{\rm weak}U_\parallel-U_\parallel\|&<1/8,\\
\|B_z\mathcal C_{\rm weak}U_\parallel-B_zU_\parallel\|&<\kappa_*/256,\\
\|B_zW_{\rm C}T_\parallel\|^2
&\le(3/8+2^{-9500})\kappa_*<25\kappa_*/64<\kappa_*/2.
\end{aligned}}
\tag{5}
\]

The first two physical estimates and the response comparison are transferred from the inherited construction after checking its quantitative hypotheses. The last line is the new complete-space radiation bound, not a single-packet estimate.

## The original admission survives

The smaller rectangular box lies in the old cube, so all root-separation, radial-support, fast-Gaussian, and disjoint-Weyl-copy estimates remain valid with their original constants. The only changed quantitative input is the free charge width.

Let \(S\) be the free self-adjoint Cartan charge, \(S^2=K\), and \(a_E=\sqrt E\). On every envelope mixture, the exact Dirichlet gradient bound gives

\[
\begin{aligned}
\|(S-a_E)T_\parallel\|
&\le\frac{\pi}{\sqrt2}
\left(\frac{n^2}{a^2}+\frac{17N^2}{b^2}\right)^{1/2}\\
&\le\frac{9\pi N}{\sqrt2 b}
=\frac{576\pi}{\sqrt2}\frac NL
<\frac{2^{11}N}{L}.
\end{aligned}
\tag{6}
\]

Here \(32n\le8N\), and \(8^2+17=81\). The zero extension is in the first-order charge domain. No squared charge residual or second derivative at a box face is used. The full free graph still satisfies \(\|T_\parallel\|_{\mathcal V_S}\le2\sqrt p\).

Use the same energy-shifted compact correction \(Z_E\) defined on the full regular annulus, and set

\[
U_{\parallel,0}=(J_{\rm reg}+Z_E)T_\parallel,
\qquad
U_\parallel=U_{\parallel,0}
(U_{\parallel,0}^*U_{\parallel,0})^{-1/2}.
\tag{7}
\]

The inherited identity \(J_{\rm reg}^*Z_E=0\) makes the Gram at least the identity. The correction's full charge error is less than \(2^{-100}/L\). The strict numerical margin between \(576\pi/\sqrt2\) and \(2^{11}\) in (6) pays that error, so the exact normalized column obeys the same original estimate

\[
\|(Q-a_E)U_\parallel\|
\le\varepsilon,\qquad
\varepsilon=2^{11}N/L\le2^{-7}\sqrt s/L.
\tag{8}
\]

Its support remains strictly in \(B_L\). The same Gaussian and full-correction estimates give \(\|(1-A)U_\parallel\|\le2^{-200}\). Therefore the original doubled-charge spectral argument, keeping the source Gram and weak projector in their literal order, gives

\[
\|\mathcal C_{\rm weak}U_\parallel-U_\parallel\|
\le\frac98\,2^{-200}+\frac{15L}{\sqrt s}\varepsilon
\le\frac98\,2^{-200}+\frac{15}{128}<\frac18.
\tag{9}
\]

No new commutation of spectral and spatial factors is involved. Since \((1-A)U_\parallel\) lies in the same paid coercive source region, the inherited full-response argument also gives

\[
B_z\mathcal C_{\rm weak}U_\parallel
=B_zU_\parallel+\mathcal E_\parallel,
\qquad\|\mathcal E_\parallel\|<\kappa_*/256.
\tag{10}
\]

The central source \(\mathcal C_0\) has the same estimate with its already paid extra error.

## A uniform spectral integral, including the turning point

For every real \(e'\) and every \(\zeta>0\),

\[
\boxed{
\int_{\mathbb R}
\frac{\zeta^2}{(q^2/2-e')^2+\zeta^2}\,dq
\le\sqrt2\pi\sqrt\zeta<5\sqrt\zeta.
}
\tag{11}
\]

To prove it, set \(q=\sqrt{2\zeta}\,t\), \(A=e'/\zeta\), and \(r=\sqrt{1+A^2}\). The elementary quartic integral is

\[
\int_{\mathbb R}\frac{dt}{(t^2-A)^2+1}
=\frac{\pi\sqrt{r+A}}{\sqrt2\,r}\le\pi.
\tag{12}
\]

For example, scale by \(\sqrt r\) and use
\(\int_{\mathbb R}(t^4+2ct^2+1)^{-1}dt
=\pi/\sqrt{2(1+c)}\) for \(c>-1\); the latter follows by pairing the positive-half-line integral with its substitution \(t\mapsto1/t\). The final inequality in (12) uses \(r+A\le2r\) and \(r\ge1\).

Uniformity at \(e'=0\) is important. A bound by \(\zeta/\sqrt{e'}\) would be unusable after integrating over transverse momenta near the turning surface. The square-root height in (11) suffices because the true longitudinal Fourier tail is already very small there.

## Complete-space free resolvent estimate

First work on one labeled rectangular box, before Weyl reconstruction. At each fixed transverse Fourier coordinate \(\xi'\), the partial transform of an arbitrary envelope mixture is a Clifford-valued vector in the first \(n\) longitudinal sine modes. Denote its longitudinal-position norm squared by \(F(\xi')\). Plancherel gives

\[
\int F(\xi')\,d\xi'=\|f\|^2.
\tag{13}
\]

On the longitudinal interval \(v/2\le\xi_1\le3v/2\), compact position support of length \(a\) gives

\[
|\widehat f(\xi_1,\xi')|^2
\le\frac a{2\pi}F(\xi').
\]

The energy coordinate \(u=(\xi_1^2+|\xi'|^2)/2-E\) has derivative at least \(v/2\). Its Lorentzian integral is \(\pi\zeta\). Consequently the whole near-carrier contribution is bounded by

\[
\frac{\zeta a}{v}\|f\|^2.
\tag{14}
\]

On the complementary longitudinal region, put \(\eta=\xi_1-v\), so \(|\eta|\ge v/2\). For the first \(n\) normalized sine functions on an interval of length \(a\), their exact transforms imply

\[
\sum_{j=1}^n|\widehat\phi_j(\eta)|^2
\le\frac{64\pi n^3}{9a^3\eta^4}
\le\frac{2^9n^3}{a^3v^4},
\qquad av\ge4\pi n.
\tag{15}
\]

The first inequality uses \(j\pi/a\le|\eta|/2\),
\(|(j\pi/a)^2-\eta^2|\ge3\eta^2/4\),
and \(\sum_{j\le n}j^2\le n^3\). Cauchy–Schwarz over the longitudinal sine index yields

\[
|\widehat f(\xi_1,\xi')|^2
\le\frac{2^9n^3}{a^3v^4}F(\xi').
\tag{16}
\]

Apply (11) with \(e'=E-|\xi'|^2/2\), before integrating in \(\xi'\). Equations (13)–(16) prove the operator bound

\[
\boxed{
\|\zeta(K-z)^{-1}T_{\parallel,\mathrm{lab}}\|^2
\le\frac{\zeta a}{v}
+\frac{2^{12}n^3\sqrt\zeta}{a^3v^4}.
}
\tag{17}
\]

This estimate is independent of transverse mode count and Clifford multiplicity. It retains arbitrary coefficient mixtures. It uses neither \(H^2\) regularity nor an artificial smoothing of the original box profiles.

The exact normalized Weyl sum has six terms. Its cross terms are paid by Cauchy–Schwarz, giving

\[
\boxed{
\|\zeta(K-z)^{-1}T_\parallel\|^2
\le\frac{6\zeta a}{v}
+\frac{2^{15}n^3\sqrt\zeta}{a^3v^4}.
}
\tag{18}
\]

The old height-independent discarded-tail error has been replaced by a uniform \(\sqrt\zeta\) factor. No orthogonality of different Weyl responses is presumed.

## Numerical exponent budget

The frequency condition in (15) is automatic: \(a=2^{4824}p\), \(v\ge\sqrt M\), and \(n\le\sqrt p\). The last bound follows from

\[
\log(2p)\le p\ (p\ge2),\qquad
s\le2^{40}p,\qquad n\le\sqrt s/2^{20}.
\tag{19}
\]

The leading term in (18) obeys

\[
\frac{6\zeta a}{v}
=\frac38\sqrt{\frac M{2E}}\,\kappa_*
\le\frac38\kappa_*.
\tag{20}
\]

For the tail, \(M\ge p/2\) gives

\[
\begin{aligned}
\frac{2^{15}n^3\sqrt\zeta}{a^3v^4}
&\le2^{-24207}n^3M^{-7/4}p^{-11/2}\\
&\le2^{-24205}n^3p^{-29/4}\\
&=2^{-9533}n^3p^{-13/4}\kappa_*\\
&\le2^{-9533}\kappa_*<2^{-9500}\kappa_*.
\end{aligned}
\tag{21}
\]

Thus (18) is less than \((3/8+2^{-9500})\kappa_*<25\kappa_*/64\). Exact isometric intertwining with \(W_{\rm C}\) proves the radiation line of (5).

## Literal remaining physical comparison

Define the actual new comparison column

\[
D_\parallel=U_\parallel-W_{\rm C}T_\parallel.
\tag{22}
\]

Equations (5) and (10) leave the exact identity

\[
B_z\mathcal C_{\rm weak}U_\parallel
=W_{\rm C}\zeta(K-z)^{-1}T_\parallel
+B_zD_\parallel+\mathcal E_\parallel.
\tag{23}
\]

For example, a sufficient remaining bound on this admitted space is

\[
\|B_zD_\parallel\|\le\frac1{16}\sqrt{\kappa_*}.
\tag{24}
\]

Indeed \(\kappa_*<1\), so (5), (10), and (24) imply

\[
\|B_z\mathcal C_{\rm weak}U_\parallel\|
\le\left(\frac58+\frac1{16}+\frac1{256}\right)\sqrt{\kappa_*}
=\frac{177}{256}\sqrt{\kappa_*}
<\sqrt{\kappa_*/2}.
\tag{25}
\]

Equation (24) has not been proved. Strong existence of the wave operator supplies no such estimate at the fixed physical radius. The full input also retains the independent column
\(B_z\mathcal C_{\rm weak}(1-U_\parallel U_\parallel^*)\).

The result repairs the attainable free-radiation and admission part of the strategy, at a still large admitted dimension and without changing the physical source. It does not close the complete response, construct a higher-rank eigenvector, or resolve Atlas #69.

The finite constant and exponent accounting is reproduced by [check-radiation-repair.py](../script/check-radiation-repair.py), with output [radiation-repair-certificate.json](../output/radiation-repair-certificate.json). The proof of the spectral integral and the full-mixture estimate is analytic; the script is an arithmetic certificate, not a numerical BFSS computation.
