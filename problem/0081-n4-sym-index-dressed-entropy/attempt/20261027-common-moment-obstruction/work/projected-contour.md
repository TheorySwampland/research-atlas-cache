# A finite first-harmonic contour for the complete signed index

Date: 2026-10-28. Sixth continuation of the existing attempt. The change is to the **integration cycle**, not to the physical single-letter source. The full source and the original SU scalar are retained. The direction is not the full imaginary force, and need not decrease every measure's real action. A global dual inequality controls the resulting action over all probability measures.

## Statement

Keep the physical moduli and the independent four-angle box of the fifth continuation:
\[
 p=e^{-1/17+i\alpha},\quad x_j=e^{-1+i\beta_j},\quad q=x_1x_2x_3/p,
\]
\[
 \Omega_*:\quad |\alpha-0.3209109977740863|\le10^{-6},\qquad
 |\beta_j+1.6732632256093569|\le10^{-6}\quad(j=1,2,3).
\]
The decimals specify exact centers. Set
\[
 f_m=1-\frac{\prod_j(1-x_j^m)}{(1-p^m)(1-q^m)}=A_m+i b_m,
 \qquad \mathcal C=\exp\sum_{m\ge1}f_m/m.
\]
Let $V(\omega)$ be the complete real pressure from the preceding batch. The new actual finite-rank bounds are
\[
 \boxed{|\mathcal I_N(\omega)|\le
 \exp\left\{\frac{2053}{1000}N^2+15N\right\},\qquad
 N\ge2,\quad\omega\in\Omega_*.}
 \tag{1}
\]
The certified real-pressure witness still gives $V(\omega)>2.06147$, hence also
\[
 \boxed{|\mathcal I_N(\omega)|\le
 \exp\left\{N^2\left[V(\omega)-\frac{21}{2500}\right]+15N\right\}.}
 \tag{2}
\]
The safe decrement $21/2500=0.0084$ is 105 times the previous $1/12500$. The previous uniform numerical signed cap was $2.06168$; (1) gives $2.053$. These are local canonical bounds, not new coefficient-window bounds. The gravitational comparison near $0.306827$ has not been reached.

## The exact cycle and its Jacobian

For original real eigenangles write
\[
 \rho_N=N^{-1}\sum_j\delta_{\theta_j},\qquad
 z_m=\int e^{im\theta}\,d\rho_N,\qquad
 h_j=\operatorname{Im}(e^{i\theta_j}\overline{z_1}),\qquad
 \zeta_j=\theta_j+i\eta h_j,\quad \eta=1/125.
 \tag{3}
\]
This graph is smooth, periodic, permutation equivariant and common-rotation equivariant, including when $z_1=0$. No choice of $\arg z_1$ is needed in its definition. Moreover,
\[
 h_j=\frac1N\sum_k\sin(\theta_j-\theta_k),\qquad
 \sum_jh_j=0,\qquad |h_j|\le |z_1|\le1.
\]
Thus the determinant is preserved exactly. The homotopy obtained by replacing $\eta$ by $s\eta$, $0\le s\le1$, remains in the Fourier-analytic tube because
\[
 |\operatorname{Im}(\zeta_j-\zeta_k)|\le2\eta<1/17.
 \tag{4}
\]
The complete source Fourier series converges normally there. The finite Vandermonde is holomorphic; its zeros are not poles. Holomorphic contour deformation therefore preserves the exact U(N) integral, which equals the center-invariant SU integral with its original scalar factor. After deformation $P_{-m}$ is the holomorphic Laurent trace, not a conjugated deformed trace.

The real matrix $Dh$ is symmetric. Its off-diagonal entries are $-\cos(\theta_j-\theta_k)/N$, and each diagonal entry is the sum of the opposite off-diagonal terms. Each row has absolute sum at most two. Its eigenvalues are real and have modulus at most two, so
\[
 |\det(I+i\eta Dh)|\le \exp(2N\eta^2).
 \tag{5}
\]
The graph is embedded since its real parts are the original coordinates. Its Jacobian has no missing center factor; the center eigenvalue is one.

## Source variation with a variance remainder

For a general circle probability measure let
\[
 h_\rho(\theta)=\operatorname{Im}(e^{i\theta}\overline{z_1}),\qquad
 R(\rho)=\int h_\rho^2\,d\rho
 =\tfrac12|z_1|^2-\tfrac12\operatorname{Re}(\overline{z_1}^{\,2}z_2),
\]
\[
 D_1=\sum_{m\ge1}b_m(z_mz_{1-m}-\overline{z_m}z_{1+m}),\qquad
 T(\rho)=\operatorname{Re}(\overline{z_1}D_1).
 \tag{6}
\]
The complete imaginary force is
\[
 v_\rho(\theta)=-2\sum_{m\ge1}b_m
 \operatorname{Im}(e^{im\theta}\overline{z_m}).
\]
Its pairing with the chosen direction is
\[
 \int h_\rho v_\rho\,d\rho=-T(\rho).
 \tag{7}
\]
In particular the first real variation of the entire source action is **$+\eta N^2T$**. This sign is essential. There is no claim that $T$ is negative for every measure.

Define the all-mode tilted source norm
\[
 \mathcal A_\eta=\sum_{m\ge1}m|f_m|e^{2m\eta}.
\]
With the original $h_j$ fixed during the homotopy, put $d_{jk}=h_j-h_k$. The second derivative of the source action is bounded by
\[
 \mathcal A_\eta\sum_{j,k}d_{jk}^2
 =2N^2\mathcal A_\eta R(\rho_N),
\]
because $\sum_jh_j=0$. Integrating the second-derivative remainder gives
\[
 \operatorname{Re}(S_N(\zeta)-S_N(\theta))
 \le N^2[\eta T(\rho_N)+\eta^2\mathcal A_\eta R(\rho_N)].
 \tag{8}
\]
Unlike a sup-norm force remainder, (8) retains the actual displacement variance.

The executed interval calculation, including every omitted source mode, proves
\[
 \mathcal A_\eta<549,\qquad D_+:=\sum_m\max(A_m,0)<10,
 \qquad \log|\mathcal C|^{-1}<0.
 \tag{9}
\]
For clarity, the source tail uses $|f_m|\le15P^m$ for $m\ge2$, $P=e^{-1/17}$, already proved from the full balanced letter. With $q_\eta=P e^{2\eta}<1$,
\[
 \sum_{m\ge257}m|f_m|e^{2m\eta}
 \le15q_\eta^{257}\frac{257-256q_\eta}{(1-q_\eta)^2}.
 \tag{10}
\]
The head through 256 is bounded using outward complex intervals and rational upper square roots. The certified head and tail are below $547.262182290$ and $1.663091899$, respectively. For the scalar, the tail of $\sum A_m/m$ is bounded in absolute value by $15P^{257}/[257(1-P)]$; the resulting upper bound on $\log|\mathcal C|^{-1}$ is below $-4.23373331$. Thus (9) concerns the full SU scalar, not a removed normalization.

## Haar distortion without a force-derivative supremum

Rotate for the calculation only so $z_1=r\ge0$. Then
\[
 h_\rho(\theta)-h_\rho(\phi)
 =2r\cos\frac{\theta+\phi}{2}\sin\frac{\theta-\phi}{2}.
\]
Using $|\sin(x+iy)|^2=\sin^2x+\sinh^2y$ and $\log(1+u)\le u$ gives a pairwise logarithmic Vandermonde distortion at most
\[
 \eta^2r^2\cos^2\frac{\theta+\phi}{2}
 \left[\frac{\sinh(\eta r)}{\eta r}\right]^2.
\]
The chord singularity has canceled before integration. At coincident eigenangles the continuous ratio extension is used; the original and deformed Vandermonde factors both vanish. Averaging all ordered pairs and dropping the nonnegative diagonal correction yields
\[
 \Delta\log|\mathrm{Vandermonde}|^2
 \le N^2\eta^2 e^{2\eta}\frac{r^2+r^4}{4}.
 \tag{11}
\]
Here $\iint\cos^2[(\theta+\phi)/2]d\rho d\rho=(1+r^2)/2$. The factor $e^{2\eta}$ safely bounds $[\sinh(\eta r)/(\eta r)]^2$. The exact rational allowance
\[
 e^{2\eta}<63/62
 \tag{12}
\]
is checked by the interval arithmetic; it also follows from the positive atanh series.

## A variational majorant of the deformed action

Let
\[
 E(\rho)=\sum_{m\ge1}\frac{A_m-1}{m}|z_m|^2,
 \qquad G(\rho)=\frac{|z_1|^2+|z_1|^4}{4}.
\]
Infinite logarithmic energy gives $E=-\infty$. Equations (8)--(12) motivate the complete majorant
\[
 \Phi_\eta(\rho)=E(\rho)+\eta T(\rho)
 +549\eta^2R(\rho)+(63/62)\eta^2G(\rho).
 \tag{13}
\]
The central new arithmetic result is
\[
 \boxed{\sup_{\rho\in\mathcal P(\mathbb T)}\Phi_\eta(\rho)<2053/1000.}
 \tag{14}
\]
It covers the entire probability-measure space, including nonsymmetric measures and measures for which the first variation has the unfavorable sign. The proof is below. Applying (14) directly to an atomic empirical measure would be invalid because its logarithmic energy diverges; the finite-rank smoothing argument is stated separately.

## All-mode square completion and the degree-five certificate

Use the fifth continuation's valid positive weights $d_m\le(1-A_m)/m$ for $m\ge2$, and $\bar g\ge A_1-1$, on the whole phase box. For one continuously certified dual polynomial
\[
 2\sum_{m=2}^{48}s_m\cos(m\theta)-a-b\cos\theta\ge0
\]
let $u_m=s_m/d_m$ for $2\le m\le48$, and $u_m=0$ thereafter. Write
\[
 U(r)=\bar g r^2-a-br+c,\qquad
 c\ge\sum_{m=2}^{48}s_m^2/d_m,
\]
\[
 \delta_m=z_m-u_m\quad(m\ge2),\qquad
 Q=\sum_{m\ge2}d_m|\delta_m|^2.
\]
The exact dual square completion proves
\[
 E(\rho)\le U(r)-Q.\tag{15}
\]
The infinite positive tail is present in $Q$. The finite sequence $u$ need not be a probability measure.

Set $c_m=b_{m+1}-b_m$ and rotate so $z_1=r$. Absolute convergence yields
\[
 \operatorname{Re}D_1=D_0(r)+\sum_{m=2}^{49}\ell_m(r)\operatorname{Re}\delta_m
 +\operatorname{Re}\sum_{m\ge2}c_m\overline{\delta_m}\delta_{m+1},
\]
\[
 D_0(r)=(b_1+c_1u_2)r+\sum_{m=2}^{47}c_mu_mu_{m+1},
\]
\[
 \ell_2(r)=c_1r+c_2u_3,\qquad
 \ell_m=c_{m-1}u_{m-1}+c_mu_{m+1}\quad(3\le m\le49).
 \tag{16}
\]
The source and tail row checks from the fifth batch are re-executed. They prove the all-mode bound
\[
 \left|\sum_{m\ge2}c_m\overline{\delta_m}\delta_{m+1}\right|\le3Q.
 \tag{17}
\]
No force mode is truncated in (17).

Put $k=549\eta^2/2$ and $h=(63/62)\eta^2/4$. Inserting (15)--(17) into (13) gives
\[
 \Phi_\eta(\rho)\le B(r)-(1-3\eta r)Q
 +\sum_{m=2}^{49}t_m(r)\operatorname{Re}\delta_m,
\]
where
\[
 B(r)=U(r)+\eta rD_0(r)+kr^2(1-u_2)+h(r^2+r^4),
\]
\[
 t_2(r)=(\eta c_1-k)r^2+\eta c_2u_3r,
 \qquad t_m(r)=\eta r\ell_m\quad(m\ge3).
\]
Because $1-3\eta r\ge1-3/125>0$, completing squares once more gives
\[
 \Phi_\eta(\rho)\le B(r)+\frac{\sum_{m=2}^{49}t_m(r)^2/d_m}{4(1-3\eta r)}.
 \tag{18}
\]
This is a rational function of a single first moment, with a degree-five numerator after clearing its positive denominator.

For the target $C=2053/1000$, define the polynomial
\[
 \mathcal Q_i(r)=(C-B_i(r))(1-3\eta r)
 -\frac14\sum_{m=2}^{49}t_{i,m}(r)^2/d_m.
 \tag{19}
\]
There are 23 inherited degree-48 rational dual candidates plus the zero dual. Their continuum nonnegativity is re-certified with the original outward angular interpolation check; no floating optimizer value is adopted. For each of 1000 rational panels covering $0\le r\le1$, one candidate's degree-five polynomial (19) has all six Bernstein coefficients strictly positive. Thus (19) is positive throughout every panel, uniformly over all four physical phases. The 6000 lower coefficient bounds are positive, with safe minimum
\[
 19758601/250000000000>0.
\]
The coefficient intervals are computed from the same complete physical source; independence of interval coordinates only enlarges the certified set. This proves (14) over the whole first-moment interval and all genuine measures. Candidate selection at a panel midpoint is only a search step; the Bernstein check, not that midpoint, proves the continuous inequality.

## Finite-rank transfer with every smoothing cost

For $N\ge2$, let $s=1-1/N$ and Poisson-smooth the empirical measure by $\nu_m=s^{m/2}z_m$. The probability Haar eigenvalue density obeys
\[
 \log\left[\frac1{N!}\prod_{j<k}|e^{i\theta_j}-e^{i\theta_k}|^2\right]
 \le-N^2\mathcal H(\nu)+\frac32N,
 \quad \mathcal H(\nu)=\sum_{m\ge1}|\nu_m|^2/m.
 \tag{20}
\]
For completeness, $|1-se^{ix}|^2\ge s|1-e^{ix}|^2$ gives the off-diagonal comparison. The diagonal contributes $-N\log(1-s)=N\log N$. The elementary bounds $\log N!\ge N\log N-N+1$ and $-\log(1-1/N)\le1/(N-1)$ give the cost $3N/2$. This includes the Weyl normalization.

Replacing the original real source by its value at $\nu$ costs at most $ND_+<10N$, since $1-s^m\le m/N$; negative real coefficients remain favorable. For the additional functionals, exact moment degrees give
\[
 |T(\rho_N)-T(\nu)|\le\frac{B_1+B_0/2}{N}<\frac{386}{N},
\]
\[
 |R(\rho_N)-R(\nu)|\le\frac{3}{2N},\qquad
 |G(\rho_N)-G(\nu)|\le\frac{3}{4N}.
 \tag{21}
\]
Here $B_0=2\sum|b_m|<28$ and $B_1=2\sum m|b_m|<372$ are re-certified complete source bounds. To verify the first line, use
\[
 T=b_1|z_1|^2+\sum_{m\ge1}c_m
 \operatorname{Re}(\overline{z_1}\overline{z_m}z_{m+1}).
\]
Under smoothing its two types of monomials acquire factors $s$ and $s^{m+1}$. Therefore the cost is bounded by $[|b_1|+\sum(m+1)|c_m|]/N\le(B_1+B_0/2)/N$. The monomials in $R$ acquire factors $s,s^2$; those in $G$ do likewise. These prove the remaining lines of (21).

Combining (5), (8), (11), and (20)--(21), and using the original scalar $|\mathcal C|^{-1}<1$, gives
\[
 |\mathcal I_N|\le
 \exp\left\{N^2\sup_\rho\Phi_\eta(\rho)+NK_\eta\right\},
\]
\[
 K_\eta\le\frac32+10+386\eta+
 \eta^2\left(\frac32\,549+\frac34\frac{63}{62}+2\right)
 =\frac{56733413}{3875000}<15.
 \tag{22}
\]
This proves (1). The independently positive Jackson mixture is re-evaluated in the new verifier and still gives $V>206147/100000$. Since $206147/100000-2053/1000>21/2500$, equation (2) follows. The lower witness is never interpreted as a signed-index lower bound.

## Verification and limitation

The standard-library verifier is [projected_contour_certificate.py](../script/projected_contour_certificate.py); its executed [output](../output/projected-contour-certificate.json) reports PASS. It checks the exact Git blobs of the three unchanged dependencies, re-encloses the source, re-certifies the finite dual positivity and infinite Jacobi tail, covers the full first-moment interval, and re-evaluates the positive pressure witness. It also certifies the complete source tail, SU factor and every displayed finite-rank constant.

An independent Gaussian-rational finite-fixture [check](../script/projected_identity_check.py) verifies the sign and rank normalization of the source derivative, the determinant constraint, the exact Haar diagonal correction, and the symmetric Jacobian identities for ranks 2 through 7. Its [output](../output/projected-identity-check.json) reports PASS. These regressions are not a substitute for the general analytic proof above.

The source's homology and normalization framework is pinned to batch 58; the general deformation and estimates for the present direction have been re-derived here, rather than substituting the new step into an inapplicable full-force formula. The original full-force and single-global-curvature obstruction remain statements about their own functionals. Changing the deformation direction does not contradict them.

The frozen physical moduli and the small phase box remain essential. Complex conjugation gives the same norm bound on the reflected phase box, but neither box covers the full phase torus. The original local coefficient-window entropy proposition is unresolved, and its inherited benchmark $8.133312$ is unchanged. Stronger multi-directional or finite-product contour certificates must still keep their complete source, collision and homology conditions.
