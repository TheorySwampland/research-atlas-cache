# Cubic onset of connected precision across a weak seam

The connected cross precision on the [periodic double cap](closed-collar-periodic-pin-cancellation.md) starts at third order in the unshifted seam strength. Its first coefficient is a product of the connected four-spin functions of the two **decoupled** slabs, not a product of their two-point functions. For equal reflected slabs the coefficient of the excess over the bare cross precision has a definite sign for every signed probe. This is a statement at the decoupled end of the path.

## Expand the covariance before amputating

Write \(s\) and \(z\) for the two vectors of spins at zero seam strength, \(A=\mathbb E ss^{\mathsf T}\) and \(C=\mathbb E zz^{\mathsf T}\) for their positive definite covariances, and add \(tH=t s^{\mathsf T}Bz\) to the exponent. Here \(B\) is the matrix of available cap bonds with their full positive weights. Everything below is at fixed finite volume. Spin flip on just one slab takes \(t\) to \(-t\), so the same-side blocks of \(G_t\) are even and the cross block is odd. Let \(U\) and \(V\) denote the fourth cumulant tensors in the two independent Gibbs states. Define
\[
 \begin{aligned}
 E_{ab}&=\tfrac12\sum_{ij}U_{abij}(BCB^{\mathsf T})_{ij},&
 F_{ab}&=\tfrac12\sum_{ij}V_{abij}(B^{\mathsf T}AB)_{ij},\\
 T_{uv}&=\sum_{ijk,\ell mn}
       U_{uijk} B_{i\ell}B_{jm}B_{kn} V_{v\ell mn}.
 \end{aligned}
\]
The second-order same-side coefficients are \(A_2=ABCB^{\mathsf T}A+E\) and \(C_2=CB^{\mathsf T}ABC+F\). The third-order cross coefficient is
\[
 G^{UL}_3=ABCB^{\mathsf T}ABC+EBC+ABF+T/6.
\]
Indeed \(\langle s_u z_v H^3\rangle/6\) is a contraction of the two four-spin functions. In the Wick–Wick part, three choices match the bond incident to \(s_u\) with the one incident to \(z_v\); they are removed by the partition-function coefficient \(\langle s_u z_v H\rangle\langle H^2\rangle/2\). The other six give the chain term. With a cumulant on one side, the three Wick pairings on the other side give its \(EBC\) or \(ABF\) term. Using the two cumulants gives \(T/6\). The second-order same-side formulas follow in the same way from the centered expectation of \(H^2/2\).

Now solve \(K_tG_t=I\) order by order. The linear cross coefficient is \(-B\). The quadratic upper same-side precision coefficient is \(A^{-1}(ABCB^{\mathsf T}A-A_2)A^{-1}=-A^{-1}EA^{-1}\), with an analogous identity below. At third order in the upper-right block, the chain and both single-slab cumulants cancel:
\[
 K_t^{UL}=-t B-t^3 A^{-1}T C^{-1}/6+O(t^5).
\]
The finite-volume remainder need not be uniform in \(R\). In particular the coefficient calculation is not a bound on the path through \(t=1\).

## Definite sign and separated contact terms for reflected alignment

Take the two slab widths equal, use reflected coordinates in the second slab, and choose matching cap bonds. Then \(A=C,\ U=V,\ B_{ij}=\lambda_i\delta_{ij}\), where \(\lambda_i=0\) off the two boundary planes. For any three port indices write \(u_{ijk}=(U_{aijk})_a\) and \(w_{ijk}=A^{-1}u_{ijk}\). The coefficient of \(-K_t^{UL}-tB\) is exactly the positive semidefinite sum
\[
 \frac16\sum_{i,j,k}\lambda_i\lambda_j\lambda_k\,
                 w_{ijk}w_{ijk}^{\mathsf T}.
\]
This is a quadratic-form statement for signed tests, unlike the general entrywise cumulant inequalities. Repeated indices can be removed explicitly. Since \(s_i^2=1\), \(u_{iii}=-2Ae_i\) and \(u_{iij}=-2A_{ij}Ae_i\). Thus the coefficient consists of the diagonal matrix
\[
 \operatorname{diag}_i\left(\frac23\lambda_i^3+
              2\lambda_i^2\sum_{j\ne i}\lambda_j A_{ij}^2\right)
\]
plus the positive Gram sum over three distinct ports. The first diagonal term is precisely the cubic precision already present for independent matched spin pairs. The second is fixed by ordinary correlations inside a single slab. Only the last sum requires genuine four-point data at three distinct ports, and it remains positive after these local terms are subtracted.

For the sheared comparison the entire cross block is multiplied by the tangential difference \(2i\sin k_1\). The positivity proved here is for the **unsheared coefficient before that factor**, or after removing that known factor on a nonzero Fourier mode. It gives a computable sign and contact subtraction at the weak end of the Ward path. Higher orders may accumulate at criticality; this argument does not justify extending the sign or the locality to finite seam strength, and it does not remove the Euclidean fold problem.
