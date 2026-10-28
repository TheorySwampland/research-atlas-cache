# Dominant-color excess continuation: absolute block proximity

Date: 2026-10-28. This continues the same attempt after the concurrently published numbered batch 018 and threshold-rigidity continuation at `68c46c859f978c32ebf29d53eb9fc8c46e827061`. Their global classical minimum, reports, proofs and source records are preserved unchanged. Publication is under a named continuation rather than overwriting the occupied batch number.

**The original all-rank unbounded positive point-spectrum assertion remains unresolved.** The new result closes an amplification gap in the classical geometry: closeness of normalized colors alone did not control their error after multiplication by a diverging outer radius. The new excess identity does.

## A positive decomposition of the actual quartic defect

The [new proof](../work/su3-dominant-color-defect.md) diagonalizes the full spatial position covariance, writing X_i=sqrt(q_i)B_i, with trace-orthonormal color matrices, q_1>=...>=q_8>=0 and r=sum_(i>1)q_i. Set C_i=B_i^2-I_3/3 and let Phi be the established orientation-independent scalar potential lower bound.

In the dominant region q_1>=r, the **exact original SU(3) quartic potential** satisfies

\[
\boxed{V_B-\Phi(q)=
\frac{q_1-r}{2}\sum_{i>1}q_i\|[B_1,B_i]\|^2+
\frac32\left\|\sum_{i>1}q_i(C_i+C_1)\right\|^2.}
\]

Both terms are nonnegative. This is an algebraic equality derived from Cayley--Hamilton, not a Born--Oppenheimer approximation, a selected fast-mode compression or a sign inferred from a frozen determinant.

For the three- and four-equal-angular rays, let delta be the actual classical energy above the sharp breakup value. In the explicit small-excess regime of the existing rigidity theorem, every nonnegative slack in its kinetic/potential comparison is charged to delta. The new identity therefore gives

\[
\boxed{\frac{q_1}{2}\sum_{i>1}q_i\|[B_1,B_i]\|^2\le2\delta.}
\]

The right side is the **excess energy**, replacing the entire energy in the prior normalized-color estimate. All eight covariance directions and the previously discarded potential rows are included.

## The full position error now tends to zero

Let m=3 or4, k=m-1, and q_*=[J^2/(2(k-1))]^(1/3). Under the precisely recorded small-excess assumptions, the full physical position tuple admits a single SU(2)+1 block approximation satisfying

\[
\boxed{\|X-\widetilde X\|_{HS}^2\le40\,\delta/q_*.}
\]

This norm includes all original spatial rows. It is not merely an error in a normalized color frame. The construction replaces the dominant color by its nearby repeated-eigenvalue generator, projects the k internal colors into its embedded su(2), and controls every remaining covariance row. The factor q_1 from the diverging leading position is paid by the improved commutator defect, so it no longer destroys convergence at fixed J as delta decreases to zero.

The full actual momentum also obeys

\[
\|P-P_{\min}\|^2\le2\delta,
\]

where P_min is the minimum-norm solution of the exact angular constraint at the actual X. This auxiliary P_min is not assumed to preserve Gauss law, and no stability estimate under replacing X by the approximate block tuple is claimed.

Together with the existing outer lower scale sqrt(q_1)>=J/(2 sqrt(delta)), this gives two separated scales. A classical excess O(J^gamma), gamma<4/3, forces outer separation at least of order J^(1-gamma/2), while the absolute block-normal error is at most of order J^(gamma/2-1/3). Relative to the internal J^(1/3) scale it tends to zero. This is a rigorous classical budget statement, not an assumed quantum energy correction.

## Scope and next dynamics

The result strengthens the already established threshold rigidity rather than re-publishing the global minimum. It provides an excess-controlled positive potential suitable for further full-operator localization and an absolute configuration-space approximation that the previous total-energy estimate could not provide.

It does **not** yet control derivatives of the configuration-dependent color frame, the physical measure and Berry connection, a quantum channel-map graph norm, or the reinjection of all complementary fast states. The sign of the subleading quantum binding correction remains unknown. No actual positive eigenstate, all-rank point-spectrum conclusion or quantum exclusion interval is obtained.

The proof is analytic, with necessary internal checks of the exact positive identity, the full eight-direction error budget, scale covariance and the distinction between an auxiliary least-squares momentum and a gauge-admissible trial. No new physical or toy spectral example, quantum diagonalization, research script, independent audit or formal verification was performed for this continuation. Previously created exploratory draft blobs were not published over concurrent files.

Provenance is in [source-dominant-color-excess.json](../input/source-dominant-color-excess.json). Only this attempt is modified. Publication uses a leased fast-forward update of main; no temporary branch is created and no branch deletion is claimed.
