# A dimensionless curvature gap for general fixed data

## Theorem

Fix the [Atlas datum](source.md) \(D\) and \(K\ge1\). There exist \(a_0>0\) and \(\epsilon>0\), depending only on \(D,K\), such that for \(0<a=\alpha'<a_0\) every smooth normalized solution satisfying

\[
 K^{-1}\omega_0\le\omega\le K\omega_0,\qquad
 a\|R_\omega\|_{L^\infty(\omega)}\le\epsilon
\tag{1}
\]

equals the perturbative solution as a pair. There is no bound imposed on \(h\), and the allowed curvature in (1) grows like \(a^{-1}\). No simple-connectivity, irreducibility of the tangent holonomy, or tangent instanton assumption is used.

This is a **conditional result**. In particular, if the Atlas assertion fails along a sequence \(a_j\to0\) with uniform two-sided metric comparison, then after choosing nonperturbative solutions in that range one must have \(\liminf a_j\|R_{\omega_j}\|_\infty>0\). Without the comparison bounds this implication is not asserted.

## Setup

Use \(D_c=i\partial\bar\partial\), \(f=\|\Omega\|_\omega\), \(M=\|R_\omega\|_{L^\infty(\omega)}\), \(t=a(1+M)\). Constants \(C,c\) may depend on \(D,K\). All unmarked norms are for the fixed background. Write \((\omega_*,h_*)\) for the local branch, with
\[
 \|\omega_*-\omega_0\|_{C^2}+\|h_*-h_0\|_{C^2}\le Ca .
\tag{2}
\]
Only existence and this rate are needed from the local implicit function theorem. See [our local verification with the determinant-fixed target](local.md), following [Wu, Section 4](https://arxiv.org/abs/2607.15804). The curvature conventions and class are [fixed here](source.md). In particular \(H_0\omega=H_0\omega_*=\omega_0\).

For any two metrics \(k,\hat k\) on the same holomorphic bundle let \(P_k=\operatorname{Tr}R_k^2\) using their Chern curvatures (write \(F\) for the gauge bundle), and \(A_{k,\hat k}=\nabla_k^{1,0}-\nabla_{\hat k}^{1,0}\). In a holomorphic frame the Bianchi identity and \(\bar\partial A_{k,\hat k}=R_k-R_{\hat k}\) give the global formula
\[
 P_k-P_{\hat k}=\bar\partial Q_{k,\hat k},\qquad
 Q_{k,\hat k}=\operatorname{Tr}\left(A_{k,\hat k}\wedge (R_k+R_{\hat k})\right).
\tag{3}
\]
Thus \(\int(P_k-P_{\hat k})\wedge Z=\int Q_{k,\hat k}\wedge\bar\partial Z\) for a test \((1,1)\)-form \(Z\). This uses only the endpoint curvatures.

## First estimate

Take the reference \(\omega_0\) in [the relative estimate (1)](comparison.md). Put \(y_0=\|d\omega\|_2\). As \(f_0\omega_0\) is closed,
\[
 c y_0^2\le \int_X D_c\omega\wedge f\omega
 =a\int_X (P_g-P_h)\wedge f\omega
 \le a\int_X P_g\wedge f\omega .
\tag{4}
\]
The last sign follows from the pointwise HYM identity \(P_h\wedge\omega=|F_h|_{\omega,h}^2dV_g\) with the ordinary trace. Using (3) against \(f\omega\), comparison with \(g_0\) gives
\[
 c y_0^2\le Ca+Ca(1+M)\|A_{g,g_0}\|_2\|d(f\omega)\|_2
 \le Ca+Ct y_0^2 .
\]
Both estimates on the last line use [comparison](comparison.md), with \(b=0\). For \(t\) small this proves
\[
 \|\omega-\omega_0\|_{W^{1,2}}\le C\sqrt a,\qquad
 \|v\|_2\le C\sqrt a,\quad v=\omega-\omega_* .
\tag{5}
\]

## Removing the gauge metric from the hypotheses

Put \(B=h_*^{-1}h=e^s\). In this section \(s\) denotes the relative logarithm, with the determinant trivialization understood. This endomorphism is \(h_*\)-Hermitian and tracefree by pointwise determinant normalization. Set \(L=\|s\|_\infty\) in the \(h_*\)-norm. We show
\[
 L\le C,\qquad \|s\|_{W^{1,2}}+\|A_{h,h_*}\|_2\le C\|v\|_2 .
\tag{6}
\]

Let \(d\mu=f\,dV_g\) and \(\mathcal D\) be the Chern connection of \(h_*\). Since \(\Lambda_*F_{h_*}=0\), the contraction \(g^{i\bar j}(F_{h_*})_{i\bar j}\) is bounded by \(C|v|\). Subtract the two gauge curvatures, contract with \(g\), test against \(s\), and integrate by parts using \(\partial_{\bar j}(f\det(g)g^{i\bar j})=0\). This gives
\[
 \int_X g^{i\bar j}\operatorname{Tr}\big((\mathcal D_{\bar j}s) B^{-1}\mathcal D_i B\big)d\mu
 =-\int_X\operatorname{Tr}(s\,g^{i\bar j}(F_{h_*})_{i\bar j})d\mu
 \le C\|s\|_2\|v\|_2 .
\tag{7}
\]
In an \(h_*\)-unitary eigenbasis of \(s\), the left integrand is a sum of squared derivatives times
\(\int_0^1\exp(\tau(\lambda_j-\lambda_i))d\tau\ge c/(1+L)\) on matrix entries \(ij\). This follows by differentiating the exponential before evaluating in the eigenbasis. The Poincaré inequality for traceless Hermitian endomorphisms is uniform along (2). Indeed no nonzero parallel traceless endomorphism exists at \(h_0\) by simplicity, and the connections converge in \(C^0\). Since the \((0,1)\) derivative of \(s\) is the adjoint of its \((1,0)\) derivative, (7) implies
\[
 \|s\|_{W^{1,2}}\le C(1+L)\|v\|_2 .
\tag{8}
\]

For the supremum bound use \(w=\log(\operatorname{Tr}B/r)\), which is nonnegative by \(\det B=1\). Direct differentiation gives
\[
 \Delta_g\operatorname{Tr} B
 =g^{i\bar j}\operatorname{Tr}((\mathcal D_{\bar j}B)B^{-1}\mathcal D_i B)
 +\operatorname{Tr}(B\,g^{i\bar j}(F_{h_*})_{i\bar j}),
\]
with \(\Delta_g u=g^{i\bar j}\partial_i\partial_{\bar j}u\). The first term bounds \(|\partial\operatorname{Tr}B|_g^2/\operatorname{Tr}B\) by Cauchy–Schwarz. Therefore \(\Delta_g w\ge-C|v|\ge-C\). Here \(\Delta_g\) is a uniformly elliptic divergence operator for \(d\mu\), whose density is uniformly comparable with \(dV_0\). In particular
\(\|w\|_\infty\le C(1+\|w\|_2)\). To see the uniformity, test against \((1+w)^{p-1}\) for \(p\ge2\) and apply the fixed six-dimensional Sobolev inequality to \((1+w)^{p/2}\). The result
\(\|1+w\|_{3p/2}\le(Cp)^{1/p}\|1+w\|_p\) iterates from \(p=2\) with a finite product.

Since \(w\le |s|\) and \(|s|\le C_r(w+\log r)\) by tracefreeness, we obtain \(1+L\le C(1+\|s\|_2)\). Combining with (5) and (8) absorbs the unknown \(\|s\|_2\) for small \(a\). Then (8) and \(A_{h,h_*}=B^{-1}\mathcal D'B\) give (6). Rank one is immediate since \(s=0\).

## Gauge curvature and final absorption

We also need the dimensionless gauge curvature. Write \(S=g^{i\bar j}R_{i\bar j}\). Taking the trace of the [metric identity (5)](comparison.md), using \((\Lambda_g^2P)dV_g=2P\wedge\omega\) on \((2,2)\)-forms and the primitive decomposition of a unitary curvature, gives
\[
 |T_g|^2+a|F_h|^2=\tfrac12\operatorname{Tr}S
   +a(|R_g|^2-|S|^2)
 \le \tfrac32|R_g|+a|R_g|^2 .
\tag{9}
\]
Here \(|T_g|^2=\sum_{i<j,k}|T^k{}_{ij}|^2\) in a unitary frame and the norms in (9) are intrinsic. This step also appears in the [old gauge estimate](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/gauge-control.md). In particular \(a\|F_h\|_{L^\infty(g,h)}\le C\sqrt t\) when \(t\le1\). By (1), (2), and (6) we may use the fixed norms at a uniform cost.

Let \(y=\|dv\|_2\) and \(Z=f\omega-f_*\omega_*\). Applying [comparison](comparison.md) to \(g,g_*\), (6), and (3) to both bundles gives
\[
\begin{split}
 cy^2&\le\int_X D_cv\wedge Z\\
 &= a\int_X\big(Q_{g,g_*}-Q_{h,h_*}\big)\wedge\bar\partial Z\\
 &\le C\left(t\|A_{g,g_*}\|_2+\sqrt t\,\|A_{h,h_*}\|_2\right)y\\
 &\le C(t+\sqrt t)y^2 .
\end{split}
\tag{10}
\]
Choose \(\epsilon,a_0\) so that all preceding absorptions hold for \(t\le\epsilon+a_0\), including \(C(t+\sqrt t)<c\). Thus \(y=0\), comparison implies \(v=0\), and (6) implies \(h=h_*\). This proves the theorem. It compares to a solution at the very same coupling, so no \(O(a)\) error remains in the final step.

## Scope

The first estimate controls a solution relative to the Ricci-flat metric. The second comparison is needed even when (5) holds because \(W^{1,2}\) convergence in dimension six does not put the metrics in the implicit function theorem neighborhood. The proof never assumes ellipticity of the anomaly equation away from the local branch. It gives no upper bound on \(t\) or \(K\) for the set of all normalized solutions.
