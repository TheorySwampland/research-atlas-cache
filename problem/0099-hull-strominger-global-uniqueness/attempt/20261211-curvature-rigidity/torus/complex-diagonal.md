# Rigidity of smooth diagonal metrics with all six coordinates active

## Claim

Let \(X=X_x\times X_y\times X_z\) be a product of elliptic curves with linear holomorphic coordinates \(x,y,z\) on the universal cover. Suppose the positive smooth metric
\[
 \omega=i\sum_{j=x,y,z}g_j\,dj\wedge d\bar j
\]
solves the conformally balanced and Chern anomaly equations of [#99](../../../problem.md) at any \(a=\alpha'>0\), with the prescribed gauge equation and determinant. Then all \(g_j\) are constant. The harmonic prescription then identifies the metric with the reference. This excludes the whole diagonal family in this fixed linear frame, without a regularity radius, Fourier cutoff, or ellipticity assumption. The proof does not diagonalize a variable metric by variable changes of frame.

This proof uses the equations of [the old component reduction](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/torus-diagonal.md). It extends the stationary-coordinate argument of [the three-real-variable proof](diagonal.md), with a different way to obtain stationary sets and to treat their degeneracies. The [intersection lemma](intersection.md) is part of the proof.

## Equation

The flat tangent bundle and \(c_2(E)=0\) imply \(F_{h_0}=0\) by the Kähler HYM energy identity. Stability implies the unitary holonomy representation is irreducible, hence a line since the fundamental group is abelian. The determinant constraint then gives \(F_h=0\). Define
\[
 e^A=\sqrt{g_xg_yg_z}/g_x,\quad e^B=\sqrt{g_xg_yg_z}/g_y,\quad
 e^C=\sqrt{g_xg_yg_z}/g_z,\quad U=A+B+C .
\]
Conformal balance gives \(A=A(y,z), B=B(x,z), C=C(x,y)\). Each argument includes its complex conjugate. We use subscripts \(x,\bar x\) for \(\partial_x,\partial_{\bar x}\), and \(\Delta_x=\partial_x\partial_{\bar x}\), and similarly on the other factors. Set \(\lambda=2a\) in this note. For \(D_c=i\partial\bar\partial\), the diagonal curvatures give
\[
 D_c\omega+a\{(D_c U)^2+(D_c A)^2+(D_c B)^2+(D_c C)^2\}=0 .
\]
In particular the pure and mixed equations for \(x,z\) are
\[
 e^C\Delta_z e^B+e^A\Delta_x e^B
 +\lambda\left((\Delta_x U)(\Delta_z U)
 +(\Delta_x B)(\Delta_z B)-2|B_{x\bar z}|^2\right)=0,
\tag{1}
\]
\[
 \lambda\left((\Delta_y U) B_{x\bar z}-C_{x\bar y}A_{y\bar z}\right)
 =-(e^C)_x(e^A)_{\bar z}.
\tag{2}
\]
Use these also under every permutation of \(x,y,z\) and the associated \(A,B,C\), including complex conjugation. The gradient phases cannot, in general, be dropped in (2).

We use the following scalar observation. With smooth positive coefficients \(p,q\), a smooth real function \(b\) solving
\[
 p\Delta_x e^b+q\Delta_z e^b+2\lambda\left((\Delta_x b)(\Delta_z b)-|b_{x\bar z}|^2\right)=0
\tag{3}
\]
on the product is constant. At a minimum its Levi matrix is nonnegative and (3) forces that matrix to vanish. Write its determinant as half the cofactor contraction with the Levi matrix. With coefficients frozen at the given solution this is a real scalar linear equation for \(b\) with a first-order term and no zeroth-order term, uniformly elliptic near each minimum. The strong minimum principle gives constancy by connectedness. On a connected open set, a solution equal to a constant on a nonempty open subset equals it throughout. Indeed at a boundary point of local constancy all derivatives vanish, so the same linear equation is elliptic with smooth coefficients nearby, and [second-order elliptic unique continuation](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf) applies to the difference from the constant. We only use unique continuation at such points.

Suppose henceforth that the solution is nonconstant.

## A missing mixed derivative

If \(C_{x\bar y}\equiv0\), then \(C=c(x)+d(y)\) by holomorphicity on the compact factors. In the \(xy\) version of (1) integrate over \(x\). The multipliers \(\Delta_y U,\Delta_y C\) of \(\Delta_x U,\Delta_x C\) are independent of \(x\), and the remaining term gives a positive multiple of \(\Delta_y e^d=0\). Interchange \(x,y\) to get constant \(C\).

With \(C\) constant the \(xz\) mixed equation gives \((\Delta_y A)B_{x\bar z}=0\). On the open set of \(z\) where \(A(\cdot,z)\) is nonconstant we have \(B_{x\bar z}=0\) for all \(x\). The \(xy\) mixed equation then gives \(B_x=0\) for all \(x\). Integrating (1) over \(x\) gives
\[
 \Delta_z\left(e^C\int e^B\,dx-\lambda\int|B_x|^2\,dx\right)=0,
\]
where \(dx\) denotes flat area. Indeed \(\int\Delta_x B\,\Delta_z A=0\) and \(2\int\det(\partial\bar\partial B)=-\Delta_z\int |B_x|^2\) by integration by parts. In this calculation \(\int|B_{xz}|^2=\int|B_{x\bar z}|^2\) over \(x\), since the two scalar Cauchy–Riemann derivatives of \(B_z\) have equal \(L^2\) norms on the elliptic curve. The bracket is constant. Hence \(B\) is constant on that open set of \(z\), and \(\Delta_y A\,\Delta_z B=0\) everywhere. The \(yz\) pure equation reduces to (3) for \(A\), giving constant \(A\). Now (1) similarly gives constant \(B\). This contradicts the assumption. All three mixed derivatives are therefore nontrivial.

## A row of zeros

**Lemma.** Fix \(x=x_0\). If \(C_{x\bar y}(x_0,\cdot)=0\), then \(C_x(x_0,\cdot)=0\), and \(B_x(x_0,z)=0\) for all \(z\) where \(A(\cdot,z)\) is nonconstant.

In fact \(C_x=c\) is constant in \(y\). Suppress \(x_0\), set \(h(z)=B_x(x_0,z)\), and \(r(y,z)=e^{A+C}\). The \(xz,xy\) mixed equations give
\[
 \lambda(\Delta_y\log r)h_{\bar z}=-c\,r_{\bar z},
 \qquad
 \lambda h_{\bar z}A_{z\bar y}=h e^B(e^A)_{\bar y}.
\tag{4}
\]
Suppose \(c\ne0\). Conjugate the first relation to express \(A_z=r_z/r\), and insert its \(\bar y\) derivative in the second. This yields
\[
 -\lambda^2|h_{\bar z}|^2\,\partial_{\bar y}\!\left(\frac{\Delta_y\log r}{r}\right)
 =h\bar c\,e^B(e^A)_{\bar y}.
\tag{5}
\]
For fixed \(z\), both differentiated functions are real. A linear combination with constant complex coefficients whose \(\bar y\) derivative vanishes is constant on the elliptic curve. Thus \(h/c\) is real whenever \(A(\cdot,z)\) is nonconstant, including if \(h_{\bar z}=0\).

For any two fixed \(y_1,y_2\) let \(p(z)=A(y_1,z)-A(y_2,z)\). The second relation in (4), integrated by taking the difference of its \(\bar y\)-primitives on the compact curve, gives
\[
 h_{\bar z} p_z=W h p,\quad
 W=\lambda^{-1}e^B\int_0^1\exp(\tau A(y_1,z)+(1-\tau)A(y_2,z))\,d\tau>0 .
\tag{6}
\]
On \(\{p\ne0\}\), \(h/c\) equals \(b=\operatorname{Re}(h/c)\). Taking real parts in (6) gives \(\nabla b\cdot\nabla p=4W b p\) there for the Euclidean chart metric. Along the complete gradient flow of \(b\), the function \(b\) is nondecreasing. Starting with \(bp\ne0\) follow forward time if \(b>0\) and backward time if \(b<0\). Then \(|p|\) grows at least exponentially and cannot leave \(\{p\ne0\}\) at finite time. Compactness forbids this. Hence \(h=0\) on the open set where \(A(\cdot,z)\) is nonconstant. Now (4) implies \(A_z=0\) there. On the interior of the complementary set \(A_{y\bar z}=0\) as well. By continuity \(A_{y\bar z}\equiv0\), a contradiction.

Thus \(c=0\). If \(h\ne0\) at a point of the active open set, restrict to a smaller open set there where \(h\ne0\). The second identity in (4) forces \(h_{\bar z}\ne0\) throughout, and the first then gives \(\Delta_y(A+C)=0\). Thus \(A+C\) is constant in \(y\) for such \(z\), and \(A_{z\bar y}=0\). This contradicts (4) on that set and proves the lemma.

## Excluding inactive bands

Write
\[
 X_+=\{x:C(x,\cdot)\text{ is nonconstant}\},\qquad
 Z_+=\{z:A(\cdot,z)\text{ is nonconstant}\}.
\]
They are nonempty open sets. Write \(X_0,Z_0\) for the interiors of their complements. On each connected component \(O\) of \(X_0\), \(C\) is a constant, by the row lemma. Also \(B_x=0\) on \(O\times Z_+\). On each connected component \(L\) of \(Z_0\), \(A\) is a constant, and \(B_z=0\) on \(X_+\times L\).

Suppose \(O\) exists. For any \(L\), equation (1) on \(O\times L\) is (3) for \(B\) with constant positive coefficients. At a boundary point \(x_b\in\partial O\subset\overline{X_+}\), \(B(x_b,\cdot)\) is constant on \(L\). Likewise for \(z_b\in\partial L\subset\overline{Z_+}\), \(B(\cdot,z_b)\) is constant on \(O\). Thus all boundary values on \(\partial(O\times L)\) equal one constant, determined by any corner \((x_b,z_b)\). All positive-order derivatives vanish on that boundary too. For example at \(x_b\) every derivative involving \(z\) vanishes on \(L\) by approaching through \(X_+\), and every pure \(x\) derivative is constant on \(L\) and zero at a corner by approaching through \(O\times\overline{Z_+}\). The other side is symmetric. This does not require smooth component boundaries.

Extend \(B|_{O\times L}\) by the boundary constant to the full product. It is smooth because all the indicated jets match the constant extension, as is also seen by Taylor expansion of the original \(B\) at each boundary point. It solves (3) with the two constant coefficients throughout. Thus it is constant. For any \(x\in O\), (1) on \(O\times Z_+\) gives \(\Delta_z e^B=0\) there since \(B_x=0\) and \(C\) is constant. We have just proved the same on \(O\times Z_0\), including the case of no such components. By density \(e^{B(x,\cdot)}\) is harmonic everywhere. At this fixed \(x\), \(B,C\) are constant in the remaining variables. The \(yz\) pure equation is (3) for \(A\), a contradiction. This excludes \(O\) and, by permutation, every inactive band.

It follows that all the active sets in the row lemma are dense. Define
\[
 S_x=\{x:B_x(x,\cdot)\equiv C_x(x,\cdot)\equiv0\}
\]
and define \(S_y,S_z\) by permutation. The row lemma now gives
\[
 x\in S_x\quad\Longleftrightarrow\quad
 C_{x\bar y}(x,\cdot)\equiv0
 \quad\Longleftrightarrow\quad B_{x\bar z}(x,\cdot)\equiv0 .
\tag{7}
\]
These sets are closed and have empty interior. In fact an open set of stationary \(x\)'s would give vanishing first and second \(x\) derivatives of \(B,C\), whence (1) and the \(xy\) pure equation give constant \(B(x,\cdot),C(x,\cdot)\) for those \(x\).

## Existence of stationary coordinates

At any fixed \(y\), use the mixed equations with the index pairs \(x,y\) and \(z,y\) in the form
\[
 \lambda
 \begin{pmatrix}
 \Delta_z U&-B_{x\bar z}\\
 -B_{z\bar x}&\Delta_x U
 \end{pmatrix}
 \binom{C_{x\bar y}}{A_{z\bar y}}
 =
 -\binom{(e^B)_x(e^A)_{\bar y}}{(e^B)_z(e^C)_{\bar y}} .
\tag{8}
\]
Let \((x_0,z_0)\) be a boundary point of the minimum set of \(B\) in the connected product \(X_x\times X_z\). Such a point exists since \(B\) is nonconstant. If either component of the column on the left is nonzero there for some \(y\), it stays nonzero in a neighborhood with \(y\) fixed. Multiply by the adjugate and divide by that component. The determinant
\[
 (\Delta_x U)(\Delta_z U)-|B_{x\bar z}|^2
\]
is a smooth linear combination of the first derivatives of \(B\) on this neighborhood, with coefficients taken from the solution. Take real parts if necessary. In (1) the remaining second-order quadratic term is exactly \(\lambda\det(\partial\bar\partial B)\). At the minimum this nonnegative determinant and the positive linear trace term force the Levi matrix to vanish. The same local minimum principle as for (3), with the added first-order terms, gives constancy near the point. This is impossible on the boundary of the minimum set. Both entries in (8) therefore vanish for every \(y\). By (7), \(x_0\in S_x\), \(z_0\in S_z\). Permuting proves that all three stationary sets are nonempty.

## The equation at a stationary coordinate

Fix \(x_0\in S_x\). Suppress it from the notation and set
\[
 u(z)=e^{B(x_0,z)},\quad v(y)=e^{C(x_0,y)},\quad
 E(z)=\Delta_x B(x_0,z),\quad F(y)=\Delta_x C(x_0,y),\quad R=e^{A(y,z)} .
\]
The \(yz\) mixed equation, the conjugate of the \(xy\) mixed equation differentiated in \(x\), and the \(xz\) mixed equation differentiated in \(\bar x\), evaluated at \(x_0\), give
\[
\begin{aligned}
 \lambda(E+F)A_{y\bar z}&=-v_y u_{\bar z},\\
 \lambda\big((\Delta_z U)F_y-A_{y\bar z} E_z\big)&=-u E R_y,\\
 \lambda\big((\Delta_y U)E_{\bar z}-A_{y\bar z}F_{\bar y}\big)&=-v F R_{\bar z}.
\end{aligned}
\tag{9}
\]
The \(xz\) pure equation reads
\[
 v\Delta_z u+R u E+
 \lambda\big((E+F)(\Delta_z A+\Delta_z B)+E\Delta_z B\big)=0 ,
\tag{10}
\]
and the \(xy\) equation is symmetric under \((u,z,E)\leftrightarrow(v,y,F)\).

Both \(u,v\) are nonconstant. Otherwise \((E+F)A_{y\bar z}=0\). If \(E_z\) is nonzero on an open set, the multiplier \(E+F\) has no interior zero there in the product with \(X_y\), so \(A_{y\bar z}\) vanishes on an entire open band, contrary to (7) and the empty interior of \(S_z\). The same argument applies to \(F\). Thus \(E,F\) are constants, both zero by the last two equations in (9), since \(A\) depends on both arguments. Then (10) and its permutation make \(u,v\) constant, and the pure \(yz\) equation is (3) for \(A\), impossible.

### Absence of plateaus in the second derivatives

We first prove that on any connected open set \(J\) of \(z\)'s where \(E\) is constant, \(u\) must be constant. Suppose otherwise and shrink to a region with \(u_{\bar z}\ne0\). Choose an open set in \(y\) with \(v_y\ne0\). By (9), \(E+F\ne0\) on this rectangle. If \(F\) vanishes throughout the \(y\) set, the second equation gives \(R_y=0\) throughout the rectangle, contradicting the first. Thus we can shrink further so that \(F\ne0\). On the rectangle, the first and third identities give
\[
 R_{\bar z}=k(y)u_{\bar z},\qquad
 k(y)=-\frac{v_y F_{\bar y}}{v F(E+F)},\qquad
 \partial_y(k/R)=-\frac{v_y}{\lambda(E+F)}.
\]
The last identity follows by differentiating \(A_{\bar z}=R_{\bar z}/R\) and cancelling \(u_{\bar z}\). Multiply it by \(R^2\) and take \(\partial_{\bar z}\). The derivative of \(k_y R-k R_y\) is zero, since \(R_{\bar z}=k u_{\bar z}\). Hence \(v_y R k u_{\bar z}=0\), forcing \(k=0\) throughout. Again \(A_{y\bar z}=0\) contradicts (9). This proves the assertion and its permutation for \(F,v\). In particular neither \(E\) nor \(F\) is constant globally.

Conversely, on any open region where \(u\) is constant, \(E_z=0\). Otherwise \((E+F)A_{y\bar z}=0\) there gives the same forbidden band as above. Let \(J\) be a connected component of the interior of \(\{du=0\}\), if any. Here \(E\) is constant. On an open \(y\) set with \(F\ne0\) and \(F+E\ne0\), which exists by nonconstancy of \(F\), (9) gives \(A_{y\bar z}=R_{\bar z}=0\) for every \(z\in J\). Equation (10) then gives \(E=0\) on \(J\). In particular on all of \(X_y\times J\) we have
\[
 F A_{y\bar z}=0,\qquad F R_{\bar z}=0 .
\tag{11}
\]

On \(X_y\times J\), the pure \(yz\) equation reduces to (3) for \(A\), with coefficients \(u,v\). Indeed \(\Delta_z B=0\), and \((\Delta_y C)(\Delta_z A)=0\) by (11) where \(F\ne0\) and by constancy of \(v\) on the interior of \(\{F=0\}\), hence everywhere by continuity. In particular \(\Delta_y R=0\) where \(F\ne0\) on this band.

Choose \(z_b\in\partial J\), possible since \(u\) is nonconstant. This point is in the closure of \(\{du\ne0\}\), by the local connectedness of small balls. On \(\{du\ne0\}\) the set \(E\ne0\) is dense by the first paragraph of this subsection. By (11) with the roles interchanged, \(R_y=0\) for those \(z\) and every \(y\) in the interior of \(\{F=0\}\), since \(v\) is locally constant there. Passing to \(z_b\) gives \(\Delta_y R(y,z_b)=0\) for those \(y\). For \(F\ne0\) this equality holds by approaching \(z_b\) from \(J\). Thus by density \(R(\cdot,z_b)\) is harmonic, hence constant. Now (11) says \(R\) equals this same constant on the nonempty open set \(\{F\ne0\}\times J\). By unique continuation for (3), \(A\) is constant throughout \(X_y\times J\). This contradicts absence of inactive bands. No such \(J\) exists. Therefore \(u,v,E,F\) are each nonconstant on every nonempty open subset of their respective factors.

### Nondegeneracy and sign

The first equation in (9) implies \(du(z)=0\) only if \(A_{y\bar z}(\cdot,z)\equiv0\), because \(F=-E(z)\) has empty interior in \(y\). By (7) and its permutation we have
\[
 \{du=0\}=S_z,\qquad \{dv=0\}=S_y .
\tag{12}
\]
If \(z_0\in S_z\) then \(E_z(z_0)=0\), because \(B_z(\cdot,z_0)=0\). Suppose also \(E(z_0)=0\). The second equation of (9) gives \((\Delta_z U)F_y=0\) for every \(y\) at \((x_0,z_0)\). The set \(F_y\ne0\) is dense, so \(\Delta_z A(y,z_0)=-\Delta_z B(x_0,z_0)\) is constant in \(y\). This contradicts the preceding subsection applied on the stationary face \(z=z_0\). Consequently \(E(z_0)\ne0\). Interchanging the stationary coordinates also gives \(\Delta_z B(x_0,z_0)\ne0\), hence \(\Delta_z u(z_0)\ne0\). The same conclusions hold for \(v\) on \(S_y\).

Now \(E(z)+F(y)\) is never zero. Otherwise the first identity of (9) and (12) imply, after interchange, \(z\in S_z\). Differentiate that identity by \(\partial_z\). At the alleged zero \(E_z=0\), and \(\Delta_z u\ne0\), so \(v_y=0\), hence \(y\in S_y\). Apply \(\partial_{\bar y}\partial_z\) to the original identity at the point. Since \(E+F=E_z=F_{\bar y}=0\) and the mixed derivative of \(E+F\) vanishes, the left side is zero but the right side equals \(-(\Delta_y v)(\Delta_z u)\ne0\). This proves strict sign on each connected stationary face.

## Two positive faces

At a global minimum of \(A\) restricted to the nonempty compact set \(S_y\times S_z\), each coordinate separately minimizes \(A\) on its entire factor with the other fixed. Indeed by (12) on the other stationary face every critical point of the one-variable restriction belongs to the corresponding stationary set. Hence \(\Delta_y A,\Delta_z A\ge0\). Here \(A_y=A_z=A_{y\bar z}=0\). For any \(x\), the \(yz\) pure equation yields
\[
 \lambda(\Delta_y U)(\Delta_z U)
 =-e^{C+A}\Delta_z A-e^{B+A}\Delta_y A-\lambda(\Delta_y A)(\Delta_z A)\le0 .
\]
Strict sign on both faces shows this product is negative. In each pair of directions at least one direction therefore has a positive stationary face. Thus two distinct directions have positive faces.

After relabeling let these be \(x=x_0,\ z=z_0\). To match [the intersection lemma](intersection.md) use its notation afresh. On their intersection put
\[
 u=e^{B(x_0,z_0)},\quad v=e^{C(x_0,y)},\quad w=e^{A(y,z_0)},\qquad
 (E,D,M,N)=\frac{\lambda}{u}(\Delta_x B,\Delta_z B,\Delta_x U,\Delta_z U).
\]
Then \(M,N>0\) and \(E,D\) are constants. The common critical set of \(v,w\) is \(S_y\), with both Laplacians nonzero there by (12) and nondegeneracy. The \(xz\) pure equation and (9) on the two faces give
\[
 MN+ED+wE+vD=0,\quad N\,dM=-E\,dw,\quad M\,dN=-D\,dv .
\]
The two other pure equations yield (III) of the lemma with \(\Delta_y=\frac14\Delta_{\rm real}\), \(|\partial_y A|^2=\frac14|\nabla A|^2\), and \(t=wv/\lambda\) before multiplying by four. Equivalently use the lemma with its parameter \(\lambda/4=a/2\) and real derivatives. It rules out this system. This contradiction proves the claim.

## Remaining scope

The diagonal condition gave both the separated dependence of \(A,B,C\) and the specific factorization of each mixed equation. The argument as given does not supply such functions for nondiagonal metrics or metrics on an arbitrary Calabi–Yau threefold.
