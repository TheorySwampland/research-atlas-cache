# Cubic fixed indices in Gorenstein embedding codimension three

Date: 2026-10-28, Asia/Shanghai. Status: new local theorems for the actual integrated cubic family, together with finite necessary tests on candidates. The full-ring inputs and the preceding results retain their pending independent mathematical review. No example is needed for the argument. The remaining non-complete-intersection centers are restricted by equivariant duality, the Pfaffian structure theorem, and the actual unchanged quadratic and cubic equations.

## Main conclusions

Retain the actual full minimum-selector ring and the cubic setting of the [numerical fixed-center note](cubic-numerical-fixed-center-budget.md). In particular
\[
K_{\rm tan}=\ker c_3,\qquad
\tau=V-3r+9\ne0,\qquad
s_\xi=\dim L_\xi(\ker\rho),\qquad
k_\xi=\operatorname{rank}\beta_\xi.
\tag{PF1}
\]
Suppose first that a primary-zero \(\xi\in K_{\rm tan}\) is already integrated. At a fixed center \(a\), let
\[
A=\widehat{\mathcal O}_{X_\xi,a},\qquad
H_a=A/(g(b)-b:b\in A),\qquad
\ell_a=\dim_{\mathbb C}H_a,
\]
\[
Q_a=A/(p_1,p_2,p_3,p_4),\qquad
c_a=\operatorname{Tr}(g\mid Q_a).
\tag{PF2}
\]
The four actual parameters have characters \((\zeta,\zeta,\zeta^2,\zeta^2)\), where \(\zeta^3=1\) and \(\zeta\ne1\). The preceding work proves that \(A\) is four-dimensional and Gorenstein, the parameters are regular, and \(Q_a\) has a perfect invariant multiplication pairing. In particular its socle character is trivial and \(c_a\) is an integer.

Write \(e_a=\dim_{\mathbb C}\mathfrak m_A/\mathfrak m_A^2\). When \(e_a=7\), choose a minimal equivariant presentation
\[
A=P/I,\qquad
P=\mathbb C[[z_1,\ldots,z_{v_0},x_1,\ldots,x_{v_1},y_1,\ldots,y_{v_2}]],
\]
\[
I\subset\mathfrak m_P^2,\qquad
v_0+v_1+v_2=7.
\tag{PF3}
\]
The characters of \(z,x,y\) are \(1,\zeta,\zeta^2\). Here \(v_0=\dim T_aH_\xi\), so \(v_0=0\) is equivalent to \(H_a=\mathbb C\), and \(v_0>0\) is equivalent to a nonreduced fixed local algebra.

**Theorem 1 — the length bound extends to all nonreduced fixed centers of embedding dimension seven.**
\[
\boxed{
e_a=7,\quad v_0>0
\quad\Longrightarrow\quad
|c_a|\le\ell_a.
}
\tag{PF4}
\]
More precisely \(v_0\le3\); for \(v_0=3\), \(c_a=\ell_a\); for \(v_0=2\), \(c_a\in\{0,\ell_a,-\ell_a\}\). The case \(v_0=1\) also satisfies (PF4), without requiring that the magnitude be either zero or the full length.

For \(e_a\le6\), the earlier Gorenstein low-codimension theorem makes \(A\) a local complete intersection, and the same bound already holds. Consequently, if
\[
|\tau|>\operatorname{length}H_\xi,
\tag{PF5}
\]
some nonzero-index center either has \(e_a\ge8\), or has \(e_a=7\) and a reduced fixed local algebra. The former statement “embedding dimension at least seven” has thus acquired a further alternative at equality.

**Theorem 2 — a reduced center has an exact relation-character formula.** Suppose \(e_a=7\) and \(v_0=0\). Let
\[
n_j=\dim_{\mathbb C}(I/\mathfrak m_PI)_{\zeta^j},
\qquad n=n_0+n_1+n_2,\qquad
\delta\equiv v_1+2v_2\pmod3,
\]
\[
\chi_1=n_0+n_1\zeta+n_2\zeta^2.
\tag{PF6}
\]
Then
\[
\boxed{
c_a=
\frac{9\bigl(1-\chi_1+\zeta^\delta\overline{\chi_1}-\zeta^\delta\bigr)}
{(1-\zeta)^{v_1}(1-\zeta^2)^{v_2}},
\qquad
|c_a|\le\left\lfloor\frac{n+1}{3}\right\rfloor.
}
\tag{PF7}
\]
The minimal equation number \(n\) is odd. Writing \(n=2m+1\), the Buchsbaum–Eisenbud theorem gives
\[
\boxed{I\subset\mathfrak m_P^m.}
\tag{PF8}
\]
It follows that
\[
\boxed{
|c_a|\ge3
\quad\Longrightarrow\quad
n\ge9,\quad I\subset\mathfrak m_P^4.
}
\tag{PF9}
\]
Thus an index of magnitude at least three requires the absence of every genuine quadratic and cubic initial relation in a minimal local presentation. This concerns ordinary local order, not the original weighted degree.

**Theorem 3 — an invariant quadratic relation restores the length bound.** In the reduced \(e_a=7\) case, suppose the quadratic initial ideal is nonzero. Then \(n\le5\), and \(|c_a|\le2\). If \(|c_a|=2\), necessarily
\[
\boxed{\delta\ne0,\qquad n_\delta=5,\qquad n_j=0\ (j\ne\delta).}
\tag{PF10}
\]
In particular, a nonzero invariant quadratic initial relation implies
\[
\boxed{|c_a|\le1=\ell_a.}
\tag{PF11}
\]
The same conclusion holds if the quadratic initial relations contain a nonzero element whose character differs from \(\zeta^\delta\).

The actual quadratic equations and the mixed \(xy\) terms of the unchanged cubic equations give such initial relations by restriction to \(\ker J_\xi(a)\). In particular a nonzero restricted mixed cubic row supplies the invariant quadratic in (PF11). Section 6 states the exact candidate test and explains why formal elimination cannot alter these quadratic restrictions.

## Inputs and primary references

The source is fixed at
[8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds).
The [weighted Francia strand](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-francia-top-resolution-strand.md) supplies the actual parameters and the equation-weight cutoff; the [all-Chern Artin interface](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/low-chern-quartic-ring-interface.md), equation (18), supplies the central Gorenstein Hilbert vector.

The specific inherited local inputs are proved in the [fixed-section note](cubic-fixed-section-obstruction.md), Sections 2–4, and the [LCI index note](cubic-lci-fixed-center-bound.md): actual four-dimensional local rings, the regular four-parameter quotient, its globally perfect invariant pairing, integer local traces, and their sum. The [moment algebra](cubic-moment-algebra-quotient.md) and [numerical fixed-center note](cubic-numerical-fixed-center-budget.md) supply the active-center count, finite septic module, and exact character blocks. The [complete cubic obstruction](cubic-obstruction-kernel.md) supplies the actual integrated polynomial family. These conclusions about the fiber are invoked only after integration is assumed.

The additional primary theorem is D. A. Buchsbaum and D. Eisenbud, *Algebra Structures for Finite Free Resolutions, and Some Structure Theorems for Ideals of Codimension 3*, American Journal of Mathematics **99** (1977), 447–485:
[author-hosted original PDF](https://eisenbud.github.io/papers/pdfs/1977-002.pdf),
[DOI 10.2307/2373926](https://doi.org/10.2307/2373926).
Theorem 1.5 on printed p. 455 gives the self-duality of the minimal Gorenstein resolution; Theorem 2.1 and Corollary 2.2 on printed pp. 456–457 give its odd alternating Pfaffian presentation and odd minimal generator count. The proof below supplies the needed equivariant twist; it does not cite an unverified equivariant version of that theorem. For regular Koszul resolutions and the elementary parameter-number bound, see [Stacks, tag 062D](https://stacks.math.columbia.edu/tag/062D) and [tag 00KD](https://stacks.math.columbia.edu/tag/00KD).

## 1. Minimal presentation and the top character

All arguments through Section 5 concern the completed local ring of an already integrated class. An eigenbasis of \(\mathfrak m_A/\mathfrak m_A^2\) has eigenvector lifts by averaging under the finite group. The resulting power-series map is an equivariant minimal presentation (PF3). Its defining ideal has height three, since \(\dim A=4\).

The fixed local algebra is
\[
H_a=S/\bar I,\qquad S=\mathbb C[[z_1,\ldots,z_{v_0}]],
\tag{PF12}
\]
where \(\bar I\) is obtained by setting every \(x,y\) to zero. The ideal \(\bar I\) contains no linear term because \(I\subset\mathfrak m_P^2\). This proves the stated identification of \(v_0\) with the fixed tangent dimension. Also, the \(v_1+v_2=7-v_0\) noninvariant variables generate a primary ideal in the four-dimensional local ring \(A\). Hence \(7-v_0\ge4\), or \(v_0\le3\).

Let \(F_\bullet\) be a minimal equivariant \(P\)-free resolution of \(A\). It has length three and its last term has rank one. Choose an eigenbasis at each free module; its reduction modulo \(\mathfrak m_P\) is the corresponding Tor representation. Write \(\chi^\delta\) for the character of \(F_3/\mathfrak m_PF_3\).

This character is determined by the actual local parameter quotient. Tensor \(F_\bullet\) with the Koszul complex on lifts of \(p_1,\ldots,p_4\). It is a minimal \(P\)-free resolution of \(Q_a\): regularity on \(A\) makes it exact, and every differential entry is in \(\mathfrak m_P\). The product of the four parameter characters is
\[
\zeta^2(\zeta^2)^2=1.
\]
Its last free term therefore has the same character as \(F_3\).

On the other hand, the top homology of the ambient variable Koszul complex on \(Q_a\) is its socle tensored with the determinant of the ambient variable representation. The perfect invariant pairing makes that socle character trivial. It follows that
\[
\boxed{\delta\equiv v_1+2v_2\pmod3.}
\tag{PF13}
\]
This also verifies, rather than presumes, the local canonical character. The module \(\operatorname{Ext}_P^3(A,P)\) is free of rank one over \(A\), with generator character \(\chi^{-\delta}\). An eigenvector lift of its residue generator is an actual generator by Nakayama. Tensoring with the ambient canonical character \(\chi^\delta\) gives an invariant generator of \(\omega_A\).

Dualizing the resolution and tensoring by \(\chi^\delta\) therefore produces another equivariant minimal resolution of \(A\). An equivariant comparison map is obtained by averaging a comparison map lifting the identity of \(A\); minimality makes it an isomorphism. Thus, up to the usual differential signs,
\[
\boxed{
F_i\simeq\operatorname{Hom}_P(F_{3-i},P)\otimes\chi^\delta.
}
\tag{PF14}
\]
In particular \(F_2/\mathfrak m_PF_2\) is the dual of \(F_1/\mathfrak m_PF_1\), twisted by \(\chi^\delta\). No equivariant choice of a Pfaffian matrix is needed for this conclusion.

## 2. A finite Tor computation of the trace

Put
\[
C_\bullet=F_\bullet\otimes_PS,\qquad
T_i=H_i(C_\bullet)=\operatorname{Tor}_i^P(A,S),\qquad
\Xi=\sum_i(-1)^i\operatorname{Tr}(g\mid T_i).
\tag{PF15}
\]
Every \(T_i\) has finite length: its support is contained in the finite intersection defined by \(I\) and the noninvariant variables, namely \(\operatorname{Spec}H_a\). Also \(T_0=H_a\), on which \(g\) acts trivially.

Compute \(\operatorname{Tor}^P(Q_a,S)\) in two ways. The Koszul resolution of \(S\) by the noninvariant ambient variables, tensored with the finite algebra \(Q_a\), gives Euler trace
\[
c_a(1-\zeta)^{v_1}(1-\zeta^2)^{v_2}.
\]
Alternatively use \(F_\bullet\) tensored with the four-parameter Koszul complex. On tensoring with \(S\), every parameter is zero because its character is nontrivial. The parameter factor is an exterior algebra with zero differential, and its Euler character is
\[
(1-\zeta)^2(1-\zeta^2)^2=9.
\]
Consequently
\[
\boxed{
c_a(1-\zeta)^{v_1}(1-\zeta^2)^{v_2}=9\Xi.
}
\tag{PF16}
\]
The first computation takes traces on finite-dimensional chain spaces. The second takes traces on the finite homology of \(C_\bullet\), then tensors with a finite exterior algebra. No trace on an infinite-dimensional free power-series module occurs.

## 3. Duality of the finite homology and its ordinary Euler characteristic

Restriction of (PF14) to \(S\) makes \(C_\bullet\) self-dual with the same twist. For any finite-length \(S\)-module \(M\),
\[
\operatorname{Ext}_S^j(M,S)=0\quad(j\ne v_0),
\]
and the character of \(\operatorname{Ext}_S^{v_0}(M,S)\) is the dual character of \(M\). This follows directly from the invariant-variable Koszul resolution for the residue field and an equivariant composition series of \(M\): all simple factors are one-dimensional characters, and \(\operatorname{Ext}^{v_0}\) is exact on finite-length modules.

The homology-to-Ext spectral sequence for the dual of the finite free complex \(C_\bullet\) therefore has only one nonzero Ext row. Combining it with (PF14) gives
\[
\boxed{
T_i\simeq
\operatorname{Ext}_S^{v_0}(T_{3-v_0-i},S)\otimes\chi^\delta.
}
\tag{PF17}
\]
In particular its character identity is
\[
\operatorname{char}T_i
=\chi^\delta\,\overline{\operatorname{char}T_{3-v_0-i}},
\]
and \(T_i=0\) for \(i>3-v_0\). The bars here invert the three finite-group characters.

There is an additional ordinary length identity when \(v_0<3\):
\[
\boxed{\sum_i(-1)^i\dim_{\mathbb C}T_i=0.}
\tag{PF18}
\]
Indeed these same Tor groups are computed by the Koszul complex on the \(7-v_0>4\) noninvariant variables in the Cohen–Macaulay ring \(A\). Their ideal is primary. Choose an invertible constant linear change of these generators such that the first four are a system of parameters, hence a regular sequence. The remaining Koszul factors are then a complex over the finite algebra obtained from those four parameters. Its alternating total dimension is the length of that algebra times \((1-1)^{3-v_0}=0\). This change of generators is used only for ordinary lengths; it need not preserve their separate characters.

For \(v_0=3\), the four noninvariant variables themselves form a regular system of parameters on \(A\). In that case \(T_i=0\) for \(i>0\), and \(T_0=H_a\).

## 4. Nonreduced fixed local algebras

We now prove (PF4).

If \(v_0=3\), (PF17) applied to \(T_0=H_a\) forces \(\delta=0\). Since \(v_1+v_2=4\), (PF13) then gives \(v_1=v_2=2\). Equation (PF16) yields
\[
c_a=\ell_a.
\tag{PF19}
\]

If \(v_0=2\), only \(T_0,T_1\) can be nonzero, and (PF17) gives
\[
\operatorname{char}T_1=\ell_a\chi^\delta.
\]
Hence
\[
\Xi=\ell_a(1-\zeta^\delta).
\tag{PF20}
\]
For \(\delta=0\) the trace is zero. Otherwise the numerator factor has magnitude \(\sqrt3\), while the denominator of (PF16) has magnitude \(3^{5/2}\). Thus \(|c_a|=\ell_a\). Integrality gives the asserted two possible signs.

If \(v_0=1\), the outer terms have characters
\[
\operatorname{char}T_0=\ell_a,\qquad
\operatorname{char}T_2=\ell_a\chi^\delta.
\]
Write \(\operatorname{char}T_1=b_0+b_1\chi+b_2\chi^2\). Equations (PF17)–(PF18) give
\[
b_j=b_{\delta-j},\qquad b_0+b_1+b_2=2\ell_a.
\tag{PF21}
\]
The three possibilities give exactly
\[
\begin{array}{c|c|c}
\delta&\text{middle multiplicities}&\Xi\\ \hline
0&(b_0,b_1,b_1)&3b_1\\
1&(b_0,b_0,b_2)&3(b_0-\ell_a)\zeta^2\\
2&(b_0,b_1,b_0)&3(b_0-\ell_a)\zeta
\end{array}
\tag{PF22}
\]
with \(0\le b_1\le\ell_a\) in the first row and \(0\le b_0\le\ell_a\) in the other two rows. Therefore \(|\Xi|\le3\ell_a\). The denominator of (PF16) now has magnitude \(27\), giving \(|c_a|\le\ell_a\).

These arguments require only the actual Gorenstein duality and finite fixed scheme, not a complete-intersection presentation of the center.

## 5. Reduced centers and Pfaffian order

If \(v_0=0\), then \(S=\mathbb C\). Minimality makes every differential of \(F_\bullet\otimes_P\mathbb C\) zero. Equations (PF14)–(PF16) give exactly the formula in (PF7).

For its bound, write its numerator as
\[
1-\zeta^\delta+
\sum_{j=0}^2 n_j(\zeta^{\delta-j}-\zeta^j).
\]
Every displayed difference has magnitude at most \(\sqrt3\). Since \(v_1+v_2=7\), (PF16) gives \(|c_a|\le(n+1)/3\), and the integer trace gives the floor.

It is useful to keep the exact absolute values:
\[
\boxed{
3|c_a|=
\begin{cases}
|n_2-n_1|,&\delta=0,\\
|1-n_0+n_1|,&\delta=1,\\
|1-n_0+n_2|,&\delta=2.
\end{cases}
}
\tag{PF23}
\]
For example, the numerator before taking absolute value is \((n_2-n_1)(\zeta-\zeta^2)\) when \(\delta=0\), and \((1-n_0+n_\delta)(1-\zeta^\delta)\) when \(\delta\ne0\). Thus the integers on the right of (PF23) must be divisible by three. The full formula (PF7), including \(v_1,v_2\), determines the sign.

The Buchsbaum–Eisenbud structure theorem writes the height-three Gorenstein ideal minimally as the submaximal Pfaffians of a \((2m+1)\)-by-\((2m+1)\) alternating matrix with entries in \(\mathfrak m_P\). Each such Pfaffian is a sum of products of \(m\) entries. This proves (PF8), with \(n=2m+1\), and hence (PF9).

More generally, if the actual local ideal has a nonzero initial relation of ordinary order \(d\), then
\[
n\le2d+1,\qquad
|c_a|\le\left\lfloor\frac{2d+2}{3}\right\rfloor.
\tag{PF24}
\]
A relation of order at most three therefore gives \(|c_a|\le2\). The original weighted degree bound eight does not itself give such an ordinary local order bound after eliminating variables with nonzero linear equations.

If a quadratic initial relation is nonzero, then \(n\le5\). The case \(n=3\) is a complete intersection and has \(|c_a|\le1\). In the remaining case \(n=5\), (PF23) proves (PF10): at \(\delta=0\) the difference has magnitude at most five, and at \(\delta\ne0\) a numerator of magnitude six is possible only with \(n_\delta=5\) and both other counts zero.

Because \(I\subset\mathfrak m_P^2\), taking quadratic initial parts defines an equivariant linear map
\[
I/\mathfrak m_PI\longrightarrow
\mathfrak m_P^2/\mathfrak m_P^3.
\tag{PF25}
\]
Indeed \(\mathfrak m_PI\subset\mathfrak m_P^3\). If (PF10) holds, its whole image has the single nontrivial character \(\chi^\delta\). This proves (PF11) and its character refinement.

A further immediate necessary condition, valid for every Gorenstein four-dimensional center of embedding dimension seven, is
\[
\boxed{
\dim_{\mathbb C}\operatorname{im}
[I/\mathfrak m_PI\longrightarrow\mathfrak m_P^2/\mathfrak m_P^3]
\le5.
}
\tag{PF26}
\]
If that image is zero there is nothing to prove; otherwise the preceding Pfaffian argument gives at most five minimal generators. This condition does not require the fixed local algebra to be reduced.

## 6. The unchanged low equations give actual quadratic tests

Return temporarily to a primary-zero candidate \(\xi\in\ker c_3\), with its exact finite polynomial tuple
\[
\mathcal F_\xi=F+u_\xi+v_\xi,\qquad
A_\xi^{\rm cand}=\mathbb C[x,y,z,w]/(\mathcal F_\xi).
\tag{PF27}
\]
This notation is only a candidate algebra. It is not the specialization of an assumed flat family. Its center algebra \(H_\xi\), Jacobian, and tangent spaces can be computed before deciding integration. The four-dimensional Gorenstein and trace statements are imposed below only as necessary consequences of integration.

Let \(a\) be a closed center and put
\[
V_a=\ker J_\xi(a).
\tag{PF28}
\]
The exact character blocks of this Jacobian are (NB44)–(NB47) in the numerical fixed-center note. The primitive variables have weights \(1,2,3,4\). Minimality excludes linear primitive variables from the original relations. Since \(\xi\in\ker c_3\), all equations of weights two and three remain unchanged:
\[
\mathcal F_2=F_2(x),\qquad
\mathcal F_3=F_3(x,y)=F_3^{xxx}(x)+F_3^{xy}(x,y).
\tag{PF29}
\]
Here \(F_2\) is quadratic in the weight-one variables, while \(F_3^{xy}\) is bilinear in the weight-one and weight-two variables. These rows have zero first derivative at every center \(x=y=w=0,\ z=a\).

Their ordinary quadratic parts therefore give the two exact spaces
\[
\begin{aligned}
\mathcal Q_{a,2}&=\operatorname{span}\{F_2|_{V_a}\},&
\lambda_{a,2}&=\dim\mathcal Q_{a,2},\\
\mathcal Q_{a,0}&=\operatorname{span}\{F_3^{xy}|_{V_a}\},&
\lambda_{a,0}&=\dim\mathcal Q_{a,0}.
\end{aligned}
\tag{PF30}
\]
The characters of these polynomial spaces are respectively \(\zeta^2\) and \(1\), so their sum is direct. The restrictions mean substitution of the coordinate-linear inclusion \(V_a\) into the original ambient tangent space; one must use the full Jacobian kernel.

To verify that these are genuine minimal-local quadratic relations, choose independent linear equations in the full local ideal and eliminate their corresponding variables formally. The surviving variables give a minimal presentation with tangent space \(V_a\). Each eliminated variable is its prescribed tangent-linear expression plus terms of order at least two. Because every row in (PF29) has zero first jet, substitution leaves its quadratic jet exactly equal to (PF30). Quadratic corrections in the eliminated variables can affect only order at least three. Thus (PF30) embeds as a polynomial subspace of the actual quadratic initial ideal in the minimal presentation. No independence among the primitive variables has been assumed.

Consequently integration requires
\[
\boxed{
e_a=7\quad\Longrightarrow\quad
\lambda_{a,0}+\lambda_{a,2}\le5.
}
\tag{PF31}
\]
A candidate with \(e_a=7\) and a larger dimension is excluded, regardless of whether its fixed local algebra is reduced.

At a reduced \(e_a=7\) center, the sharper conclusions are
\[
\boxed{
\begin{array}{rcl}
\lambda_{a,0}+\lambda_{a,2}>0&\Longrightarrow& |c_a|\le2,\\[2pt]
\lambda_{a,0}>0&\Longrightarrow& |c_a|\le1,\\[2pt]
\lambda_{a,2}>0,\ \delta\ne2&\Longrightarrow& |c_a|\le1.
\end{array}}
\tag{PF32}
\]
In particular an unchanged cubic row can enforce the stronger bound through its mixed \(xy\) term. It is its ordinary quadratic initial term at the center that is being used, not its original weighted degree.

These tests become smaller outside the support of the septic module. If \(t_a=0\) and \(q_a=0\) in (NB46)–(NB47), projection from the \(\zeta\)-character block of \(V_a\) onto the \(x\)-coordinates identifies that block with
\[
X_a=\ker D_1(a)\subset U_1^*;
\]
the \(w\)-coordinates are uniquely determined by \(x\). The other nontrivial block is
\[
Y_a=\ker J_2(a)\subset U_2^*.
\tag{PF33}
\]
Thus the two calculations in (PF30) use \(F_2|_{X_a}\) and \(F_3^{xy}|_{X_a\times Y_a}\). This reduction uses the previously proved \(x\)-\(w\) Schur quotient; it does not set the quartic coordinates independently to zero. At most \(\dim\mathcal M_\xi\le w\) centers have \(q_a>0\). The local theorem itself does not need \(q_a=0\).

For the exact formula (PF7), one must also determine the **minimal local** relation characters, rather than count all original weighted rows. There is an intrinsic finite-dimensional interface for doing so. Let
\[
\widetilde P=\widehat{\mathcal O}_{\mathbb A^{r+\eta+\mu+w},a},
\qquad
\widetilde I=(\mathcal F_\xi)\widetilde P,\qquad
\widetilde{\mathfrak m}=\mathfrak m_{\widetilde P}.
\]
The map taking the linear jet of a relation is
\[
d_a:\widetilde I/\widetilde{\mathfrak m}\widetilde I
\longrightarrow\widetilde{\mathfrak m}/\widetilde{\mathfrak m}^{\,2}.
\tag{PF34}
\]
After the independent linear equations are eliminated, it induces an equivariant isomorphism
\[
\boxed{
I/\mathfrak m_PI\simeq\ker d_a.
}
\tag{PF35}
\]
Indeed in eliminated coordinates the full ideal is
\((b_1,\ldots,b_R,I)\), where the \(b_i\) have independent linear parts and \(I\) lies in the square of the remaining maximal ideal. Modulo the maximal ideal times the full ideal, the classes of the \(b_i\)'s give precisely the image of \(d_a\), and the remaining summand is \(I/\mathfrak m_PI\). Therefore
\[
n_j
=\dim\bigl(\widetilde I/\widetilde{\mathfrak m}\widetilde I\bigr)_{\zeta^j}
-\operatorname{rank}(d_a)_{\zeta^j}.
\tag{PF36}
\]
The first term is computed with the actual local dependencies among the candidate equations. Evaluating all syzygies of the actual candidate ideal at \(a\) presents this finite relation space. The unmodified central syzygies, or the number of equation rows of a given weight, cannot be substituted for it without verification.

Equations (PF30) and (PF34)–(PF36) are meaningful for a candidate. Under integration, the first gives the Pfaffian rank restrictions and the second gives the exact local trace (PF7). This does not turn either computation into a sufficient integration criterion.

## 7. Global trace budgets and a stronger exclusion certificate

Assume first that the candidate integrates. Write
\[
\ell_\xi=\operatorname{length}H_\xi,\qquad
\ell_\xi\le1+\mu-s_\xi,
\]
and recall that exactly \(k_\xi+1\) centers have nonzero local index, with
\[
\tau=\sum_a c_a,\qquad k_\xi=\operatorname{rank}\beta_\xi.
\tag{PF37}
\]
Suppose every center has \(e_a\le7\), and let \(\mathcal E\) be the set of all centers with \(e_a=7\) and reduced \(H_a\). Define \(\widehat c_a\) for \(a\in\mathcal E\) by the exact right side of (PF7), using its actual minimal local relation characters. Then
\[
\boxed{
\left|\tau-\sum_{a\in\mathcal E}\widehat c_a\right|
\le \ell_\xi-\#\mathcal E.
}
\tag{PF38}
\]
This keeps the signs of the exceptional local indices. Indeed \(\widehat c_a=c_a\); every remaining center is either a local complete intersection or a nonreduced embedding-dimension-seven center. Its index is bounded by its length, and each point of \(\mathcal E\) has length one. No low-order relation hypothesis is needed for (PF38).

A coarser bound that uses only relation counts is
\[
\boxed{
|\tau|
\le \ell_\xi+
\sum_{\substack{a\in\mathcal E\\ c_a\ne0}}
\left(\left\lfloor\frac{n_a+1}{3}\right\rfloor-1\right).
}
\tag{PF39}
\]
Every summand is nonnegative, since a height-three ideal has at least three minimal generators. Thus it remains a valid necessary bound if the sum is extended over all of \(\mathcal E\).

Continue to assume \(e_a\le7\) at every center, and now assume that each reduced embedding-dimension-seven center has a nonzero initial relation of ordinary order at most three. Every such center then has \(|c_a|\le2\). Let \(b_\xi\) be the number of those centers for which the stronger bound \(|c_a|\le1\) has not been established; for example, the tests in (PF32) remove centers from this count. Then
\[
\boxed{
|\tau|
\le \ell_\xi+\min\{b_\xi,k_\xi+1\}
\le \ell_\xi+k_\xi+1
\le2\ell_\xi.
}
\tag{PF40}
\]
Only active centers can contribute an extra unit beyond the length budget. The bound \(k_\xi+1\le \ell_\xi\) follows because these are distinct points of the finite center scheme.

If every reduced embedding-dimension-seven center has a nonzero invariant quadratic initial relation, Theorem 3 gives the stronger statement
\[
\boxed{
\bigl[e_a\le7\text{ for every center}\bigr]
\quad\Longrightarrow\quad
|\tau|\le \ell_\xi.
}
\tag{PF41}
\]
The mixed cubic test \(\lambda_{a,0}>0\) is one directly available way to verify the additional hypothesis.

Conversely, without any universal claim that those quadratic restrictions are nonzero, the preceding results give the structural implication
\[
\boxed{
|\tau|>\ell_\xi+k_\xi+1
\quad\Longrightarrow\quad
\begin{gathered}
\text{some nonzero-index center has }e_a\ge8,\\
\text{or has }e_a=7,\ H_a=\mathbb C,\ I_a\subset\mathfrak m_{P_a}^{\,4}.
\end{gathered}
}
\tag{PF42}
\]
For if all active centers had \(e_a\le7\), and every reduced one had a relation of order at most three, the same length and active-count proof as (PF40) would contradict the strict inequality. A readily usable sufficient numerical condition for the left side is
\[
|\tau|>\mu-s_\xi+k_\xi+2.
\tag{PF43}
\]
This isolates a more specific residual singularity than merely “non-LCI”: after the embedding-dimension-eight alternative is excluded, it requires a reduced fixed local algebra and the disappearance of all quadratic and cubic minimal-local initial relations. In the saturated moment-rank branch \(k_\xi+s_\xi=\mu\), the previous note gives \(\ell_\xi=k_\xi+1\), so the threshold becomes \(|\tau|>2(k_\xi+1)\).

For a specified candidate, a finite necessary test can now proceed as follows.

1. Compute its center algebra and the exact Jacobian blocks of (NB44)–(NB47). A point with embedding dimension seven and \(\lambda_{a,0}+\lambda_{a,2}>5\) already contradicts the necessary Gorenstein structure.
2. Separate reduced and nonreduced fixed local algebras. When all tangent dimensions are at most seven, nonreduced centers now satisfy the length budget automatically under the integration hypothesis.
3. At the remaining reduced centers, compute the low quadratic restrictions. They give (PF32), or compute the minimal local relation representation through (PF34)–(PF36) and apply the exact signed test (PF38). Nonintegral output from (PF7), including failure of the divisibility in (PF23), also excludes integration.
4. If only the order-at-most-three certificate is used, apply (PF40) with the actually unclassified center count; its contradiction excludes the candidate. If stronger numerical excess holds, (PF42) identifies the local behavior still required of any integrated class.

A candidate point, a permissible character table, and satisfaction of these necessary inequalities do not establish integration. The actual third obstruction and all genuine source hypotheses remain in force.

## Scope and remaining boundary

The new result controls every nonreduced codimension-three Gorenstein fixed center and gives an exact equation-character formula for the reduced centers. The Pfaffian theorem forces every reduced center with \(|c_a|\ge3\) to lose its quadratic and cubic initial equations. The unchanged source equations produce direct tests for this loss on the actual tangent space, while (PF38) retains their signs in the global trace budget.

The source Hilbert vector and the weighted equation cutoff do not guarantee that the restricted mixed cubics in (PF30) are nonzero at every center. Nor do they bound the minimal local relation count in the remaining reduced case, or bound indices at embedding dimension at least eight. These are the precisely identified remaining requirements. No unnecessary examples are used, no unintegrated two-jet is specialized as an actual family, and no nonzero integrated direction, uniform selector-volume bound, or general Calabi–Yau Hodge bound is claimed.

