# Order at a centre dominating one factor

**Status.** Shorter proof proposed after the first complete draft. It uses the [two-factor construction](product.md), [positivity](positivity.md) and [the prime degree bound](selector.md). It replaces the smoothing and root-lattice argument in `747a82d`. The Picard estimate in this version has no dependency on the middle Betti number.

## Statement

Keep the notation of [product.md](product.md) and suppose $\epsilon(h;x)\ge\eta>0$ very generally. Thus $1\le l=h^3\le2$, $h^2 S\ge c q$ for every prime surface $S\subset X$, $q=(L^3)^{1/3}$. Use principalizations by blowups with smooth centres and simple normal crossing exceptional support. Write $k=\operatorname{ord}_W I_{Z_0}$ for any irreducible component of the remaining base dominating the first copy of $X$ but not the second, and $\sigma=k/m$. Then
$$
 \sigma\le
 \begin{cases}
 C q^{-1/3}&\text{if the second image on }U_2\text{ is nonexceptional},\\
 C q^{-1/6}&\text{if it is exceptional}.
 \end{cases}
 \tag{1}
$$
The constants depend only on the prescribed uniform data. The estimate with the factors reversed also holds.

Indeed, by [the fibre bound](product.md#passing-to-the-product-model), $W$ has dimension three, is generically finite over the first copy and has second image a surface $G\subset U_2$. Its generic point is in the isomorphism open on the first factor.

In the two intersections below we use the same local multiplicity fact. At a base component of codimension $a$ the localized ideal is primary to the maximal ideal $\mathfrak m$ of the regular local ring. For the indicated proper cuts, $a$ general members form a parameter ideal $J$. If all members lie in $\mathfrak m^k$, the local intersection length is $\ell(R/J)=e(J)\ge e(\mathfrak m^k)=k^a$ by Cohen–Macaulayness and monotonicity of Hilbert–Samuel multiplicity. This uses the multiplicity of the parameter ideal, since comparison of lengths with $R/\mathfrak m^k$ alone would give a weaker estimate.

## Nonexceptional image

On the original product the image $\overline W$ is a component of the base of $V'$ of the same generic order $k$, since both factor maps are isomorphisms at the generic point. There are no fixed prime divisors on that product. Off the diagonal a divisor dominant on both sides is excluded, and any other divisor would be a product with a fixed prime in one tensor factor.

Cut by two general members. Discard components of the resulting four-cycle contained in the base before cutting by a third. None of the discarded components contains the generic point of $\overline W$, and the class of the third cut is nef. At the generic point of $\overline W$ the three cuts have local intersection length at least $k^3$ in a regular local ring of dimension three. Thus, with $h_i$ the original pullbacks,
$$
 k^3\,h_1 h_2^2\overline W
 \le m^3 h_1 h_2^2(a'_1h_1+a'_2 h_2)^3\le C m^3.
$$
A general fibre over $\rho_2G$ has first degree at least $\eta$. Choose a point of the incidence with very general first image and lying over the open of constant fibre degree. A curve component of that fibre through the point has the asserted degree by the Seshadri inequality. Consequently $h_1 h_2^2\overline W\ge \eta h^2(\rho_2G)\ge\eta c q$, proving the first estimate.

## Exceptional image

Here $G$ is a smooth exceptional surface. Put $M=M_2|_G$, which is nef, and let $\lambda$ be the coefficient of $G$ in $B_2$. It is important to use the full fixed divisor $B_2$ divided by the degree of the system.

### Principalization and covering curves

There is a covering family of integral curves $F$ on $G$ with
$$
 M F\le\lambda,\qquad \lambda M^2\le C .
 \tag{2}
$$
For the first assertion, at the blowup which creates $G$ take lines in a general projective-space fibre. At this step the moving class, with all divisorial factors removed so far, is the pullback of the preceding moving class minus $d$ times the new exceptional, where $d\ge0$ is the generic residual order divided by $m$. Its degree on such a line is $d$. Subsequent subtractions can only decrease the degree of a general strict transform. Indeed these curves sweep the strict transform of $G$, so a general one is not contained in a subsequent centre. The coefficient $\lambda$ includes $d$ and nonnegative contributions from earlier fixed parts pulled back, hence $d\le\lambda$. For the second assertion, intersect on $U_2$ and use $M_2=a'_2 h_2-B_2$:
$$
 \lambda M^2\le B_2 M_2^2
 \le a'_2 h_2 M_2^2\le(a'_2)^3 h_2^3.
$$
The last bound follows by replacing the two nef $M_2$ factors successively by $a'_2 h_2$ with effective differences.

### A nef divisor supplied by the incidence

Let $W'\subset X\times G$ be the image of $W$ after forgetting the first modification. On a smooth resolution of $W'$ write $\nu$ for the map to $X$ and $p$ for the map to $G$. Thus $\nu$ is generically finite and $p$ has relative dimension one generically. Define the numerical divisor class
$$
 B=p_*\nu^*h^2
$$
on the smooth surface $G$. It is nef: for an integral curve $F$ on $G$, the divisor $p^*F$ is effective, and $BF=h^2\nu_*p^*F\ge0$. Moreover
$$
 B^2\ge\eta^4,\qquad BF\ge c q
 \quad\text{for a general member of the family in (2)}.
 \tag{3}
$$
To see this choose a point $w$ where $\nu$ is étale, $p$ is smooth and $x=\nu(w)$ satisfies the very general Seshadri estimate. Put $y=p(w)$. For every integral curve $F$ through $y$ the effective surface cycle $\nu_*p^*F$ has multiplicity at least $\operatorname{mult}_y F$ at $x$. In fact smooth pullback preserves the multiplicity at $w$, and the étale map is a local analytic isomorphism there, so the branches counted at $w$ contribute to the pushforward with at least these multiplicities. Any other contributions are nonnegative. Intersecting strict transforms with the square of the nef class on the blowup at $x$ gives
$$
 BF\ge\eta^2\operatorname{mult}_y F .
$$
Thus $B$ has Seshadri constant at least $\eta^2$ at $y$, giving the square bound. For a general curve of the covering family it suffices that $p^*F$ meet the simultaneous smooth and étale open. Its image under $p$ contains a dense open, so this holds. Then at least one surface contributes to the pushforward and has degree at least $c q$ by the hypothesis on **every** prime.

### The two cuts

Use the subsystem on $X\times G$ after dividing only the second fixed part. Its class is $m(a'_1h_1+M)$, with pullbacks suppressed. It has no fixed divisor because for every $y'\in G$ its base in the first $X$ has dimension at most one, by independent differentiation. Restriction to $X\times G$ preserves membership in the $k$-th power of the ideal of $W'$ generically, since the first modification is generically an isomorphism along $W$. Thus $W'$ has codimension two in this fivefold and occurs with coefficient at least $k^2$ in the intersection of two general members. This follows by the local intersection bound in a regular local ring of dimension two. Multiply by $h_1^2$ and push to $G$. The projection formula gives
$$
 \sigma^2 B\ \preceq\ 2 a'_1 l M ,
 \tag{4}
$$
where the difference is pseudoeffective. The remaining effective three-cycle contributes pseudoeffectively by intersecting with two general members of a free multiple of $h_1$ and dividing by the squared multiple.

Test (4) on a general moving $F$ from (2), and compare squares using nefness of $M,B$. With (2) and (3) this gives
$$
 c q\,\sigma^2\le 2a'_1 l \lambda,\qquad
 \eta^4\sigma^4\le (2a'_1 l)^2 M^2,\qquad
 \lambda M^2\le C .
$$
Hence $q\sigma^6\le C$, as required. This proof allows arbitrary infinitely near centres over either a curve or a point.

## Generic fibre

Over the geometric generic first coordinate, away from the diagonal point, the base is a finite set. Each remaining point has order the generic order along its component: localization at the generic base point preserves the corresponding local ring, and the finite residue extensions are separable, so a geometric point has the same order after splitting. At the diagonal the prescribed order is removed by the point blowup, leaving no residual base on the exceptional plane by [product.md](product.md). Thus when $q$ is large all other normalized orders are less than one. The local inequality $\operatorname{lct}(I)\ge1/\operatorname{ord}(I)$ on a smooth variety gives the klt assertion needed in [adjoint.md](adjoint.md).
