# An extensive restriction kernel at half occupation

## Result

The occupation-bulk truncation does not make adjacent-rank algebraic restriction injective, even in a very small bosonic degree sector. There is a physical singlet trial subspace at **exactly half occupation of every complex fermion species**, with bosonic occupation only \(N\), that is annihilated by restriction from rank \(N\) to rank \(N-1\). Its dimension has the explicit lower rate
\[
c_*=8\log2-\log9-\frac32=1.847952867\ldots>0,
\]
and its full interacting Hamiltonian compression is a scalar of order \(N^2\). Creating the determinant relation costs only \(O(N)\) extra trial energy relative to the same fermion family with a bosonic Gaussian.

This is an algebraic and variational obstruction, not a lower bound on actual low-temperature Gibbs weight. In particular its trial energy density tends to \((45+9m^2)/4\), far above the \(g/2\) spectral threshold in the preceding note. It neither contradicts occupation-edge suppression nor refutes the thermal proposition.

## Middle-sector singlet count

Let \(d=N^2-1\), \(r=\lfloor d/2\rfloor\), and
\[
V_N=\Lambda^r(\mathfrak{sl}_N\mathbb C),\qquad
\mathscr S_N=(V_N^{\otimes8})^{SU(N)}.
\tag{1}
\]
It is precisely the singlet subspace with all eight complex adjoint species of occupation \(r\). The adjoint module has a nondegenerate invariant bilinear form; its exterior powers are self-dual. Therefore if
\[
V_N^{\otimes4}=\bigoplus_\lambda m_\lambda V_\lambda,
\]
complete reducibility and Schur's lemma give
\[
\dim\mathscr S_N=\dim\operatorname{End}_{SU(N)}(V_N^{\otimes4})
=\sum_\lambda m_\lambda^2.
\tag{2}
\]
The multiplicity-square/commutant identity is standard; see also Zeier and Zimboras, [arXiv:1504.07732](https://arxiv.org/abs/1504.07732). The bounds below are derived directly, without a character saddle approximation or a claim of an exact asymptotic rate.

Cauchy–Schwarz yields
\[
\binom dr^8
=\left(\sum_\lambda m_\lambda\dim V_\lambda\right)^2
\le(\dim\mathscr S_N)\sum_\lambda(\dim V_\lambda)^2.
\tag{3}
\]
In the integer sum-zero coordinate realization of the root lattice, adjoint weights are \(e_i-e_j\) for \(i\ne j\), and zero with multiplicity \(N-1\). A wedge uses each root at most once. Every coordinate of every weight of \(V_N\) lies between \(-(N-1)\) and \(N-1\). Thus every highest weight occurring in \(V_N^{\otimes4}\) is an integer vector \(\lambda\) with
\[
\lambda_1\ge\cdots\ge\lambda_N,\qquad
\sum_i\lambda_i=0,\qquad |\lambda_i|\le4(N-1).
\tag{4}
\]
There are at most \((8N)^N\) possible vectors. The coarse bound intentionally ignores dominance and the sum constraint.

For each such highest weight, the type-\(A\) Weyl dimension formula gives
\[
\dim V_\lambda
=\prod_{i<j}\frac{\lambda_i-\lambda_j+j-i}{j-i}
\le\frac{(9N)^M}{\prod_{k=1}^{N-1}k!},\qquad
M=\frac{N(N-1)}2.
\tag{5}
\]
This formula applies equally to integer sum-zero coordinates with negative components: shifting every component by the same constant leaves every difference unchanged.

To retain the extensive rather than \(N^2\log N\) scale, estimate the denominator before simplifying. The function \(f(x)=(1-x)\log(1/x)\) is decreasing and nonnegative on \((0,1]\), with integral \(3/4\). Its right-endpoint sum gives
\[
\begin{aligned}
\log\prod_{k=1}^{N-1}k!
&=\sum_{k=1}^{N-1}(N-k)\log k\\
&=M\log N-N\sum_{k=1}^{N-1}f(k/N)\\
&\ge M\log N-\frac34N^2.
\end{aligned}
\tag{6}
\]
Consequently
\[
\sum_\lambda(\dim V_\lambda)^2
\le(8N)^N9^{N(N-1)}e^{3N^2/2}.
\]
Together with (3) this proves the all-rank bound
\[
\boxed{
\dim\mathscr S_N\ge
\frac{\binom d{\lfloor d/2\rfloor}^{8}}
{(8N)^N9^{N(N-1)}e^{3N^2/2}}.
}
\tag{7}
\]
Since the central binomial coefficient is at least \(2^d/(d+1)\),
\[
\boxed{
\log\dim\mathscr S_N
\ge c_*N^2-N\log(8N)+N\log9-16\log N-8\log2.
}
\tag{8}
\]
In particular \(\dim\mathscr S_N\ge e^{(c_*-o(1))N^2}\). The finite-rank bound may be below one for small ranks; it is a lower bound, not an exact dimension formula.

## Determinant kernel

Use the ordinary frequency-one Cartesian oscillator creation operators
\[
a_I^{a\dagger}=\frac{\sqrt N x_I^a-i p_I^a/\sqrt N}{\sqrt2},
\qquad \mathsf A_I^\dagger=\sum_a a_I^{a\dagger}t^a.
\tag{9}
\]
Their normalized vacuum is the invariant Gaussian
\(\phi_0(X)=(N/\pi)^{9d/4}e^{-N|X|^2/2}\).
Define
\[
\phi_{\det}
=\frac{\det(\mathsf A_1^\dagger)\phi_0}
{\|\det(\mathsf A_1^\dagger)\phi_0\|},\qquad
\mathcal K_N^{\rm mid}=\phi_{\det}\otimes\mathscr S_N.
\tag{10}
\]
The determinant polynomial is nonzero on traceless matrices, as seen by evaluating on \(\operatorname{diag}(1,\ldots,1,-(N-1))\). Hence its oscillator vector is nonzero. It is a gauge singlet and an exact bosonic-number eigenvector of degree \(N\), all in the first matrix. All other eight matrices remain in their Gaussian vacuum.

The source [adjacent-rank Gram note](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/adjacent-rank-gram.md), equations (14)–(18), defines the traceless algebraic restriction by evaluating every creation matrix on a common traceless upper-left block. Applying its rank-\(N-1\) map gives
\[
\det\begin{pmatrix}\mathsf A_{1,N-1}^\dagger&0\\0&0\end{pmatrix}=0.
\]
Thus
\[
\boxed{\mathcal K_N^{\rm mid}\subset\ker R_{N-1}^{\rm sl}.}
\tag{11}
\]
Both the determinant and every fermion vector are in the polynomial Fock domain of that map; no restriction operator on arbitrary \(L^2\) functions is invoked. Rank-dependent Gaussian normalization only multiplies homogeneous polynomials by a scalar and cannot change this vanishing.

For the bulk cutoff \(K=\lfloor gm^2N^2/4096\rfloor\), \(0<m\le1\), one has \(K<r<d-K\), so the entire subspace in (10) survives \(Q\). For \(N\ge4\), \(r\le (N-1)^2-1\); no single species exceeds the target's exterior capacity. Its bosonic degree \(N\) is below every fixed positive normalized cutoff \(b\le B(N-1)^2\) for all sufficiently large \(N\). This is genuinely an interior kernel, not an edge-capacity example in another notation.

## Exact energy of the trial subspace

The determinant oscillator vector has definite bosonic parity \((-1)^N\). The Yukawa operator is linear in \(X\), so its entire compression between any two vectors of (10) is zero. This uses a property of the chosen bosonic state, not a deletion of the fermion interaction in the Hamiltonian.

An arbitrary first-matrix oscillator state of total occupation \(N\) has
\[
\langle\operatorname{Tr}X_1^2\rangle
=1+\frac d{2N},\qquad
\langle T\rangle=\langle W\rangle=\frac{9d}{4}+\frac N2.
\tag{12}
\]
The last equality includes the eight remaining matrix vacua. Terms with two creations or two annihilations have zero expectation at fixed total degree, which proves (12) without a formula for the determinant norm.

For \(J\ne1\), integrate the independent Gaussian \(X_J\), with covariance \(\delta_{ab}/(2N)\). The prescribed adjoint Casimir \(\sum_{a,c}f^{abc}f^{ab'c}=2N\delta_{bb'}\) yields
\[
\left\langle\frac N2\|[X_1,X_J]\|_{\rm HS}^2\right\rangle
=\frac N2\langle\operatorname{Tr}X_1^2\rangle
=\frac d4+\frac N2.
\tag{13}
\]
Every pair among the other eight matrices contributes \(d/4\). There are eight pairs of the first type and twenty-eight of the second. Therefore
\[
\langle V\rangle=9d+4N.
\tag{14}
\]
Combining these identities gives the exact finite-dimensional form compression
\[
\boxed{
P_{\mathcal K}H_{N,m}P_{\mathcal K}
=\left[\frac{45+9m^2}{4}(N^2-1)+\frac{9+m^2}{2}N\right]P_{\mathcal K}.
}
\tag{15}
\]
It does not say \(\mathcal K_N^{\rm mid}\) is invariant under \(H\). All its vectors are polynomial times Gaussian and belong to the prescribed form and operator domains.

The unitary identification \(\phi_0\otimes\mathscr S_N\to\phi_{\det}\otimes\mathscr S_N\) preserves every fermion state and its entropy. The Hamiltonian compressions differ by exactly \((9+m^2)N/2\). The source trial subspace need not be disjoint from the restriction kernel, so this observation is not a construction of a surviving-space inverse map.

For the uniform trial state on (10), (8) and (15) imply
\[
\frac{S-\beta\langle H\rangle}{N^2}
\ge c_* -\beta\frac{45+9m^2}{4}-O_{\beta,m}\!\left(\frac{\log N}{N}\right).
\tag{16}
\]
This variational lower bound is not useful at the low temperatures of the desired coefficient, where its right side is negative. It is recorded to keep the entropy–energy meaning of the construction explicit.

## Consequence for the route

The former completely filled kernel witness is thermally excluded by the previous batch. The new witness survives all sixteen occupation-edge removals and has an extensive dimension despite only \(N\) bosonic quanta. Therefore no argument that makes the remaining algebraic kernel small merely by its dimension, by imposing middle fermion occupation, or by requiring bosonic degree much less than \(N^2\), can apply without additional Hamiltonian information.

The construction does not show that this kernel has appreciable weight in the low-energy spectral space. Its energy is a trial compression, not a spectral projection. A remaining possibility is a thermal replacement map with controlled energy and entropy, rather than literal removal of every kernel vector. The almost-isometric low-energy bulk transport in [spectral bulk equivalence](spectral-bulk-equivalence.md) is available for such a comparison, but the actual map between different ranks and its interaction error are still missing.

No planar convergence, mass-removal energy limit, or low-temperature coefficient is claimed. All source files remain read-only; the determinant construction, fixed-occupation entropy bound, and stated energy calculation belong to this attempt and have not received independent review.
