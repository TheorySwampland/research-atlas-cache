# Actual radius concentration for almost every mass

## Status and new conclusion

The original full-singlet Gibbs state has a self-averaging measured radius at almost every fixed positive scalar mass, along the full rank sequence, without assuming any planar pressure limit. The means may still depend on the rank subsequence.

The mechanism is an exact positive scalar-mass susceptibility, a radial double-commutator identity, and the extensive infrared heat bound. The scalar susceptibility initially controls an imaginary-time covariance. A spectral Harris inequality transfers it to the ordinary measured radius variance, with a contact error of order \(N^{-2}\). The resulting variance is summable in rank after integration over mass.

This is a proved deduction from the cited source heat estimate, with that estimate's research-record evidence status retained. It does not establish full-sequence pressure or mean-radius convergence, concentration at every mass, or the BFSS low-temperature coefficient.

## Source and convention

Use the original Hamiltonian in [the cache problem](../../../problem.md), with
\[
H_s=H_{N,0}+sW,\qquad
W=\frac N2|X|^2,\qquad s=m^2>0,
\qquad H_{N,0}\succeq0.
\tag{1}
\]
All traces and states are on the complete physical singlet Hilbert space. Define
\[
Z_N(\beta,s)=\operatorname{Tr}_{\rm phys}e^{-\beta H_s},
\qquad
\rho_{N,\beta,s}=\frac{e^{-\beta H_s}}{Z_N(\beta,s)},
\]
\[
p_N(\beta,s)=\frac1{N^2}\log Z_N(\beta,s),
\qquad
R_N(\beta,s)=\frac{\langle W\rangle_{N,\beta,s}}{N^2},
\qquad
U_s=\frac{sW}{N^2}.
\tag{2}
\]

Thus \(U_s=m^2|X|^2/(2N)\) is the ordinary measured regulator-energy density. It is not the auxiliary BMV variable.

All external research-note references below are pinned to source commit
\(104716666422a5bb310d009b335baf713fea58a5\):

- [Extensive global heat](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/extensive-global-heat.md) supplies the full massive upper trace bound and the invariant Gaussian lower trial used in (5).
- [Scalar mass Laplace](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/scalar-mass-laplace.md), equations (13)–(14), records the exact first response and imaginary-time second derivative. It expressly distinguishes that second derivative from an ordinary measured variance.
- [Radius moment transfer](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/radius-moment-gibbs-transfer.md) uses the related \(\sqrt W\) contact to control a fourth radius moment.
- The present attempt's [actual Gibbs radius tail](gibbs-radius-tail.md) establishes the exponential moments and energy-weighted polynomial moments needed to justify the unbounded insertions below.

The spectral Harris inequality is proved here rather than invoked as an unexplained variance comparison.

## Pressure budget

Fix \(I=[b,B]\subset(0,\infty)\). The cited heat bound and Gaussian trial give, for \(0<s\le1\) and \(\beta\in I\),
\[
-\frac{27}{2}\beta
\le p_N(\beta,s)
\le C_b+\kappa_N\log(1/s),
\qquad
\kappa_N=\frac{9(N-1)}{2N^2}.
\tag{3}
\]
The upper power is \(m^{-9(N-1)}=s^{-9(N-1)/2}\).

The exact finite-rank derivatives are
\[
\partial_s p_N=-\beta R_N\le0,
\qquad
\partial_s^2p_N
=\frac{\beta^2}{N^2}\,
\mathcal D_\rho(W,W)\ge0,
\tag{4}
\]
where the centered Duhamel covariance is
\[
\mathcal D_\rho(W,W)
=\int_0^1
\operatorname{Tr}\!\left[
\rho^{1-v}(W-\langle W\rangle)
\rho^v(W-\langle W\rangle)
\right]\,dv.
\]
At each fixed positive mass all these quantities are finite.

Consequently, with
\[
K_I=C_b+\frac{27B}{2},
\]
increased to a nonnegative constant if necessary,
\[
\boxed{
0\le p_N(\beta,s)-p_N(\beta,1)
\le K_I+\kappa_N\log(1/s).
}
\tag{5}
\]
The constant \(K_I\) is independent of rank and of \(s\in(0,1]\).

## Exact radial contact

The Cartesian kinetic coefficient is \(1/(2N)\), and every other term in \(H_s\) is a matrix-valued multiplication operator. Since
\[
\nabla W=NX,\qquad |\nabla W|^2=2NW,
\]
the exact compact-core identity is
\[
\boxed{[W,[H_s,W]]=2W.}
\tag{6}
\]
The full Yukawa matrix commutes with the scalar multiplier \(W\); it is not omitted from \(H_s\).

For clarity, the corresponding eigenvector form identity is
\[
q_{H_s}[W\psi_j]
=E_j\langle\psi_j,W^2\psi_j\rangle
+\langle\psi_j,W\psi_j\rangle,
\qquad H_s\psi_j=E_j\psi_j.
\tag{7}
\]
One first proves (7) with bounded radial cutoffs of \(W\). The scalar IMS product rule applies to those multipliers. The exponential eigenfunction estimate from the preceding note makes all polynomial radius moments finite. Its energy-weighted version permits summation against the Gibbs weights. Form closure and cutoff removal then prove (7) and
\[
\langle[W,[H_s,W]]\rangle_\rho=2\langle W\rangle_\rho.
\tag{8}
\]
In particular the energy-basis sums used below are absolutely controlled by the two positive quantities
\(\operatorname{Tr}(\rho W H_s W)\) and
\(\operatorname{Tr}(\rho H_sW^2)\). No unbounded operator commutator is cyclically moved through the trace without this form justification.

## From imaginary-time covariance to measured variance

**Lemma 1.** In the actual Gibbs state,
\[
\boxed{
\mathcal D_\rho(W,W)
\le \operatorname{Var}_\rho(W)
\le \mathcal D_\rho(W,W)+\frac{\beta}{6}\langle W\rangle_\rho.
}
\tag{9}
\]

**Proof.** Put \(A=W-\langle W\rangle\), and diagonalize \(H_s\). Write
\[
r_j=\frac{e^{-\beta E_j}}{Z_N},
\qquad
L_{ij}=
\begin{cases}
\dfrac{r_i-r_j}{\log r_i-\log r_j},&r_i\ne r_j,\\[6pt]
r_i,&r_i=r_j.
\end{cases}
\]
Then
\[
\mathcal D_\rho(W,W)=\sum_{i,j}L_{ij}|A_{ij}|^2,
\qquad
\operatorname{Var}_\rho(W)
=\frac12\sum_{i,j}(r_i+r_j)|A_{ij}|^2.
\]
For \(x_{ij}=\beta(E_i-E_j)/2\), their coefficient ratio is
\[
\frac{r_i+r_j}{2L_{ij}}=x_{ij}\coth x_{ij},
\]
with continuous value one at zero.

The elementary inequality
\[
1\le x\coth x\le1+\frac{x^2}{3}
\qquad (x\in\mathbb R)
\tag{10}
\]
gives the first inequality and
\[
\operatorname{Var}_\rho(W)-\mathcal D_\rho(W,W)
\le \frac{\beta^2}{12}
\sum_{i,j}L_{ij}(E_i-E_j)^2|A_{ij}|^2.
\tag{11}
\]
For completeness, the upper inequality in (10) follows for \(x\ge0\) from
\[
(1+x^2/3)\sinh x-x\cosh x\ge0.
\]
The coefficient of \(x^{2k+1}\) in this expression is
\(4k(k-1)/(3(2k+1)!)\) for \(k\ge1\), and the lower coefficients vanish. The lower inequality follows from \(x\cosh x-\sinh x\ge0\), whose derivative is \(x\sinh x\ge0\).

Finally,
\[
\beta\sum_{i,j}L_{ij}(E_i-E_j)^2|A_{ij}|^2
=\langle[A,[H_s,A]]\rangle_\rho
=2\langle W\rangle_\rho.
\tag{12}
\]
Equation (8) justifies this identity with the unbounded radius insertion. Combining (11) and (12) proves (9). \(\square\)

The contact in (9) is proportional to the first radius moment and has no independent \(N^2\) multiplicity factor. This is what makes the ordinary measured variance inexpensive at the planar normalization.

Combining (4) and (9) yields the exact finite-rank inequality
\[
\boxed{
\operatorname{Var}_\rho(U_s)
\le
\frac{s^2}{\beta^2N^2}\,\partial_s^2p_N
+\frac{\beta s^2}{6N^2}R_N.
}
\tag{13}
\]

## Logarithmic mass integral

**Theorem 2.** For every \(0<a\le1\), every \(N\ge2\), and every \(\beta\in I=[b,B]\),
\[
\boxed{
\begin{aligned}
\int_a^1\operatorname{Var}_{N,\beta,s}(U_s)\,\frac{ds}{s}
\le \frac1{N^2}\biggl[
\frac{2K_I+2\kappa_N\log(2/a)}{b^2}
+\frac{K_I+\kappa_N}{6}
\biggr].
\end{aligned}
}
\tag{14}
\]
In particular the right side is
\[
O_I(N^{-2})+O_I\!\left(N^{-3}\log(1/a)\right).
\tag{15}
\]

**Proof.** Fix \(\beta\) and suppress it from \(p_N\). Convexity and monotonicity give
\[
\begin{aligned}
\int_a^1s p_N''(s)\,ds
&=p_N'(1)-a p_N'(a)-p_N(1)+p_N(a)\\
&\le -a p_N'(a)+p_N(a)-p_N(1).
\end{aligned}
\]
The backward secant at \(a/2\) implies
\[
-a p_N'(a)\le2[p_N(a/2)-p_N(a)].
\]
Since \(p_N(a)\ge p_N(1)\),
\[
\boxed{
\int_a^1s p_N''(s)\,ds
\le2[p_N(a/2)-p_N(1)]
\le2K_I+2\kappa_N\log(2/a).
}
\tag{16}
\]

For the contact contribution, put \(g(s)=p_N(s)-p_N(1)\). Then (4) gives
\[
\beta\int_a^1s R_N(s)\,ds
=-\int_a^1s g'(s)\,ds
=a g(a)+\int_a^1g(s)\,ds.
\]
Use \(0\le g(s)\le K_I+\kappa_N\log(1/s)\). The endpoint logarithm and integrated logarithm combine exactly:
\[
a\log(1/a)+\int_a^1\log(1/s)\,ds=1-a.
\]
Thus
\[
\boxed{
\beta\int_a^1s R_N(s)\,ds
\le K_I+\kappa_N(1-a)\le K_I+\kappa_N.
}
\tag{17}
\]
Integrating (13) in \(ds/s\), and using \(\beta\ge b\), proves (14). \(\square\)

The estimate holds uniformly in the value of \(\beta\in I\). It bounds
\(\sup_{\beta\in I}\int_a^1\operatorname{Var}(U_s)\,ds/s\).
It does **not** bound
\(\int_a^1\sup_{\beta\in I}\operatorname{Var}(U_s)\,ds/s\).

## Full-sequence consequence at almost every mass

Fix any \(\beta>0\). Since the right side of (14) is summable in \(N\) for each fixed \(a>0\), Tonelli's theorem gives
\[
\sum_{N=2}^{\infty}
\operatorname{Var}_{N,\beta,s}(U_s)<\infty
\quad\text{for }ds/s\text{-almost every }s\in[a,1].
\tag{18}
\]
Taking the countable union over \(a=2^{-j}\) proves:

**Corollary 3.** For each fixed positive inverse temperature there is a null set
\(\mathcal E_\beta\subset(0,1]\) such that, for every
\(s\notin\mathcal E_\beta\),
\[
\boxed{
\operatorname{Var}_{N,\beta,s}(U_s)\longrightarrow0
\quad\text{along the full rank sequence}.
}
\tag{19}
\]
Equivalently, the original normalized radius observable
\(W/N^2\) self-averages at each such fixed mass.

No planar pressure limit was assumed to obtain (19). The center
\(\langle U_s\rangle_{N,\beta,s}\) is still allowed to oscillate with rank. Every convergent subsequence of these centers determines a point-mass subsequential limit of the actual measured law, but this does not show that different subsequences have the same center.

The statement has a useful quantitative version. For every \(0<r<1\), multiplication of (14) by \(N^r\) remains summable in rank. Consequently, outside a null set that may be chosen simultaneously for a countable set of such \(r\),
\[
\sum_N N^r\operatorname{Var}_{N,\beta,s}(U_s)<\infty,
\qquad
\operatorname{Var}_{N,\beta,s}(U_s)=o(N^{-r}).
\tag{20}
\]
Thus, for every \(\varepsilon>0\), the variance is
\(o(N^{-1+\varepsilon})\) at almost every fixed mass. This is a parameter-almost-everywhere rate, not a uniform-in-mass variance bound.

Chebyshev also gives, at every \(s\) for which (18) holds,
\[
\sum_N
\mathbb P_{N,\beta,s}\!\left(
|U_s-\langle U_s\rangle_{N,\beta,s}|>\delta
\right)<\infty
\qquad(\delta>0).
\tag{21}
\]
If the measurements at different ranks are placed on any common probability space with the specified marginals, the first Borel–Cantelli lemma then gives centered almost-sure convergence; no independence is required.

Uniformity of (14) in \(\beta\) permits integration over compact \(\beta\)-intervals. It follows that (18)–(19) hold for almost every pair \((\beta,s)\) with respect to \(d\beta\,ds/s\). They also hold simultaneously for any prescribed countable set of inverse temperatures outside one mass null set. An exceptional set valid for every inverse temperature is not established.

## Exceptional-set and infrared range

Let \(\mu\) denote logarithmic mass-square measure \(ds/s\). For \(\epsilon>0\), the finite-rank exceptional set obeys
\[
\boxed{
\mu\left\{s\in[a,1]:
\operatorname{Var}_{N,\beta,s}(U_s)>\epsilon
\right\}
\le
\frac1{\epsilon N^2}\biggl[
\frac{2K_I+2\kappa_N\log(2/a)}{b^2}
+\frac{K_I+\kappa_N}{6}
\biggr].
}
\tag{22}
\]
Thus macroscopic measured-radius fluctuations can occur only on sets of quantitatively small logarithmic mass measure at large rank. No bound on the number or location of these sets is inferred.

Equation (14) remains a finite-rank theorem when its lower endpoint depends on rank. For example:

- If \(\log(1/a_N)=O(N)\), the full integral remains \(O_I(N^{-2})\).
- If \(\log(1/a_N)=o(N^3)\), the full integral tends to zero.
- If \(\log(1/a_N)=O(N^{2-\epsilon})\) for some fixed \(\epsilon>0\), the integrals are summable in rank.

These are integrated fluctuation estimates. They do not imply pointwise concentration along an arbitrarily selected mass schedule \(s_N\), which could track a narrow exceptional region.

The \(N^{-3}\log(1/a)\) term has a natural calibration. For \(q_N=9(N-1)\) independent scalar oscillators with frequency \(m=\sqrt s\), the ordinary measured regulator-energy density has
\[
\operatorname{Var}(U_s)
=\frac{q_Nm^2}{8N^4}
\coth^2(\beta m/2)
\longrightarrow
\frac{q_N}{2\beta^2N^4}
\quad(m\downarrow0).
\tag{23}
\]
Integrating this limiting scale in \(ds/s\) produces order
\(N^{-3}\log(1/a)\). This is a solvable calibration, not a comparison identifying the BFSS state with independent oscillators.

## Polynomial radial observable

At a fixed mass outside \(\mathcal E_\beta\), the preceding attempt's exponential radius estimate gives uniform integrability of every fixed power of \(U_s\). Together with (19), it follows that for every fixed polynomial \(P\),
\[
\left\langle
\left|P(U_s)-P(\langle U_s\rangle)\right|^2
\right\rangle_{N,\beta,s}\longrightarrow0.
\tag{24}
\]
To justify this without a global Lipschitz assertion for \(P\), truncate to a fixed interval containing the uniformly bounded means. On that interval \(P\) is Lipschitz, and (19) applies. The complementary polynomial tail tends to zero by the actual exponential moment. Then enlarge the interval. Hence the generic-mass concentration concerns the actual radial observable and its fixed polynomial functions, rather than only a derivative of the partition function.

## Remaining thermodynamic question

This result separates two issues. At almost every fixed positive mass, the full Gibbs radius becomes sharply concentrated around a rank-dependent center. Selecting one common center, selecting one common angular or matrix law at that radius, and controlling the pressure itself remain rank-comparison problems.

The theorem also leaves exceptional masses and temperatures. Their null-measure character cannot replace the original problem's requirement at every sufficiently low temperature and all sufficiently small positive masses. Finally, neither self-averaging nor its logarithmic mass budget evaluates the low-energy entropy or the \(t^{14/5}\) coefficient.

