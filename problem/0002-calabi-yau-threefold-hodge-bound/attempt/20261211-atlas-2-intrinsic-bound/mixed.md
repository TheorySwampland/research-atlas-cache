# A mixed Hodge estimate for corrections to a diagonal blowup

**Status.** Proposed proof, pending independent review. The application assumes that every additional exceptional divisor has proper image in each factor. The quantitative issue is uniformity as the number of divisors and their incidence multiplicities vary. The proof uses a degenerate mixed pairing to separate the divisors by their images on one factor. In particular it needs no lower bound on degrees of isolated curves. The production of a model with the stated properties is a separate geometric question.

## Mixed pairing

All cohomology classes below are real and of pure Hodge type. Norms without a subscript are Hodge norms for a specified Kähler metric $\omega$. We use the [mixed hard Lefschetz theorem and Hodge–Riemann relations of Dinh and Nguyên](https://arxiv.org/abs/math/0501449) for products of Kähler classes. Limits of Lorentzian pairings with a fixed positive vector are negative semidefinite on its orthogonal complement. Equivalently, after factoring out the radical they have signature $(1,m)$.

Let $Y$ be a smooth projective sixfold. Suppose $H$ is a smooth closed semipositive $(1,1)$-form with $0\le H\le C\omega$, and assume
$$
 \int\omega^6\le C,\qquad \int\omega^4 H^2\ge c,\qquad
 \int\omega^3 H^3\ge c
 \quad(c>0).
$$
Write
$$
 L(u,v)=\int uv\,\omega^2 H^2,\qquad
 |u|_L^2=2\frac{L(u,\omega)^2}{L(\omega,\omega)}-L(u,u)
 \quad (u,v\in H^{1,1}(Y)).
$$
This is a seminorm. If $B\in H^{2,2}(Y)$, put
$$
 \ell_B(u)=\int B u\,\omega H^2.
$$

**Lemma 1.** If $|\int B^2H^2|\le K^2$ and $|\ell_B(u)|\le K|u|_L$ for all $u$, then
$$
 \|BH^2\|_\omega\le C' K .
$$
Only $C,c$ enter $C'$. There is no dependence on Betti numbers or on the minimum positive eigenvalue of $L$ in any fixed basis.

### Comparison of Lorentzian forms

For a fixed product $P$ of three nef $(1,1)$ classes on a sixfold put $L_0(u,v)=\int P\omega u v$. Assume $L_0(\omega,\omega)>0$ and define $|\cdot|_{L_0}$ by the same formula as above. If $0\le J\le C\omega$ in the nef order, then
$$
 \left|\int P J u v\right|\le C_1 |u|_{L_0}|v|_{L_0}.
 \tag{1}
$$
Indeed, for $L_J(u,v)=\int P J u v$ the index inequality gives
$$
 L_J(u,u)\le \frac{L_0(J,u)^2}{L_0(J,\omega)}
 \le 2\frac{L_0(J,\omega)}{L_0(\omega,\omega)}|u|_{L_0}^2\le 2C |u|_{L_0}^2.
$$
The middle step uses $L_0(J,J)\ge0$ and the Cauchy inequality for the sign-corrected Lorentz form. Zero denominators are handled by adding a small multiple of $\omega$ to $J$. Applying the same upper estimate to $C\omega-J$ gives the lower estimate. Polarization and rescaling prove (1).

If $\omega\le J\le C\omega$ and $P$ is a product of Kähler classes, the two sign-corrected norms for $L_0$ and $L_J$, both using $\omega$ as reference vector, are uniformly equivalent. The bound in one direction follows from (1) and the lower bound on $L_J(\omega,\omega)$. For the reverse use (1) with $J$ as reference Kähler class, exchanging $J$ and $\omega$. Changing the positive reference vector from $\omega$ to $J$ costs only a constant for each pairing, since $L_*(\omega,J)/\sqrt{L_*(\omega,\omega)L_*(J,J)}$ is bounded by the nef comparisons. The same argument with a limit applies when the indicated products are nef and the reference vector has positive square. In particular, a bounded number of replacements of factors by uniformly comparable Kähler classes preserves the equivalence. For a one-sided bound on replacing two copies of $\omega$ by $0\le A\le C\omega$, apply (1) first with one copy replaced by $\omega+A$, then to the other, and expand. This gives
$$
 \left|\int A^2 H^2 u v\right|
 +\left|\int A\omega H^2u v\right|\le C_2|u|_L|v|_L .
 \tag{2}
$$

### A monotone primitive pairing

Put $H_t=H+t\omega$ and $L_t(u,v)=\int uv\,\omega^2H_t^2$ for $0<t\le1$. For a test class $G\in H^{2,2}(Y)$ let $G_t=G+\omega u_t$ be the unique solution of $G_t\omega H_t^2=0$. Existence and uniqueness follow from mixed hard Lefschetz for $L_t$. Set
$$
 Q_t(G)=\int G_t^2H_t^2.
$$
By mixed Hodge–Riemann this is nonnegative. Differentiating gives
$$
 Q'_t(G)=2\int G_t^2\omega H_t\ge0.
$$
The derivative of $u_t$ drops out by primitivity. The second primitive relation uses $\omega H_t$ for the pairing and $H_t$ as the last factor, giving the same primitive condition.

We claim that $Q_1(G)\le C_3\|G\|_\omega^2$. Indeed $L_1$ has sign-corrected norm uniformly equivalent to the ordinary Hodge norm on $H^{1,1}$ by (1) and comparison with $\omega^4$. In this sign-corrected norm $L_1$ identifies the space isometrically with its normed dual. For $\|G\|_\omega=1$ the right side of the defining linear equations $L_1(u_1,v)=-\int G v\omega H_1^2$ has bounded dual norm by pointwise comparison and Cauchy–Schwarz on harmonic representatives. Thus $u_1$ has bounded Hodge norm and the claim follows. We obtain $0\le Q_t(G)\le C_3$ for every such $G$. Also
$$
 L_t(u_t,u_t)=\int G^2 H_t^2-Q_t(G),\qquad
 L_t(u_t,\omega)=-\int G\omega^2H_t^2.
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
$$
Taking the limit bounds this by $C_4K$ for every unit $G$. Hodge-star duality proves Lemma 1.

## Geometric input for the diagonal

Let $X$ be a smooth connected projective threefold with $H^1(X,\mathbf R)=0$ and $H^{1,1}(X,\mathbf R)=N^1(X)_{\mathbf R}$. Fix a Kähler class $h$ of volume $h^3=1$. Write $U=\{u:h^2u=0\}$ with inner product $-h u v$ and use $\|\cdot\|$ on $N^1(X)_{\mathbf R}=\mathbf Rh\oplus U$ with $h$ a unit vector orthogonal to $U$. We require the following uniform estimate for prime surfaces $S$:
$$
 |Suv|\le C\, (h^2 S)\|u\|\|v\| \qquad(u,v\in N^1(X)_{\mathbf R}).
 \tag{3}
$$
Only surfaces occurring as images of correction divisors are needed. A sufficient stronger condition is a uniform bound for the spectral norm of the intersection tensor on $U$, together with $\|S\|\le C h^2S$. The latter follows, for instance, if the entire effective cone is in the closed positive component for $h(-)(-)$, by decomposing $S$ along $h$.

Let $Y$ be obtained by blowing up the diagonal of $X\times X$ and then performing a sequence of blowups in smooth centres of codimension at least two. Denote the composite projections by $p_1,p_2$, write $h_1=p_1^*h$ and $H=p_2^*h$, and let $F$ be the strict transform of the first exceptional divisor. Assume every other exceptional prime has proper image under **both** projections. Put
$$
 A=a h_1+bH,\qquad
 \omega=A-\tau F-\sum_i Z_i,\qquad Z_i=z_i E_i,\quad z_i\ge0.
 \tag{4}
$$
Here the $E_i$ are all the other exceptional primes. Assume $a,b,\tau>0$ are fixed, $\omega$ is Kähler and $\omega\ge\delta(h_1+H)$ in smooth representatives for fixed $\delta>0$. Constants may depend on $a,b,\tau,\delta$ and (3). For a fixed $R$, replacing $\omega$ by $\omega+Rh_1$ only changes the parameter $a$.

We also assume $\int_X c_1(X)h^2=0$ and that the image of every additional exceptional prime in the first blowup $P$ is distinct from the full $\mathbf P^2$-bundle over any prime surface in the diagonal. This last hypothesis only forbids centres of codimension two in $P$ of one specific kind. A way to arrange it is given below.

The hypotheses of Lemma 1 hold by the lower form bound and volume monotonicity, since $A-\omega$ is effective. All intersection products of six factors from $h_1,H,\omega,A$ are bounded. We use repeatedly that on any exceptional prime, numerical equalities in top degree on its projected surface can be pulled back to cohomology. Indeed one may resolve the prime and its rational lift to a resolution of the surface, where top cohomology is determined by the integral. The projection formula then gives the desired equality after Gysin pushforward. The same reasoning works on components of intersections of distinct divisors.

**Proposition 2.** Let $r=\dim U$, fix an orthonormal basis $e_1,\ldots,e_r$ of $U$, and put $Z=\sum_i Z_i$. Then
$$
 \left\| Z\sum_{j=1}^r p_1^*e_j\, p_2^*(h e_j)\right\|_\omega
 \le C'(1+\sqrt r).
 \tag{5}
$$
The same bound holds on interchanging the two factors. No bound on the number of exceptional primes is assumed. In particular, after division by $r$ these terms tend to zero as $r\to\infty$ for fixed parameters.

### Surface grouping

Group exceptional primes with second image a surface by that surface $S$. For each such $S$ set
$$
 \beta_S=\sum_j \frac{S h e_j}{S h^2} e_j,\qquad
 B=\sum_{S}\sum_{i:p_2(E_i)=S} Z_i\,p_1^*\beta_S .
$$
By (3) and duality on $U$, $\|\beta_S\|\le C$ independently of $r$. For second images of dimension at most one put $\beta_i=0$, otherwise $\beta_i=\beta_S$. The class in (5) equals $BH^2$ by top-degree restriction. Below we suppress $p_1^*$ on the $\beta_i$.

For distinct surface images the intersection of the corresponding exceptionals maps into a curve or point in the second factor and is killed by $H^2$. The intersection of $F$ with $E_i$ maps into the diagonal over a proper subset, so $F E_i H^2\beta_i=0$. Hence
$$
 B^2H^2=\sum_i Z_i\beta_i^2 H^2(A-\omega),\qquad
 B E_j H^2= E_j\beta_j H^2(A-\omega).
 \tag{6}
$$
In the second identity the sum inside $B$ contains the multiplicities $z_i$. The formula applies also to $E_j$ of coefficient zero. The square $\beta_i^2$ pulls back on $E_i$ as a bounded multiple of $h_1^2$ by (3), or as zero on smaller images. It follows that
$$
 \left|\int B^2H^2\right|\le C_5\int Z h_1^2 H^2(A+\omega)\le C_6,
 \tag{7}
$$
using effectivity of $Z$ and $Z\le A$ in the pseudoeffective order. Exactly the same argument gives
$$
 |\ell_B(p_1^*v)|\le C_7\|v\|,\qquad
 \ell_B(p_2^*v)=\ell_B(F)=0.
 \tag{8}
$$
For the zero on $p_2^*v$, the three factors on the second copy restrict to zero on a proper image.

### Uniform control of the nonprimitive part

Put
$$
 M(u,v)=\int uv\,\omega A H^2,\qquad N(u,v)=\int uv\, A^2 H^2 .
$$
Both forms are bounded for $|\cdot|_L$ by (2). A class $u\in H^{1,1}(Y)$ has the expression
$$
 u=p_1^*(s h+v)+p_2^*(s' h+v')+dF+w,\qquad
 v,v'\in U,\qquad w\in\operatorname{span}\{E_i\}.
 \tag{9}
$$
This follows from the blowup decomposition and $H^1(X)=0$. Coefficients in $w$ are taken on the unweighted primes. We claim
$$
 |s|+|d|+\|v\|\le C_8 |u|_L .
 \tag{10}
$$

Over a general point in the second factor the space $Y$ is simply $X$ blown up at that point, and $F$ restricts to its ordinary exceptional divisor. Thus
$$
 M(H,u)=a^2 s,\qquad L(H,u)=a^2 s+\tau^2 d.
$$
These pairings are bounded by $C|u|_L$, since $|H|_L$ is bounded. To treat $v$ we retain $F$ in the computation with $N$.

Set $u'=u-s h_1$. Then $|u'|_L\le C|u|_L$. By the projection formula for the map to $X\times X$, all exceptional divisors are $N$-orthogonal to all pullbacks. Their span is negative semidefinite for $N$ since $N(A,A)>0$. Further, $N(F,E_i)=0$ and $N(F,F)=0$ since the image of $F$ has codimension three. The $p_2^*v'$ term pairs to zero against all classes for $N$, since $h^2 v'=0$. The $s'H$ term is isotropic and orthogonal to $p_1^*v$. Thus
$$
 N(u',u')=-2ab\|v\|^2+N(w,w)\le-2ab\|v\|^2.
$$
This proves (10).

To remove $F$ without any bound on its seminorm, take the class $F_0$ of the **total pullback** of the first exceptional divisor. We have $F_0=F+\sum_i m_iE_i$ where $m_i\ne0$ only over the diagonal. Thus $\ell_B(F_0)=0$ by (6), since over the diagonal $E_i\beta_i H^2=0$.

We prove $|F_0|_L\le C_9$. Put $A_0=A-\tau F_0$. On $P$ this is the pushforward of $\omega$ and hence pseudoeffective, and it remains pseudoeffective on $Y$. Thus $0\le L(F_0,\omega)\le L(A,\omega)/\tau$. For the square, write $p:Y\to P$, $\omega=p^*A_0-N_0$ with $N_0$ exceptional for $p$, and $E$ for the first exceptional divisor on $P$. By the projection formula,
$$
 L(F_0,F_0)=\int_P E^2 H^2 A_0^2+\int_P E^2 H^2\,p_*(N_0^2).
$$
Here $H,A_0$ also denote the classes on $P$. The first integral is bounded, since $E^2$ pushes to zero on $X^2$, $E^3$ pushes to the diagonal and $E^4$ contributes only the first Chern class paired with $h^2$. The second integral is nonnegative. Indeed $p_*(N_0^2)$ is a sum of nonpositive multiples of the codimension-two centres in $P$. This follows by taking general transverse surface sections at each generic centre and applying negativity of the exceptional intersection matrix, or by expanding $N_0$ in total pullbacks of the successive exceptional primes and using the blowup formula term by term.

For a centre $T$ of dimension four only a second image of dimension two can contribute. By hypothesis $T$ is not contained in $E$, since inside $E$ it would then be the whole projective bundle over that surface. Its image in $X^2$ must therefore be the product $D\times S$ of two surfaces, by the proper-image hypothesis and dimension. Over a general point of $S$ the strict transform has fibre $D$ if $D\ne S$, disjoint from $E$. For $D=S$ it has fibre the blowup of $D$ at a smooth point, with exceptional square $-1$. Hence $\int_T E^2H^2\le0$ in both cases. This proves the desired lower bound on $L(F_0,F_0)$ and the seminorm estimate.

### Summation over all vertical components

Let $W$ be the span of the $E_i$. Since $H^4=0$ and $H^3 E_i=0$, we have $L(H,H)=0$ and $L(H,W)=0$. The general fibre computation also gives $L(H,p_1^*U)=0$. Consequently $-L$ is positive semidefinite on $W+p_1^*U$. The same is true for $-M$. Furthermore
$$
 0\le -M(v,v)\le C_{10}(-L(v,v))\qquad (v\in W+p_1^*U).
 \tag{11}
$$
Indeed $C_{10}L-M$ is the pairing with $\omega(C_{10}\omega-A)H^2$ for $C_{10}$ sufficiently large. For each of these three forms the vector $H$ is isotropic with nonzero pairing against $\omega$, and the indicated subspace is in its orthogonal complement.

By (10) and the estimate on $F_0$ one can subtract $p_1^*(s h+v)+dF_0$ from $u$ at cost $C|u|_L$ in both $|\cdot|_L$ and $|\ell_B|$. The residual class is $w_0+p_2^*(s'h+v')$ for $w_0\in W$. The second summand is killed by $\ell_B$, is isotropic for $L$, and is orthogonal to $W$ for $L$. In particular
$$
 0\le -L(w_0,w_0)\le C_{11}|u|_L^2 .
 \tag{12}
$$

Write $w_0=\sum_S w_S+w_{<2}$ by the second images of the exceptional primes. The smaller images pair to zero for both $M,L$ and are killed by $\ell_B$. For either $J=-L$ or $J=-M$, after factoring out the radical of $J|_{W+p_1^*U}$, the subspaces $W_S$ spanned by primes over different $S$ are mutually orthogonal, since $H^2$ kills their intersections. Denote the orthogonal projections by $P_S$. For $v\in U$, $J(p_1^*v,p_1^*v)\le C_{12}\|v\|^2$. For $-L$ this follows by expanding
$$
 L(p_1^*v,p_1^*v)=\int (p_1^*v)^2 H^2\omega (A-\tau F-Z).
$$
The $F$ term is zero, the $Z$ term is bounded by (3) as in (7), and for the $A$ term one can expand $\omega$ once more and use the same bounds. The estimate for $-M$ follows from (11). Bessel's inequality now gives
$$
 \sum_S \|P_S p_1^*\beta_S\|_J^2
 \le C^2\sum_{S,j}\|P_Sp_1^*e_j\|_J^2
 \le C_{13} r .
 \tag{13}
$$
The first inequality uses the norm bound on $\beta_S$ and the Hilbert–Schmidt bound for a linear map on $U$. No count of the surfaces enters.

Finally (6) gives the identity
$$
 \ell_B(w_0)=\sum_S(M-L)(p_1^*\beta_S,w_S).
$$
Cauchy–Schwarz for each semidefinite form, followed by (11)–(13), bounds the right side by $C_{14}\sqrt r\, |u|_L$. Together with (8) this proves the hypothesis of Lemma 1 with $K=C_{15}(1+\sqrt r)$. Equation (7) and Lemma 1 prove (5).

## Removing a codimension-two centre in the first blowup

Here is a sufficient geometric input for the centre condition in Proposition 2. This argument concerns the choice of a linear system before principalization. It does not alter any old resolution.

Suppose $K_X\simeq\mathcal O_X$ and $L_*$ is an integral big nef divisor with $q=(L_*^3)^{1/3}$. Assume

* $\ell L_*$ is generated and its morphism is immersive at the generic point of every prime divisor, with $\ell$ a fixed positive integer.
* $h$ is a rational ample polarization for which $h^2 S\ge c_* q$ for every prime surface $S$, and $L_*\preceq C_* q h$ with the comparison understood here as nef order. In this paragraph $h^3$ may range in $[1,2]$.
* On $P=\operatorname{Bl}_\Delta(X^2)$ there is a section of a divisible multiple $m$ of $a h_1+bH-\tau E$ nonzero at the generic point of $E$. All three coefficients are positive rational numbers.

Then, after adding a bounded rational multiple of $h_1+H$ to this divisor, no whole $E|_S$ lies in its stable base locus for any prime $S$. The bound depends only on $a+b,\ell,c_*,C_*$. For a principalization supported over that stable base locus this excludes the specified centres. If the starting class already has other proper-image base restrictions, the added ample classes preserve them. The same argument allows a starting divisor with a small ample perturbation, provided the stated section is available for its actual coefficients.

**Proof.** The section on $X^2$ has exact diagonal order $j=m\tau$. Its initial homogeneous coefficient is a nonzero section
$$
 s\in H^0(X,\operatorname{Sym}^j\Omega_X^1\otimes\mathcal O_X(m(a+b)h)).
$$
Let $k$ be its order at the generic point of $S$. Semistability of the cotangent bundle of a smooth projective variety with trivial canonical bundle, and of its symmetric powers in characteristic zero, gives
$$
 k\,h^2 S\le m(a+b)h^3,\qquad k\le 2m(a+b)/(c_*q).
 \tag{14}
$$
For example, semistability here follows from a Ricci-flat metric in the polarization class and the Hermitian–Einstein criterion. Apply it to the line subsheaf defined by the divided section.

Choose sections $s_0,s_1,s_2,s_3$ of $\ell L_*$ so that $s_0$ does not vanish generically on $S$ and $f_i=s_i/s_0$ give independent differentials there. Write $P_0=\operatorname{div}(s_0)$. Contracting a trivializing volume form with a vector field identifies it with a two-form. Some $df_i\wedge df_j$ gives in this way a rational vector field $V$ transverse to $S$ at its generic point, with poles bounded by $4P_0$.

For any line bundle $M$ on $X$ use the symbol sequence for scalar first-order differential operators,
$$
 0\longrightarrow\mathcal O_X(4P_0)
 \longrightarrow\mathcal D^1(M,M)\otimes\mathcal O_X(4P_0)
 \longrightarrow T_X(4P_0)\longrightarrow0 .
$$
Kawamata–Viehweg vanishing gives $H^1(X,\mathcal O_X(4P_0))=0$. Lift the symbol $s_0^4 V$ separately for the current twist on each factor. Take the sum of the operator on the first factor times multiplication by $s_0^4$ on the second, and multiplication on the first times the operator on the second. This raises each twist by $4P_0$ and, off the poles in the natural local trivialization, has vector field $(V,V)$ up to a unit. Repeat $k$ times with the new line bundles at every step.

Each differentiation preserves the diagonal ideal and its powers. On the associated graded piece it acts on the initial coefficient by differentiating the scalar coefficient and by an endomorphism of the local frame. At the generic point of $S$, the latter term preserves vanishing order along $S$, whereas the transverse scalar derivative decreases positive order by one. In characteristic zero the $k$-th derivative therefore has initial coefficient nonzero generically on $S$.

The additional twist on each factor is $4k\ell L_*$. By (14) any rational $D>8\ell C_*(a+b)/c_*$ makes $mD h-4k\ell L_*$ ample. After raising the resulting section to a suitable power, multiply by general sections of the corresponding free multiple on each factor that do not vanish at the generic point of $S$. This proves the assertion for $D(h_1+H)$. Although the choice of operators may depend on $S$, the enlargement is uniform. A single divisible multiple realizes the stable base locus by Noetherianity.

## Scope

The argument of Proposition 2 uses the proper-image hypothesis twice. First $H^2$ converts the degree-four factor on each exceptional prime into a scalar multiple of $H^2$. Second the general fibre of the second projection is unchanged away from its ordinary point blowup. A component dominating one factor with only curve image on the other is not covered by those steps. None of the arguments above by itself supplies a global Picard bound.

## A version on modified factors

The next form of the estimate allows each factor to be modified over curves and points. It does not require the analogue of (3) on the modified spaces. We separate a conclusion involving additional components dominant over one factor at the end.

Let $f_i:X_i\to X$ be smooth projective birational models with ample classes $D_i$, $i=1,2$. Write $h_i=f_i^*h$. Assume
$$
 \delta h_i\le D_i\quad\text{in the nef order},\qquad
 f_{i*}D_i=d_i h,\qquad c\le d_i\le C .
 \tag{15}
$$
In this section replace (3) by
$$
 |S h u|\le C h^2 S\,\|u\|\qquad(u\in U)
 \tag{16}
$$
for prime surfaces on the **original** $X$. We still use $h^3=1$. All estimates allow fixed positive rescalings of the $D_i$.

### A choice of primitive lifts

For $u\in U$ define $\alpha_i(u)$ by ordinary hard Lefschetz on $X_i$,
$$
 D_i\alpha_i(u)=f_i^*(h u).
$$
These classes are $D_i$-primitive since $d_i h^2u=0$. Write
$$
 b_i(u,v)=-\int_{X_i}D_i\alpha_i(u)\alpha_i(v).
$$
There are uniform constants $c',C'>0$ such that
$$
 c'\|u\|^2\le b_i(u,u)\le C'\|u\|^2.
 \tag{17}
$$
For the upper bound, use the dimension-three version of (1) with no extra factors, comparing the forms $Q(f,g)=\int D_i f g$ and $Q_0(f,g)=\int h_i f g$. With $D_i$ as reference vector, $|Q_0(f,g)|\le C' |f|_Q |g|_Q$. In particular for $f=f_i^*u$ the last norm satisfies
$$
 |f|_Q^2=d_i\|u\|^2+2(D_i^2 f)^2/D_i^3\le C'\|u\|^2 .
$$
The last inequality uses the following additional estimate on a curve class,
$$
 |(f_{i*}D_i^2)\,u|\le C\|u\| .
 \tag{18}
$$
It holds if $h\pm\eta u$ are pseudoeffective for all unit $u\in U$ and a uniform $\eta>0$, since $D_i^2$ is nonnegative on pseudoeffective divisors and $D_i^2 h_i\le (D_i h_i^2)^2=d_i^2$ by the mixed intersection inequality. The denominator $D_i^3$ is at least $\delta^3$. Since $Q(\alpha_i(u),g)=Q_0(f,g)$, duality for the sign-corrected form gives the upper bound in (17). Testing on $g=f$ gives the lower bound, since $Q_0(f,f)=-\|u\|^2$. In fact one can restrict $U$ at the outset to the common kernel of the two functionals in (18), losing at most two dimensions and requiring no such additional hypothesis.

### Model and estimate

Suppose a smooth $Y$ maps birationally to both $X_1\times X_2$ and $P=\operatorname{Bl}_\Delta(X^2)$ over $X^2$. Denote the first map by $g$ and continue to omit pullbacks. Write $F$ for the strict transform of the generic diagonal exceptional, $F_0$ for the total pullback from $P$. Assume
$$
 A=D_1+D_2,\qquad
 \omega=A-\tau F-Z,\qquad Z=\sum_j z_j E_j,\qquad z_j\ge0,
 \tag{19}
$$
where the $E_j$ are all remaining $g$-exceptional primes and $\tau>0$ is fixed. Suppose $\omega\ge\delta A$ in smooth representatives, and each $E_j$ has proper image in both copies of $X$. Suppose that every codimension-two $g$-centre is a product of an $f_1$-exceptional surface and an $f_2$-exceptional surface. Finally assume that the centre in $P$ of no additional exceptional prime over $P$ equals $E|_S$ for a surface $S\subset X$.

**Proposition 3.** Under these assumptions,
$$
 \left\|Z\sum_{j=1}^r\alpha_1(e_j) f_2^*(h e_j)\right\|_\omega
 \le C_{16}\sqrt r .
 \tag{20}
$$
The same bound holds after swapping factors. In (20) the $e_j$ can be an orthonormal basis of the codimension-at-most-two subspace just described, with $r$ denoting its dimension.

**Proof.** Use $H=h_2$ in Lemma 1. The upper volume bound follows from $\omega\preceq A$ in the pseudoeffective order and $D_i^3\le d_i^3$, the latter by the mixed intersection inequality. The lower bounds follow from (15) and the lower bound for $\omega$.

Group by second images $S$ in $X$, set $\beta_S$ as before and replace its lift to the first factor throughout by $\widehat\beta_S=\alpha_1(\beta_S)$. Write $B=\sum_j z_j E_j\widehat\beta_j$ with the zero convention for smaller second images. The class in (20) equals $BH^2$ by top-degree restriction on the original surface, and the coefficient vectors $\beta_S$ are uniformly bounded by (16). Formula (6) remains true. In the term with $F E_j$ a second image of dimension two is generically in the isomorphism locus of both $f_i$ on $X$, so the relevant part lies over the diagonal of the same surface and $H^2\widehat\beta_j$ vanishes there. More explicitly, if a component has two-dimensional second image, the two maps to $X$ agree on it and the first map to $X_1$ has image the strict transform of that surface. The pullback of a degree-four class from the surface times one more divisor from that strict transform is zero.

Here we have the stronger equalities
$$
 \int B^2H^2=0,\qquad \ell_B(g^*v)=0
 \quad(v\in H^{1,1}(X_1\times X_2)).
 \tag{21}
$$
Every product of two exceptional divisors of $g$ pushes down to a combination of codimension-two centres. All these centres are killed by $H^2$ since their second image in $X$ has dimension at most one. This proves the first equality and the second on expanding $\omega$ in $\ell_B$. We also have $\ell_B(F_0)=0$ by the preceding diagonal argument.

Use $L,M,N$ as above with the new $A$. On any two pullbacks from $X_1\times X_2$ all three pairings coincide by the same pushforward. For $u$ a general $(1,1)$ class write
$$
 u=u_1+u_2+d F+w,\qquad u_i\in H^{1,1}(X_i),\quad
 w\in W=\operatorname{span}\{E_j\}.
$$
Such an expression follows from the divisor decomposition for a birational morphism to a smooth variety and the blowup formula on a common resolution, starting with $H^{1,1}(X,\mathbf R)=N^1(X)_{\mathbf R}$. The general second fibre calculation now gives
$$
 M(H,u)=D_1^2 u_1,\qquad L(H,u)=D_1^2u_1+\tau^2 d .
$$
Only the generic point of the second copy of $X$ is involved, where the sole exceptional divisor of $g$ is the ordinary diagonal blowup divisor. Hence $|d|+|D_1^2u_1|\le C_{17}|u|_L$.

Subtract $sD_1$ with $s=D_1^2u_1/D_1^3$ so that the residual first coordinate $v_1$ is $D_1$-primitive. For $N$, the exceptional terms pair to zero against all pullbacks and against one another. The second coordinate is isotropic and orthogonal to $v_1$. Thus (2) gives
$$
 -N(v_1,v_1)=-2(D_2 h_2^2)(D_1 v_1^2)
 \le C_{18}|u|_L^2.
$$
As $L$ agrees with $N$ on pullbacks and $L(H,v_1)=0$, the same negative square controls $|v_1|_L^2$ up to a constant. To see this last assertion, $v_1$ is $L$-orthogonal to the timelike vector $A$ because $N(A,v_1)=0$. The reference vectors $A$ and $\omega$ have uniformly bounded normalized Lorentz pairing by (15), (19), and $L(A,A)=N(A,A)\ge c'>0$.

The bound on $|F_0|_L$ from Proposition 2 persists. On $P$ the pushforward of $\omega$ is $d_1h_1+d_2h_2-\tau E$. The additional codimension-two centres in $P$ from the factor maps can be strict transforms of $C\times X$ or $X\times C$ for curves $C$. Both have zero pairing with $E^2 H^2$. In the first case the diagonal intersection has second image in $C$, in the second case the entire centre has second image in $C$. The remaining centre argument is unchanged.

Subtracting $u_1+dF_0$ now costs at most $C_{19}|u|_L$ in seminorm and zero under $\ell_B$. The residual class has the form $u_2+w_0$ for $w_0\in W$, and $u_2$ is isotropic and orthogonal to $W$ for $L$ since $H^2u_2$ is pulled back from top degree on the second factor. This proves (12) in the modified setting. On $W+\alpha_1(U)$ the forms $-L,-M$ are positive semidefinite and satisfy (11), by the same isotropic-vector argument. Finally
$$
 -L(\alpha_1(v),\alpha_1(v))
 =-N(\alpha_1(v),\alpha_1(v))=2d_2 b_1(v,v)\le C_{20}\|v\|^2.
$$
The proof of (13) and the subsequent estimate for $\ell_B$ therefore apply, and Lemma 1 proves (20).

### The middle class

With fixed positive $a,b$ use $\omega=aD_1+bD_2-\tau F-Z$ and suppose the same form lower bounds hold after these rescalings. Put
$$
 v=\frac1r\sum_j \left[
  f_1^*(h e_j)\,\alpha_2(e_j)
  -\frac ba\,\alpha_1(e_j)\,f_2^*(h e_j)
 \right].
$$
Then $(aD_1+bD_2)v=0$, and $|\int v^2|\le C/r$ by (17) and the trace bound on the product of the matrices of $b_1,b_2$. On a resolution of the graph over the diagonal the integral of the induced degree-six class is
$$
 -\frac{\operatorname{tr} b_2}{r}+\frac ba\frac{\operatorname{tr} b_1}{r}.
$$
This follows by pulling the degree-four term from $X$ and pushing the other term to $X_i$. Hence the absolute value is bounded below for $a/b$ sufficiently large. In particular, the correction estimate is compatible with an asymmetric diagonal test.
