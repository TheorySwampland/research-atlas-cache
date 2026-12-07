# Remove the singly attached terms from the native Ward defect

The contact-normalized lattice identity leaves parity-odd local Wick polynomials of degrees four and six. The leading responses in which each short-distance spin attaches separately to the magnetic sources can be removed by a bounded-range flux correction. The statement holds for the original critical measure, including non-Gaussian responses with one local spin and several magnetic sources in a cumulant.

## Flux correction

Use cumulant Wick ordering with respect to the actual zero-field law: for a finite list of sites, extract the multilinear coefficient in
\[
 \frac{\exp(\sum_j t_j\sigma_{x+v_j})}{\mathbb E\exp(\sum_j t_j\sigma_{x+v_j})}.
\]
In a mixed expectation, the cumulant partition formula consequently omits all blocks made exclusively of local slots. Reflection and translations commute with this ordering. The degree-two terms in the [normalized contact](exact-spin-ward-contact.md) are exact divergences as before; using cumulant rather than pair-only ordering may add a degree-two term from a local fourth cumulant of the sextic polynomial. It has the same longitudinal-difference form and is absorbed too. Indeed any wholly local cumulant block containing the longitudinal slot vanishes by reflection of that slot across the transverse plane. Any resulting degree-two term has the other slot either at the center or among the four transverse neighbors, with a common transverse coefficient.

Write each remaining degree \(m=4,6\) part \(B_x^{(m)}=\sum_V b_V:\!\prod_{v\in V}\sigma_{x+v}\!:\), with finite stencils \(V\). Central inversion changes its sign. Define its first offset moment
\[
 M_m=\sum_V b_V\sum_{v\in V}v .
\]
Transverse reflections force \(M_m\) to be parallel to \(e_1\). Choose one centrally symmetric degree-\(m\) stencil \(Q^{(m)}\), for example the four transverse neighbors at degree four and all six neighbors at degree six; Wick-order its spin product to obtain \(Q_x^{(m)}\). Set
\[
 \widetilde B_x^{(m)}
 = B_x^{(m)} + \frac{M_m\cdot e_1}{2m}
                   \left(Q_{x-e_1}^{(m)}-Q_{x+e_1}^{(m)}\right).
\]
The added term is an exact lattice divergence and is subtracted from the old flux divergence. The new defect is still odd under central inversion and its first offset moment is now zero. These coefficients do not depend on the magnetic probes or the scale.

## A uniform mixed-response estimate

Let \(F_i=X_a(f_i)\) be fixed smooth compact magnetic probes as in the normalized contact. In the cumulant expansion of \(\mathbb E[\widetilde B_x^{(m)}\prod_i F_i]\), consider the sector where every cumulant block containing a local slot has **exactly one** local slot. A local slot must then be joined with a nonempty subset of external indices. The blocks involving only external indices can be arbitrary.

For each of the \(m\) disjoint nonempty external index groups \(I_j\) define
\[
 H_j(x+v)=\kappa\!\left(\sigma_{x+v}, (F_i)_{i\in I_j}\right).
\]
On \(x\) in a fixed macroscopic compact set and \(|v|\) bounded, \(H_j\) has a smooth extension in the microscopic offset \(v\): move \(x+v\) to \(x\) by translating all external sources in the block, then use \(f_i(a y+a v)\) for real \(v\). Up to order three, its \(k\)-th derivatives are bounded by
\[
 C a^k u_R,\qquad u_R=\sqrt{\chi_R/R^3}.
\]
For clarity, every fixed even Ising moment is bounded above by the sum of pairings of its two-point functions, including coincident sites. In a finite graph the recursive bound pairing the first site follows by taking the union of an all-source current with an independent sourceless current. The component of the first source contains another source; sum the connection indicators over the possible partners, and apply switching to each pair. The bound extends to the infinite free state. Use that bound on each moment in the cumulant formula, taking absolute values of signed source weights. In each nonzero moment block containing the sole local spin it must pair with some external leg; this costs \(C\chi_R/A_R=C u_R\). Each other pair of external legs costs \(O(1)\), and differentiating any source gives a factor \(a\). The bound on one local-to-external sum uses \(\chi_{CR}\lesssim_C\chi_R\): box magnetization Cauchy–Schwarz bounds the two-point mass of any translated box of side proportional to \(R\) by \(C\chi_R\), since the overlap weights on an inner difference box are bounded below by \(cR^3\) and the untranslated larger difference box can be taken inside radius \(R\). Covering a fixed macroscopic compact set needs only finitely many such boxes. The same pair bound gives uniform bounds on the entirely external blocks.

For a fixed set of external groups, sum over the \(m!\) bijections from local slots to those groups. The resulting product of \(H_j\)'s is symmetric in the \(m\) offsets. Taylor-expand it at all offsets zero. The constant and quadratic terms cancel by central inversion. By permutation symmetry the linear term depends only on the sum of the offsets, so it cancels by the corrected first moment. The remainder is bounded by \(C a^3 u_R^m\). Thus, for any fixed smooth \(h\), all singly attached blocks together contribute at most
\[
 C R^4 a^3 u_R^m
 = C R(\chi_R/R^3)^{m/2}
 \le
 \begin{cases}
 C R^{-1}, & m=4,\\
 C R^{-2}, & m=6 .
 \end{cases}
\]
The last step uses the original infrared upper bound \(\chi_R\lesssim R^2\), as in the [nonsummable tangent estimate](nonsummable-tangent.md). This estimate holds even for overlapping smooth probes; it does not assume a Gaussian tangent.

## Remaining estimate

It now suffices to estimate the **signed sum** at Ward normalization of partitions with at least one cumulant block containing two or more local spins and at least one magnetic probe. Such a block has total degree at least four. Already for two magnetic probes there are two kinds: both enter one cumulant with all local slots, or enter separate cumulants with an odd number of local slots in each and at least one group of three or more. For \(m=4\), these are the \((4+2)\) connected cumulant and the \((3+1)\times(1+1)\) partitions. Translation of the external sources alone does not control their relative microscopic coordinates. The estimate above eliminates the entire singly attached sector at the original normalization; the multi-local sector still needs an original-law estimate.
