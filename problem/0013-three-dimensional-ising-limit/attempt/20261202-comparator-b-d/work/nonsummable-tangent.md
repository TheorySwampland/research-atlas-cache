# Selecting a nonsummable OS tangent by its scale drift

**Status:** Deduction from the source's compactness, radial covariance, continuum point-insertion lemma, and Coulomb endpoint theorem. This supplies the nonsummable-tangent input of the [single bulk field certificate](bulk-response-certificate.md). It does not construct a dilation-fixed law away from the Coulomb endpoint.

There exists an actual susceptibility-normalized critical Ising OS tangent with displacement covariance of infinite total mass. More precisely, either the Coulomb tangent occurs, or there is such a tangent whose cumulative covariance mass \(M(r)\) has
\[
 \lim_{r\downarrow0}\frac{\log M(r)}{\log r}
 =
 \lim_{r\uparrow\infty}\frac{\log M(r)}{\log r}
 =\gamma\in[3/2,2).
\]
The claim concerns the two tails of one covariance *after* lattice extraction, not the existence of a lattice exponent or regular variation.

## A logarithmic scale average selects a representative

Fix a smooth radial nonnegative probe \(\psi\) of compact support, equal to one on a cube around zero. Let \(S_N(f)=\sum_x f(x/N)\sigma_x\), \(V_N=\mathbb E S_N(\psi)^2\), and \(P_N=\operatorname{Law}(S_N/\sqrt{V_N})\). For a law \(P\) already of unit \(\psi\)-variance, \(T\) dilates all tests by \(f\mapsto f(\,\cdot/2)\) and divides by the positive standard deviation on \(\psi(\,\cdot/2)\). The exact lattice identity is \(T P_N=P_{2N}\). Its variance cocycle is
\[
 g(P)=\log_2\operatorname{Var}_P[\Phi(\psi(\,\cdot/2))],
 \qquad g(P_N)=\log_2 V_{2N}-\log_2 V_N .
\]
The source's [normalization flow](https://github.com/ACACIA0047/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/normalization-flow.md) gives continuity, bounds away from zero for the normalizer, and compactness with moment convergence. On the closure of the dyadic sequence \(T\) is continuous and \(g\) bounded and continuous; finitely many coarse points cause no issue. On the dyadic limit set \(T\) is invertible: the inverse is the normalized dilation \(1/2\), and any limit has a preimage in that set by extracting its lattice predecessors.

Take an increasing sequence of \(J\) realizing the limsup of \(\log_2 V_{2^J}/J\), and a subsequential weak limit \(\pi\) of \(J^{-1}\sum_{j=0}^{J-1}\delta_{P_{2^j}}\). The endpoint cancellation proves \(T\)-invariance, the measure is supported on the actual tangent set, and telescoping gives \(\int g\,d\pi\ge 9/2\). Here \(V_N\asymp N^3\chi_N\) and \(\limsup\log\chi_N/\log N\ge3/2\) by critical bubble divergence and the established susceptibility bound ([Euclidean tangent construction, exact-model input](https://github.com/ACACIA0047/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)). Monotonicity of \(\chi_N\) shows that dyadic scales have the same limsup. Choose an ergodic component with \(g\)-mean at least \(9/2\). Two-sided Birkhoff gives a point \(P\) of that component whose forward and backward orbit sums of \(g\), divided by their lengths, converge to the same mean. In particular \(P\) is a single actual lattice limit. The averaging is used only to find this point, not to claim the averaged field law is a tangent or fixed by dilations.

For \(M_P(r)=C_P([-r,r]^3)\), the radial positive mass representation in the [endpoint theorem](https://github.com/ACACIA0047/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md) gives \(1\le M_P(2r)/M_P(r)\le4\), also in the presence of a nonnegative contact term. Thus fixed-factor radius changes have uniformly bounded effect on \(M_P(r)\). The self-convolution of the rescaled probe is bounded by \(Cr^3\) on a fixed multiple of the radius and dominates \(cr^3\) on a smaller fixed multiple. Consequently \(\operatorname{Var}_P[\Phi(\psi(\,\cdot/r))]\asymp r^3M_P(r)\) uniformly for all \(r>0\). The cocycle sums along the positive and negative orbit telescope to the log of this variance at the two dyadic ends. Dividing by the log radius and then using monotonicity to interpolate proves the two limits with \(\gamma=\int g\,d\pi_{\rm erg}-3\in[3/2,2]\).

## Why the representative can be taken OS and nonsummable

If \(\gamma<2\), the inner mass tends to zero, so there is no contact term, and the outer mass diverges. The radial Yukawa mixture is nonincreasing away from zero; \(C_P(r)\lesssim r^{-3} M_P(r)\) by integration through a ball of radius \(r\). Choose \(\epsilon>0\) so \(0<\gamma-\epsilon<\gamma+\epsilon<2\). The inner envelope has exponent \(u=3-\gamma+\epsilon<3\), and the outer envelope has exponent \(v=3-\gamma-\epsilon>1\). These are exactly the hypotheses for the [integrable-tail point-insertion lemma, equations (25)–(27)](https://github.com/ACACIA0047/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md): full rotations and reflection positivity follow with the retained Ising moment, growth, and separated-analyticity inputs. A nonzero radial positive Yukawa covariance gives positive reflected one-field norm on a positive smooth test. Changing from the smooth-probe normalization to susceptibility normalization multiplies the field by a finite nonzero constant: the susceptibility-normalized covariance measures converge after extraction and their unit cube masses identify that constant. Neither infinite total mass nor the two exponents change.

If \(\gamma=2\), \(h(r)=M_P(r)/r^2\) is subpower as \(r\downarrow0\). If every actual tangent had \(M(2)/M(1)\le4-\delta\) for some \(\delta>0\), applying that bound to all the actual dilates of \(P\) and iterating backwards would make \(h(2^{-j})\ge(4/(4-\delta))^j h(1)\), a contradiction. Compactness of normalized tangents and the endpoint identity then give a Coulomb Gaussian tangent (possibly on a different sequence), which is OS and has infinite total covariance mass. This is the only use of the endpoint case.

The bulk field bound still has to be proved along the resulting sequence. In the Coulomb case the [bulk response certificate](bulk-response-certificate.md) instead forces that normalized magnetic response to diverge. In the anomalous case, this selection determines two logarithmic slopes but gives no dilation fixed point or matching thermodynamic upper bound.
