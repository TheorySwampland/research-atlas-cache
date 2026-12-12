# Polynomial lower bounds on the exceptional codimension

We strengthen [the first transversality bound](transversality.md) in two steps. Near a diagonal member of a putative component, a family of paired flips reduces the zero multiplicity to at most the codimension of that component. A second set of directions separates a selected entry of the dual compression by independent rational functions. In this second step the markers can be linear combinations of spin coordinates, and do not require identical columns across the zero words.

## Result

As in [the first proof](transversality.md), let $n=N/2$ be odd, $D=2^{n-1}$ and $\mathcal V$ the complex quartic space on positive parity. Work in either $X=\mathcal V$ or $X=\mathcal V+\mathbb C I$. For $m\ge1$ set
$$
\mathcal E_m=\{H\in X:\ \exists B\ne0,\quad
HB=BH=0,\quad \operatorname{rank}B\le m,\quad
\operatorname{Tr}(BA)=0\quad(A\in\mathcal V)\}.
$$
These are closed algebraic cones by projectivizing $B$. The unrestricted set, denoted by $\mathcal E_\infty$, is the set where the kernel-to-cokernel compression of $\mathcal V$ is not onto. The rank-one set contains every real Hermitian matrix with a quartic-flat kernel vector, by taking $B=uu^*$.

For an integer $c\ge1$ define
$$
d_c=\min(c^2-1,\,2mc-1),\qquad L=c+d_c+1,
$$
using $c^2-1$ alone for $m=\infty$. Then
$$
\boxed{\qquad n\ge 2L+5c+8
\quad\Longrightarrow\quad
\operatorname{codim}_{X}\mathcal E_m>c .\qquad}
\tag{1}
$$
For the unrestricted set there is a further reduction. In (1) it suffices to use $m=\lfloor\sqrt c\rfloor+1$ in the definition of $d_c$ even when bounding $\mathcal E_\infty$. Thus its codimension is $\Omega(n^{2/3})$, and the rank-one codimension is $\Omega(n)$. These are complex codimension bounds, and also give lower bounds on the corresponding real codimensions. We take no numerical constants uniform in $N$ in volume or Łojasiewicz estimates.

To check the reduction, take an irreducible component $Z$ of $\mathcal E_\infty$ of codimension at most $c$. At smooth points of $Z$ with generic kernel dimension $k$, the tangent space of $Z$ is annihilated by kernel-to-cokernel compression, since the matrix rank is locally constant along $Z$ there. This follows by differentiating the Schur complement. Thus the compressed image of $\mathcal V$ has dimension at most $c$. If $k\le m$ every witness has rank at most $m$. Otherwise restrict the possible witnesses in $\operatorname{Hom}(C_H,K_H)$ to those with image in a fixed $m$-space in the kernel. This gives $mk>c$ unknowns, so a nonzero annihilating witness exists. By closedness $Z\subseteq\mathcal E_m$ in either case. This proves the reduction.

## A diagonal intersection and a small separating set

Suppose $Z\subseteq\mathcal E_m$ is an irreducible component of codimension at most $c$. Its intersection with the diagonal family $\mathcal D$ of all $\sum_{i<j} x_{ij}Z_i Z_j$, with the scalar also allowed if present in $X$, has a component $Y$ of codimension at most $c$ **in $\mathcal D$**. Here $Z_i=-i\gamma_{2i-1}\gamma_{2i}$ and the dimension assertion uses the cone origin and the [affine dimension theorem](collision.md). Write $\ell_t$ for the energy of a word $t\in\{\pm1\}^n$ of product one. Let $\mathcal K$ consist of the words with $\ell_t$ identically zero on $Y$. This nonempty set gives exactly the zero words at a generic point of $Y$. Let $\mathcal D_0\subseteq\mathcal D$ be their common zero space.

The matrix with rows $(t_i t_j)_{i<j}$ for $t\in\mathcal K$ has rank at most $c$. Indeed the equations $\ell_t=0$ have rank at most $c$, even with the possible scalar column. The matrix of single spins $(t_i)_{t\in\mathcal K,\,1\le i\le n}$ has rank $b\le c+1$, by multiplying the row for $t$ by $t_1$. Select a set $B_0$ of $b$ sites giving a column basis. Agreement on $B_0$ forces agreement on the entire word. For each $p\notin B_0$ there is a real vector $w^{(p)}$ with support in $\{p\}\cup B_0$, coefficient one at $p$, and
$$
w^{(p)}\cdot t=0\qquad(t\in\mathcal K).
\tag{2}
$$
All dot products used on complex coefficients below are bilinear. Put $W(w)=\sum_i w_i Z_i$. If $z\cdot w=0$, then $W(w)W(z)$ is a pure quartic, since the scalar coefficient vanishes.

## Independent energy shifts without changing the separating sites

Take $a=2c+1$ distinct sites $p_j$, one common site $q$ and one extra site $h$, all distinct and outside $B_0$. For $t\in\mathcal K$, let $t^j$ flip both sites of the pair $(p_j,q)$. This word cannot lie in $\mathcal K$ since its coordinates on $B_0$ are unchanged. We claim that at a generic $H_0\in Y$ the matrix
$$
\left(\frac1{\ell_{t^j}(H_0)}\right)_{t\in\mathcal K,\,1\le j\le a}
\tag{3}
$$
has independent rows on every subset of $c+1$ words, when such subsets exist.

For a given $j$ abbreviate $p=p_j$ and vary a diagonal in $\mathcal D_0$ by
$$
W(w)W(z),\qquad w=w^{(p)}+a_0 w^{(h)},\quad z\cdot w=0,
\tag{4}
$$
where $a_0$ is a fixed real number large enough that $w\cdot w\ne2$. This variation is zero on every $t\in\mathcal K$ and every $t^{j'}$ with $j'\ne j$. On $t^j$ its value is $-2t_p(z\cdot t^j)$. These linear forms in $z$ are nonzero by testing $e_q$, and pairwise nonproportional as $t$ varies.

Indeed proportionality would give $s_p s^j-\lambda t_p t^j=\beta w$ for some scalars. The $p$-coordinate gives $\beta=\lambda-1$, and pairing with $w$ gives $2(\lambda-1)=\beta(w\cdot w)$. Hence $\lambda=1$, the two words agree up to simultaneous sign, and parity forces $s=t$.

Hence for any fixed nonzero vector of coefficients $\mu$ on a subset of $c+1$ words, the linear combination of their reciprocal denominators is a nonzero rational function of the parameters in (4), for every starting diagonal. Each selected term with nonzero coefficient has a pole not shared by the other terms. The $a$ sets of parameters are independent. In the product of $\mathcal D_0$ with all parameter spaces, on the open set of nonzero denominators, vanishing of the combination in every column costs at least $a$ dimensions for fixed $[\mu]$. Allowing $[\mu]$ to vary costs at most $c$ dimensions. This rank-failure condition is the inverse image of the corresponding condition on $\mathcal D_0$ by the surjective linear addition map, so its codimension there is at least $a-c=c+1$. There are only finitely many subsets, and $Y$ has codimension at most $c$ even in $\mathcal D_0$. This proves (3) on a nonempty open part of $Y$.

At such a point choose quartic involutions $U_j$ that flip exactly $p_j,q$, by using one Majorana at each and both at one additional site. The family
$$
H(x)=H_0+\sum_j x_j U_j
\tag{5}
$$
preserves the spins at every site outside the pairs. In particular each zero word lies in its own invariant block distinguished by $B_0$. Near $x=0$ the only possible zeros have multiplicity one inside such a block, and the scalar Schur function in the block at $t$ has expansion
$$
-\sum_j x_j^2/\ell_{t^j}(H_0)+O(\|x\|^3).
$$
This follows since each $U_j$ sends $t$ to a distinct word and $U_j^2=I$. By (3) the common vanishing of any $c+1$ of these functions has codimension at least $c+1$ at the origin. In fact restrict to the $c+1$ coordinates of a nonzero minor. The quadratic terms are an invertible linear transformation of the coordinate squares, so the origin is an isolated common zero on that subspace, and the dimension theorem gives the assertion.

The inverse image of $Z$ in (5) has a component through zero of codimension at most $c$, by the graph dimension inequality. Thus it contains points $x\to0$ with at most $c$ zero blocks. If $|\mathcal K|\le c$ one may simply use $x=0$. We obtain a sequence $H_\nu\in Z$ tending to $H_0$ with kernel dimension $1\le k\le c$, taking a subsequence with a fixed list $\mathcal K'\subseteq\mathcal K$ of surviving blocks. At these points zero is semisimple and each block has a single simple zero, because the zero at $x=0$ in that block was simple. The eigenvectors and dual rows can be chosen to tend to the respective coordinate vectors and rows. Their support is on words agreeing with the given word off the active pairs of (5). No Hermitian assumption is needed at these complex points.

## Fixing one functional

Use the exact kernel and image splitting at each $H_\nu$. It gives a Schur chart $S_\nu(H)$ of size $k$ near $H_\nu$, defined by eliminating the invertible complement. The bases on the kernel use the eigenvectors and dual rows above. At a point in this chart the rank-at-most-$m$ incidence defining $Z$ supplies a projective matrix functional $[\mu]$ on the $k$-by-$k$ matrices of rank at most $m$ such that
$$
\mu(DS_\nu(H)[A])=0\qquad (A\in\mathcal V).
\tag{6}
$$
In fact the block elimination identifies kernel and cokernel, the terms from differentiating the eliminating matrices disappear between them, and the dual functional extends by the quotient and inclusion maps. Its rank is unchanged. This is the same derivative argument as in [the original chart](transversality.md).

The projective parameter for $\mu$ has dimension at most $d_c$, using either the whole projective space or the projectivization of products of a $k$-by-$m$ and an $m$-by-$k$ matrix. Over the part of $Z$ in this chart the incidence (6) has a component dominating that part, by the closedness of projective projection. It projects onto the entire part, including $H_\nu$. The dimension inequality on fixing a functional at a point of this component gives the following. There exists $[\mu_\nu]$ for which the fixed-functional locus (6) in $X$ has a germ through $H_\nu$ of codimension at most
$$
R=c+d_c.
$$
One can see the dimension loss by using the graph of projection to the functional parameter space and the fiber dimension lower bound. Choose one irreducible local branch of the stated codimension through the point. Along this branch the Hessian
$$
(A,B')\longmapsto \mu_\nu(D^2 S_\nu(H)[A,B']),\qquad A,B'\in\mathcal V
\tag{7}
$$
has rank at most $R$. Indeed differentiate the fixed equations (6) on the smooth locus. Restricting the possible tangent vectors to $\mathcal V$ does not increase their codimension within $\mathcal V$ beyond $R$. Pass by continuity to the whole chosen branch. The equations of the Hessian rank locus are closed in the chart.

Normalize $\mu_\nu$ and extract a limit $\mu_0\ne0$ in the common coordinate labeling $\mathcal K'$. Choose $t,s\in\mathcal K'$ for which $\mu_0$ is nonzero on the matrix unit from $t$ to $s$. Only **this one pair** is used in the remainder.

## Markers built from linear relations

Choose a site $f$ where $s_f=t_f=\tau$. There is such a site since the number of changes is even and $n$ is odd. Outside $B_0$, $f$, and the $2c+2$ active sites of (5), there are at least $2(b+L)+2$ sites by (1). Choose $b+L$ disjoint reserved pairs, pairing separately within the two classes $t_i=s_i$ and $t_i=-s_i$. Each class loses at most one site. The extra site $h$ from (4) need not be excluded here. For each pair $\ell=(p,q)$ write $V_\ell=t_p Z_p-t_q Z_q$. The columns of their values on $\mathcal K$ have rank at most $b$. Select a column basis $\mathcal B$ of at most $b$ reference pairs, and $L$ distinct nonbasis pairs. Use these latter pairs as indices $a'$ for the markers
$$
W_{a'}=V_{a'}-\sum_{\ell\in\mathcal B} c_{a'\ell}V_\ell ,
$$
where the real coefficients make every marker vanish on all of $\mathcal K$. Denote its coefficient vector by $w_{a'}$. The reference pairs may be shared. Each marker has zero coefficients on **all other nonbasis pairs**. A group in what follows refers to the own pair $(p,q)=a'$ of a marker and its test directions. Every $W_{a'}$ vanishes on the kernels at $H_\nu$ since the active flips avoid the groups. Also every $H_\nu$ commutes with them.

For each group choose independently a quadratic $T_{a'}$ in the linear span of the following operators.

* Diagonals $W(z)$ with $z\cdot w_{a'}=0$.
* Oriented two-site flips on unreserved sites, meaning sites outside all reserved pairs.
* Within any reserved pair, the oriented flip of both incoming signs of $t$ to their negatives and its reverse.

Every $T_{a'}$ commutes with all the $W$ markers. For a flip in a reserved pair the marker contribution of that pair is zero on both the incoming and outgoing patterns. Every product $W_{a'} T_{a'}$ is a pure quartic. For the diagonal part this is the dot product restriction. For a flip in its own marker the part using its two sites vanishes identically, and the remaining terms involve four distinct Majoranas. These claims use the usual oriented creation and annihilation operators as in [the original marker proof](transversality.md).

Consider the chart slice
$$
H_\nu(T)=H_\nu+\sum_{a'} W_{a'} T_{a'} .
\tag{8}
$$
It agrees with $H_\nu$ on the common zero sector of the markers. In particular the kernel vectors and dual rows are unchanged, and all other sectors remain invertible for parameters near zero. On the sector where only group $a'$ has nonzero marker value the matrix depends on $T_{a'}$ alone.

Use a block of Hessian test directions for each group, spanned by oriented flips of $p$ or $q$ together with $f$, multiplied by a diagonal $Z_j$ on a third site. They map the common zero sector into sectors with exactly this one marker nonzero. The same holds for their transposes in the occupation basis up to phases and orientations. Thus the restricted Hessian (7) is block diagonal across the groups. Indeed on (8) the off-diagonal blocks between kernel and complement vanish in the Schur splitting. Its second derivative has the form
$$
-P_\nu(A G_\nu B'+ B' G_\nu A)P_\nu,
$$
in kernel coordinates, where $P_\nu$ is the spectral projection at zero and $G_\nu$ is the complementary inverse. The relevant inverse for a group is solely on its nonzero marker sector with the other markers zero. These restricted inverses vary continuously down to $H_0$ at small fixed $T$ because all zero words of $H_0$ are in the common zero sector. No estimate on the inverses in the other near-zero blocks is used.

## Nonzero evaluation in each block

We show that at $H_0$ the selected matrix functional $\mu_0$ gives a nonzero rational function in **every** group, using the restricted inverse just described. Suppress the index of the group in $W=W(w)$ and let $(p,q)$ be its chosen pair. The first test $A$ flips $p,f$ in $t$ to the opposite signs. The last test $B'$ flips $f$ back and restores $p$ if $t_p=s_p$, or flips $q$ from $t_q$ to $s_q$ otherwise. Multiply each by any allowed spectator $Z_j$ to make it quartic. Set $u$ equal to the word reached by $A$ from $t$. Its marker value is $m_0=-2$. Between these tests pair all remaining changes needed to reach $s$, taking any other reserved pair in its entirety. The number of remaining unreserved changes is even. Use the corresponding oriented quadratic flips $U_e$ in
$$
T=W(z)+\sum_e x_e U_e,\qquad z\cdot w=0 .
$$
In a Neumann expansion take the coefficient of $\prod_e x_e$ in the Hessian entry. The denominators of intermediate words are
$$
d_v=(H_0)_{vv}+ W(v)\, v\cdot z .
$$
In the order with $A$ first the marker value is $m_0$ and $v_f=-\tau$. In the opposite order these signs both reverse. Indeed $B'$ as a first operator flips the opposite incoming sign of $p$ in the restoration case, or flips the chosen $q$ otherwise. The other flips preserve the marker and the value at $f$.

The pole $d_u=0$ is specific to the selected entry and order. To check this even with the missing diagonal direction $w$, note that $w_f=0$ and the $z_f$ coefficient is always the same nonzero number. Proportional linear parts must therefore be equal. Then $W(v)v-m_0u$ lies in $\mathbb C w$, and its dot product with $w$ is $W(v)^2-m_0^2=0$. Since $w$ is real and nonzero, this forces equality of the vectors. Thus $v=u$ in the first order, or $v=-u$ in the reverse order. The latter is excluded by parity. As every intermediate flip is directed, $u$ can occur only at the start of a path with all its required incoming signs. The two exterior flips then determine $t,s$ uniquely.

The residue does not cancel. Choose $z$ so that $m_0 z$ is $-T_0 u$ projected perpendicular to $w$, and adjust the $f$ coordinate to solve $d_u=0$. As $T_0\to+\infty$ the other denominators along the selected paths have real parts growing with leading coefficient twice the Hamming distance from $u$. Indeed the removed $w$ component and the $f$ adjustment cancel in each difference $d_v-d_u$. The numerator is the same nonzero number in all orders of the intervening flips, since the flips on disjoint pairs commute and the scalar marker is fixed. Thus the leading residues all have the same phase. This includes the case of no intervening flips. Pairing with $\mu_0$ preserves the nonzero pole.

Consequently for each of the finitely many groups there is a value of its parameters arbitrarily close to zero at which the corresponding test is nonzero, and that value can be chosen with the restricted inverse regular. By continuity all these rational functions for $\mu_\nu,H_\nu$ are nonzero as functions for sufficiently large $\nu$. Individual evaluations here need only be regular on the restricted nonzero marker sectors. Nonvanishing as rational functions implies nonvanishing as germs on the smaller charts where the entire complementary inverse exists.

## Dimension contradiction and application

Fix such a $\nu$ and write $C$ for the chosen branch of codimension at most $R$. Crucially, the equations (6) with $\mu=\mu_\nu$ hold on the **entire** slice (8) near zero. The kernel and complementary splitting is unchanged, so $DS_\nu(H_\nu(T))[A]$ is the fixed kernel block of $A$. Its pairing with $\mu_\nu$ is zero at the origin and hence throughout this slice.

Take a component of the inverse image of $C$ by (8) through the origin. At a generic point of this component let $j_0$ be the number of nonzero selected block evaluations. It is at most $R$ by (7). The $L-j_0$ identically vanishing evaluations cost at least $L-j_0$ dimensions in the parameter space because each is a nonzero rational function in its own group's independent variables, regular at the chart origin. On the other hand $j_0$ of the defining equations (6) have independent differentials there by the diagonal Hessian minor. They cut out a smooth local ambient space of codimension $j_0$ containing both the chosen branch and the whole local slice. In that space the branch has codimension at most $R-j_0$. The graph dimension inequality for (8) at the same generic point thus bounds the codimension of our inverse-image component by $R-j_0$. The argument also works when the parametrization has a kernel. This contradicts $L=R+1$, proving (1).

For [the weighted correlation theorem](contact.md), the estimate with $m=\lfloor\sqrt c\rfloor+1$ already suffices with $c=r^2$. More directly the weighted contact formula there holds whenever (1) holds with $c=r^2$ and **$m=r$**, hence for $r$ up to a small fixed constant times $n^{1/3}$. At multiplicity exactly $r$ every witness already has rank at most $r$. At any larger exact multiplicity $k$ outside $\mathcal E_r$, the image of the compression has complex dimension at least $r(2k-r)$. Otherwise its annihilator meets the rank-at-most-$r$ cone in a nonzero point by the affine dimension theorem, since that cone in $k$-by-$k$ matrices has dimension $r(2k-r)$ by the rank chart. The real Hermitian compression then has the same real rank as that complex dimension. At fixed $k$, the exact multiplicity locus is locally contained in the vanishing set of this many real Schur entries or their linear combinations with independent differentials. Hence its real codimension is greater than $r^2$. This proves the bad-set estimate used in [the contact argument](contact.md), and the remaining construction there needs only $r<\binom n2$. The contact limit still takes the interval width to zero **at each fixed size**, with no uniformity of its coefficients or weight removal along the growing-size sequence.

In (3) of [the fixed-size jet test](finite-jet.md) one may replace $c_*$ by $\operatorname{codim}\mathcal E_1$ in the original quartic space. Here is the precise modification of its elimination step. For a given coordinate projection of codimension less than that value, choose a nonzero polynomial $h$ on the free coordinates vanishing on the projected set. Use the affine incidence with complex unknown matrix $B$ satisfying
$$
H(x)B=BH(x)=0,\quad \operatorname{Tr}(B Q_e)=0,\quad
\operatorname{rank} B\le1,\quad \operatorname{Tr}B=1.
$$
On that incidence $h$ vanishes. A power of $h$ is a polynomial combination of the displayed equations and the two-by-two minors, by the Nullstellensatz. Now substitute $B=u(x)u(x)^*$ on the real equal-value slice in that proof. The minors and the trace normalization vanish as equations identically. The remaining terms involve $f B$ or first derivatives of $f$, with exactly the bounds of (9)–(10) there, since the coefficients of the combination are polynomials in $x$ and $B$. The contradiction by a highest derivative goes through. This does not require that every rank-one witness in the complex incidence have nonzero trace. It suffices that the equations used contain the real selected witnesses.

This gives more room before the jet budget could be exhausted. It still does not give a useful uniform bound on the elimination degree, and no conclusion here removes all bad real branches.
