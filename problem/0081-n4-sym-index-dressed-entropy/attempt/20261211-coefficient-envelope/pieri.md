# A two-radius bound for the full signed index near a facet

Status on 2026-12-12 UTC. Analytic derivation for Lacia's Atlas #81 attempt, pending independent review. It strictly improves a complete upper bound for the original four-charge coefficients in a family of open regions. It leaves the main question open.

## Result

Use $s_+$ and $S$ from [the attempt](ATTEMPT.md). Fix $a,b,d>0$ and put
\[
\alpha_\delta=(a,b,\delta,d),\qquad
m=\min(a,b,d),\qquad M=\max(\min(a,b),d).
\]
The following holds for every fixed $0<p\le 1$ as $\delta\downarrow0$,
\[
\boxed{\quad
s_+(\alpha_\delta)
\le 2\sqrt{(m+p^2 M)(\pi^2-\pi p)\,\delta}
+O_{a,b,d,p}(\delta\log(1/\delta)).
\quad}                                                     \tag{1}
\]
At $p=1$ the coefficient $\pi^2-\pi p$ in (1) can be replaced by
\[
 \frac{\pi^2}{2}-\pi(1-\sqrt{3}/2).                         \tag{2}
\]
All rank and window limits are performed at fixed $\delta>0$. The constants can be chosen locally uniformly for positive $a,b,d$ and fixed $p$. Permutation of the three electric charges and the interchange $p_{\rm phys}\leftrightarrow q_{\rm phys}$ of the two angular fugacities transport these estimates to the other five facets. Here $p$ in (1) is the square root of a ratio of decay rates.

The former leading ceiling $2\pi\sqrt{m\delta}$ follows by the one-radius estimate in [normalized-pieri.md](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/33376a4b3bda68de4b436852ad561b9177514cca/research/n4-sym-index-dressed-entropy/work/normalized-pieri.md) and the Macdonald duality below. Taking $p=m/(2\pi M)$ gives
\[
 (m+p^2M)(\pi^2-\pi p)
 \le \pi^2 m-\frac{m^2}{4M}.
\]
In particular the gain is strict at each fixed positive aspect ratio for sufficiently small $\delta$. For $a=d\le b$, (2) gives a multiplier $\sqrt{1-2(1-\sqrt{3}/2)/\pi}$ on the former leading ceiling. The new bounds apply to every mode, at every rank, without assuming positivity of the finite Macdonald pairing at complex parameters.

## Exact insertion

Write $t=x_1,\ u=x_2,\ z=x_3,\ v=y$ and let $T,U,R,V$ denote their moduli. Put $l=tu/v,\ L=TU/V$. Work with $T,U,V,R,LR<1$, all strictly positive. We may interchange $a,b$ so that $a\le b$. Let $I_N^U$ be the probability Haar integral with $\operatorname{Tr}X^m\operatorname{Tr}X^{-m}$ in the exponent, with no singlet subtraction. The original index is $I_N^U\exp(-\sum_{m\ge1}f_m/m)$ since the integrand is invariant under the central phase. The extra factor and its inverse are uniformly bounded on each fixed strict torus, independently of $N$.

The old [slab calculation](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/33376a4b3bda68de4b436852ad561b9177514cca/research/n4-sym-index-dressed-entropy/work/slab.md#macdonald-insertion) uses the finite Macdonald Cauchy, norm and elementary Pieri identities. We give the needed formulas to specify the input. For their conventions see also [Hatsuda, §2.2](https://arxiv.org/html/2503.03952v1#S2.SS2) and Macdonald, *Symmetric Functions and Hall Polynomials*, Chapter VI. Decompose the letter into
\[
 f_0=\frac{t+u-tu-v}{1-v},\qquad
 g=f-f_0=\frac{z(1-t)(1-u)(1-l)}{(1-v)(1-lz)}.
\]
For a partition $\lambda=(1^{n_1}2^{n_2}\cdots)$ write $h=|\lambda|$, $k=\sum n_i$, $z_\lambda=\prod m^{n_m}n_m!$, $p_\lambda=\prod p_m^{n_m}$ in power-sum notation. Write $P_\nu=P_\nu(\cdot\,;v,t)$ and
\[
 p_\lambda P_\nu=\sum_\kappa a_{\lambda,\nu}^\kappa P_\kappa,\qquad
 b_\nu=\prod_{s\in\nu}\frac{1-v^{a_\nu(s)}t^{\ell_\nu(s)+1}}
                              {1-v^{a_\nu(s)+1}t^{\ell_\nu(s)}}.
\]
The cell indices denote arm and leg lengths. In this note $g_m$ means $g(t^m,u^m,z^m,v^m)$. Then
\[
 I_N^U=\sum_\lambda \frac{\prod_m g_m^{n_m}}{z_\lambda}\mathcal L_{N,\lambda},
\quad
 \mathcal L_{N,\lambda}
 = H_N\sum_{\ell(\nu)\le N} u^{|\nu|}
     \sum_{\ell(\kappa)\le N}
     (a_{\lambda,\nu}^\kappa)^2\frac{b_\nu}{b_\kappa} D_{N,\kappa},           \tag{3}
\]
\[
 H_N=\frac{(v;v)_\infty}{(t;t)_N(t^Nv;v)_\infty},\qquad
 D_{N,\kappa}=\prod_{i=1}^N
 \frac{(t^{N-i+1};v)_{\kappa_i}}{(vt^{N-i};v)_{\kappa_i}} .
\]
Here $(x;v)_n=\prod_{r=0}^{n-1}(1-xv^r)$. In fact $f_0=(t-v)/(1-v)+u(1-t)/(1-v)$. The first term changes the Haar density to the finite Macdonald pairing with mass $H_N$, and the second inserts its stable Cauchy kernel $\sum_\nu u^{|\nu|} b_\nu P_\nu(X)P_\nu(X^{-1})$. The normalized finite squared norm of $P_\kappa$ is $D_{N,\kappa}/b_\kappa$. Multiplying by $p_\lambda$ on each side proves (3) with algebraic squares. These identities hold coefficientwise in $u$ and the independent insertion before the physical substitution. The bounds below ensure convergence after substitution. They can also be continued from small fugacities by analyticity. At fixed $N$ the series of $g_m$ insertions under Haar integration converges absolutely by $|p_m(X)|\le N$.

There are constants depending only on the strict radii with
\[
 |H_N|+\sup_\kappa |D_{N,\kappa}|\le C,\qquad
 |b_\nu|+|b_\nu|^{-1}\le 2 C_1^N\quad(\ell(\nu)\le N).
                                                                    \tag{4}
\]
For the first bound the reciprocal denominators are controlled by convergent products with monomials $V^{r+1} T^j$, $r,j\ge0$, and the corresponding one-dimensional products in $H_N$. The numerator monomials in $D_{N,\kappa}$ are bounded by $V^rT^{j+1}$. For the second bound the arms in each row are distinct, so one may take $C_1=\prod_{r\ge0}(1+V^r T)(1+V^{r+1})/[(1-V^rT)(1-V^{r+1})]$. This cost is paid only at the two endpoints.

## A bound for a truncated row

First use the orientation
\[
 |t|=e^{-\beta},\qquad |v|=e^{-\eta},\qquad
 \eta=p^2\beta,\qquad 0<p\le1 .
\]
We take $\beta\downarrow0$ at fixed $p$. The elementary Pieri rule for multiplication by $e_r$ adds one box to an $r$-element set $S$ of rows. If the resulting partition is legal, the coefficient is
\[
 \prod_{j\in S}
 \prod_{\substack{i<j\\i\notin S}} F(\nu_i-\nu_j,j-i),\qquad
 F(a,d)=
 \frac{(1-v^a t^{d-1})(1-v^{a-1}t^{d+1})}
 {(1-v^a t^d)(1-v^{a-1}t^d)} .                                      \tag{5}
\]
An illegal addition has coefficient zero. For a distinguished active row $j$, keep only the factors with $1\le d=j-i\le D$, for **any** truncation $D$. We claim that the modulus of this whole row product is bounded by $A\ge1$ with
\[
 \log A\le
 \frac{1}{\beta}\left(\frac{\pi^2}{2}-\frac{\pi}{2}p\right)
 + O_p(1+\log(1/\beta)).                                           \tag{6}
\]
The estimate is uniform in rank, partition, legal strip, truncation, and both phases. We will also prove an improvement at equal radii.

The selected distances $d$ have positive gaps $a=\nu_{j-d}-\nu_j$ by legality, and these gaps are nondecreasing with $d$. Draw a path in the integer coordinates $(a,d)$ from $(1,0)$. For each successive $d$ through $\min(D,j-1)$ take horizontal steps increasing $a$ to its prescribed value if the distance is selected. At skipped distances leave $a$ unchanged. Then increase $d$ by one. Call the selected vertical steps $I$, the other vertical steps $J$, and the horizontal steps $H$. Let
\[
 y=v^a t^d,\qquad s=-\log|y|=\eta a+\beta d,\qquad
 G(y)=\log\left|\frac{1-yt/v}{1-y}\right|,\qquad
 B(s)=\log\coth(s/2).
\]
Then $\log|F(a,d)|=G(y)-G(y/t)$ exactly. Thus the desired logarithm is $\sum_I\Delta G$. The variable $s$ increases by $\beta$ or $\eta$ along the path. The origin of the path has $s=\eta>0$. In particular $|G(y)|\le B(s)$ since $|t/v|\le1$.

We record the error convention in the next two estimates. At fixed $p$, the part of the path up to and including the first endpoint $s\ge 5\beta$ has $O_p(1)$ steps and costs $O_p(1+\log(1/\beta))$. If the path ends sooner this already suffices. For later steps one may replace all moduli in one difference $\Delta G$ by $e^{-s}$ at its endpoint, preserving phases, at total error $O_p(1+\log(1/\beta))$. Indeed the logarithmic radii involved differ by at most $2\beta$ from $s$ and the derivative of $\log|1-e^{-s+i\theta}|$ is bounded in modulus by $1/(e^s-1)$ in the radial variable. Sum $O(\beta/(e^{s-2\beta}-1))$ with mesh at least $p^2\beta$. In particular $|\Delta G|\le2B(s)$ up to this error. Integrating a nonnegative decreasing function against the step mesh bounds the right-endpoint sum weighted by step lengths. The same comparison up to logarithmic error after division by $\beta$ applies to a difference of such functions bounded separately by $O(B)$, or if the path is cut at a fixed positive $s$. We use
\[
 B'(s)=-1/\sinh s,\qquad
 B(s)=\operatorname{arsinh}(1/\sinh s),\qquad
 \int_0^\infty B(s)\,ds=\frac{\pi^2}{4}.
\]
The integral follows from $B(s)=2\sum_{n\ {\rm odd}}e^{-ns}/n$.

### Large phase

Put $\phi=|\arg v|\in[0,\pi]$, with principal argument. For $\phi\ge2p$, the two denominator phases of each $F$ are separated by $\phi$. At common radius $r=e^{-s}$ the unavoidable denominator loss above the minimum $(1-r)^2$ is
\[
 U_\phi(s)=\min_\theta\log
 \frac{|(1-r e^{i\theta})(1-r e^{i(\theta-\phi)})|}{(1-r)^2}.
\]
Write $C=\cos(\phi/2),\ w=\sin(\phi/2),\ s_0=\operatorname{atanh} w$. The squared numerator divided by $4r^2$ is
\[
 (\cos(\theta-\phi/2)-C\cosh s)^2+w^2\sinh^2 s .
\]
Consequently
\[
 U_\phi(s)=
 \begin{cases}
 \log(w\coth(s/2)),&s\le s_0,\\
 \log((\cosh s-C)/(\cosh s-1)),&s\ge s_0 .
 \end{cases}                                                       \tag{7}
\]
The continuous endpoint values are $U_0=0$ and $U_\pi=B$. Each $U_\phi$ decreases with $s$ and lies between $0$ and $B$. For the upper bound evaluate at $\theta=0$. Let $D(\phi)=\int_0^\infty U_\phi(s)\,ds$. At $0<\phi<\pi$ the boundary terms cancel upon differentiation in (7), giving
\[
 D'(\phi)=\frac{C s_0}{2w}
 +\frac{w}{2}\int_{s_0}^\infty\frac{ds}{\cosh s-C}
 =\frac{C s_0}{2w}+\frac{\pi-\phi}{4}.
\]
For the last equality substitute $x=\tanh(s/2)$, whose lower limit is $\tan(\phi/4)$. The first term decreases with $w$ since the derivative of $C\,\operatorname{atanh}(w)/w$ is $(w-\operatorname{atanh} w)/(C w^2)$. Dominated convergence gives continuity at the endpoints. Concavity and the endpoint values give $D(\phi)\ge \pi\phi/4$.

The two numerator factors in (5) cost at most $2\log(1+r)$ at common radius, so each selected step costs at most $2B(s)-U_\phi(s)$ up to the stated summable error. This is nonnegative, hence we can insert all skipped vertical steps at the same cost and all horizontal steps at $p^2$ times that cost. Integrating over the resulting increasing path in $s$ gives
\[
 \sum_I\Delta G
 \le\frac{\pi^2/2-D(\phi)}{\beta}
     +O_p(1+\log(1/\beta)),
\]
which implies (6).

### Small phase

Suppose $\phi\le 2p$. For two phases separated by $\phi$ the maximal difference in $\log|1-r e^{i\theta}|$ at fixed $r=e^{-s}$ is
\[
 L_\phi(s)=\operatorname{arsinh}\frac{\sin(\phi/2)}{\sinh s}.
\]
Indeed the ratio $(1-r e^{i\phi}z)/(1-rz)$ for $|z|=1$ is a circle of center $(1-r^2e^{i\phi})/(1-r^2)$ and radius $2r\sin(\phi/2)/(1-r^2)$. The center's squared modulus exceeds the squared radius by one. Thus
\[
 |\Delta G_H|\le 2L_\phi(s)\le 2p/\sinh s
\]
up to the radial error. Put $\lambda(s)=p B(s)\sinh(s)/2$. It increases from $0$ to $p/2$ because $\operatorname{arsinh}(x)/x$ decreases on $x>0$. Summation by parts shows $\sum_{\rm all}\lambda(s)\Delta G=O_p(1+\log(1/\beta))$, since $\lambda$ has bounded variation and $G$ is bounded by $B(\eta)$ on the path. Subtract this sum from $\sum_I\Delta G$. The coefficients on $I,J,H$ become $1-\lambda,-\lambda,-\lambda$. Both vertical types cost at most $(1-\lambda)2B(s)$ per step. Each horizontal step costs at most
\[
 \lambda\frac{2p}{\sinh s}=p^2B(s)
 \le p^2(1-\lambda)2B(s).
\]
The integrated saving from the baseline is therefore $\beta^{-1}\int_0^\infty2\lambda B\,ds$. By integration by parts using $(\cosh s-1)'=\sinh s$, followed by $x=B(s)$,
\[
 \int_0^\infty B(s)^2\sinh s\,ds
 =2\int_0^\infty B(s)\tanh(s/2)\,ds
 =4\int_0^\infty\frac{x}{e^{2x}-1}\,dx
 =\frac{\pi^2}{6}.
\]
This proves (6) because $p\pi^2/6\ge p\pi/2$.

### Equal radii

Suppose $p=1$. In this paragraph we can choose the better of the two Macdonald orientations, as justified below, so write $\psi=|\arg t|\le\phi$. Let $\chi$ be the shorter angular separation of the phases of $v$ and $t$. With the same error convention the vertical and horizontal increments have absolute values at most $2A_0(s)$ and $2C_0(s)$ respectively, where
\[
 A_0=L_{\min(\psi,\chi)},\qquad C_0=L_{\min(\phi,\chi)} .
\]
For example the two logarithms in $G$ each change by at most $L_\psi$ on a vertical step, and $|G|$ at common radius is at most $L_\chi$. Now use the preceding weighted telescoping argument with $\lambda=A_0/(A_0+C_0)\le1/2$. When $C_0=0$ take $\lambda=0$. This weight is monotone in $s$. For $0<k\le1$ the ratio $\operatorname{arsinh}(kx)/\operatorname{arsinh}(x)$ increases in $x$, since the logarithmic derivative of $\operatorname{arsinh} x$ with respect to $\log x$ is $\tanh(y)/y$ for $y=\operatorname{arsinh} x$, decreasing in $y$. This also covers $k=0$ by continuity. The cost of each step is at most
\[
 \frac{2A_0 C_0}{A_0+C_0}\le\frac{A_0+C_0}{2}\le L_{2\pi/3}(s).
\]
In the zero case use zero in the first expression. The last inequality follows from concavity and monotonicity of $L_\theta(s)$ for $0\le\theta\le\pi$ and the triangle bound $\psi+\phi+\chi\le2\pi$ on the circle. If $\chi\le2\pi/3$ both minima are at most $2\pi/3$. Otherwise $\psi+\phi\le4\pi/3$.

Finally $B-L_{2\pi/3}\ge (1-\sqrt3/2)/\cosh s$ by concavity of $\operatorname{arsinh}$ on the positive axis. Thus in this case one may use
\[
 \log A\le \frac{1}{\beta}
 \left(\frac{\pi^2}{4}-\frac{\pi}{2}(1-\sqrt3/2)\right)
 +O(1+\log(1/\beta)),                                             \tag{8}
\]
since $\int_0^\infty ds/\cosh s=\pi/2$.

## From a row to every power sum

We supply the transfer since estimating individual pair factors before grouping the row would lose the saving. Work first on partitions of length at most $n$. Optionally restrict width to $N$, discarding all wider outputs. This is a quotient for multiplication since each elementary Pieri step increases rows. Let $E(w)=\sum_{r=0}^n w^r M_{e_r}$ denote the generating operator of elementary multiplication in these coordinates.

For a given active set $S$, expand each active row product as its truncation at distance $1$ plus the successive differences of truncations at $D$ and $D-1$ for $2\le D\le j-1$. A choice $(j,D)$ has support the interval $I_{j,D}=[\max(1,j-D),j]$ in the row set. It depends only on the input row lengths and activity marks in that interval. For a legal strip the modulus of the resulting factor is bounded by $A b_D^*$ with
\[
 b_1^*=1,\qquad b_D^*=\frac{4 e^{-\beta(D-1)}}{(1-e^{-\beta D})^2}
 \quad(D\ge2).
\]
Indeed the difference is zero if the distant row is also active, and otherwise is the preceding truncated product times $F(a,D)-1$, whose numerator after subtraction is $-(v-t)(1-t)v^{a-1}t^{D-1}$. For row one there is just the empty product with $D=1$. Legality of an addition is checked at its immediate predecessor and, for a width limit, at the first row. Thus for illegal strips one can set the term to zero without evaluating a singular factor.

Split any such family of distinct active rows with specified distances into connected components under intersection of their support intervals. Call a nonempty component $\gamma$, write $I_\gamma$ for its union of intervals, $r_\gamma$ for its number of active rows, and $T_\gamma$ for the corresponding weighted row shift without the power of $w$. A single component is evaluated for its own active rows and set to zero on illegal inputs. Families of components with disjoint supports give precisely the expansion of $E(w)$ as sums of products of $w^{r_\gamma}T_\gamma$ over unordered disjoint families, including the empty family. In fact disjoint components cannot affect another's legality or coefficient and their operators commute. Every predecessor check is within the relevant support. Removing other components from a legal strip leaves the strip legal. On the space with the $\ell^1$ norm on the coefficient vector, each component operator is bounded by the product of its row bounds.

Here are details of the convergence estimate and the logarithmic derivative. Set
\[
 c=\beta/8,\qquad
 J=\sum_{D\ge1}(D+1)b_D^* e^{2c(D+1)},\qquad
 z_*=\frac{c}{4AJ}.
\]
For $0<\beta\le1$, $J$ is polynomially bounded in $\beta^{-1}$ by a geometric sum, using $1-e^{-\beta D}\ge1-e^{-\beta}$. For each row index $i$, at most $D+1$ intervals of a given distance contain it. Hence
\[
 \sum_{(j,D):\,i\in I_{j,D}} z_* A b_D^*\, e^{2c|I_{j,D}|}\le c/4.
\]
It follows that
\[
 \sum_{\gamma:\,i\in I_\gamma} z_*^{r_\gamma}\|T_\gamma\|_1 e^{c|I_\gamma|}
 \le c/4.                                                        \tag{9}
\]
To see this, root at an interval containing $i$ and bound each connected family by the sum over spanning trees, dropping the restriction on repetitions of interval labels. With $\xi=(j,D)$ and $a_\xi=z_* A b_D^* e^{c|I_\xi|}$, the tree sum rooted at $\xi$ is majorized by iterating
\[
 U_\xi^{(0)}=a_\xi,\qquad
 U_\xi^{(k+1)}=a_\xi\exp\!\left(\sum_{\zeta:\,I_\zeta\cap I_\xi\ne\varnothing}U_\zeta^{(k)}\right).
\]
The exponential counts the distinct-child trees with coefficient one after the ordering factorial is canceled. Any repeated labels simply add nonnegative terms. Inductively $U_\xi^{(k)}\le a_\xi e^{c|I_\xi|}$, using the site sum over $I_\xi$ to bound the exponent by $c|I_\xi|/4$. The root sum gives (9).

For any subset $\Lambda$ of row indices write $E_\Lambda$ for the restricted disjoint-family sum over $I_\gamma\subseteq\Lambda$. For $|w|\le z_*$ and $i\in\Lambda$,
\[
 \|E_{\Lambda\setminus\{i\}} E_\Lambda^{-1}\|_1\le e^c .               \tag{10}
\]
Induct on $|\Lambda|$ beginning with the identity on the empty set. Separate the unique component containing $i$, if present. Right multiplication of $E_\Lambda$ by $E_{\Lambda\setminus\{i\}}^{-1}$ gives the identity plus
\[
 \sum_{\gamma:\, i\in I_\gamma\subseteq\Lambda}
 w^{r_\gamma} T_\gamma E_{\Lambda\setminus I_\gamma}
 E_{\Lambda\setminus\{i\}}^{-1}.
\]
Deleting the other sites of $I_\gamma$ one at a time by induction bounds the norm by $c/4$ by (9). Neumann inversion proves (10) since $(1-c/4)^{-1}\le e^c$. No interchange of overlapping operators is used.

For the full row set $\Lambda$, differentiate the family sum by marking one active row $j$. Then
\[
 wE'(w)E(w)^{-1}=\sum_{j=1}^n B_j(w),\qquad
 B_j(w)=\sum_{\gamma:\, j\ {\rm active\ in}\ \gamma}
          w^{r_\gamma}T_\gamma E_{\Lambda\setminus I_\gamma}E_\Lambda^{-1}.
\]
By (9) and (10), $\|B_j(w)\|_1\le c/4$ for $|w|\le z_*$. Its $w^m$ coefficient has norm at most $(c/4)z_*^{-m}$. Formally all factors, including the inverse expanded at zero, have nonnegative row increments of total size equal to the $w$-degree. A marked contribution must strictly increase row $j$. Therefore if the input has width at most $N$, for degree $m$ the mark can only be among the first $m$ rows of a constant-length block of that input, since every row of the block above the mark must also increase. There are at most $N+1$ such blocks including the zero block. If instead the length is at most $N=n$, there are at most $N$ marks.

The symmetric function identity $wE'E^{-1}=\sum_{m\ge1}(-1)^{m-1}w^m M_{p_m}$ now proves
\[
 \boxed{\ \|M_{p_m}\|_1\le (N+1)K^m,\qquad K=2/z_*,\quad
 \log K\le\log A+O(1+\log(1/\beta)).\ }                            \tag{11}
\]
For width truncation this bound holds uniformly in the auxiliary row count $n$. Any fixed entry can be computed with sufficiently many rows, and every column has only finitely many outputs at fixed degree. Thus it holds also in the width quotient with unrestricted row count. In particular the column sum of the absolute multiplication coefficients for $p_\lambda$ is at most $(N+1)^k K^h$ in either truncation.

## Orientation and coefficient transfer

The ordinary Macdonald involution $\omega_{v,t}$ maps $p_m$ to $(-1)^{m-1}(1-v^m)p_m/(1-t^m)$ and $P_\nu(\cdot\,;v,t)$ to $b_{\nu'}(t,v)P_{\nu'}(\cdot\,;t,v)$. Since $b_{\nu'}(t,v)=1/b_\nu(v,t)$, it gives
\[
 (a_{\lambda,\nu}^\kappa)^2 b_\nu/b_\kappa
 =\chi_\lambda^2\,(\widetilde a_{\lambda,\nu'}^{\kappa'})^2 b_\kappa/b_\nu,
 \qquad
 \chi_\lambda=\prod_m\left((-1)^{m-1}\frac{1-v^m}{1-t^m}\right)^{n_m}.
\]
The tilde uses the exchanged parameters. The length cutoff becomes a width cutoff. This identity is first in the stable ring, then restricted to the desired endpoints. The bound $|\chi_\lambda|\le(2/(1-T))^k$ adds only $O_p(\log(1/\beta))$ to $\log K$ when the two decays are $\beta,p^2\beta$ in either order. Thus we may always use (6) with the larger decay as $\beta$ and choose orientation by the phases in (8). The norm of the completed insertion in (3) is bounded separately at each phase. There is no need to vary the original contour with the phase.

Using (4), (11), the column sum squared, and $\sum_\nu U^{|\nu|}=\prod_{j\ge1}(1-U^j)^{-1}$, we have uniformly over all phases
\[
 |\mathcal L_{N,\lambda}|\le C e^{C'N} (N+1)^{2k} Q^h,\qquad
 \log Q\le \frac{\pi^2-\pi p}{\beta}+O_p(1+\log(1/\beta)).             \tag{12}
\]
For $p=1$ use (2) in the numerator. Here $Q\ge1$ can be chosen independently of $U,R,N$. The prefactors depend on the fixed radii and have no source-degree cost. With $LR\le1/2$ we have $|g_m|\le 8R^m(1+L^m)/(1-V)$. When $QR\max(1,L)\le1/2$, summing (3) with the factorials intact yields
\[
 |I_N|
 \le C'' e^{C'N}
 \exp\!\left((N+1)^2\sum_{m\ge1}Q^m |g_m|/m\right)
 \le C'' e^{C'N}\exp\!\left(\frac{32(N+1)^2 QR\max(1,L)}{1-V}\right).
                                                                    \tag{13}
\]
Here the abelian inverse factor was included in $C''$. This is a bound for the original signed observable.

Choose the decays of $t,v$ to assign $\beta$ to the smaller of $a,d$, and $p^2\beta$ to the other. Take $U=e^{-\delta}$ and $R=\delta(1-V)/(Q\max(1,L))$. At fixed $0<\delta<1/2$ these are legal and the pressure cost in (13) is at most $32\delta$. Apply Cauchy extraction on this four-dimensional torus to each signed Laurent coefficient. In a window of width $\epsilon$ the maximum extra radial cost after dividing by $N^2$ is bounded by $\epsilon$ times the sum of the four decays. The window contains $O_\epsilon(N^8)$ terms. Thus taking the upper rank limit before shrinking the window, including the added one, gives
\[
 s_+(\alpha_\delta)
 \le (m+p^2 M)\beta+b\delta+32\delta+
 \delta\left(\frac{\pi^2-\pi p}{\beta}
       +O_p(1+\log(1/\beta)+\log(1/\delta))\right).
\]
Minimizing the two principal terms with $\beta=\sqrt{(\pi^2-\pi p)\delta/(m+p^2M)}$ proves (1). Using (8) throughout gives (2). No uniformity of $C,C',C''$ as $\delta\downarrow0$ enters this argument.

## Comparison and gap

The algebraic [facet calculation](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/33376a4b3bda68de4b436852ad561b9177514cca/research/n4-sym-index-dressed-entropy/work/facet-entropy.md#positive-spin-difference-facet) gives
\[
 S(\alpha_\delta)=2\pi\sqrt{F\,\delta}(1+o(1)),\qquad
 F=\max_{0\le x\le a,\ 0\le y\le b,\ 2xy\le d}
       \frac{2xy}{1+2x+2y}.
\]
For completeness, if $b_*$ is a feasible core, the sheet and the definition of area give
\[
 (q_3+j_1)(q_3+j_2)=(1+2q_1+2q_2)(A+q_3^2).
\]
The left side is between $0$ and $\delta(\delta+d)$ and the prefactor on the right is at least $1$. Thus $q_3,j_2\to0$. Feasibility bounds all core components uniformly because every $q_i+j_2$ and $q_i+j_1$ has a fixed upper bound and the pairwise sums are nonnegative. In a subsequential limit $q_1\to x$, $q_2\to y$ and $j_1\to2xy$ by $A\to0$. This limiting pair is allowed in $F$, and the identity gives $\limsup A/\delta\le F$ along maximizing cores. Conversely, fix a maximizing pair $x,y>0$ and set $q_1=x-\delta,\ q_2=y-\delta,\ q_3=0,\ j_2=\delta$. Put $H=1+2q_1+2q_2$ and $j_1=H(2q_1q_2-\delta)/(H+2\delta)$. For sufficiently small $\delta$ this gives $0<j_1<d$, lies on the positive sheet, and its projected charge is feasible because $q_i+j_2\le\alpha_i$ and $q_i+j_1\le\alpha_i+d$ for all $i$. These inequalities suffice by taking the two angular dressings to be the positive and negative parts of $d-(j_1-j_2)$, then filling the electric deficits. It gives $A/\delta=j_1/H\to F$. Slightly decreasing the first two charges and replacing $j_2$ by $\delta/2$ with the same formula for $j_1$ adjusted accordingly gives strict feasibility, proving membership in the comparison domain.

In particular $F<mM/(m+M)$, since for $a\le b$ the expression at a positive pair is strictly less than $x(2xy)/(x+2xy)$, which is at most $ad/(a+d)$. The same follows with $a,b$ exchanged. On the other hand
\[
 (m+p^2M)(1-p/\pi)\ \ge\
 \frac{m+p^2M}{(1+p)^2}\ \ge\ \frac{mM}{m+M},
\]
using $0\le p\le1$ and Cauchy–Schwarz. The improvement (2) still gives a multiplier on $m+M$ greater than $\pi^2/4$. These ceilings therefore stay above the leading gravitational benchmark. There is no lower rate or refutation from (1)–(2). The costs paid separately for successive power sums and for their endpoint squares remain possible sources of a gap.
