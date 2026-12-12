# A mixed Hodge estimate for corrections to a diagonal blowup

**Status.** Proposed proof. See the [review record](review.md) for the scope of the checks. Lemma 1 controls a mixed pairing as the polarizing class approaches the nef boundary. Lemma 2 is the preliminary differentiation step on the original diagonal. Proposition 3 applies Lemma 1 on the final modification of the product. Its constants are independent of the number of exceptional divisors and the incidence multiplicities. The geometric hypotheses of Proposition 3 are supplied separately by [the adjoint construction](adjoint.md).

## Mixed pairing

We work with real classes of pure Hodge type on connected compact Kähler manifolds. Norms of cohomology classes are the $L^2$ norms of their harmonic representatives for the specified metric. We use [Dinh–Nguyên, Theorems A–C](https://arxiv.org/pdf/math/0501449v2#page=3) for mixed hard Lefschetz and the mixed Lefschetz decomposition. Here are the signs in our convention. For a product $T$ of $n-2p$ Kähler classes on an $n$-fold and another Kähler class $J$, the real pairing $\int uv T$ on $H^{p,p}$ is nondegenerate. The decomposition as $\ker(TJ)\oplus JH^{p-1,p-1}$ is orthogonal and both restrictions are nondegenerate. Deform the Kähler classes continuously to equal classes. The primitive spaces have constant dimension and the restricted forms cannot change signature. Ordinary Hodge–Riemann at the endpoint therefore gives negative definiteness on the primitive part for $p=1$ and positive definiteness for $p=2$. In degree $(1,1)$ this gives signature $(1,m)$, since $H^{0,0}$ is one-dimensional. A limit for nef classes with a positive vector has this signature after quotient by the radical, with $m$ possibly smaller.

Let $Y$ be a smooth connected projective sixfold with Kähler form $\omega$. Suppose $H$ is a smooth closed semipositive $(1,1)$-form with $0\le H\le C\omega$, and assume
$$
 \int\omega^6\le C,\qquad \int\omega^4 H^2\ge c,\qquad
 \int\omega^3 H^3\ge c
 \quad(c>0).
 \tag{1}
$$
Write
$$
 L(u,v)=\int uv\,\omega^2 H^2,\qquad
 |u|_L^2=2\frac{L(u,\omega)^2}{L(\omega,\omega)}-L(u,u)
 \quad (u,v\in H^{1,1}(Y)).
 \tag{2}
$$
This is a seminorm. If $B\in H^{2,2}(Y)$, put
$$
 \ell_B(u)=\int B u\,\omega H^2.
 \tag{3}
$$

**Lemma 1.** If $|\int B^2H^2|\le K^2$ and $|\ell_B(u)|\le K|u|_L$ for all $u$, then
$$
 \|BH^2\|_\omega\le C' K .
 \tag{4}
$$
Only $C,c$ enter $C'$. There is no dependence on Betti numbers or on the minimum positive eigenvalue of $L$ in any fixed basis.

### Comparison of Lorentzian forms

For a fixed product $P$ of three nef $(1,1)$ classes on a sixfold put $L_0(u,v)=\int P\omega u v$. Assume $L_0(\omega,\omega)>0$ and define $|\cdot|_{L_0}$ by the same formula as above. If $0\le J\le C\omega$ in the nef order, then
$$
 \left|\int P J u v\right|\le C_1 |u|_{L_0}|v|_{L_0}.
 \tag{5}
$$
Indeed, for $L_J(u,v)=\int P J u v$ the index inequality gives
$$
 L_J(u,u)\le \frac{L_0(J,u)^2}{L_0(J,\omega)}
 \le 2\frac{L_0(J,\omega)}{L_0(\omega,\omega)}|u|_{L_0}^2\le 2C |u|_{L_0}^2.
 \tag{6}
$$
The middle step uses $L_0(J,J)\ge0$ and the Cauchy inequality for the sign-corrected Lorentz form. Zero denominators are handled by adding a small multiple of $\omega$ to $J$. Applying the same upper estimate to $C\omega-J$ gives the lower estimate. Polarization and rescaling prove (5).

If $\omega\le J\le C\omega$ and $P$ is a product of Kähler classes, the two sign-corrected norms for $L_0$ and $L_J$, both using $\omega$ as reference vector, are uniformly equivalent. The bound in one direction follows from (5) and the lower bound on $L_J(\omega,\omega)$. For the reverse use (5) with $J$ as reference Kähler class, exchanging $J$ and $\omega$. Changing the positive reference vector from $\omega$ to $J$ costs only a constant for each pairing, since $L_*(\omega,J)/\sqrt{L_*(\omega,\omega)L_*(J,J)}$ is bounded by the nef comparisons. The same argument with a limit applies when the indicated products are nef and the reference vector has positive square. In particular, a bounded number of replacements of factors by uniformly comparable Kähler classes preserves the equivalence. For a one-sided bound on replacing two copies of $\omega$ by $0\le A\le C\omega$, apply (5) first with one copy replaced by $\omega+A$, then to the other, and expand. This gives
$$
 \left|\int A^2 H^2 u v\right|
 +\left|\int A\omega H^2u v\right|\le C_2|u|_L|v|_L .
 \tag{7}
$$

### A monotone primitive pairing

Put $H_t=H+t\omega$ and $L_t(u,v)=\int uv\,\omega^2H_t^2$ for $0<t\le1$. For a test class $G\in H^{2,2}(Y)$ let $G_t=G+\omega u_t$ be the unique solution of $G_t\omega H_t^2=0$. Existence and uniqueness follow from mixed hard Lefschetz for $L_t$. Set
$$
 Q_t(G)=\int G_t^2H_t^2.
 \tag{8}
$$
By mixed Hodge–Riemann this is nonnegative. Differentiating gives
$$
 Q'_t(G)=2\int G_t^2\omega H_t\ge0.
 \tag{9}
$$
The derivative of $u_t$ drops out by primitivity. The second primitive relation uses $\omega H_t$ for the pairing and $H_t$ as the last factor, giving the same primitive condition.

We claim that $Q_1(G)\le C_3\|G\|_\omega^2$. Indeed $L_1$ has sign-corrected norm uniformly equivalent to the ordinary Hodge norm on $H^{1,1}$ by (5) and comparison with $\omega^4$. In this sign-corrected norm $L_1$ identifies the space isometrically with its normed dual. For $\|G\|_\omega=1$ the right side of the defining linear equations $L_1(u_1,v)=-\int G v\omega H_1^2$ has bounded dual norm by pointwise comparison and Cauchy–Schwarz on harmonic representatives. Thus $u_1$ has bounded Hodge norm and the claim follows. We obtain $0\le Q_t(G)\le C_3$ for every such $G$. Also
$$
 L_t(u_t,u_t)=\int G^2 H_t^2-Q_t(G),\qquad
 L_t(u_t,\omega)=-\int G\omega^2H_t^2.
 \tag{10}
$$
Consequently $|u_t|_{L_t}$ is uniformly bounded.

### The limit at a nef class

For fixed $Y,H,\omega,B$, the dual norm of $\ell_{B,t}(u)=\int Bu\,\omega H_t^2$ for $|\cdot|_{L_t}$ converges to the dual norm of $\ell_B$ on the quotient by the radical of $L$. We detail this to avoid assuming uniform invertibility at $t=0$.

Let $R=\ker L$, $L' = 2\int(-)(-)\omega^3H$. On $R$ one has $L'(u,H)=0$ and $L'(H,H)>0$. Thus $L'|_R\le0$, and its null space $R_2$ lies in the full radical of $L'$. If $u\in R_2$ then $\omega^3 Hu=0$ by duality and $\int\omega^2(Hu)^2=0$ by $u\in R$. Ordinary Hodge–Riemann for the primitive $(2,2)$ class $Hu$ gives $Hu=0$. Hence $R_2$ is orthogonal to $H$ for the pairing $\int\omega^4(-)(-)$, whose restriction to $R_2$ is negative definite.

Choose a fixed complement of $R$ containing $\omega$, then a complement of $R_2$ within $R$. In a basis of these three summands, scale the second block by $t^{-1/2}$ and the third by $t^{-1}$. The matrices of $L_t$ converge to a block diagonal matrix with nondegenerate blocks given by $L$ on the first summand, $L'$ on the second and $\int\omega^4(-)(-)$ on the third. This follows by expanding in $t$, using $Hu=0$ on the last block. Since $\ell_B$ vanishes on $R$, the scaled covectors converge to $(\ell_B,0,0)$, using $\ell_{B,t}(R_2)=O(t^2)$. This proves the convergence claim. No uniform rate in $Y$ is needed.

Now $Q_t(B)=\int B^2H_t^2-L_t(v_t,v_t)$ for the primitive adjustment $B+\omega v_t$. The norm of $v_t$ for $L_t$ is precisely the dual norm just considered. Thus $\limsup_{t\downarrow0} Q_t(B)\le 2K^2$. Mixed Cauchy–Schwarz on the primitive subspace yields
$$
 \left|\int B G H_t^2\right|
 \le \sqrt{Q_t(B) Q_t(G)}+|\ell_{B,t}(u_t)|.
 \tag{11}
$$
Taking the limit bounds this by $C_4K$ for every unit $G$. Hodge-star duality proves Lemma 1.

## Removing a codimension-two centre in the first blowup

**Lemma 2.** This supplies the initial-symbol condition for [independent differentiation](product.md) before the two factors are modified. It also explains how to avoid one type of centre in Proposition 3.

Let $X$ be a smooth connected projective threefold. Suppose $K_X\simeq\mathcal O_X$ and let $L_*$ be an integral big nef divisor with $q=(L_*^3)^{1/3}$. Assume

* $\ell L_*$ is generated and its morphism is immersive at the generic point of every prime divisor, with $\ell$ a fixed positive integer.
* $h$ is a rational ample polarization for which $h^2 S\ge c_* q$ for every prime surface $S$, and $C_* q h-L_*$ is nef. In this paragraph $h^3$ may range in $[1,2]$.
* On $P=\operatorname{Bl}_\Delta(X^2)$, with exceptional divisor $E$ and pullbacks $h_1,H$ of $h$, there is a section of a divisible multiple $m$ of $a h_1+bH-\tau E$ nonzero at the generic point of $E$. All three coefficients are positive rational numbers.

Then, after adding a bounded rational multiple of $h_1+H$ to this divisor, no whole $E|_S$ lies in its stable base locus for any prime $S$. The bound depends only on $a+b,\ell,c_*,C_*$. For a principalization supported over that stable base locus this excludes the specified centres. If the starting class already has other proper-image base restrictions, the added ample classes preserve them. The same argument allows a starting divisor with a small ample perturbation, provided the stated section is available for its actual coefficients.

**Proof.** The section on $X^2$ has exact diagonal order $j=m\tau$. Its initial homogeneous coefficient is a nonzero section
$$
 s\in H^0(X,\operatorname{Sym}^j\Omega_X^1\otimes\mathcal O_X(m(a+b)h)).
 \tag{12}
$$
Let $k$ be its order at the generic point of $S$. Semistability of the cotangent bundle of a smooth projective variety with trivial canonical bundle, and of its symmetric powers in characteristic zero, gives
$$
 k\,h^2 S\le m(a+b)h^3,\qquad k\le 2m(a+b)/(c_*q).
 \tag{13}
$$
For example, semistability here follows from a Ricci-flat metric in the polarization class and the Hermitian–Einstein criterion. Apply it to the line subsheaf defined by the divided section.

Choose sections $s_0,s_1,s_2,s_3$ of $\ell L_*$ so that $s_0$ does not vanish generically on $S$ and $f_i=s_i/s_0$ give independent differentials there. Write $P_0=\operatorname{div}(s_0)$. Contracting a trivializing volume form with a vector field identifies it with a two-form. Some $df_i\wedge df_j$ gives in this way a rational vector field $V$ transverse to $S$ at its generic point, with poles bounded by $4P_0$.

For any line bundle $M$ on $X$ use the symbol sequence for scalar first-order differential operators,
$$
 0\longrightarrow\mathcal O_X(4P_0)
 \longrightarrow\mathcal D^1(M,M)\otimes\mathcal O_X(4P_0)
 \longrightarrow T_X(4P_0)\longrightarrow0 .
 \tag{14}
$$
Kawamata–Viehweg vanishing gives $H^1(X,\mathcal O_X(4P_0))=0$. Lift the symbol $s_0^4 V$ separately for the current twist on each factor. Take the sum of the operator on the first factor times multiplication by $s_0^4$ on the second, and multiplication on the first times the operator on the second. This raises each twist by $4P_0$ and, off the poles in the natural local trivialization, has vector field $(V,V)$ up to a unit. Repeat $k$ times with the new line bundles at every step.

Each differentiation preserves the diagonal ideal and its powers. On the associated graded piece it acts on the initial coefficient by differentiating the scalar coefficient and by an endomorphism of the local frame. At the generic point of $S$, the latter term preserves vanishing order along $S$, whereas the transverse scalar derivative decreases positive order by one. In characteristic zero the $k$-th derivative therefore has initial coefficient nonzero generically on $S$.

The additional twist on each factor is $4k\ell L_*$. By (13) any rational $D>8\ell C_*(a+b)/c_*$ makes $mD h-4k\ell L_*$ ample. After raising the resulting section to a suitable power, multiply by general sections of the corresponding free multiple on each factor that do not vanish at the generic point of $S$. This proves the assertion for $D(h_1+H)$. Although the choice of operators may depend on $S$, the enlargement is uniform. A single divisible multiple realizes the stable base locus by Noetherianity.

## A version on modified factors

Let $X$ satisfy [the question](../../problem.md). In particular it is smooth and connected, $H^1(X,\mathbf R)=0$, and $H^{1,1}(X,\mathbf R)=N^1(X)_{\mathbf R}$. Let $h$ be an ample real class of cube one, with a fixed Kähler representative. When starting with $1\le h^3\le2$ in the construction by sections, normalize the class for the present estimate by dividing it by $(h^3)^{1/3}$. This changes the comparison constants by bounded factors.

Let $f_i:X_i\to X$ be projective birational morphisms from smooth connected projective threefolds, with ample classes $D_i$ on $X_i$. Write $h_i=f_i^*h$. Assume
$$
 \delta h_i\le D_i\quad\text{in the nef order},\qquad
 f_{i*}D_i=d_i h,\qquad c\le d_i\le C
 \tag{15}
$$
for fixed positive constants $\delta,c,C$. Put $U=\{u\in H^{1,1}(X,\mathbf R):h^2u=0\}$, with norm $\|u\|^2=-hu^2$. The required estimate for every prime surface $S$ on the **original** $X$ is
$$
 |S h u|\le C h^2S\,\|u\|\qquad(u\in U).
 \tag{16}
$$
See [the polarization choice](selector.md) for this estimate.

### Primitive lift

Use a subspace $U_0\subset U$ on which $D_i^2 f_i^*u=0$ for both $i$. The common kernel has codimension at most two in $U$. For $u\in U_0$ define $\alpha_i(u)$ by ordinary hard Lefschetz on $X_i$,
$$
 D_i\alpha_i(u)=f_i^*(h u).
$$
These classes are $D_i$-primitive since $D_i^2\alpha_i(u)=d_i h^2u=0$. We need the uniform comparison
$$
 c'\|u\|^2\le b_i(u,u)\le C'\|u\|^2,\qquad
 b_i(u,v)=-\int_{X_i}D_i\alpha_i(u)\alpha_i(v).
 \tag{17}
$$

Use the dimension-three version of (5) with no extra factors, comparing $Q(v,w)=\int D_i v w$ and $Q_0(v,w)=\int h_i v w$. With $D_i$ as reference vector, $|Q_0(v,w)|\le C'|v|_Q |w|_Q$. For $v=f_i^*u$ we have $|v|_Q^2=d_i\|u\|^2$ by the common kernel choice and the projection formula. Since $Q(\alpha_i(u),w)=Q_0(v,w)$, duality for the sign-corrected form gives the upper bound in (17). Testing on $w=v$ gives the lower bound, since $Q_0(v,v)=-\|u\|^2$.

### Product model

Suppose $Y$ is a smooth connected projective sixfold with projective birational morphisms
$$
 g:Y\longrightarrow X_1\times X_2,\qquad p:Y\longrightarrow P=\operatorname{Bl}_{\Delta}(X^2)
 \tag{18}
$$
compatible over $X^2$. Write $E$ for the exceptional divisor of $P$, $F$ for its strict transform on $Y$, and $F_0=p^*E$. Use $E_j$ for all remaining $g$-exceptional primes. Assume the following centre conditions.

* Each $E_j$ has proper image in **both** original copies of $X$.
* Every codimension-two $g$-centre is a product of two surfaces exceptional for the respective maps $f_i$.
* No $p$-exceptional prime has centre the whole bundle $E|_S$ over a prime surface $S$ in the diagonal.

Over a general second coordinate the fibre of $Y$ is the ordinary blowup of $X_1$ at the diagonal point. Indeed, near that point the two modifications $f_i$ are isomorphisms, and the morphism to $P$ gives the factorization through the blowup. The induced projective birational morphism to that smooth point blowup has no exceptional divisor, as all $E_j$ have proper second image and $F$ maps birationally to $E$. It is an isomorphism, since a nontrivial birational morphism to a smooth variety has divisorial exceptional locus. This also works with the factors interchanged.

Suppress pullbacks and put
$$
 H=h_2,\qquad A=D_1+D_2,\qquad
 \omega=A-\tau F-Z,\qquad Z=\sum_j z_j E_j,\quad z_j\ge0 .
 \tag{19}
$$
Assume $\omega$ is Kähler and $\omega\ge\delta A$ for smooth representatives, using Kähler representatives on the factors. The number $\tau$ lies in a fixed compact subinterval of $(0,\infty)$. In Lemma 1 we may take a semipositive representative of $H$ dominated by a fixed multiple of $\omega$ if the representatives in (15) also satisfy the form comparison, as they do for [the constructed model](adjoint.md). Alternatively the proof below needs only the nef comparison, as explained in the next paragraph.

To see the latter point, the metric bound $H\le C\omega$ was used in Lemma 1 to control the norm of cup product by $H$ on classes of bounded Hodge norm. One may choose the representatives of $D_i$ in (19) with $D_i\ge(\delta/2)h_i$ because $D_i-(\delta/2)h_i$ is ample. The class $\omega-(\delta/2)A$ is Kähler, so the form on $Y$ can also be chosen with the corresponding lower bound. Hodge norms on cohomology for compact Kähler manifolds depend only on the Kähler class by the Lefschetz decomposition and the formula for the Hodge star on primitive harmonic forms. Thus these choices do not change the norms to be estimated.

**Proposition 3.** Write $r=\dim U_0$. For an orthonormal basis $e_1,\ldots,e_r$ of $U_0$,
$$
 \left\|Z\sum_{k=1}^r\alpha_1(e_k) f_2^*(h e_k)\right\|_\omega
 \le C_{16}\sqrt r .
 \tag{20}
$$
The same bound holds with the factors interchanged. It is uniform in the number of blowups, the combinatorics of the exceptional locus and $r$. It uses only the constants in (15), (16), (19) and the bounds on $\tau$.

### Grouping by the second image

The upper volume bound of Lemma 1 follows by monotonicity from $\omega\le A$ in the pseudoeffective order and $D_i^3\le d_i^3$ by the mixed intersection inequality. The lower bounds follow from (15) and the lower bound for $\omega$.

Group exceptional primes with second image a surface by that surface $S$ in $X$. Set
$$
 \beta_S=\sum_k\frac{S h e_k}{S h^2}e_k\in U_0,\qquad
 \widehat\beta_S=\alpha_1(\beta_S).
$$
We have $\|\beta_S\|\le C$ by (16) and duality on $U_0$. For the prime $E_j$ denote the associated class by $\widehat\beta_j$, using zero for a second image of dimension at most one. Put
$$
 B=\sum_j z_j E_j \widehat\beta_j .
$$
The class on the left of (20) equals $BH^2$. In fact on a resolution of a surface $S$ the top-degree class $he_k$ restricts to $(S h e_k/S h^2)$ times the restriction of $h^2$. Pull this equality to a smooth resolution of the map from $E_j$ to the surface resolution and push to $Y$. This projection formula argument works for singular images and singular exceptional primes.

Every product of two $g$-exceptional divisors pushes forward under $g$ to a combination of codimension-two centres. All these centres are killed by $H^2$ since their second images in $X$ have dimension at most one. It follows that
$$
 \int B^2 H^2=0,\qquad
 \ell_B(g^*v)=0\quad(v\in H^{1,1}(X_1\times X_2)).
 \tag{21}
$$
For the second equality expand $\omega$ in $\ell_B$ and use also that a single exceptional divisor pushes to zero.

For different surface groups $H^2 E_i E_j=0$, since the second image of the intersection has dimension at most one. The same holds if either second image has dimension at most one, including the self-intersection if $i=j$. We also have $H^2 E_j F_0\widehat\beta_j=0$. Indeed, over the original diagonal and a surface $S$ the generic point lies in the isomorphism locus of each $f_i$. On any irreducible subvariety mapping into the diagonal with second image $S$, the first coordinate on $X_1$ has image the strict transform of $S$. The product of the two powers of $H$ with the extra divisor $\widehat\beta_j$ thus factors through this surface and vanishes. This applies to the components of the intersection with $F_0$ or, if $E_j$ is contained in $F_0$, to $E_j$ itself. The same argument applies with $F$ in place of $F_0$. We conclude
$$
 \ell_B(F_0)=0,\qquad B E_j H^2=E_j\widehat\beta_j H^2(A-\omega).
 \tag{22}
$$
This identity includes exceptional divisors with $z_j=0$.

### A bounded class for the first exceptional divisor

Every component of the total pullback $F_0$ is $g$-exceptional. Indeed $(f_1\times f_2)^{-1}(\Delta)$ has dimension at most four. Over the common isomorphism open it has dimension three, over a generic point of any curve each factor fibre has dimension at most one, and over finitely many points the two fibres can each have dimension two. Hence
$$
 F_0=F+\sum_j m_j E_j
$$
with nonnegative multiplicities, where each prime with $m_j>0$ lies over the diagonal.

Write $A^\flat=d_1h_1+d_2h_2$ for the class on $P$ coming from $X^2$, and put $A_0=A^\flat-\tau E$. This is the pushforward $p_*\omega$. In fact no divisor apart from $F$ maps onto $E$, and the two factor classes push to the stated multiples of $h$ in their respective coordinates, with no coefficient along $E$ since both factors are unchanged over the generic diagonal point. The class $A_0$ is pseudoeffective and so is its pullback. Thus
$$
 0\le L(F_0,\omega)\le L(A^\flat,\omega)/\tau\le C_{17}
$$
by (15), (19), volume comparison and $\delta h_i\le D_i$. To bound the square, write $\omega=p^*A_0-N_0$ with $N_0$ exceptional for $p$. Then
$$
 L(F_0,F_0)=\int_P E^2 H^2 A_0^2+\int_P E^2 H^2\,p_*(N_0^2).
 \tag{23}
$$
The first integral is bounded. On pushing down to $X^2$, $E^2$ gives zero, $E^3$ gives the diagonal, and $E^4$ gives a first Chern term which vanishes since $c_1(T_X)=0$. For the second integral, $p_*(N_0^2)$ is a combination of codimension-two centres. Indeed the intersection product, including any self-intersection, is supported on the exceptional locus before pushforward, and only four-dimensional images contribute.

Each such centre $T$ in $P$ pairs to zero with $E^2 H^2$. Indeed no $T$ is contained in $E$. A four-dimensional subvariety there with proper image on the diagonal would be exactly the excluded $E|_S$. A $p$-exceptional prime dominating the diagonal would be $g$-exceptional, since $(f_1\times f_2)^{-1}(\Delta)$ has dimension at most four. It would therefore have to be $F$ by the proper-image conditions, whereas $F$ maps onto $E$. A prime which is $p$-exceptional and not $g$-exceptional must come from a divisor on the product that is exceptional over $X^2$. Its four-dimensional image on $X^2$ can only be $C\times X$ or $X\times C$ for a curve $C$. Their strict transforms pair to zero with $E^2H^2$, since the intersection with $E$ has second image in $C$. A $g$-exceptional prime cannot give a four-dimensional image off the diagonal in $X^2$. Indeed a four-dimensional $g$-centre is the product of two exceptional surfaces by assumption, hence maps to dimension at most two in $X^2$. The second integral in (23) is therefore zero. This proves
$$
 |F_0|_L\le C_{18}.
 \tag{24}
$$

### Separating the pullback and exceptional terms

Use the pairings $M(u,v)=\int uv\,\omega A H^2$, $N(u,v)=\int uv\,A^2 H^2$. They are bounded for $|\cdot|_L$ by (7). On any two classes pulled back from $X_1\times X_2$, the three pairings $L,M,N$ coincide by the same pushforward as in (21). For every such pullback $v$ and every $g$-exceptional prime $G$,
$$
 M(v,G)=N(v,G)=0.
 \tag{25}
$$
Indeed $g_*(G\omega)$ is a combination of codimension-two centres killed by $H^2$. The same support argument gives $N(G,G')=0$ for all exceptional primes, including repeated ones.

Let $W$ be the span of the $E_j$. Write any real $(1,1)$ class on $Y$ as
$$
 u=u_1+u_2+dF+w,\qquad u_i\in H^{1,1}(X_i,\mathbf R),\quad w\in W .
$$
The cohomology in this degree is algebraic by the vanishing of $H^2(\mathcal O)$ and birational invariance, using Künneth and $H^1(\mathcal O_X)=0$ for the product. The expression follows by pushing a divisor down to the smooth product and subtracting the pullback. The general second fibre gives
$$
 M(H,u)=D_1^2 u_1,\qquad L(H,u)=D_1^2 u_1+\tau^2 d .
 \tag{26}
$$
Indeed $H^3$ here represents a fibre over a general point, $\omega$ restricts to $D_1-\tau F_x$, and $F_x^3=1$ with all mixed top products of $F_x$ and positive-degree pullbacks zero. Since $|H|_L$ is bounded, (26) implies $|d|+|D_1^2u_1|\le C_{19}|u|_L$.

Set $s=D_1^2u_1/D_1^3$, $v_1=u_1-sD_1$. Since $D_1^3\ge\delta^3$ and $|D_1|_L$ is bounded, $|u-sD_1|_L\le C_{20}|u|_L$. For $N$ the second coordinate is isotropic and orthogonal to $v_1$ by bidegree and $D_1^2v_1=0$. Using (25),
$$
 -N(v_1,v_1)=-2(D_2 h_2^2)(D_1 v_1^2)
 =-N(u-sD_1,u-sD_1)\le C_{21}|u|_L^2.
$$
As $L$ agrees with $N$ on pullbacks and $L(A,v_1)=N(A,v_1)=0$, the same negative square controls $|v_1|_L^2$ up to a constant. Indeed $L(A,A)=N(A,A)\ge c'>0$ and $L(A,\omega)$ is bounded, so the two positive reference vectors $A$ and $\omega$ have bounded normalized Lorentz pairing. In particular $|u_1|_L\le C_{22}|u|_L$.

Subtract $u_1+dF_0$ from $u$ at cost at most $C_{23}|u|_L$ in seminorm by (24) and zero under $\ell_B$ by (21)–(22). The residual class is $u_2+w_0$ with $w_0\in W$. Since $H^2u_2$ comes from top degree on the second factor and every $E_j$ has proper second image, $u_2$ is isotropic for $L$ and orthogonal to $W$. Therefore
$$
 \ell_B(u)=\ell_B(w_0),\qquad
 -L(w_0,w_0)=-L(u_2+w_0,u_2+w_0)\le C_{24}|u|_L^2.
 \tag{27}
$$

### Summation over the surface images

The form $J=-L$ is positive semidefinite on $W+\alpha_1(U_0)$. In fact $H$ is isotropic for $L$, has positive pairing with $\omega$, and is orthogonal to this subspace by (26) and the proper second images. Work in the inner product quotient by the radical of this restriction of $J$.

Write $w_0=\sum_S w_S+w_{<2}$ grouping the terms by second image in $X$. The primes mapping to sets of dimension at most one pair to zero for $L$ and are killed by $\ell_B$. For the others let $W_S$ be the image in the quotient of the span of the primes over $S$. They are pairwise orthogonal because $H^2$ kills intersections over distinct surfaces. Let $P_S$ denote the orthogonal projection onto $W_S$. From (22) and (25),
$$
 \ell_B(w_0)=\sum_S J(\widehat\beta_S,w_S).
$$
For $v\in U_0$ we have
$$
 J(\alpha_1(v),\alpha_1(v))
 =-N(\alpha_1(v),\alpha_1(v))=2d_2 b_1(v,v)
 \le C_{25}\|v\|^2 .
$$
Consequently
$$
 \sum_S \|P_S\widehat\beta_S\|_J^2
 \le C^2\sum_{S,k}\|P_S\alpha_1(e_k)\|_J^2
 \le C_{26}r.
$$
The first step is the Cauchy inequality on the coefficients of $\beta_S$ using (16), and the second is Bessel's inequality for the orthogonal spaces $W_S$. Now (27) and Cauchy–Schwarz give $|\ell_B(u)|\le C_{27}\sqrt r |u|_L$. In view of (21), Lemma 1 proves (20). All steps can be repeated after interchanging the two factors. This completes the proof of Proposition 3.
