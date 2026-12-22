# Transverse Hardy control of the original quartic potential and all-rank current deletion

## Main result

The almost-commuting region can be observed in the original coordinates without an ambient-volume estimate. Freezing one matrix and applying Hardy only to off-block entries of its partners gives an explicit reciprocal moment of the **original BFSS quartic potential at every rank $n\ge2$**. It pays an all-radius portion of the actual hard curvature current, with no upper position moment and no new cutoff applied to the source.

Use the native normalization

$$
d=n^2-1,\qquad h=d^{-1},\qquad
r=|y|,\qquad \sigma=(1+r^2)^{1/2},
$$
$$
L_n=-h^2\Delta+2U_n+2\Phi_n\ge0,
\qquad
U_n=\frac d{2n}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
\qquad \|\Phi_n(y)\|\le4\sqrt2r.
\tag{1}
$$

Set

$$
B_n=8\sqrt2+\frac{h^2}{2}<13,
\qquad \mathcal H_n[u]=q_{L_n}[u]+B_n\|u\|^2.
$$

The principal form inequality is

$$
\boxed{
\int\frac{r^2}{\sigma U_n}|u|^2
\le d\,\mathcal H_n[u],
\qquad u\in Q(L_n),\quad n\ge2.
}
\tag{2}
$$

The singular multiplier is defined by monotone truncation, with its value on the Lebesgue-null common-commuting locus immaterial. The statement includes the full fermion space, physical gauge constraint, arbitrary Hilbert-valued spectators, and normalized source columns. It is proved below by elementary finite-dimensional spectral algebra and ordinary Euclidean Hardy; no rank-dependent geometric constant is left unevaluated.

The physical coordinates and bosonic potential are

$$
X=s_ny,\qquad s_n^2=dn^{-1/3},\qquad
L_n=\alpha_nH_n,\qquad \alpha_n=\frac2{dn^{1/3}},
$$
$$
V_{{\rm bos},n}(X)=dn^{1/3}U_n(y),\qquad
M_{n,\alpha}(X)^2=V_{{\rm bos},n}(X)I.
\tag{3}
$$

For $0<\epsilon\le1$, define the full all-radius region

$$
\boxed{
\mathcal Q_n(\epsilon)
=\left\{y:
U_n(y)\le
\frac{\epsilon^{4/3}n^{5/9}}d\,
r^{4/3}\sigma^{-2/3}
\right\}.
}
\tag{4}
$$

For every measurable scalar $0\le w\le1$, the original curvature density has the absolute bound

$$
\boxed{
\int_{\mathcal Q_n(\epsilon)}
\left|\left\langle u\Gamma_\alpha,
wM_{n,\alpha}u\right\rangle\right|
\le \epsilon^2n\,\mathcal H_n[u].
}
\tag{5}
$$

This uses the exact $|M|=\sqrt{V_{\rm bos}}$ identity. The radius dependence in (4) allows $U_n$ to grow like $r^{2/3}$ at large radius; a bound by $|X|^2$ would give a smaller region. There is no restriction to a fixed native ball or to large child ranks.

On the original forest source, take $\epsilon_N=N^{-1}$ and retain every nontrivial child $n_a\ge2$. The sum of the portions (5), on the actual noncommuting hard columns, is $O(N^{-1})$ in absolute size and **$O(N^{-1/2})$ relative to the original $q\asymp N^{-1/2}$ current**. The complete source and its leading current remain unchanged. More generally it is enough that $\epsilon_N^2N^{3/2}\to0$.

There is also an explicit full reciprocal moment for a single normalized pair commutator at every $n\ge3$. It supplies all-radius weighted observations and actual Dirichlet gaps. Its proof uses the same transverse mechanism, and its scope is stated separately below. In particular, no union over all spatial rotations is silently taken.

## Pinned inputs and scope

The original source unit remains read-only at [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). The normalization of $U_n$ is the one in [core-irreducible-fiber-inertia.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-irreducible-fiber-inertia.md); the exact physical curvature identity is retained from [physical-virial-domain.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/physical-virial-domain.md).

The [original-form Hardy globalization](https://github.com/TheorySwampland/research-atlas-cache/blob/a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-adaptive-inertia-endpoint/work/endpoint-hardy.md) gives

$$
\boxed{
h^2\|\nabla(\sigma^{-1/2}u)\|^2
\le\mathcal H_n[u].
}
\tag{6}
$$

It follows by the physical sine/cosine partition with one multiplier $\sigma^{-1/2}$, nonnegativity of the complementary physical form, and $r/\sigma\le1$. It holds on the original physical form domain; unweighted kinetic finiteness and an upper radius moment are not premises.

The immediately preceding [all-radius commuting-pair theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/8ba49a5d7cd510a2ccc0739afe1548b2253598a6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-normalized-source-all-radius/work/all-radius-commuting-pairs.md) fixes the hard-column/current transfer used here. That result uses volume and spectral observation and starts at child rank 400. The new estimates below use neither that onset nor its entropy cover. The original [hard-child energy theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md) remains the source of the actual hard-column energy budget.

The Euclidean transverse inequalities below hold on the full ambient coordinate space, with arbitrary Hilbert-valued multiplicity. Their energy upgrade uses (6) on the original physical gauge-invariant form domain and its nonnegative complementary physical form. No assertion about an unconstrained Hamiltonian realization is needed. A frozen spectral projection is used only inside a Fubini argument. Its derivative is never taken; no smooth gate is inferred from the argument.

## A cut that balances spectral gap and transverse dimension

Let $A$ be a nonzero traceless Hermitian $n\times n$ matrix. Write its ordered eigenvalues as $\lambda_1\le\cdots\le\lambda_n$, set

$$
g_j=\lambda_{j+1}-\lambda_j,\qquad
w_j=j(n-j),\qquad
\mathfrak m(A)=\max_{1\le j<n}w_jg_j.
\tag{7}
$$

At least one $g_j$ is positive. Select the smallest index attaining the maximum, and let $P_A$ be the spectral projection below that gap. The selected gap is strictly positive, so $P_A$ is unique as a projection even when eigenvalues within either block are repeated. This is a measurable choice depending only on $A$ and equivariant under color conjugation.

Define the explicit harmonic constant

$$
S_n=\frac2n\sum_{j=1}^{n-1}\frac1{j^2}
-\frac2{n^2}\sum_{j=1}^{n-1}\frac1j.
\tag{8}
$$

Then

$$
\boxed{\|A\|_{\rm HS}^2\le S_n\mathfrak m(A)^2,
\qquad 0<S_n<\frac{10}{3n}.}
\tag{9}
$$

Here is a complete verification. Since $A$ is traceless,

$$
\|A\|_{\rm HS}^2
=\frac1n\sum_{p<q}(\lambda_q-\lambda_p)^2.
$$

The bound $g_j\le\mathfrak m(A)/[j(n-j)]$ holds termwise, and every spectral difference is a sum of nonnegative gaps. Therefore the right side is at most $\mathfrak m(A)^2$ times the corresponding variance for the extremal gaps $1/[j(n-j)]$.

For arbitrary gaps $b_j$, the zero-mean cumulative spectrum has squared norm

$$
\sum_{j,k=1}^{n-1}
\frac{\min(j,k)[n-\max(j,k)]}{n}\,b_jb_k.
\tag{10}
$$

At $b_j=1/[j(n-j)]$, the summand for $j\le k$ becomes $1/[nk(n-j)]$. Thus this squared norm is

$$
\frac2n\sum_{k=1}^{n-1}\frac1k
\sum_{j=1}^k\frac1{n-j}
-\frac1n\sum_{k=1}^{n-1}\frac1{k(n-k)}
=S_n.
\tag{11}
$$

For clarity, the triangular harmonic identity used here is

$$
\sum_{k=1}^{m}\frac1k\sum_{\ell=m+1-k}^{m}\frac1\ell
=\sum_{k=1}^{m}\frac1{k^2}.
$$

The difference of the left sides at $m$ and $m-1$ is $1/m^2$: the two added edge sums are canceled by
$\sum_{k=1}^{m-1}1/[k(m-k)]=2H_{m-1}/m$. This proves the identity by induction, starting at $m=1$.

Finally,

$$
\sum_{j=1}^{\infty}\frac1{j^2}
<1+\sum_{j=2}^{\infty}\frac1{j^2-1/4}
=1+\sum_{j=2}^{\infty}
\left(\frac1{j-1/2}-\frac1{j+1/2}\right)
=\frac53.
\tag{12}
$$

This gives the strict upper bound in (9). Positivity follows directly from the positive variance in (10).

The dimension factor in (7) matters: a large gap with a very small block and a smaller gap with a much larger normal space can give different Hardy bounds. Estimating the gap and codimension separately would lose two powers of rank in the resulting pair reciprocal moment.

## Joint anchored transverse Hardy inequality

Freeze $A$, and let $B_1,\ldots,B_m$ be $m$ independent traceless Hermitian matrix coordinates, with

$$
m(n-1)>1.
\tag{13}
$$

For the cut selected in (7), of rank $k$, let

$$
Z_\ell=P_AB_\ell(1-P_A)+(1-P_A)B_\ell P_A,
\qquad Z=(Z_1,\ldots,Z_m).
$$

This is an orthogonal projection in the real Hilbert--Schmidt metric. The real dimension of each off-block space is $2k(n-k)$, and the joint dimension is

$$
c=2mk(n-k)>2.
$$

The commutator in an $A$-eigenbasis obeys

$$
\sum_{\ell=1}^m\|[A,B_\ell]\|_{\rm HS}^2
\ge g_k^2|Z|^2.
\tag{14}
$$

For completeness, ordinary Hardy in $\mathbb R^c$ follows by completing the square with the vector field $(c-2)Z/(2|Z|^2)$:

$$
\int\frac{|v|^2}{|Z|^2}
\le\frac4{(c-2)^2}\int|\nabla_Zv|^2.
\tag{15}
$$

The identity is first applied away from $Z=0$. Since $c>2$, a shrinking cutoff around zero has vanishing error on compact smooth tests, so no vanishing boundary condition is imposed at the off-block locus. Componentwise summation gives the same inequality for Hilbert-valued $v$.

Put

$$
A_{n,m}=\frac{S_n}{\left(m-\frac1{n-1}\right)^2}.
\tag{16}
$$

By (9), (14) and (15),

$$
\begin{aligned}
\int
\frac{\|A\|_{\rm HS}^2}
{\sum_{\ell=1}^m\|[A,B_\ell]\|_{\rm HS}^2}
|v|^2
&\le
\frac{4\|A\|_{\rm HS}^2}{g_k^2(2mk(n-k)-2)^2}
\int|\nabla_Zv|^2\\
&\le A_{n,m}\sum_{\ell=1}^m\int|\nabla_{B_\ell}v|^2.
\end{aligned}
\tag{17}
$$

Indeed, $w=k(n-k)\ge n-1$ and $wg_k=\mathfrak m(A)$, so

$$
\frac{4\|A\|^2}{g_k^2(2mw-2)^2}
\le\frac{S_nw^2}{(mw-1)^2}
\le A_{n,m}.
$$

Integrate (17) over $A$ and all spectator variables. Although the selected projection can jump, no derivative in the frozen $A$ variable occurs. The set $A=0$ has measure zero. This proves the full-space inequality with the displayed explicit constant.

To obtain the native weighted statement, use $v=\sigma^{-1/2}u$. Thus for distinct indices $i,j_1,\ldots,j_m$,

$$
\boxed{
\int
\frac{\|y_i\|_{\rm HS}^2}
{\sigma\sum_{\ell=1}^m\|[y_i,y_{j_\ell}]\|_{\rm HS}^2}
|u|^2
\le A_{n,m}\sum_{\ell=1}^m
\|\nabla_{y_{j_\ell}}(\sigma^{-1/2}u)\|^2.
}
\tag{18}
$$

For compact smooth tests this is ordinary Fubini. Equation (6) makes the damped gradients Cauchy along a sequence converging in the original physical form norm. Passing first with bounded truncations of the multiplier, and then by monotone convergence, proves (18) on all of $Q(L_n)$. This extension does not require $u$ to have an unweighted gradient in $L^2$.

## The original quartic reciprocal moment at all ranks

Use $m=8$ in (18), once for each anchor $i=1,\ldots,9$, and set

$$
S(y)=\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
\qquad S_i(y)=\sum_{j\ne i}\|[y_i,y_j]\|_{\rm HS}^2.
$$

Since $S_i\le S$,

$$
\frac{r^2}{S}
\le\sum_{i=1}^9\frac{\|y_i\|_{\rm HS}^2}{S_i}.
$$

The set $S=0$ is null: freeze $y_1\ne0$ and its positive selected gap. If $S=0$, all eight partner off-block coordinates vanish, a subspace of positive codimension. Fubini proves the assertion, and the omitted set $y_1=0$ is itself null.

Every coordinate gradient occurs exactly eight times after summing (18). Hence

$$
\int\frac{r^2}{\sigma S}|u|^2
\le8A_{n,8}\|\nabla(\sigma^{-1/2}u)\|^2.
\tag{19}
$$

As $U_n=dS/(2n)$, equations (6) and (19) give

$$
\int\frac{r^2}{\sigma U_n}|u|^2
\le16ndA_{n,8}\,\mathcal H_n[u].
\tag{20}
$$

The promised uniform coefficient follows without a rank scan. At $n=2$, (8) gives $S_2=1/2$, so

$$
16nA_{n,8}=\frac{16}{49}<1.
$$

For every $n\ge3$, use $nS_n<10/3$ and $8-1/(n-1)\ge15/2$:

$$
16nA_{n,8}
<\frac{16(10/3)}{(15/2)^2}
=\frac{128}{135}<1.
\tag{21}
$$

This proves (2). The exceptional normal dimension two of a single $2\times2$ pair causes no problem here: eight partners give normal dimension sixteen. The theorem is a joint statement about the original nine-field quartic potential, not a claim of an ordinary inverse-square inequality for one rank-two pair.

For a bounded form map $T$ from any parameter Hilbert space, (2) equivalently gives the positive-form inequality

$$
T^*\frac{r^2}{\sigma U_n}T
\preceq d\left(T^*L_nT+B_nT^*T\right).
\tag{22}
$$

In particular, on the whole original spectral space $\Pi_E=\mathbf1_{[0,E]}(L_n)$,

$$
\boxed{
\left\|\frac{r}{\sqrt{\sigma U_n}}\Pi_E\right\|^2
\le d(E+B_n).
}
\tag{23}
$$

No compact response, selected fermion state, or commutation of a localized Gram operator is needed for these estimates.

## Paying the curvature density by its actual quartic size

For $y\in\mathcal Q_n(\epsilon)$ with $rU_n>0$, equation (4) implies

$$
\frac{\sigma U_n^{3/2}}{r^2}
\le\frac{\epsilon^2n^{5/6}}{d^{3/2}}.
$$

Using (3), one obtains the pointwise domination

$$
\begin{aligned}
\mathbf1_{\mathcal Q_n(\epsilon)}\|M_{n,\alpha}(X)\|
&=\mathbf1_{\mathcal Q_n(\epsilon)}\sqrt d\,n^{1/6}\sqrt{U_n}\\
&\le\frac{\epsilon^2n}{d}\,
\frac{r^2}{\sigma U_n}.
\end{aligned}
\tag{24}
$$

The null sets at $rU_n=0$ do not change the integral; at $U_n=0$, the curvature itself vanishes. Right Clifford multiplication is unitary, so (2) and (24) prove (5), including an arbitrary preexisting scalar weight $0\le w\le1$.

An equivalent physical-coordinate condition is

$$
V_{{\rm bos},n}(X)
\le\epsilon^{4/3}n^{8/9}
\left(\frac{|X|}{s_n}\right)^{4/3}
\left(1+\frac{|X|^2}{s_n^2}\right)^{-1/3}.
\tag{25}
$$

The native version (4) keeps the scaling simpler. The width is explicit at each rank. This region is invariant under color conjugation and all spatial rotations because it is defined by the actual scalar potential and radius.

## The unchanged original hard current

Retain the original canonical coefficient and its full source equation,

$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,
\qquad \|\eta\|\le1,
\qquad E_0=q_{H_{\rm tot}}[\eta]
\le(q\|\eta\|+\|e_\alpha\|)^2.
\tag{26}
$$

In the prescribed mass window, $q\asymp N^{-1/2}$ and the original complete residual gives $E_0=O(N^{-1})$. All terminal patterns and continuous frame-label measures are retained. Use the actual ordinary hard projections

$$
C_a=1-P_{n_a,\tau_a},\qquad \tau_a=N^{-3},\qquad
u_{\pi,a}=C_a\eta_\pi.
$$

The pinned hard-child theorem gives

$$
d_a^{\rm Q}=\|Q_aP_a\|\le C\sqrt{\tau_a}/\mathfrak R_{n_a},
\quad \mathfrak R_{n_a}\ge1,
\quad \|[Q_a,C_a]\|\le2d_a^{\rm Q},
$$
$$
q_{H_a}[C_a\eta_\pi]
\le2q_{H_a}[\eta_\pi]
+8(d_a^{\rm Q})^2\|\eta_\pi\|^2.
\tag{27}
$$

Thus, writing

$$
\mathcal B_d=\sum_\pi\|\eta_\pi\|^2
\sum_{a\in\pi}(d_a^{\rm Q})^2=O(N^{-2}),
$$

one has

$$
\sum_{\pi,a}q_{H_a}[u_{\pi,a}]
\le2E_0+8\mathcal B_d.
\tag{28}
$$

The physical/native conversion in (3) gives

$$
n\alpha_n=\frac{2n^{2/3}}{n^2-1}\le\frac43,
\qquad n\ge2.
\tag{29}
$$

For instance $n^{2/3}\le n$ and $2n/(n^2-1)\le4/3$; the latter is equivalent to $(n-2)(2n+1)\ge0$ after multiplication by positive denominators.

Apply (5) to each hard column, with any already retained scalar $0\le w_{\pi,a}\le1$, and use $\sum_an_a\le N$. The all-rank bad current has the **absolute** estimate

$$
\boxed{
\begin{aligned}
J_{\rm bad}
&:=\sum_{\pi,a:n_a\ge2}
\int_{\mathcal Q_{n_a}(\epsilon_N)}
\left|\left\langle u_{\pi,a}\Gamma_\alpha,
w_{\pi,a}M_{a,\alpha}u_{\pi,a}\right\rangle\right|\\
&\le\epsilon_N^2\left[
\frac83E_0+\frac{32}{3}\mathcal B_d+13N\|\eta\|^2
\right].
\end{aligned}
}
\tag{30}
$$

Consequently

$$
\boxed{
\frac{J_{\rm bad}}q
\le C_{A,B}\epsilon_N^2
\left(N^{3/2}+N^{-1/2}+N^{-3/2}\right).
}
\tag{31}
$$

The choice $\epsilon_N=N^{-1}$ gives $J_{\rm bad}/q=O(N^{-1/2})$. More generally every $\epsilon_N=o(N^{-3/4})$ makes this current negligible relative to $q$. These statements include every child rank $n_a\ge2$ and every radius; no growing lower child-rank cutoff, matrix cap, or additional position moment is imposed.

The bad-region form is absolutely integrable and continuous on the original charge graph by (5), (27) and polarization. Its subtraction from the original signed weak hard current defines the retained current and agrees with complementary scalar restriction on the physical core. Thus an original leading current $q/3+o(q)$ remains on the complement of (4), with the new debit (31).

This is an observation of the unchanged source. It does not assert that multiplication of that source by the indicator of the complement preserves any charge domain or its forced equation, and it creates no new Ward flux. The reduction is compatible with the already published inertia and all-radius observations because $w_{\pi,a}$ can be any preexisting scalar restriction between zero and one.

## A single normalized pair: full reciprocal moment and actual Dirichlet gaps

For $n\ge3$, $m=1$ is allowed in (13). Define

$$
a_n=A_{n,1}=S_n\left(\frac{n-1}{n-2}\right)^2,
$$
$$
p_{ij}(y)=
\frac{\|[y_i,y_j]\|_{\rm HS}^2}
{\|y_i\|_{\rm HS}^2+\|y_j\|_{\rm HS}^2},
\qquad p_{ij}=0\text{ if }y_i=y_j=0.
\tag{32}
$$

This is a continuous, nonnegative, homogeneous quadratic function. Continuity at the zero pair follows, for example, from
$\|[A,B]\|_{\rm HS}\le2\|A\|_{\rm HS}\|B\|_{\rm HS}$. Apply (18) once with anchor $y_i$ and once with anchor $y_j$, then add. Their numerators add to the denominator in (32), while their differentiated coordinate directions are different. Thus

$$
\boxed{
\int\frac{|u|^2}{\sigma p_{ij}}
\le a_n\left(
\|\nabla_{y_i}(\sigma^{-1/2}u)\|^2
+\|\nabla_{y_j}(\sigma^{-1/2}u)\|^2
\right).
}
\tag{33}
$$

There is no factor two in front of $a_n$. If $E$ is any nonempty set of coordinate pairs with maximum graph degree $\Delta_E$, summing gives

$$
\boxed{
\int\frac1\sigma\sum_{\{i,j\}\in E}\frac1{p_{ij}}|u|^2
\le\Delta_Ea_nd^2\,\mathcal H_n[u].
}
\tag{34}
$$

A matching has $\Delta_E=1$; the set of all 36 coordinate pairs has $\Delta_E=8$. There is no factor proportional to the number of pairs beyond this precise gradient multiplicity.

For $\delta>0$, set

$$
\mathcal P_{n,E}(\delta)
=\{y:\min_{\{i,j\}\in E}p_{ij}(y)
\le\delta^2\sigma^{-3}\}.
$$

Then (34) proves the all-radius weighted observation

$$
\boxed{
\int\sigma^2\mathbf1_{\mathcal P_{n,E}(\delta)}|u|^2
\le K_{n,E}\delta^2\,\mathcal H_n[u],
\qquad K_{n,E}=\Delta_Ea_nd^2.
}
\tag{35}
$$

Indeed, $\sigma^2\mathbf1_{\mathcal P}\le
\delta^2\sigma^{-1}\sum_Ep_{ij}^{-1}$. This proves the finiteness of the weighted left side; it does not assume it.

The open strict-inequality region has an original physical Dirichlet realization, defined by closing compact physical tests supported there. Zero extension and (35) give the stronger weighted form gap

$$
q^D_{L_n}[u]+B_n\|u\|^2
\ge\frac1{K_{n,E}\delta^2}\int\sigma^2|u|^2.
$$

In particular,

$$
\boxed{
L^D_{n,\mathcal P^\circ}
\ge\left(\frac1{K_{n,E}\delta^2}-B_n\right)I.
}
\tag{36}
$$

This is an actual spatial gap with the full original fermion fiber retained. On the whole original low spectral space the corresponding observation is

$$
\|\sigma\mathbf1_{\mathcal P_{n,E}(\delta)}\Pi_{\Lambda}(L_n)\|^2
\le K_{n,E}\delta^2(\Lambda+B_n),
\tag{37}
$$

for every spectral energy cutoff $\Lambda\ge0$.

To put (35) directly on the same forest budget as (30), choose

$$
\delta_{n,E}(\epsilon)^2
=\frac{\epsilon^2n^{4/3}}{\Delta_Ea_nd^3}.
\tag{38}
$$

Since $s_n^2K_{n,E}\delta_{n,E}^2=\epsilon^2n$ and $\|M\|\le|X|^2\le s_n^2\sigma^2$, its bad current satisfies (30)--(31), restricted to $n_a\ge3$. This companion statement excludes a small normalized commutator for any prescribed coordinate pair, even when the other commutators and the total potential are large. It therefore supplies information not contained in (4).

The pair set is color-gauge invariant but refers to a fixed spatial frame. The same theorem is valid in every separately chosen fixed orthonormal frame. A union over the uncountable set of all spatial frames does not follow from (34). Averaging (35) over rotations is legitimate and gives an invariant averaged observation, but does not bound the indicator of the saturated union. At rank two the ordinary inverse pair moment is critical; no version of (33)--(38) is asserted there.

The original commutant-distance formulation is also valid. Let $\ell_A(B)$ be the Hilbert--Schmidt distance of $B$ to the commutant of $A$. If the eigenvalue multiplicities of $A$ are $m_1,m_2,\ldots$, its normal real dimension is $c(A)=n^2-\sum m_j^2$. Apply (15) to that whole normal space. Almost every traceless Hermitian $A$ has simple spectrum, hence $c(A)=n(n-1)$; the exceptional spectral-discriminant zero set has measure zero. Therefore, for $n\ge3$,

$$
\int\frac{|u|^2}{\sigma\ell_{y_i}(y_j)^2}
\le\frac4{[n(n-1)-2]^2}
\|\nabla_{y_j}(\sigma^{-1/2}u)\|^2.
$$

This is again an observation by Fubini, not a differentiation rule for the generally discontinuous commutant projection. The optimized positive-gap cut was used in (18) because it converts such transverse observation into a uniform estimate for the continuous normalized commutator without a minimum spectral-gap premise.

## What remains open

The new all-rank potential restriction (4) and the $n\ge3$ pair restriction (38) are necessary geometric conditions for a portion of current to remain significant. They do not prove that the complementary region has small current or positive physical spectral gap. The existing negative comparison fibers do not contradict these inequalities, because a multiplication fiber has no normal kinetic energy and is not an admissible spatial source.

The result does not eliminate the possible exact positive point witness of the original problem. It replaces a large-rank, entropy-based obstruction on selected thin families by an elementary all-rank reciprocal estimate tied to the actual quartic potential and curvature current. The unresolved task is to control the remaining source on the complement, retaining its physical angular and fermionic constraints.

The accompanying exact certificate checks the harmonic-coefficient algebra, the universal all-rank constants, the native/physical exponents, and the source-current budget. It does not substitute arithmetic for the Hardy, Fubini, form-domain, or actual-source arguments above.
