# A sharper longitudinal aspect-ratio budget for the admitted radiation space

Date: 2026-10-28. Cache batch: 003. **Status:** a strict conditional quantitative improvement of the entire admitted coefficient-space radiation bound. The actual compact physical comparison and its complementary input remain unproved.

## Setup and inherited input

Retain the **same** physical source, source radius, observation radius, energy interval, normalized compact correction, spectrum height and Weyl carrier as [longitudinal-radiation-repair](longitudinal-radiation-repair.md), which itself inherits the full source admission and Cartan intertwining from [central weak admission](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-central-weak-admission.md) and [admitted radiation response](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-admitted-radiation-response.md).

In particular write

\[
p=1+M,\ M\ge1,\quad E\in[M/2,M],\quad
L=2^{4835}p,\quad b=L/64,
\quad \zeta=2^{-19500}\sqrt M\,p^{-5},
\quad \kappa_*=2^{-14672}p^{-4}.
\tag{1}
\]

Keep \(s=2^{40}+8\log(2p)\), \(N=\lfloor\sqrt s/2^{18}\rfloor\ge4\). Instead of the preceding box with longitudinal side \(b/32\), take

\[
\boxed{a=b/55,\qquad
1\le j_1\le n=\lfloor N/4\rfloor,\quad
1\le j_i\le N\ (2\le i\le18).}
\tag{2}
\]

It lies strictly inside the old permitted cube and preserves the regular center and disjoint physical Weyl supports. The longitudinal Dirichlet modes and all seventeen transverse sine-mode families are retained; their full positive free-charge fiber has dimension \(2^{15}\). The complete six-copy coefficient isometry \(T_{55}\) has

\[
\boxed{\dim\mathscr K_{55}=2^{15}nN^{17}\ge2^{49}.}
\tag{3}
\]

There is **no** dimension loss relative to the certified lower bound of batch 002.

## Charge admission with a strict rational margin

The same exact free first-order charge estimate as in the earlier repair gives, for arbitrary mixtures,

\[
\|(S-\sqrt E)T_{55}\|
\le\frac{\pi}{\sqrt2}
\left(\frac{n^2}{a^2}+\frac{17N^2}{b^2}\right)^{1/2}
\le\frac{64\pi}{\sqrt2}
\sqrt{17+(55/4)^2}\,\frac NL.
\tag{4}
\]

The last step only uses \(n\le N/4\). With the strict rational inequality \(\pi<22/7\),

\[
\left(\frac{64\pi}{\sqrt2}\sqrt{17+(55/4)^2}\right)^2
<
\frac{29179392}{7}
<
2042^2
<
2048^2.
\tag{5}
\]

Thus

\[
\boxed{\|(S-\sqrt E)T_{55}\|<2042\,N/L.}
\tag{6}
\]

The inherited fast and compact correction in the physical normalized lift costs less than \(2^{-100}/L\), hence fits in the remaining \(6N/L\) margin since \(N\ge4\). In particular the *original* physical admission \(\varepsilon=2^{11}N/L\) is unchanged. The original norm and weak-source bounds therefore transfer without replacing the full physical source:

\[
U_{55}^*U_{55}=1,\qquad
\|\mathcal C_{\rm weak}U_{55}-U_{55}\|<1/8,
\qquad
\|B_z\mathcal C_{\rm weak}U_{55}-B_zU_{55}\|<\kappa_*/256.
\tag{7}
\]

These are conditional on the same inherited compact correction and coercive source-response estimates as batch 002. The new inequality (5) is a finite strict check and adds no physical approximation claim.

Among integer divisors \(q\) in the uniform coarse family \(a=b/q\), \(n\le N/4\), the elementary envelope estimate (4) certifies the original \(2048N/L\) budget through \(q=55\). At \(q=56\) this *particular upper estimate* exceeds the budget. This does not prove that a better charge estimate or a different coefficient basis is impossible.

## Uniform free radiation bound

Write \(v=\sqrt{2E}\), \(K=-\Delta_{\mathbb R^{18}}/2\) and \(B_z=\zeta(H_3-E-i\zeta)^{-1}\). The preceding repair proves, including all longitudinal sine tails, turning points, arbitrary coefficient mixtures and the complete six-copy Weyl interference,

\[
\|\zeta(K-E-i\zeta)^{-1}T_{55}\|^2
\le \frac{6\zeta a}{v}
+\frac{2^{15}n^3\sqrt\zeta}{a^3v^4}.
\tag{8}
\]

This is exactly the earlier analytic estimate with a different longitudinal width, not a new orthogonality assumption. Its leading term is

\[
\frac{6\zeta a}{v}
=\frac{12}{55}\sqrt{\frac M{2E}}\,\kappa_*
\le\frac{12}{55}\kappa_*.
\tag{9}
\]

The preceding \(a=b/32\) tail bound was \(2^{-9533}\kappa_*\). Keeping \(n,N\) and all other parameters fixed, the new tail multiplies by precisely \((55/32)^3<8\). Hence

\[
\boxed{
\|\zeta(K-E-i\zeta)^{-1}T_{55}\|^2
\le\left(\frac{12}{55}+2^{-9530}\right)\kappa_*
<\frac9{40}\kappa_*.
}
\tag{10}
\]

By the inherited *isometric* Cartan wave operator,

\[
\boxed{\|B_zW_{\rm C}T_{55}\|^2<\frac9{40}\kappa_*.}
\tag{11}
\]

This applies to the whole admitted space (3), not just one packet.

## New remaining physical comparison target

Define the actual comparison \(D_{55}=U_{55}-W_{\rm C}T_{55}\). The exact source identity remains

\[
B_z\mathcal C_{\rm weak}U_{55}
=B_zW_{\rm C}T_{55}+B_zD_{55}+\mathcal E_{55},
\qquad \|\mathcal E_{55}\|<\kappa_*/256.
\tag{12}
\]

It is now sufficient to prove the **weaker** estimate

\[
\boxed{\|B_zD_{55}\|\le\frac15\sqrt{\kappa_*}.}
\tag{13}
\]

Indeed \(\sqrt{9/40}<19/40\), \(\kappa_*<1\), and exact arithmetic gives

\[
\begin{split}
\|B_z\mathcal C_{\rm weak}U_{55}\|
&<\left(\frac{19}{40}+\frac15+\frac1{256}\right)\sqrt{\kappa_*}\\
&=\frac{869}{1280}\sqrt{\kappa_*}
<\sqrt{\kappa_*/2},
\end{split}
\tag{14}
\]

since \(1/2-(869/1280)^2=64039/1638400>0\).

The previous sufficient comparison norm was \(\sqrt{\kappa_*}/16\). Thus (13) permits **3.2 times** that norm without reducing the guaranteed admitted dimension. Neither (13) nor the independent complementary-column response \(B_z\mathcal C_{\rm weak}(1-U_{55}U_{55}^*)\) is proved here. In particular strong wave-operator convergence alone is still insufficient at the fixed active radius. Nothing here constructs an actual parent eigenvalue.

The exact rational margin and tail rescaling are verified by [check-aspect-ratio.py](../script/check-aspect-ratio.py), with results in [aspect-ratio-certificate.json](../output/aspect-ratio-certificate.json). The script checks constants; it is not numerical BFSS diagonalization.