# Identifying a possibly collapsed limit by two truncations

## Theorem

Use \(T=\operatorname{tr}_0 g,\ Z=\operatorname{tr}_g g_0,\ \rho=(\omega^3/\omega_0^3)^{1/2}\), and the balanced trace \(H=\rho Z\) from [the mass estimate](mass.md). On a sequence of [Atlas solutions](../source.md) suppose
\[
 \boxed{\qquad
 a(1+\|R_g\|_{\infty,g})\to0,\quad
 \sup_n\int T\log(e+T)dV_0<\infty,\quad
 \lim_{L\to\infty}\sup_n L\int_{\{H>L\}}H\,dV_0=0 .
 \qquad}
 \tag{1}
\]
Then on a tail the solutions are exactly the local pairs.

In particular it suffices to bound the single integral
\[
 \int H^2\log(e+H)dV_0
 \tag{2}
\]
uniformly, in addition to small \(a(1+\|R_g\|_\infty)\). Indeed \(T\le 3H^2\). The statement with a threshold depending only on the data and the bound follows by contradiction. There is no restriction on a separate inverse moment or on the infimum of \(\rho\). This is a paper proof of a conditional result.

The argument also works if the \(T\)-condition is replaced by uniform integrability of \(T\) together with the following assumption on weak \(L^1\) subsequential limits. Each such limit of \(\omega\) differs from \(\omega_0\) by the exterior derivative of some fixed-background \(L^2\) one-form. We prove the existence of that primitive under (1).

## Information from the unweighted equation

Put \(\Psi=\rho^{-1}\omega^2/2,\ d\mu=\rho\,dV_0,\ u=-\log\rho\) and \(m=1+\|R_g\|_\infty\). As before \(\omega_0\wedge\Psi=H\,dV_0\) and \(d\Psi=0\). The tail bound implies \(\sup_n\int H\,dV_0<\infty\) and the stronger property
\[
 \sup_n\int_A H\,dV_0=o(\sqrt{|A|})\qquad (|A|\to0),
 \tag{3}
\]
where \(|A|\) is the fixed volume. In fact split at \(H=\delta/\sqrt{|A|}\), then take first \(|A|\to0\) and then \(\delta\downarrow0\). This is (6) of [the mass proof](mass.md).

The curvature and projection estimates (7)–(9) there need only the integral of \(H\). We have
\[
 \int \left(|\mathcal T|_g^2+a|F_h|^2+a|R_g|^2\right)d\mu=o(1),
 \quad
 |du|_g\le C|\mathcal T|_g,\quad
 \int |\Delta_g u|\,d\mu=o(1).
 \tag{4}
\]
The last assertion uses the pointwise scalar equation, including \(|\Lambda_g R_g|^2\le 3|R_g|^2\). Since \(\int T\,dV_0\) is fixed, \(\int|d\sqrt\rho|_0dV_0=o(1)\), as after (10) of that proof. The inequality \(\rho^{2/3}\le T/3\) bounds \(\sqrt\rho\) in \(L^{4/3}\). By Poincaré, after extraction
\[
 \rho\longrightarrow c\ge0\quad\text{in measure}.
 \tag{5}
\]
At this stage the total integral of \(\rho\) is not used.

## A derivative estimate on each high shell

The identity section \((TX,g)\to(TX,g_0)\) and the [lower bound on the Chern mean](estimate.md) give
\[
 \Delta_g\log Z\ge-C Z-C a|R_g|^2 .
\]
The source \(g\) contributes the mean with positive sign, and the target \(g_0\) costs \(C Z\). Thus \(\log H=\log Z-u\) satisfies the same inequality with an additional error \(-|\Delta_g u|\). Test with a smooth nondecreasing function of \(\log(H/L)\), zero below \(-\log 2\), one above \(\log 4\), with derivative bounded below by a positive constant on \([0,\log 2]\). By divergence in \(d\mu\),
\[
 \int_{L\le H\le 2L}|d\log H|_g^2d\mu
 \le C\int_{H>L/2}H\,dV_0+o_n(1).
 \tag{6}
\]
All subsequent limits in \(n\) are taken at fixed cutoffs.

Fix a smooth cutoff \(\chi\), one up to one, zero from two on, with \(0\le\chi\le1\). Use the two independent truncations
\[
 \Omega_K=\chi(H/K)\omega,\qquad P_L=\chi(H/L)\Psi .
\]
The symbol \(\Omega_K\) here is a truncated real \((1,1)\)-form. For a covector \(\xi\) the two conversions are
\[
 |\xi\wedge\Psi|_0^2\le C H\rho|\xi|_g^2,\qquad
 |\xi\wedge\omega|_0^2\le C T H\rho|\xi|_g^2.
 \tag{7}
\]
For the first, in the background frame diagonalizing \(g\), the only surviving coefficient for the \(i\)-th component of \(\xi\) is \(\rho/\lambda_i\), whose square is at most \(H\rho/\lambda_i\). For the second use \(|\xi\wedge\omega|_g\le C|\xi|_g\) and (10) of [the mass proof](mass.md) for three-forms. In particular \(T H\le C H^3\).

It follows that
\[
 \begin{split}
 \limsup_n\|dP_L\|_{2,0}^2
   &\le C L\sup_n\int_{H>L/2}H\,dV_0=o_L(1),\\
 \limsup_n\|d\Omega_K\|_{1,0}
   &\le C K\sup_n\int_{H>K/2}H\,dV_0=o_K(1).
 \end{split}
 \tag{8}
\]
Indeed the first uses closedness of \(\Psi\) and (6). In the second, the term \(\chi d\omega\) tends to zero in \(L^1\) for each fixed \(K\) by (4) and the three-form conversion with \(H\le2K\). For the cutoff derivative, Cauchy–Schwarz gives the product of the square root in (6) with \((C\int_{K\le H\le2K}H^3dV_0)^{1/2}\). This proves (8). In particular no global \(L^1\) smallness of \(d\omega\) is required.

## The positive closed limit

Uniform integrability gives a weak \(L^1\) limit \(\eta\) of \(\omega\) on a subsequence. It is positive semidefinite and its harmonic projection is \(\omega_0\). For positive integer \(K,L\), take a diagonal subsequence with weak-* \(L^\infty\) limits
\[
 \Omega_K\rightharpoonup\eta_K,\qquad P_L\rightharpoonup Q_L .
\]
These bounds at fixed cutoffs follow from \(T\le3H^2\) and \(|\Psi|_0\le C H\). We have
\(\|\eta_K-\eta\|_{1,0}\to0\) as \(K\to\infty\) by uniform integrability and the small volume where \(H>K\). Also \(d\eta=0\) distributionally by (8), and \(\|dQ_L\|_{2,0}=o_L(1)\) by weak lower semicontinuity.

We need a representation
\[
 \eta=\omega_0+d\alpha,\qquad \|\alpha\|_{2,0}<\infty .
 \tag{9}
\]
Here are details under the trace entropy bound in (1). With \(t=\operatorname{tr}_0\eta\), convexity gives \(\int t\log(e+t)dV_0<\infty\) by lower semicontinuity. Positivity and closedness of \(\eta\) imply
\[
 \int_{B_0(x,s)}t\,dV_0\le C s^4.
 \tag{10}
\]
In a holomorphic chart, for smooth positive closed \((1,1)\)-forms this follows by monotonicity of \(s^{-4}\int_{|w|<s}\eta\wedge(D_c|w|^2)^2\), whose difference on nested balls is the integral of \(\eta\wedge(D_c\log |w|^2)^2\) on the annulus by Stokes. Local convolution on slightly smaller charts preserves positivity and closedness, giving (10) by approximation. The uniform constant follows from the total mass and fixed chart margins.

Use a smooth partition of unity and nonnegative approximate identities in charts. Extend each compactly supported partition summand by zero and convolve at spatial scale \(s\) inside a larger chart. Their sum \(t_s\) satisfies (10) uniformly by translating balls and using the original bound in slightly larger charts, and has uniformly bounded entropy by Jensen and finite overlap. Apply the same chart smoothing to the coefficients of \(\eta\) in local frames, denoting the result by \(\eta_s\). We have \(|\eta_s|_0\le C t_s\) and convergence to \(\eta\) in \(L^1\). No closedness of \(\eta_s\) is needed.

Write \(M_0\) for the background Hardy–Littlewood maximal operator. The positive kernel \(1+\operatorname{dist}_0^{-4}\) applied to \(t_s\) is bounded pointwise by \(C(1+\log(e+M_0t_s))\). Indeed on each dyadic annulus of radius \(r'\le1\) the contribution is \(O(\min(1,(r')^2M_0t_s))\) by (10) and the definition of the maximal operator. The weak \((1,1)\) estimate gives a uniform bound on \(\int (e+M_0t_s)^{1/2}dV_0\). Thus
\[
 \int t_s\log(e+M_0t_s)dV_0\le C
\]
by \(xy\le x\log x-x+e^y\) with \(y=\tfrac12\log(e+M_0t_s)\).

The fixed Hodge Green operator \(G_d\) has kernel bounded in norm by \(C(1+\operatorname{dist}_0^{-4})\) by the six-dimensional Green estimate. Therefore
\[
 \|d^*G_d\eta_s\|_2^2\le\langle\eta_s,G_d\eta_s\rangle\le C .
\]
Weak passage gives \(d^*G_d\eta\in L^2\), and this is the required \(\alpha\) since \(\eta\) is closed with harmonic part \(\omega_0\). This proves (9).

## The order of the two limits

We prove
\[
 \lim_n\int H\,dV_0=3c\operatorname{Vol}_0(X)
 \tag{11}
\]
after taking a subsequence on which the left side converges. Neither weak convergence of \(\omega\) and \(\Psi\) nor convergence in measure of the volume factor by itself justifies the pairing.

Fix \(L\), then take \(K>2L\). Since the supports are nested,
\[
 \int \Omega_K\wedge P_L=3\int\chi(H/L)\rho\,dV_0.
 \tag{12}
\]
The right side is independent of \(K\). Moreover
\(\chi(H/L)(\rho-c)\to0\) in \(L^1\) at fixed \(L\) by (5) and \(\rho\le H^3/27\). Thus the distance of its right side from \(3c\operatorname{Vol}_0(X)\) in the limit superior is at most \(3c\sup_n|\{H>L\}|\), tending to zero with \(L\).

For fixed \(K\) split
\[
 \Omega_K=H_0\Omega_K+d\alpha_{n,K}+e_{n,K},\quad
 \alpha_{n,K}=d^*G_d\Omega_K,\qquad e_{n,K}=d^*G_d d\Omega_K .
\]
The primitive converges strongly in \(L^2\) to \(d^*G_d\eta_K\) by compactness of the order-minus-one operator at this fixed cutoff. The harmonic summand converges smoothly. The coexact summand satisfies
\[
 \limsup_n\|e_{n,K}\|_{1,0}=o_K(1)
\]
by (8) and the integrable order-minus-one kernel. In its pairing with \(P_L\) it costs \(C L\,o_K(1)\). For the remaining summands move the derivative of \(\alpha_{n,K}\) to \(P_L\), whose exterior derivative converges weakly in \(L^2\) to \(dQ_L\) by (8). Hence the pairing of the harmonic and exact parts converges to their pairing for \(\eta_K,Q_L\). Adding the coexact part of \(\eta_K\) costs at most \(C L\,o_K(1)\) as well, since it is the weak \(L^2\) limit of \(e_{n,K}\) at fixed \(K\). We have obtained
\[
 \limsup_n\left|\int\Omega_K\wedge P_L-\int\eta_K\wedge Q_L\right|
 \le C L\,o_K(1).
\]
Stokes in this calculation with \(Q_L\in L^\infty,\ dQ_L\in L^2\) is valid by approximation. Let \(K\to\infty\) now, using \(\eta_K\to\eta\) in \(L^1\). We get
\[
 \lim_n 3\int\chi(H/L)\rho\,dV_0=\int\eta\wedge Q_L.
\]
Next apply (9), obtaining
\[
 \left|\int(\eta-\omega_0)\wedge Q_L\right|
 \le C\|\alpha\|_2\|dQ_L\|_2=o_L(1).
\]
To justify this last integration by parts one may smooth \(\alpha\) by fixed Hodge heat flow, which commutes with \(d\). It converges in \(L^2\) on \(\alpha\) and in \(L^1\) on \(d\alpha=\eta-\omega_0\) by the smooth heat kernel approximation on the compact background. Finally \(\int\omega_0\wedge Q_L=\lim_n\int\chi(H/L)H\,dV_0\), and the discarded tails tend to zero uniformly. Combining these bounds with (12) gives (11).

## Conclusion

The fixed integral of \(T\), uniform integrability of \(T\), and \(H\ge\sqrt{T/3}\) imply \(c>0\) by (11). The inequalities \(H\ge3\rho^{1/3}\) and \(T\ge3\rho^{2/3}\) imply \(c\ge c^{1/3}\) and \(1\ge c^{2/3}\), respectively, by Fatou. Thus \(c=1\). As in [the mass argument](mass.md), the integral of \(T-3\rho^{2/3}\) tends to zero and \(\omega\to\omega_0\) in measure. The relative coercivity proof (12)–(13) there needs only (3) and convergence in measure. The bounded bundle test then gives equality to the local pair. This proves the theorem.

In particular an extra sequence with small dimensionless curvature must have the integral in (2) tending to infinity. The estimate gives no bound for it or for dimensionless curvature on an arbitrary sequence of solutions.
