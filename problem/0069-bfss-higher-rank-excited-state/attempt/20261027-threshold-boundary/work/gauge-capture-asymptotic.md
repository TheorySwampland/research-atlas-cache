# Quartic capture and the endpoint positive point count

Source snapshot: `TheorySwampland/bfss-matrix-model@104716666422a5bb310d009b335baf713fea58a5`, unit `research/bfss-higher-rank-excited-states`. This continues the gauge capture result published in the current cache attempt at `608d15d`. Status: new analytic deduction from the explicitly inherited third-moment estimate, awaiting independent review. No remote mutation is performed by this route.

## Result

Let \(H_2\) be the specified relative, gauge-singlet SU(2) BFSS Hamiltonian. Include the full Clifford module and every rotation type. Put \(\rho=\langle X\rangle\). Define

\[
P_M^{\mathrm p,+}=\mathbf1_{(0,M]}(H_2)P_{\mathrm p}(H_2),
\qquad N_2^+(M)=\operatorname{rank}P_M^{\mathrm p,+}.
\]

Using only the inherited fixed third moment

\[
H_2\psi=E\psi,\quad E>0
\quad\Longrightarrow\quad
\|\langle X\rangle^3\psi\|
\le C(1+E)^4\|\psi\|,
\tag{1}
\]

the quartic-aware, gauge-invariant capture below proves the endpoint bound

\[
\boxed{N_2^+(M)\le C(1+M)^{18}.}
\tag{2}
\]

This counts full physical eigenspace multiplicity, not distinct energies or angular labels. The constant is finite and unevaluated. No limit in the order of a moment is taken. The result therefore strengthens the preceding \(36+\eta\) bound and removes its endpoint loss for the full positive point spectrum.

The key new auxiliary estimate concerns a complete spatial-and-momentum capture, without any BFSS eigenvector premise. If \(L\ge1\), \(R\ge L\), and dyadic radius \(r\le C R\) is assigned potential cutoff \(U\lesssim L+r\) and momentum scale \(K_r^2\asymp L+r\), then the total physical capture trace is at most

\[
\boxed{C\bigl(L^{18}+R^{27/2}\bigr).}
\tag{3}
\]

The quartic core contributes \(L^{18}\). The long commuting valley contributes at most \(R^{27/2}\). The inherited third moment captures every positive eigenvector below energy \(M\) within \(R\asymp(1+M)^{4/3}\), making both contributions of order \((1+M)^{18}\).

Consequently the full rank-three geometric threshold set has counting exponent 18 and dyadic threshold-free intervals of width at least \(cM^{-17}\). In the inherited complete-child current construction, the scalar positive margin on those intervals can be at least \(cM^{-35}\). These remain spectral geometry estimates, not a quantitative physical LAP estimate or a construction of a higher-rank eigenvalue.

## Provenance

Equation (1) is the \(q=3\) instance of [SU(2) point band energy budget](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-point-band-energy-budget.md), equation (2). That source gives the bound on every individual positive eigenvector, uniformly over the complete point band, including low ordinary rotation types. Its proof is inherited and is not independently audited here. This is the only inherited decay estimate required for (2).

The subsequent weighted-band consequence uses that source's corresponding estimate for each requested fixed moment. The threshold interval and scalar current consequence uses [fixed-rank regular energy window](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/fixed-rank-regular-energy-window.md), equations (23)–(25), at unchanged scope.

The preceding [gauge projection note](symmetry-route.md) proved a capture bound \(C(RK)^{24}\) on SU(2) physical states. It discarded the quartic potential when estimating the capture trace. Here the potential cutoff is retained, and its radius is chosen separately on each annulus. A single global cutoff at height \(M+R\) would only yield \(R^{18}\), recreating a moment-order loss; the local height \(M+r\) is essential to the endpoint.

Every calculation below is in the original ambient coordinates with the physical gauge projection. There is no singular gauge fixing, no restricted valley boundary condition, and no finite-dimensional Clifford truncation.

## SU(2) quartic geometry

Use the normalized generators \(t^a=\sigma_a/\sqrt2\), so \(\operatorname{Tr}(t^at^b)=\delta_{ab}\). Write \(X\) as a real \(9\times3\) matrix whose rows are the color vectors of the nine matrices, and whose columns are \(x_1,x_2,x_3\in\mathbb R^9\). The bosonic quartic term in the specified Hamiltonian is exactly

\[
U(X)=\sum_{I<J}|X_I\times X_J|^2
=\sum_{a<b}|x_a\wedge x_b|^2.
\tag{4}
\]

The equality is the sum-of-squared-minors identity. If \(G=X^tX\) has eigenvalues \(u_1\ge u_2\ge u_3\ge0\), then

\[
U=u_1u_2+u_1u_3+u_2u_3.
\tag{5}
\]

Define the nonnegative gauge inertia matrix

\[
\mathsf I_X=|X|^2I_3-X^tX.
\tag{6}
\]

Its eigenvalues are \(u_2+u_3,u_1+u_3,u_1+u_2\). In particular it can be singular on the rank-one commuting locus. No lower bound away from that locus is assumed.

The elementary derivative bound

\[
|\nabla U(X)|\le C|X|\sqrt{U(X)}
\tag{7}
\]

will control the added cutoff. To prove it, let \(Q(X)\) be the vector of all two-by-two minors. Then \(U=|Q|^2\), \(DQ(X)\) is linear in \(X\), and
\(\nabla U=2DQ(X)^*Q(X)\). The finite coefficient matrix of the minors has \(\|DQ(X)\|\le C|X|\), proving (7).

## Exact gauge Gaussian bound

Let \(a(X)\) be a real, compactly supported gauge-invariant multiplier with \(|a|\le1\), and let \(K>0\). For the full SU(2) physical space with finite Clifford fiber \(F_2\), set

\[
\mathcal A(a,K)=a\exp(\Delta_X/K^2)a.
\tag{8}
\]

It is positive and trace class. Exact Haar projection, followed by
\(|\chi_{F_2}(g)|\le\dim F_2\), gives

\[
\operatorname{Tr}_{\mathrm{phys}}\mathcal A(a,K)
\le C\dim F_2\,K^{27}
\int |a(X)|^2 J(X,K)\,dX,
\tag{9}
\]

where

\[
J(X,K)=\int_{SU(2)}
\exp\left(-\frac{K^2|X-\operatorname{Ad}(g)X|^2}{4}\right)dg.
\tag{10}
\]

This retains the actual fermion character before bounding it, so no sign or positivity of that character is assumed.

There is a uniform bound

\[
\boxed{J(X,K)\le C\det(I_3+K^2\mathsf I_X)^{-1/2}.}
\tag{11}
\]

To prove it, identify SU(2) with unit quaternions \(q=(q_0,v)\in S^3\). Haar probability is the normalized sphere measure. The adjoint rotation formula gives

\[
\frac14|X-\operatorname{Ad}(q)X|^2
=v^t\mathsf I_Xv.
\tag{12}
\]

Rotate the three imaginary quaternion coordinates so that
\(K^2\mathsf I_X=\operatorname{diag}(b_1,b_2,b_3)\), \(b_i\ge0\). Cover \(S^3\) by the four sets \(|q_j|\ge1/2\), \(0\le j\le3\). At least one coordinate of a unit quaternion satisfies this condition.

On the \(j=0\) patch, use \((q_1,q_2,q_3)\) as coordinates. The surface Jacobian is at most two on each sign sheet, so the Gaussian integral is bounded by

\[
C\prod_{i=1}^3\int_{-1}^{1}e^{-b_i t^2}dt
\le C\prod_{i=1}^3(1+b_i)^{-1/2}.
\]

On the \(j=1\) patch, use \((q_0,q_2,q_3)\). Its Jacobian is again bounded, and \(e^{-b_1q_1^2}\le e^{-b_1/4}\). Integrating the other two Gaussian coordinates gives
\(Ce^{-b_1/4}(1+b_2)^{-1/2}(1+b_3)^{-1/2}\), which has the same upper bound because \(e^{-b/4}\le C(1+b)^{-1/2}\). The remaining patches are identical after permuting indices. This proves (11), including zero eigenvalues of \(\mathsf I_X\).

Dropping the identity in (11) gives, almost everywhere,

\[
J(X,K)\le CK^{-3}(\det\mathsf I_X)^{-1/2}.
\tag{13}
\]

At a singular matrix this right side may be interpreted as infinity. The next estimate proves its local and relevant global integrability, so this relaxation introduces no discarded stratum.

## Quartic volume after gauge projection

For a fixed-width annulus \(|X|\asymp r\), \(r>0\), and \(S>0\), define

\[
V(r,S)=\int_{|X|\asymp r,\ U(X)\le S}
(\det\mathsf I_X)^{-1/2}\,dX.
\]

The new volume estimate is

\[
\boxed{V(r,S)\le C\min\{r^{24},S^{15/2}r^{-6}\}.}
\tag{14}
\]

The annulus constants are fixed. An inner ball of fixed radius obeys the corresponding first bound. A useful corollary, obtained by summing dyadic annuli, is

\[
\int_{U(X)\le S}(\det\mathsf I_X)^{-1/2}\,dX
\le CS^6.
\tag{15}
\]

Unlike unweighted Euclidean volume, this is the volume with the exact small-angle gauge weight supplied by (13).

### Largest-column coordinate

Partition the space into the three measurable sets where a specified column has largest norm; ties are harmless. On one such set write the largest column as \(z=sn\), with \(s>0\), \(n\in S^8\), and decompose the other columns as

\[
w_1=a_1n+v_1,\qquad w_2=a_2n+v_2,
\qquad v_1,v_2\in n^\perp\cong\mathbb R^8.
\tag{16}
\]

Since \(z\) is largest, \(|w_i|\le s\), hence \(|a_i|\le s\), \(|v|\le\sqrt2s\), where \(v=(v_1,v_2)\in\mathbb R^{16}\). The original quartic is

\[
U=s^2|v|^2+|w_1\wedge w_2|^2
\ge s^2|v|^2.
\tag{17}
\]

Thus \(U\le S\) gives \(|v|\le\sqrt S/s\).

There is also a lower bound for the gauge inertia determinant. From \(u_1\ge s^2\), \(u_1+u_2+u_3\le3s^2\), and

\[
U=u_1(u_2+u_3)+u_2u_3
\le(u_1+u_2+u_3)(u_2+u_3),
\]

equation (17) implies \(u_2+u_3\ge|v|^2/3\). Therefore

\[
\det\mathsf I_X
=(u_1+u_2)(u_1+u_3)(u_2+u_3)
\ge\frac13s^4|v|^2.
\tag{18}
\]

The Lebesgue measure in (16) is
\(s^8\,ds\,d\Omega(n)\,da_1\,da_2\,dv\). Fubini in \(z\) and then in the other columns justifies this expression; a varying frame in \(n^\perp\) changes no fiber Lebesgue measure. Equations (17)–(18) bound the integral by

\[
C\int_{s\asymp r}
s^8\,ds\cdot s^2\cdot s^{-2}
\int_{|v|\le\min(\sqrt2s,\sqrt S/s)}|v|^{-1}\,dv.
\tag{19}
\]

The sixteen-dimensional last integral is at most
\(C\min\{s,\sqrt S/s\}^{15}\). Since the largest column has
\(|X|/\sqrt3\le s\le|X|\), an ambient annulus gives \(s\asymp r\). This proves (14). In particular the factor \(|v|^{-1}\) is integrable at the commuting rank-one locus, so the derivation is valid through its singular stabilizer.

For (15), split at \(r=S^{1/4}\). The small-radius series in (14) sums to \(CS^6\), as does the large-radius series. The same estimate also follows directly by homogeneity once the integral at \(S=1\) is finite. No compactness theorem for the BFSS Hamiltonian is inferred from this finite quartic volume: the Yukawa term is retained separately in the capture argument.

## Trace on one annulus

If \(a\) is supported in \(|X|\asymp r\), \(U\le S\), equations (9), (13), and (14) give

\[
\boxed{\operatorname{Tr}_{\mathrm{phys}}\mathcal A(a,K)
\le C\dim F_2\,K^{24}
\min\{r^{24},S^{15/2}r^{-6}\}.}
\tag{20}
\]

All constants may absorb the fixed widths of the annulus and potential cutoff. The inner ball obeys the first term. For this problem \(\dim F_2=2^{24}\) is fixed and can be absorbed into \(C\).

The near-commuting normal thickness in (17) is \(\sqrt S/r\); at \(S\asymp r\) it is \(r^{-1/2}\). The power \(r^{-6}\) in (20) results from integrating that thin normal region with the exact gauge weight. Replacing it by the full ball volume would lose the new count.

## Dyadic capture lower bound

Fix \(M\ge0\), set \(L=1+M\), and initially choose any \(R\ge L\). Let \(\chi_R\) equal one in \(|X|\le R\), vanish outside \(|X|\le2R\), and have gradient at most \(C/R\). Let \(\{b_j\}_{j\ge0}\) be a real radial smooth squared partition of unity, with \(r_0=1\), \(r_j=2^j\) for \(j\ge1\). The first term has bounded support, each other term is supported in an annulus \(|X|\asymp r_j\), the enlarged supports overlap uniformly, and \(|\nabla b_j|\le C/r_j\). Put

\[
\gamma_j=\chi_Rb_j,\qquad
D_j=L+r_j,
\tag{21}
\]

and omit terms whose support does not meet \(B_{2R}\). This is a finite family, with \(r_j\le C R\),
\(\sum_j\gamma_j^2=\chi_R^2\), and \(|\nabla\gamma_j|\le C/r_j\) on its enlarged annulus.

Let \(\psi\) be a normalized actual positive eigenvector with \(E\le M\), and set
\(u_j=\gamma_j\psi\), \(m_j=\|u_j\|^2\). The ambient form localization identity is

\[
q_2[u_j]=E m_j+\tfrac12\|\nabla\gamma_j\,\psi\|^2.
\tag{22}
\]

The cutoff is gauge invariant and preserves the physical form domain. There is no additional gauge boundary term in the original ambient realization. Since \(U\ge0\) and \(\|V_F(X)\|\le C_F|X|\),

\[
\tfrac12\|\nabla u_j\|^2+\int U|u_j|^2
\le C D_jm_j+C r_j^{-2}n_j,
\tag{23}
\]

where \(n_j\) is the mass on an enlarged annulus. Its finite overlap gives \(\sum_j n_j\le C\), while \(\sum_jm_j\le1\). Thus

\[
\boxed{\sum_jD_j^{-1}
\left(\|\nabla u_j\|^2+\int U|u_j|^2\right)\le C.}
\tag{24}
\]

No logarithm of the number of annuli appears: the localization errors are summed with their actual shell masses.

Choose a fixed smooth \(0\le\vartheta\le1\) equal to one on \([0,1]\) and zero on \([2,\infty)\). Fix large constants \(A,B\), independently of \(M,R\), and set

\[
S_j=A D_j,\qquad K_j^2=B D_j,
\qquad a_j(X)=\gamma_j(X)\vartheta(U(X)/S_j).
\tag{25}
\]

The potential cutoff loses at most

\[
\sum_j\left(m_j-\|a_j\psi\|^2\right)
\le\sum_jS_j^{-1}\int U|u_j|^2\le C/A.
\tag{26}
\]

By (7), its derivative on the support of \(u_j\) satisfies

\[
|\nabla\vartheta(U/S_j)|\le C r_j/\sqrt{S_j}.
\tag{27}
\]

Indeed the derivative is supported where \(S_j\le U\le2S_j\), and \(|X|\le C r_j\) there. Therefore (24) gives

\[
\begin{aligned}
\sum_jK_j^{-2}\|\nabla(a_j\psi)\|^2
&\le\frac{C}{B}\sum_jD_j^{-1}\|\nabla u_j\|^2
+\frac{C}{AB}\sum_j\frac{r_j^2}{D_j^2}m_j\\
&\le C/B+C/(AB).
\end{aligned}
\tag{28}
\]

In particular the extra potential cutoff does not force a larger momentum scale than \(\sqrt{L+r_j}\).

Define the positive, gauge-invariant finite capture operator

\[
\mathcal C_{M,R}=
\sum_j a_j e^{\Delta/K_j^2}a_j.
\tag{29}
\]

It is trace class and \(0\le\mathcal C_{M,R}\le1\), since each heat operator is a positive contraction and \(\sum_j a_j^2\le\chi_R^2\le1\). Fourier functional calculus, \(e^{-t}\ge1-t\), and (26)–(28) imply

\[
\langle\psi,\mathcal C_{M,R}\psi\rangle
\ge\|\chi_R\psi\|^2-C/A-C/B-C/(AB).
\tag{30}
\]

Choose \(A\) first and \(B\) second, once and for all, so the displayed losses total at most \(1/8\). Whenever the radial capture satisfies \(\|\chi_R\psi\|^2\ge7/8\), the resulting lower bound is at least \(3/4\).

## Sum of the physical trace

Use (20) for each term in (29), with potential support \(U\le2S_j\). Absorbing the fixed \(A,B\) gives

\[
\operatorname{Tr}_{\mathrm{phys}}\mathcal C_{M,R}
\le C\sum_{r_j\le C R}(L+r_j)^{12}
\min\{r_j^{24},(L+r_j)^{15/2}r_j^{-6}\}.
\tag{31}
\]

The first bounded ball contributes at most \(CL^{12}\). Split the remaining dyadic sum into three regions:

1. For \(1\le r_j\le L^{1/4}\), the first term gives \(CL^{12}r_j^{24}\). Its geometric sum is at most \(CL^{18}\).
2. For \(L^{1/4}<r_j\le L\), the second term gives \(CL^{39/2}r_j^{-6}\). Its decreasing geometric sum is at most \(CL^{39/2}L^{-3/2}=CL^{18}\).
3. For \(L<r_j\le C R\), the second term gives \(Cr_j^{27/2}\). Its increasing geometric sum is at most \(CR^{27/2}\).

These ranges also cover \(L=1\) after changing the constant. This proves (3):

\[
\operatorname{Tr}_{\mathrm{phys}}\mathcal C_{M,R}
\le C\left(L^{18}+R^{27/2}\right).
\tag{32}
\]

There is no hidden factor proportional to \(\log R\), and no asymptotic claim about the sharp leading coefficient. Equation (32) is a uniform upper bound.

## Endpoint point count

Now use only the inherited third moment (1). For every normalized positive eigenvector at \(E\le M\),

\[
\int_{|X|>R}|\psi(X)|^2\,dX
\le R^{-6}\|\langle X\rangle^3\psi\|^2
\le C L^8R^{-6}.
\tag{33}
\]

Choose the common radius

\[
R=A_0L^{4/3},
\tag{34}
\]

with a fixed sufficiently large \(A_0\). Then every such eigenvector has radial capture at least \(7/8\) and hence satisfies (30) with lower bound \(3/4\).

For any finite orthonormal family \(\{\psi_k\}_{k=1}^n\) of actual positive eigenvectors below \(M\), Bessel's inequality for the positive trace-class operator gives

\[
\frac34n
\le\sum_{k=1}^n\langle\psi_k,\mathcal C_{M,R}\psi_k\rangle
\le\operatorname{Tr}_{\mathrm{phys}}\mathcal C_{M,R}
\le C\left(L^{18}+L^{(4/3)(27/2)}\right)
=CL^{18}.
\tag{35}
\]

This proves (2), including all eigenspace multiplicities. The moment input and localized equation were applied to each actual eigenvector before summing. No corresponding moment or eigenvalue identity was assumed for combinations at different energies.

Unlike the preceding unrestricted count, the proof uses only one fixed moment order. It therefore establishes the exponent 18 itself, rather than an arbitrary exponent strictly larger than 18. It does not establish a Weyl law, a lower counting bound, or sharpness of this exponent for BFSS.

## Band and threshold consequence

For every requested fixed \(s\ge0\), the inherited estimate
\(\|\rho^s\psi\|\le C_s(1+E)^{s+1}\|\psi\|\) and the new count give

\[
\begin{aligned}
\|\rho^sP_M^{\mathrm p,+}\|^2
&\le\|\rho^sP_M^{\mathrm p,+}\|_{\mathrm{HS}}^2\\
&=\sum_{E_k\le M}\|\rho^s\psi_k\|^2
\le C_s(1+M)^{2s+20}.
\end{aligned}
\]

Thus

\[
\boxed{\|\rho^sP_M^{\mathrm p,+}\|
\le C_s(1+M)^{s+10}.}
\tag{36}
\]

In particular the \(3/2\)-weighted point band has exponent \(23/2\). The same exponent applies to the inherited adapted generator \(A_2P_M^{\mathrm p,+}\), because
\(\|A_2u\|\le C(\|\rho Q_\alpha u\|+\|u\|)\), the charge preserves the complete point band, and its norm there is at most \(\sqrt M\). Ground projection contributions must still be supplied by their separate ground-state moment estimate; (36) concerns positive point spectrum.

For \(a,p>0\) with \(ap>18\), spectral counting gives

\[
(1+H_2)^{-a}P_{\mathrm p,+}(H_2)\in\mathcal S_p,
\tag{37}
\]

and the high-energy tail obeys

\[
\left\|(1+H_2)^{-a}\mathbf1_{(M,\infty)}(H_2)
P_{\mathrm p,+}(H_2)\right\|_{\mathcal S_p}^p
\le C_{a,p}(1+M)^{18-ap}.
\tag{38}
\]

The regularized positive point operator also belongs to weak Schatten class \(\mathcal S_{18/a,\infty}\), by inversion of the counting bound. Strong membership at \(ap=18\) does not follow. These are point-subspace statements, not compactness of the full resolvent.

For SU(3), the complete geometric threshold set is \(\Theta_3=\{0\}\cup\mathcal P_2\). Distinct positive energies are no more numerous than their full multiplicity. Therefore

\[
\#(\Theta_3\cap[0,M])\le C(1+M)^{18}.
\tag{39}
\]

Cutting \([M,2M]\) at its roots and taking the middle half of a largest component gives, for sufficiently large \(M\),

\[
\boxed{|I_M|\ge cM^{-17},\qquad
\operatorname{dist}(I_M,\Theta_3)\ge cM^{-17}.}
\tag{40}
\]

Roots outside the dyadic band are at least as far away as its relevant endpoint. The inherited smooth scalar current profile has size at least a fixed multiple of \(\operatorname{dist}(e,\Theta_3)^2/M\) after smaller-scale smoothing. Its margin on this interval can consequently be at least

\[
\boxed{cM^{-35}.}
\tag{41}
\]

The interval is an existence conclusion about exact spectral sets; it has not been numerically located. The original current construction still requires the exact parent-point projection and a nonquantitative continuous compact average. No bound on the norm of the physical LAP resolvent follows from (41).

## Remaining boundary

The new analytic ingredients are the exact gauge Gaussian estimate (11), the integrable quartic gauge volume (14), and the summed capture bound (32). They are proved here without a spectral premise. The BFSS endpoint count (2) additionally uses the inherited third moment (1), together with the specified Hamiltonian's localized eigenfunction identity and linear Yukawa bound.

The full Clifford fiber is retained throughout. Its character is bounded by its dimension to obtain an upper estimate; no cancellation in that character is needed. This proof does not compute an exact leading trace coefficient or claim a sharp BFSS asymptotic. It obtains a stronger count by retaining the physical quartic localization that the previous Gaussian ball bound omitted.

Nothing in the argument supplies a higher-rank analogue of the input moment estimate, a positive-energy eigenvector at rank three, or a bound above on its point spectrum. The original assertion in Atlas #69 remains unresolved.
