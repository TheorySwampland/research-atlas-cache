# A subgraph path localizes the precision transport error to collar ports

The straight interpolation between the two rewires includes both added and removed couplings, so its intermediate covariances need not be bounded by either endpoint. There is another path with the same **signed** endpoint formula and the same small bare term: go through the common deleted graph. This gives a bound for the transport error requiring only weighted traces at the changed edges, rather than smallness of the inverse-covariance transport as an operator on all probes.

## Common deletion and original-model domination

Use a finite host and the two inverse cubical rewire interaction matrices \(J_+,J_-\). Define \(J_\cap(x,y)=\min(J_+(x,y),J_-(x,y))\) and \(D_\pm=J_\pm-J_\cap\). Both \(D_\pm\) are entrywise nonnegative and supported on \(O(R^2)\) collar edges. Use the increasing branches \(J_{t,\pm}=J_\cap+tD_\pm\). Let \(G_{t,\pm}\) be the covariance and \(K_{t,\pm}=G_{t,\pm}^{-1}\). All are zero-field ferromagnets of bounded total incident coupling, so the independent-set argument still gives the raw bound on \(K_{t,\pm}\). GKS gives the simultaneous entrywise bounds
\[
 0\le G_{\cap}\le G_{t,\pm}\le G_\pm .
\]
The last kernel is just the original critical covariance with its indices permuted. In particular fixed-factor collar row sums and the positive convolution bounds against the absolute value of a buffered smooth probe hold uniformly **through the entire middle path**. No estimate of a perturbed infinite-volume exponent is required.

On each branch \(K'_t=-D_\pm-K_t U_t K_t\), with \(U_t\) the signed connected four-spin insertion defined as in the [original precision transport](closed-collar-precision-transport.md), now with \(D_\pm\ge0\). For common original images \(v=G_0 f,\ w=G_0g\), integrate and subtract. The \(K_\cap\) boundary cancels and so does the common deleted interaction:
\[
 -v^{\mathsf T}(K_+-K_-)w
   =v^{\mathsf T}(J_+-J_-)w
      +\sum_{\pm}\pm\int_0^1 (K_{t,\pm}v)^{\mathsf T}U_{t,\pm}(K_{t,\pm}w)\,dt .
\]
The bare term still has two original magnetic gradients by degree equality, even though neither \(D_\pm\) separately has zero row sum. The [Fourier endpoint estimate](closed-collar-precision-frequency.md) is unchanged, since only the interpolating paths changed.

## A port budget for the middle transport

On one branch suppress the sign index. The Lebowitz inequality gives \(U_t(i,j)\le0\), while GKS gives \(G_t'(i,j)\ge0\). Hence
\[
 0\le -U_t(i,j) \le (G_t D G_t)(i,j)
                         \le (G_{\rm end} D G_{\rm end})(i,j).
\]
The order here is entrywise, not positive-semidefinite order, and is used only after taking absolute values of the probe coefficients. Let \(r_f=(K_tG_0-I)f\) and \(r_g=(K_tG_0-I)g\). For each endpoint \(x\) of a changed edge set
\[
 m_f(x)=(G_t|f|)_x,\qquad
 e_f(x)=(G_t|r_f|)_x
\]
and likewise for \(g\). Expanding around the original probes gives the pointwise-in-\(t\) error bound
\[
 \left|(f+r_f)^{\mathsf T} U_t(g+r_g)-f^{\mathsf T} U_tg\right|
 \le e_f^{\mathsf T}D m_g+m_f^{\mathsf T}D e_g+e_f^{\mathsf T}D e_g.
\]
The matrix on the right has entrywise nonnegative coefficients and lives only at the changed edges. In particular \(m_f,m_g\le C\chi_R/A_R\) there. Writing \(H_R\) for the port set and \(M_R=\chi_R/A_R\), a sufficient, uniform-in-host condition to remove the transported probes in the signed Ward integral is
\[
 R\sum_{\pm}\int_0^1
 \left[M_R\sum_{x\in H_R}(e_f(x)+e_g(x))
             +\|e_f|_{H_R}\|_2\|e_g|_{H_R}\|_2\right]dt=o(1).
\]
The parenthesized bound uses the uniformly bounded weighted degree of \(D_\pm\). No global small norm of \(K_tG_0-I\) is required. Only the residual \((G_0-G_t)f=G_t r_f\) drives this budget. It is **not** enough to bound \(|G_t r_f|\) at the ports: the sufficient budget involves \(G_t|r_f|\), so signed cancellation between coordinates of the inverse image would have to be used inside the connected form, not by silently interchanging these two absolute values. This distinguishes an inverse-transport positivity problem from covariance comparison, which the common-deletion path handles exactly.

If that budget (or a genuinely signed replacement) is paid, a second task remains: compare the connected insertions on the two untransported deletion branches to a single local observable in the original law. Positivity of the branchwise envelopes does not establish that step.
