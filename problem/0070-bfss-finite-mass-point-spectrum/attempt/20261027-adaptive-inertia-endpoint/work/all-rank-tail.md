# The weighted inertia tail at every nontrivial child rank

## Result and normalization

The preceding weighted-tail proof extends to rank two after retaining its exact exponentially small remainder. This closes the finite-rank boundary needed by the adaptive current theorem in this attempt. No assumption about the positive point spectrum of the rank-two Hamiltonian is used.

For every integer $n\ge2$, write

$$
d_n=n^2-1,\quad h_n=d_n^{-1},\quad
s_n=\sqrt{d_n}\,n^{-1/6},\quad
\alpha_n=\frac{2}{d_nn^{1/3}},\quad X=s_ny,
$$
$$
L_n=\alpha_nH_n=-h_n^2\Delta_y+2U_n+2\Phi_n\ge0,
\qquad \|\Phi_n(y)\|\le4\sqrt2|y|.
$$

The unitary dilation is understood in the operator identity. These are the original physical form and Hilbert space, including the Gauss constraint, all spatial rotation types, both fermion parities and any spectator Hilbert space. Put

$$
\rho(y)=\max\{1,|y|\},\qquad
g_n(y)=\min_{\substack{A=A^*,\ \operatorname{Tr}A=0\\\|A\|_{\rm HS}=1}}
n\sum_{i=1}^9\|[A,y_i]\|_{\rm HS}^2,
$$
$$
\beta_n=\frac{8(n-1)}{9n-8},\quad
\Gamma_n(y)=2^{-14}n^{-9/4}\rho(y)^{-3},\quad
\widetilde\delta_n=2^{46-41n}+c_\chi d_n^{-2},\quad
c_\chi=\frac{2\pi^2}{(\log2)^2}.
$$

All inertia eigenvalues are retained; a nontrivial common commutant makes $g_n=0$. For every physical form vector $u$ and every $0<t\le1$,

$$
\boxed{
\int\rho^2\mathbf1_{\{g_n<t\Gamma_n\}}|u|^2
\le t^{\beta_n}\left(8q_{L_n}[u]+\widetilde\delta_n\|u\|^2\right),
\qquad n\ge2.
}
\tag{1}
$$

No upper radius moment is assumed. At $n=2$, the exponent is $4/5$ and the exponential remainder is $2^{-36}$. For $n\ge3$, $2^{46-41n}\le2^{-20n}$, so (1) also slightly sharpens the already published remainder without changing its threshold.

## Why the proof includes rank two

Use the full proof of [the preceding weighted inertia theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/b6db53c6b9f9dbbb7621414f2dac079a1417160f/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-weighted-inertia-current/work/weighted-inertia.md). Its ingredients are valid for $n=2$ as well:

- The spectral cut uses a traceless Hermitian minimizer and binary splits, and proves $f_{\rm all}^2\le ng_n/4$ for every $n\ge2$.
- The least broken color dimension is $Q_n=2n-2\ge n$. Thus the same choice $\theta=1/n$ is admissible, including equality at $n=2$.
- The flag cover and partial-coordinate observer require a positive normal dimension $M=9q$, which is already $18$ at the smallest split.
- The exact balance $(4-9\beta_n/2)(2n-2)=\beta_n$ holds at $n=2$.

For a logarithmic annulus of radius $R\ge1$, the unchanged low spectral observation is

$$
\left\|\mathbf1_{\{|y|\le2R,\ f_{\rm all}\le
2^{-6}\sqrt t\,n^{-5/8}R^{-3/2}\}}
\mathbf1_{[0,R^2t^{-\beta_n}]}(H_R)\right\|^2
\le t^{\beta_n}2^{43-41n}R^{-4(n-1)}.
\tag{2}
$$

Here $H_R=L_n+8\sqrt2(|y|-4R)_+I$ is nonnegative and agrees with $L_n$ on vectors supported in $B(4R)$. The logarithmic sine/cosine partition has $\sum\chi_k^2=1$ and

$$
\sum_k|\nabla\chi_k|^2\le
\frac{\pi^2}{4(\log2)^2\rho^2}.
$$

After the low/high split, multiplying by $\rho^2\le4R^2$ gives the exact norm remainder $8\cdot2^{43-41n}=2^{46-41n}$. The radius power $R^{2-4(n-1)}$ is at most one for every $n\ge2$. The energy coefficient is $8$, and the partition debit is $c_\chi h_n^2$. These are precisely (1). The prior relaxation $2^{46-41n}\le2^{-20n}$ was the only step that required $n\ge3$.

The nonnegativity of the original physical form and monotone form closure justify the annular limit, exactly as in the cited proof. No new cutoff of the actual coefficient is made.

## Scaled singular observation

For $0<p<\beta_n$, define the multiplication form

$$
Z_{n,t,p}=\mathbf1_{\{g_n<t\Gamma_n\}}
\left(\frac{t\Gamma_n}{g_n}\right)^p
$$

by monotone truncation. Applying (1) with $ts$ and integrating $p s^{-p-1}$ over $0<s<1$ proves

$$
\boxed{
\rho^2Z_{n,t,p}\preceq
\frac{\beta_n}{\beta_n-p}\,t^{\beta_n}
\left(8L_n+\widetilde\delta_n I\right).
}
\tag{3}
$$

The zero-gap set has zero mass on every form vector, since the right side of (1) tends to zero with $t$. In particular, the half-power is admissible at all nontrivial ranks and

$$
\frac45\le\beta_n<\frac89,\qquad
\frac{\beta_n}{\beta_n-1/2}
=\frac{16(n-1)}{7n-8}\le\frac83.
\tag{4}
$$

At rank one there is no relative nonabelian child Hamiltonian and its curvature multiplier is zero; no inertia gate is needed there.

## Actual curvature with uniform constants

The original identity $M_{n,\alpha}^2=V_{{\rm bos},n}I$ and the commutator norm bound imply

$$
|M_{n,\alpha}(X)|\le|X|^2 I\le s_n^2\rho^2I.
$$

The physical current and hard-energy theorem explicitly treats every $n\ge2$; see [the pinned source](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md). Because $s_n^2\alpha_n=2n^{-2/3}$, (3) at $p=1/2$ gives

$$
\langle u,Z_{n,t,1/2}|M_{n,\alpha}|u\rangle
\le\frac{128}{3}t^{\beta_n}n^{-2/3}q_{H_n}[u]
+\frac83t^{\beta_n}s_n^2\widetilde\delta_n\|u\|^2.
\tag{5}
$$

For every $n\ge2$,

$$
d_n\ge\frac34n^2,\qquad n^4\le2^{41n-46},\qquad
s_n^2\widetilde\delta_n
\le\left(1+\frac43c_\chi\right)n^{-7/3}.
\tag{6}
$$

The exponential estimate follows from its value at $n=2$ and the ratio bound $2^{41}(n/(n+1))^4\ge2^{41}(2/3)^4>1$. Thus the actual undamped curvature form satisfies

$$
\boxed{
Z_{n,t,1/2}|M_{n,\alpha}|
\preceq C t^{\beta_n}
\left(n^{-2/3}H_n+n^{-7/3}I\right),\qquad n\ge2,
}
\tag{7}
$$

with a universal constant and no position-moment assumption. The companion adaptive theorem chooses the parameter $t$ separately for each child rank and parent rank. Neither (3) nor (7) commutes a compact child projection through a spectral projection.

## An exact rank-two check

Write $y_i=x_i\cdot\sigma/\sqrt2$, using the Pauli matrices and $x_i\in\mathbb R^3$. Let $G_c=\sum_i x_ix_i^{\mathsf T}$ have eigenvalues $\lambda_1\ge\lambda_2\ge\lambda_3\ge0$. Then

$$
g_2(y)=4(\lambda_2+\lambda_3).
\tag{8}
$$

Indeed, for $A=a\cdot\sigma/\sqrt2$, $\|A\|_{\rm HS}=|a|$ and $\|[A,y_i]\|_{\rm HS}^2=2|a\times x_i|^2$. Minimizing over $|a|=1$ gives (8). A reducible tuple has all $x_i$ on one line, and its squared Euclidean distance is $\lambda_2+\lambda_3$. This confirms that the full inertia includes its zeros and that the binary-cut conversion has the correct rank-two normalization.

## Scope

This note removes a rank-domain restriction on a proved estimate. It asserts neither the existence nor the absence of positive rank-two eigenvalues. A decreasing adaptive threshold will be needed to make the small-child contribution negligible as the parent rank grows. The explicit fractional-moment threshold here must also be distinguished from the smaller, intrinsically normalized endpoint threshold in the Hardy note.
