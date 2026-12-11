# A two-site cap run can retain an order-one signed imbalance after replica averaging

The [logarithmic cutoff](closed-collar-charge-run-cutoff.md) leaves short runs carrying magnetic mass. Even the shortest nontrivial run prevents a uniform relative tangential-gradient estimate on the replica-averaged kernel conditional on the actual labels and even spins. The obstruction needs neither a long cap run nor a rare condition on odd spins or FK edges.

## A pendant native terminal

Use an interior flat patch with a single family of parallel contrasts. Let \(l,r=l+e\) be an odd-label run of length two whose neighboring even spins agree. Its field contribution is \(b(V_l-V_r)\), with \(|b|=|a|\) at uniform strength. Require every other native neighbor of \(r\) to have even label, and leave a native edge from \(l\) to the interior available. The conditional native odd graph then has \(r\) as a leaf at \(l\), with bounded coupling \(J>0\). This finite local label and sign pattern has uniformly positive conditional probability in the actual endpoint given all physical spins off its support: prescribe the two spins of each constrained pair, using bounded physical interaction strength and degree. There is no constraint on the remaining odd graph.

For a window \(G\) supported off \(r\), let \(t\) be the total interpolated field at \(r\). At every \(\theta\), conditioning on the remaining odd spins gives
\[
 \mathbb E_\theta[V_r\mid V_{A\setminus\{r\}}]
 = \frac{\tanh(t+J)+\tanh(t-J)}{2}+\lambda_J(t)V_l,
 \qquad
 \lambda_J(t)=\frac{\sinh(2J)}{\cosh(2t)+\cosh(2J)}.
\]
Hence \(\operatorname{Cov}_\theta(G,V_r)=\lambda_J(t)\operatorname{Cov}_\theta(G,V_l)\) and \(0<\lambda_J(t)\le\tanh J<1\), uniformly over the whole exterior. By the two-replica representation, twice the mean charge contributed by this run and weighted by the window is exactly
\[
 b[1-\lambda_J(t)]\operatorname{Cov}_\theta(G,V_l).
\]
For a nonnegative window, the covariance with \(V_l\) is nonnegative by ferromagnetic association, and is positive if the window meets the connected odd graph of \(l\) at a site with positive weight. Thus the imbalance has the sign of \(b\) and retains at least \(1-\tanh J\) of the proximal response, even after averaging over the two replicas and FK bonds. The statement is relative to the proximal response; there is no claimed lower bound on that response at macroscopic depth.

## The obstruction survives exact elimination

Holding all other fields fixed, vary just the run field as \(s b(V_l-V_r)\). If \(t_0\) is the background field at \(r\), summing out \(r\) replaces the run by an effective field at \(l\) whose change from \(s=0\) is
\[
 K_l(s)=s b + \psi_J(t_0-sb)-\psi_J(t_0),\qquad
 \psi_J(t)=\tfrac12\log\frac{\cosh(t+J)}{\cosh(t-J)}.
\]
Since \(\psi_J'=\lambda_J\), \(K'_l(s)/b\) lies in \([1-\tanh J,1]\) for \(b\ne0\). A nominal dipole on a two-site run can therefore reduce to a genuine single-site effective field on the source side. Interchanging the pendant and proximal terminal reverses the orientation of this residual. The two formulas reject any conditional gradient estimate of size \(o(1)\) relative to the larger endpoint response. A viable Ward bound must pair the orientations *in the joint law with the windows*, or estimate their combined contribution with the rest of the cap.
