# Euclidean exclusion of a full nine-component polynomial family

## Result

This derivation extends the actual volume-to-gap method of source batch 100 to a substantially larger family. The new family contains the previous four-unitary family, but also contains uniformly irreducible tuples with nine nondegenerate spatial Gram directions. Its complete Euclidean \(10^{-3}\)-neighborhood has physical Dirichlet gap greater than \(500\) for every \(N\ge400\). The global physical spectral projection onto \([0,100]\) has norm at most

\[
e\exp\!\left[-\frac{d}{100e}\right],
\qquad d=N^2-1,
\]

on the inner \(5\cdot10^{-4}\)-neighborhood. This statement uses the actual canonical kinetic and fermion operators, every Spin(9) sector and both parities.

The new result does not assume a good Haar tuple, a particular fermion occupation, an inertia gap, a matrix cap, or source capture. Those properties enter only a separate demonstration that the family includes configurations not removed by the earlier spatial-Gram and thin-block exclusions.

The same argument gives an explicit exclusion theorem for bounded-coefficient polynomial images in \(k<9\) unitary generators. A growing-degree version allows all words of length \(c\log N\), for \(c<2/\log(2k)\), and Euclidean tube widths \(N^{-a}\), for \(0<a<18/k\), while preserving an actual \(o(d^{-1})\) form source.

The original exact finite-mass point-spectrum question remains unresolved.

## Source convention

Every source link below is pinned to commit 104716666422a5bb310d009b335baf713fea58a5 of TheorySwampland/bfss-matrix-model. All source work is read-only.

Use the native canonical form from [the actual heat/source bridge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-actual-heat-source-bridge.md):

\[
d=N^2-1,\qquad h=d^{-1},\qquad
L_N=-h^2\Delta+2U_N+2\Phi_N\ge0,\qquad
U_N\ge0,\quad \|\Phi_N(y)\|\le4\sqrt2\,|y|.
\tag{1}
\]

The accepted volume-to-gap estimate is: if an open domain \(\Omega\subset B_{9d}(R)\) has volume ratio at most \(e^{-\kappa d}\), then

\[
L_{N,\Omega}^{D}\ge
\left[\frac{81}{e^2R^2}e^{2\kappa/9}
-8\sqrt2R\right]I.
\tag{2}
\]

This follows componentwise from scalar Dirichlet heat domination, followed by the pointwise field bound in (1). It holds before gauge restriction; a physical or constant-color form restriction can only raise the gap.

The same source proves the following local observation lemma. If \(L_\Omega^D\ge g>E\) and \(\operatorname{dist}(K,\Omega^c)\ge\rho\), then

\[
\|\mathbf1_K\mathbf1_{[0,E]}(L_N)\|
\le\min\{1,e\exp[-\rho\sqrt{g-E}/(eh)]\}.
\tag{3}
\]

The result concerns the entire spectral subspace, including continuous spectrum. Its proof uses the maximal spectral vector of \(\Pi_E\chi^2\Pi_E\), then nested scalar IMS cutoffs; it does not commute the cutoff with the energy projection.

## A full nine-component family

For \(r\in[0,9/5]\), \(\theta\in[0,1]\), and \(U_1,\ldots,U_4\in U(N)\), set

\[
a(\theta)=(4+\theta^2/2)^{-1/2},\qquad c=r\,a(\theta),
\]

\[
X_{2j-1}=c\,\operatorname{Re}U_j,\qquad
X_{2j}=c\,\operatorname{Im}U_j\quad(1\le j\le4),
\qquad X_9=c\theta\,\operatorname{Re}(U_1U_2),
\]

\[
y_i=N^{-1/2}\left(X_i-\operatorname{tr}_N(X_i)I\right),
\qquad \operatorname{tr}_N=N^{-1}\operatorname{Tr}.
\tag{4}
\]

Let \(\mathcal F_N\) be the image of all these parameters, saturated under \(SO(9)\). This is a compact, gauge- and spatial-rotation-invariant family. At \(\theta=0\), (4) has \(c=r/2\) and is precisely the old four-unitary parametrization. Thus the entire good family of source batch 100, with all its rotations, lies in \(\mathcal F_N\).

The family also contains \(\theta=1\), whose ninth coordinate is a nonlinear word in the first two unitaries. In general no spatial rotation removes this coordinate.

For any matrix \(A\),

\[
\|\operatorname{Re}A\|_{\rm HS}^{2}
+\|\operatorname{Im}A\|_{\rm HS}^{2}=\|A\|_{\rm HS}^{2}.
\]

Trace removal is an orthogonal contraction in Hilbert--Schmidt norm. Since every \(U_j\) and \(U_1U_2\) is unitary,

\[
|y|^2\le c^2(4+\theta^2)
=r^2\frac{4+\theta^2}{4+\theta^2/2}
\le \frac{10}{9}r^2\le\frac{18}{5}.
\tag{5}
\]

Consequently \(|y|\le3\sqrt{10}/5<19/10\) throughout \(\mathcal F_N\). In particular its Euclidean \(10^{-3}\)-neighborhood is contained in the ordinary radius-two ball, without imposing a matrix cap.

### Parameter continuity

Fix \(r,\theta\). If \(\max_j\|U_j-V_j\|_{\rm op}\le\delta\), telescoping gives

\[
\|U_1U_2-V_1V_2\|_{\rm op}\le2\delta.
\]

Applying the real/imaginary Hilbert--Schmidt identity to the first eight coordinates and contraction to the ninth gives

\[
|y(r,\theta,U)-y(r,\theta,V)|^2
\le c^2(4+4\theta^2)\delta^2
\le\frac{16r^2}{9}\delta^2
\le\frac{144}{25}\delta^2.
\tag{6}
\]

Thus the uniform unitary parameter Lipschitz constant is \(12/5\).

The map is linear in \(r\), and (5) yields

\[
\operatorname{Lip}_r y\le\sqrt{10}/3<4/3.
\tag{7}
\]

For the \(\theta\) derivative, before trace removal write \(y=r a(\theta)(v,\theta w)\), where \(|v|^2\le4\), \(|w|^2\le1\), and these are disjoint spatial coordinates. Since

\[
a'=-\frac{\theta}{2(4+\theta^2/2)^{3/2}},
\qquad a+\theta a'=\frac4{(4+\theta^2/2)^{3/2}},
\]

\[
|\partial_\theta y|^2
\le r^2\frac{16+\theta^2}{(4+\theta^2/2)^3}
\le r^2/4,
\]

and hence

\[
\operatorname{Lip}_\theta y\le9/10<1.
\tag{8}
\]

All these bounds are uniform in \(N\).

## Complete covering cost

Fix \(\varepsilon=10^{-3}\). A unitary operator-norm \(\delta\)-net has at most \((1+2\pi/\delta)^{N^2}\) points: exponentiate a maximal separated set in the Hermitian operator-norm ball of radius \(\pi\), and use the Duhamel estimate for the exponential map. This is the same elementary packing argument used by the source fiber-volume theorem.

Use unitary mesh \(5\varepsilon/12\) in each of the four parameters. By (6) the output error is at most \(\varepsilon\), and the combined cardinal is

\[
A^{4N^2},\qquad A=1+\frac{24\pi}{5\varepsilon}=1+4800\pi.
\tag{9}
\]

Use mesh \(\varepsilon/(6N)\) in each of \(r\), \(\theta\), and in the Frobenius metric on \(SO(9)\). The two scalar interval nets have cardinal at most \(1+12(9/5)N/\varepsilon\) and \(1+12N/\varepsilon\), respectively. An ambient packing of \(SO(9)\subset B_{81}(3)\) gives cardinal at most \((1+36N/\varepsilon)^{81}\).

By (5), (7), and (8), the additional output error from these three approximations is at most

\[
\left(\frac43+1+2\right)\frac{\varepsilon}{6N}
<\frac{\varepsilon}{N}.
\tag{10}
\]

The two interval factors are bounded by the same base as the rotation factor. Therefore \(\mathcal F_N\) has a Euclidean \((1+1/N)\varepsilon\)-net with cardinal at most

\[
A^{4N^2}(1+36N/\varepsilon)^{83}.
\tag{11}
\]

Define its Euclidean distance and tube by

\[
\rho_N(y)=\operatorname{dist}_{\rm Eucl}(y,\mathcal F_N),
\qquad \mathcal O_N=\{\rho_N<\varepsilon\}.
\tag{12}
\]

The function \(\rho_N\) is invariant and \(1\)-Lipschitz. Combining (11) with radius-\(\varepsilon\) thickening gives

\[
\frac{|\mathcal O_N|}{|B_{9d}(2)|}
\le A^{4N^2}(1+36N/\varepsilon)^{83}
\left(\frac{(2+1/N)\varepsilon}{2}\right)^{9d}
=e^{-\kappa_Nd},
\tag{13}
\]

\[
\kappa_N=
-\frac{4N^2}{d}\log A
-\frac{83}{d}\log(1+36N/\varepsilon)
-9\log\left(\frac{(2+1/N)\varepsilon}{2}\right).
\tag{14}
\]

In particular

\[
\kappa_\infty=9\log1000-4\log(1+4800\pi)
=23.6851279304\ldots.
\tag{15}
\]

This is an ambient-volume bound with every unitary, scalar, gauge and rotation parameter paid. It does not require disjoint net balls or a quotient volume form.

## An explicit finite-rank gap

The following rationally certifiable elementary inequalities suffice:

\[
\log1000>\frac{6907}{1000},\qquad
\log(1+4800\pi)<\frac{4811}{500},\qquad
\log14400001<17,\qquad \sqrt2<\frac{99}{70}.
\tag{16}
\]

For the second inequality, \(\pi<22/7\) bounds its argument by \(105607/7\); a Taylor lower bound for \(\exp(4811/500)\) exceeds that rational number. Taylor upper and lower bounds similarly prove the two other logarithmic statements.

Thus \(\kappa_\infty>947/40\). Since

\[
\kappa_\infty-\kappa_N
=\frac4d\log A+\frac{83}d\log(1+36000N)
+9\log(1+1/(2N)),
\tag{17}
\]

and \(x\mapsto \log(1+36000x)/(x^2-1)\) decreases for \(x\ge400\), every \(N\ge400\) satisfies

\[
\kappa_N>
\frac{947}{40}
-\frac{4(4811/500)+83\cdot17}{159999}
-\frac9{800}
>\frac{473}{20}.
\tag{18}
\]

Equation (2), with \(R=2\), consequently gives

\[
L_{N,\mathcal O_N}^{D}
>
\left[\frac{81}{4}e^{293/90}-16\sqrt2\right]I
>500I
\quad(N\ge400).
\tag{19}
\]

For the last strict inequality, the first 26 terms of the exponential series and \(\sqrt2<99/70\) already give a rational lower bound greater than \(502.535\). The limit of the exact lower bound in (2), using (15), is \(506.6520343885\ldots\). The rational inequalities, not this decimal, prove (19).

## Actual source and heat interface

For \(K_N=\{\rho_N\le\varepsilon/2\}\), the Euclidean margin is \(\varepsilon/2\). Apply (3) with \(g=500\), \(E=100\):

\[
\|\mathbf1_{K_N}\Pi_{100}(L_N)\|
\le \alpha_N,\qquad
\alpha_N=e\exp\!\left[-\frac{10\varepsilon d}{e}\right]
=e\exp\!\left[-\frac{d}{100e}\right].
\tag{20}
\]

It is harmless to replace \(\alpha_N\) by its minimum with 1. For \(N\ge400\) the displayed bound is already below 1. This improves the exponent from the source cap-distance \(N^{3/2}\) scale to the \(d\asymp N^2\) scale. The improvement comes from the Euclidean distance, not from a replacement of the operator.

Let a sine/cosine scalar partition delete \(\rho_N\le\varepsilon/4\), with transition completed by \(\varepsilon/2\). Its squared gradient sum costs

\[
\Delta_N=4\pi^2h^2/\varepsilon^2=O(d^{-2}).
\tag{21}
\]

For an actual form-source map \(T\), with \(\|T\|\le A_0\) and \(q[Tu]\le e_N\|u\|^2\), define \(T_{\rm g}=\chi_{\rm g}T\). Spectral splitting and transition-weighted IMS, exactly as in source batch 100, give

\[
\begin{split}
T_{\rm g}^*T_{\rm g}&\succeq T^*T-\delta_NI,\\
\delta_N&=(A_0\alpha_N+\sqrt{e_N/100})^2,\\
q[T_{\rm g}u]&\le
\left[(1+\Delta_N/50)e_N+2\Delta_NA_0^2\alpha_N^2\right]\|u\|^2,\\
\|[\mathsf Q_\beta,\chi_{\rm g}]T\|^2&\le\Delta_N\delta_N.
\end{split}
\tag{22}
\]

The actual \(o(h)\) source remains an \(o(h)\) source with the original Gram and all source terms retained to the stated error.

On any bounded original Dirichlet domain \(D_N\), restrict to
\(D_{{\rm g},N}=D_N\cap\{\rho_N>\varepsilon/4\}\).
The inherited local gap and negative bad-domain term in IMS prove

\[
\lambda_j\le\lambda_j^{\rm g}\le\lambda_j+\zeta_N,\qquad
\zeta_N=\frac{\Delta_N\alpha_N^2}{1-\alpha_N^2},
\qquad \lambda_j\le100.
\tag{23}
\]

If \(D_N\subset B_{9d}(2)\), the accepted short-time bound \(Z_{D_N}(1/10)\le e^{16d}\) and the full spectral tail give

\[
Z_{D_{{\rm g},N}}(2)\le Z_{D_N}(2)
\le e^{2d\zeta_N}Z_{D_{{\rm g},N}}(2)+e^{-174d}.
\tag{24}
\]

No matrix cap is used in this heat comparison. The short-time estimate in the source bridge uses only the radius bound, scalar domination and the full Fock dimension.

For an exact canonical point witness with \(2N\varepsilon_N\in[A,B]\), its native eigenvalue is at most \(B/(dN^{4/3})\), as stated in the pinned source family theorem. Thus (20) applies for all sufficiently large \(N\), and its occupation of the inner tube is at most
\[
e^2\exp[-d/(50e)].
\tag{25}
\]

## Why this reaches new geometry

Take \(\theta=1\), \(r=9/5\), and independent Haar \(U_1,\ldots,U_4\). Then \(c=\sqrt2\,r/3\). The source [irreducible-fiber theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-irreducible-fiber-inertia.md) already imports and matches the degree-eight Hermitian Haar quantum-expander theorem:

\[
\mathcal H_N=\frac18\sum_{j=1}^4
(\operatorname{Ad}_{U_j}+\operatorname{Ad}_{U_j^*}),
\qquad
\mathbb P\{\|\mathcal H_N|_{I^\perp}\|\le11/16\}\longrightarrow1.
\tag{26}
\]

This is the same probability input, not a new unproved expander assumption. The first eight coordinates of (4) therefore give

\[
N\Lambda_y
\succeq8c^2(I-\mathcal H_N)
\succeq\frac52c^2I
=\frac{5r^2}{9}I=\frac95I
\quad\text{on }I^\perp.
\tag{27}
\]

The ninth coordinate adds a nonnegative commutator square. Thus the common commutant is scalar. The exact block pinching calculation of the same source proves, for every nontrivial block profile with broken dimension \(q\),

\[
\frac{N e_{\boldsymbol n}(y)}{\sqrt q}
\ge\sqrt{\frac{(9/5)}2}=\frac3{\sqrt{10}}.
\tag{28}
\]

These centers lie outside every prior fixed \(1/16\) block tube and every shrinking-width block tube.

There is also elementary full spatial rank. All nine normalized trace covariances satisfy

\[
\operatorname{Tr}(y_i y_j)\longrightarrow
\frac{r^2}{9}\delta_{ij}
\quad\text{in probability}.
\tag{29}
\]

For the first eight entries this is the finite one- and two-copy Haar calculation already used in the source. For the ninth, \(W=U_1U_2\) is itself Haar, so \(\operatorname{tr}_N W\to0\) and \(\operatorname{tr}_N((\operatorname{Re}W)^2)\to1/2\). Every cross entry is a linear combination of normalized traces \(U_j^{\pm1}W^{\pm1}\). For \(j=3,4\), condition on the other matrices; the product is Haar. For \(j=1,2\), cyclicity cancels a unitary and its inverse or produces a trace of \(U_1^{\pm2}U_2^{\pm1}\) or \(U_1^{\pm1}U_2^{\pm2}\); conditioning again makes the remaining product Haar. Each normalized trace has second moment \(1/N^2\). The square term for the ninth uses \(\mathbb E|\operatorname{tr}_N W^2|^2=2/N^2\). Trace removal changes these limits by vanishing products of normalized traces. These finitely many events can be intersected with (26).

Consequently deterministic full-nine tuples can be selected at every sufficiently large rank with (27), (28), and (29). Their radius tends to \(r=9/5\), their smallest spatial singular value tends to \(r/3=3/5\), and their native matrix cap is at most \(3\sqrt{10}/5+o(1)<2\).

In the old [optimized transverse barrier](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/optimized-transverse-radius-barrier.md), the native harmonic-mean statistic at these tuples is

\[
\frac{|y|}{\operatorname{Tr}G_y^{-1}}
\longrightarrow \frac{r^3}{81}=\frac9{125}
>\frac1{32\sqrt2}.
\tag{30}
\]

The old low-Gram observation region has threshold tending to \(1/(32\sqrt2)\). Hence (30) is outside that observation region, and also outside each weaker optimized-projection region. The distance from these centers to all spatial-rank-eight configurations tends to \(3/5\), so they are also outside the old cap-distance tube around the eight-component family.

This is a statement about the earlier exclusion criteria. It does not assert that the new centers support low-energy states, satisfy every earlier scalar source restriction, or have a prescribed finite-Fock balance. The actual new gap theorem is precisely what excludes their entire polynomial family without requiring those questions to be settled.

## A fivefold wider tube and whole-tube observation

The same family and cover support the larger Euclidean width
\(\widehat\varepsilon=1/200\). Replace \(A\) by
\(\widehat A=1+960\pi\) in (13)--(14). The limiting volume rate becomes

\[
\widehat\kappa_\infty
=9\log200-4\log(1+960\pi)
=15.6368775463\ldots.
\tag{31a}
\]

There is again an explicit uniform finite-rank calibration. The elementary
inequalities

\[
\log200>\frac{5298}{1000},\qquad
\log(1+960\pi)<\frac{8013}{1000},\qquad
\log2880001<15
\tag{31b}
\]

give \(\widehat\kappa_\infty>1563/100\). For \(N\ge400\),

\[
\widehat\kappa_N>
\frac{1563}{100}
-\frac{4(8013/1000)+83\cdot15}{159999}
-\frac9{800}
>\frac{31}{2}.
\tag{31c}
\]

The same decreasing-function argument as (17)--(18) pays all larger ranks.
Here \(\pi<22/7\) bounds \(1+960\pi\) by \(21127/7\), and the three logarithmic
inequalities have direct rational Taylor certificates. The actual local gap is
therefore

\[
L_{N,\{\rho_N<1/200\}}^D
>\left[\frac{81}{4}e^{13/9}-16\sqrt2\right]I>60I
\qquad(N\ge400).
\tag{31d}
\]

The companion new [volume-observation theorem](volume-observation.md)
proves, for measurable \(S\subset B_{9d}(2)\) with
\(|S|/|B_{9d}(2)|\le e^{-\kappa d}\),

\[
\|\mathbf1_S\Pi_{[0,1]}(L_N)\|^2
\le4e^{-(\kappa-103/8)d}.
\tag{31e}
\]

Applying it to the *entire* larger tube, using (31c), gives

\[
\boxed{
\|\mathbf1_{\{\rho_N<1/200\}}\Pi_{[0,1]}(L_N)\|^2
\le4e^{-21d/8},\qquad N\ge400.
}
\tag{31f}
\]

No buffer or matrix-cap margin appears in this observation statement. In
particular every exact massive-window point witness has the same squared
occupation bound once its native eigenvalue is at most one. The narrower tube
retains its larger gap \(500\), fixed window \([0,100]\), and stronger heat-tail
interface. This paragraph uses the new companion observation theorem in
addition to the source inputs; the entropy and gap calibration themselves are
proved above.

## General polynomial-image theorem

Fix \(1\le k<9\). At rank \(N\), let \(\mathcal W_N\) be a collection of words of length at most \(\ell_N\) in \(k\) unitary generators and their adjoints. Use real coefficients for \(\operatorname{Re}w\) and \(\operatorname{Im}w\) in each of nine outputs. If \(m_N\) is the total real coefficient count, put

\[
\|b\|_{2,1}
=\left[\sum_{i=1}^9\left(\sum_{w,t}|b_{i,w,t}|\right)^2\right]^{1/2},
\qquad \|b\|_{2,1}\le B,
\tag{31}
\]

where \(B\) is fixed. Define the trace-free native polynomial tuple

\[
y_i(b,U)=N^{-1/2}\left(
\sum_{w,t} b_{i,w,t} t(w(U))
-\operatorname{tr}_N\left[\sum_{w,t} b_{i,w,t}t(w(U))\right]I
\right),
\tag{32}
\]

where \(t\) is real or imaginary part, and saturate the image under \(SO(9)\). The coefficient norm ensures \(|y|\le B\). It also gives

\[
|y(b,U)-y(b',U)|\le\|b-b'\|_{2,1},\qquad
|y(b,U)-y(b,V)|
\le B\ell_N\max_j\|U_j-V_j\|_{\rm op}.
\tag{33}
\]

The second statement is the telescoping bound for each word, followed by the triangle inequality in (31).

For \(0<\varepsilon_N\le1\), use unitary mesh \(\varepsilon_N/(B\ell_N)\), coefficient mesh \(\varepsilon_N/N\), and rotation mesh \(\varepsilon_N/(BN)\). A norm-ball coefficient packing and the previous unitary/rotation packing give a net whose radius is at most \((1+2/N)\varepsilon_N\) and whose logarithmic cardinal is at most

\[
\begin{split}
H_N={}&kN^2\log(1+2\pi B\ell_N/\varepsilon_N)\\
&+m_N\log(1+2BN/\varepsilon_N)
+81\log(1+6BN/\varepsilon_N).
\end{split}
\tag{34}
\]

If \(B=0\) the family is just the origin and is treated separately; otherwise these meshes are well-defined. Repeated or dependent word coordinates only overcount the cover.

With \(R=B+1\), the Euclidean \(\varepsilon_N\)-tube \(\mathcal O_N\) lies in \(B_{9d}(R)\) and obeys

\[
\frac{|\mathcal O_N|}{|B_{9d}(R)|}
\le \exp(H_N)
\left(\frac{(2+2/N)\varepsilon_N}{R}\right)^{9d}
=e^{-\kappa_N^{\rm pol}d},
\tag{35}
\]

\[
\kappa_N^{\rm pol}
=9\log\frac{R}{(2+2/N)\varepsilon_N}-\frac{H_N}{d}.
\tag{36}
\]

Equations (2), (3), and the scalar source-transfer proof now apply with these completely explicit constants. At fixed word collection, coefficient bound and \(k<9\), the rate grows like
\[
(9-k)\log(1/\varepsilon_N)
\]
as a fixed width is made small. Thus this is an evaluated dimension deficit rather than an assumption that an unknown source occupies the polynomial image. The full-nine family (4) is a concrete calibration with a much better tailored radius and cover.

An additional union of \(J_N\) such families costs exactly \(\log J_N\) in (34). For example, a fixed-width rate \(\kappa_N^{\rm pol}\to\kappa\) survives \(J_N\le e^{s d}\) families whenever the gap calculated with \(\kappa-s\) remains above the intended energy window.

## Logarithmically growing word complexity

Take all words of length at most
\[
\ell_N\le c\log N,\qquad
0<c<\frac2{\log(2k)},
\qquad \varepsilon_N=N^{-a},\quad a>0.
\tag{37}
\]

There are at most \(2\cdot9\sum_{\ell=0}^{\ell_N}(2k)^\ell\) real coefficients. Hence \(m_N=O(N^{c\log(2k)})=o(N^2)\), and the coefficient term in \(H_N/d\) is \(o(1)\). From (34)--(36),

\[
\kappa_N^{\rm pol}
\ge (9-k)a\log N-k\log\log N-C+o(1)
\tag{38}
\]

for a fixed constant \(C\). There is consequently a fixed \(C_0>0\) such that, for sufficiently large \(N\), the physical Dirichlet gap is at least

\[
G_N=C_0N^{2a(9-k)/9}(\log N)^{-2k/9}\longrightarrow\infty.
\tag{39}
\]

Choose the actual observation window \(E_N=G_N/2\). On the inner half tube, (3) gives

\[
\alpha_N\le e\exp\!\left[
-C_1N^{2-ak/9}(\log N)^{-k/9}\right]
\tag{40}
\]

for some fixed \(C_1>0\). The source cutoff has
\[
\Delta_N=4\pi^2h^2\varepsilon_N^{-2},
\qquad
\frac{\Delta_N}{G_N}
=O\!\left(N^{-4+2ak/9}(\log N)^{2k/9}\right).
\tag{41}
\]

Thus both the observation exponent diverges and the relative IMS cost tends to zero whenever

\[
0<a<18/k.
\tag{42}
\]

For a bounded original source of form energy \(e_N=o(h)\), replace 100 in the spectral split by \(E_N\). The precise estimate is

\[
\begin{split}
\delta_N&=(A_0\alpha_N+\sqrt{e_N/E_N})^2,\\
q[T_{\rm g}u]&\le
\left[(1+2\Delta_N/E_N)e_N+
2\Delta_NA_0^2\alpha_N^2\right]\|u\|^2,\\
\|[\mathsf Q_\beta,\chi_{\rm g}]T\|^2
&\le\Delta_N\delta_N.
\end{split}
\tag{43}
\]

Equations (40)--(42) make the energy and charge errors \(o(h)\), while \(\delta_N=o(h)\). The growing observation window is essential when \(a\ge2\): the raw \(\Delta_N\) may grow, but its ratio to the actual local gap still tends to zero. No fixed-energy denominator is silently used in that regime.

For bounded domains the eigenvalue shift is again at most
\(\Delta_N\alpha_N^2/(1-\alpha_N^2)\) for levels below \(E_N\). It is superpolynomially small. The actual heat comparison follows from the same min--max argument and a short-time radius bound, with tail \(\exp[-((t-s)E_N-C_s)d]\).

## Limitation

These are spatial observation and source-preservation theorems. They do not construct a positive eigenvector and do not bound the surviving source outside the polynomial tubes.

Although a finite matrix algebra may be generated by a small number of matrices, that fact supplies no uniform logarithmic word degree or bounded coefficient norm. The growing-complexity theorem applies only to the explicitly bounded representations (31), (37). It therefore gives no basis for replacing the full BFSS configuration space by this family or concluding point-spectrum exclusion.

The exterior in radius, arbitrary higher-complexity matrix tuples, small child blocks and all other retained source regions remain part of the original problem.

## Provenance and verification

Inputs read: the complete source entry and problem, batch 100, the actual heat/source bridge, fiber-source theorem, fiber heat-volume theorem, optimized transverse-radius barrier, and the relevant irreducible-fiber construction. No other unit or forum was used.

New derivations here are the full-nine interpolating family, its complete Euclidean cover and explicit \(N\ge400\) physical gap; the finite Haar covariance extension to its ninth coordinate; and the bounded/logarithmic word-complexity covering and source theorem. The scalar spectral-observation and IMS mechanisms are inherited with their hypotheses explicitly checked.

The companion exact-rational script verifies every strict numerical inequality used in (16), (18), and (19). It is a constant certificate, not a numerical spectral experiment. The original existence question is not claimed solved.
