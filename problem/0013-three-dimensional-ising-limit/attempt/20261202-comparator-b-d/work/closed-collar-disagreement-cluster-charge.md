# The actual odd kernel couples to a signed cluster charge

The free [finite-field bound](closed-collar-free-odd-field-transfer.md) loses tangential signs when summed. For the same conditional odd law there is an exact random-cluster formula that retains the dipole cancellation before summing over the face. It needs two replicas of the odd law in the **same** conditioned field.

## A zero-field graph inside the tilted response

Fix the tilted label set \(A\) and the even spins \(u\). Let \(\nu_{\theta}\), \(0\le\theta\le1\), be the native odd Ising model on \(A\) in field \(\theta h\), with \(h_v=\sum_x a_{xv}u_x\). Write \(G=\sum_{y\in A}g_y V_y\), \(H=\sum_{v\in A}h_v V_v\). Under \(\nu_{\theta}^{\otimes2}\), let \(D\) be the disagreement set and reveal also the common signs on \(A\setminus D\). The two field terms cancel on \(D\). An interaction across \(D\) and its complement cancels too: one endpoint agrees and one disagrees between the replicas. On \(D\) the sign of the first replica therefore has a zero-field free Ising law with each native coupling doubled. Sample its FK bonds and write \(\mathcal C\) for its components.

For \(C\in\mathcal C\) put \(g(C)=\sum_{y\in C}g_y\), \(q(C)=\sum_{v\in C}h_v\). Independent component signs, and the difference-of-two-copies identity for a covariance, give
\[
  \operatorname{Cov}_{\nu_{\theta}}(G,H)
    =2\,\mathbb E_\theta\sum_{C\in\mathcal C}g(C)q(C).
\]
In detail, each replica difference is twice the sign-weighted sum on \(D\); the prefactor \(1/2\) in the covariance identity leaves \(2\). At field zero the odd window has zero mean, so integrating this derivative gives the conditional odd-window response at field \(h\). Reversing all cap contrasts keeps the \((A,u)\) marginal, hence for a buffered even readout \(F\)
\[
   \langle FG\rangle_+-\langle FG\rangle_-
     =4\int_0^1 \mathbb E_{\rm actual}
          \!\left[F\,\mathbb E_\theta\sum_C g(C)q(C)\right]\,d\theta.
\]
Only the inner two replicas use the interpolated field. Their disagreement set need not have its zero-field distribution, even though the conditional spins on it are free.

## What is left at the two ends of a run

For a uniform cap row with direction \(e\), extend \(u\) by zero on \(A\). Up to the choice of orientation,
\[
  q(C)= a\sum_{x\ {\rm in\ row}}
         u_x\big({\bf1}_{x+e\in C}-{\bf1}_{x-e\in C}\big)
\]
for that row's contribution. On a periodic row or away from mask ends this groups by maximal runs of odd labels. If an odd run starts at \(l\) and ends at \(r\), its contribution is \(a[u_{l-e}{\bf1}_{l\in C}-u_{r+e}{\bf1}_{r\in C}]\). No interior site of the run appears. A run with equal boundary spins cancels on every component containing both ends or neither. If its boundary spins are opposite, joining the terminals does not cancel the contribution. A finite mask can be handled by extending each oriented center strength by zero off the mask; the same run formula uses the respective weighted boundary spins.

For a length-\(m\) run all of whose sites belong to \(D\), conditional on \(D\) and any FK bonds off its internal row edges, the chance the two ends are joined by the run itself is at least \(\prod_{j=1}^{m-1}\tanh(2J_j)\). Indeed each edge in the free \(q=2\) law of doubled interaction \(2J_j\) has conditional opening probability at least \(\tanh(2J_j)\); reveal the designated edges in order. Thus for equal boundary signs, all such joined runs can be discarded **before** taking an absolute bound. This remains true for paths connecting around the run and even for a component containing macroscopically many window sites. It does not give the probability of full disagreement on the run, or the window mass carried by the remaining split ends.

As a normalization check, the same representation with both tests equal to \(G\) gives \(2\mathbb E_\theta\sum_C g(C)^2=\operatorname{Var}_{\nu_\theta}G\). With both tests equal to \(H\) it measures the total square of the signed charges. The remaining estimate is genuinely about components with window mass: distinguish split ends of equal-sign runs from joined ends of opposite-sign runs and retain their signs in the joint expectation with \(F\). Bounding all cap contacts by their absolute number would lose the cancellation just obtained.
