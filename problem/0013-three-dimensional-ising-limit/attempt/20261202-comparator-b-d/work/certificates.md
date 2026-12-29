# Separate certificates for B and D

## Input and choice of work

The [comparator challenge](https://github.com/ACACIA0047/constructive-qft--comparator/blob/6e575290ec225b6dd66d5706673aaa30077c92f3/lean/ConstructiveQFT/Model/Ising3D/ScalingLimit/Challenge.lean) asks for the OS limit, including the positive reflected one-field norm, in B and D separately. It does not require both statements to use the same subsequence. In particular D allows the Coulomb Gaussian law at dimension \(1/2\). The verified A result asserts existence on its own sequence, not that an independently selected fourth-moment sequence automatically has all OS properties.

For B, the local [compact detector](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/compact-detector.md) and the [SP17 status](https://github.com/TheorySwampland/ising-model-cache/blob/372b4cc/research/critical-3d-ising-non-gaussian-tangent/output/status.md) localize the missing quantitative gain. In SP17 fixed-width windows pay the source weight, but the proven common-vertex first moment falls short and the positive two-visit diagram still has a logarithmic loss. Neither finding is an upper bound on the actual collision probability. BT27's shared FK mass exists with fixed probability; its proven concentration fraction vanishes, and even concentration alone does not control the compensating reweighting term. Do not treat these as two complete independent proofs of the same Wick deficit.

For D use the actual tangent action and saturation result from [Gaussian endpoints and normalized scale flow](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md), especially (3), (4), and (18), as manuscript inputs to be ported, not as Lean results. The existing [scale-orbit counterexample](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/scale-orbit.md) rules out an argument from compactness, normalized dilation and covariance growth alone. An invariant average, a recurrent orbit, or a normalized dyadic return is not D.

## B: the witness pays the nonzero OS norm

Let \(f_1,f_2,f_3,f_4\) be fixed nonnegative smooth compactly supported functions whose closed supports are pairwise disjoint, with \(f_1,f_2\) in positive time and \(f_3,f_4\) in negative time. Take any sequence with compactness and mixed-moment convergence, and write \(C_{ij}=E[\Phi(f_i)\Phi(f_j)]\). For the centered limiting field write \(K=-\kappa_4(\Phi(f_1),\ldots,\Phi(f_4))\).

The lattice switching identity with the crossed pairing, and the bound of the switching connection probability by \(1\), give, after positive smearing and moment passage along the same sequence,
\[
0\le K\le 2C_{13}C_{24}.
\]
This uses the original normalization and original four-source weights. Therefore \(K>0\) implies \(C_{13}>0\), since both factors are nonnegative. On a tangent satisfying reflection positivity for positive-time test functions, the reflected form \(Q(f,g)=E[\Phi(\theta f)\Phi(g)]\) is positive semidefinite there. Applying Cauchy–Schwarz to \(f_1\) and \(\theta f_3\) gives
\[
0<C_{13}^{\,2}\le Q(f_1,f_1)Q(\theta f_3,\theta f_3).
\]
Thus this very tangent has a compactly supported positive-time one-field vector of strictly positive norm. One does not need to intersect the defect scales with a separate sequence chosen solely for the nonzero norm. The proof still needs the OS-family and Euclidean/moment hypotheses on the same sequence; this little transfer proves none of those. It also requires the nonvanishing separated cumulant itself. The remaining estimate is a uniform lower bound on the original weighted fourth defect along an unbounded set of admissible scales, not a lower bound on an augmented collision probability.

## D: two ways to qualify for Coulomb saturation

Let \(\chi_N=\sum_{|x|_\infty\le N}G_{\beta_c}(x)\) and normalize fields at spatial scale \(N\) by \((N^3\chi_N)^{-1/2}\) on the lattice sum. The cited saturation theorem implies that if for some fixed integer \(\lambda\ge2\) the ratio \(\chi_{\lambda N_j}/\chi_{N_j}\to\lambda^2\) along a diverging sequence, then that sequence converges in law and all mixed moments to the normalized massless Coulomb Gaussian. That actual limiting law satisfies the OS and scaling conditions of D with \(\Delta=1/2\). This is an implication using the saturation theorem, not a proof that the premise holds.

**Macroscopic exponent test.** The weaker-than-amplitude condition \(\limsup_{N\to\infty}\log\chi_N/\log N=2\) suffices. Every limiting ratio lies at most at \(\lambda^2\) by the compact covariance description \(M_\mu(\lambda)\le\lambda^2\). If a saturating sequence does not exist, there are \(q<\lambda^2\) and \(N_0\) with \(\chi_{\lambda N}\le q\chi_N\) for all \(N\ge N_0\). Iteration at \(N_0\lambda^j\) and monotonicity of \(\chi\) give \(\chi_N\le C N^{\log_\lambda q}\) at all sufficiently large \(N\), contradicting the premise. Thus excluding a Coulomb tangent requires a genuine uniform power improvement. A limit \(\chi_N/N^2\to0\) by itself does not do that.

**Short-distance test on a single actual tangent.** For a tangent \(P\), set \(M_P(r)=C_P([-r,r]^3)\) for its covariance measure and \(h_P(r)=M_P(r)/r^2\). The positive mass representation makes \(h_P\) positive and nonincreasing. If
\[
\liminf_{r\downarrow0}\frac{\log h_P(r)}{\log(1/r)}=0,
\]
there exist \(r_j\downarrow0\) with \(h_P(\lambda r_j)/h_P(r_j)\to1\). Otherwise some \(q<1\) satisfies \(h_P(\lambda r)\le q h_P(r)\) at all sufficiently small \(r\). Iterating from a fixed small reference scale and interpolating by monotonicity forces \(h_P(r)\ge c r^{-\log_\lambda(1/q)}\), a contradiction. For each fixed \(r_j\), the tangent definition identifies \(\chi_{\lambda M}/\chi_M\) along \(M=\lfloor r_j N\rfloor\), on the original tangent sequence, with \(M_P(\lambda r_j)/M_P(r_j)\). Choose \(N\) sufficiently far along that sequence for each \(j\) so that \(M\to\infty\) and the error tends to zero. Saturation now applies to a single diagonal sequence of actual lattices. In particular, a contact-free tangent with finite nonzero total Yukawa spectral mass meets the short-distance premise: substituting \(x=ry\) in the cube integral gives \(h_P(r)\to (\int_{[-1,1]^3}|y|^{-1}dy)\) times that mass, using the normalization of the Yukawa density. It is not necessary that the original lattice Coulomb amplitude be positive.

Neither exponent test presently has a proof in the exact critical model. For a tangible next step, look for an actual tangent with a subpower short-distance covariance budget, or prove a compensating restriction on tangent laws in the strict-growth branch. For B, look for an order-one conditional signal preserved under changing relative scales in a fixed separated probe, and expand the full switching weight before proposing any encounter estimate. A slope that drifts, a bare scale-averaged law, and a contact-only fourth moment do not pass either certificate.
