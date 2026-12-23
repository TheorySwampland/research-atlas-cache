# An intrinsic curvature gap on all flat backgrounds

## Theorem

There is a universal \(\epsilon_3>0\) with the following property. Suppose the datum of [#99](source.md) has flat reference. For **every** \(a=\alpha'>0\), every normalized smooth solution satisfying
\[
 \boxed{\qquad a\|R_\omega\|_{L^\infty(\omega)}<\epsilon_3\qquad}
\tag{1}
\]
equals the reference pair. In particular no anisotropy, metric-scale, determinant-oscillation, holonomy, or regularity assumption on the solution enters the constant. The sole curvature in (1) is the Chern curvature of the unknown tangent metric. This condition is not assumed in the Atlas problem.

The proof uses one nowhere-vanishing holomorphic tensor built from a full flag. Its Chern covariant derivative controls the curvature acting on that tensor by an integrated Bianchi identity. The unobserved part of the curvature is controlled by the mean curvature and the failure of the Kähler curvature symmetry. The small positive exponent in the weight is fixed before the curvature threshold is chosen.

## Reduction and notation

First \(F_{h_0}=0\) by the Kähler HYM energy equality and the Chern classes. Thus \(h=h_0\) by the relative-metric maximum principle on the original simple bundle. Lift to a complex torus by the finite flat covering, as in [the background reduction](holonomy.md). It is enough to prove \(d\omega=0\) on this cover. Neither the harmonic projection on the cover nor stability of the pulled-back bundle is needed.

Use intrinsic norms throughout, \(f=\|\Omega\|_\omega\), \(d\mu=f\,dV_g\), and \(\nabla\) the Chern connection, also on tensor bundles. Write \(R=R_g\), \(S=g^{i\bar j}R_{i\bar j}\), \(u=\log f\), \(M=\|R\|_\infty\), \(\epsilon=aM\), and \(T^k_{ij}\) for the Chern torsion, \(|T|^2=\sum_{i<j,k}|T^k_{ij}|^2\) in a unitary frame. We may suppose \(\epsilon\le1\). The case \(M=0\) follows directly from the integrated torsion identity. All constants denoted by \(C\) below depend only on dimension and the fixed tensor representation, unless an exponent is indicated.

We record the identities used in the estimates.
* Conformal balance gives \(\partial_i(f\det(g)\,g^{i\bar j})=0\) and its conjugate. In particular in covariant integration by parts with \(d\mu\), the formal adjoint of a contracted \((0,1)\) derivative is minus the corresponding \((1,0)\) derivative, and conversely. This follows by differentiating the Hermitian pairing on the other indices and taking the divergence of the remaining covector. There is no mixed Chern torsion.
* From balance, \(\tau_k=\sum_i T^i{}_{ki}=-u_k\), and \(|du|\le C|T|\). In a unitary frame
\[
 S^l{}_k=u_{k\bar l}-\sum_i\nabla_{\bar i}T^l{}_{ik}.
\tag{2}
\]
To check (2), the Chern identity \(\nabla_{\bar j}T^l{}_{ik}=R_{k\bar j}{}^l{}_i-R_{i\bar j}{}^l{}_k\) follows by differentiating the holomorphic connection matrices. Thus the right contraction of curvature after interchanging holomorphic indices is \(\sum_i R_{k\bar i}{}^l{}_i\). Taking its conjugate gives \(\sum_i R_{i\bar k}{}^i{}_l=(\operatorname{Tr}R)_{l\bar k}+\nabla_{\bar k}\tau_l=u_{l\bar k}\), since \(\operatorname{Tr}R=2\partial\bar\partial u\) in coefficient notation. This is the divergence identity from the [earlier flag calculation](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/positive-potential.md).
* By [the metric identity (5)](comparison.md), its trace, and anomaly,
\[
 |S|\le C(|T|^2+a|R|^2),\qquad
 \Delta_g u=|T|^2-a(|R|^2-|S|^2),\qquad
 |T|^2\le C M .
\tag{3}
\]
Indeed \(\Delta_g u=\tfrac12\operatorname{Tr}S\) and \(\epsilon\le1\). Here \(\Delta_g=g^{i\bar j}\partial_i\partial_{\bar j}\). No tangent instanton equation is used.

## A weighted section estimate

Choose any two independent constant holomorphic vector fields \(e_1,e_2\) on the torus and let
\[
 V=T^{1,0}X\otimes\Lambda^2 T^{1,0}X,\qquad
 \sigma=e_1\otimes(e_1\wedge e_2),\qquad
 k=|\sigma|^2,\qquad v=\log k,\qquad w=k^p,\quad 0<p\le1.
\]
All bundle norms use the solution. Let \(\rho\) be the Lie algebra action on \(V\), \(U=\nabla'\sigma\), \(P\) the orthogonal projection to \(\mathbb C\sigma\), and \(\beta=(I-P)U/\sqrt k\). Write
\[
 E_T=\int w|T|^2d\mu,\qquad E_R=\int w|R|^2d\mu .
\]
At this stage the small exponent \(p\) is free. Directly from holomorphicity,
\[
 |U|^2/k=|\partial v|^2+|\beta|^2,\qquad
 \Delta_g v=|\beta|^2-\operatorname{Tr}_V(P\rho(S)),\qquad
 |\nabla''P|=|\beta|.
\]
Integrate the middle identity with weight \(w\). In the term containing \(S\) insert (2). Equivalently the multiplier on \(S\) is \(w\rho^*(P)\) for the adjoint of the representation map in the endomorphism inner products. This contraction commutes with covariant differentiation since the representation is induced by tensor operations. One integration by parts, including the \(u_{k\bar l}\) term and \(|du|\le C|T|\), gives
\[
 \int w(|\beta|^2+p|\partial v|^2)d\mu
 \le C\int w(|\beta|+p|\partial v|)|T|d\mu .
\]
Therefore, uniformly for \(0<p\le1\),
\[
 \int w(|\beta|^2+p|\partial v|^2)d\mu\le C E_T,\qquad
 \int w|U|^2/k\,d\mu\le C p^{-1}E_T .
\tag{4}
\]
This estimate involves only the log derivative of one section; its norm may have arbitrarily large oscillation.

Multiply the scalar identity (3) by \(w\) and integrate with \(d\mu\). The derivative of \(w\) costs at most
\(C p\int w|\partial v||T|d\mu\le C\sqrt p\,E_T\)
by (4). Choose one positive dimensional \(p\) so small that this term is at most \(E_T/2\), and fix it for the rest of the proof. We have
\[
 E_T\le2a E_R,\qquad
 \int w(|T|^4+|S|^2)d\mu\le C\epsilon E_R .
\tag{5}
\]
The second estimate follows from (3), using \(M E_T\le2\epsilon E_R\) and \(a^2|R|^4\le\epsilon^2|R|^2\).

## Weighted derivatives of torsion

Let \(H=i(\partial-\bar\partial)\omega\) as a real three-form. The star identity of [comparison](comparison.md) gives \(d(f*H)=0\), while \(dH=-2a\operatorname{Tr}R^2\). Consequently with \(d^*\) the ordinary Riemannian adjoint, \(|d^*H|\le C|T|^2\). Also \(|H|\le C|T|\). If \(\nabla^g\) is the Levi-Civita connection, its difference from \(\nabla\) has size \(O(|T|)\) by the contorsion formula. In particular
\[
 |\mathrm{Rm}^g|\le C(|R|+|\nabla^g H|+|T|^2).
\]
Indeed \(\nabla H\) and \(\nabla T\) have comparable norms by the fixed Hermitian tensor identifications, and changing derivative costs \(O(|T|^2)\). This justifies the estimate also when the holomorphic derivative of torsion has no pointwise curvature bound.

For completeness, apply the ordinary Hodge–Weitzenböck formula to \(H\), test against \(fwH\), and integrate. Moving the Laplacians onto the two factors gives
\[
 \int fw|\nabla^g H|^2dV_g
 \le C\int fw\left(|dH|^2+|d^*H|^2+
   |\mathrm{Rm}^g||H|^2+|d\log(fw)|^2|H|^2\right)dV_g .
\]
All first derivatives of the weight arise by the product rule and Young's inequality, absorbing a fixed fraction of the left hand side. The term \(|\nabla^g H||T|^2\) in the curvature bound is absorbed in the same way. The log derivative is bounded by \(C|T|+p|dv|\), and its contribution is at most \(C M E_T\) by (3)–(4). Since \(|dH|^2\le C\epsilon^2|R|^2\), (5) yields
\[
 \int w|\nabla T|^2d\mu\le C\epsilon E_R .
\tag{6}
\]

## Curvature seen by the section

Put \(\mathcal R=\rho(R)\), \(\mathcal S=\rho(S)\), and \(\nu=k^{p-1}=w/k\). We claim
\[
 I:=\int \nu|\mathcal R\sigma|^2d\mu
 \le C\int w|S|^2d\mu+
 C M\int w\left(|U|^2/k+|T|^2\right)d\mu
 \le C\epsilon E_R .
\tag{7}
\]
To prove it, use \(\nabla_{\bar j}U_i=-\mathcal R_{i\bar j}\sigma\), and integrate by parts in the squared norm. With real parts of pairings understood, in contracted unitary indices this gives
\[
 I=\int \nu\sum_{i,j}
 \left\langle U_i,\nabla_j(\mathcal R_{i\bar j}\sigma)
          +(p-1)v_j\mathcal R_{i\bar j}\sigma\right\rangle d\mu .
\]
The derivative here is covariant also on the base indices. The differential Bianchi identity and absence of mixed torsion give
\[
 \sum_j\nabla_j\mathcal R_{i\bar j}=\nabla_i\mathcal S+\mathcal E_i,
 \qquad |\mathcal E|\le C|T||R|.
\]
This follows by interchanging the two holomorphic differentiations using the exterior covariant Bianchi identity; the connection on the differentiated indices contributes the one torsion term. Replace \((\nabla_i\mathcal S)\sigma\) by \(\nabla_i(\mathcal S\sigma)-\mathcal S U_i\) and integrate the first term once more. Since \(\sum_i\nabla_{\bar i}U_i=-\mathcal S\sigma\), it gives \(\int\nu|\mathcal S\sigma|^2d\mu\) plus the weight derivative. All remaining terms, including both derivatives of the weight, are bounded by
\[
 C\int \nu\left(|R||U|^2+|T||R|\sqrt k\,|U|
                  +|dv||R|\sqrt k\,|U|\right)d\mu .
\]
Use \(|dv|\le C|U|/\sqrt k\), then (4)–(5). This proves (7). The large factor \(1/k\) in the intermediate multiplier has disappeared into scale-invariant section norms.

## Algebra at a point

At a point choose an orthonormal basis adapted to the flag spanned by \(e_1\) and \(e_1,e_2\). The unit tensor \(\sigma/\sqrt k\) is, up to phase, \(e'_1\otimes(e'_1\wedge e'_2)\). For a matrix \(A\), the components of its action on this tensor include all three strict lower triangular entries \(A_{21},A_{31},A_{32}\), with no cancellation: they occur in the independent directions
\[
 e'_2\otimes e'_{12},\qquad e'_3\otimes e'_{12},\qquad
 e'_1\otimes e'_{13},\qquad e'_{ij}=e'_i\wedge e'_j .
\]
Apply this to all \(R_{i\bar j}\). The relation \(R_{j\bar i}=R_{i\bar j}^\dagger\) gives the upper triangular entries too. Thus every off-diagonal endomorphism entry of \(R\) is controlled. For a diagonal entry \(R_{i\bar j}{}^l{}_l\) with \(i\ne l\), interchange \(i,l\) by the torsion identity preceding (2). The resulting entry \(R_{l\bar j}{}^l{}_i\) is off-diagonal. If \(i=l,\ j\ne l\), first use adjoint symmetry. Finally \(R_{l\bar l}{}^l{}_l\) is recovered from \(S^l{}_l\) and the other diagonal terms. In particular the following bound is dimensional:
\[
 |R|^2\le C\big(|\mathcal R\sigma|^2/k+|\nabla''T|^2+|S|^2\big).
\tag{8}
\]

## Conclusion

Integrate (8) against \(w\,d\mu\) and insert (5)–(7). This gives \(E_R\le C\epsilon E_R\). If \(\epsilon<\epsilon_3\) for sufficiently small universal \(\epsilon_3\), then \(E_R=0\). Thus \(R=0\) and (5) also gives \(T=0\). Downstairs the metric is Kähler and the balance equation fixes the volume density up to a constant, so it is Ricci-flat. The harmonic prescription fixes its Kähler class. Calabi–Yau uniqueness and the gauge comparison at the start give \((\omega,h)=(\omega_0,h_0)\).

The existence or impossibility of a nonconstant torus solution with \(a\|R\|_\infty\ge\epsilon_3\) remains open here. The [covering argument](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/torus-covering.md) still makes any such seed at any positive coupling sufficient to refute the original universal assertion.
