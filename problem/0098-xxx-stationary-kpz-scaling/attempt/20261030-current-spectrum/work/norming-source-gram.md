# Divergence of the physical norming-source Gram form

Date: 2026-10-31 (Asia/Shanghai). Status: analytic result from the pinned finite spectral identities. The conditional Haar integration and the band extension received a targeted check; this is not an independent review of the entire reference construction. No numerical calculation was performed.

## Result

The uniformly bounded cross-pole Gram estimate proposed in the reference does not hold, even for one fixed bounded spectral band. The obstruction comes from coherent transported spins and survives subtraction of the conserved total spin.

Use the iid-spin periodic Potapov ensemble of length \(L\). Its ordered real poles are \(\lambda_a\), and its rank-one positive residues are
\[
R_a=\frac{w_a}{2}(I+\boldsymbol m_a\cdot\boldsymbol\sigma).
\]
The source coefficient and physical-spin conditional projection are
\[
\alpha_a=1-\frac{2(1+\lambda_a^2)}{Lw_a},
\qquad
g_a=\alpha_a m_a^z
=\mathbb E[n_0^z\mid \lambda_1,\ldots,\lambda_L,R_a].
\tag{1}
\]
For a real compactly supported function \(f\) of bounded variation, define
\[
F_L(f)=\sum_{a=1}^L f(\lambda_a)g_a,
\qquad
A_f=\int_{\mathbb R}\frac{|f(\lambda)|^2}{1+\lambda^2}\,d\lambda.
\tag{2}
\]
Let \(P_1\) be the orthogonal projection onto
\(\operatorname{span}\{n_j^\beta:0\leq j<L,\ \beta=x,y,z\}\).

**Theorem.** If \(A_f>0\), then
\[
\boxed{
\liminf_{L\to\infty}L^{-1/2}
\|(I-P_1)F_L(f)\|_2^2
\geq
\frac{1}{9\pi^2}\sqrt{\frac{\pi}{3}}\,A_f.
}
\tag{3}
\]
Consequently the same lower bound holds for \(\|F_L(f)\|_2^2\), and also after subtracting only its projection onto the conserved total-spin vector.

On the other hand, the direct-sum mass and the physical-spin contact have the finite limits
\[
\boxed{
\begin{aligned}
\sum_a\|f(\lambda_a)g_a\|_2^2
&\longrightarrow \frac{A_f}{9\pi},\\
\langle n_0^z,F_L(f)\rangle
&\longrightarrow
\frac{1}{9\pi}\int\frac{f(\lambda)}{1+\lambda^2}\,d\lambda.
\end{aligned}}
\tag{4}
\]
In particular,
\[
\liminf_{L\to\infty}\frac{1}{\sqrt L}
\frac{\|F_L(f)\|_2^2}{\sum_a\|f(\lambda_a)g_a\|_2^2}
\geq\frac{1}{\sqrt{3\pi}}.
\tag{5}
\]

Taking \(f=\mathbf1_B\), where \(B\) is a nonempty bounded interval or a finite union of such intervals with positive length, directly rules out the suggested bound
\(\|F_B\|_2^2\leq C\sum_a\|g_{a,B}\|_2^2\)
with \(C\) independent of \(L\).
This does not disprove stationary KPZ scaling. It closes the specific route that would convert overlapping norming projections into physical modes by a bounded Gram estimate.

## Adopted input

All reference input is pinned to commit
[7b7fd2f](https://github.com/TheorySwampland/xxx-spin-chain/tree/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling).
The [thermodynamic norming-source note](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/thermodynamic-norming-source.md) supplies (1), the monotone eigenphase crossing identity, the compact-group moment-density estimate, and the exact covariance of the transported-axis field. Its equations (29a)–(29c) explicitly leave the cross-pole step open. Its final section proposes the bounded Gram inequality now excluded by (3).

The underlying finite spectral construction and simplicity of its poles are from the [positive Potapov ensemble](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/potapov-spin-ensemble.md).
The proof below supplies the missing passage from deterministic spectral parameters to the actual random poles. No independence of neighboring poles is assumed.

## Transported axes and the crossing formula

Write
\[
\theta(\lambda)=\pi-2\arctan\lambda,\qquad
\lambda=\cot(\theta/2),\qquad
C_\theta(n)=\cos(\theta/2)I-i\sin(\theta/2)n\cdot\sigma.
\]
For fixed physical spins, set
\[
U_j=C_\theta(n_{j-1})\cdots C_\theta(n_0),\qquad
X_j\cdot\sigma=U_j^\dagger(n_j\cdot\sigma)U_j,\qquad
Y_M=\sum_{j<M}X_j.
\tag{6}
\]
At each deterministic \(\lambda\), the \(X_j\) are iid uniform sphere vectors, and
\[
U_L=C_\theta(X_0)\cdots C_\theta(X_{L-1}),\qquad
F_L^{\mathrm{Pot}}(e^{i\theta})=e^{iL\theta/2}U_L.
\tag{7}
\]
The superscript distinguishes the Potapov matrix polynomial from the scalar trial \(F_L(f)\).

For an eigenline of this unitary matrix, let \(r\) be its Bloch vector and \(\varphi_r\) its eigenphase. The exact derivative and pole formulas are
\[
|\varphi_r'(\lambda)|
=\frac{L-r\cdot Y_L}{1+\lambda^2},\qquad
\alpha_a=\frac{\boldsymbol m_a\cdot Y_L(\lambda_a)}{L}.
\tag{8}
\]
All crossings have the same orientation. Their change-of-variables identity gives
\[
F_L(f)=
\int\frac{f(\lambda)}{1+\lambda^2}
\sum_{r}
\left[r_z(r\cdot Y_L)
-\frac{r_z(r\cdot Y_L)^2}{L}\right]
\delta_{2\pi}(\varphi_r-\pi)\,d\lambda.
\tag{9}
\]
This is an identity of crossing measures, or equivalently the limit obtained by first smoothing the periodic delta. Expectations and conditional expectations below are evaluated against continuous group-level moment densities. Thus (9) is not an assertion that a random pole can be substituted into an unconditioned iid-axis law.

## Conditional projection onto a macroscopic prefix

Fix \(0<\eta<1\), take \(M=\lfloor\eta L\rfloor\), and let
\(\mathcal F_M=\sigma(n_0,\ldots,n_{M-1})\).
At every deterministic \(\lambda\), conditioning on \(\mathcal F_M\) fixes \(Y_M\) and \(U_M\). The tail axes \(X_M,\ldots,X_{L-1}\) are still independent uniform vectors, independently of the prefix. Put \(n=L-M\),
\[
V_n=C_\theta(X_M)\cdots C_\theta(X_{L-1}),
\qquad
Z_n=\sum_{j=M}^{L-1}X_j.
\]
Then \(U_L=U_MV_n\) and \(Y_L=Y_M+Z_n\).

Uniformly on a compact real spectral set \(K\), the joint mass and first two moment measures of \((V_n,Z_n)\) have Haar densities
\[
\begin{aligned}
p_0(g)&=1+O_K(n^3\rho_K^n),\\
p_1^\beta(g)&=O_K(n^3\rho_K^n),\\
p_2^{\beta\gamma}(g)&=\frac n3\delta_{\beta\gamma}
+O_K(n^3\rho_K^n),
\end{aligned}
\qquad 0<\rho_K<1.
\tag{10}
\]
The estimates are uniform in \(g\). The proof is the same Fourier differentiation used in the reference: the nontrivial representation coefficient at \(t=0\) is
\[
c_d(\theta)I
=\frac{\sin(d\theta/2)}{d\sin(\theta/2)}I,
\]
and an order-\(p\) derivative of its \(n\)-fold product is bounded by
\(C_p n^p|c_d|^{n-p}\), for \(p\leq2\).
The bounds \(\sup_{d\geq2}|c_d|\leq\rho_K<1\) and
\(|c_d|\leq C_K/d\) make Fourier inversion absolutely convergent for all sufficiently large \(n\). The trivial representation gives exactly \(1,0,nI/3\).

Left multiplication by the fixed \(U_M\) leaves Haar measure unchanged. The conditional densities of \(Y_L\) and \(Y_LY_L^{\mathsf T}\), indexed by the terminal group element \(U_L=g\), therefore have leading terms
\[
Y_M,\qquad
Y_MY_M^{\mathsf T}+\frac n3I.
\tag{11}
\]
Their errors are bounded by a fixed polynomial in \(L\) times \(\rho_K^n\), uniformly in the physical prefix, because \(|Y_M|\leq M\).

For Haar \(g\), the eigenaxis is uniform on the sphere at fixed eigenangle. The combined eigenphase crossing density of \(e^{iL\theta/2}g\) is
\[
d_L(\lambda)=\frac{1-\cos(L\theta(\lambda))}{\pi}.
\tag{12}
\]
For each eigenline separately, the axis average of the quadratic term in (9) vanishes:
\[
\int_{S^2}r_z\left[(r\cdot Y_M)^2+\frac n3\right]\,d\sigma(r)=0.
\]
The linear term averages to \(Y_M^z/3\). Inserting (10)–(12) into the conditional expectation of (9) proves
\[
\boxed{
\mathbb E[F_L(f)\mid\mathcal F_M]
=\frac1{3\pi}\int
\frac{f(\lambda)}{1+\lambda^2}
[1-\cos(L\theta(\lambda))]Y_M^z(\lambda)\,d\lambda
+\mathcal R_{L,M},
}
\tag{13}
\]
where
\[
\|\mathcal R_{L,M}\|_\infty
\leq C_f L^q\rho_K^{L-M}
\tag{14}
\]
for some fixed finite \(q\).
For example a deliberately loose \(q=6\) follows directly from the moment bounds above. Uniform density estimates justify taking the smoothed crossing limit. For band indicators the identity follows by approximation at each fixed \(L\); the pole marginals have densities, so the finitely many boundary points cause no atom.

## Removing the determinant oscillation, including hard bands

Set
\[
w(\lambda)=\frac{f(\lambda)}{1+\lambda^2},
\qquad
h(\theta)=f(\cot(\theta/2)).
\]
The compact support of \(f\) makes \(h\) zero near both endpoints of \((0,2\pi)\), and its periodic extension has bounded variation.

For each fixed physical prefix, \(Y_M^z(\theta)\) is a trigonometric polynomial of degree at most \(M-1\): every factor in the corresponding adjoint rotation has degree one in \(\theta\). The exact covariance is
\[
\mathbb E[Y_M^z(\theta)Y_M^z(\phi)]
=\frac13\sum_{j=0}^{M-1}
\left(\frac{1+2\cos(\theta-\phi)}3\right)^j.
\tag{15}
\]
In particular its Fourier modes are orthogonal. If
\(Y_M^z(\theta)=\sum_{|r|\leq M-1}\widehat Y_r e^{ir\theta}\), then
\[
\mathbb E[\widehat Y_r\overline{\widehat Y_s}]=0\quad(r\ne s),
\qquad
\sum_r\mathbb E|\widehat Y_r|^2=M/3.
\tag{16}
\]

Bounded variation gives
\(|\widehat h_r|\leq C_f/(1+|r|)\).
For \(|r|\leq M-1\), the Fourier coefficient of \(h(\theta)\cos(L\theta)\) is therefore at most \(C_f/(L-M)\). Since
\(d\lambda/(1+\lambda^2)=-d\theta/2\), (16) yields
\[
\left\|\int w(\lambda)\cos(L\theta(\lambda))
Y_M^z(\lambda)\,d\lambda\right\|_2^2
\leq C_f\frac{M}{(L-M)^2}=O_{f,\eta}(L^{-1}).
\tag{17}
\]
This uses orthogonality of the random Fourier modes. A deterministic supremum estimate for a discontinuous band weight would not give the needed error.

Consequently, for every fixed \(0<\eta<1\),
\[
\boxed{
\mathbb E[F_L(f)\mid\mathcal F_M]
=\frac1{3\pi}Z_M(w)+o_{L^2}(1),
\qquad
Z_M(w)=\int w(\lambda)Y_M^z(\lambda)\,d\lambda.
}
\tag{18}
\]

## The coherent variance and its one-spin component

In real spectral coordinates, (15) becomes
\[
\mathbb E[Y_M^z(\lambda)Y_M^z(\mu)]
=\frac13\sum_{j<M}\rho(\lambda,\mu)^j,
\quad
\rho(\lambda,\mu)
=\frac{1+2\cos(\theta(\lambda)-\theta(\mu))}{3}.
\tag{19}
\]
On a compact spectral set the only locus with \(|\rho|=1\) is \(\lambda=\mu\), and
\[
\rho(\lambda,\mu)
=1-\frac{4(\lambda-\mu)^2}{3(1+\lambda^2)^2}
+O((\lambda-\mu)^3).
\]
The resulting approximate-identity limit is
\[
\boxed{
M^{-1/2}\|Z_M(w)\|_2^2
\longrightarrow
\sqrt{\frac\pi3}\int(1+\lambda^2)|w(\lambda)|^2\,d\lambda
=\sqrt{\frac\pi3}\,A_f.
}
\tag{20}
\]
For completeness, the \(j\)-th covariance integral has leading term
\[
\frac{\sqrt{3\pi}}{2\sqrt j}
\int(1+\lambda^2)|w(\lambda)|^2\,d\lambda.
\]
Its local Gaussian kernel has a uniform \(L^1\) bound after multiplication by \(\sqrt j\); away from the diagonal it decays exponentially. Approximation in \(L^2\), or translation continuity of \(w\), therefore extends the reference's smooth-test calculation to compactly supported bounded-variation \(w\). Summing \(j^{-1/2}\sim2\sqrt M\) and multiplying by \(1/3\) gives (20).

The coherent variance in (20) is not merely a total-spin component. Write
\[
r(\lambda)=\frac{1+2\cos\theta(\lambda)}3
=1-\frac{4}{3(1+\lambda^2)}.
\]
Conditioning on the fresh spin shows
\[
\mathbb E[n_\ell^\beta X_j^z(\lambda)]=0\quad(\ell\ne j),
\qquad
\mathbb E[n_j^\beta X_j^z(\lambda)]
=\frac{\delta_{\beta z}}3r(\lambda)^j.
\tag{21}
\]
For the same-site identity, average the preceding independent adjoint rotations; each has mean \(r(\lambda)I_3\).
Thus
\[
P_1Z_M(w)=\sum_{j<M}\xi_j n_j^z,
\qquad
\xi_j=\int w(\lambda)r(\lambda)^j\,d\lambda.
\tag{22}
\]
On a compact spectral support \(r_*=\sup|r(\lambda)|<1\), so
\[
\|P_1Z_M(w)\|_2^2
=\frac13\sum_{j<M}|\xi_j|^2
\leq\frac{\|w\|_1^2}{3(1-r_*^2)}=O_f(1).
\tag{23}
\]

Conditional expectation onto a set of sites commutes with \(P_1\) in the product spin measure. Applying \(I-P_1\) to (18), using contraction of conditional expectation, and then (20)–(23), gives
\[
\liminf_{L\to\infty}L^{-1/2}\|(I-P_1)F_L(f)\|_2^2
\geq
\frac{\sqrt\eta}{9\pi^2}\sqrt{\frac\pi3}\,A_f.
\tag{24}
\]
This holds for every fixed \(\eta<1\). Letting \(\eta\uparrow1\) after taking the limit proves (3). No estimate with a vanishing tail length has been used.

## Source mass, consequence, and remaining route

By rotational invariance and the exact conditional projection,
\[
\sum_a\|f(\lambda_a)g_a\|_2^2
=\frac13\mathbb E\sum_a f(\lambda_a)^2\alpha_a^2,
\quad
\langle n_0^z,F_L(f)\rangle
=\frac13\mathbb E\sum_a f(\lambda_a)\alpha_a^2.
\]
The reference's source density
\[
\frac{d}{d\lambda}\mathbb E\sum_a\alpha_a^2
\mathbf1_{\{\lambda_a\leq\lambda\}}
=\frac{1-\cos(L\theta(\lambda))}
{3\pi(1+\lambda^2)}
+O_K(L^3\rho_K^L)
\]
proves (4). The oscillatory integral vanishes for these bounded-variation tests. Dividing (3) by the first limit in (4) proves (5).

For any fixed such test, the static trial efficiency obeys
\[
\frac{|\langle n_0^z,F_L(f)\rangle|^2}{\|F_L(f)\|_2^2}
=O_f(L^{-1/2}).
\tag{25}
\]
The ratio is the static source-over-norm quantity; it is not itself a temporal resolvent bound. It explains why finite direct-sum slow-source mass cannot simply be inserted into a physical-spin variational principle.

The positive direct-sum temporal measure and its slow-frequency estimate in the reference remain valid. They concern overlapping conditional projections. What fails is the additional uniform Gram control for their unmodified sum. Subtracting the conserved total spin does not cure the failure, by (3).

A future norming-mode route must estimate a genuinely different trial: for example a covariance-weighted combination, a localized source with its induced dynamical cost, or a physical-momentum construction with controlled cross-pole cancellation. This note provides neither an upper asymptotic for the full Gram norm nor a whitening theorem. It does not identify a nonzero-momentum spin resolvent or the stationary KPZ profile.
