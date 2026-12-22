# Bosonic compression gap

## Scope and provenance

The source [bosonic heat bound](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/bosonic-heat-bound.md), equations (2) and (6), already implies an extensive bosonic ground-energy lower bound: its heat estimate holds at every positive inverse temperature, so choosing one sufficiently large fixed inverse temperature gives \(\inf\sigma(H_{\rm bos})\ge cN^2\). An existential extensive bosonic gap is therefore not new.

This note gives a shorter comparison with an explicit constant, sharpens the coefficient in the source trace-norm form estimate by a factor two, and applies it to the newly identified [extreme fermion compression](balanced-spin-compression.md). It yields a mass-independent gap and finite massless heat trace for that actual fourteen-Majorana compression. It also gives a multiplicative block-form comparison for the original sixteen-Majorana operator when \(Nm\) is large. These are auxiliary comparisons; the full BFSS low-temperature energy coefficient and planar uniqueness remain undetermined.

## Bosonic operator

Put \(d=N^2-1\), \(N\ge2\), and let \(\mathfrak h_N\) be the real traceless Hermitian matrices with metric \(\operatorname{Tr}(dX)^2\). On \(L^2(\mathfrak h_N^9)\), define

\[
T_I=-\frac1{2N}\Delta_{X_I},\qquad
T=\sum_I T_I,\qquad
V_{IJ}=\frac N2\|[X_I,X_J]\|_{\rm HS}^2,\qquad
H_{\rm bos}=T+\sum_{I<J}V_{IJ}.
\tag{1}
\]

These are the positive closed forms of the original prescribed Hamiltonian, with the fermion term omitted.

**Theorem.** On the full scalar Hilbert space, without a gauge projection,

\[
\boxed{
H_{\rm bos}\succeq N\sum_{I=1}^9\operatorname{Tr}|X_I|,
\qquad
\operatorname{Tr}e^{-\beta H_{\rm bos}}
\le e^{63d}\beta^{-27d/2},
\qquad \beta>0,
}
\tag{2}
\]

and consequently

\[
\boxed{\inf\sigma(H_{\rm bos})\ge18e^{-6}d.}
\tag{3}
\]

The heat exponent in (2) is not claimed to improve the source heat theorem at every temperature. The source retains part of the quartic potential and has a different, smaller exponent. Equation (2) is a convenient all-temperature upper bound with a completely explicit constant.

## Transverse oscillator allocation

For each \(I\), allocate

\[
L_I=\frac18\sum_{J\ne I}T_J
+\frac12\sum_{J\ne I}V_{IJ}.
\tag{4}
\]

Each kinetic term occurs eight times with weight \(1/8\), and each unordered potential pair occurs twice with weight \(1/2\). Hence \(\sum_I L_I=H_{\rm bos}\) exactly.

There are no \(X_I\) derivatives in \(L_I\). Freeze \(X_I\), diagonalize it with eigenvalues \(\lambda_1,\ldots,\lambda_N\), and write each transverse off-diagonal entry as \((u+iv)/\sqrt2\). The two real coordinates are orthonormal in the Hilbert–Schmidt metric. Their part of \(L_I\), for one \(J\ne I\) and one pair \(a<b\), is

\[
-\frac1{16N}(\partial_u^2+\partial_v^2)
+\frac N4(\lambda_a-\lambda_b)^2(u^2+v^2).
\tag{5}
\]

Each real oscillator has ground energy \(|\lambda_a-\lambda_b|/8\), so the pair contributes \(|\lambda_a-\lambda_b|/4\). Summing the eight transverse matrices gives

\[
L_I\succeq2\sum_{a<b}|\lambda_a-\lambda_b|.
\tag{6}
\]

The tracefree diagonal kinetic coordinates are nonnegative and may be omitted. Zero eigenvalue gaps cause no problem. Diagonalization is only an orthogonal change in each frozen transverse fiber, so it creates no differentiated moving-frame term.

Since \(\sum_a\lambda_a=0\),

\[
2\sum_{a<b}|\lambda_a-\lambda_b|
=\sum_{a,b}|\lambda_a-\lambda_b|
\ge\sum_a\left|N\lambda_a-\sum_b\lambda_b\right|
=N\sum_a|\lambda_a|.
\tag{7}
\]

Integrating the fiber inequality and summing \(I\) proves the first part of (2). Since also \(H_{\rm bos}\succeq T\), averaging gives

\[
H_{\rm bos}\succeq
K:=\frac12T+\frac N2\sum_I\operatorname{Tr}|X_I|.
\tag{8}
\]

The right side is confining and has compact resolvent. Thus so does \(H_{\rm bos}\), by compact embedding of its stronger form domain.

## Trace-norm integral with its measure

Let

\[
\mathcal I_N
=\int_{\mathfrak h_N}e^{-N\operatorname{Tr}|X|}\,dX.
\]

The required finite-rank bound is

\[
\boxed{\mathcal I_N\le e^{6d}N^{-d/2}.}
\tag{9}
\]

First work on all Hermitian matrices, of real dimension \(N^2\). For the Hilbert–Schmidt Euclidean measure, the Weyl normalization is

\[
\int f(X)\,dX
=c_N\int_{\mathbb R^N}f(\operatorname{diag}\lambda)
\prod_{a<b}(\lambda_a-\lambda_b)^2\,d\lambda,
\qquad
c_N=\frac{(2\pi)^{N(N-1)/2}}{\prod_{j=1}^Nj!}.
\tag{10}
\]

Eigenvalues are integrated over the whole space, not an ordered chamber. The constant is fixed by the Gaussian identity: the matrix integral of \(e^{-\operatorname{Tr}X^2/2}\) equals \((2\pi)^{N^2/2}\), and the eigenvalue integral equals \((2\pi)^{N/2}\prod_{j=1}^Nj!\). The latter follows by expressing the Vandermonde in monic Hermite polynomials, whose squared norms are \(\sqrt{2\pi}\,j!\), and applying the determinant expansion. This agrees with the source normalization.

For \(x,y\ge0\), \(x+y\le(1+x)(1+y)\). Therefore

\[
\prod_{a<b}|\lambda_a-\lambda_b|^2
\le\prod_a(1+|\lambda_a|)^{2(N-1)}.
\]

Also \((1+x)^2e^{-x/2}\le16e^{-3/2}<4\), by maximizing at \(x=3\). Consequently, for \(N\ge2\),

\[
\int_{\mathbb R}e^{-N|\lambda|}
(1+|\lambda|)^{2(N-1)}\,d\lambda
\le \frac4N\,4^N\le8^N.
\tag{11}
\]

The factorial product obeys an elementary lower bound:

\[
\begin{aligned}
\log\prod_{j=1}^Nj!
&\ge\sum_{j=1}^N(j\log j-j)\\
&\ge\int_1^N x\log x\,dx-\frac{N(N+1)}2\\
&\ge\frac{N^2}{2}\log N-N^2.
\end{aligned}
\tag{12}
\]

Here \(N(N+1)/2\le3N^2/4\) for \(N\ge2\). Equations (10)–(12) give the full-Hermitian integral bound

\[
\mathcal I_N^U:=
\int_{\operatorname{Herm}_N}e^{-N\operatorname{Tr}|X|}\,dX
\le(8e\sqrt{2\pi})^{N^2}N^{-N^2/2}.
\tag{13}
\]

To remove the scalar direction, write \(X=Y+(s/\sqrt N)I\), with \(\operatorname{Tr}Y=0\). This is an orthogonal decomposition, so \(dX=dY\,ds\). The triangle inequality yields

\[
\operatorname{Tr}|Y+(s/\sqrt N)I|
\le\operatorname{Tr}|Y|+\sqrt N|s|.
\]

Integrating the corresponding lower bound on the exponential proves

\[
\mathcal I_N^U\ge\frac2{N^{3/2}}\mathcal I_N,\qquad
\mathcal I_N
\le\frac N2(8e\sqrt{2\pi})^{N^2}N^{-d/2}.
\tag{14}
\]

Thus the tracefree-to-full comparison has the factor \(N^{3/2}/2\) before extracting \(N^{-d/2}\); it is not an equality of the two integrals. Finally,

\[
\log(8e\sqrt{2\pi})<41/10,\qquad
N^2\le4d/3,\qquad
\log(N/2)\le d/2,
\]

so the logarithm of the prefactor in (14) is at most
\((82/15+1/2)d<6d\). This proves (9).

## Heat and energy

Min–max comparison from (8), followed by Golden–Thompson for \(K\), gives

\[
\begin{aligned}
\operatorname{Tr}e^{-\beta H_{\rm bos}}
&\le\operatorname{Tr}e^{-\beta K}\\
&\le
\left(\frac N{\pi\beta}\right)^{9d/2}
\left[
\int_{\mathfrak h_N}
e^{-\beta N\operatorname{Tr}|X|/2}\,dX
\right]^9\\
&=
\left(\frac N{\pi\beta}\right)^{9d/2}
\left[(2/\beta)^d\mathcal I_N\right]^9\\
&\le
\exp\!\left[
\left(54+9\log2-\frac92\log\pi\right)d
\right]\beta^{-27d/2}\\
&\le e^{63d}\beta^{-27d/2}.
\end{aligned}
\tag{15}
\]

The scalar heat prefactor is \((N/(\pi\beta))^{9d/2}\), because \(T/2=-\Delta/(4N)\). The confining integral is finite before the desired heat bound is assumed; Dirichlet-box exhaustion justifies the trace inequality if needed. The first inequality uses eigenvalue ordering, not operator monotonicity of the exponential.

At the fixed inverse temperature \(\beta_*=e^6\), equation (15) gives

\[
e^{-\beta_*E_0(H_{\rm bos})}
\le\operatorname{Tr}e^{-\beta_*H_{\rm bos}}
\le e^{-18d}.
\]

This proves (3). Neither a mass regulator nor a gauge projection is needed.

## Fourteen-Majorana compression

Choose the balanced deleted spin plane in [extreme fermion compression](balanced-spin-compression.md#additional-balanced-plane-identity). The actual empty and filled compressed Hamiltonians coincide with

\[
A_m=\frac1{16}\sum_{\alpha=1}^{16}
(Q_\alpha^{\rm ret})^2+\frac18H_{\rm bos}+V_m.
\tag{16}
\]

The massless realization here is the Friedrichs closure of this positive core form. The retained fermion space has dimension \(2^{7d}\). Thus, for every \(m\ge0\),

\[
\boxed{
\begin{aligned}
A_m&\succeq \frac94e^{-6}d+V_m
\succeq c_A N^2+V_m,
\qquad c_A=\frac{27}{16}e^{-6},\\
\operatorname{Tr}_{\rm phys}e^{-\beta A_m}
&\le
\exp[(63+7\log2)d]\,
(\beta/8)^{-27d/2},
\qquad \beta>0.
\end{aligned}
}
\tag{17}
\]

The heat comparison first retains the physical subspace and then bounds its trace by the full scalar–fermion tensor product. Compactness of the bosonic form embedding also gives compact resolvent of \(A_m\) at \(m=0\). Hence this compression has no massless continuum contribution. It is a compression of the original operator, not the original full BFSS Hamiltonian, whose supersymmetric cancellation is different.

Equation (17) alone does not estimate the actual full-Gibbs weight of the compressed sector. The off-diagonal coupling must still be retained.

## Multiplicative block comparison

At \(m>0\), let \(P\) be either extreme-sector projection for the same balanced plane and put

\[
Q=1-P,\qquad
A=PHP,\qquad C=QHQ,\qquad B=QHP,\qquad
D=A\oplus C.
\tag{18}
\]

The compression is interpreted at the quadratic-form level. Physical positivity gives \(C\succeq V_mQ\); (17) gives \(A\succeq c_AN^2P\). The [pointwise off-diagonal bound](balanced-spin-compression.md#off-diagonal-car-estimate) is \(B(X)^*B(X)\preceq2N|X|^2P\). The same operator-norm bound therefore implies \(B(X)B(X)^*\preceq2N|X|^2Q\). For form vectors \(u\in P\mathcal H\), \(v\in Q\mathcal H\),

\[
\begin{aligned}
|\langle v,Bu\rangle|
&=|\langle B^*v,u\rangle|\\
&\le \|u\|
\left(2N\int |X|^2|v(X)|^2\,dX\right)^{1/2}\\
&\le \frac2{\sqrt{c_A}\,Nm}
\sqrt{q_A[u]\,q_C[v]}.
\end{aligned}
\tag{19}
\]

Define \(\epsilon_{N,m}=2/(\sqrt{c_A}\,Nm)\). Applying \(2\sqrt{ab}\le a+b\) to (19) proves the full two-sided form inequality

\[
\boxed{(1-\epsilon_{N,m})D
\preceq H_{N,m}\preceq
(1+\epsilon_{N,m})D.}
\tag{20}
\]

The lower bound is useful when \(\epsilon_{N,m}<1\). All operators have compact resolvent at positive mass. Min–max therefore gives, for every eigenvalue index \(j\),

\[
(1-\epsilon_{N,m})\lambda_j(D)
\le\lambda_j(H_{N,m})
\le(1+\epsilon_{N,m})\lambda_j(D),
\tag{21}
\]

and the associated heat comparison

\[
Z_D((1+\epsilon_{N,m})\beta)
\le Z_H(\beta)
\le Z_D((1-\epsilon_{N,m})\beta).
\tag{22}
\]

This retains the entire complementary compression and supplies an actual spectral comparison when \(Nm\) is large. It neither removes the whole adjacent-rank restriction kernel nor identifies pressures at different ranks. The pressure-deletion theorem elsewhere in this attempt uses the simpler bound \(A\succeq V_m\) and does not depend on this optional gap argument.
