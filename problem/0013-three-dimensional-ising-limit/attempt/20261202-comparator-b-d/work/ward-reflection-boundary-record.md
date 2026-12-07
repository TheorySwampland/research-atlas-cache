# Exact conditional cancellation of centered shear in symmetric boundary records

The [same-endpoint example](ward-induced-path-sign.md) rules out pathwise cancellation with the magnetic endpoints alone. The following pairing averages the true conditional total-current law. The exterior itself need not have any spatial symmetry; the sufficient symmetry is in its connectivity and parity on the boundary.

Work on a finite free box in the original \((yz,\varnothing)\) current ensemble. Fix a cube \(D\), containing neither magnetic source, symmetric under the two coordinate reflections \(\rho_q,\rho_i\) through its center. Interior edges have both endpoints in \(D\); condition on all other edge multiplicities in the total current. A port is an interior vertex incident to an exterior edge. The record \(b\) consists of:
- the partition of ports by connection using occupied exterior edges only (isolated vertices are included);
- the exterior parity of the degree at every port;
- the marking of components containing \(y\) or \(z\), keeping the two source labels.

Only records with magnetic components touching the ports need be considered, except for the case \(y,z\) already connected outside, in which every interior separating-cut score vanishes. Write \(\pi_b\) for the partition. The conditional weight of interior multiplicities \(m\), up to a factor independent of \(m\), is
\[
 \mathbf1_{\partial m=\partial_b}\,
  2^{\,k_{\pi_b}(\operatorname{supp}m)}\,
  \prod_{e\subset D}\frac{(2\beta_c)^{m_e}}{m_e!}.
 \tag{1}
\]
Here \(\partial_b\) is the exterior parity set (there are no interior sources), and \(k_{\pi_b}\) counts components after making the identifications of \(\pi_b\). Indeed, the full total-current weight is \(2^{k-|V|}\) times the factorial edge product. Components not meeting \(D\) retain a constant factor. The score at an anchor whose spokes are all interior can be evaluated on the same wired occupied graph: whether an occupied queried edge, or pair of edges, disconnects the magnetic marks is preserved by contracting exterior components. The bridge decomposition may also query the parities of the interior spokes, already retained in (1).

Let \(F\) be the centered \((q,i)\) shear summed on a reflection-symmetric compact anchor set strictly inside \(D\), with a deterministic reflection-even weight. Reflection of either coordinate changes the sign of the centered \(sj\) weight and sends each bridge/corner query to the corresponding reflected query; it does not exchange the exterior source labels. If \(f(b)\) denotes the conditional expectation of \(F\), the exact interior change of variables gives
\[
 f(\rho_q b)=-f(b),\qquad f(\rho_i b)=-f(b).                         \tag{2}
\]
Both sides use (1) with the same critical coupling, including when the reflected record is considered just as a wired interior model. In particular a record fixed by either reflection has exactly zero conditional shear. An exterior magnetic component with only one port has odd parity at that port by the degree sum, while a neutral component with only one port has even parity there and introduces no wiring. The geometry and multiplicities of all those neutral appendages are irrelevant. For instance, when there are just two magnetic ports on the third axis and all neutral port blocks are singletons, the contribution cancels for every exterior realization of that type, even with an entirely nonsymmetric exterior.

## Stop on the first symmetric record

Consider finitely many concentric cubes with common reflection center, each surrounding the support of \(F\) and excluding both sources. Reveal exterior edges from the largest cube to the smallest. The event that the first reflection-fixed record occurs at a given cube is measurable in its exterior. By (2) the weighted contribution on every such event is zero. This leaves the exact identity
\[
  \mathbb EF=\mathbb E[F\,\mathbf1_{\{\text{no reflection-fixed record at any tested scale}\}}].
 \tag{3}
\]
This uses the original ensemble across scales; it neither rewires the actual sample nor assumes the exterior records at the different scales are independent. It also applies if the reveal stops at an exterior connection joining the two marks.

A less rigid version at a fixed cube uses the law \(\mu\) of \(b\), with
\[
  \mathbb EF=\frac14\int f(b)\,
       d\bigl(\mu-\rho_{q*}\mu-\rho_{i*}\mu+
                     (\rho_q\rho_i)_*\mu\bigr)(b).
 \tag{4}
\]
Therefore only the part odd under both reflections can contribute. Equations (3) and (4) are conditional cancellations, not estimates on the remaining weight. Neutral exterior components joining two or more ports can bypass sources or bridges through the interior; they cannot be dropped merely because they contain neither source. A useful Ward bound would have to control the doubly odd boundary component tested by the true interior response, or recover a coarser record that approximates that response with an error paid at Ward scale. No probability of seeing a symmetric whole record is assumed.
