# A small-amplitude exclusion at bounded dimensionless curvature

## Result on the torus

Consider the system of [#99](../../../problem.md) on any complex three-torus, in the column convention of [the projector theorem](projector.md). The gauge curvature is zero. Write \(H=\sqrt{\det g}\,g^{-1}\). Choose linear holomorphic coordinates making the mean of \(H\) the identity. This is possible by using the positive constant metric \(\operatorname{adj}\langle H\rangle\) to choose coordinates. No bound on the lattice or its shape is involved.

For any finite \(C\) there is a \(\delta(C)>0\) with the following property. Assume there is a choice of origin for which every nonconstant Fourier coefficient of \(H\) is a positive semidefinite Hermitian matrix. Then
\[
 a\|R_g\|_{\infty,g}\le C,\qquad \|H-I\|_\infty<\delta(C)
 \quad\Longrightarrow\quad g\ \text{is constant}.
 \tag{1}
\]
The constant metric equals the reference under harmonic normalization. The parameter \(a=\alpha'>0\) is arbitrary. In contrast to the [intrinsic gap](../flat.md), \(C\) can be large. The assumption on the Fourier coefficients is substantial. It is compatible with noncommuting full spectra and arbitrary smooth dependence on all six real coordinates. Positivity of \(H\) as a metric does not give it.

We give also a quantitative version for coefficients close to this cone, in a derivative norm. This rules out certain attempts to obtain a seed from the large-coupling, small-amplitude limit even with an unbounded number of different frequency scales.

## Fourier equation

Write \(B=H-I\). For each real dual lattice character \(e^{i\xi(x)}\), use frequency \(p\in\mathbb C^3\) with \(p_j=\partial_{\bar z_j}\xi\). This is a real-linear identification. Let \(B_p\) be its Fourier coefficient, \(B_0=0\), and put
\[
 b=\sum_p\|B_p\|_1,\qquad L=\sum_p |p|^2\|B_p\|_1,\qquad
 M=\sum_{p\ne0}a |p|^2 B_p\,\delta_p .
\]
Here \(\|\cdot\|_1\) denotes the matrix nuclear norm and \(\delta_p\) a unit point mass. The matrix measure \(M\) can be complex. We have \(\|M\|_{\rm TV}=aL\). Balance is \(\sum_j\partial_j H_{ji}=0\), so \(p^\dagger B_p=B_p p=0\), the second equality using \(B_{-p}=B_p^\dagger\). Write \(m=L_0 B=(\operatorname{tr}B)I-B\), so \(g=I+m+\operatorname{adj} B\) exactly.

Take \(D=i\partial\bar\partial\). In the flat star of [the measure argument](measure.md), the linear contribution \(D\omega_m\) to the left side of anomaly has Fourier coefficient
\[
 -*_I(|p|^2 P_p\wedge m_p)=-|p|^2 B_p,
\]
where the star is applied to the form equation. Indeed in a unitary basis with \(p\) first, the lower block of \(m_p\) is the two-dimensional adjugate of that of \(B_p\), and the indicated wedge and star take its adjugate once more. This is valid by complex linearity for general Fourier coefficients.

The linear curvature is \(iD m=-\partial\bar\partial m\) in endomorphism-valued notation. Its quadratic contribution to the starred curvature square at frequency \(k\) is
\[
 -\sum_{p+q=k}|p|^2 |q|^2 Q(p,q)\operatorname{tr}(m_pm_q),\qquad
 \operatorname{tr}(m_pm_q)
 =\operatorname{tr}B_p\operatorname{tr}B_q+\operatorname{tr}(B_p B_q).
\]
Both signs are negative. This is where positive coupling produces a positive convolution on the indicated cone.

For sufficiently small \(b\), with absolute constants, every solution satisfies
\[
 \|M-\mathcal Q(M)\|_{\rm TV}
 \le C_1 b\, (aL+(aL)^2),
 \tag{2}
\]
where \(\mathcal Q\) is (1) of [the measure argument](measure.md), extended bilinearly in its two measure slots. To see the error bound use the sum of Fourier norms on each fixed tensor space, denoted by \(\|\cdot\|_{\mathcal W}\). Products obey the convolution bound up to fixed dimensional factors. First derivatives of \(B\) have norm \(O(\sqrt{bL})\) by Cauchy–Schwarz and second derivatives have norm \(O(L)\). Thus two derivatives of \(\operatorname{adj}B\) cost \(O(bL)\). The convergent geometric series for \(g^{-1}\) gives \(g^{-1}-I=O(b)\) in this norm. Expanding \(\bar\partial(g^{-1}\partial g)\) now gives \(R_g-iD m=O(bL)\) and the curvature-square error \(O(bL^2)\). Multiplying the original equation by \(a\) gives (2). The estimate is uniform in the lattice and does not require a common frequency cutoff.

## Separation from the positive cone

Let \(\mathscr P\) be the cone of finite even positive semidefinite Hermitian matrix measures on \(\mathbb C^3\setminus\{0\}\). For each fixed finite \(C_2\) there exists \(\eta(C_2)>0\) such that a nonconstant solution with \(aL\le C_2\) must satisfy
\[
 b+\frac{\operatorname{dist}_{\rm TV}(M,\mathscr P)}{aL}\ \ge\ \eta(C_2).
 \tag{3}
\]
Indeed if this fails along a sequence, choose \(N\in\mathscr P\) with \(\|M-N\|_{\rm TV}=o(aL)\). The kernel is bounded, so
\[
 \|\mathcal Q(M)-\mathcal Q(N)\|_{\rm TV}
 \le C_3(\|M\|_{\rm TV}+\|N\|_{\rm TV})\|M-N\|_{\rm TV}.
\]
Equation (2) gives \(\|N-\mathcal Q(N)\|_{\rm TV}=o(\|N\|_{\rm TV})\), contrary to (5) of [the measure argument](measure.md). The proof of that estimate rules out escape by dilations as well as loss of mass at several unrelated frequency scales.

Finally suppose every \(B_p\) is positive semidefinite. Then \(B_{-p}=B_p\), and \(b=\operatorname{tr} B(0)\le3\|H-I\|_\infty\) in operator norm. For small \(b\), \(H(0)\) and \(g(0)\) lie in fixed compact neighborhoods of the identity. The first derivatives of \(H,g\) vanish there by evenness. Consequently each \(\partial_i\partial_{\bar j} g(0)=-g(0)R_{i\bar j}(0)\) and the mixed derivatives \(\partial_i\partial_{\bar j} H\) of \(H=\sqrt{\det g}\,g^{-1}\) at zero are bounded by a dimensional multiple of the intrinsic curvature norm. Thus
\[
 L=-\sum_i\partial_i\partial_{\bar i}\operatorname{tr}H(0)
 \le C_4\|R_g\|_{\infty,g}.
\]
Since \(M\in\mathscr P\), (3) with \(C_2=C_4 C\) proves (1).
