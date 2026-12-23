# A scale-free gap for the conformally Kähler sector

## Result

For a flat reference in the [Atlas problem](source.md), let the solution be conformal to an arbitrary Kähler metric, with no symmetry, determinant oscillation, or eigenvalue assumption. Then
\[
 \boxed{\, 2\sqrt2\,a\|R_\omega\|_{L^\infty(\omega)}<1
 \quad\Longrightarrow\quad (\omega,h)=(\omega_0,h_0).\,}
\tag{1}
\]
Here \(a=\alpha'>0\) need not be numerically small. This removes the determinant-oscillation factor in the [earlier conditional result](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/curvature-ratio.md). It does not exclude solutions above this curvature threshold or general Hermitian metrics.

## A Kähler integral inequality

Let \(K\) be a Kähler form on a compact complex manifold with a holomorphic volume form, and define the real potential \(u=\log(dV_K/dV_0)\) for a constant multiple \(dV_0\) of the holomorphic volume density. Write \(D_c=i\partial\bar\partial\). In Hermitian coefficients define
\[
 H=D_c u,\qquad P=i\partial u\wedge\bar\partial u,\qquad
 L=e^{-u}D_c e^u=H+P,\qquad
 U=\nabla^{1,0}\partial u .
\]
All norms in this subsection are for \(K,dV_K\). Put \(p=|\partial u|^2\), so \(|P|=p\). We claim
\[
 \|U\|_2^2=\langle H,L\rangle_{L^2},\qquad
 \|\operatorname{tr}L\|_2^2+3\|U\|_2^2
 =3\|H\|_2^2+\|U-\partial u\otimes\partial u\|_2^2 .
\tag{2}
\]
Indeed \(\|\Delta u\|_2^2=\|H\|_2^2\) by the Kähler wedge identity and Stokes. The integrated Kähler Bochner formula gives
\[
 \|U\|_2^2=\|\Delta u\|_2^2
 -\int \operatorname{Ric}_K(\partial u,\partial u)dV_K
 =\|H\|_2^2+\langle H,P\rangle_{L^2}
\]
since \(\operatorname{Ric}_K=-H\), with metric duality in the contraction. Equivalently integrate the commutator on the \((1,0)\)-form \(\partial u\), subtracting its \((0,1)\) derivative square. Integrating \(p\Delta u\) once by parts gives
\[
 \int p\Delta u\,dV_K
 =-\langle H,P\rangle_{L^2}
   -\operatorname{Re}\langle U,\partial u\otimes\partial u\rangle_{L^2}.
\]
Expansion of \(\|\Delta u+p\|_2^2\) proves (2).

In complex dimension three these identities imply
\[
 \boxed{\ \|D_cu\|_2\le \|e^{-u}D_c e^u\wedge K\|_2 .\ }
\tag{3}
\]
For \(h=\|H\|_2\), \(l=\|L\|_2\), (2) gives \(\|\operatorname{tr}L\|_2^2\ge3h^2-3hl\). Now \(\|L\wedge K\|_2^2=l^2+\|\operatorname{tr}L\|_2^2\). If \(l\ge h\) the result is immediate. Otherwise \(l^2+3h^2-3hl-h^2=(h-l)(2h-l)\ge0\). No control of the density ratio was used.

## Application to the anomaly equation

With \(f=\|\Omega\|_\omega/\|\Omega\|_{\omega_0}\), set \(K=\sqrt f\,\omega\). Since \(\omega\) is conformally Kähler and \(d(K^2)=0\), \(K\) is Kähler by Lefschetz injectivity on one-forms. Then \(\omega=e^u K\), with exactly \(u=\log(dV_K/dV_0)\). For the ordinary Chern traces \(P_g=\operatorname{Tr}R_g^2\), \(P_h=\operatorname{Tr}F_h^2\), the tensor equation is
\[
 L\wedge K=a e^{-u}(P_g-P_h).
\tag{4}
\]
Use the base norm of \(K\) on form indices and the given fiber norms. A scalar change of the tangent fiber metric preserves its endomorphism norm. Kähler symmetry and \(R_g=R_K-\partial\bar\partial u\,I\) give
\[
 |R_g|_K^2=|R_K|_K^2+5|H|_K^2,\qquad
 |\Lambda_K R_K|_K^2=|H|_K^2 .
\]
Since \(K\) is closed and \(\Lambda_KF_h=0\), the class equality gives
\[
 \|R_g\|_{2,K}^2=6\|H\|_2^2+\mathcal C_K,\qquad
 \mathcal C_K:=\int_X P_h\wedge K=\|F_h\|_{2,K}^2 .
\tag{5}
\]
Every unitary \((1,1)\)-curvature \(R\) in this dimension satisfies
\(|\operatorname{Tr}R^2|\le(2/\sqrt3)|R|^2\).
Indeed expand in a real trace-orthonormal basis of skew-Hermitian matrices and apply the triangle inequality. For a real two-form of type \((1,1)\) diagonalized with eigenvalues \(\lambda_j\), the squared norm of its square is \(4\sum_{i<j}\lambda_i^2\lambda_j^2\le\frac43(\sum_j\lambda_j^2)^2\).

Write \(\epsilon=a\|R_g\|_{\infty,g}\), \(\delta=a\|F_h\|_{\infty,g,h}\). Since \(e^{-u}|R_g|_K=|R_g|_g\), (3)–(5) give
\[
 \|H\|_2\le\frac2{\sqrt3}
 \left(\epsilon\sqrt{6\|H\|_2^2+\mathcal C_K}+\delta\sqrt{\mathcal C_K}\right).
\tag{6}
\]
In particular for any background, when \(2\sqrt2\epsilon<1\),
\[
 \|H\|_2\le
 \frac{2(\epsilon+\sqrt{3\epsilon/2+\epsilon^2})}
 {\sqrt3(1-2\sqrt2\epsilon)}\sqrt{\mathcal C_K},
\]
by [the pointwise gauge bound (9)](gap.md). The class of \(K\) is not assumed fixed, so this last quantity need not be bounded for general data.

For a flat reference \(\mathcal C_K=0\), since the real second Chern class vanishes. Thus (6) gives \(H=0\) under (1). Then \(u\) is constant, \(\omega\) is Ricci-flat Kähler, and the fixed harmonic normalization and Calabi–Yau uniqueness give \(\omega=\omega_0\). The normalized HYM metric is unique for this base, so \(h=h_0\).
