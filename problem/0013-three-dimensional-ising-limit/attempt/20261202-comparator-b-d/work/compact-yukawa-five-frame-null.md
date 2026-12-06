# Five compact frames distinguish one Yukawa mass from a mixture

The [local Hessian repair](compact-coulomb-hessian-correction.md) works for any single Yukawa mass. For a positive mixture, five rotated copies of one compact exterior null remove the cubic anisotropies exactly, and still detect a nonzero response in the averaged isotropic Wick form. Hence no nonzero Ward-matching normalization of the three-coefficient Wick family can pass both the null and an ordinary nonzero Ward test.

## Five-frame cancellation of the cubic terms

The full geometric Wick form is
\[
 A\int\partial v:B
 +C\int\sum_i(\partial_i v_i)B_{ii}
 +D\int\sum_i(\partial_i v_i)\partial_i^2(UV),
 \qquad B_{iq}=\partial_iU\,\partial_q V+\partial_iV\,\partial_q U .
\]
Here \(U=K*f,\ V=K*g\) and the velocity is compact solenoidal. Jointly rotate \(v,f,g\) while keeping the lattice tensor fixed. For a radial \(K\), the isotropic term and true Ward value do not change. The rotations act on the cubic fourth-order tensor \(T_0=\sum_i e_i^{\otimes4}\). Use the identity frame with weight \(13/40\). Let \(H=\tfrac23{\bf 1}{\bf 1}^{\mathsf T}-I\), the half-turn about \((1,1,1)\), and use the four frames \(E H\), each of weight \(27/160\), where \(E\) ranges over the diagonal sign matrices of determinant \(+1\) (take the inverse of these frames on the tests if using the opposite passive convention).

These four signs cancel all degree-four tensor entries with an odd index multiplicity: the only other parity not canceled by the even signs is all three odd, impossible at total degree four. Axis permutations preserve the averaged tensor since \(H\) commutes with them and the four signs are permuted as a set. The common \(iiii\) entry is then \(13/40+(27/40)(11/27)=3/5\), using a row of \(H\). Its \(iijj\) entries equal \(1/5\) by contraction. Thus the exact weighted tensor is
\[
 T_{\rm iso,ijkl}=(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/5 .
\]
The averaged form is \((A+2C/5)\int\partial v:B\). The traced terms vanish by solenoidality, as does the averaged Hessian contraction by integration by parts. This uses five fixed frames rather than summing over the full cubic rotation group.

## Isotropic exterior null for a genuine mixture

Write \(K(r)=(4\pi r)^{-1}\int e^{-mr}\eta(dm)\) for a nonzero positive measure with finite Laplace transform at each \(r>0\). All differentiations below are off the sources. Put \(Q(r)=(\Delta K)'(r)/K'(r)\); \(K'(r)<0\), and the free massive radial equation away from zero gives
\[
 Q(r)=\mathbb E_r[m^2],\qquad
 Q'(r)=-r\,\operatorname{Cov}_r\!\left(m^2,\frac{m^2}{1+rm}\right),
 \qquad d\mathbb P_r\ \propto\ (1+mr)e^{-mr}\eta(dm).
\]
The derivative follows by differentiating the log weight. Both functions of \(m\) are strictly increasing on \([0,\infty)\); the double-integral covariance identity gives strict negativity if \(\eta\) is not a single mass.

Initially take the probe centers \(y,z\) at distinct radii from the velocity ball center and in nonparallel directions (e.g. \(y=e_1,z=2e_2\)). For point potentials \(U=K(\cdot-y),V=K(\cdot-z)\),
\[
 \operatorname{curl}\operatorname{div}B(0)
  =\nabla\Delta U(0)\times\nabla V(0)
    +\nabla\Delta V(0)\times\nabla U(0)
  =[Q(|y|)-Q(|z|)]\,\nabla U(0)\times\nabla V(0)\ne0.
\]
The omitted part of \(\operatorname{div}B\) is a gradient. Replace both point probes by sufficiently small fixed positive smooth bumps with disjoint supports, retaining the nonzero component. Choose \(v=\operatorname{curl}(w e)\) with \(w\ge0\) supported in a small ball, and \(e\) pointing along that curl component at the center. Then \(\int\partial v:B=-\int w e\cdot\operatorname{curl}\operatorname{div}B\ne0\). All five rotated tests have true Ward value zero, since the sources remain strictly outside the compact velocity. Their weighted Wick average is nonzero if \(A+2C/5\ne0\), so at least one fails. Conversely \(A+2C/5=0\) makes the same average zero on every triple, including a rotated family with a common nonzero Ward value. Such a nonzero value exists by choosing buffered inner and outer positive bumps and translating the inner one along their separation vector, since \(K'<0\).

The null has a fixed quantitative floor on any family with a common lower bound on mass in two fixed separated compact windows and common upper Laplace bounds on positive lengths near the test radii. For \(r\) in the fixed interval between the two radii, those windows give a uniform positive lower bound on \(-Q'(r)\) by restricting the covariance double integral to their product, and on \(-K'(r)\). Off-source higher derivatives are uniformly bounded by the same upper Laplace bounds with a slightly shorter positive length. One choice of bump widths and velocity ball therefore works across the family. Writing \(\delta>0\) for the resulting uniform isotropic null magnitude, the maximum null discrepancy among the five frames is at least \(\delta|A+2C/5|\). This conditional statement does not assume those windows for every actual critical subsequence.

## A single mass instead passes the repaired test

For \(K=c(-\Delta+m^2)^{-1}\), one has \(\Delta U=m^2U-cf\) and the corresponding equation for \(V\). The contribution \(m^2\nabla(UV)\) to \(\operatorname{div}B\) is a gradient; hence the isotropic form passes every exterior null and reproduces the buffered Ward value with its usual single-mass coefficient. At \(m>0\), the cubic coefficients themselves are still separately visible. Prescribe \(U=e^{p\cdot x},V=e^{q\cdot x}\) on the velocity ball with \(|p|=|q|=m\), then use disjoint exterior cutoff annuli and apply \(c^{-1}(-\Delta+m^2)\) to produce the two actual probes. First take \(p=(m,0,0)\), \(q=(0,m/\sqrt5,2m/\sqrt5)\). The diagonal gradient term is zero and the componentwise cube of \(p+q\) is not parallel to \(p+q\), so the Hessian term has a nonzero small curl test. Once it is removed, take \(p=q=(m/\sqrt5,2m/\sqrt5,0)\); the derivative vector of the diagonal gradient term is proportional to \((p_i^3)_i\), not parallel to \(p\). At \(m=0\) the harmonic-polynomial tests apply instead.

This classifies the geometric Wick form of the specified three-coefficient family. It neither estimates the local connected response on actual Ising scales nor precludes different local observables. In particular the actual microscopic Wick term on the sub-Coulomb branch still carries the factor \(\chi_R/R^2\); the uniform geometric mismatch is not an unscaled lower bound on an Ising flux.
