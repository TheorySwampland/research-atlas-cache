# Vertical conductor descent in degree-two type III

Date: 2026-10-28 (Asia/Shanghai). Status: new derived result with a complete argument under the actual-contraction hypotheses below, pending independent mathematical review. This note does not prove a universal Chern bound or deformation finiteness.

Fifth-batch continuation: [the normalization differential](type-iii-normalization-differential.md) now expresses the remaining section term through actual divisorial and isolated failures of immersion. It gives \(c_2E\ge8(g-1)-4\eta(C)\), in particular \(-8\) when every analytic image branch is smooth, and strengthens the smooth-image criterion to \(C\) smooth if and only if \(Z=0\). The descent and multiplicity results below are retained.


**Sixth-batch strengthening.** [Hilbert scheme control](type-iii-hilbert-degeneration.md) proves that distinct normalized ruling fibers have distinct image curves, the image is analytically unibranch, and the support of \(Z\) is exactly the preimage of its singular points. Every singular image branch has multiplicity at least two, or at least three when unramified. The refined Chern bound is \(c_2E\ge-2-4\eta(C)\); coefficients of the conductor remain uncontrolled.

Seventh-batch continuation: the [smooth-image theorem](type-iii-smooth-image.md) forces \(C\) smooth and \(Z=0\) throughout this actual degree-two Type III sector. The descent identities below remain valid foundational formulas; their singular-image cases are now excluded by the additional Hilbert-deformation argument. This does not establish smoothness of degree-one centers.

## Result

Keep the actual primitive crepant type-III setup of [the quadratic-conductor note](type-iii-quadratic-conductor.md). The ambient threefold \(X\) is smooth projective with \(K_X\simeq\mathcal O_X\), the exceptional prime is \(E\), and its reduced integral image curve is \(C\). Assume degree-two Stein type. The previous note proves that the normalization is a smooth projective-line bundle

\[
\nu:S=E^{\mathrm n}\longrightarrow E,
\qquad \pi:S\longrightarrow T,
\qquad \tau:T\longrightarrow C^{\mathrm n},
\qquad \deg\tau=2,
\]

and that the full conductor on \(S\) is

\[
\Delta=D+\pi^*Z,
\]

where \(D\simeq T\) is a section and \(Z\geq0\) is an integral divisor. Set

\[
g=g(C^{\mathrm n}),\quad t=g(T),\quad
\delta=\ell(\mathcal O_{C^{\mathrm n}}/\mathcal O_C),\quad
b=\deg Z,\quad d=D^2,
\]

and let \(r\) be the ramification degree of \(\tau\). Finite direct images in quotients such as \(\mathcal O_{C^{\mathrm n}}/\mathcal O_C\) are understood.

**Theorem.** There is an effective divisor \(Z_0\) on \(C^{\mathrm n}\) such that

\[
\boxed{Z=\tau^*Z_0,\qquad
J=\mathcal O_{C^{\mathrm n}}(-Z_0)
\subseteq\mathfrak c_C\subseteq\mathcal O_C.}
\tag{V1}
\]

Here \(\mathfrak c_C\) is the conductor of the image curve. If

\[
\ell=\deg Z_0=\ell(\mathcal O_{C^{\mathrm n}}/J),
\qquad c=\ell(\mathcal O_{C^{\mathrm n}}/\mathfrak c_C),
\]

then

\[
\boxed{b=2\ell,\quad \ell\geq c,\quad
E^3=4(1-t)-d-4\ell,}
\]

\[
\boxed{c_2(X)E=4(g-1)+4r+2d-12\delta+8\ell.}
\tag{V2}
\]

This is valid at singular image points. It does not assume that the full conductor map is quadratic flat. Descent of its vertical divisor is weaker than quadratic flatness of the full conductor algebra.

There is also an intrinsic vertical conductor subcurve \(V\subset\mathscr D\), defined below, for which

\[
\boxed{Rf_*\mathcal O_V=\mathcal O_C/J,\qquad
\delta=\frac b2-h^0(V,\mathcal O_V).}
\tag{V3}
\]

All statements localize over \(C\). In particular, with \(b_p\) the total coefficient of \(Z\) over \(p\in C\),

\[
b_p=2\ell_p\geq2c_p\geq2\delta_p+2
\quad(p\in\operatorname{Sing}C).
\tag{V4}
\]

If the vertical conductor is absent above a point, that point of \(C\) is smooth. In fact every singular image point has \(b_p\geq4\), so total vertical mass \(b\leq2\) already forces \(C\) smooth. On an unramified pair of points of \(T/C^{\mathrm n}\), the two vertical conductor coefficients agree; at a ramification point, the coefficient is even.

Finally, there is an ambient multiplicity test. If

\[
\Sigma_3(E)=\{x\in E:\operatorname{mult}_xE\geq3\},
\]

then, as underlying sets,

\[
\boxed{\operatorname{Sing}C=f(\Sigma_3(E)).}
\tag{V5}
\]

In particular, a singular image requires an actual triple-or-higher point of the exceptional hypersurface. Multiplicity two at every point over an image point suffices to place it in the already controlled smooth-image sector.

## 1. Conductor duality on the actual surface

Write \(I\) for the common conductor ideal, \(\mathscr D\subset E\) for its full conductor subscheme, and use the following coherent sheaves on \(E\):

\[
\mathcal A=\mathcal O_{\mathscr D},\qquad
\mathcal B=\nu_*\mathcal O_\Delta,\qquad
Q=\nu_*\mathcal O_S/\mathcal O_E=\mathcal B/\mathcal A,
\qquad L=\mathcal O_E(-E).
\tag{V6}
\]

The surface \(E\) is Gorenstein and \(S\) is smooth. Therefore \(\nu_*\mathcal O_S\) is a maximal Cohen–Macaulay \(\mathcal O_E\)-module. Its dual is \(I\); its double dual is itself. More explicitly, \(I\) is maximal Cohen–Macaulay, \(\mathcal A\) is Cohen–Macaulay of dimension one, and \(\mathcal B\) and \(Q\) have no nonzero finite-length subsheaves. For \(\mathcal B\), this also follows from the fact that \(\Delta\) is Cartier on the smooth surface \(S\).

Apply \(\mathcal H\!om_E(-,\omega_E)\) to

\[
0\longrightarrow I\longrightarrow\mathcal O_E
\longrightarrow\mathcal A\longrightarrow0.
\]

Normalization duality and biduality identify the middle dual with

\[
\mathcal H\!om_E(I,\omega_E)
=\nu_*\mathcal O_S\otimes\omega_E.
\]

The resulting quotient is the dualizing module of \(\mathscr D\). Since \(\omega_E=\mathcal O_E(E)\),

\[
\boxed{Q\simeq\omega_{\mathscr D}\otimes L.}
\tag{V7}
\]

At any generic point \(\xi\) of the conductor curve, its local ring \(\mathcal A_\xi\) is Artinian. Its dualizing module has the same length as that ring. Consequently (V6)–(V7) give

\[
\ell_{\mathcal A_\xi}(\mathcal B_\xi)
=2\ell_{\mathcal A_\xi}(\mathcal A_\xi).
\tag{V8}
\]

These duality statements retain nilpotents and vertical components; replacing the conductor by its reduction would lose them.

## 2. Isolating the vertical conductor

Put \(W=\pi^*Z\subset S\). Define \(\mathcal O_V\) to be the image algebra in

\[
\mathcal A\longrightarrow\nu_*\mathcal O_W.
\tag{V9}
\]

This gives a closed subscheme \(V\subset\mathscr D\), supported over finitely many points of \(C\). Its injection into \(\nu_*\mathcal O_W\) shows that it has no finite-length subsheaves; hence \(V\) is a Cohen–Macaulay curve when nonempty. It contains the full generic multiplicity of every vertical component of \(\mathscr D\), and none of the horizontal component.

Let \(\mathcal K\) be the kernel in (V9). The divisor sequence for \(\Delta=D+W\) gives

\[
0\longrightarrow\mathcal O_D(-W)
\longrightarrow\mathcal O_\Delta
\longrightarrow\mathcal O_W\longrightarrow0.
\]

Thus

\[
\mathcal K=\mathcal A\cap\nu_*\mathcal O_D(-W)
\subseteq\nu_*\mathcal O_D(-W).
\tag{V10}
\]

The right side is finite over \(C\), since \(D\simeq T\) and \(T\to C\) is finite. Hence \(R^if_*\mathcal K=0\) for \(i>0\). The earlier conductor calculation supplies \(Rf_*\mathcal A=\mathcal O_C\). Pushing \(0\to\mathcal K\to\mathcal A\to\mathcal O_V\to0\) gives

\[
J=f_*\mathcal K
=\mathcal O_C\cap\eta_*\mathcal O_T(-Z),
\qquad Rf_*\mathcal O_V=\mathcal O_C/J,
\tag{V11}
\]

where \(\eta:T\to C\). In particular

\[
H^1(V,\mathcal O_V)=0,\qquad
u:=h^0(V,\mathcal O_V)=\ell(\mathcal O_C/J).
\tag{V12}
\]

The ideal \(J\) is nonzero: a sufficiently high power of the curve conductor, multiplied by functions vanishing at the finite image of \(Z\), lies in the intersection in (V11).

## 3. The vertical normalization quotient

Let \(Q_{\mathrm v}\subset Q\) be its maximal subsheaf supported over finitely many points of \(C\). Then

\[
Q_{\mathrm v}=\mathcal H\!om_{\mathcal A}
(\mathcal O_V,Q)
\simeq\omega_V\otimes L.
\tag{V13}
\]

For the first equality, \(\mathcal K\) in (V10) is supported horizontally. Its product with a vertical subsheaf of \(Q\) has finite support and must vanish, since \(Q\) is Cohen–Macaulay of dimension one. Conversely, a section annihilated by \(\mathcal K\) vanishes generically on the horizontal component, because \(\mathcal K=\mathcal A\) there. The second equality is finite duality for the closed Cohen–Macaulay subcurve \(V\subset\mathscr D\), followed by (V7).

The known normalization sequence gives

\[
f_*Q=\eta_*\mathcal O_T/\mathcal O_C.
\]

Its torsion over the integral curve \(C\) is exactly

\[
\mathcal O_{C^{\mathrm n}}/\mathcal O_C.
\]

Indeed, an element of \(\mathcal O_T\) has a class annihilated by a nonzero element of \(\mathcal O_C\) precisely when it belongs to \(\mathbb C(C)\cap\mathcal O_T=\mathcal O_{C^{\mathrm n}}\). Torsion sections of \(f_*Q\) are precisely sections of \(Q_{\mathrm v}\). Hence

\[
h^0(V,\omega_V\otimes L)=\delta.
\tag{V14}
\]

The pullback \(\nu^*L\) restricts to \(\mathcal O_{\mathbb P^1}(1)\) on every fiber of \(S\to T\). The thickened fiber divisor \(W\) has a filtration whose successive quotients are \(\mathcal O_{\mathbb P^1}\); the fiber normal bundle is trivial. Consequently

\[
H^0(W,\nu^*L^{-1}|_W)=0.
\]

Since \(\mathcal O_V\hookrightarrow\nu_*\mathcal O_W\), the same vanishing holds on \(V\). Serre duality on the Cohen–Macaulay projective curve \(V\) gives

\[
H^1(V,\omega_V\otimes L)=0.
\tag{V15}
\]

## 4. The exact half-degree identity

Every vertical reduced component \(F\subset\mathscr D\) is the image of one or more fibers \(F_a\simeq\mathbb P^1\) of \(S\to T\). The finite restriction \(\nu:F_a\to F\) has degree one, and \(\deg(L|_F)=1\): their positive integral product is \(\deg(\nu^*L|_{F_a})=1\). No assertion that \(F\) itself is smooth is needed.

At the generic point of \(F\), (V8) says that the sum of the vertical conductor multiplicities on the normalized branches is twice the multiplicity of \(F\) in \(V\). Multiplying by the degree one just calculated and summing gives

\[
\boxed{\deg_V L=\frac b2.}
\tag{V16}
\]

Degree here is the degree on a possibly nonreduced proper curve, computed from its fundamental cycle. In particular \(b\) is even, even before smoothness of \(C\) is known.

Riemann–Roch for \(L^{-1}|_V\), together with the preceding vanishing, gives

\[
\begin{aligned}
\delta
&=h^0(V,\omega_V\otimes L)
=h^1(V,L^{-1})\\
&=-\chi(V,L^{-1})
=\deg_V L-\chi(V,\mathcal O_V)
=\frac b2-u.
\end{aligned}
\tag{V17}
\]

Using (V11)–(V12), this is equivalently

\[
\boxed{\ell(\mathcal O_{C^{\mathrm n}}/J)=\delta+u=\frac b2.}
\tag{V18}
\]

## 5. Equality forces descent to the normalized image

Define the contracted ideal

\[
J'=\mathcal O_{C^{\mathrm n}}
\cap\eta_*\mathcal O_T(-Z).
\]

It is an invertible ideal on the smooth curve \(C^{\mathrm n}\), say \(J'=\mathcal O_{C^{\mathrm n}}(-Z_0)\). Clearly \(J\subseteq J'\).

At an unramified point of \(T/C^{\mathrm n}\), if the two coefficients of \(Z\) are \(a_1,a_2\), the coefficient of \(Z_0\) is \(\max(a_1,a_2)\). At a ramification point, a coefficient \(a\) in \(Z\) gives coefficient \(\lceil a/2\rceil\) in \(Z_0\). Thus

\[
b\leq2\deg Z_0,
\tag{V19}
\]

with equality exactly when \(Z=\tau^*Z_0\). Equations (V18)–(V19) give

\[
\frac b2
=\ell(\mathcal O_{C^{\mathrm n}}/J)
\geq\ell(\mathcal O_{C^{\mathrm n}}/J')
=\deg Z_0
\geq\frac b2.
\]

Every inequality is therefore an equality. Hence \(J=J'\) and \(Z=\tau^*Z_0\). Since \(J\) is an \(\mathcal O_{C^{\mathrm n}}\)-ideal contained in \(\mathcal O_C\), it lies in the curve conductor. This proves (V1), (V3), and the parity assertions.

The argument works over each image point. At a singular point, \(c_p-\delta_p=\ell(\mathcal O_{C,p}/\mathfrak c_{C,p})\geq1\). This proves (V4).

## 6. Chern compensation and the remaining section term

Substitute \(b=2\ell\) into the earlier exact formula to obtain (V2). The [local-type inequality](conductor-type.md) gives

\[
c_p\geq\left(1+\frac1{t_p}\right)\delta_p,\qquad
t_p=\operatorname{type}(\mathcal O_{C,p}).
\]

Therefore

\[
\boxed{
c_2(X)E\geq4(g-1)+4r+2d
+\sum_p\left(-4+\frac8{t_p}\right)\delta_p.}
\tag{V20}
\]

If every image singularity has local Cohen–Macaulay type at most two, the entire arithmetic-genus penalty is compensated:

\[
\boxed{c_2(X)E\geq4(g-1)+4r+2d.}
\tag{V21}
\]

Without a type restriction, the same deficit as in the degree-one note,

\[
\mathcal D(C)=\sum_p(3\delta_p-2c_p)_+,
\]

satisfies

\[
\boxed{c_2(X)E\geq4(g-1)+4r+2d-4\mathcal D(C).}
\tag{V22}
\]

The section self-intersection \(d\) remains. Neither (V21) nor (V22) is a uniform Chern lower bound: they cannot replace the missing ambient estimate on \(d\) when \(C\) is singular. The new result removes the separate arbitrary vertical mass from that question and forces its exact relation to a genuine ideal in the curve conductor.

For comparison, \(Z=0\) now directly implies \(J=\mathcal O_{C^{\mathrm n}}\subseteq\mathcal O_C\), hence \(C\) smooth. In that subcase the previous quadratic-conductor theorem applies, including its sharp \(-2\) bound. Positive vertical mass by itself does not imply that \(C\) is singular.

## 7. A two-generator and multiplicity criterion

The following local observation converts the conductor criterion into an ambient test.

At a point of \(\mathscr D\), suppose \(\mathcal B\) can be generated by at most two elements over \(\mathcal A\). There is a surjection \(\mathcal A^2\twoheadrightarrow\mathcal B\). At each generic point, (V8) makes its kernel zero. Its kernel is consequently finite length, but the Cohen–Macaulay module \(\mathcal A^2\) has no such nonzero submodule. Thus

\[
\boxed{\mu_{\mathcal A}(\mathcal B)\leq2
\quad\Longleftrightarrow\quad
\mathcal B\text{ is free of rank two locally}.}
\tag{V23}
\]

The converse is immediate. Notice that generic rank two alone would not prove this; the generic-length equality on every vertical component and Cohen–Macaulayness are used.

For a closed point \(x\in E\), put \(R=\mathcal O_{E,x}\) and \(M=(\nu_*\mathcal O_S)_x\). This is a rank-one maximal Cohen–Macaulay module over the two-dimensional hypersurface \(R\). Over the infinite residue field, choose a two-generated minimal reduction \(\mathfrak q\) of its maximal ideal. Then

\[
\mu_R(M)\leq\ell_R(M/\mathfrak qM)
=e_{\mathfrak q}(M)=e(R).
\tag{V24}
\]

The middle equality uses Cohen–Macaulayness and the last uses the rank-one multiplicity formula. The integer \(e(R)\) is \(\operatorname{mult}_xE\), equivalently the order of the local hypersurface equation in the regular local ring of \(X\).

The conductor quotient \(\mathcal B_x\) is a quotient of \(M\). Thus if \(\operatorname{mult}_xE\leq2\), it has at most two generators. By (V23), the conductor is locally free quadratic there. If this holds everywhere over an image point, the pointwise criterion in the preceding note makes \(C\) smooth near that point.

Conversely, over a smooth point of \(C\), the relative anticanonical conic calculation in that note gives the local hypersurface form

\[
x^2-z^a y^2=0,\qquad a\geq0,
\]

including the charts away from the vertex. Every point has multiplicity at most two. These two implications prove (V5). In particular, every failure of the full quadratic conductor condition has \(\mu_{\mathcal A}(\mathcal B)\geq3\), and is supported at an ambient point of multiplicity at least three.

## Sources and scope

The actual-contraction inputs are those already proved in [quadratic conductor](type-iii-quadratic-conductor.md): smooth ruled normalization, fiber degree one of \(-\nu^*E\), \(Rf_*\mathcal O_E=\mathcal O_C\), \(Rf_*\mathcal O_{\mathscr D}=\mathcal O_C\), and the exact cube/Chern formula. No new classification of arbitrary threefold contractions is imported.

The duality and degree steps use:

* [J. Kollár, *Duality and normalization*, arXiv:1811.00042](https://arxiv.org/pdf/1811.00042), especially conductor duality and biduality for torsion-free \(S_2\) modules. The displayed exact sequence (V7) is derived here from the common conductor ideal.
* [Stacks Project, Lemma 47.16.5](https://stacks.math.columbia.edu/tag/0A7U), the depth/Ext characterization used for Cohen–Macaulay duality; and [Section 53.4](https://stacks.math.columbia.edu/tag/0E31), duality on proper Cohen–Macaulay curves. These results apply to the full nonreduced \(V\).
* [Stacks Project, Section 33.44, especially Lemma 33.44.6](https://stacks.math.columbia.edu/tag/0AYQ), degree on a proper one-dimensional scheme and its fundamental-cycle formula.
* The ordinary parameter-reduction proof (V24) is included to make the multiplicity test independent of a surface-singularity list.

All of (V1)–(V5) concern an actual smooth crepant contraction. No claim is made that every abstract conductor algebra satisfying these necessary conditions is realizable. The subsequent differential theorem replaces the free section term by image-branch multiplicity and actual nonimmersion data, still requiring uniform control in the general singular-image sector. Neither the original finiteness problem nor the unrestricted negative-prime shortcuts are settled.
