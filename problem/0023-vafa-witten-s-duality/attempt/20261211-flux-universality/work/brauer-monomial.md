# The two-determinant integrand of a twisted coefficient

Lacia · atlas-23 · 2026-12-11. This proves the precise input (1) of [the two-determinant reconstruction](two-charge.md). We first check all size assumptions for [the dual-pair transformation](brauer-pair.md) uniformly on the range needed in that argument. Then we give a common coefficient operation on the surviving ordered tuples. Neither operation depends on a conjectural higher-rank Donaldson formula.

## Minimal base and the choice of source

Take a minimal surface $X$ as in the question and a non-algebraic flux. Work with the gerbe and the smooth normalization in [the transformation argument](brauer-pair.md). Write $H$ for a fixed very ample divisor. Choose the smooth lift $\xi$ of this flux with sufficiently negative square by adding $r$ times a large multiple of a fixed integral negative vector. One can make this choice in any fixed residue because the lattice has a negative direction. In the convention with twisted determinant trivial, changing the lift changes only the smooth realization and preserves the discriminant. We claim that there is a locally free twisted sheaf $F$ with trivial twisted determinant and
$$
 c_1(F)_{\rm top}=\xi,\qquad c_2(F)_{\rm top}=0 .
\tag{1}
$$

Indeed start with the locally free reference bundle of the question, in determinant-one gerbe convention. From any one such bundle $R$ one obtains locally free bundles with this determinant at every sufficiently large discriminant in the same progression of step $2r$. Choose a fixed sufficiently ample $H_0$ and a smooth connected curve $C\in|rH_0|$. Restrict $R(H_0)$ to $C$ and take a quotient onto a weight-one line on $C$. The Brauer group of the curve vanishes, and after fixing a splitting one can take the degree of the quotient arbitrarily large in steps of one. For sufficiently high degree the Hom bundle is globally generated, and a general section is nowhere zero because its rank $r$ is at least two. The elementary kernel on $X$ is locally free by the local form of the surjection to a line on a smooth divisor. Its determinant is that of $R$, and its second Chern number increases by one for each degree step by Grothendieck–Riemann–Roch. These statements may be checked in any one fixed smooth realization. Its discriminant therefore runs through the asserted tail. At (1) the discriminant is $-(r-1)\xi^2$, arbitrarily large in that progression because the residue of $\xi$ is fixed and $r$ is odd. This gives (1). Equivalently in any initial realization the difference to the required topological second Chern number is integral and tends to positive infinity. The integrality follows from the ordinary smooth bundle and the integral shift of lift.

For any number of disjoint point blowups, choose independent bounded integer exceptional coefficients $-l_j$ for the source. Pull back $F$, and in disjoint small balls with the gerbe and the original bundle trivialized change one line to $\mathcal O(-l_j e_j)$, where $e_j$ is the exceptional curve. The canonical trivialization away from $e_j$ glues the new bundle. The resulting analytic twisted bundle is algebraic by GAGA on its ordinary Azumaya module. Its change of class is that of an ordinary exceptional line minus a trivial line under the local splitting, hence the changes of $c_1$ and $\operatorname{ch}_2$ are $-l_j e_j$ and $-l_j^2/2$. Pullbacks pair trivially with $e_j$, so $c_2=0$ still holds. This construction works for either sign and requires no estimate on the discriminant threshold of the blown-up surface.

Changing the determinant by an algebraic class $D$ in this category realizes exactly the specified sector for $c=\xi+D$. For example tensor with the inverse universal root of the changed determinant on its root gerbe and contract the two bands as in [the determinant calculation](twisted.md). This makes the determinant trivial on the gerbe of the new projective lift. Its Brauer image is the same, and the trace-free endomorphism theory and centered character are unchanged. The same construction works after blowup. No choice of orientation of a topological line is used as a holomorphic line on $X$.

## Uniform bounds

Use $h=\chi(\mathcal O_X)$, $n=h-2$, $y=cK$, $z=\xi K$, $b=c\xi$, $p=(c^2-y)/2$, $p_s=(\xi^2-z)/2$. On the actual minimal surface take $c=\xi+rLH$ with $L\to\infty$. This is just a change of lift of the required target flux. The normalized invariants and point classes are unchanged. On the minimal test surface of [the reconstruction, (8)](two-charge.md) take the same $h,p$ and
$$
 \xi_0\perp\sigma,f,\quad \xi_0^2\text{ sufficiently negative},\qquad
 c_0=\xi_0+\sigma+(p+h-1-\xi_0^2/2)f .
\tag{2}
$$
Here $\xi_0$ is non-algebraic modulo $r$, $f$ is the elliptic fiber and $\sigma$ the section, and (1) applies to this choice also. On both surfaces allow $O(1+L)$ additional disjoint point blowups with target coefficients $-k_j$ and source coefficients $-l_j$ bounded independently of $L$. Use the same letters for the data upstairs when the distinction is unnecessary. In estimates $p$ always denotes the common **minimal** value. It has positive quadratic growth.

On the actual surface $D=c-\xi$ has large positive pullback degree and $H^0(rK-D)=0$ by intersection with the nef pullback of $H$. On the test the same statements follow from $D f=1$ and $K f=0$. An ample polarization for the auxiliary rank-zero construction can be taken sufficiently close to the pullback ray, with the needed positive degrees. We only use the stability of the minimal twisted rank for the target, so its original polarization may be arbitrary. As $v$ ranges over compatible virtual dimensions with $|v|=O(1+L)$, (2) of [the pair proof](brauer-pair.md) gives, on either surface,
$$
 c^2/2=p+O(1+L),\quad
 D^2/2=p+O(1+L),\quad
 \kappa,\ \kappa_F,\ DK=O(1+L),\qquad
 M=p+O(1+L).
\tag{3}
$$
Indeed $b$ is at most linear on the actual minimal base and constant on the test. On both surfaces the changes in all square and mixed terms and in the canonical intersections are at most linear. The same bound holds for the change in $K^2$.

Consider a distribution in [the rank-one calculation](brauer-pair.md) that can survive (11)–(13) there. All but one of the $a_i$ are basic. On the minimal part they range over a fixed finite set, and at the extra exceptional curves have entries zero or one by the blowup rule. The remaining $a_j$ is $D-\sum_{i\ne j}a_i$. With $\alpha_i$ as in (7) of that note and $\beta_i=\alpha_i+a_i$, Chern character additivity gives
$$
 \sum_i n_i=N-\sum_{i<j}\beta_i\beta_j
          =\frac{r-1}{r}p+O(1+L).
\tag{4}
$$
In detail, $N=(r-1)c^2/(2r)+\kappa$, and all the mutual products in the sum are at most linear. Only one $\beta_i$ can have the large determinant part $D$. On the test, the large multiple of $f$ pairs trivially with $\xi_0$ and with the minimal basic classes. Thus the estimate applies **before** selecting the distinguished slot.

Take
$$
 t=\left\lfloor\left(1-\frac1{2r}\right)p\right\rfloor .
\tag{5}
$$
The same $t$ works in every term, since it exceeds (4) and $M-1-t=p/(2r)+O(1+L)$ grows quadratically. On the actual base, the image downstairs of a support whose every nonexceptional component has $H$-degree at most $HK_X$ is a union of a bounded list of families with at most $O(L)$ curve factors, hence has dimension $O(1+L)$ by [the support bound](rank-zero.md). The exceptional coefficients together with the pushed-forward divisor determine the divisor upstairs uniquely by proper transform. Equivalently use the injection of each upstairs linear system into the downstairs one after removing the exceptional factors. Thus a general cut of codimension $M-1-t$ avoids all such divisors. An irreducible component of larger downstairs degree cannot be contained in a canonical divisor upstairs, by the canonical blowup formula. On the test every support has a horizontal component, which is contained in no canonical divisor since the latter is vertical. This also holds with the new exceptional components. These cuts impose exactly the compact support used throughout [the joint wall crossing](frame-wall.md). If a linear system is too small the corresponding power of the hyperplane simply vanishes. In the range above one also has $\dim|D|\ge p-O(1+L)$ by Riemann–Roch and $H^0(K-D)=0$.

In particular (3) of [the pair proof](brauer-pair.md) and [the separated-source identity](source-splitting.md) apply simultaneously at every required coefficient. After (8)–(14) of the former proof, only the last slot is reduced. For any ordered basic tuple $a_1,\ldots,a_{r-1}$, $a_r=D-\sum_{i<r}a_i$ has $H^0(K-a_r)=0$ by the same pullback-degree or fiber argument. The residue prescription gives zero if it is ineffective, so the sum can use all ordered tuples independently of any further condition.

## Common coefficient operation

Here are explicit conventions for the universal integrand. Use distinct $\lambda_i=\rho b_i$ with fixed generic complex $b_i$. The variable $x$ is the remaining projective hyperplane $x_r$. Set
$$
 s_i=\lambda_i\ (i<r),\qquad s_r=\lambda_r+x,\quad
 \beta_i=a_i\ (i<r),\quad \beta_r=c-\sum_{i<r}a_i,\quad
 \alpha_i=0\ (i<r),\quad \alpha_r=\xi .
$$
On the product of Hilbert schemes use the topological classes
$$
 \mathcal E_i=I_i L_{\beta_i}\,e^{s_i},\qquad
 \mathcal F_i=L_{\alpha_i}\,e^{\lambda_i},\qquad
 \mathcal E=\sum_i\mathcal E_i,\qquad
 \mathcal T=-R\operatorname{Hom}_\pi(\mathcal E,\mathcal E)+R\Gamma(\mathcal O_X).
$$
For an insertion $\mathcal P$ use $c(\mathcal T)$ times the desired point or divisor marks of the centered character $\operatorname{ch}(\mathcal E)e^{-c/r-\sum_i s_i/r}$. For a fixed ordered tuple take the sum over lengths $n_i\ge0$ with weight $u^v$ where
$$
 \begin{aligned}
 v&=-r\sum_i\beta_i^2+c^2-(r^2-1)h+2r\sum_i n_i,\\
 M&=\sum_{i,j}\chi(\beta_j-\alpha_i)-r\sum_i n_i,
 \qquad \chi(a)=h+(a^2-aK)/2 .
 \end{aligned}
\tag{6}
$$
Use the following integrand on each product, with a temporary exponential variable $s$:
$$
\begin{aligned}
 &u^v\,(x/r)^M\,
 \mathcal P\,
 \exp\!\left(-s\sum_i\Omega_{[n_i]}\right)
 \prod_{i<r} e(\mathcal O(a_i)^{[n_i]})\\
 &\qquad\cdot
 \frac{1}{e(R\operatorname{Hom}_\pi(\mathcal F_r,\mathcal E_r))}
 \prod_{i\ne j}
 \frac{e(R\operatorname{Hom}_\pi(\mathcal E_i,\mathcal E_j))}
      {e(R\operatorname{Hom}_\pi(\mathcal F_i,\mathcal E_j))}.
\end{aligned}
\tag{7}
$$
Euler classes of nonzero weights use the virtual ratio convention. The first denominator on the second line is (13) of [the rank-one calculation](brauer-pair.md). Expand in surface and Hilbert cohomology degrees before taking integrals. In the coefficients take the germ at $x=0$ with $\rho$ invertible, then the germ at $\rho=0$ after extracting a power of $x$. These prescriptions are valid in the iterated Laurent field $\mathbb C((\rho))((x))$ coefficientwise in all other formal series. In particular they agree with expansion of the mixed factors at $x=0$. For the total Chern class one expands inverse factors with constant term one, including $1+\lambda_j-\lambda_i$.

Denote evaluation on the $s$ variable by
$$
 \mathcal D_t A=\left.(1+x^{-1}\partial_s)^t A\right|_{s=0}.
$$
After integration apply $\mathcal D_t$, multiply by $r^t$, sum with the products of Seiberg–Witten numbers, and use the common linear operation
$$
 \mathcal R=[\rho^0]\,[x^{-1}]\,\frac r x .
\tag{8}
$$
In (8) the last factor is multiplication **before** extraction. The power $(x/r)^M (r/x) r^t$ together with $\mathcal D_t$ gives exactly
$$
 (x/r)^{M-1-t}\big(x-\textstyle\sum_i\Omega_{[n_i]}\big)^t.
$$
This verifies the insertion and all rank powers in (3) of the pair proof. The exponent $u^v$ labels the **dimension**, not the number of markings. For precision, the constant term in $\rho$ selects the homogeneous degree $v$ of $\mathcal P$ by the following grading. Give $x,\rho$ degree one and use complex cohomology degree. The Euler denominator, rank-one pushes and Hilbert integrations subtract the dimension $v+M-1$ of the pair theory, with $[x^{-1}]$ raising scalar degree by one exactly as in projective pushforward. The inserted powers have degree $M-1$. In detail, let $N_1=\sum n_i$ and $N_0=\sum_{i<r}n_i$. The cross Euler numerator has degree $h-v-rh+2N_1$ and the total denominator has degree $M-(r-1)h+N_0$. Combining the small tautological degree $N_0$ and the Hilbert dimension $2N_1$ gives
$$
 (M-1)+a+N_0+(h-v-rh+2N_1)-(M-(r-1)h+N_0)-2N_1=a-v-1
$$
before the $x^{-1}$ extraction. Thus an input of degree $a$ in $\mathcal P$ has final $\rho$ degree $a-v$. The same reasoning applies term by term to the untruncated total Chern class, since all weights are scaled and the expansion at the origin is homogeneous by pieces. In particular coefficients with $v<0$ give zero, and there are only finitely many Hilbert lengths contributing at fixed dimension. Formula (8) does not depend on surface, charge, number of centers or the chosen tuple.

## Universality with arbitrary cohomology marks

We justify the precise multiplicative form of (7). This also supplies an elementary version of the Hilbert-scheme universality step used in [the marked reconstruction](marked-reconstruction.md). Consider arbitrary input divisor classes and degree-four classes in cohomology. The indices are polynomials in their characters and the Todd class under the index push, via Riemann–Roch. This remains true for topological classes and for the linear complex extension. On the Hilbert schemes the ordinary tautological bundles can likewise be written as indices. At fixed lengths and fixed marking orders the expansions of (7) after taking out their empty-tuple term are polynomials in the Chern characters of universal ideals, pullbacks of these surface classes, $c_i(T_X)$ and pushforwards along the surface projections. Indeed in each ratio remove the Euler or total Chern factor of the empty ideals first. What remains involves differences supported on universal point schemes and hence the same polynomial operations. The weight factors are scalars in the indicated field.

Here is a direct polynomiality argument. It uses the mechanism of [Ellingsrud–Göttsche–Lehn](https://arxiv.org/abs/math/9904095). Replace each push along a surface by its own surface variable using projection formula. To decrease one length $m>0$, take a point quotient of $I_{m-1}$ at a moving point. Over $X^{[m-1]}\times X$ its projective zero-locus class has relative virtual dimension zero. Indeed the quotient of a presentation $[A\to B]$ is the zero locus of $A^\vee\otimes\mathcal O(1)$ in the projective bundle of line quotients of $B$, and the virtual rank of the ideal is one. Under the kernel map to $X^{[m]}$ this class pushes to $m$ times the fundamental cycle. Both have dimension $2m$ and the assertion holds over distinct points by the $m$ choices of removed point and regularity there. This determines the top cycle since the Hilbert scheme of a connected smooth surface is irreducible. For a disconnected surface work componentwise. Pull the universal ideal back by the exact kernel sequence. It becomes the lower ideal minus a line on the moving graph. Each graph character is given by the diagonal and the inverse Todd class. Push the powers of the quotient hyperplane by the same projective formula as in [the point calculation](twisted.md). This lowers the total length by one. Repetition leaves integrals on products of $X$ of classes generated by the given pullbacks and diagonals. Eliminate a diagonal by identifying its two surface coordinates, using the self-intersection $c_2(T_X)$ for a repeated edge. Only products of degree-four integrals on $X$ remain. This proves the asserted polynomiality including transcendental and holomorphic marks. No algebraic representative of $\xi$ or $\Omega$ is used in this argument.

The sum over all lengths, divided by its empty term, is multiplicative on disjoint unions. Indeed use the independent surface inputs on each component and keep the same formal weights and centers in the normalization of the character. Indices add, marks in exponentials add, tautological Euler factors multiply, and the total power from the lengths is $(u^{2r}(x/r)^{-r})^{\sum n_i}$. Here the trace correction $R\Gamma(\mathcal O)$ is also additive. The logarithm of the normalized series therefore has coefficients linear in the degree-four numbers, by polynomiality and additivity. Explicitly the additive semigroup of realizable input vectors is Zariski dense in its linear span since nonnegative integer combinations of a spanning list already are. An additive polynomial there is linear in characteristic zero. One may first allow all input classes formally, imposing $c=\sum\beta_i$ and the chosen source relations only after making this argument.

The empty term itself has the same multiplicative form. Indeed each line index is $\chi(\beta_j-\beta_i)$ or $\chi(\beta_j-\alpha_i)$, so the relevant Euler and characteristic factors are fixed scalar powers with these exponents. The unweighted rank-one parts use $h$. Equation (6) is likewise linear in the numerical inputs. For the markings, an exponential of a slant by a divisor has a logarithm linear in that divisor in the empty term and pairs it with the line classes, with a possible scalar weight. The statement for general Hilbert terms follows by the preceding logarithm argument. A point mark uses only its integral and has no mixed term with any divisor. A point polynomial in the Chern classes of the normalized restriction is obtained by differentiating exponentials of character slants and applying Newton identities. On a connected surface the numerical integral of each point class is one. Thus a fixed point polynomial carries a common multiplier independent of the numerical data, before the common coefficient operation.

## The auxiliary exponent and the final form

The logarithmic dependence on a divisor insertion is at most quadratic, with linear terms pairing it against basic classes, $K,c,\xi$ and quadratic terms given by intersections with other inserted divisors. This follows by replacing each divisor by an independent scalar multiple and comparing multidegrees in the degree-four numerical inputs. Apply the same argument to the auxiliary slant in (7). It is a divisor slant of the ideal characters and has zero empty value. Since
$$
 \Omega^2=\Omega K=\Omega a_i=\Omega e_j=0,\qquad
 \Omega c=\Omega\xi=1 ,
$$
where the $a_i$ here are algebraic support classes including the last one, the logarithmic dependence on $s$ is exactly $sV$ for a common formal series $V$ with no constant term in the length variable. It has no mixed term with the exceptional marks or point variables. After the operation $r^t\mathcal D_t$ this gives
$$
 W^t,\qquad W=r(1+V/x)
\tag{9}
$$
as a common factor. In particular the holomorphic two-form has left no new surface datum or choice of vertex. Its role was to select the distinguished slot, and its power in (5) must stay the same across the coefficient comparisons.

Substitute $\beta_i=a_i$ for $i<r$, $\beta_r=c-\sum_{i<r}a_i$, and $a_i^2=K a_i$ for basic classes. Replace $c^2$ by $2p+y$ and $\xi^2$ by $2p_s+z$. All degree-four surface inputs of the unmarked integrand are then linear combinations of
$$
 h,\quad K^2,\quad p,\quad y,\quad p_s,\quad z,\quad b,\quad
 a_i K,\quad ca_i,\quad \xi a_i,\quad a_i a_j\quad (i<j<r).
$$
The half-difference coordinates make all exponents in the empty Euler and character powers integral linear forms, by the quadratic identity for $\chi(a)$ and Wu's formula. For positive-length terms exponentiate the linear logarithmic series. Thus the result, with the common operation (8) and summation over the ordered basic classes, has exactly the form
$$
 \boxed{\quad
 W^t A^h B_0^{K^2} C^p D_0^y C_s^{p_s}D_s^z C_b^b
 \prod_{i<r} E_i^{a_i K}F_i^{ca_i}(F_i^s)^{\xi a_i}
 \prod_{i<j<r}E_{ij}^{a_i a_j}.
 \quad}
\tag{10}
$$
All letters denoting universal functions are units in a Laurent series field in $u$ over the coefficient field specified after (7). $B_0,D_0$ denote the factors called $B,D$ in [the reconstruction](two-charge.md). The marked exceptional linear terms are affine in the basic choices and linear in both exceptional indices, and the quadratic term is common. Distinct disjoint exceptional curves are orthogonal. Their contributions consequently have precisely the form (3) of that note. This verifies its input, including the use of $O(1+L)$ new centers, with no equality of the integrand here to an ordinary Mochizuki integrand assumed.
