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
The source's [normalization flow](https://github.com/TheorySwampland/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/normalization-flow.md) gives continuity, bounds away from zero for the normalizer, and compactness with moment convergence. On the closure of the dyadic sequence \(T\) is continuous and \(g\) bounded and continuous; finitely many coarse points cause no issue. On the dyadic limit set \(T\) is invertible: the inverse is the normalized dilation \(1/2\), and any limit has a preimage in that set by extracting its lattice predecessors.

Take an increasing sequence of \(J\) realizing the limsup of \(\log_2 V_{2^J}/J\), and a subsequential weak limit \(\pi\) of \(J^{-1}\sum_{j=0}^{J-1}\delta_{P_{2^j}}\). The endpoint cancellation proves \(T\)-invariance, the measure is supported on the actual tangent set, and telescoping gives \(\int g\,d\pi\ge 9/2\). Here \(V_N\asymp N^3\chi_N\) and \(\limsup\log\chi_N/\log N\ge3/2\) by critical bubble divergence and the established susceptibility bound ([Euclidean tangent construction, exact-model input](https://github.com/TheorySwampland/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)). Monotonicity of \(\chi_N\) shows that dyadic scales have the same limsup. Choose an ergodic component with \(g\)-mean at least \(9/2\). Two-sided Birkhoff gives a point \(P\) of that component whose forward and backward orbit sums of \(g\), divided by their lengths, converge to the same mean. In particular \(P\) is a single actual lattice limit. The averaging is used only to find this point, not to claim the averaged field law is a tangent or fixed by dilations.

For \(M_P(r)=C_P([-r,r]^3)\), the radial positive mass representation in the [endpoint theorem](https://github.com/TheorySwampland/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md) gives \(1\le M_P(2r)/M_P(r)\le4\), also in the presence of a nonnegative contact term. Thus fixed-factor radius changes have uniformly bounded effect on \(M_P(r)\). The self-convolution of the rescaled probe is bounded by \(Cr^3\) on a fixed multiple of the radius and dominates \(cr^3\) on a smaller fixed multiple. Consequently \(\operatorname{Var}_P[\Phi(\psi(\,\cdot/r))]\asymp r^3M_P(r)\) uniformly for all \(r>0\). The cocycle sums along the positive and negative orbit telescope to the log of this variance at the two dyadic ends. Dividing by the log radius and then using monotonicity to interpolate proves the two limits with \(\gamma=\int g\,d\pi_{\rm erg}-3\in[3/2,2]\).

## Why the representative can be taken OS and nonsummable

If \(\gamma<2\), the inner mass tends to zero, so there is no contact term, and the outer mass diverges. The radial Yukawa mixture is nonincreasing away from zero; \(C_P(r)\lesssim r^{-3} M_P(r)\) by integration through a ball of radius \(r\). Choose \(\epsilon>0\) so \(0<\gamma-\epsilon<\gamma+\epsilon<2\). The inner envelope has exponent \(u=3-\gamma+\epsilon<3\), and the outer envelope has exponent \(v=3-\gamma-\epsilon>1\). These are exactly the hypotheses for the [integrable-tail point-insertion lemma, equations (25)–(27)](https://github.com/TheorySwampland/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md): full rotations and reflection positivity follow with the retained Ising moment, growth, and separated-analyticity inputs. A nonzero radial positive Yukawa covariance gives positive reflected one-field norm on a positive smooth test. Changing from the smooth-probe normalization to susceptibility normalization multiplies the field by a finite nonzero constant: the susceptibility-normalized covariance measures converge after extraction and their unit cube masses identify that constant. Neither infinite total mass nor the two exponents change.

If \(\gamma=2\), \(h(r)=M_P(r)/r^2\) is subpower as \(r\downarrow0\). If every actual tangent had \(M(2)/M(1)\le4-\delta\) for some \(\delta>0\), applying that bound to all the actual dilates of \(P\) and iterating backwards would make \(h(2^{-j})\ge(4/(4-\delta))^j h(1)\), a contradiction. Compactness of normalized tangents and the endpoint identity then give a Coulomb Gaussian tangent (possibly on a different sequence), which is OS and has infinite total covariance mass. This is the only use of the endpoint case.

The bulk field bound still has to be proved along the resulting sequence. In the Coulomb case the [bulk response certificate](bulk-response-certificate.md) instead forces that normalized magnetic response to diverge. In the anomalous case, this selection determines two logarithmic slopes but gives no dilation fixed point or matching thermodynamic upper bound.

## Keeping the critical susceptibility amplitude on the same sequence

The [matched-field test](finite-box-pressure-certificate.md#a-lower-bound-that-can-rule-out-the-test-on-a-candidate-sequence) necessarily fails on cutoffs with \(\chi_R=o(R^{3/2})\). The exact-model input permits a stronger version of the selection above: one can impose \(\chi_R\ge aR^{3/2}\) for some fixed \(a>0\) on the lattice sequence yielding the nonsummable OS law.

Let \(u(n)=G_{\beta_c}(ne_1)\). At criticality the sharp length is infinite, so [Duminil-Copin–Panis, Theorem 1.3, (1.13)](https://arxiv.org/html/2404.05700v2#S1.SS1) gives
\[
 c\le u(n)\left[\chi_{4n}+ n\sum_{k=0}^{4n}(k+2)u(k)\right]
\]
for all large \(n\). The MMS comparisons give \(c' n^3u(n)\le\chi_n\), by summing over the cube of radius \(\lfloor n/3\rfloor\). If \(\limsup\chi_n/n^{3/2}<\infty\), take \(A\) such that \(\chi_n\le A n^{3/2}\) for all \(n\ge1\). Then \(u(k)\le C A k^{-3/2}\) for positive \(k\), so the bracket is at most \(C(1+A)n^{3/2}\). The lower bound gives \(u(n)\ge c_A n^{-3/2}\) and hence \(\chi_n\ge c'_A n^{3/2}\) at every sufficiently large scale. In the other case \(\chi_n/n^{3/2}\) is unbounded, also on dyadic scales by monotonicity of \(\chi_n\). In particular the finite-limsup case cannot have limsup zero.

Set \(q_j=\chi_{2^j}/2^{3j/2}\). For some \(a>0\), there are intervals \([i,j)\) of diverging length on which all \(q_\ell\ge a\) and with \(\log q_j-\log q_i\) bounded below uniformly. In the finite-limsup case any sufficiently late interval works. In the unbounded case, if eventually all \(q_\ell\ge a\), take a fixed late start and endpoints with \(q_j\to\infty\). Otherwise take endpoints with \(q_j\to\infty\) and start at the last upcrossing before each endpoint. The upcrossing value is bounded above by \(Da\), where \(D\) is a uniform upper bound on the successive ratio \(q_{\ell+1}/q_\ell\) from susceptibility doubling. The same bound implies the excursion lengths tend to infinity.

Use the normalized dilation \(T\) and its variance cocycle from above, averaging over just these intervals. Endpoint cancellation gives an invariant limit, supported on the compact limit set \(E_a\) of \(P_{2^\ell}\) with \(q_\ell\ge a\). Support follows because for any neighborhood of this limit set all sufficiently late eligible points belong to the neighborhood, and an initial finite prefix has zero asymptotic weight. The cocycle sum on \([i,j)\) is
\[
 \tfrac92(j-i)+\log_2(q_j/q_i)+O(1),
\]
since \(V_{2^\ell}\asymp 2^{3\ell}\chi_{2^\ell}\) uniformly. Its limiting mean is at least \(9/2\). Select an ergodic component and a two-sided Birkhoff representative as before. Though the whole set \(E_a\) need not be invariant under \(T\), the invariant component gives full measure to representatives whose full integer orbit stays in \(E_a\). For \(\gamma<2\), the previous OS argument applies directly to that representative. For \(\gamma=2\), the backward iterates all remain in \(E_a\); a uniform strict bound on \(M(2)/M(1)\) there would contradict the backward subpower estimate. Compactness and continuity of the ratio give saturation at a member of \(E_a\), which is Coulomb Gaussian by the existing endpoint theorem. In both cases the resulting OS tangent is a limit on eligible lattice cutoffs.

Thus the susceptibility lower amplitude is not an extra gap in selecting the limit. The magnetic response upper bound is still needed on the selected lattice sequence, and the Coulomb Gaussian branch necessarily fails that test.

### An every-scale floor before the subsequence extraction

The axial source inequality also gives a uniform finite-scale bound, weaker than the retained \(3/2\) exponent but not limited to selected scales:
\[
 u(n)\ge \frac{c}{n\sqrt{\chi_n}},
 \qquad \chi_n\ge c' n^{4/3}.
\]
Indeed, MMS gives \(u(k)\le C\chi_{4n}/k^3\) for \(1\le k\le4n\), while the critical infrared bound gives \(u(k)\le C/k\) and \(\chi_{4n}\le Cn^2\). Put \(s=\sqrt{\chi_{4n}}\ge1\). Splitting the axial sum at \(s\), for \(k\le s\) its summands are bounded by a constant, and for \(k>s\) they are at most \(C s^2/k^2\). Including \(k=0\), the sum is at most \(Cs\). The bracket of (1.13) is therefore at most \(C(s^2+ns)\le C'ns\). The norm comparisons give \(\chi_{4n}\le C\chi_n\): outside \(\Lambda_n\) but inside \(\Lambda_{4n}\), \(G(x)\le u(n)\) by MMS and \(n^3u(n)\le C\chi_n\). This proves the axial estimate, and \(n^3u(n)\le C\chi_n\) then yields the susceptibility floor.

The distinction matters for the pressure test: this holds even at scales outside the amplitude-eligible set, but \(4/3\) is below the necessary \(3/2\) scale there. Thus it does not license dropping the restricted selection or provide a magnetic upper bound.
