# All-radius commuting-pair observation and actual-current deletion

## Main result

The fixed natural-radius restriction can be removed by shrinking the commuting-pair tube with the radius. The resulting union satisfies a **weighted inequality on the original physical form domain**, with no position-moment premise. This pays the unbounded curvature multiplier directly on the original hard columns, without multiplying the source by a new cutoff or asserting a new Ward identity.

Fix $n\ge400$, $k\in\{1,4\}$, and write

$$
d=n^2-1,\quad D=9d,\quad h=d^{-1},\quad
r=|y|,\quad\sigma=(1+r^2)^{1/2},\quad R_*=\frac95.
$$

The original native operator and scaling are

$$
L_n=-h^2\Delta+2U_n+2\Phi_n\ge0,
\quad U_n\ge0,\quad\|\Phi_n(y)\|\le4\sqrt2r,
$$
$$
X=s_ny,\quad s_n^2=dn^{-1/3},\quad
L_n=\alpha_nH_n,\quad\alpha_n=\frac2{dn^{1/3}},\quad
s_n^2\alpha_n=2n^{-2/3}.
\tag{1}
$$

Let $\mathcal F_{n,k}(R)$ be the compact $SO(9)$-saturated set of tuples with $|y|\le R$ having $k$ disjoint commuting pairs; the remaining $9-2k$ components are unrestricted. The radius condition is a closed ball, so norm-decreasing approximations remain inside the family. Set

$$
\epsilon_4=\frac1{2000},\quad c_4=1,\quad g_4=35;
\qquad
\epsilon_1=2^{-48},\quad c_1=5,\quad g_1=120.
\tag{2}
$$

The exact finite-rank entropy codimension is

$$
\gamma_{n,k}=\frac{kn^2-2kn-81}{n^2-1}>\frac{99}{100}k.
\tag{3}
$$

Choose free parameters

$$
\mathcal E\ge1,\qquad0<\vartheta\le1,
$$

and define

$$
u_{n,k}=\frac9{2\gamma_{n,k}},\qquad
a_{n,k}=\frac{18+64/d}{\gamma_{n,k}},\qquad
b_{n,k}=\frac9{\gamma_{n,k}}.
\tag{4}
$$

For $j\ge0$, put

$$
R_j=2^j,\qquad E_j=\mathcal E R_j^2(1+j)^2,
$$
$$
w_j=\epsilon_k\,
\vartheta^{1/(\gamma_{n,k}d)}
\mathcal E^{-u_{n,k}}
R_j^{1-a_{n,k}}(1+j)^{-b_{n,k}}.
\tag{5}
$$

Use the disjoint shells

$$
\mathcal A_0=\{r\le R_*\},\qquad
\mathcal A_j=\{R_*R_{j-1}<r\le R_*R_j\}\quad(j\ge1),
$$

and the measurable, invariant all-radius region

$$
\boxed{
\mathcal B_{n,k}(\mathcal E,\vartheta)
=\bigcup_{j\ge0}
\left\{y\in\mathcal A_j:
\operatorname{dist}(y,\mathcal F_{n,k}(R_*R_j))\le w_j\right\}.
}
\tag{6}
$$

The main theorem is the original-form inequality

$$
\boxed{
\int\sigma^2\mathbf1_{\mathcal B_{n,k}}|v|^2
\le\frac{40}{\mathcal E}\,q_{L_n}[v]
+\frac{160}{3}\vartheta e^{-c_kd}\|v\|^2,
\qquad v\in Q(L_n).
}
\tag{7}
$$

Neither $\sigma v\in L^2$ nor a global position moment is assumed. In particular the left side is finite as a consequence of the theorem. Hilbert-valued spectators and bounded source maps are included.

There are also whole-spectrum and exact-response estimates:

$$
\boxed{
\|\sigma\mathbf1_{\mathcal B_{n,k}}
\Pi_{[0,\mathcal E/2]}(L_n)\|^2
\le\frac{80}{3}\vartheta e^{-c_kd}.
}
\tag{8}
$$

The window $[0,1]$ is obtained by choosing $\mathcal E\ge2$. If a bounded graph map satisfies the exact equation

$$
L_nT=v_0(y)T\mu,\qquad
\|v_0\|_\infty\|\mu\|\le\mathcal E/2,
\tag{9}
$$

where $v_0$ is a **scalar multiplication operator**, then

$$
\boxed{
\|\sigma\mathbf1_{\mathcal B_{n,k}}T\|^2
\le\frac{80}{3}\vartheta e^{-c_kd}\|T\|^2.
}
\tag{10}
$$

The theorem also yields growing actual Dirichlet gaps on every full dyadic tube and an all-radius gradient observation on the buffered inner region. The hard-current consequence below includes all children $n\ge400$ at once when $\vartheta=N^{-4}$; no growing lower child-rank cutoff is then required.

## Pinned inputs

The source unit remains read-only at [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum).

The preceding cache [commuting-pair theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/cba923a5636356a5f0438e3a6fdda3e0636e457b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-full-ward-commuting-pairs/work/commuting-pair-spatial-exclusion.md) proves, at every integer $n\ge400$, the complete finite-rank cover

$$
\frac{|\{\operatorname{dist}(y,\mathcal F_{n,k}(R_*))\le\epsilon\}|}
{|B_D(2)|}
\le
A_k(\epsilon)^{kn^2}
B_k(\epsilon)^{p_{n,k}}
(1+12n/\epsilon)^{81}
\left[\epsilon\left(1+\frac1{2n}\right)\right]^{9d},
\tag{11}
$$

where

$$
p_{n,k}=(9-2k)n^2+2kn-9,
\quad
A_k(\epsilon)=1+\frac{4\pi R_*(9-k)}{k\epsilon},
\quad
B_k(\epsilon)=1+\frac{2R_*(9-k)}{(9-2k)\epsilon}.
$$

At $\epsilon=\epsilon_k$, the certified volume rate is greater than

$$
\kappa_4=\frac{111}{8},\qquad
\kappa_1=\frac{143}{8},\qquad
\kappa_k-\frac{103}{8}=c_k.
\tag{12}
$$

The general [bounded-right-action volume observer](https://github.com/TheorySwampland/research-atlas-cache/blob/4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-global-inertia-response/work/compact-response-current.md#a-dimension-free-observation-lemma-for-a-bounded-right-action) is used before its fixed-window specialization. If $LT=v_0T\mu$, $\|v_0\|_\infty\le b$, $\|\mu\|\le M$, and the potential is bounded below by $-W$ on every radius-$s$ ball about $S$, it gives

$$
\|\mathbf1_ST\|^2
\le\frac83\frac{|S|}{|B_D(s)|}
\exp\left[\frac{2(W+2bM)s^2}{h^2(D+6)}\right]\|T\|^2.
\tag{13}
$$

Its proof retains the full original fiber and Hilbert parameter space and requires no commutation of a localized Gram operator with $\mu$. The published rational calibration is

$$
9\log(8/3)+\frac{1+22\sqrt2}{8}<\frac{103}{8}.
\tag{14}
$$

The original [volume-to-Dirichlet-gap theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-actual-heat-source-bridge.md#from-paid-volume-to-an-actual-gap) remains the only local-gap input.

## The finite-rank entropy gain under shrinking

For $0<\epsilon\le\epsilon_k$, each factor $1+C/\epsilon$ in (11) is at most
$(\epsilon_k/\epsilon)(1+C/\epsilon_k)$. The total net exponent is

$$
kn^2+p_{n,k}+81=(9-k)n^2+2kn+72.
$$

Subtracting it from the ambient dimension $D=9n^2-9$ gives exactly
$\gamma_{n,k}d=kn^2-2kn-81$. Hence

$$
\boxed{
\frac{|\{\operatorname{dist}(y,\mathcal F_{n,k}(R_*))\le\epsilon\}|}
{|B_D(2)|}
\le
e^{-\kappa_kd}
\left(\frac\epsilon{\epsilon_k}\right)^{\gamma_{n,k}d}.
}
\tag{15}
$$

This includes the $O(n)$ arbitrary spectral parameters and the complete rotation net. The lower bound in (3) follows by writing $n=400+x$, $x\ge0$:

$$
100\gamma_{n,k}d-99kd
=kx^2+600kx+80099k-8100>0.
\tag{16}
$$

In particular

$$
u_{n,k}<\frac5k,\qquad
a_{n,k}<\frac{19}{k},\qquad
b_{n,k}<\frac{10}{k}.
\tag{17}
$$

No asymptotic rank approximation is used in the width definition (5).

## Dyadic volume, actual gaps, and spectral observation

Let

$$
\mathcal T_j
=\{\operatorname{dist}(y,\mathcal F_{n,k}(R_*R_j))\le w_j\}.
$$

The central family is homogeneous under dilation, so dividing by $R_j$ reduces this tube to the one in (15) with width $w_j/R_j$. It lies in $B_D(2R_j)$ because $w_j/R_j\le\epsilon_k$ and $R_*+\epsilon_k<2$. Its relative volume is at most $e^{-\kappa_jd}$, where

$$
\begin{aligned}
\kappa_j
&=\kappa_k+\frac{\log(1/\vartheta)}d
+\frac92\log\mathcal E
+\left(18+\frac{64}{d}\right)\log R_j
+9\log(1+j)\\
&=\kappa_k+\frac{\log(1/\vartheta)}d
+9\log R_j+\frac92\log E_j
+\frac{64}{d}\log R_j.
\end{aligned}
\tag{18}
$$

For the open version $\mathcal T_j^\circ$, the original Dirichlet inequality is

$$
L_{n,\mathcal T_j^\circ}^D
\ge
\left[\frac{81}{4R_j^2}e^{2\kappa_j/9-2}
-16\sqrt2R_j\right]I.
$$

Substitution of (18), together with $E_j\ge R_j$ and the certified base gaps, proves

$$
\boxed{L_{n,\mathcal T_j^\circ}^D>g_kE_jI.}
\tag{19}
$$

Thus the actual tube gaps grow at least as $\mathcal E R_j^2(1+j)^2$. The next step uses the whole-volume observer to avoid an interior-margin loss from the narrowing tube.

Put $\Pi_j=\Pi_{[0,E_j/2]}(L_n)$ and use (13) with

$$
s=\frac3{4\sqrt{E_j}},\qquad b=1,\quad M=E_j/2.
$$

On the needed balls about $\mathcal T_j\subset B_D(2R_j)$,

$$
W\le8\sqrt2(2R_j+s)\le22\sqrt2R_j\le22\sqrt2E_j.
$$

Since $h^{-2}/(D+6)\le d/9$, equations (13)--(14) give

$$
\|\mathbf1_{\mathcal T_j}\Pi_j\|^2
\le\frac83
\exp\left\{d\left[-\kappa_j+\frac{103}{8}
+9\log R_j+\frac92\log E_j\right]\right\}.
$$

All energy and radius logarithms cancel against (18), leaving

$$
\boxed{
\|\mathbf1_{\mathcal T_j}\Pi_j\|^2
\le\frac83\vartheta e^{-c_kd}R_j^{-64}.
}
\tag{20}
$$

The identical estimate holds for $\|\mathbf1_{\mathcal T_j}T\|^2/\|T\|^2$ under (9), because $2\|v_0\|_\infty\|\mu\|\le\mathcal E\le E_j$. Arbitrary spectators and continuous spectral multiplicity remain included.

## The original-form majorant and its source meaning

Let $S_j=\mathcal A_j\cap\mathcal T_j$, so the $S_j$ are disjoint up to their chosen radial boundaries. For $v\in Q(L_n)$, split it at the **actual** spectral projection $\Pi_j$. The cross term is paid by the squared triangle inequality:

$$
\begin{aligned}
\|\mathbf1_{S_j}v\|^2
&\le2\|\mathbf1_{S_j}\Pi_jv\|^2
+2\|\mathbf1_{S_j}(1-\Pi_j)v\|^2\\
&\le\frac{16}{3}\vartheta e^{-c_kd}R_j^{-64}\|v\|^2
+\frac4{E_j}q_{L_n}[v].
\end{aligned}
\tag{21}
$$

No spatial multiplier is commuted through a spectral projection. The second line uses only $L_n\ge0$ and its spectral theorem. On $S_j$, $\sigma^2\le5R_j^2$. Therefore summing (21) gives

$$
\int\sigma^2\mathbf1_{\mathcal B_{n,k}}|v|^2
\le\frac{80}{3}\vartheta e^{-c_kd}
\sum_{j\ge0}2^{-62j}\|v\|^2
+\frac{20}{\mathcal E}
\sum_{j\ge0}(1+j)^{-2}q_{L_n}[v].
$$

The geometric series is less than two, and the second series is at most
$1+\int_1^\infty x^{-2}\,dx=2$. This proves (7). Truncating the shell sum first and using monotone convergence makes the proof valid without assuming any position moment.

For a bounded source map $T$ with

$$
T^*T\preceq A^2I,\qquad T^*L_nT\preceq eI,
$$

the operator-Gram conclusion is

$$
\boxed{
\|\sigma\mathbf1_{\mathcal B_{n,k}}T\|^2
\le\frac{40}{\mathcal E}e
+\frac{160}{3}\vartheta e^{-c_kd}A^2.
}
\tag{22}
$$

All cross columns are retained. For an original native source whose norm bound $A$ is uniform in rank and whose energy bound is $e=o(h)$, the observed radius-weighted mass is $o(h)$, taking $\mathcal E$ fixed and using the exponential term. More generally it suffices that $A^2\vartheta e^{-c_kd}=o(h)$. No derivative of a forced residual is used.

There is also a shifted-resolvent interface. For any $\zeta>0$,

$$
\boxed{
\|\sigma\mathbf1_{\mathcal B_{n,k}}
(L_n+\zeta)^{-1/2}\|^2
\le\frac{40}{\mathcal E}
+\frac{160}{3\zeta}\vartheta e^{-c_kd}.
}
\tag{23}
$$

This is the original physical resolvent, not an independently chosen scalar replacement. It follows directly from (7) by functional calculus.

For (8), use $\Pi_{[0,\mathcal E/2]}\preceq\Pi_j$ and sum (20) with the weight $5R_j^2$, without the factor two needed for (21). This gives $80\vartheta e^{-c_kd}/3$. The same argument proves (10) from the right-action version of (20).

## Buffered all-radius gradients and the actual compact response

Let $\mathcal B_{n,k}^{\rm in}$ be defined as in (6), replacing $w_j$ by $w_j/2$. Choose an invariant Lipschitz cutoff $\xi_j$ equal to one on the full inner tube and zero outside $\mathcal T_j$, with $|\nabla\xi_j|\le2/w_j$. For the exact response (9), scalar IMS gives

$$
h^2\|\nabla(\xi_jT)\|^2
\le\left(16\sqrt2R_j+\|v_0\|_\infty\|\mu\|
+\frac{4h^2}{w_j^2}\right)
\|\mathbf1_{\mathcal T_j}T\|^2.
\tag{24}
$$

Here $v_0$ commutes with $\xi_j$, and
$\|\xi_jT\mu\|\le\|\xi_jT\|\|\mu\|$. There is no commutation premise on the localized Gram operator.

For $R_j=2^j$ one has $1+j\le R_j$. Using (17),

$$
w_j^{-2}
\le\epsilon_k^{-2}
\vartheta^{-2/(\gamma_{n,k}d)}
\mathcal E^{10/k}R_j^{58/k-2}.
$$

Multiply (24) by the shell weight $5R_j^2$ and use (20). The largest resulting radial power is $R_j^{58/k-64}$, at most $R_j^{-6}$. All relevant geometric series are less than two. With $\sqrt2<3/2$, $h\le1$, and $\epsilon_k<1$, this gives the convenient uniform bound

$$
\boxed{
\begin{aligned}
&\|\sigma\mathbf1_{\mathcal B_{n,k}^{\rm in}}T\|^2
+h^2\|\sigma\mathbf1_{\mathcal B_{n,k}^{\rm in}}\nabla T\|^2\\
&\qquad\le
800\epsilon_k^{-2}\mathcal E^{10/k}
\vartheta^{1-2/(\gamma_{n,k}d)}e^{-c_kd}\|T\|^2.
\end{aligned}
}
\tag{25}
$$

The exponent of $\vartheta$ is positive at the stated onset. This is an estimate for actual spatial vectors, not for multiplication fibers.

The original compact soft response satisfies (9) with scalar
$v_0=\alpha_nV_n$, $\|V_n\|_\infty\le\beta=81/32+\pi^2/8$, and $\|\mu\|\le1$. For $n\ge400$, $2\alpha_n\beta<1\le\mathcal E$. Its upper response norm and lower range norm contain matching intrinsic exterior-onset factors, exactly as in the pinned compact-response theorem. They cancel when passing to the ordinary projection $P_{n,\tau}$, leaving a uniform condition-number constant. Thus the rates in (10) and (25) transfer to this actual projection up to that uniform multiplicative constant, independently of its cluster multiplicity and $0\le\tau\le1/2$; the particular prefactors $80/3$ and $800$ are not claimed unchanged for $P_{n,\tau}$.

The same inequalities apply to the actual total-product low spectral inclusion whenever the child's native energy is at most $\mathcal E/2$. Subtracting the controlled compact range gives the corresponding all-radius observations on $C_n\Pi$, $C_n=1-P_{n,\tau}$, without commuting these projections. In physical gradients, $h\nabla_y=s_nh\nabla_X$.

## Absolute deletion of the original hard curvature current

Retain the original canonical coefficient, its complete source, and its actual hard projections:

$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,
\qquad \|\eta\|\le1,
\qquad E_0:=q_{H_{\rm tot}}[\eta]
\le(q\|\eta\|+\|e_\alpha\|)^2.
\tag{26}
$$

The source mass window has $q\asymp N^{-1/2}$ and the existing complete residual gives $E_0=O_{A,B}(N^{-1})$. All terminal-pattern and continuous-label measures remain unchanged.

For a child $a$ of rank $n_a$, set

$$
P_a=P_{n_a,\tau_a},\qquad C_a=1-P_a,\qquad
u_a=C_a\eta,\qquad\tau_a=N^{-3}.
$$

The pinned [hard-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md) supplies

$$
d_a^{\rm Q}=\|Q_aP_a\|\le C\sqrt{\tau_a}/\mathfrak R_{n_a},
\qquad
\|[Q_a,C_a]\|\le2d_a^{\rm Q},\qquad
\mathfrak R_{n_a}\ge1.
\tag{27}
$$

Write $\mathcal B_d$ for the original pattern sum of
$\|\eta_\pi\|^2\sum_a(d_a^{\rm Q})^2$; rank conservation gives $\mathcal B_d=O(N^{-2})$. The child energy is controlled before any spatial restriction:

$$
q_{H_a}[C_a\eta]
\le2q_{H_a}[\eta]+8(d_a^{\rm Q})^2\|\eta\|^2,
$$
$$
\sum_{\pi,a}n_a^{-2/3}q_{H_a}[C_a\eta_\pi]
\le2E_0+8\mathcal B_d.
\tag{28}
$$

No position-weighted commutator or graph-domain assumption is needed here.

For each child $n_a\ge m\ge400$, use its all-radius region (6), with the same $\mathcal E,\vartheta$, and any already retained scalar weight $0\le w_a\le1$. The original multiplier satisfies $\|M_{a,\alpha}(X_a)\|\le|X_a|^2$. Define its bad-region current by its absolutely convergent integral. Equations (1), (7), and (28) imply

$$
\begin{aligned}
\sum_{\pi,a:n_a\ge m}
\int_{\mathcal B_{n_a,k}}
\left|\langle u_a\Gamma_\alpha,w_aM_{a,\alpha}u_a\rangle\right|
\le{}&\frac{160}{\mathcal E}E_0
+\frac{640}{\mathcal E}\mathcal B_d\\
&+\frac{160}{3}\vartheta
N m^{2/3}e^{-c_k(m^2-1)}\|\eta\|^2.
\end{aligned}
\tag{29}
$$

For the last term use $s_n^2\le n^{5/3}$, the decreasing function
$n^{2/3}e^{-c_k(n^2-1)}$ for $n\ge400$, and $\sum_an_a\le N$. This is a direct original-source energy budget, with no additional factor from the number of hard rows.

After division by $q$, the relative bound is

$$
\boxed{
C_{A,B}\left[
\mathcal E^{-1}N^{-1/2}
+\mathcal E^{-1}N^{-3/2}
+\vartheta N^{3/2}m^{2/3}e^{-c_k(m^2-1)}
\right].
}
\tag{30}
$$

One option is $\vartheta=1$ and the previous growing lower rank
$m=\max\{400,\lceil2\sqrt{\log N}\rceil\}$. The stronger fixed-onset statement uses

$$
\boxed{\vartheta_N=N^{-4},\qquad m=400.}
\tag{31}
$$

Since $n^{2/3}e^{-c_k(n^2-1)}\le1$, it gives, for all children $n_a\ge400$ simultaneously,

$$
\boxed{
\frac{|\text{all-radius bad hard current}|}{q}
\le C_{A,B}
\left[\mathcal E^{-1}N^{-1/2}
+\mathcal E^{-1}N^{-3/2}+N^{-5/2}\right]=o(1).
}
\tag{32}
$$

Here $\mathcal E$ may be fixed, for example $\mathcal E=1$. The only parent dependence added to the width is the explicit factor
$N^{-4/(\gamma_{n,k}d)}$ in addition to any chosen $\mathcal E$ factor. The formula does not replace the original coefficient or assign a smaller residual to it.

The original current has its established signed weak interpretation. The bad-region form is now absolutely integrable and continuous on the original charge graph by (7) and (28). Subtracting it from the original current defines the retained weak current and agrees with the complementary scalar restriction on the physical core. Thus a leading current $q/3+o(q)$ remains after this deletion. This argument requires no Ward flux for a new cutoff: it is a scalar restriction of the unchanged actual hard current. It does not claim that $\mathbf1_{\mathcal B^c}\eta$ belongs to the charge domain or has the original forced equation.

## Actual commutator and spatial-Gram criteria at every radius

The preceding [cap-free commutator approximation](https://github.com/TheorySwampland/research-atlas-cache/blob/cba923a5636356a5f0438e3a6fdda3e0636e457b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-full-ward-commuting-pairs/work/algebraic-commutator-observation.md) defines

$$
\mathcal C_{k,n}(y)=
\min_{O\in SO(9)}
\left(n\sum_{l=1}^k
\|[y^O_{2l-1},y^O_{2l}]\|_{\rm HS}^2\right)^{1/2}
$$

and proves

$$
\operatorname{dist}(y,\mathcal F_{n,k}(R))^3
\le\sqrt{27/32}\,\sqrt{k}\,R\,\mathcal C_{k,n}(y),
\qquad |y|\le R.
$$

It also bounds the squared distance by the sum of the $k$ smallest spatial-Gram eigenvalues. Therefore, on the uniquely chosen shell $\mathcal A_j$, either condition

$$
\boxed{
\mathcal C_{k,n}(y)\le\frac{w_j^3}{R_*R_j\sqrt{k}}
\quad\text{or}\quad
\sum_{l=1}^k\lambda_l(G(y))\le w_j^2
}
\tag{33}
$$

places the configuration inside $\mathcal B_{n,k}$. Their union inherits (7)--(10) and (29)--(32), with no extra union factor. The paired commutator criterion may equivalently be divided by $(R_*R_j)^2$ to express a small angular defect; its threshold is now explicitly radius dependent. No derivative of a minimizing spatial rotation or a Gram eigenvector is taken.

At large child rank the absolute width has the radial powers

$$
w_j\ \text{of order}\ 
\epsilon_k\mathcal E^{-9/(2k)}
R_j^{1-18/k}(1+j)^{-9/k},
$$

apart from the exact finite-rank and $\vartheta$ factors already retained in (5). This asymptotic description is not used in the proof. It explains the difference between removing an all-radius tube and asserting a fixed angular-defect cutoff at arbitrarily large radius.

## Limits of the conclusion

The theorem removes the natural-radius ceiling for the specified commuting-pair and Gram-defect restrictions, including their contribution to the actual hard curvature current. It does not assume or establish a position moment for the full source.

The required tube shrinks strongly with radius, especially for one commuting pair. A fixed angular-defect threshold is not proved. The product of all geometric masks is not applied to the original coefficient, and no Hamiltonian or charge commutator for that new product is asserted. The all-radius gradient observation (25) is for the actual bounded-right-action families; it is not silently extended to an arbitrary first-order forced source.

Children below rank 400 and configurations outside the displayed regions remain. No sign or coercivity estimate for their surviving current has been established, so the finite-mass positive point-spectrum problem remains open.

## Exact verification scope

The accompanying standard-library Fraction certificate checks the complete finite-rank entropy polynomial, its positivity after the substitution $n=400+x$ with $x\ge0$, the width-exponent bounds, the squared low/high split factors, the dyadic summation constants, the weighted gradient constant, and the original-source current powers. It uses no matrix examples, numerical spectrum, or rank scan. The infinite-series bounds and the original-operator domain statements are proved analytically above; numerical samples are not substituted for those arguments.
