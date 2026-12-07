# A split Ward term that no local divergence removes coefficientwise

The [local flux correction](native-ward-multipole.md) cancels the sector in which each local spin joins its own group of external sources. Can another finite-stencil flux correction cancel the first split term, the quartic \((3+1)(1+1)\) response, by the same translation and moment algebra? At one singleton leg's zeroth offset moment the answer is no. A right-angle triple carries a strict nonzero coefficient in the quotient by translations.

## The split coefficient

Let \(B_x^{(4)}=\sum_V b_V:\!\sigma_{x+V}\!:\) be a homogeneous degree-four cumulant-Wick polynomial, with \(V\) a four-site set. With two external probes \(F,G\), its split contribution is exactly
\[
 \sum_V b_V\sum_{s\in V}
 \Big\{
  \langle \sigma_{x+s}F\rangle\,
    \kappa\big((\sigma_{x+v})_{v\in V\setminus\{s\}},G\big)
  +(F\leftrightarrow G)
 \Big\}.
\]
For the zeroth offset moment of the singleton leg, replace its two-point factor formally by its value at \(x\), independent of \(s\). The coefficient field tested against the other source is then
\[
 K_x=\sum_V b_V\sum_{s\in V}:\!\sigma_{x+V\setminus\{s\}}\!: .
\]
This is a coefficient projection, not an approximation at the Ward scale. In particular, no assumption is made that the true singleton profile is constant. If one centers offsets for the triple in each of its translation classes, the constant term of that centering is the orbit charge
\[
 k_{[Q]}=\sum_V b_V\#\{s\in V : V\setminus\{s\}\text{ is a translate of }Q\}.
\]
Equivalently, the deletion operation from four-stencils to three-stencils commutes with translations, so any local divergence has zero \(k_{[Q]}\) for every \(Q\). This holds for every finite-range coefficient correction, not only the first-moment ansatz in the preceding checkpoint. Wick ordering leaves the mixed four-point cumulant of the triple exactly: \(\langle :\!\sigma_{x+Q}\!:G\rangle=\kappa((\sigma_{x+q})_{q\in Q},G)\).

## One strictly positive orbit

Take \(Q_-=\{-e_1,0,e_2\}\). The right-angle vertex \(0\) is intrinsic to the unoriented site set: it is the only vertex at distance \(1\) from both others. Hence \(Q_-+t\) can equal \(Q_+=\{e_1,0,e_2\}\) only if \(t=0\), which is impossible. In the [exact Ward defect](exact-spin-ward-contact.md), the quartic stencils are either \(\{\pm e_1,0,c_i,c_j\}\) or \(\{\pm e_1,c_i,c_j,c_k\}\), with \(c_i\) among the four transverse nearest neighbors. Every deletion from the second type lacks a right-angle vertex with two length-one sides; its pairwise distances are at least \(\sqrt{2}\). In the first type only a triple retaining the center, the longitudinal neighbor, and \(e_2\) can match \(Q_-\) up to translation. Its signed coefficient comes from the positive orientation of \(d_x\).

In cumulant-Wick coordinates the coefficient for \(\{-e_1,0,e_2,c_j\}\) is
\[
 \frac12 C^2S^2+\frac12 S^4\,\langle\sigma_{c_k}\sigma_{c_l}\rangle ,
\]
where \(c_k,c_l\) are the unused two transverse sites. The second term is the contraction of those sites in the degree-six stencil. Contractions with the longitudinal difference vanish by reflection, and contractions with the center produce the other type of stencil. It follows immediately that
\[
 k_{[Q_-]}\ge \frac32 C^2 S^2>0,\qquad
 k_{[Q_+]}=-k_{[Q_-]} .
\]
The second equality is longitudinal reflection. Both conclusions remain true after adding any local divergence to the quartic Wick defect. Higher Wick degrees cannot affect this formal \((3+1)(1+1)\) projection; they have different cumulant partition degrees.

## Consequence for the proof

A correction driven solely by local-stencil moment algebra cannot erase the split sector coefficientwise. It does not follow that the signed response survives scaling: the original Ising measure could give asymptotically equal reflected-triple responses, or differences that cancel with other orbit charges and the genuinely connected sectors. The explicit right-angle comparison is now an elementary diagnostic for that step, with the singleton covariance profile and the four-point cumulant both evaluated under the original law. In particular, checking only the fully connected six-point term would miss a second, formally independent response already at two magnetic probes.
