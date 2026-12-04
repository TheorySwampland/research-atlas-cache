# A radial difference of angular bond responses

A linear combination of the same quadrupole at several transverse radii
cancels the leading terms in its Wick norm. The stress amplitude
survives because its radial power differs from the Wick powers. Gram
positivity and the Lebowitz inequality transfer the resulting excess
to **one prescribed collection of four positive windows**. Alternatively
the windows can be chosen from a finite list of ordinary single packets.
The construction uses one reflection plane and no estimate on a scalar
four-point channel.

## Finite lattice with an arbitrary measured bond probe

Use the plane reflection, transverse translations and square symmetry of
[lattice-angular-response.md](lattice-angular-response.md). Write
\(X_z\) for the translates of a common nonnegative packet on the lower
side, with the reflected packets on the upper side. For a transverse
axial vector \(h_i\) of positive length let \(P_i=X_{h_i}X_{-h_i}\).
For each radius use both positive axial directions and assign opposite
coefficients to the two directions. With the complete list \(c_i\),
put \(Q_c=\sum_i c_iP_i\); its one-point function vanishes. Let
\(B\) be any lower-half sum of ordinary nearest-neighbor bonds odd under
axis interchange. Define
\[
 H_B=\langle B\,\Theta B\rangle,\qquad R=\langle Q_c\,\Theta B\rangle,
 \qquad \Pi=R^2/H_B .
\]
A null probe has \(\Pi=0\). For several probes one may use the
usual Gram inverse on the range. The mixed response is the derivative
of the linear combination of lower pair expectations under the
reflected bond perturbation. The probe norm is a mixed susceptibility
of the two reflected bond perturbations.

Let \(W_{ij}\) be the three Wick pairings of \(P_i,\Theta P_j\) made
with the actual spin two-point function, and write
\(D_{ij}=W_{ij}-\langle P_i\Theta P_j\rangle\ge0\). The measured Wick
quantity is \(M=\sum c_i c_j W_{ij}\); the same-side mean term cancels.
For \(g(z)=\langle X_0\Theta X_z\rangle\), the positive measure
\(\nu\) with Fourier transform \(g(z)^2\) exists by Gram positivity
and the Schur product theorem. Direct substitution gives
\[
 M=\sum_{ij}c_ic_j\,[g(h_i-h_j)^2+g(h_i+h_j)^2]
   =2\int\left|\sum_i c_i\cos(k\cdot h_i)\right|^2 d\nu(k).          \tag{1}
\]
The formula also holds on a periodic transverse lattice using its
discrete transform. With \(I_\pm=\{i:\pm c_i>0\}\), Gram positivity
and entrywise Lebowitz positivity give
\[
 \sum_{i\in I_+,\,j\in I_-}|c_i c_j|D_{ij}
       \ \ge\ \tfrac12(\Pi-M)_+ .                                    \tag{2}
\]
Indeed \(\Pi-M\le-\sum_{ij}c_ic_jD_{ij}\). The ordered terms
with opposite signs enter twice and every other term can be dropped.
Dividing (2) by \(\sum_{+,-}|c_i c_j|W_{ij}\) gives a lower bound
on the largest ordinary \(D_{ij}/W_{ij}\) in that fixed finite list.

One can instead specify all four windows before observing the data.
On the lower side take
\(F_1=\sum_{i\in I_+}\sqrt{|c_i|}X_{h_i}\) and
\(F_2=\sum_{i\in I_+}\sqrt{|c_i|}X_{-h_i}\). On the upper side take
\(F_3=\sum_{j\in I_-}\sqrt{|c_j|}\Theta X_{h_j}\) and
\(F_4=\sum_{j\in I_-}\sqrt{|c_j|}\Theta X_{-h_j}\).
Each has nonnegative coefficients. For narrow packets the two windows
on each side are disjoint as their centers lie on opposite rays.
Their fourth Wick deficit \(D_F\) expands multilinearly. Terms choosing
the same species within each side give exactly the left side of (2).
All remaining terms are nonnegative. Consequently
\[
                  \frac{D_F}{W_F}\ \ge\
                  \frac{(\Pi-M)_+}{2W_F},                            \tag{3}
\]
where \(W_F\) requires only the original two-point data. A uniform
positive right side at fixed length ratios on a sequence of lattice
scales gives a normalized four-window deficit along that sequence.

## Suppressing the Wick response at the two-point level

Fix an integer \(n\ge2\) and an integral dilation \(\kappa\ge2\).
At radii \(r_\ell=\kappa^\ell a,\ 0\le\ell<n\), take coefficients
\(b_\ell,-b_\ell\) for the \(x,y\) directions, respectively, where
\[
 \sum_{\ell=0}^{n-1} b_\ell z^\ell
   =P_n(z)=\prod_{j=1}^{n-1}(1-z/\kappa^{2j}).                       \tag{4}
\]
Thus \(\sum b_\ell\kappa^{2j\ell}=0\) for \(1\le j<n\), and the
constant angular term cancels within each radius. Subtract the cosine
Taylor polynomial through degree \(2n-2\) in (1). Its remainder is
bounded by \(|u|^{2n}/(2n)!\), since the degree \(2n-1\) term is zero.
Putting \(L_n=\sum |b_\ell|\kappa^{2n\ell}\) gives
\[
 M\le \frac{2 L_n^2 a^{4n}}{[(2n)!]^2}\int |k|^{4n}d\nu(k).          \tag{5}
\]
For finite lattice measurements (1) is exact without any moment
estimate. With two radii, \(Q_c=Q(a)-\kappa^{-2}Q(\kappa a)\);
its Wick leakage begins at order \(a^8\) while the single-radius
quadrupole begins at order \(a^4\).

## Conditional quantitative calibration in three dimensions

Consider a unit-normalized scalar of dimension
\(\delta=(1+\epsilon)/2,\ \epsilon>0\), satisfying the positive-packet
Lebowitz inequality and admitting a Ward-visible local stress tensor.
Use point pairs at depth \(s/2\); take the probe \(B=T_{11}-T_{22}\)
on the axis at the same depth. Set \(\gamma=C_{\sigma\sigma T}^2/C_T\)
with the normalization of [the single-radius calculation](lattice-angular-response.md).
For \(\xi=a/s\), its Ward three-point and two-point functions give exactly
\[
 \begin{split}
 \Pi &= 2\gamma (2\xi)^{4-2\epsilon}s^{-4\delta}
                   F_n(\xi,\epsilon)^2,\\
 F_n(\xi,\epsilon)&=\sum_{\ell=0}^{n-1}
 b_\ell\kappa^{(2-\epsilon)\ell}
               (1+\kappa^{2\ell}\xi^2)^{-3}.                         \tag{6}
 \end{split}
\]
The Fourier transform of \(\nu\) is now
\((s^2+|z|^2)^{-2\delta}\). Its \(4n\)-th radial moment is
\[
 \int |k|^{4n}d\nu(k)
   =4^{2n}(2n)!(2\delta)_{2n}\,s^{-4\delta-4n}.
\]
For example this follows by expanding the radial power series and
using \(\Delta|z|^{2m}=4m^2|z|^{2m-2}\) in two transverse dimensions.
The moment exists by the positive Gaussian-mixture representation of
\((s^2+|z|^2)^{-2\delta}\). Thus \(Ms^{4\delta}\le C_n\xi^{4n}\)
uniformly near \(\epsilon=0\).

For \(n=2\) the surviving amplitude has the explicit bound
\[
 F_2=(1+\xi^2)^{-3}
       -\kappa^{-\epsilon}(1+\kappa^2\xi^2)^{-3}
     \ \ge (1-\kappa^{-\epsilon})(1+\xi^2)^{-3}.
\]
For every fixed \(n\), as \(\epsilon,\xi\) tend to zero,
\[
 F_n=P_n(\kappa^{2-\epsilon})+
          O_n(\epsilon\xi^2+\xi^{2n-2}),\qquad
 P_n(\kappa^{2-\epsilon})
 =\epsilon\log\kappa\,\prod_{j=2}^{n-1}(1-\kappa^{2-2j})
     +O_n(\epsilon^2).                                                \tag{7}
\]
The constants here and below may depend on \(\kappa\). To prove the
first expansion, Taylor expand each denominator in (6) through
degree \(n-2\) in \(\xi^2\). Each nonconstant coefficient at power
\(j\le n-2\) contains \(P_n(\kappa^{2+2j-\epsilon})=O_n(\epsilon)\)
by (4). The expansion also covers \(n=2\) with an empty sum.

Suppose \(\gamma\ge\gamma_0>0\) in a family approaching the unitarity
bound. Choose fixed \(c>0\) small enough, depending only on
\(n,\kappa,\gamma_0\), and set \(\xi=c\epsilon^{1/(2n-2)}\).
Equation (7) gives \(F_n\ge c_n\epsilon\) for all sufficiently small
positive \(\epsilon\). Equations (5) and (6) then give \(M\le\Pi/2\):
their ratio is at most
\(C\,\xi^{4n-4+2\epsilon}/\epsilon^2\le Cc^{4n-4}\).
Every same-face cross distance used in \(W_F\) is at least \(a\);
every opposite-face distance is at least \(s\). Consequently
\(W_F\le C'_n s^{-4\delta}\xi^{-4\delta}\) for \(\xi\le1\),
uniformly as \(\epsilon\to0\). The exponents simplify in (3),
since \(4-2\epsilon+4\delta=6\). This proves
\[
 \boxed{\displaystyle \frac{D_F}{W_F}
              \ \ge\ c'_n\,\epsilon^{\,2+3/(n-1)} .}                 \tag{8}
\]
The same bound applies to at least one pair of single packets from (2).
Two radii give power five. Any fixed loss beyond power two can be
obtained by taking sufficiently many radii, with constants and geometry
depending on that choice. There is no uniform assertion as \(n\to\infty\).

All four measurement windows and the stress probe can be replaced by
nonnegative smooth mollifiers of the point insertions (the probe smears
the signed tensor component). For fixed \(\epsilon,n,\xi\), separated
correlators are continuous and the positive margin is strict. Hence a
sufficiently small **fixed relative width** retains, for example, half
the bound. The same chosen shape works at every overall scale by
dilation. This argument allows the relative width to depend on
\(\epsilon,n\). A uniform width for a varying family of theories would
require uniform smearing estimates. The lattice result (3) uses the
actual measured nearest-bond response; transferring (8) to critical
three-dimensional lattice Ising requires corresponding response control.

The [verifier](../script/verify_crossing_response_transfer.py) checks
the radial zeros, the quadratic-form and positive-window bookkeeping,
and a strict point calibration by rational interval arithmetic. At the
illustrative values \(\delta=13/25,\ \gamma=1/3,\ \kappa=2,\ \xi=1/20\),
the two-radius stress projection exceeds the exact Wick quadratic form;
the one-radius projection at the same inner radius is below its Wick
form. These parameters are a calibration of the conditional formula.
The [record](../output/crossing-response-transfer-verification.json)
contains the normalized lower bound for the prescribed four windows.

