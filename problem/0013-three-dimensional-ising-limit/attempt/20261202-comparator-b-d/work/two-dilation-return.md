# Two dilation returns and a covariance-only counterexample

## One tangent, two returns

Use \(S_R(f)=\sum_x\sigma_x f(x/R)\), \(A_R^2=E[S_R(\psi)^2]\) for a fixed positive probe, and \(\Phi_R=S_R/A_R\). Let \(P\) be an actual OS tangent along \(R_j\), with convergence of mixed moments and \(E_P[\Phi(\psi)^2]=1\). For \(r=2,3\), assume that the normalized finite-dimensional laws of \(\Phi_{rR_j}\) also converge to \(P\) on the **same** \(j\), on a determining family. No exponent estimate is needed in advance.

Write \(D_rf=f(\cdot/r)\). The exact lattice equation is \(\Phi_R(D_rf)=(A_{rR}/A_R)\Phi_{rR}(f)\). Already at the level of second moments it gives
\[
(A_{rR_j}/A_{R_j})^2= E[\Phi_{R_j}(D_r\psi)^2]\longrightarrow a_r^2.
\]
Here \(a_r>0\) follows, for instance, from a nonnegative covariance measure with \(Q(\psi,\psi)>0\) and a positive bump probe, or directly from nondegeneracy of the dilated probe variance. If instead \(a_r=0\), tightness of the finite-dimensional laws at \(rR_j\) and the dilation equation would make the \(P\)-law of \(\Phi(D_rf)\) identically zero for every \(f\), contradicting invertibility of \(D_r\) and the unit probe variance. Thus \(P\) has \(\Phi(D_rf)\overset{\rm law}=a_r\Phi(f)\) jointly.

Products and inverses extend this to \(H=\{2^m3^n:m,n\in\mathbb Z\}\). On \(H\), the positive scale factor is a character, and is also \(\sqrt{E_P[\Phi(D_h\psi)^2]}\), a continuous function of \(h>0\) by continuity of the second moment distribution. Approximate any \(r>0\) by \(H\); field continuity gives the joint law identity there with the same variance formula. The limit factor cannot vanish at a positive \(r\), by invertibility as before. Hence it is a positive continuous character of \(\mathbb R_+\), equal to \(r^{3-\Delta}\) for some \(\Delta\). This proves D under the same-subsequence return criterion. In a Gaussian branch one may verify the returns using the full covariance on a determining family. In the interacting branch, the condition is a law criterion; it does not reduce to scalar variance matching.

## Exactly homogeneous covariance need not give continuous law covariance

This is a test of a general implication, **not** an Ising-law counterexample. Fix \(0<s<1/2\), \(0<\epsilon<1\), \(\omega>0\). Let \(X,Y\) be independent Gaussian fields with common Yukawa covariance
\[
G(r)=\frac{1}{4\pi r}\int_0^\infty e^{-mr}\rho(m)\,dm,\qquad
\rho(m)=m^{s-1}[1+\epsilon\cos(\omega\log m)].
\]
Positive Yukawa superposition gives reflection positivity. For \(U=XY\), the mollified products converge on smeared tests in \(L^2\): the cross covariance is the square of the cross-mollified \(G\), and off-diagonal convergence plus the locally integrable \(O(r^{-2-2s})\) bound gives convergence of the smeared variances and cross variances. For compact approximate identities the bound follows by separating distances larger than twice the mollifier scale from the remaining ball and scaling the convolution there. Fixed Gaussian chaos moment bounds then give convergence of every fixed mixed moment. Mollifiers kept within the positive half-space for each positive-time test preserve reflection positivity in the limit. The law is sign symmetric (flip \(X\)); Wick contractions show clustering as translates separate because every contraction joining the two groups decays.

The covariance \(G^2\) is a Yukawa mixture with density
\[
k(M)=\frac{1}{4\pi}\int_0^M(\rho*\rho)(u)\,du
\le C M^{2s},\qquad C=\frac{(1+\epsilon)^2 B(s,s)}{8\pi s}.
\]
This follows by writing \(e^{-ur}/r=\int_u^\infty e^{-Mr}\,dM\). Add independent Gaussian \(Z\) with positive spectral density \(CM^{2s}-k(M)\). Then \(\Phi=U+Z\) is Euclidean invariant, sign symmetric, clustering and reflection positive, and its covariance is exactly \(C\Gamma(1+2s)r^{-2-2s}/(4\pi)\). At a regular tetrahedron of side \(r\) its connected fourth moment is \(6G(r)^4\): \(E[\prod U_i]=(3G(r)^2)^2\), while the three pairings total \(3G(r)^4\), and Gaussian \(Z\) contributes no fourth cumulant. The normalized quantity \(r^{4+4s}6G(r)^4\) is nonconstant and periodic in \(\log r\), since
\[
4\pi r^{1+s}G(r)=\Gamma(s)+\epsilon\,\operatorname{Re}\bigl[\Gamma(s+i\omega) r^{-i\omega}\bigr].
\]
The individual Gaussian covariances and product law, after their canonical rescalings, repeat at \(e^{2\pi/\omega}\). The rescaled laws vary continuously with phase, by moment bounds and covariance convergence for the Gaussian factors, also yielding smeared product limits. Hence their compact dilation orbit consists of phase shifts, each with the nonconstant normalized fourth moment. None is continuously scale covariant even though every two-point ratio scales exactly. The example has dimension \(1+s\) and **positive** connected fourth cumulant at that tetrahedron; it does not match the expected Ising dimension range or the Ising Lebowitz sign.

## Next test

For the real critical law, test returns of the same bounded finite-dimensional observables at factors 2 and 3 simultaneously; use an existing Coulomb saturation only if its hypothesis can be established on actual meshes. A non-Gaussian route must control at least order-four shape response in addition to the normalized covariance. This note does not establish either return for Ising.
