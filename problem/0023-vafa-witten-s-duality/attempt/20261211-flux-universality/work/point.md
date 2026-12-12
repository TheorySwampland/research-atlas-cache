# Fixed-point Hecke relation and exceptional moments in arbitrary rank

Research note for atlas-23, 2026-12-11 (Pacific time). New paper argument awaiting independent review. This develops the primary insertions in [the point-modification reduction](twisted.md) and identifies an additional fundamental-class term which contributes even on K3. It does not evaluate all higher-rank Vafa–Witten coefficients.

| Equation | Result and boundary |
| --- | --- |
| (1)–(8) | Algebraic exceptional moments at minimal twisted rank and for ordinary slope-coprime charges. Independent of any gauge comparison. |
| (9)–(10) | Stabilized gauge comparison of all point and surface insertions through rank $r$, with large-charge and cut-down requirements proved below. |
| (11)–(12) | Direct gauge comparison at rank three, using the cited sphere identities. No evaluation theorem in general type is assumed. |
| (13)–(19) | A formal deformation by fundamental insertions and an explicit exceptional multiplier through weight $<2r$. The gauge realization has the additional bound (18). |
| Final calculation | At rank three on a slope-coprime K3 with $d=4$, the mixed integral of $\mu_3(1)$ and $\mu_3(\mathrm{pt})$ is $-2$. |

## Scope and result

Use the notation and conventions of [the point-modification note](twisted.md), in particular its two derived presentations of the incidence of a point quotient. For the blowup argument assume a nonzero Brauer class of index $r$ and twisted sheaves of that minimal rank. This includes every nonalgebraic flux in the problem. A fixed additional determinant on the chosen gerbe is allowed. Characters of the universal sheaf for the insertions are always centered by removing the first Chern class. The fixed-point relation also applies directly to ordinary slope-coprime classes. The section on the ordinary comparison below explains the polarization choice that extends the blowup applications to them.

Let $p:Y\to X$ be a point blowup with center $x$ and exceptional curve $C$. Denote by $D_{X,\xi}(z)$ the virtual integral of a monomial $z$ at its matching charge. Its factors may be any of

$$
\mu_i(\beta)=(\pi_M)_*\big(c_i(U)\pi_X^*\beta\big),
\qquad \deg\beta>0.
$$

All classes are rational and $U$ is the determinant-normalized universal sheaf. In the setting $H_1(X,\mathbb Z)=0$ the positive-degree classes used here are surface and point classes. The restriction on $\beta$ is essential. For example $\mu_3(1)$ need not be unchanged by a point modification. Write $C$ in an insertion for $\mu_2(C)$, and use the pullbacks of the classes of $z$ on $Y$. Put $0\le k<r$, $\tau_k=k(r-k)$, and write $f^\lambda$ for the number of standard Young tableaux of shape $\lambda$, with $f^\varnothing=1$.

**Exceptional moment formula.** Suppose $z$ has degree $d_n=2r\kappa_n-(r^2-1)\chi(\mathcal O_X)$, with $\kappa_n=n-(r-1)\xi^2/(2r)$. Then
$$
\begin{aligned}
D_{Y,p^*\xi+kC}(z\,C^{\tau_k})
   &=(-1)^{\tau_k} f^{(k^{r-k})} D_{X,\xi}(z),\\
D_{Y,p^*\xi}(z\,C^{2r})
   &=-\binom{2r-2}{r-1}D_{X,\xi}(z).
\end{aligned}
\tag{1}
$$
For arbitrary $z$ the pushforward of the exceptional moment to the integrated functional vanishes below $\tau_k$ and, for $k=0$, at positive powers below $2r$. The notation $(k^{r-k})$ means a rectangle of height $r-k$ and width $k$. The two multipliers at $k=1$ and at $2r$ give $-1,-2$ in rank two, independently of the even-moment minor calculation in (9) of [the rank-two note](twisted.md). At rank three they give $+1,-6$.

## Fixed-point algebra

Define $u_i=c_i(U|_x)$, $u_0=1$, $u_1=0$, and $c(t)=\sum_{i\ge0}u_i t^i$. Use a formal variable $Q$ for the integral charge label. Work in the polynomial algebra over $\mathbb Q[Q,Q^{-1}]$ modulo the annihilator of the functional
$$
\mathcal L(P)=\sum_n Q^n \int_{[M_n]^{\rm vir}} z\,P(u_2,u_3,\ldots)
$$
under all polynomial multipliers. This is finite on each polynomial by grading. The Hecke identity with the moving point fixed by its point class gives, for $i\ge r+1$,
$$
u_i=(-1)^{r-1}Q[t^{i-2r}]\frac1{c(t)}.
$$
Indeed the lines presentation supplies the power $h^{i-r-1}$ and the quotient push takes $[t^{i-2r}]1/c(-t)$. Restriction to the fixed point gives $h=-\ell$. The two signs multiply to $(-1)^{r-1}$. All other $u_a$ are unchanged by the zero self-intersection of a fixed point. Every positive-degree $\beta$ restricts to zero there, so the graph correction in any other insertion is also zero. In particular no bound $i\le r$ is required in this substitution.

Put
$$
\alpha=(-1)^r Q,\qquad
P(x')=(x')^r+u_2(x')^{r-2}+\cdots+u_r.
$$
Then
$$
c(t)=t^r P(t^{-1})-\frac{\alpha t^{2r}}{c(t)}.
\tag{2}
$$
This relation is for integrals. It need not hold in the cohomology of the compactified moduli. Let $b_s=[t^s]1/c(t)$ with $b_s=0$ for $s<0$. Define a moment functional by $\mathfrak m((x')^d)=b_{d-r+1}$ for $d\ge0$. Its generating resolvent is
$$
B(v)=\mathfrak m\!\left((v-x')^{-1}\right)
=\frac{v^{-r}}{c(v^{-1})}
=\frac1{P(v)-\alpha B(v)}.
\tag{3}
$$

## Orthogonal blocks

Let $\mathfrak a$ be the one-variable moment functional in $y$ for the Jacobi matrix $J e_i=e_{i+1}+\alpha e_{i-1}$ on $i\ge0$, $e_{-1}=0$, with orthogonal basis of squared norms $\alpha^i$. Thus $\mathfrak a(y^n)=(J^n e_0,e_0)$. The monic polynomials $R_0=1$, $R_1=y$, $R_{i+1}=yR_i-\alpha R_{i-1}$ are orthogonal with squared norms $\alpha^i$. Decomposition of a return path at its first return gives the resolvent of $\mathfrak a$ as $G(v)=1/(v-\alpha G(v))$. By (3), $B(v)=G(P(v))$. Therefore
$$
\mathfrak m(f)=\mathfrak a\!\left([v^{-1}]\frac{f(v)}{P(v)-y}\right).
\tag{4}
$$
All Laurent expansions here are at infinity. The inner expression is the coefficient of $v^{r-1}$ in the remainder modulo $P(v)-y$. In particular
$$
G_{ab}=[v^{-1}]\frac{v^{a+b}}{P(v)-y}
\quad (0\le a,b<r)
$$
is independent of $y$, since $a+b\le2r-2$. It is zero for $a+b<r-1$ and one for $a+b=r-1$. The monic basis
$$
p_{ri+a}(v)=v^a R_i(P(v)),\qquad 0\le a<r,
$$
has pairings
$$
\mathfrak m(p_{ri+a}p_{rl+b})=\delta_{il}\alpha^i G_{ab}.
\tag{5}
$$
Thus the full Gram matrix splits into size-$r$ blocks whose determinants are $(-1)^{\binom r2}\alpha^{ri}$.

## Grassmannian and the first moment

Take a fixed charge with exceptional determinant coefficient $k$. Write its character before determinant removal as $p^*v_n+k\operatorname{ch} S$, with $S=\mathcal O_C(-1)$ in a splitting over the completed center. Its virtual dimension is $d_n+\tau_k$. For $m\gg0$ put $j=rm-k$. As in the derived Grassmannian argument of [the rank-two note](twisted.md), every such sheaf $E$ is obtained from
$$
0\longrightarrow S\otimes V\longrightarrow p^*F\longrightarrow E(-mC)\longrightarrow0,
\qquad \operatorname{rk}V=j.
$$
Here $F$ has charge $n+L$ where $L=rm(m+1)/2-mk$. To check the extension to general rank, the kernel classification uses only $Rp_*S=0$ and $R\operatorname{Hom}(S,S)=\mathbb C$. The converse estimate for torsion of generic length $a>0$ on $C$ now reads
$$
0\le \Delta(E/T)\le\Delta(E)-a^2-(2rm+r-2k)a,\qquad
\Delta=c_1^2-2r\operatorname{ch}_2.
$$
Here nonnegativity follows from the twisted Bogomolov inequality at minimal rank, or directly from the projectively ASD connection on the stable double dual. This proves the converse at large $m$. The positive rank is minimal, so both $F$ and the torsion-free $E$ are always stable. All properness statements follow on changing the determinant gerbe by the corresponding root, which preserves the Brauer index. The change of flux is fixed by the centered-character convention, equivalently by $\operatorname{ch}^\xi=e^{\xi/r}\operatorname{ch}^{\rm tw}$. A line with determinant class $kC$ adds $kC$ to the total lift. The class $\Delta$ is preserved by arbitrary rational line twists.

As before the derived relative space over $F$ is the zero scheme of $V\to B_0$ on $\operatorname{Gr}(j,A_0)$ for $[A_0\to B_0]=Li_x^*F$. The relative virtual dimension is $-j(r+j)$. One checks $2rL-\tau_k=j(r+j)$, and the maps of derived moduli give the compatible virtual pullback. The insertion $\mu_2(C)$ is $-c_1(V)$ since the $C$-part in the parameter-dependent second character of $E(-mC)$ is $-C c_1(V)$. Every insertion in $z$ agrees with the insertion of $F$ since every difference in the character is supported over the center and the pulled-back $\beta$ restricts there to zero.

By the same flag push as in (9) of [the rank-two note](twisted.md), the Schur polynomial $s_\lambda(V^\vee)$ pushes to
$$
D_{j,\lambda}=\det\left(u_{r+j+\lambda_i-i+l}\right)_{1\le i,l\le j}
=(-\alpha)^j\det\left(\mathfrak m(v^{j-i+\lambda_i+l-1})\right)_{1\le i,l\le j}.
\tag{6}
$$
The last equality holds in the integrated functional by (2), since every Chern index is at least $r+1$. In the following $j=ra+b$ with $0\le b<r$. The column degrees are $0,\ldots,j-1$. Change the columns to the monic basis of (5). The nonzero row minors in that basis must contain all first $a$ blocks and exactly the last $b$ indices of block $a$, since the first $b$ columns of $G$ are supported in its last $b$ rows and have an invertible antitriangular minor there. The increase in the sum of row degrees above $0+\cdots+(j-1)$ needed for this is $b(r-b)=\tau_k$. Changing a row monomial to this basis only decreases its degree. Thus every $\lambda$ of size smaller than $\tau_k$ contributes zero. At equality the sole possibility is $\lambda=(k^b)$ if $b>0$, or $\varnothing$ otherwise.

The rows in (6) are decreasing. Reversing them and taking the block determinants gives, with $H=r\binom a2+ab$,
$$
D_{j,(k^b)}
=(-\alpha)^j(-1)^{\binom j2+a\binom r2+\binom b2}\alpha^{H}
=(-1)^{\tau_k}Q^{L}.
\tag{7}
$$
Indeed $j+H=L$, $\binom j2-a\binom r2-\binom b2=rH$ and $(r-1)j\equiv\tau_k\bmod2$. Expanding the $\tau_k$th power of $\sum h_i$ for the roots $h_i$ of $V^\vee$ by Pieri gives multiplicity $f^{(k^b)}$. Extracting $[Q^{n+L}]$ proves the first formula of (1). For $k=0$, $b=0$ and this gives the order-zero identity.

## The first positive moment in the zero exceptional sector

Now $j=rm$. The ratio $D_{j,\lambda}/D_{j,\varnothing}$ is a polynomial in $\alpha,u_2,\ldots,u_r$, homogeneous of weight $|\lambda|$ with respective weights $2r,2,\ldots,r$. Indeed by (5) the ratio is the determinant of the projections of $v^{j-i+\lambda_i}$ onto the first $j$ monic polynomials, with decreasing row and basis order. Projection means simply discarding terms of basis index $\ge j$. These monic basis changes are polynomial and homogeneous, assigning weight one to $v$.

At $\alpha=0$, projection is reduction modulo $P(v)^m$ since $p_{rl+a}(v)=v^a P(v)^l$. For any monic polynomial of degree $j$ with distinct roots, the determinant of such remainders divided by the base alternant equals the corresponding Schur polynomial of the roots, by evaluation at the roots. This polynomial identity extends to repeated roots. Hence the $\alpha=0$ specialization of
$$
M_d=\sum_{|\lambda|=d,\ \ell(\lambda)\le j} f^\lambda
\frac{D_{j,\lambda}}{D_{j,\varnothing}}
$$
is the $d$th power of the sum of roots of $P(v)^m$, which is zero for $d>0$. Since the weight of $\alpha$ is $2r$, $M_d=0$ for $0<d<2r$ and $M_{2r}$ is a constant times $\alpha$. We may set $u_2=\cdots=u_r=0$ to find that constant. These manipulations are polynomial identities with free variables before evaluating in the functional, so no specialization of the geometric moduli is required.

Choose $m\ge2$. The monic polynomial $p_n$ at $u_i=0$ for $n\ge j$ starts with $v^n-(\lfloor n/r\rfloor-1)\alpha v^{n-2r}$ and the rest has order at least two in $\alpha$. In the determinant for $|\lambda|=2r$, only the hooks $\lambda=(s+1,1^{2r-s-1})$, $0\le s\le2r-1$, contribute linearly. Indeed one row degree $j+s$ must drop by $2r$ to fill the unique hole in $\{0,\ldots,j-1\}$. All other degrees must already be present. Returning the changed row to its place requires $2r-s-1$ interchanges. Thus
$$
\begin{aligned}
M_{2r}
&=\alpha\sum_{s=0}^{2r-1}(-1)^{2r-s-1}\binom{2r-1}{s}
\left(m-1+\left\lfloor\frac{s}{r}\right\rfloor\right)\\
&=(-1)^{r-1}\alpha\binom{2r-2}{r-1}
=-Q\binom{2r-2}{r-1}.
\end{aligned}
$$
The second equality follows by the alternating partial binomial sum. Since $D_{j,\varnothing}=Q^{rm(m+1)/2}$, extracting the charge coefficient for $p^*v_{n+1}$ proves the second formula of (1).

This argument uses a large $m$ only for the chosen charge upstairs. Formula (2) uses all downstairs charges in the recursion, without asking that one twist present all upstairs charges. It does not impose a convergence assumption on any of the generating series.

## Encoding every point insertion by exceptional powers

For $k=1$, $0\le i<2r$, and $z$ any of the allowed monomials, the following more general identity holds:
$$
D_{Y,p^*\xi+C}(z\,C^{r-1+i})
=(-1)^{r-1+i}D_{X,\xi}\!\left(z\,[t^i]\frac{1}{1+u_2t^2+\cdots+u_r t^r}\right).
\tag{8}
$$
Here $u_i=\mu_i(\mathrm{pt})$. Both sides use the corresponding charge congruences. The index $n$ downstairs is selected by $\deg z+i=d_n$. If no such index exists, both sides vanish. For $2\le i\le r$ the coefficient on the right is $-u_i$ plus a polynomial in strictly lower indices. Consequently every polynomial in point insertions up to rank $r$ can be written using just the coefficients in (8). Higher point indices can first be removed by (2) with charge shifts.

To prove (8) use $j=rm-1$ in (6). By the row-support calculation for (7), the only possible size-$j$ row index set in the monic basis (5) consists of $0,\ldots,rm-1$ with $r(m-1)$ omitted. Thus after division by the nonzero rectangular value $(-1)^{r-1}Q^L$ the determinant is again a polynomial in the coefficients, homogeneous of weight $|\lambda|-(r-1)$. It is the determinant of the corresponding coordinate projection onto this row set. For $|\lambda|=r-1+i$ with $i<2r$ it is independent of $\alpha$.

At $\alpha=0$, the row projection amounts to reduction modulo $P^m$ followed by omission of the coordinate of $P^{m-1}$. Equivalently append a last row $P^{m-1}$ to both numerator and denominator determinants before taking the ratio, the denominator having shape $(1^{r-1})$. For a computation with distinct roots, temporarily replace $P^m$ by $W=\prod_{a=1}^m(P-t_a)$ and replace the appended row by $J_0=\prod_{a=1}^{m-1}(P-t_a)$. Evaluate all remainder rows at the roots of $W$. The determinant ratio is unchanged by this change of basis. Expand along the last row and use the alternant formula and Pieri on the remaining $rm-1$ roots. Apart from a common sign and Vandermonde, the sum over shapes with their multiplicities at degree $d$ is
$$
\sum_{W(s)=0}\frac{J_0(s)}{W'(s)}
\left(\sum_{W(t)=0,\ t\ne s}t\right)^d
=\sum_{P(s)=t_m}\frac{(-s)^d}{P'(s)}.
$$
The total root sum is zero. The denominator of the ratio has the same expression at $d=r-1$ because all smaller shapes at this size other than the column give zero in the appended determinant. More explicitly a noncolumn shape of size $r-1$ has its row set containing all degrees $0,\ldots,r(m-1)$, so appending $J_0$ gives dependent rows. At $d=r-1$ the sum is $(-1)^{r-1}$, and at $d=r-1+i$ it is $(-1)^d[v^{-1}]\,v^d/(P(v)-t_m)$. The denominator therefore stays nonzero on confluence in the remainder basis. Taking every $t_a\to0$ gives (8) after the factor $(-1)^{r-1}Q^L$ from (7) and charge extraction.

This proof implicitly uses the identity that at $\alpha=0$ the coordinates in the omitted-row projection are recovered by appending $P^{m-1}$ in the full remainder space. For the temporary deformation the determinant ratio is formed directly in the monomial remainder basis. The deformation retains its limit since reduction by a monic polynomial and the appended row depend polynomially on the coefficients.

## Gauge comparison for primary insertions

Here is an application of (1) and (8) in every prime rank. It gives a gauge-theoretic expression for primary integrals including the point insertions of all $c_i$. It is not a higher-rank Seiberg–Witten formula.

Let $X$ and $\xi$ be as in the nonalgebraic case, and let $z$ be a monomial in $\mu_2(L)$ and $\mu_2(\mathrm{pt})$. Write $X_N$ for the blowup of $X$ at $N$ distinct points with exceptional curves $C_j$, and $\xi_N$ for the pulled-back lift. Put $A_r=\binom{2r-2}{r-1}$. Let $q^{\xi_N}_r(X_N)$ be the smooth polynomial invariant of [Kronheimer, §7(iii), Proposition 43](https://arxiv.org/abs/math/0407518), in the Kähler homology orientation. Assume $r$ prime and $w\ne0$ nonalgebraic. A nonzero residue on our unimodular lattice at a prime has some pairing nonzero modulo $r$, giving exactly the required coprimality of the **smooth** lift. The pairing class need not have type $(1,1)$. Then for each $z$ and all sufficiently large $N$,
$$
D_{X,\xi}(z)=
\frac{(-1)^{(r-1)(\xi^2+K_X\xi)/2}}{(-A_r)^N}
\,q^{\xi_N}_r(X_N)\!\left(z\prod_{j=1}^N C_j^{2r}\right).
\tag{9}
$$
The same formula can be used after (8), first adding one distinct exceptional curve for each factor required there. Those added curves carry coefficient one in the lift. Keep them fixed while adding the $N$ zero-coefficient blowups of (9). This reduces the terminal integrals of $\mu_2(L)$ and arbitrary point insertions to the stated smooth polynomial invariants. No smooth higher-rank blowup identity is assumed in (9).

### Uniform dimension estimate

We detail the differences from [the rank-two comparison](twisted.md). Write the charge as $\kappa$ and $d(\kappa)=2r\kappa-(r^2-1)\chi(\mathcal O_X)$. On a fixed base with a fixed gerbe and determinant, [Lieblich, Propositions 3.2.4.6–7](https://arxiv.org/abs/math/0411337) give a threshold $\kappa_0$ for zero excess and a strictly smaller irregular locus. Let $B\ge0$ be an integral bound for excess at smaller charges. It exists because $\kappa$ is nonnegative in one translate of $\mathbb Z$. Any coefficient-one blowups in (8) are included in this fixed base.

The same local quotient and thickening argument as for (10) of [the rank-two comparison](twisted.md) bounds the dimension of a defect-$a$ stratum over the bundle downstairs by $(2r-1)a$, including the locations of ordinary defects. At an ordinary point of length $l$, the punctual bound is $rl-1$ and adding its location gives $rl+1\le(2r-1)l$. At a blowup center of defect $l$ the splitting tuple of [Nakajima–Yoshioka, Theorem 3.14](https://arxiv.org/abs/math/0311058) has $\sum s_i=0$ and $\sum s_i^2\le2l$. Its dimension contribution is bounded by
$$
rl+\tfrac12\sum_{i<j}(s_i-s_j)
\le rl+\tfrac{r-1}2\sum |s_i|
\le (2r-1)l.
$$
Here $\sum_{i<j}(s_i-s_j)^2=r\sum s_i^2$ cancels the quadratic part of the charge. Thus the total dimension is at most $d(\kappa)+B-a$ and the complement of the regular bundle locus has dimension $<d(\kappa)$ for $\kappa\ge\kappa_0+B$. The same two-range argument shows that the bundle locus at $\kappa-j$ has dimension $<d(\kappa)-2j$ for all $j\ge1$ once $\kappa\ge\kappa_0+2B$. In fact if $(2r-2)j>B$ the general bound suffices and otherwise $\kappa-j\ge\kappa_0+B$. In (9) the charge is $\kappa_n+N$, so this threshold is reached.

### Local restriction and cut-down

Use the nonalgebraic case of the [Kähler comparison in the rank-two note](twisted.md) with $\mu_r$ in place of $\mu_2$. A stable twisted bundle is projectively ASD. Conversely the local $SU(r)$ lifts and the fixed $r$th part of the determinant connection reconstruct a twisted bundle from any such ASD connection. There are no unperturbed reducibles for this Kähler metric at any charge, since a parallel splitting would give a smaller positive rank twisted holomorphic subbundle. Flat irreducibles cause no exception to the following argument. For the restriction neighborhoods of surface representatives and points attach handles along loops surjecting onto $\pi_1(X_N)$, as in [Kronheimer, §7(i)–(iii)](https://arxiv.org/abs/math/0407518). The loop and handle sites can be chosen disjoint from all other supports by general position. Restrictions of each irreducible ASD connection to these neighborhoods remain irreducible, including flat ones by surjectivity on $\pi_1$.

Use the determinant-one gauge quotient on the neighborhoods. To identify the restriction of the algebraic family with this quotient one can first remove the topological twisting by a fixed smooth line on the gerbe. Such a weight-one line exists since $H^3(X_N,\mathbb Z)=0$. One way to see this is to choose local smooth scalar lifts of the cocycle by the smooth exponential sequence. Their $r$th powers form an ordinary line, and the possible choices differ by $r$ times a line class on the base. Fix the choice giving total lift $\xi_N$, which is possible by the normalization of the projective obstruction class. After this operation the determinant is fixed topologically. Local oriented family charts on each neighborhood map to the determinant-one quotient and agree on overlaps. The continuous-dependence proof by holomorphic generators in [the rank-two note](twisted.md) works with the local inverse $r$th root of the determinant. Uniqueness of the comparison lifts uses $H^1(-,\mu_r)=0$ on the punctured global surface, and the limiting nonzero map is an isomorphism because the geometric rank is minimal and determinants agree. This establishes continuity on every neighborhood free from algebraic defects. The universal class there satisfies
$$
-\frac{1}{2r}p_1(\mathfrak{su}(E))
=c_2(E)-\frac{r-1}{2r}c_1(E)^2=\mu_2\text{ before taking the slant}.
$$
It thus agrees with the normalization in Kronheimer (23).

Use small generic holonomy perturbations, since in higher rank generic metrics alone need not give regularity. [Kronheimer, Proposition 11, Corollary 14, Proposition 15 and Lemma 36](https://arxiv.org/abs/math/0407518) give compactness, regularity, absence of reducibles and irreducibility on the chosen neighborhoods for a sequence of perturbations tending to zero. The same compactness for varying perturbations tending to zero is used in the proof of his Proposition 15. Use the sections of his Lemmas 37 and 40, continuous in $L^p_1$, and choose them simultaneously transverse to the unperturbed Kähler bundle strata and the countably many perturbed moduli. The support argument for (11) in [the rank-two note](twisted.md) now applies. Each bubble or algebraic defect can lose at most four real degrees, while the lower moduli have dimension strictly below what the remaining insertions require. Thus the weighted intersection on the sheaf moduli lies on regular bundles. For the perturbation comparison every converging sequence of solutions of the cut-down equations has no bubbles and limits to one of these regular bundles. Without bubbling, global $L^p_1$ convergence in gauges upgrades on the Coulomb slice by elliptic bootstrapping, using the bounded-derivative perturbations of Kronheimer §3 and choosing even $p>4$. Hence the implicit-function continuations are the only nearby solutions. The orientation comparison is [Kronheimer, Proposition 17](https://arxiv.org/abs/math/0407518), giving precisely the sign in (9) since the exceptional coefficients of $\xi_N$ vanish. Finally apply the second part of (1) repeatedly to the algebraic side. This proves (9).

Formula (9) is a stabilization identity. Even if the gauge invariant on the right is computable in a particular family, the additional surface insertions $\mu_i(L)$ for $i>2$ and fundamental-class insertions $\mu_i(1)$ for $i>2$ still require treatment to recover the general Euler integral. The rank-two case has neither extra type of positive-degree terminal input.

## Surface insertions and the cubic case

The positive-degree slants in fact admit a stronger comparison than (9). Here it is important to use the full higher-rank Donaldson polynomial, with all $r-1$ types of surface and point insertions. Use the convention of [Daemi–Xie, §2.1, especially (2.4)–(2.8)](https://arxiv.org/abs/1701.00571), writing $\mathcal D^r_{Y,w}$ for their polynomial invariant with the smooth lift Poincaré dual to the $2$-cycle $w$. If $z=\prod_j\mu_{i_j}(\beta_j)$, set
$$
z^\natural=\prod_j(-1)^{i_j}\operatorname{PD}(\beta_j)_{(i_j)} .
$$
The generator with label $(i)$ in that paper is defined with $(-1)^i$ times the $i$th Chern slant, accounting for this sign. The rational Chern class on the projective bundle is the one obtained via $BSU(r)\to BPU(r)$, agreeing with the determinant-normalized class here. Assume every $2\le i_j\le r$ and every $\beta_j$ has positive degree. With the same notation and range of nonalgebraic fluxes as in (9), the stabilized comparison is
$$
D_{X,\xi}(z)=
\frac{(-1)^{(r-1)(\xi^2+K_X\xi)/2}}{(-A_r)^N}
\,\mathcal D^r_{X_N,\operatorname{PD}(\xi_N)}
\left(z^\natural\prod_{l=1}^N (C_l)_{(2)}^{2r}\right).
\tag{10}
$$

The proof is that of (9) with the following adjustments.

* Apply the reduction to (2.7) in [Daemi–Xie, §2.1](https://arxiv.org/abs/1701.00571) to both sides before choosing representatives. On the sheaf side take the **derived** $r$th tensor power of the centered universal complex. Its weight is zero on both gerbes and on the bundle locus it is the vector bundle associated to the $r$th tensor power of the defining representation of $SU(r)$. Its Chern classes generate the centered universal Chern classes rationally since its character is the $r$th power of the centered character, whose constant term is $r$. Expand each $c_i$ into a polynomial in these bundle classes of weight $i$. The slant of each monomial with a point is the product of point slants. The slant with a surface is the sum where one factor takes the surface slant and every other factor the point slant, by Künneth and $H^1(X,\mathbb Q)=0$. This rule also holds after restriction to a closed representative surface on the gauge side, by the universal Künneth decomposition on the global configuration space. Thus one may use the separated supports of the definition in (2.7) for the resulting monomials, with no assumption about moving coincident supports on a noncompact moduli space. For each resulting surface insertion over $\Sigma$ use one extra compact variable in $\Sigma$ on the cut-down. For each point insertion use a separate point. On the open set of sheaves locally free in the neighborhood of an insertion, the relevant actual bundle is pulled back from that restriction space as in (9). For its $c_i$ in rank $R$, use $R-i+1$ columns failing to be independent. The top stratum has real codimension $2i$ and deeper strata have strictly larger even codimension. The sections can be chosen transverse on all smooth strata involved. For compatibility with perturbed Uhlenbeck convergence one takes the local bundle on the $L^p_1$ quotient with $p>4$ even, as in [Kronheimer, §7](https://arxiv.org/abs/math/0407518). The universal bundle is continuous there and smooth in higher Sobolev charts. Local sections spanning its fibers can be chosen using the local Coulomb slices and cutoff functions of $L^p_1$ norms. Independent variations of the columns give the required transversality, as in his Lemma 40.
* The sheaf-side relative-lift argument for (11) of [the rank-two note](twisted.md) now takes place on the product of the moduli with the representative surfaces. Each insertion on this product is an actual evaluation class at its marked coordinate. Over the complement of the bad support it has the usual localized lift supported on the chosen degeneracy locus. The same exact-sequence argument extends the lift with support enlarged by the bad set. Integration over the surface variables gives the required slants. The orientations of the marked variables are precisely those of their surface representatives.
* When dropping a condition for a bubble, also forget its marked coordinate. Thus the degree lost is **net** real degree $2i-2$ for a surface and $2i$ for a point, not $2i$ plus the dimension of the surface. At most two surface neighborhoods meet at any point, and the point neighborhoods are disjoint from all others. The loss per defect is therefore bounded by $\max(4r-4,2r)=4r-4$. At the Kähler metric the necessary strict inequality on bundle loci is now
  $$
  \dim_\mathbb C M^{\rm lf}(\kappa-j)<d(\kappa)-(2r-2)j,\qquad j\ge1 .
  $$
  With the constants above this holds for $\kappa\ge\kappa_0+2B$. For $2j>B$ use $d(\kappa)-2rj+B$, and for $2j\le B$ use the zero-excess bound at $\kappa-j$. For perturbed regular metrics the expected dimension drops by $4rj$ in real degrees. Consequently the argument excluding algebraic defects and bubbles goes through, including the small-perturbation limit. This proves (10) using (1).

In rank three the stabilization factor on the gauge side can be removed by the published negative-sphere and blowup identities. More precisely, using [Daemi–Xie, §2.4 (C1) and Proposition 2.22, pp. 71–72](https://msp.org/gt/2020/24-1/gt-v24-n1-p02-s.pdf),
$$
\mathcal D^3_{\widehat X,w}(E_{(2)}^6 Z)
=-6\mathcal D^3_{X,w}(Z)
\tag{11}
$$
for every product $Z$ of their classes pulled back from $X$, with the indicated exceptional coefficient zero in the lift. Here is a derivation to avoid assuming simple type. On the two-point blowup take the two exceptional spheres $E,F$, with $E-F$ represented by an embedded sphere of square $-2$ by tubing disjoint oppositely oriented representatives. Write $E,F$ for their $(2)$ insertions in this calculation. The pullbacks of $w$ and of all original surface classes are orthogonal to $E-F$, as is $E+F$. Relation (C1) yields
$$
\mathcal D^3_{X_2,w}\!\left((E-F)^2(E+F)^j Z\right)
=-2\,\mathcal D^3_{X_2,w+E-F}\!\left((E+F)^j Z\right).
$$
For $j=1$ the right side vanishes since each of the two shifted exceptional coefficients needs at least two insertions. The same minimum for a negative coefficient follows by charge conjugation (2.10). On the left the mixed terms vanish by Proposition 2.22 with zero coefficient, which also removes any unused exceptional sphere. Thus the cubic exceptional moment at zero coefficient vanishes in general. For $j=4$, the left side is twice the sixth moment, since the other terms have a factor of order one, two or three on one of the two zero-coefficient exceptional spheres. The right side is $-2\binom42\mathcal D^3_{X,w}(Z)$ by the order-two shifted moment on both spheres, again using charge conjugation twice for the negative coefficient. This proves (11). The calculation uses only the order-zero, one and two values in Proposition 2.22.

Since $A_3=6$ and the orientation in odd rank is unchanged, applying (11) repeatedly in (10) gives
$$
\boxed{\displaystyle
D_{X,\xi}(z)=
\mathcal D^3_{X,\operatorname{PD}(\xi)}(z^\natural)
\quad\text{for }r=3,\quad 2\le i_j\le3,\quad\deg\beta_j>0.}
\tag{12}
$$
This uses the cited gauge sphere identities as inputs. It does not assume any conjectural identification of the gauge invariants with Seiberg–Witten invariants. For example the right side on $E(n)$ is constrained by [Daemi–Xie, Theorem 2](https://arxiv.org/abs/1701.00571). The space of terminal inputs in rank three has one additional positive-degree generator, $\mu_3(1)$, of complex degree one. Arbitrary powers of it are outside (12). The restriction on $\beta$ prevents silently extending the polynomial to slants with the fundamental class of the four-manifold.

## Ordinary slope-coprime comparison

For clarity, all of (1), (8), (9), (10) and (12) extend to an **ordinary** sheaf moduli problem with $\gcd(r,\xi H)=1$ for the determinant and polarization in question. When a blowup is used for this comparison, choose its polarization sufficiently close to the pullback at the charges being computed, and again with coprime determinant degree. Here are the extra arguments.

* For any fixed rank and charge on the blowup, slope stability with respect to $p^*H$ for a torsion-free sheaf is equivalent to slope stability of the pushforward or its double dual with respect to $H$. This follows by matching subsheaves on the complement of the exceptional locus, saturating in the sheaf on either side. The exceptional correction has zero pairing with the pullback, and point defects downstairs do not alter the first Chern classes. There is a uniform positive gap at the nef endpoint of at least $1/(ar)$ for the absolute slope difference of a subsheaf of rank $a$, $0<a<r$. The same holds after twisting by any exceptional divisor.
* The nef-stable sheaf remains stable for some nearby ample class individually, since slopes of its subsheaves with respect to a fixed ample class are bounded above and the gap at the endpoint is positive. Hence its discriminant is nonnegative. Uniformity for a fixed total class follows from the actual wall calculation. Write $H_t=p^*H-tC$ with $0<t\ll1$. At a wall where a sheaf is strictly slope-semistable, choose a saturated factor $A$ of the same slope and rank $a$, with semistable quotient of rank $b=r-a$. Put $D_0=c_1(A)/a-c_1(E)/r$. By the discriminant identity for an extension and the Bogomolov inequalities of the two factors,
  $$
  D_0^2\ge-\frac{b}{ar^2}\Delta(E).
  $$
  On the other hand $D_0 p^*H=tD_0C$ and hence $D_0^2\le-(1-t^2/H^2)(D_0C)^2$ by Hodge index downstairs. Thus $|D_0C|$ is bounded uniformly for $t$ small, contradicting $|D_0p^*H|\ge1/(ar)$ if $t$ is sufficiently small. Any change of slope stability from either stable endpoint forces such an actual wall. Indeed a destabilizing inequality at the nef endpoint is strict, hence persists at some ample class. On a compact segment of ample rational endpoint classes the first wall for the fixed sheaf is attained, since slopes of subsheaves are bounded above at both endpoints and have bounded denominators, leaving finitely many potentially destabilizing pairs of slopes. The same reasoning works with $H_t=p^*H-t\sum a_i C_i$ for disjoint centers, provided $t^2\sum a_i^2$ is sufficiently small. In that case use Cauchy–Schwarz on the exceptional components.
* For one blowup one may take $M p^*H-rC$, $M\equiv1\bmod r$, $M\gg0$, to ensure coprimality even for shifted exceptional determinant. Several such blowups can be taken successively, and the multiples enlarged to ensure the simultaneous smallness just proved. Only finitely many charge conditions need to be met for each fixed number of blowups, including all lower energies in the gauge calculation. No bound uniform in the number of blowups is being asserted for these polarizations.
* In the Grassmannian proof, $F=p_*E(-mC)$ is then slope-stable by the first two points. Conversely the torsion-free quotient of the reconstructed $E$ is stable at the nef endpoint because it agrees away from the exceptional curve with $F$. Its discriminant is nonnegative by the individual nearby-ampleness argument, before bounding the possible torsion. This yields the same estimate excluding torsion. The resulting $E$ is stable for the chosen nearby ample class by the **uniform** assertion at its fixed charge. The derived presentations therefore restrict to exactly the required opens and the projective calculations carry over.
* In the dimension bound, the double dual of the pushforward to the fixed base is stable by the uniform wall argument at every charge needed, so (10) of [the dimension calculation](twisted.md) and its higher-rank version apply with [O'Grady, Corollary B′, (0.2)–(0.4)](https://arxiv.org/abs/alg-geom/9404004) on the fixed base. Replace the polarization first by a sufficiently large multiple prime to $r$ to obtain the required base-point-freeness and linear system dimension without changing slope stability. This argument needs a separate ordinary input since Lieblich §3.2.4 is for optimal gerbes, a hypothesis satisfied on the genuinely twisted side. The selected Kähler metric excludes reducibles by the coprime pairing. A limiting nonzero map between ordinary bundles in the continuity proof is an isomorphism by stability of both sides at equal slope and fixed determinant.

In particular the normalized positive-degree terminal data in odd prime rank agree between a nonalgebraic flux and a slope-coprime algebraic lift on an orientation-preservingly diffeomorphic surface when the corresponding smooth lifts are identified. Use the same large $N$ in (10) for the two fixed problems, passing to the larger of their thresholds. At a prime the smooth pairing condition for the gauge theory follows from the nonzero residue. Smooth line twists retain the data by [Daemi–Xie (2.9)](https://arxiv.org/abs/1701.00571) in odd rank. A variant without any downstairs algebraic pairing condition is to compare after an additional blowup with coefficient one, computing the nonalgebraic data by the first formula of (1) with $k=1$ and the stable algebraic data on the blowup by choosing an ample polarization of coprime degree there. The latter statement does not identify a strictly semistable algebraic invariant downstairs.

## Sign caveat for the higher gauge literature

In the convention of [Daemi–Xie, published version, pp. 61 and 72](https://msp.org/gt/2020/24-1/gt-v24-n1-p02-s.pdf), their (2.5) places $(-1)^i$ before the projective Chern slant. The $i=5$ line for the shifted **power of the exceptional second-Chern insertion** in their Proposition 2.22 is written with $+a_3$. In our centered algebraic convention (8) at $r=3$, $i=3$ yields $+u_3$ for that fifth power, since $(-1)^5[t^3]/(1+u_2t^2+u_3t^3)=u_3$. If the associated projective bundles are identified via the defining representation as in (10), $a_3$ corresponds to $-u_3$. This suggests a sign issue or a further constraint on third-Chern point insertions. We do not use the order-five line, claim an erratum, or infer vanishing from this apparent discrepancy. All comparisons above use only the unaffected orders explicitly stated. In simple-type cases with vanishing third-Chern point insertion the distinction disappears.

## Fundamental class deformation

The fixed-point substitution can also keep track of the failure of the positive-degree condition. This gives a triangular method for a limited range of insertions with the fundamental class. It is distinct from the published polynomial invariant in (10).

Use
$$
I_d=(\pi_M)_*\operatorname{ch}_{d+2}(U),
\qquad 1\le d\le r-2,
\qquad
W(v)=\exp\left(-\sum_d T_d\,\frac{(-v)^d}{d!}\right).
$$
In particular $\mu_3(1)=2I_1$. The weighted order of a monomial $T^\nu$ is $h=\sum d\nu_d$. Weight the functional $\mathcal L$ by $\exp(\sum T_d I_d)$ and call it $\mathcal L_T$. The fixed-point substitution for a charge reduction sends $I_d$ to $I_d-\ell^d/d!$ by graph Riemann–Roch. Repeating the signs in (2) therefore gives
$$
u_i=-\alpha [t^{i-2r}]\frac{W(t^{-1})}{c(t)}
\qquad(i>r).
\tag{13}
$$
This is an identity modulo the multiplier annihilator of the weighted functional, with formal sources and all computations coefficientwise. At each source order all Laurent products have a finite negative tail. In the following calculation truncate at weighted order $h<r$. Then no term of $t^{2r}W(t^{-1})$ has exponent less than $r+1$, so for $B(v)=v^{-r}/c(v^{-1})$ one obtains
$$
B(v)=\frac{1}{P(v)-\alpha W(v)B(v)}.
\tag{14}
$$
For larger source order the low coefficients must be projected out in passing from (13) to a generating equation. Simply omitting that projection at all orders is not justified.

For exceptional coefficient zero take $j=rm$. The rows and columns in the determinant in (6) now use the functional
$$
f\longmapsto [v^{-1}]f(v) W(v)B(v)
$$
instead of $\mathfrak m$. Put $a(v)=\alpha W(v)$ and define $R_{-1}=0$, $R_0=1$, $R_{l+1}=P(v)R_l-a(v)R_{l-1}$. For column index $rl+b$, $0\le b<r$, use the new column polynomial $v^b R_l$ in place of $v^{rl+b}$. This change remains monic triangular because each replacement of two factors $P$ by $a$ loses $2r$ powers of $v$ and the retained source order is below $r$. Equation (14) gives by induction
$$
B R_l=R_{l-1}+a^l B^{l+1}.
$$
The polynomial term contributes no negative powers. Thus the column is divisible by $\alpha^l$, and upon division its evaluation on a row polynomial $f$ is
$$
[v^{-1}] f(v)v^b W(v)^{l+1} B(v)^{l+1}.
\tag{15}
$$
This proves divisibility of the entire push by $Q^{rm(m+1)/2}$ including the factor $(-\alpha)^j$ of (6). After removing this monomial the result is polynomial in the $u_i,Q$ coefficientwise. At $Q=0$ each normalized column kills the ideal $(P^m)$ by (15), because $l<m$. Thus, at $Q=0$, the push of any symmetric polynomial in the $h_i=c_1$ roots of $V^\vee$ is a common scalar times its value on the roots of $P^m$. This follows by expanding in Schur polynomials and taking the determinant in the remainder space as above, whether or not the scalar is invertible.

For the zero-coefficient blowup the character of the centered sheaf on the Grassmannian is
$$
e^{mC}\left(p^*\operatorname{ch}(U_F)-\operatorname{ch}(S)\operatorname{ch}(V)\right).
$$
Hence the transformation of the fundamental insertion is
$$
I_d^Y=I_d^X+
\left(m+\tfrac12\right)\operatorname{ch}_d(V)
-\tfrac12 m^2\operatorname{ch}_d(U_F|_x).
\tag{16}
$$
Here $\operatorname{ch}_d(V)=\sum_i(-h_i)^d/d!$. Indeed the only term involving the square of the exceptional class in the first product is $-\tfrac12m^2\operatorname{ch}_d(U_F|_x)$ after integration. The second follows from $\operatorname{ch}(S)=C-\mathrm{pt}/2$.

Insert $(\sum_i h_i)^{2r}$ and the exponential of the correction in (16) in the normalized push of (15). Its value at $Q=0$ vanishes, since the roots of $P^m$ sum to zero. Therefore the push is divisible by one additional $Q$. Give $u_i,Q,T_d$ weights $i,2r,-d$ respectively. The coefficient of $T^\nu$ after removing that additional $Q$ has weight $h$, by (13) or by the Grassmannian degree. Since $h<r$, it involves no further $Q$. Denote these polynomial coefficients by $\Theta_{m,\nu}(u)$ and the resulting series by $\Theta_m$. In particular
$$
\Theta_{m,0}=-A_r,\qquad [T_1]\Theta_m=0,
$$
by (1) and the absence of a weight-one generator. Taking the matching charge for each coefficient gives
$$
D_{Y,p^*\xi}\!\left(z\,C^{2r}\exp\sum T_d I_d^Y\right)=
D_{X,\xi}\!\left(z\,\Theta_m(T,u)\exp\sum T_d I_d^X\right)
\quad\bmod \{\text{source weight }\ge r\}.
\tag{17}
$$
As before $m$ is any sufficiently large integer for the finite list of charges being considered. The formula is triangular in the total fundamental insertion weight. In particular a single $\mu_3(1)$ passes through the exceptional $2r$th moment with the same multiplier $-A_r$. This conclusion requires the shifted substitution (13), not the claim that a point modification fixes $\mu_3(1)$.

### A limited gauge realization

Here is the range where the same local gauge argument yields a concrete reduction. Suppose $z$ uses point and surface slants of indices $2,\ldots,r$, and the fundamental insertions $I_d$ have total weight $h<r$. Let $L$ be the maximum of $2r$ and the sum of the two largest real degrees of surface insertions, allowing two additional degrees $2$ so as to cover the exceptional insertions. If
$$
L+2h<4r,
\tag{18}
$$
then at sufficiently high charge on the auxiliary blowups the algebraic integral with these fundamental insertions agrees, with the same orientation sign as before, with a smooth gauge cut-down. This cut-down is defined as follows. Keep the representatives of (10). For each $I_d$ use one extra compact variable ranging over the **whole four-manifold**, and impose the evaluation class of $\operatorname{ch}_{d+2}$ of the centered projective bundle there. This rational character is a polynomial in the Chern classes of the associated tensor-power bundle, so the same independent rank-drop representatives apply, now on the product with the entire surface. Use no extra sign on these character insertions. This construction is an extension under (18), not an insertion included by definition in Daemi–Xie.

Indeed a single algebraic defect or a bubble might lose **all** fundamental conditions, which is why (18) is needed. Their total net real cost after dropping their variables is $2h$. The other conditions lost at defect length $j$ have total real cost at most $jL$. The strict expected gap is $4rj-jL-2h>0$. At the unperturbed metric the lower strata have real dimension at most $2d(\kappa)-4rj+2B$. When $j(4r-L)>2B+2h$ this suffices. For the remaining finitely many $j$ enlarge the high-charge threshold to make the excess zero at $\kappa-j$, uniformly in the number of blowups by the preceding estimate. In the support proof, the bad subset for each whole-surface insertion is the full non-locally-free locus. The relative lift on its complement is obtained exactly as for a marked surface. For generic perturbations use the same transversality on products with the compact extra variables. Uhlenbeck limits with bubbles are excluded by the strict gap. This gives equality with the count for a generic sequence of perturbations near the chosen Kähler metric. The same strict inequality, in even real degrees, allows one extra real parameter for a generic cobordism of choices of sections or small perturbations. No independence theorem for unrestricted numbers of such insertions is assumed.

Consequently (17) also allows recovery at low charge under (18) by taking enough zero-coefficient blowups. In the iteration the leading term is $(-A_r)^N$ times the original input. All other terms have smaller $h$ and additional point insertions only. These preserve (18) and are recovered by induction on $h$. For each fixed $N$ all twists at each step are chosen on a finite list of terms. The threshold for the high-charge count is independent of $N$. In particular one fundamental insertion of type $\mu_3(1)$ is within this range for arbitrary other surface and point insertions. These extended smooth counts are not evaluated here. Higher powers not satisfying the bound remain open even at the level of this comparison.

## Closed form of the fundamental correction

In fact (17) admits an explicit multiplier independent of $m$. The formula extends algebraically to all source weights $h<2r$. It does not relax the support condition (18) for the gauge application.

Write $F(v)=\log W(v)=-\sum_d T_d(-v)^d/d!$ and initially take $P$ with distinct roots. Then the multiplier in (17) is
$$
\boxed{\displaystyle
\Theta(T,u)=(-1)^r\sum_{P(x)=P(y)=0}
\frac{(y-x)^{2r-2}}{P'(x)P'(y)}
\exp\!\left(\frac{F(x)+F(y)}2\right)
\quad\bmod \{\text{source weight }\ge2r\}.}
\tag{19}
$$
Each coefficient is polynomial by taking the two residues of the corresponding polynomial numerator divided by $P(v_1)P(v_2)$ at infinity in the coefficient convention $[v_1^{-1}v_2^{-1}]$. This prescribes the specialization at multiple roots.

### Projection and degree

To keep the additional orders, solve (13) with
$$
\widetilde P=P+\alpha[WB]_{\ge0},\qquad
B=(\widetilde P-\alpha WB)^{-1},
$$
where the bracket takes nonnegative powers of $v$. These equations simply prescribe the polynomial part of $1/B$ as $P$. They are unique as formal equations in the sources. At source order zero use the specified Laurent branch. At each higher order the unknown part on the right of (13) occurs through the source-constant term of $W$, hence recursively carries the factor $t^{2r}$ in $c(t)$. Under the truncation $h<2r$, the polynomial $\widetilde P-P$ has degree at most $r-1$ in $v$, since $B$ starts at $v^{-r}$. Use $\widetilde P$ in the recurrence for the columns $R_l$ above. The transformation remains monic triangular because $\deg_v W<2r$ at this truncation. Identity (15) still holds by the same recurrence. At $\alpha=0$ the polynomial part becomes $P$. Thus the divisibility and weight proof for (17) carries over, now using $h<2r$ to exclude any further $Q$. It suffices to compute the coefficient linear in $\alpha$ after removing the common power $Q^{rm(m+1)/2}$.

### Block calculation

Introduce $z'$ to record the exceptional moment by $\exp(z'\sum_i h_i)$. The non-scalar part of the correction in (16) gives a product of the same function of each $h_i$. It multiplies the moment measure by
$$
\exp\bigl(z'v-(m+\tfrac12)F(v)\bigr).
$$
Indeed a symmetric product of one-variable factors multiplies the determinant weight in each row by multilinearity and the alternant formula. The remaining scalar factor is $\exp(-\tfrac12 m^2\sum_d T_d\operatorname{ch}_d(U_F|_x))$.

Define $s_l(v)=z'v+(l-m+1/2)F(v)$ and use the matrices
$$
G_a(s)=\left([v^{-1}]\frac{v^{i+b}e^{s(v)}}{P(v)^a}\right)_{0\le i,b<r},
\qquad G=G_1(0).
$$
Take increasing row blocks $v^iP(v)^a$, $0\le a<m$, after accounting for the fixed row reversal. With the columns of (15), the normalized matrix at $\alpha=0$ is upper block triangular. Its $(a,l)$ block is $G_{l+1-a}(s_l)$, zero if $a>l$. For a monic polynomial, multiplication by $e^s$ in the remainder algebra modulo $P$ gives
$$
G_1(s)=G\,M_{e^s},\qquad \det G_1(s)/\det G
=\exp\sum_{P(x)=0} s(x).
$$
Thus the scalar factor cancels the dependence of the normalized determinant at $\alpha=0$ on the sources, since $\sum_{l=0}^{m-1}(l-m+1/2)=-m^2/2$, $\sum_x x=0$ and $\sum_x F(x)=-\sum_d T_d\operatorname{ch}_d(U_F|_x)$. Its constant value including the signs and charge normalization is one by (7).

Put $\rho=[W/P]_{\ge0}$. Differentiating $B^{l+1}$ at $\alpha=0$ gives
$$
(l+1)\left(\frac{W}{P^{l+3}}-\frac{\rho}{P^{l+2}}\right).
$$
Compute the derivative of the normalized determinant by the trace of the inverse matrix times its derivative. Terms from derivative columns whose denominators have pole order at most $m$ are independent of $z'$ in the trace. To see this, multiplication of the row variable by $e^{z'v}$ modulo $P^m$ realizes the same invertible row change on the entire order-zero matrix and on any such derivative column. The row change cancels in the trace. Therefore the desired $(2r)$th derivative in $z'$ only sees the final two column blocks for the term with $W$ and the final block for the term with $\rho$.

For the $W$ term the top column contributes $m A(z')$, where
$$
A(z')=\operatorname{tr}\bigl(G_1(s_{m-1})^{-1}G_3(s_m)\bigr).
$$
The penultimate column contributes
$$
(m-1)\operatorname{tr}\!\left(
G_1(s_{m-2})^{-1}
\bigl[G_3(s_{m-1})-G_2(s_{m-1})G_1(s_{m-1})^{-1}G_2(s_{m-1})\bigr]\right).
$$
This is $-(m-1)A(-z')$. Indeed in the remainder algebra modulo $P-\varepsilon$ the same pairing matrix $G$ applies, because $i+b\le2r-2$. Thus
$$
\left(\sum_{j\ge0}\varepsilon^jG_{j+1}(s)\right)^{-1}
=G^{-1}\left(\sum_{j\ge0}\varepsilon^jG_{j+1}(-s)\right)G^{-1}.
$$
At order two this identifies the square bracket at $s=s_{m-1}$ with $-G_1(s)G^{-1}G_3(-s)G^{-1}G_1(s)$. Now use cyclicity of trace and $2s_{m-1}-s_{m-2}=s_m$. Interchanging $z'$ with $-z'$ sends $s_m$ to $-s_{m-1}$ and conversely. Since $2r$ is even the two contributions combine to just $A^{(2r)}(0)$.

For the remaining computation use Lagrange interpolation for $G_1(s)^{-1}$ on the roots of $P$. With $\mathbf v=(1,v,\ldots,v^{r-1})^\top$,
$$
\mathbf v^\top G_1(s)^{-1}\mathbf v
=\sum_{P(x)=0}\frac{e^{-s(x)}P(v)^2}{P'(x)(v-x)^2}.
$$
The final derivative column involving $\rho/P^2$ thus has zero $(2r)$th derivative in $z'$. Indeed in each summand the derivative inserts $(v-x)^{2r}$ and the remaining coefficient extraction in $v$ is from a polynomial. On the other hand
$$
A^{(2r)}(0)=
\sum_{P(x)=0}\frac{e^{F(x)/2}}{P'(x)}
[v^{-1}]\,\frac{e^{F(v)/2}(v-x)^{2r-2}}{P(v)}.
$$
Taking this last coefficient and using $\alpha=(-1)^rQ$ gives (19).

For example, in rank three write $M=\mu_3(1)=2I_1$ and specialize $T_1=2t$. Then $\Theta=-6-u_2t^2+O(t^3)$. For the quadratic coefficient, the two nonzero terms after the residues come from the powers $x^2y^4,x^4y^2$ in $(y-x)^4(x+y)^2$, each of coefficient $-1$, and $[v^{-1}]v^4/P(v)=-u_2$. It follows that
$$
D_{Y,p^*\xi}(z\,C^6 M_Y^2)
=-6D_{X,\xi}(z\,M_X^2)-2D_{X,\xi}(z\,\mu_2(\mathrm{pt})).
$$
This is an identity of algebraic virtual integrals. For this second moment, using the gauge realization additionally requires (18).

## The missing insertion is already nonzero in dimension four

This example checks why the full rank-three answer cannot be inferred just by ignoring the fundamental class. Let $r=3$, $d_n<6$, and abbreviate $x=c_2(U)$, $y=c_3(U)$, $p=\mu_2(\mathrm{pt})$, $a=\mu_3(\mathrm{pt})$, $M=\mu_3(1)$, $L=\mu_2(K_X)$, $\chi=\chi(\mathcal O_X)$. Denote by $Q_i$ the contraction of two $\mu_i$ surface insertions with the inverse intersection form. We work inside integrals for a moduli problem satisfying the Hecke hypotheses. Every term containing an actual $c_j(U)$, $j\ge4$, vanishes there, since its first point reduction goes to negative virtual dimension. Newton's identities give through degree six
$$
1-\operatorname{ch}(U)^\vee\operatorname{ch}(U)
\equiv -8+6x-\tfrac32 x^2+\tfrac{11}{60}x^3+\tfrac9{40}y^2.
$$
Consequently for $X_i=\operatorname{ch}_i(T^{\rm vir})$ formula (5) of [the Hecke note](twisted.md) gives
$$
\begin{aligned}
X_1&=-3L,\\
X_2&=(6\chi-3\kappa_n)p-\tfrac32 Q_2,\\
X_3&=\tfrac32 Lp,\\
X_4&=\left(\tfrac{11}{20}\kappa_n-\tfrac32\chi\right)p^2+
\tfrac{11}{20}p Q_2+\tfrac9{40}(Q_3+2Ma).
\end{aligned}
$$
For instance $\pi_*y^2=Q_3+2Ma$, using all Künneth summands of $c_3$. Since $d_n$ is even, the dimensions below six are $0,2,4$ when nonnegative. The degree-two integral uses $X_1^2/2-X_2$ only. At dimension four the top Chern polynomial is
$$
\tfrac1{24}X_1^4-\tfrac12 X_1^2 X_2+\tfrac12 X_2^2+2X_1X_3-6X_4.
$$
Thus the only term missing from the positive-slant comparison in this dimension is $-27Ma/10$.

Take a sectioned elliptic K3 with section $B$ and fiber $F$, $\xi=B+2F$ of square two, and $n=4$. A polarization $3H+F$ for $H$ ample pairs coprimely with $\xi$. We have $\kappa_n=10/3$, $d_n=4$ and the ordinary comparison (12) applies. By [Daemi–Xie, Theorem 1](https://arxiv.org/abs/1701.00571) the integrals of $p^2,pQ_2,Q_2^2,Q_3$ are $9,66,528,-44$, respectively. Indeed their two-variable series is the exponential of the intersection form divided by two in the first variable and of the negative intersection form in the second, with point projectors $1+p/3+p^2/9$. The signed convention for $c_3$ disappears on contraction of two copies. Thus $\int X_2^2/2=414$ and $\int X_4=159/10+(9/20)\int Ma$. The genuine Euler number is $324$ by the primitive K3 formula, equivalently the Hilbert-square coefficient in [Jiang–Kool](https://arxiv.org/abs/2006.10368v2). Here $X_1=X_3=0$. It follows that
$$
\boxed{\displaystyle\int_{[M_4]^{\rm vir}}\mu_3(1)\mu_3(\mathrm{pt})=-2.}
$$
In particular the rank-three simple-type statement annihilating the third-Chern point insertion against the published polynomial algebra does not extend to arbitrary fundamental insertions. The example uses no order-five shifted blowup identity and no proposed closed form for surfaces of general type.
