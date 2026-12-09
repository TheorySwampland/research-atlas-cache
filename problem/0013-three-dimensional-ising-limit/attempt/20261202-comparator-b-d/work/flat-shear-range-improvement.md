# A short-range improved planar current and its momentum-wrapping error

The [native planar current](flat-shear-transfer-current.md) replaces total momentum by a sum of constituent sines. A short-range family of genuine two-slice insertions can remove the sine error to arbitrarily high order. This leaves a concrete original-state estimate: do the buffered magnetic source states see significant weight on configurations that wrap the sum of constituent momenta, or on constituents near the edge of the Brillouin zone? This is not determined by the physical transfer-energy cutoff alone.

## Realize higher differences by local two-slice scores

Use the same \(T=DKD\), \(K\propto e^{h\sum X_x}\) and unitary \(V=T^{-1/2}DK^{1/2}\) as in the flat transfer calculation. On each row parallel to the translation direction use the \(X\)-spin basis, viewing each reversed \(X\)-spin as an occupied site. A range-\(\ell\) antisymmetric hopping matrix is the forward exchange of an occupied and an empty endpoint, times one factor \(X_z\) for each strictly intermediate site, minus the backward exchange. Include all translates; orient the shift so that a one-particle wave has multiplier \(2i\sin(\ell k)\). These are real skew matrices supported on intervals of \(\ell+1\) sites, and the intervening product is the sign \((-1)^{\#\text{ occupied sites jumped over}}\).

In a row with fixed occupation \(n\), identify ordered spin configurations with the \(n\)-particle exterior-power basis. The displayed intermediate sign is exactly the fermion reordering sign; when the hop crosses the periodic seam use the one-particle shift with boundary twist \((-1)^{n-1}\), canceling the sign for moving an index around the other \(n-1\) occupied indices. Thus the range-\(\ell\) matrix is the exterior-power infinitesimal lift (sum on the \(n\) one-particle slots) of the corresponding power of this shift minus its inverse. Ordinary one-step row translation is the exterior-power action of that same twisted shift: the only possible wrapping index incurs the twist and the reordering sign, which cancel. This gives a simultaneous row-wave basis for all hopping insertions and for the total slice translation; the latter's eigenphase is the sum of the occupied wave momenta modulo \(2\pi\). Rows with no occupation contribute zero.

Any real skew local summand \(Q_I\) constructed this way gives a genuine two-slice score
\[
 W_I(\sigma,\tau) =
 \frac{(K^{1/2}Q_I K^{1/2})_{\sigma,\tau}}{K_{\sigma,\tau}} .
\]
The factors outside \(I\) cancel since \(K\) factorizes over sites; every denominator is positive. This score is a real function of the spins on \(I\) in the two adjacent slices only, and is antisymmetric under their exchange. Its physical normalized transfer insertion is exactly \(VQ_IV^*\). The statement concerns exact linear response to a local multispin score in the original law; it does not require the perturbed interaction to be a nearest-neighbor Ising bond model. Nor does operator control below imply a uniform variance bound for the score itself.

## An exponentially accurate interior dispersion

For \(m\ge1\) define the odd periodic trigonometric polynomial \(f_m\) by \(f_m(0)=0\) and
\[
 f'_m(k)=1-\frac{(2-2\cos k)^m}{\binom{2m}{m}}.
\]
The subtracted polynomial has constant term one; equivalently its Fourier coefficients are \((-1)^\ell\binom{2m}{m-\ell}/\binom{2m}{m}\) at \(|\ell|\le m\). Consequently \(f_m\) is realized by a linear combination of the hops above with weights \((-1)^{\ell+1}\binom{2m}{m-\ell}/[\ell\binom{2m}{m}]\) on the skew hop of multiplier \(2i\sin(\ell k)\). Write \(Q_m\) for the sum over rows. On the row-wave arrays its eigenvalue is \(i\sum_\nu f_m(k_\nu)\).

Uniformly on \(|k|\le\pi-\eta\) for fixed \(\eta>0\),
\[
 |f_m(k)-k|\le C\sqrt m\cos^{2m}(\eta/2).
\]
This follows by integrating the subtracted positive function and using the central binomial estimate. On the entire principal zone \(|f_m|\le2\pi\): the integral of the subtracted function on either half-zone is exactly \(\pi\). In particular \(\|Q_m\|\le 2\pi N^2\) on a slice of side \(N\), uniformly in the hopping range, despite the individual classical scores not sharing this bound.

## Separate the remaining error on the true source states

Use \(N=O(a^{-1})\) and \(m=\lceil C_\eta\log(1/a)\rceil<N/2\), with large enough fixed \(C_\eta\). Define the good row-wave configurations by \(|k_\nu|\le\pi-\eta\) for every constituent, zero wrapping number (\(\sum_\nu k_\nu\) equals the principal total phase), and \(|\arg S|\le aM\) for a fixed physical momentum cutoff \(M\). On this subspace
\[
 \left\|\left(\frac{Q_m}{a}-\frac{S-S^{-1}}{2a}\right)P_{\rm good}\right\|
 \le C a^{-3}\sqrt m\cos^{2m}(\eta/2)+C a^2 M^3=o(1).
\]
Indeed there are at most \(N^2\) constituents and the sine of the principal phase differs from that phase by \(O((aM)^3)\). Use the exact physical conjugation \(V\), which commutes with translations. For actual magnetic states already projected to the total momentum band and propagated through the buffer, the missing contribution is a single matrix element on the complementary row-wave projector in this band (no mixed good/bad terms since both diagnostics are diagonal there). One sufficient, though stronger than necessary, condition is that the product of the two bad projected norms, after pulling the states back by \(V^*\), is \(o(a^3)\) for bounded whole-state norms. A more targeted estimate could use that away from the zone edge the defect is \(2\pi i/a\) times the winding number, up to the displayed approximation error, rather than pay \(O(a^{-3})\) there.

Thus the candidate uses a physical support radius \(O(a\log(1/a))\), and the relative-momentum sine mismatch acquires an exact separation into an exponentially small interior part and a wrapping/edge part. This improves the planar current operator without choosing an effective boundary spin model. The smallness or cancellation of the bad matrix element in the original Ising magnetic states, control of the score as a local field, and the passage to folded closed surfaces are open.
