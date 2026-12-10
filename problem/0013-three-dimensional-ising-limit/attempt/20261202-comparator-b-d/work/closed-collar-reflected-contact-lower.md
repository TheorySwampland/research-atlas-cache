# A uniform contact lower bound for the reflected precision excess

For the exact reflected periodic double cap, the [positive cross-precision excess](closed-collar-reflected-seam-score.md) dominates a diagonal contact operator supported on the matched ports, at every seam strength. For bounded strengths \(j_i=t\lambda_i\) its coefficient at port \(i\) is at least \(c j_i^3\), uniformly in slab size. At a fixed finite slab its small-\(t\) coefficient is exactly the all-three-indices-equal term \(2\lambda_i^3/3\) in the [cubic contact decomposition](closed-collar-weak-seam-cubic.md). This is a lower bound in quadratic-form order, including for signed tests.

## A local test orthogonal to the boundary score

Use the two reflected spin vectors \(s,z\) and their common Gaussian field \(y\) from the [score representation](closed-collar-reflected-seam-score.md). In particular, conditional on the spins, \(y_i=\sqrt{j_i}(s_i+z_i)+\xi_i\), with independent standard normals \(\xi_i\). Write \(P\) for the coordinates with \(j_i>0\), \(E\) for their inclusion in the slab, and \(W=S+2D\) for the even covariance. Then \(\operatorname{Cov}(s,s+z)=W\), and \(W=M+2Q\) in the notation of the score representation.

For each \(i\in P\), put \(a_i=2\sqrt{j_i}\) and \(p_i=\mathbb P(s_i=z_i)\). By ferromagnetism \(p_i\ge1/2\). With \(H_3(u)=u^3-3u\), choose
\[
 h_i(y_i)=\frac{2}{1-3p_i}
       \left(\frac{H_3(y_i)}{a_i^3}-3p_i\frac{y_i}{a_i}\right).
\]
If \(u_i=\sqrt{j_i}(s_i+z_i)\), then \(\mathbb E[H_3(y_i)\mid s,z]=u_i^3\). As \(u_i\in\{-a_i,0,a_i\}\), substitution shows that \(\mathbb E[h_i\mid s,z]=s_i+z_i\). Also
\[
 \mathbb E[h_i'(y_i)]
 =\frac{6}{a_i(1-3p_i)}
       \big(\mathbb E[u_i^2]/a_i^2-p_i\big)=0 .
\]
The other coordinate derivatives vanish identically. Thus \(h=(h_i)\) has zero covariance with every component of the Gaussian marginal score by integration by parts. Each \(h_i\) is centered by spin-flip symmetry.

## The lower bound after amputation

Set \(v_i=\mathbb E\,\operatorname{Var}(h_i\mid s,z)>0\) and \(V=\operatorname{diag}(v_i)\). Conditional independence of the auxiliary noises and the preceding conditional means yield
\[
 \operatorname{Cov}(h)=2E^{\mathsf T}WE+V,\qquad
 \operatorname{Cov}(m(y),h)=WE.
\]
Thus the exact residual of the score projection, whose covariance is \(Q\), still has cross-covariance \(WE\) with \(h\). Regress it linearly on \(h\) to obtain
\[
 Q\succeq WE(2E^{\mathsf T}WE+V)^{-1}E^{\mathsf T}W.
\]
With \(M=W-2Q\), Woodbury gives the positive definite matrix
\[
 W-2WE(2E^{\mathsf T}WE+V)^{-1}E^{\mathsf T}W
   =(W^{-1}+2EV^{-1}E^{\mathsf T})^{-1}.
\]
This matrix dominates \(M\); inversion reverses the order. Hence
\[
 -K^{UL}_t-tB=\tfrac12(M^{-1}-W^{-1})\succeq EV^{-1}E^{\mathsf T}.
\]
In particular the bound does not include any norm of the transported inverse images. It is exact for the reflected alignment, before multiplication by the odd shear phase.

For an explicit constant, expand at \(y_i=u_i+\xi_i\) into the first three centered Hermite modes of \(\xi_i\). With \(\mathbb E[H_k(\xi_i)^2]=k!\), the conditional variances average to
\[
 v_i=\frac{4}{(1-3p_i)^2}
    \left[\frac{6}{a_i^6}+\frac{18p_i}{a_i^4}
                         +\frac{9p_i(1-p_i)}{a_i^2}\right].
\]
Indeed the three nonconstant coefficients inside the parentheses defining \(h_i/ (2/(1-3p_i))\) are \(a_i^{-3}\), \(3u_i a_i^{-3}\), and \(3a_i^{-1}(u_i^2/a_i^2-p_i)\). Since \(p_i\in[1/2,1]\) and \(a_i^2=4j_i\), bounded \(j_i\) gives \(v_i\le C j_i^{-3}\) uniformly. For fixed finite slabs \(p_i\to1/2\) when \(t\to0\), so \(v_i^{-1}/j_i^3\to2/3\).

This exhibits a positive local piece that can be subtracted from the reflected excess at every strength, with a positive remainder. It does not identify that remainder with an original-lattice local stress, give its spatial tail, or bound its signed Euclidean fold contribution.
