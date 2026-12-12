# Uniform exponential moments and an operator-norm Gaussian transfer law

Use the full spinor module, $B=\sqrt N H$, and $S_j$ for uniform conjugation by $j$ distinct Majoranas. The probability assertion in this note is $1-O(e^{-cN})$ on a single sequence of events. All matrix estimates on these events are in operator norm. In contrast to the [fixed-grade transfer law](conditional-transfer.md), there is no exceptional subset of eigenstates here. The Gaussian conclusion concerns a growing number of sites.

## Result

For $b$ an eigenvalue of $B$ and $v$ any unit vector in its eigenspace, denote by $\mu_{j,v}$ the probability measure
$$
\mu_{j,v}(I)=\langle v,S_j(\mathbf1_I(B))v\rangle .
$$
The energy variable under this measure is denoted by $b'$. For every fixed $j\ge1$,
$$
\begin{aligned}
\int e^{c_j |b'-b|}\,d\mu_{j,v} &\le C_j,\\
\int (b'-b)\,d\mu_{j,v}&=(d_{j,4}-1)b,\\
\operatorname{Var}_{\mu_{j,v}} b'&=16j(1-4b^2/N^2)+O_j(N^{-1/2}),
\end{aligned}
\tag{1}
$$
where $d_{j,l}$ is the expectation of $(-1)^{|A\cap L|}$ with $|L|=l$ and $A$ a uniform $j$-set. In particular every bulk eigenstate has outgoing quartet variance $64+O(N^{-1/2})$ in $B$ units for $b/\sqrt N$ in a fixed compact set. There are absolute $c_*,R_*>0$ such that each of $c_*<\pm(b'-b)<R_*$ has probability at least $c_*$ for every such eigenstate when $j=4$ and $N$ is sufficiently large.

For $j=j_N$ with $\min(j,N-j)\to\infty$, put
$$
p=j/N,\quad a=(1-2p)^4,\quad V=N(1-a^2),\quad
\theta=\frac{64(1-2p)^6p(1-p)}{1-a^2}.
$$
For each real $u$, uniformly on its fixed compact sets,
$$
\boxed{\quad
\left\| S_j(e^{iuB/\sqrt V})-
e^{iua B/\sqrt V}
\exp\left(-\tfrac{u^2}2(1-\theta B^2/N^2)\right)\right\|_{\rm op}
\longrightarrow0 .
\quad}
\tag{2}
$$
In particular, uniformly over the bulk eigenstates just specified,
$$
\frac{b'-ab}{\sqrt V}\quad\text{under }\mu_{j,v}
\quad\Longrightarrow\quad \mathcal N(0,1)
\tag{3}
$$
in supremum distance of cumulative functions. For $j=o(N)$ and $j\to\infty$ one may instead use $(b'-b)/(4\sqrt j)$ in (3). The operator formula also covers nonbulk inputs, where the correction involving $B^2/N^2$ need not be discarded. For even $j$ the results restrict to the original positive parity sector.

## Uniform tails at fixed grade

Use [the column strip estimate](strip.md). For $U_z=e^{izB}$ and real $s$ sufficiently small,
$$
\frac1N\sum_i\|\gamma_i(is)v\|^2
=\int e^{-2s(b'-b)}\,d\mu_{1,v}(b')\le 4 .
$$
For $j$ sites take the column with entries $\Gamma_A(is)=U_{is}\Gamma_A U_{-is}$ over ordered tuples. With replacement its normalized squared norm on every unit vector is at most $4^j$ by iterating the column bound, since the time-conjugated product is the product of the time-conjugated factors. Restriction to distinct sites costs at most $N^j/(N)_j$ by positivity. Taking both signs proves the first line of (1).

## A quartic operator bound

Write
$$
B^2=b_0 I+C_4+C_8,\qquad b_0=\frac{N}{M}\sum_e J_e^2,
$$
with subscripts denoting Clifford grades. We need
$$
|b_0-N|\le1,\quad \|C_4\|_{\rm op}\le C\sqrt N,\quad \|B\|_{\rm op}\le C N
\tag{4}
$$
on the stated event. The scalar bound is Gaussian chi-square concentration. The last bound follows from the Gaussian trace moment as in [the propagation estimate](escape.md).

To see the middle one, write $\sigma=\sqrt{N/M}$. In $\Pi_4 B^2$ only pairs of quartets meeting in two sites survive. The two quartics commute, so this is a symmetric degree-two Gaussian form with no diagonal. Write $C_4(J,J')$ for its polarization. By Jensen and an independent copy $J'$,
$$
\big\|\|C_4(J)\|_{\rm op}\big\|_{L^m}
\le 2\big\|\|C_4(J,J')\|_{\rm op}\big\|_{L^m},
$$
using the independent sum and difference divided by $\sqrt2$. Index by unordered pairs $a,b$ and put $\Gamma_a=\gamma_{a_1}\gamma_{a_2}$. For disjoint pairs put $G_{ab}=\pm J_{a\cup b}$ with the sign chosen so that $G_{ab}\Gamma_a\Gamma_b=J_{a\cup b} Q_{a\cup b}$, and set the other entries to zero. Then
$$
R_b=\sum_a G_{ab}\Gamma_a,\qquad
\Big\|\sum_b R_b^*R_b\Big\|_{\rm op}
\le \binom N2\|G\|_{\rm op}^2 .
$$
This follows by applying the scalar matrix $G^\top$ to the column $(\Gamma_a v)_a$. The pair-matrix net argument in (5) of [the quartet note](quartet.md) gives $(\mathbb E\|G\|_{\rm op}^{2N})^{1/(2N)}\le CN$, using the Gaussian tail past the net threshold.

Condition on $J$. In $C_4(J,J')=\sum_f J'_f A_f$, the coefficient $A_f$ is a sum over the six ordered decompositions $f=b\cup c$ into pairs of terms, up to deterministic signs,
$$
\sigma^2 R_{b;c}\Gamma_c,\qquad
R_{b;c}=\sum_{a:\,a\cap c=\varnothing} G_{ab}\Gamma_a .
$$
Here $b$ is the common pair of the two quartets, and $c$ the remaining pair in $f$. Indeed the product of the common pair factors is $-I$. The restricted $R_{b;c}$ commutes with $\Gamma_c$, and is the conditional sign average of $R_b$ killing terms using a site of $c$. This average $\mathcal E_c$ is a unital completely positive map, obtained by all independent sign changes on $c$. Therefore
$$
\begin{aligned}
\Big\|\sum_f A_f^2\Big\|_{\rm op}
&\le 6\sigma^4
\left\|\sum_c\sum_b \mathcal E_c(R_b^* R_b)\right\|_{\rm op}\\
&\le 6\sigma^4\binom N2^2\|G\|_{\rm op}^2 .
\end{aligned}
$$
The first inequality uses the square bound for six summands and Schwarz for the conditional average. Thus the square root of the conditional variance bound has $L^{2N}$ norm $O(1)$. Apply the Hermitian Gaussian trace moment inequality proved in [the auxiliary note](auxiliary.md), conditionally, with moment $2N$. The same proof uses the operator norm of the variance matrix when it is not scalar. Taking the spinor dimension loss to power $1/(2N)$ and then using the preceding moment bound gives $\big\|\|C_4(J)\|_{\rm op}\big\|_{L^{2N}}\le C\sqrt N$. Markov finishes (4).

## Variance and two outgoing directions

On even grade $l$ the channel $S_j$ acts by $d_{j,l}$. For fixed $j,l$,
$$
d_{j,l}=1-\frac{2jl}N+\frac{2j(j-1)l(l-1)}{N(N-1)}+O_{j,l}(N^{-3})
$$
by expanding the product of the signs through the second factorial moment. The mean formula in (1) follows, and the matrix whose diagonal on an eigenstate gives the variance is
$$
S_j(B^2)-d_{j,4}^2 B^2
=(1-d_{j,8})b_0 I+(d_{j,4}-d_{j,8})C_4
+(d_{j,8}-d_{j,4}^2) B^2 .
$$
Now $d_{j,8}-d_{j,4}^2=-64j/N^2+O_j(N^{-3})$. Using (4) proves (1), with the variance formula uniform also at the edges. In particular $\|B\|_{\rm op}\le N/2+O(\sqrt N)$ by nonnegativity. For a bulk state the mean jump tends to zero. Its absolute first moment is bounded below by the variance lower bound and the fourth moment upper bound by interpolation. Both positive and negative first moments are thus bounded below. Restrict them away from zero and from infinity using the uniform tail to prove the stated two-sided probability.

## A Poisson number of single-site conjugations

Let $T=S_1$ and $\mathcal P_s=e^{Ns(T-I)}$ for $s\ge0$. These are unital completely positive contractions. For all small real $\omega$ the following estimate holds in operator norm:
$$
N(T-I)U_\omega
=\left(-8i\omega B-8N\omega^2\right)U_\omega+
O(\sqrt N\,\omega^2+N|\omega|^3).
\tag{5}
$$
Indeed $T(U_\omega)U_{-\omega}=N^{-1}\sum_i\gamma_i\gamma_i(\omega)$, whose Taylor remainder after degree two is $O(|\omega|^3)$ by (1) of [the strip estimate](strip.md) and the unit column bound for $\gamma_i$. Its first derivative at zero is $i(TB-B)=-8iB/N$. The negative of its second derivative is $T(B^2)-2T(B)B+B^2=16 b_0 I/N+8 C_4/N$, so (4) gives (5).

Compare $\mathcal P_s U_\omega$ with
$$
F_s=\exp\left(-N(1-e^{-16s})\omega^2/2\right)U_{e^{-8s}\omega}.
$$
The derivative of $F_s$ agrees with $N(T-I)F_s$ up to the error in (5) evaluated at $e^{-8s}\omega$ and multiplied by the scalar exponential. Duhamel and contraction yield, uniformly up to $s=\infty$ by passage to the limit,
$$
\|\mathcal P_s U_\omega-F_s\|_{\rm op}
\le C\min(s,1)(\sqrt N\,\omega^2+N|\omega|^3).
\tag{6}
$$
The commuting single-site conjugations are involutions. Thus $\mathcal P_s=\sum_{l=0}^N\Pr\{\operatorname{Bin}(N,p)=l\}S_l$ for $p=(1-e^{-2s})/2$. This proves (6) for a binomial number of distinct sites with signal $a=(1-2p)^4$. On functions of the even matrix $B$, taking complements gives the same conclusion for $p>1/2$ by using $1-p$.

## Conditioning on the exact number of sites

It suffices by complements to consider $j\le N/2$. Put $q=\sqrt{Np(1-p)}$, so $q\to\infty$ and $V\asymp q^2$. We give the argument along arbitrary sequences $p\to p_0\in[0,1/2]$, $u\to u_0$ bounded. Put $\omega=u/\sqrt V$. First,
$$
\|S_{l+1}(U_\omega)-S_l(U_\omega)\|_{\rm op}\le C|\omega|,
\qquad 0\le l\le 3N/4.
\tag{7}
$$
Condition on the first $l$ distinct sites. The next conjugation is uniform on the remaining sites and the order of the conjugations does not matter. By $U_\omega^{\{i\}} U_{-\omega}=\gamma_i\gamma_i(\omega)$, Cauchy for the column on the remaining sites and the first-order bound from [the strip estimate](strip.md) give (7), with the normalization loss at most a constant.

Take arbitrary unit vector sequences $v,w$. Along a subsequence the bounded functions
$$
t\mapsto\langle v,S_{\lfloor j+qt\rfloor}(U_\omega)w\rangle
$$
converge uniformly on compact sets to a continuous function $F(t)$, by (7) and linear interpolation. Every fixed compact set is in their eventual domains. Also take a weak limit $\lambda$ of the complex measures
$$
\langle v,U_{a\omega}\,\mathbf1_{\{B/N\in de\}} w\rangle
$$
whose variations are bounded by one and supports lie on a fixed compact set by (4).

For any fixed real $x$, replace the binomial parameter by $p_x=p+xq/N$, which is in $(0,1)$ for large $N$. Under this law $(l-j)/q$ tends to the normal law of mean $x$ and variance one. This follows directly by expanding the characteristic function since the binomial variance tends to infinity and its ratio to $q^2$ tends to one. Therefore (6) gives
$$
\int F(t)\rho(t-x)\,dt
=e^{-u_0^2/2}\int e^{iu_0 \beta e x}\,\lambda(de),
\qquad
\beta=\lim_N\frac{-8(1-2p)^3 q}{\sqrt V}.
\tag{8}
$$
In detail the error in (6) is $O((1+|u|^3)/\sqrt j)$ for bounded $u$, also for $p_x$ with $\omega$ unchanged. The variance at $p_x$ divided by $V$ tends to one, and $N(a(p_x)-a(p))/\sqrt V\to\beta x$ by Taylor expansion. The displayed limit defining $\beta$ exists also at $p_0=0$ by cancellation, and $\beta^2=\lim\theta$.

Convolution by the standard Gaussian density is injective on bounded continuous functions. Indeed the Fourier transform of a difference with zero convolution vanishes on each compactly supported smooth test by division by the nonvanishing Gaussian multiplier. The unique solution of (8) is thus
$$
F(t)=\int
\exp(-u_0^2(1-\beta^2 e^2)/2)\,e^{iu_0\beta e t}\,\lambda(de).
$$
At $t=0$ this proves the desired convergence on arbitrary pairs $v,w$, hence the operator norm statement (2) by taking maximizing pairs in a putative countersequence. All arguments were on the one event defined by (1) of [the strip note](strip.md) and (4). For bulk eigenstates, apply the characteristic function criterion for weak convergence and continuity of the Gaussian cumulative function to get (3) by sequence extraction. When $j=o(N)$, $V\sim16j$ and $|b-ab|=O(j/\sqrt N)=o(\sqrt j)$ in this region.

The use of growing $j$ is essential to this proof. Equation (2) has no fixed-quartet Gaussian conclusion. For a fixed quartet average, (1) and [the uniform small-window estimate](quartet.md) apply separately.

## Compression to a whole initial energy range

Both probability conclusions have versions allowing superpositions. First, fix $j=4$, let $|b|\le C_0\sqrt N$ and $P=\mathbf1_{[b-\epsilon,b+\epsilon]}(B)$ with $\epsilon$ a sufficiently small fixed positive constant. For both choices of the sign,
$$
P S_4(\mathbf1_{\{c<\pm(B-b)<R\}})P\ge cP
$$
with fixed $c,R>0$. Indeed for an arbitrary unit vector $v$ in this subspace the exponential bound acquires only the fixed loss $e^{2|s|\epsilon}$ by applying the time-conjugated column to $e^{s(B-b)}v$. The first moment about $b$ has magnitude at most $\epsilon+O(N^{-1/2})$. For the second use the variance operator just proved plus $(d_{4,4} B-b)^2$, giving a lower bound $64-o(1)$. The same elementary argument by interpolation and tails works by choosing $\epsilon$ small.

Second, fix $\delta>0$ small and let $E=\mathbf1_{\{|B|\le(1/2-\delta)N\}}$. Write $s_B=(1-\theta B^2/N^2)^{1/2}$ on $E$, where it has a fixed positive lower bound because $\theta=16t^3/(1+t+t^2+t^3)\le4$ with $t=(1-2p)^2$. Then under the hypotheses of (2),
$$
\sup_x\left\|E\left[
S_j(\mathbf1_{\{B\le x\}})-
\Phi\left(\frac{x-a B}{\sqrt V s_B}\right)
\right]E\right\|_{\rm op}\to0
\tag{9}
$$
for the standard normal cumulative function $\Phi$. The reference function need only be defined on $E$.

To see this take the isometry $W$ with rows $\Gamma_A/\sqrt{\binom Nj}$, $|A|=j$. Put $D=(I\otimes B)W-W aB$. Then
$$
D^*D=S_j(B^2)-2a d_{j,4}B^2+a^2 B^2=O(V)
$$
in norm. Indeed $d_{j,l}=(1-2p)^l+O_l(p(1-p)/N)$ for fixed $l=4,8$. To couple sampling $l$ spins without and with replacement, at a repetition replace by a uniform unused label. The pattern of label equalities is independent of a uniform permutation of the label population. A change in the product of signs requires at least one replacement and that an old and new label have different signs. For distinct labels this has probability $2Np(1-p)/(N-1)$ under the permutation, while the probability of a repetition is $O_l(1/N)$. This gives the coefficient bound. In the expression for $D^*D$ the scalar term costs $O(V)$ by (4), the grade-four term costs $O(p(1-p)\sqrt N)$, and the residual coefficient on $B^2$ costs $O(p(1-p)/N)$. This proves the estimate.

Duhamel applied to this intertwining error gives
$\|S_j(U_{u/\sqrt V})-U_{a u/\sqrt V}\|_{\rm op}\le C|u|$.
Thus the error in (2) also has a $C|u|$ bound near zero, which allows Fourier division by $u$ on compact intervals. For each unit vector of $E$ apply the scalar smoothing inequality for cumulative functions as in [the fixed-grade calculation](conditional-transfer.md), comparing on the scale $\sqrt V$. The reference mixture of Gaussians has a bounded density in those units, uniformly by the lower bound on $s_B$. Bound the integral up to fixed frequencies by (2) and dominated convergence, then increase the cutoff. Taking the supremum over the unit vectors proves (9).
