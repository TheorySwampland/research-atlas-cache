# A lower bound for the admitted Cartan radiation response

Date: 2026-10-27. This note continues batch 108 at source commit `104716666422a5bb310d009b335baf713fea58a5`. The new calculation proves a strict lower bound for the **actual coefficient space used there**, not just a failure of its previous upper estimate. The prescribed radiation-component target cannot hold at the unchanged parameters. This does not decide the response of the compact physical input, whose comparison column may interfere with the radiation component, and it does not decide the positive point spectrum of BFSS.

## Source and scope

The coefficient cube, Clifford carrier, Weyl reconstruction, and compact physical isometry are specified in [central weak admission, equations (4)–(11)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-central-weak-admission.md). The orientation, parameters, response comparison, and sufficient squared-norm target are those of [admitted radiation response, equations (1), (5), and (8)–(13)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-admitted-radiation-response.md).

The free-space lower bound below is proved directly. Its transfer to the physical radiation channel uses only the inherited statement that the complete Cartan wave operator is an isometry intertwining the actual physical Hamiltonian with the free Cartan Hamiltonian. No quantitative wave-operator convergence or scattering completeness is assumed.

Write

\[
\begin{gathered}
p=1+M,\quad M\ge1,\quad M/2\le E\le M,\quad
v=\sqrt{2E},\quad K=-\tfrac12\Delta_{\mathbb R^{18}},\\
\zeta=2^{-19500}\sqrt M\,p^{-5},\qquad
L=2^{4835}p,\qquad b=L/64=2^{4829}p,\\
\kappa_*=2^{-14672}p^{-4},\qquad
B_z=\zeta(H_3-E-i\zeta)^{-1}.
\end{gathered}
\tag{1}
\]

Use the permitted orientation already fixed in batch 108: the first cube axis is parallel to the carrier and to the regular cube center. Let \(T\) be the complete six-copy Weyl coefficient isometry, and \(W_{\rm C}\) the complete Cartan wave operator.

**Proposition.** There is a unit vector \(a\) in the existing admitted coefficient space such that

\[
\boxed{
\begin{aligned}
\|\zeta(K-E-i\zeta)^{-1}Ta\|^2
&\ge \frac25\frac{\zeta b}{v}\\
&\ge \frac{2\sqrt2}{5}\kappa_*
>\frac9{16}\kappa_*
>\frac12\kappa_*.
\end{aligned}}
\tag{2}
\]

Consequently the same lower bound holds for \(\|B_zW_{\rm C}Ta\|^2\). The construction uses the first sine mode in each of the eighteen coordinates and any unit positive free-charge eigenspinor. In particular it is already present when the admitted cutoff is its smallest allowed value \(N=4\); no growing multiplicity is needed.

## Exact one-dimensional profile

Center the first Dirichlet sine mode on its interval:

\[
\phi_b(x)=\sqrt{2/b}\cos(\pi x/b)\,
\mathbf1_{\{|x|<b/2\}},\qquad \|\phi_b\|=1.
\]

For the unitary Fourier convention,

\[
\widehat\phi_b(\eta)
=\frac{2\sqrt{\pi b}\cos(b\eta/2)}{\pi^2-b^2\eta^2},
\qquad
a_0:=\widehat\phi_b(0)=\frac{2\sqrt b}{\pi^{3/2}}.
\tag{3}
\]

The apparent singularities are removable. Positivity of \(\phi_b\) gives \(|\widehat\phi_b|\le a_0\). Direct integration, or the exact formula, gives

\[
\int_{|\eta|>Q}|\widehat\phi_b(\eta)|^2d\eta
\le\frac{128\pi}{27(bQ)^3}<\frac{16}{(bQ)^3},
\qquad bQ\ge2\pi.
\tag{4}
\]

This is the true Fourier tail of the zero extension; no second Sobolev derivative is assumed. Also, if \(|b\eta|\le\epsilon\), then the elementary estimate \(|e^{-i\eta x}-1|\le|\eta x|\) implies

\[
|\widehat\phi_b(\eta)|\ge(1-\epsilon/2)a_0.
\tag{5}
\]

Set

\[
w=bv,\qquad \delta=\zeta b/v.
\tag{6}
\]

The argument will use only \(w\ge2^{128}\) and \(0<\delta\le2^{-128}\). The actual parameters satisfy the much stronger inequalities \(w\ge2^{4830}\) and \(\delta\le2^{-14675}\).

## One carrier's energy-shell tube

For the labeled cube, take the product of the eighteen profiles (3), multiply by the carrier \(e^{ivx_1}\), and translate to the prescribed cube center. Translation contributes a phase to its Fourier transform. For a unit Clifford vector the modulus of this transform is

\[
\left|\widehat\phi_b(\xi_1-v)
\prod_{j=2}^{18}\widehat\phi_b(\xi_j)\right|.
\]

Fix \(A=64\) and \(B=256\). Consider the tube parametrized by

\[
|\eta_j|\le B/b\ (2\le j\le18),\qquad |u|\le A\zeta,
\qquad
\xi_1=\sqrt{v^2-|\eta'|^2+2u},\quad \xi'=\eta'.
\tag{7}
\]

Here \((|\xi|^2-v^2)/2=u\) exactly; the curvature of the energy shell is retained. The square root is positive, and

\[
|b(\xi_1-v)|\le 17B^2/w+2A\delta<2^{-100},
\qquad d\xi_1=du/\xi_1.
\tag{8}
\]

The inequalities on \(w,\delta\) also bound the Jacobian by \(1/v\) with a relative error much smaller than \(10^{-4}\). Combining this with (5), a conservative common lower factor for the squared longitudinal profile and the Jacobian is \(9999/10000\).

In the transverse variables, (4), tensor normalization, and the union bound yield

\[
\int_{[-B/b,B/b]^{17}}
\prod_{j=2}^{18}|\widehat\phi_b(\eta_j)|^2d\eta'
\ge1-272/B^3.
\tag{9}
\]

Finally,

\[
\int_{-A\zeta}^{A\zeta}\frac{\zeta^2}{u^2+\zeta^2}\,du
=2\zeta\arctan A,
\qquad \frac{2\arctan64}{\pi}>\frac{95}{96}.
\tag{10}
\]

Thus the integral of the labeled packet's squared response over its own tube is at least

\[
c_0\delta,\qquad
c_0=\frac4{\pi^2}\frac{9999}{10000}
\left(1-\frac{272}{256^3}\right)\frac{95}{96}.
\tag{11}
\]

## Weyl interference is retained

Let \(f_g\) denote the six Weyl images of this packet, with their actual unitary Clifford actions. The normalized physical coefficient is \(f=6^{-1/2}\sum_g f_g\). Their initial position supports are disjoint, so \(\|f\|=1\) exactly. Initial support disjointness is not used to claim that their responses are orthogonal.

The isotropic regular center has pairwise Weyl orbit separation at least its radius. Since the carrier is parallel to that center, the carrier orbit has pairwise separation at least \(v\). Rotate (7) by each Weyl element to obtain six disjoint frequency tubes \(D_g\). Each tube lies within distance \(v/4\) of its own carrier. At a point of \(D_g\), any different packet \(f_h\) therefore has at least one coordinate, in its own rotated cube frame, with frequency displacement at least \(v/(2\sqrt{18})\).

For that coordinate, (3) gives

\[
\frac{|\widehat\phi_b(\eta)|}{a_0}
\le\frac{2\pi^2}{b^2\eta^2}
\le\frac{144\pi^2}{w^2}<\frac{2^{11}}{w^2}.
\tag{12}
\]

Every other coordinate has modulus at most \(a_0\). The spinor action preserves norm. Therefore, on \(D_g\),

\[
\left|\sum_{h\ne g}\widehat f_h\right|^2
\le25\,a_0^{36}\,2^{22}w^{-4}.
\tag{13}
\]

Integrating the actual resolvent multiplier over the tube, using \(d\xi_1\le2du/v\), gives

\[
\int_{D_g}
\frac{\zeta^2}{((|\xi|^2-v^2)/2)^2+\zeta^2}
\left|\sum_{h\ne g}\widehat f_h\right|^2d\xi
\le 2^{183}\delta w^{-4}.
\tag{14}
\]

Indeed the remaining factors are \(2\pi\zeta/v\), \((2B/b)^{17}\), and the right side of (13). The estimate uses \((4/\pi^3)^{18}<1\) and \(2\pi\cdot25<2^8\). Crucially, it pays the off-carrier tails on the same thin energy-shell tube. Paying them only by the contraction norm of the resolvent would lose the factor \(\zeta\) and would be inadequate at this height.

For vectors \(a,b\),

\[
|a+b|^2\ge\frac{999}{1000}|a|^2-1000|b|^2.
\]

Apply this on each disjoint \(D_g\), include the factor \(1/6\), and sum. Equations (11) and (14) prove

\[
\|\zeta(K-E-i\zeta)^{-1}f\|^2
\ge\left(\frac{999}{1000}c_0-2^{193}w^{-4}\right)\delta.
\tag{15}
\]

The coefficient in parentheses exceeds \(2/5\). For an exact rational certificate, use \(\pi<22/7\), \(w\ge2^{128}\), and the weaker error \(10^{-6}\):

\[
4\frac{49}{484}\frac{9999}{10000}
\left(1-\frac{272}{256^3}\right)
\frac{95}{96}\frac{999}{1000}-\frac1{10^6}
=\frac{295494624635509}{738197504000000}
>\frac25.
\tag{16}
\]

The last error is conservative because \(2^{193}w^{-4}\le2^{-319}<10^{-6}\). This finishes the free-space part of (2), including the actual Weyl interference and the full curved energy shell.

## Physical implication and the remaining comparison

The exact inherited intertwining gives

\[
B_zW_{\rm C}Ta=W_{\rm C}\zeta(K-E-i\zeta)^{-1}Ta.
\]

Its isometry transfers (15). Moreover

\[
\frac{\delta}{\kappa_*}=2\sqrt{\frac{M}{2E}}\ge\sqrt2,
\qquad \frac{2\sqrt2}{5}>\frac9{16},
\]

where the last comparison follows by squaring: \(8/25>81/256\).

The previous unresolved source is \(D=U-W_{\rm C}T\), with

\[
B_z\mathcal C_{\rm weak}U
=B_zW_{\rm C}T+B_zD+\mathcal E_{\rm w},
\qquad \|\mathcal E_{\rm w}\|<\kappa_*/256.
\tag{17}
\]

If the squared physical target
\(\|B_z\mathcal C_{\rm weak}U\|^2\le\kappa_*/2\)
were to hold, then the selected unit input constructed above must satisfy

\[
\boxed{
\|B_zDa\|
\ge\left(\frac34-\frac1{\sqrt2}\right)\sqrt{\kappa_*}
-\frac{\kappa_*}{256}>0.
}
\tag{18}
\]

Thus a proof that treats this entire comparison as a negligible error at scale \(\sqrt{\kappa_*}\) cannot simultaneously deliver that target. A successful continuation must change the quantitative parameter budget or the admitted packet geometry, or estimate genuine coherent cancellation. Equation (18) is not a lower bound on the compact physical response, because the comparison term in (17) may cancel part of the radiation. The complementary input \(B_z\mathcal C_{\rm weak}(1-UU^*)\) also remains.

## Reproduction

The exact rational margins, parameter inequalities, and exponent accounting are checked by [`../script/check-radiation-floor.py`](../script/check-radiation-floor.py), with output in [`../output/radiation-floor-certificate.json`](../output/radiation-floor-certificate.json). The argument is analytic; no numerical integration of an exponentially narrow spectral peak is used. The assertion about all-rank positive point spectrum remains unresolved.
