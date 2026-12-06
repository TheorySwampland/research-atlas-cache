# Scale ceiling for the reflected-plaquette variance mechanism

The positive variance term in the [reflected-plaquette sign test](reflected-plaquette-conditional-variance.md) is bounded by \(C\chi_R/R^4\) per plaquette for fixed smooth buffered probes. In a single diagonal layer it therefore cannot, on the sub-Coulomb branch, certify a finite signal at the bounded strain of the compact score. The genuine unprojected mixed response is not bounded by this variance alone. Its two cross-Wick terms cancel to a still smaller order by the common center of the two diagonals.

## Uniform conditional bound and the extra derivative

Write \(Y=X_R(f)\) for a fixed smooth test on one side of the diagonal plane in a compact physical window. Let \(A_R^2=R^3\chi_R\), and use the finite symmetric free exhaustion in the sign test. For a nonnegative smooth test \(f\), conditional FKG and [Ding, Song and Sun, Corollary 1.3](https://arxiv.org/pdf/2107.09243#page=2) give
\[
 0\le c_f(\eta)=\operatorname{Cov}(\sigma_B,Y\mid\eta)
 \le C_f\chi_R/A_R.
\]
The conditional half graph has ferromagnetic original edges and possibly mixed-sign fields induced by the fixed plane. The cited inequality compares its connected two-point to the zero-field half-graph two-point, and Griffiths monotonicity bounds the latter by the original full-graph row sum. The constants are uniform over boundary configurations, finite volume, and \(B\) in a fixed physical patch.

Conditional reflection gives the exact mean \(\mathbb E c_f=\mathbb E[(\sigma_B-\sigma_C)Y]\). At each fixed \(R\) take the box sufficiently large so that this correlator is as close as required to the infinite-volume free one on the finite set of plaquettes and probes under consideration. In that limit, translate the \(B,C\) terms to a common anchor and move their difference onto the smooth probe. Since \(B-C\) is a bounded lattice vector, this gains \(R^{-1}\):
\[
 0\le\mathbb E c_f\le C_f\chi_R/(R A_R).
\]
The finite box can be chosen with the same bound after increasing the constant, without asking for a quantitative exhaustion rate or conditional independence given an infinite plane. Thus
\[
 \operatorname{Var}(c_f)\le\mathbb E c_f^2
       \le \|c_f\|_\infty\mathbb E c_f
       \le C_f\chi_R/R^4 .
 \tag{1}
\]
For a signed test use a fixed smooth buffered envelope \(h\ge|f|\), since conditional FKG gives \(|c_f|\le c_h\) pointwise and the bound applies to \(h\). Subtracting a linear plane predictor does not change \(c_f\).

Consequently the previous sufficient test via \(\operatorname{Var}(c_f)\) minus prediction errors needs \(\varepsilon=O(\chi_R/R^4)\) with a favorable constant, at most \(O(R^{-2})\) by the infrared susceptibility bound. A fixed positive nonlinear prediction error for that probe would rule out this sufficient route. The known coordinate-plane results do not establish such an error on the diagonal plane. More strongly, on \(\chi_R/R^2\to0\), summing (1) over \(O(R^2)\) plaquettes with bounded weights on one diagonal layer gives \(o(1)\). This refers to bounded compact-score strain weights, not a sharp planar insertion with weight \(R\), nor a sum over \(O(R)\) diagonal layers. It is a ceiling on this variance mechanism, not an upper bound on the signed plaquette difference.

## Strictly buffered formula and a sharper Wick remainder

Keep \(Y,\theta Y\) with no plane subtraction. Let \(m=\mathbb E[Y\mid\eta]\), \(b=\mathbb E[\sigma_B\mid\eta]\), \(d=\sigma_A\sigma_D\) and \(c=c_f\). The crossing pair is \(B,C=\theta B\), and \(A,D\) are fixed. For \(u=\mathbb E[\sigma_BY],\ v=\mathbb E[\sigma_CY]\) and \(a_A,a_D=\mathbb E[\sigma_{A,D}Y]\), the exact cumulant contrast is
\[
 \kappa_4(\sigma_B,\sigma_C,Y,\theta Y)-\kappa_4(\sigma_A,\sigma_D,Y,\theta Y)
 = \mathbb E[c^2+2cbm]+\operatorname{Cov}(b^2-d,m^2)
             -(u^2+v^2-2a_Aa_D).
 \tag{2}
\]
The conditional crossing product is \((c+bm)^2\); the in-plane product is \(dm^2\). Subtract the internal contraction by centering and then subtract the two cross-pairings for each diagonal. There is no change of law and each source stays at positive physical distance from the plaquette.

The whole bracket of cross-pairings is \(O(\chi_R/R^5)\), not merely \(O(\chi_R/R^3)\). Indeed the spin-to-probe correlator in infinite volume extends smoothly as \((\chi_R/A_R)U_a(z)\) with \(U_a\) and its first two derivatives bounded in the window: extend by placing the smooth test at continuously translated arguments in the lattice convolution. The \(B,C\) and \(A,D\) pairs are both symmetric about the *same* plaquette midpoint. The expansions of \(U_a(B)^2+U_a(C)^2\) and \(2U_a(A)U_a(D)\) agree through first order, leaving \(O(a^2)\) before restoring \((\chi_R/A_R)^2\). At fixed \(R\) choose the finite symmetric box with errors in those four correlators smaller than \(a^2\chi_R/A_R\) uniformly over the finite patch; cubic or translation symmetry of the finite box is not needed for this step. For bounded weights on \(O(R^2)\) plaquettes the Wick bracket is therefore \(O(\chi_R/R^3)\). The strictly buffered calculation still has the signed terms \(2\mathbb E[cbm]\) and \(\operatorname{Cov}(b^2-d,m^2)\); no sign or scale bound sufficient for the Ward limit is claimed for their sum. The equal-center cancellation prevents treating a first-order difference of two ordinary correlators as evidence for such a sign.
