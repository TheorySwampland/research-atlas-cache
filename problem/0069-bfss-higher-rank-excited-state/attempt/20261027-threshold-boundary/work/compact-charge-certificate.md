# A compact charge-residual certificate with two-sided truncation bounds

Date: 2026-10-28. Cache batch: 007. Status: analytic certification theorem for the original physical charge. No actual BFSS finite matrix or point-spectrum inequality is evaluated. The original higher-rank question remains unresolved.

## What changes from batch 006

The previous [Hamiltonian residual construction](hermite-full-residual.md) is exact with four extra Hermite output shells and converges at each fixed nonreal spectral parameter. It does not give a quantitative high-occupation lower enclosure, and small real-axis residuals alone allow escape along continuous-spectrum valleys.

This note uses the original first-order supercharge Q, with Q^2=H_N, and the explicit occupation commutator proved in [charge localization](charge-occupation-localization.md). It adds an oscillator-form penalty to the *residual objective*, not to the BFSS Hamiltonian. The result is a rigorous lower as well as upper enclosure by finite physical matrices. A bounded penalty-normalized branch, rather than an isolated finite-matrix level, is the condition that forces a true BFSS atom.

Rectangular finite sections and a posteriori full residuals are established methods; see Colbrook, [Computing Spectral Measures and Spectral Types](https://doi.org/10.1007/s00220-021-04072-4), Theorem 2.1. Compactness and the min--max principle used below are also standard. The specific new deduction here is the explicit BFSS charge occupation-localization estimate, its two-sided enclosure with no unknown high-occupation operator remainder, and its precise connection to finite-moment physical eigenstates. No claim of a new universal spectral algorithm is made.

## Closed residual form and complete physical matrix

Fix N>=2, d=N^2-1 and D=9d. Use the same complete physical projections P_m and oscillator

\[
\mathcal O=2\mathcal N+D+1
\]

as the companion note. For a real charge energy a and a positive penalty parameter \(\tau\), define the form

\[
\mathfrak f_{a,\tau}[u]=\|(Q-a)u\|^2+
\tau\|\mathcal O^{1/2}u\|^2,
\quad
\mathcal D=D(Q)\cap D(\mathcal O^{1/2}).
\tag{1}
\]

It is densely defined and closed: its graph norm is equivalent, at fixed a and tau, to the sum of the two closed graph/form norms. The inclusion of \(\mathcal D\) with that norm into the physical Hilbert space is compact, because the oscillator has compact resolvent and the Clifford fiber is finite dimensional. Thus the associated operator has compact resolvent. Denote its min--max eigenvalues by

\[
0<\lambda_1(a,\tau)\le\lambda_2(a,\tau)\le\cdots.
\tag{2}
\]

In particular \(\lambda_1\ge\tau(D+1)\). These are eigenvalues of the auxiliary residual form, not energies of H_N.

Let U_m be an orthonormal frame of the entire physical range of P_m. The exact two-shell charge matrix and penalized matrix are

\[
\mathsf R_m(a)=U_{m+2}^*(Q-a)U_m,
\qquad
\mathsf F_m(a,\tau)=\mathsf R_m(a)^*\mathsf R_m(a)
+\tau U_m^*\mathcal O U_m.
\tag{3}
\]

Because \((1-P_{m+2})QP_m=0\), for every coefficient vector y,

\[
\langle y,\mathsf F_my\rangle=\mathfrak f_{a,\tau}[U_my].
\tag{4}
\]

There is no omitted output row, physical boundary defect, or eliminated Clifford branch in (4). The equality is a quadratic-form residual identity; it does not assert that a two-shell matrix computes the full Hamiltonian residual. Write \(\lambda_{m,k}\) for the ordered eigenvalues of \(\mathsf F_m\), and set them to infinity beyond its dimension.

The union of these finite physical spaces is a form core for (1). To verify simultaneous density, first multiply a vector in \(\mathcal D\) by compact radial spatial cutoffs. The constant kinetic symbol bounds the charge commutator by the cutoff gradient; the quadratic multiplier commutes with the cutoff. Both the charge graph and oscillator form norms converge. Local ellipticity gives H^1 regularity on compact sets, so mollification and a slightly larger cutoff give smooth compactly supported approximants in both norms. Compact gauge averaging preserves the approximation and the physical condition. Finally the Hermite expansion of a compactly supported smooth vector converges in every fixed oscillator graph norm. Since Q is a polynomial differential operator of degree at most two, its norm is controlled by one full oscillator graph norm, so the Hermite approximants also converge in (1).

It follows by the min--max principle that, at each fixed a,tau and k,

\[
\lambda_{m,k}(a,\tau)\downarrow\lambda_k(a,\tau).
\tag{5}
\]

This alone is only an upper approximation. The next estimate supplies the missing certified lower side.

## Explicit two-sided enclosure

For an integer n>=2 set

\[
L_n=2n+D-3,\quad L_n^+=2n+D+3,\quad
A_N=512\pi^2(D+1)^2,\quad
x_n=\frac{A_N}{\tau L_n},\quad C_n=(1+\sqrt{x_n})^2.
\tag{6}
\]

Then for every real a, tau>0, and k>=1,

\[
\boxed{
\frac{\min\{\lambda_{2n,k}(a,\tau),\ \tau L_n^+\}}{C_n}
\le\lambda_k(a,\tau)\le\lambda_{2n,k}(a,\tau).
}
\tag{7}
\]

For a finite upper eigenvalue the right inequality is ordinary variational inclusion. All constants on the left are explicit in rank, penalty and cutoff. They do not contain the inherited eigenstate moment C_M, a limiting-absorption constant, an unknown exterior inverse, or an unspecified norm of a discarded block.

### Proof of the lower side

Take the exact occupation partition \(\chi_n^2+\xi_n^2=1\) from the companion note. The oscillator commutes with both factors, and its form therefore splits exactly. For any delta>0, use

\[
(Q-a)fu=f(Q-a)u+[Q,f]u,
\qquad f=\chi_n,\xi_n,
\]

and the inequality \(\|v+w\|^2\le(1+\delta)\|v\|^2+(1+\delta^{-1})\|w\|^2\). The full commutator estimate gives

\[
\begin{split}
\mathfrak f[\chi_nu]+\mathfrak f[\xi_nu]
&\le(1+\delta)\|(Q-a)u\|^2
+\left(\tau+(1+\delta^{-1})\frac{A_N}{L_n}\right)
\|\mathcal O^{1/2}u\|^2\\
&\le\bigl[1+\delta+(1+\delta^{-1})x_n\bigr]\mathfrak f[u].
\end{split}
\tag{8}
\]

No scalar IMS cancellation for noncommuting occupation cutoffs is assumed. The inequality retains the complete commutator instead. Set delta=\(\sqrt{x_n}\); the bracket becomes C_n.

The low part \(\chi_nu\) belongs to P_{2n}. The high part is supported on grades at least n+1, so

\[
\mathfrak f[\xi_nu]\ge\tau L_n^+\|\xi_nu\|^2.
\tag{9}
\]

For k=1 combine (8), (9), the low finite minimum and \(\|\chi_nu\|^2+\|\xi_nu\|^2=\|u\|^2\). For general k no simultaneous diagonalization is needed. Impose the at most k-1 linear constraints that \(\chi_nu\) be orthogonal to the first k-1 low eigenvectors. On this subspace,

\[
\mathfrak f[\chi_nu]\ge\lambda_{2n,k}\|\chi_nu\|^2.
\]

The max--min characterization proves (7). If k exceeds the low-space dimension, impose orthogonality to that entire space; then \(\chi_nu=0\), and (9) gives the stated infinity convention. Closure extends the calculation from the physical Hermite core to \(\mathcal D\).

At fixed tau, the denominator C_n tends to one and the high threshold \(\tau L_n^+\) tends to infinity. Together with (5), both sides of (7) converge to the same value. Thus the enclosure is a stopping criterion based on its actual finite gap, not merely a limiting assertion. It gives no inexpensive cutoff bound when tau is extremely small. In particular n*tau must be large to make this displayed localization factor close to one; a joint small-tau truncation cannot be treated as uniform for free.

## Certified arithmetic and charge-energy coverage

Suppose a computed rectangular matrix obeys \(\|\widehat{\mathsf R}-\mathsf R\|\le\epsilon_R\), and errors in forming its Gram, penalty and orthonormal frame contribute a certified bound \(\epsilon_0\). Then a sufficient full finite-matrix error is

\[
\|\widehat{\mathsf F}-\mathsf F\|
\le2\|\widehat{\mathsf R}\|\epsilon_R+\epsilon_R^2+\epsilon_0.
\tag{10}
\]

Any certified eigenvalue lower and upper enclosures of the true finite matrix may be inserted in the corresponding sides of (7). Gauge projection and frame normalization errors must be included, not declared zero for a rounded basis. The high-occupation part has already been paid analytically by (8)--(9).

The square roots of the min--max values obey

\[
\boxed{\big|\sqrt{\lambda_k(a,\tau)}-
\sqrt{\lambda_k(b,\tau)}\big|\le|a-b|,}
\tag{11}
\]

and the same holds for finite \(\lambda_{m,k}\). Indeed view (1) as the squared norm of the stacked map \(u\mapsto((Q-a)u,\sqrt\tau\mathcal O^{1/2}u)\). Changing a to b changes that map by norm |a-b| on a unit vector. Apply the min--max principle before and after interchanging a and b.

For example, not as a numerical test, let charge intervals of radius h_j centered at a_j cover a compact target interval J. If (7) and (10) give lower bounds b_j for \(\lambda_1(a_j,\tau)\), then

\[
\inf_{a\in J}\sqrt{\lambda_1(a,\tau)}
\ge\min_j\bigl(\sqrt{b_j}-h_j\bigr)_+.
\tag{12}
\]

This is a rigorous continuous-energy covering rule; an unchecked finite energy grid is not a substitute for it. No grid or matrix has been evaluated in this batch.

## A precise atom-persistence criterion

Define, with the empty minimum interpreted as infinity,

\[
\kappa_Q(a)=\inf\{\langle u,\mathcal O u\rangle:
\|u\|=1,\ Qu=au,\ u\in D(\mathcal O^{1/2})\}.
\tag{13}
\]

Then

\[
\boxed{\lim_{\tau\downarrow0}\frac{\lambda_1(a,\tau)}{\tau}
=\kappa_Q(a).}
\tag{14}
\]

The limit is monotone nondecreasing as tau decreases, since its variational form is \(\|(Q-a)u\|^2/\tau+\langle\mathcal O\rangle_u\). An exact finite-moment charge eigenvector gives the upper bound by its oscillator moment. Conversely, suppose the limit is finite. For a sequence tau_j decreasing to zero choose normalized form minimizers u_j. Their oscillator forms are uniformly bounded and their charge residuals tend to zero. Compactness of the oscillator form ball yields a subsequence converging strongly in Hilbert norm to a unit vector u. Since \(Qu_j=au_j+o(1)\), closedness of Q gives Qu=au. Weak lower semicontinuity gives its oscillator moment no larger than the limit. This proves (14), including attainment of the finite minimum in (13).

For a>0 the limit vector belongs to D(Q^2), because Qu=au belongs to D(Q), and consequently

\[
H_Nu=a^2u.
\tag{15}
\]

This is a genuine physical eigenvalue, not an eigenvalue of a penalized Hamiltonian. The compactness condition is what excludes escaping continuum approximants.

A useful sufficient version uses only exact finite physical trial data. Suppose

\[
\tau_j\downarrow0,\quad a_j\to a>0,\quad
\lambda_{m_j,1}(a_j,\tau_j)\le K\tau_j
\quad\text{for a fixed finite K and all j}.
\tag{16}
\]

The corresponding full finite trial vectors have oscillator moment at most K and squared full charge residual at most K*tau_j. The same compactness proof gives an actual eigenvalue a^2. Equation (16) does not require any inherited moment theorem for existing eigenvectors. It does require a proved infinite sequence with a uniform K; finitely many small residuals or finite penalty levels do not prove it. Neither such a sequence nor its limiting energy is constructed here.

The statement has a multiplicity version. If \(\lambda_{m_j,r}(a_j,\tau_j)\le K\tau_j\) for a fixed r, take r orthonormal low vectors. Each has the same moment and residual bound, and finitely many compact subsequences preserve all their inner products. Hence \(\dim\ker(Q-a)\ge r\). This does not presume that a finite cutoff preserves the full supersymmetry representation.

## Conditional complete-band exclusion and multiplicity

For SU(3), assume the inherited actual first-moment bound C_M from [the source zero-accumulation note](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-zero-accumulation.md), equation (3), with all parities and rotations retained. The companion Yukawa estimate gives the improved uniform oscillator budget

\[
K_M=2M+32\sqrt3\,C_M+C_M^2.
\tag{17}
\]

Every positive H_3 eigenspace in (0,M] contains a Q eigenvector at +sqrt(e) and at -sqrt(e); another supercharge interchanges the signs. Both satisfy (17). Thus a certificate

\[
\boxed{\inf_{a\in[\sqrt{E_-},\sqrt{E_+}]}
\lambda_1(a,\tau)>\tau K_M,
\quad0<E_-\le E_+\le M,}
\tag{18}
\]

excludes every physical eigenvalue in [E_-,E_+]. One sound finite sufficient test is obtained by requiring the right side of (12) to exceed \(\sqrt{\tau K_M}\), with true matrix lower enclosures in (7). Unknown physical atoms have not been removed from any projection.

There is also an eventual-detection property for absence under this known budget. If the compact target charge interval contains no eigenvalue of Q, then

\[
\inf_{a\in J}\lambda_1(a,\tau)/\tau\longrightarrow\infty.
\tag{19}
\]

Otherwise bounded minimizing ratios at tau_j tending to zero and a_j in J would produce, after taking a convergent subsequence of a_j and compact vectors, a charge eigenvalue in J. Therefore for sufficiently small fixed tau a strict margin in (18) exists. For that fixed tau, finite Hermite enclosures and a sufficiently fine finite charge mesh eventually certify it. This conclusion assumes availability of the full finite matrix bounds and an actual value of K_M. It supplies no practical complexity estimate and does not determine C_M.

At a fixed a>0 with a^2<=M, let r=dim ker(Q-a). The moment budget makes this dimension finite. The min--max argument gives

\[
\lambda_k(a,\tau)/\tau\le K_M\quad(k\le r),
\qquad
\lambda_{r+1}(a,\tau)/\tau\longrightarrow\infty.
\tag{20}
\]

For the latter claim, r+1 bounded low branches would give r+1 orthonormal charge eigenvectors by compactness. Hence for every fixed K'>K_M,

\[
\boxed{\dim\ker(H_3-a^2)
=2\lim_{\tau\downarrow0}
\#\{k:\lambda_k(a,\tau)\le\tau K'\}.}
\tag{21}
\]

The two charge-sign eigenspaces have equal dimensions. The full sixteen-charge Clifford algebra makes the right-hand half multiplicity a multiple of 128 when nonzero, and the full physical multiplicity a multiple of 256. No such divisibility is claimed at finite tau or finite Hermite cutoff. The threshold K' must refer to a valid whole-eigenspace budget; a guessed moment constant cannot certify (18) or (21).

## Completion boundary

The explicit enclosure (7), its cutoff error, and the sufficient persistence condition (16) do not use the source's qualitative higher-rank moment theorem. The complete-band absence test and multiplicity stabilization (17)--(21) do use that theorem and its presently unevaluated constant. An eigenvector with infinite oscillator form moment is not detected by a bounded ratio in (14); no general assertion excluding such vectors at every rank is made.

The new finite lower enclosure is not itself an evaluated inequality. No original BFSS spectral interval, moment constant, allowed threshold-flux block, core-tail amplitude, or higher-rank positive eigenvalue has been certified. This batch contains no additional numerical or illustrative example. The next substantive requirement is a genuine analytic bound on the actual matrices/penalty branch, or an effective whole-band moment budget, rather than another toy calculation.
