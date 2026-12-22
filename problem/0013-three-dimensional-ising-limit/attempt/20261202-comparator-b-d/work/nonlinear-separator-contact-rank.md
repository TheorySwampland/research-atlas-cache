# A finite-depth rank test for nonlinear separator contact

The [fixed-pair separator calculation](https://github.com/TheorySwampland/research-atlas-cache/blob/7917ebe38846c9ed51a3ac782d25d8ba37f44ce4/problem/0013-three-dimensional-ising-limit/attempt/20261207-stress-ward-astra-pro/work/separator-contact.md) gives a nonzero nonlinear contact share. A stronger obstruction to finite-mode closures is available at one tangential momentum: a nontrivial energy mixture need not transmit just one additional scalar. The rank of its nonlinear separator kernel is the number of energy values minus one, with an explicit finite-depth error floor.

## Separator kernel at one momentum

Work first on a transversely periodic cylinder with the original nearest-neighbor interactions, and choose a nonzero transverse momentum \(k\) with \(\sin(k\cdot q)\ne0\) along the translation direction \(q\). Use the usual conjugate pair of Fourier spin tests, or cosine and sine. Let \(\nu\) be the probability energy measure of the layer spin at this momentum, dividing by its strictly positive layer variance. For an integer depth \(j\ell\) from the plane, its transfer multiplier is
\[
 f_{j\ell}=\int x^j\,d\mu(x),\qquad x=e^{-\ell E},
\]
where \(\mu\) is the pushforward of \(\nu\). Treat \(E=\infty\) as \(x=0\). This applies at finite transverse size, or to a limit at a momentum where the transfer measure exists in the same normalization. For \(\ell\) a fixed positive physical buffer, one can approximate its depth by integer lattice layers. No power asymptotic of the covariance is used in the following finite-dimensional argument.

Keep the whole intermediate lattice plane. Conditional on it the two halves are independent. The conditional means of the layer spins project onto the linear plane-spin space at this momentum with coefficients \(f_{j\ell}\). Consequently the covariance matrix left after that projection, for depths \(i\ell,j\ell>0\), is the \(N\)-by-\(N\) matrix
\[
 M_{ij}=f_{(i+j)\ell}-f_{i\ell}f_{j\ell}
       =\operatorname{Cov}_\mu(x^i,x^j),\qquad 1\le i,j\le N.
 \tag{1}
\]
Equivalently it is the Gram matrix of the nonlinear prediction parts with the same reflecting plane. Taking the central tangential difference of the cross-plane covariance multiplies each entry by the same nonzero Fourier factor \(2\mathrm i\sin(k\cdot q)\), before the common Ward normalization. Dividing by this factor defines the *common-unit* nonlinear contact matrix; do not divide each matrix entry by the corresponding depth-specific full contact when testing rank.

## An explicit error floor

If \(\mu\) has \(s<\infty\) distinct atoms and no other mass, then \(\operatorname{rank}M=\min(N,s-1)\), since a nonzero polynomial of degree at most \(N\) cannot vanish at more than \(N\) distinct points. The same reasoning gives rank \(N\) for infinite support. Quantitatively, take \(N+1\) disjoint intervals of the \(x\)-variable with pairwise separation at least \(\gamma>0\) and masses at least \(m_0,\ldots,m_N>0\). Then
\[
 \lambda_{\min}(M)\ \ge\ \frac{\gamma^{N(N+1)}\prod_{i=0}^N m_i}{N^{N-1}}.
 \tag{2}
\]
Indeed append the constant monomial. The determinant of the resulting full moment Gram matrix is \(\det M\), by subtracting the first-row/column projection. Expanding the determinant as a product integral of squared Vandermonde gives its lower bound by restricting the \(N+1\) integration variables to one in each of the indicated bins, in all permutations. Each pair contributes at least \(\gamma^2\). Finally \(\operatorname{tr}M\le N\) bounds the other eigenvalues. This argument gives the same lower bound at finite \(R\) whenever the pushed-forward mass bins survive there with these gaps and lower weights.

Any proposed closure of the **nonlinear** separator channel through \(N-1\) or fewer intermediate scalar modes at this momentum gives a matrix \(A\) of rank at most \(N-1\) across the same depths, even if the left and right response coefficients are unrelated. Applying \(M-A\) to a unit vector in the kernel of \(A\) gives \(\|M-A\|_{\rm op}\ge\lambda_{\min}(M)\). Thus at least one of the \(N^2\) common-unit tests makes an error of size at least the right side of (2) divided by \(N\). This includes the closure by only the projected single-spin mode plus finitely many additional modes, but does **not** impose a rank bound on a true local stress insertion that couples to arbitrarily many intermediate modes. Nor does a fixed-\(k\) result by itself verify uniformly positive bin weights for actual macroscopic smearings. For the native closed-collar program it is a necessary check on how much of the separator response a proposed coarse finite-mode description has retained, and a way to choose several independent calibration depths instead of fitting one pair.
