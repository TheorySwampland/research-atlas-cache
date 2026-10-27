# Hilbert scheme control of vertical degeneration in degree-two type III

Date: 2026-10-28 (Asia/Shanghai). Status: sixth-batch proposed deductions, pending independent mathematical review. This note strengthens the normalization-differential argument using the actual family of embedded ruling fibers. It does not prove an unrestricted prime-divisor Chern bound or deformation finiteness.

Seventh-batch continuation: [the critical-Hilbert argument](type-iii-smooth-image.md) proves that every moving reduced Hilbert branch in this exact degree-two setting is smooth. Combined with the support theorem below, it gives \(P=Z=0\), a smooth image \(C\), and \(c_2E=8(g-1)+3r\ge-2\). Thus the singular-image possibilities left by the sixth-batch inequalities are excluded. The embedded-family, separation and support arguments below are inputs to the new proof.

## Setup and main conclusions

Retain the actual degree-two Type III contraction of [the differential note](type-iii-normalization-differential.md):

\[
f:X\longrightarrow Y,\quad E\subset X,\quad C=f(E)_{\mathrm{red}},
\]

\[
\nu:S=E^{\mathrm n}\longrightarrow E\subset X,\qquad
\pi:S\longrightarrow T,\qquad
\tau:T\longrightarrow C^{\mathrm n}.
\]

Here \(X\) is smooth projective with \(K_X\simeq\mathcal O_X\), \(S\) is a smooth \(\mathbf P^1\)-bundle, and \(\tau\) is a connected double cover. Let

\[
g=g(C^{\mathrm n}),\quad t=g(T)=2g-1+r/2,
\]

where \(r\) is the ramification degree. The full normalization conductor is

\[
\Delta=D+\pi^*Z,\qquad D\simeq T,\qquad
Z=\tau^*Z_0,\qquad
\mathcal O_{C^{\mathrm n}}(-Z_0)\subseteq\mathfrak c_C.
\tag{H1}
\]

Write \(\eta(C)=\sum_{p,i}(m_{p,i}-1)\), where \(m_{p,i}\) is the multiplicity of an analytic image branch. Let \(u(C,\tau)\) count the nonsmooth analytic branches of \(C\) over which \(\tau\) is unramified.

The previous differential construction gives

\[
\mathcal Q=\nu^*T_X/T_{S/T},\qquad
\alpha:\pi^*T_T\longrightarrow\mathcal Q,
\]

\[
P=\sum_{q\in T}a_q q,\qquad
\widetilde\alpha:\pi^*(T_T(P))\longrightarrow\mathcal Q,
\qquad
\Xi=Z(\widetilde\alpha),\qquad z=\ell(\mathcal O_\Xi),
\]

where \(\pi^*P\) is the divisorial zero of \(\alpha\), \(\Xi\) is zero dimensional, and

\[
a=\deg P,\qquad
\boxed{c_2(X)E=4(t-1)-2a+z.}
\tag{H2}
\]

Every ruling fiber \(F_q=\pi^{-1}(q)\) maps isomorphically onto a smooth embedded rational curve in \(X\), and its degree against \(-E\) is one.

**Theorem.** The following strengthenings hold.

1. If \(q\) lies over an analytic image branch of multiplicity \(m_i\), and its ramification index is \(e_q\in\{1,2\}\), then
   \[
   \boxed{a_q\leq\max\{e_qm_i-2,0\}.}
   \tag{H3}
   \]
   Thus
   \[
   \boxed{a\leq2\eta(C)-2u(C,\tau).}
   \tag{H4}
   \]
2. Every ramification fiber of \(\tau\), and every fiber in \(\operatorname{Supp}P\), meets \(\Xi\). In particular
   \[
   \boxed{z\geq r+2u(C,\tau).}
   \tag{H5}
   \]
   The extra \(2u(C,\tau)\) uses the exact support statement in (H6).
3. Distinct normalized ruling fibers have distinct image curves in \(X\). Consequently
   \[
   \boxed{\operatorname{Supp}P=\operatorname{Supp}Z
   =(\tau:T\to C)^{-1}(\operatorname{Sing}C)}
   \tag{H6}
   \]
   as subsets of \(T\), with the normalization map to \(C\) understood. Moreover \(C\) is analytically unibranch at every point.
4. Every analytic branch at a singular image point has multiplicity at least two; if \(\tau\) is unramified over that branch, its multiplicity is at least three. In particular
   \[
   \boxed{\eta(C)=0\quad\Longrightarrow\quad C\text{ smooth}.}
   \tag{H7}
   \]
5. The improved Chern bound is
   \[
   \boxed{
   c_2(X)E\geq8(g-1)+3r-4\eta(C)+6u(C,\tau)
   \geq-2-4\eta(C).
   }
   \tag{H8}
   \]

Thus the preceding hypothetical smooth-analytic-branch cases with \(c_2E=-8,-6\), or \(-4\) do not occur. In that sector the image itself is smooth, and the already proved smooth-image formula applies. The bound \(c_2E\geq-6\) is also valid in the larger sector \(\eta(C)\leq1\). No uniform bound on \(\eta(C)\) is established here.

## 1. The ruling is an actual family in the Hilbert scheme

The morphism

\[
(\nu,\pi):S\longrightarrow X\times T
\tag{H9}
\]

is a closed immersion. It is proper and quasi-finite, because its fiber over each \(q\) is the closed immersion \(F_q\hookrightarrow X\). Hence it is finite. The cokernel of the finite evaluation map

\[
\mathcal O_{X\times T}\longrightarrow(\nu,\pi)_*\mathcal O_S
\]

vanishes on each fiber over \(T\), so it vanishes by Nakayama's lemma. This proves the claim.

Since \(S\to T\) is smooth, (H9) is a flat family of embedded curves. Their Hilbert polynomial with respect to any fixed ample line bundle on \(X\) is constant. There is therefore a classifying morphism

\[
\lambda:T\longrightarrow\operatorname{Hilb}(X).
\tag{H10}
\]

It is nonconstant: a constant family of image curves would force the surface \(\nu(S)=E\) to have dimension one. It is proper and finite onto its reduced image curve \(\mathcal H\).

Moreover \(\lambda:T\to\mathcal H\) is birational. If its generic degree were greater than one, a general embedded image curve would come from at least two distinct ruling fibers. Each maps isomorphically onto that curve, so a general point of \(E\) would have at least two inverse images under \(\nu\), contradicting birationality. Thus \(T\) is the normalization of the integral curve \(\mathcal H\). This observation does not yet claim that \(\lambda\) is injective at special points.

At a smooth embedded curve \(F\subset X\),

\[
T_{[F]}\operatorname{Hilb}(X)
=\operatorname{Hom}(I_F/I_F^2,\mathcal O_F)
=H^0(F,N_{F/X}).
\tag{H11}
\]

One can see the formula directly by lifting the ideal of \(F\) over \(\mathbf C[\epsilon]/(\epsilon^2)\): the coefficient of \(\epsilon\), modulo \(I_F\), is precisely a homomorphism \(I_F/I_F^2\to\mathcal O_F\). Under this identification, the differential of (H10) is the normal component of the derivative of the family (H9), namely \(\alpha|_{F_q}\).

## 2. A divisorial differential zero requires a residual zero

For every \(q\), the divided differential restricts to a nonzero section

\[
s_q\in H^0(F_q,N_{\nu(F_q)/X}).
\tag{H12}
\]

It is not identically zero, because otherwise \(F_q\) would still be a divisorial zero after division by the maximal divisor \(\pi^*P\).

Let \(k_q\) be the degree of the zero divisor of \(s_q\) on \(F_q\simeq\mathbf P^1\). The determinant of the normal bundle is \(\mathcal O_{\mathbf P^1}(-2)\), by adjunction in the smooth \(K\)-trivial threefold. Saturating the section gives

\[
0\longrightarrow\mathcal O(k_q)
\longrightarrow N_{\nu(F_q)/X}
\longrightarrow\mathcal O(-2-k_q)
\longrightarrow0.
\]

The extension splits, since \(H^1(\mathcal O(2k_q+2))=0\). Hence

\[
\boxed{N_{\nu(F_q)/X}
=\mathcal O(k_q)\oplus\mathcal O(-2-k_q).}
\tag{H13}
\]

Also

\[
k_q=\ell(\mathcal O_{\Xi\cap F_q}),\qquad
z\geq\sum_q k_q.
\tag{H14}
\]

The last inequality keeps the full zero scheme: taking its quotient by a base uniformizer can decrease its length. All but finitely many \(k_q\) vanish.

**Lemma.** If \(a_q>0\), then \(k_q>0\).

Suppose instead that \(k_q=0\). Then (H13) gives \(N=\mathcal O\oplus\mathcal O(-2)\), so (H11) says that the full Hilbert scheme has tangent dimension one at \([\nu(F_q)]\). It contains the nonconstant image curve \(\mathcal H\), so its local dimension is at least one. Its local dimension and embedding dimension are therefore both one, making the local ring regular. In particular \(\mathcal H\) agrees with the Hilbert scheme near this point and is a smooth curve there.

Its finite birational normalization map from \(T\) is consequently an isomorphism near \(q\). Thus \(d\lambda_q\ne0\). On the other hand \(a_q>0\) says that \(\alpha|_{F_q}=0\), so (H11) gives \(d\lambda_q=0\), a contradiction. This proves the lemma.

In particular

\[
\boxed{\operatorname{Supp}P\subseteq\pi(\operatorname{Supp}\Xi),
\qquad z\geq\#\operatorname{Supp}P.}
\tag{H15}
\]

The argument does not assert \(z\geq a\) when coefficients of \(P\) exceed one.

## 3. The branch derivative inequality is strict

The preceding note proved \(a_q\leq e_qm_i-1\) by choosing a local image-curve function \(h\) attaining the multiplicity \(m_i\), lifting it to a regular function \(H\) on the target \(Y\), and pairing \(\alpha\) with the regular ambient differential \(d(f^*H)\).

Retain that construction on a neighborhood of the entire compact fiber \(F_q\). If \(s\) is a local uniformizer of \(T\) at \(q\), put

\[
A_q=e_qm_i-1.
\]

The pairing equals

\[
\frac{d(h\circ\tau)}{ds}=s^{A_q}v(s),
\qquad v(0)\ne0.
\tag{H16}
\]

The covector \(d(f^*H)\) kills \(T_{S/T}\), so it defines a regular functional on \(\mathcal Q\) over the whole fiber neighborhood. The function \(v(s)\) is pulled back from \(T\); its leading coefficient is independent of the point of \(F_q\).

Suppose \(A_q>0\) and \(a_q=A_q\). Dividing \(\alpha\) by its full divisorial factor makes its pairing in (H16) a unit along all of \(F_q\). Therefore \(s_q\) is nowhere zero. But \(a_q>0\), contradicting the lemma of the previous section. Thus

\[
a_q<A_q\quad\text{if }A_q>0.
\]

If \(A_q=0\), the old inequality gives \(a_q=0\). These two assertions are exactly (H3).

For an unramified nonsmooth analytic branch, its two points have total coefficient at most \(2(m_i-2)\). For a ramified branch, its one point has coefficient at most \(2m_i-2\). A smooth branch contributes zero in either case. Summing proves (H4).

The unit pairing is essential. A pointwise inequality on orders at the generic point of a fiber would not by itself produce this strict improvement.

## 4. Ramification forces residual zeros

Let

\[
\Gamma=\nu(D)_{\mathrm{red}}\subset E\subset X.
\]

This is an integral horizontal proper curve, so \(\Gamma\to C\) is finite. The generic rank-two conic has a vertex rational over \(\mathbf C(C)\), hence \(\Gamma\to C\) has degree one. Its normalization is \(C^{\mathrm n}\). Since \(D\simeq T\) is normal, the map \(D\to\Gamma\) factors as

\[
D=T\xrightarrow{\tau}C^{\mathrm n}\longrightarrow\Gamma\subset X.
\tag{H17}
\]

At any ramification point \(q\) of \(\tau\), the differential of \(\nu|_D\) is zero. Because \(D\) is a section of \(\pi\), its tangent line lifts the base tangent direction defining \(\alpha\). Therefore \(\alpha\) vanishes at \(D\cap F_q\).

If \(a_q=0\), this is a zero of the divided section, so \(D\cap F_q\in\Xi\). If \(a_q>0\), the Hilbert scheme lemma already gives a zero somewhere on \(F_q\). Thus every ramification fiber meets \(\Xi\), whether or not it is a divisorial differential zero. Distinct points of \(T\) give disjoint fibers. We have proved

\[
z\geq\#\bigl(\operatorname{Ram}\tau\cup\operatorname{Supp}P\bigr).
\tag{H18}
\]

The argument uses the reduced smooth section \(D\) and its actual finite map. No involution on a nonflat full conductor algebra is assumed.

## 5. Distinct ruling fibers cannot have the same image

Suppose two distinct fibers \(F_1,F_2\subset S\) map isomorphically onto the same embedded curve \(F\subset X\).

Work in complex analytic neighborhoods of the compact curve \(F\). Its inverse image under the finite proper normalization is a finite disjoint union of ruling fibers mapping onto \(F\), together with possibly isolated points. Choose disjoint neighborhoods of these connected components. Removing the closed image of their complement gives a sufficiently small neighborhood of \(F\) whose normalization is split into these disjoint pieces.

Accordingly the reduced divisor \(E\) decomposes there into finitely many analytic surface components

\[
E=\sum_j E_j.
\]

Each \(E_j\) is an effective Cartier divisor on the smooth ambient analytic threefold. A component whose normalization contains \(F_1\) does not contain \(F_2\), and conversely. For any component \(E_j\), choose one of \(F_1,F_2\) whose normalized surface neighborhood is not contained in \(E_j\).

The pullback of \(E_j\) to that smooth normalized surface neighborhood is an effective Cartier divisor. Its degree on the chosen ruling fiber is nonnegative. To make this statement explicit even when the pulled-back divisor contains the fiber: divide its canonical section by the maximal power of a local base uniformizer. The fiber has trivial normal bundle, so this division leaves the restricted line-bundle degree unchanged and gives a nonzero holomorphic section on the entire \(\mathbf P^1\). That degree must be nonnegative.

The normalization maps the chosen fiber isomorphically to \(F\), so the degree just computed is \(E_j\cdot F\). Thus every \(E_j\cdot F\geq0\). Summing yields

\[
E\cdot F=\sum_j E_j\cdot F\geq0.
\]

But the actual fiber degree is \(E\cdot F=-1\). This contradiction proves that distinct ruling fibers have distinct image curves.

The argument uses an analytic neighborhood only to separate the finitely many normalization components along a compact curve. The line-bundle degrees on that curve agree with the original algebraic intersection degrees.

## 6. The image is analytically unibranch

Fix \(p\in C\). The retained identity \(f_*\mathcal O_E=\mathcal O_C\), together with properness, implies that the full fiber \(E_p\) is connected by Stein factorization. This statement does not require flatness of \(E\to C\) or reducedness of the fiber.

Suppose the analytic germ \((C,p)\) had at least two branches. Shrink a complex analytic neighborhood of \(p\) in the target until these branches meet only at \(p\). Its inverse image on the finite normal base \(T\) is a union of disjoint small neighborhoods of the points above \(p\). The inverse image of the entire fiber under the surface normalization is exactly

\[
\nu^{-1}(E_p)=\coprod_{q\mapsto p}F_q.
\]

Using properness of the finite normalization as in the preceding section, the corresponding surface neighborhoods have closed finite images near \(E_p\). They give distinct analytic surface components of \(E\), each a Cartier divisor in the smooth ambient threefold. Group these components according to the analytic branch of \(C\) which they dominate. Every branch group is nonempty.

Two components assigned to different image branches cannot meet over \(p\). If they met at \(x\), their two local hypersurface equations in the smooth threefold would have a one-dimensional intersection germ through \(x\): the equations have no common surface component, and two equations in a regular local ring of dimension three have codimension at most two. Choose an irreducible intersection curve germ \(K\).

Its image is contained in both image branches and hence is the point \(p\). On the normalization of either surface component, the inverse image of \(K\) is one dimensional because normalization is finite. Its only possible vertical support is the ruling fiber belonging to that component. Therefore the two distinct normalized ruling fibers have the same image curve germ \(K\). Their embedded image curves are irreducible, so equality on an analytic curve germ makes them the same image curve. This contradicts §5.

The branch groups thus give nonempty disjoint closed subsets covering the underlying fiber \(E_p\). With finitely many groups, each is also open in that fiber. This contradicts connectedness. Therefore

\[
\boxed{C\text{ is analytically unibranch at every point}.}
\tag{H6u}
\]

In the notation of the theorem, \(u(C,\tau)\) may consequently be read as the number of singular image points over which the double cover is unramified. The branch-based definition was retained to keep the inequalities compatible with the preceding differential note.

## 7. Exact support of vertical degeneration and image-branch restrictions

At the generic point of a vertical image curve \(F\), the preceding result says that there is exactly one point in its normalization: any other preimage dominating \(F\) would be a second normalized ruling fiber with the same image. Thus the corresponding transverse reduced plane-curve germ is unibranch.

The earlier differential calculation identifies

\[
a_q=m_F-1,
\]

where \(m_F\) is the multiplicity of that transverse branch. If \(a_q=0\), the branch has multiplicity one, so is smooth and has zero conductor. Therefore the coefficient of \(Z\) at \(q\) is zero. The converse follows from \(2P\leq Z\). Hence

\[
\boxed{\operatorname{Supp}P=\operatorname{Supp}Z.}
\tag{H19}
\]

Over a smooth point of \(C\), every analytic branch has multiplicity one. Formula (H3) gives \(a_q=0\), so (H19) gives \(Z_q=0\).

Conversely, at a singular local curve point, the curve conductor has strictly positive exponent on every analytic branch. Indeed a zero exponent on one branch would place the corresponding nontrivial idempotent of the normalization inside the local curve ring; in the single-branch case a zero exponent would make the ring normal. Both are impossible at a singular local point. The inclusion in (H1) therefore gives positive coefficient of \(Z_0\) on every branch, hence positive coefficient of \(Z\) at every point above it.

This proves (H6). At every branch of a singular image point one consequently has \(a_q>0\). Formula (H3) then forces

\[
\boxed{
m_i\geq2\text{ if ramified},\qquad
m_i\geq3\text{ if unramified}.
}
\tag{H20}
\]

In particular, the presence of even one smooth analytic branch at an image point forces that point to be smooth. Statement (H7) follows.

The support equality also finishes the refined residual-length statement (H5). Each unramified singular point contributes two points to \(\operatorname{Supp}P\), neither a ramification point. Every ramified singular point is already counted in \(\operatorname{Ram}\tau\). Thus the union in (H18) has exactly \(r+2u(C,\tau)\) elements, proving \(z\geq r+2u(C,\tau)\).

This also settles a locality issue left open by the preceding note: a higher-exponent conic degeneration over a smooth point of \(C\) is impossible even when the global curve \(C\) has singularities elsewhere. The vertical divisor is supported exactly over the singular points. Only its support has been determined; no equality of its coefficients with those of \(P\) is claimed.

## 8. Chern consequence and remaining numerical branch

Use (H2), (H4), (H5), and Riemann--Hurwitz:

\[
\begin{aligned}
c_2(X)E
&=8(g-1)+2r-2a+z\\
&\geq8(g-1)+3r-4\eta(C)+6u(C,\tau).
\end{aligned}
\]

If \(g=0\), connectedness of the double cover gives \(r\geq2\), so the first three terms are at least \(-2\). If \(g\geq1\), they are nonnegative. This proves (H8).

When \(\eta(C)=0\), (H7) makes the image smooth, and the earlier exact formulas apply:

\[
E^3=10(1-g)-\frac32r,\qquad
c_2E=8(g-1)+3r\geq-2.
\tag{H21}
\]

In particular the only negative pair in this sector remains \((E^3,c_2E)=(7,-2)\). The preceding weaker numerical possibilities \(-8,-6,-4\) have been excluded by actual embedded-fiber geometry.

The sector \(\eta(C)\leq1\) satisfies \(c_2E\geq-6\). If \(\eta(C)=1\), (H20) says there is exactly one singular image point with a single analytic branch of multiplicity two, and the double cover ramifies over that branch. This does not bound its normalization defect \(\delta\): a multiplicity-two branch can have arbitrarily large contact data.

A possible equality \(c_2E=-6\) in this larger sector would require

\[
g=0,\quad r=2,\quad t=0,\quad
\eta(C)=1,\quad u(C,\tau)=0,\quad
a=2,\quad z=2.
\tag{H22}
\]

The positive coefficient of \(P\) is concentrated at the singular image branch, while the second ramification point lies over a smooth image point. Each ramification fiber then contains one reduced residual differential zero and has normal bundle \(\mathcal O(1)\oplus\mathcal O(-3)\); every other normalized fiber has normal bundle \(\mathcal O\oplus\mathcal O(-2)\). The corresponding cube is

\[
E^3=9-6\delta.
\tag{H23}
\]

The support of \(Z\) is the same single normalized point as the support of \(P\); its descent and \(2P\leq Z\) give \(\ell=\deg Z_0\geq2\). No stronger coefficient identity is used.

These are necessary conditions, not a construction or an exclusion of equality. The new lower bound therefore does not restore a positive-cube implication in the singular-image sector.

For general degree-two centers, the remaining issue is control of the nonsmooth branch multiplicity sum \(\eta(C)\). The theorem has neither bounded this sum nor proved an unrestricted \(-6\) Chern bound. It also supplies no existence theorem for global kernels, no bound on all marked flop classes, and no solution of deformation finiteness.

## References and verification scope

The sole inherited geometric package is [normalization differential](type-iii-normalization-differential.md), together with [vertical conductor descent](type-iii-vertical-conductor.md). The new steps use the genuine Hilbert family, elementary normal-bundle cohomology on \(\mathbf P^1\), and the proper finite normalization over compact analytic fibers.

- [Stacks, the Hilbert functor](https://stacks.math.columbia.edu/tag/0CZX) and [properties of the Hilbert functor](https://stacks.math.columbia.edu/tag/0DM5): representability and the separated fixed-Hilbert-polynomial parameter space.
- [A. Okounkov, *Lectures on K-theoretic computations in enumerative geometry*, §3.4.2](https://www.math.columbia.edu/~okounkov/PCMI_lectures.pdf): the tangent-space formula \(T_{[F]}\operatorname{Hilb}(X)=\operatorname{Hom}(I_F,\mathcal O_F)\), also explained directly in §1 above.
- [Stacks, Definition 10.60.10](https://stacks.math.columbia.edu/tag/00KD): equality of local dimension and embedding dimension gives a regular local ring.
- [Stacks, Theorem 37.53.4](https://stacks.math.columbia.edu/tag/03H0): Stein factorization and connected fibers for the proper map with \(f_*\mathcal O_E=\mathcal O_C\).

The strict derivative inequality and the ramification contribution were sharpened during targeted independent cross-checking of the Hilbert argument. No classification of contraction germs, equivariant Lefschetz calculation, or equisingularity theorem is imported.
