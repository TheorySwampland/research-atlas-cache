# Radially weighted canonical smoothing and a completed Gram inverse

## Result and its precise scope

Smooth canonical energy filtering preserves every fixed polynomial radius weight. A completed Gram operator can then be inverted without introducing a sharp physical band projection. This gives an actual Hamiltonian-graph coefficient, a radially weighted return map, and an inverse-square tangential canonical residual. The full normal residual still has only one inverse radius. For the complete radial Clifford primitive, its actual mixed intertwiner nevertheless pays the residual pairing by $C_N/R$, without a position moment.

The distinction matters. The exact band isometry in the preceding [compatible-range attempt](https://github.com/TheorySwampland/research-atlas-cache/tree/a8280b26460ecfacf949439fa66c53cbcd6ff647/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-compatible-range-transverse-current) uses a sharp input-band Gram. No radial weighted bound for that particular inverse is claimed here. Instead, the present inverse acts on the full physical input space, with smooth energy buffers. Its canonical output leg is nearly isometric on the interior band; an explicitly identified auxiliary physical leg makes the completion exactly isometric. The auxiliary leg is a bookkeeping dilation, not a new canonical reduction of the original physical dynamics.

All source inputs are pinned to [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). The full-root map used for the stronger weighted-module conclusions below is exactly the one in [stopped-physical-range-current.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-physical-range-current.md), including its actual universal auxiliary refinement when present. It is not silently identified with a different forest map or with the preceding graph-gated coefficient. Every inherited connection entry remains in its original order.

## 1. Actual source inputs and weighted notation

Let $Q_\alpha^2=H_0$ be the original physical charges and let $T_\alpha^2=H_1$ be the ordinary canonical charges on the actual retained coefficient family. Their complete analysis, retained correction, and corrected error are

$$
F:\mathcal H_0\longrightarrow\mathcal H_1,\qquad
D=I-F^*F\ge0,\qquad
E_\alpha=(T_\alpha+B_\alpha)F-FQ_\alpha.
\tag{1}
$$

The input and output radii are

$$
\Omega_i=(R^2+\rho_i^2)^{1/2}\ge R,\qquad i=0,1.
\tag{2}
$$

They include every current physical core and free center. All Hilbert spaces retain their actual direct sums, continuous labels, physical constraints, fermions, and graded embeddings.

Write $K\in\mathcal R_s$ when, for each fixed real $p$ needed in a statement,

$$
\|\Omega_{\rm out}^{p+s}K\Omega_{\rm in}^{-p}\|
\le C_{p,K}<\infty .
\tag{3}
$$

A bounded extension of this expression is meant. Adjoints retain the same order by replacing $p$ by $-p-s$. Products add orders. Larger orders imply smaller orders, with the corresponding power of $R^{-1}$. Constants may depend on rank and the chosen smooth filters; no rank-uniform estimate is implicit.

For smooth compact physical energy filters $a,b$, the pinned [physical range theorem, equations (6)--(7)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-physical-range-current.md#weighted-operator-accounting) supplies

$$
F,F^*,a,b,Q_\alpha b\in\mathcal R_0,\qquad
B_\alpha\in\mathcal R_1,
$$
$$
Db\in\mathcal R_{3/2},\qquad
E_\alpha b\in\mathcal R_{5/2},\qquad
aF^*B_\alpha Fb\in\mathcal R_{5/2}.
\tag{4}
$$

These are analytic source inputs. In particular the last assertion is a two-sided filtered compression, not a statement that $B_\alpha F$ has order $5/2$. The complete correction includes the common-band diagonals and inherited mixed kernels.

The original [recursive source theorem, equations (4), (11)--(14)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/recursive-eigenstate-source.md) gives the critical weighted connection and radius-transport bounds. The stronger smooth-module statements in (4) come from the ordered full-root construction; they are not inferred from a point-multiplet source alone.

The finite-commutator Gram theorem in Sections 2--4 needs only the actual gated radius geometry, smooth filters, and a positive unweighted Gram lower bound. Thus that part also applies to the preceding original forest. If one uses only its all-form capture with order $1/2$, the later conclusion $N-I\in\mathcal R_{3/2}$ must be replaced by order $1/2$. The stronger tangential statements below use the full inputs (4).

## 2. Smooth canonical filters: a separate radial calculus

Both a physical charge and an ordinary canonical total charge have a bounded constant first-order Clifford symbol. For a scalar Lipschitz multiplier $f$ their commutators satisfy

$$
\|[T,f]\|\le v\|\nabla f\|_\infty,
\tag{5}
$$

and the same estimate holds for $Q$. One may retain any common upper bound $v$ for the fixed physical kinetic normalization. The multiplication potentials do not contribute to (5). The total radius is gauge invariant, so these commutators preserve the physical subspaces.

Let $g\in C_c^\infty(\mathbb R)$ and use the Fourier convention

$$
g(T)=\frac1{2\pi}\int_{\mathbb R}\widehat g(t)e^{itT}\,dt.
$$

For each integer $j\ge1$,

$$
\boxed{
\|\operatorname{ad}_{\Omega}^{j}g(T)\|
\le
M_j(g):=\frac{v^j}{2\pi}
\int_{\mathbb R}|t|^j|\widehat g(t)|\,dt .
}
\tag{6}
$$

Here $\operatorname{ad}_{\Omega}K=[\Omega,K]$ is a bounded weak commutator, equivalently membership in the corresponding $C^j(\Omega)$ class. It is not merely a form calculated on an unspecified small core.

To prove (6), first use bounded smooth truncations of $\Omega$. The first commutator with $T$ is bounded by $v$, and its next commutator with the scalar $\Omega$ is zero. Iterated Duhamel therefore gives

$$
\|\operatorname{ad}_{\Omega}^{j}e^{itT}\|
\le (v|t|)^j.
\tag{7}
$$

The truncations can be removed on the charge core and then in the bounded weak-commutator formulation. Integrating the norm-convergent Fourier representation proves (6). No old physical-filter estimate has been reassigned to the canonical operator.

There is also a convenient propagation estimate. For every fixed real $p$,

$$
\boxed{
\|\Omega^p e^{itT}\Omega^{-p}\|
\le (1+v|t|/R)^{|p|}.
}
\tag{8}
$$

For positive integral $p$, differentiate the weighted norm using
$[T,\Omega^p]$ and induct on $p$; the binomial expansion gives the displayed bound. Interpolation between integral powers gives positive real $p$, and adjoints give negative $p$. Bounded truncations justify each step before passing to the closed weighted domains. Hence

$$
\|\Omega^p g(T)\Omega^{-p}\|
\le \frac1{2\pi}\int|\widehat g(t)|
(1+v|t|/R)^{|p|}\,dt .
\tag{9}
$$

For a smooth energy filter $k$, take $g(t)=k(t^2)$. This proves $k(H_1)\in\mathcal R_0$, independently for the ordinary canonical Hamiltonian. The same argument applies to $T_\alpha k(H_1)$ and $H_1k(H_1)$ whenever their charge profiles are smooth and compact. For a profile scaled to charge width $\lambda$, the $j$th moment in (6) scales as $\lambda^{-j}$. Thus the relevant scale is the explicitly visible ratio $(R\lambda)^{-1}$.

### The real forest also has finite radius commutators

The gated local extractions satisfy the exact radius identity

$$
\Omega_{\rm in}^2-\Omega_{\rm out}^2=|t|^2\le4
\tag{10}
$$

on each exterior kernel, with equality of the radii on the retained core. This is [adaptive-forest-frame.md, equations (17)--(20)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/adaptive-forest-frame.md#total-radius-under-a-split).

For one local analysis $G$, the kernel of its mixed commutator
$\Omega_{\rm out}G-G\Omega_{\rm in}$ is multiplied by
$\Omega_{\rm out}-\Omega_{\rm in}$, whose absolute value is at most $2/R$.
The same gated-fiber and scalar-frame Cauchy--Schwarz estimate that proves the source's weighted contraction bounds therefore gives, for every integer $j\ge0$,

$$
\|\delta_\Omega^jG\|\le(2/R)^j,\qquad
\delta_\Omega G=\Omega_{\rm out}G-G\Omega_{\rm in}.
$$

Composition through $m$ actual stages and the mixed Leibniz identity yield

$$
\boxed{
\|\delta_\Omega^jF\|\le (2m/R)^j .
}
\tag{11}
$$

Adjoints have the same bounds. Radius-preserving coordinate changes, scalar phases, and the original even fermion implementations do not change this calculation. This is a property of the actual gated kernels; radial support alone for an arbitrary bounded integral operator would not justify the Cauchy--Schwarz step.

## 3. A canonical high-filter error of exactly the available order

Choose real smooth physical filters $0\le a,b\le1$, with $b=1$ on the spectral support of $a$. Choose a real smooth canonical filter $0\le k\le1$ which equals one on an open neighborhood of that physical energy support. The filters act on different operators:

$$
a=a(H_0),\qquad b=b(H_0),\qquad k=k(H_1).
\tag{12}
$$

Choose their transition profiles so that

$$
c=(1-a^2)^{1/2},\qquad
\ell=(1-k^2)^{1/2}
\tag{13}
$$

are smooth functions of energy as well; cosine/sine transition profiles provide this. Although $c$ and $\ell$ equal one at high energy, their differences from one have compact charge profiles, so (6)--(9) still apply.

Set

$$
R_\alpha=(T_\alpha F-FQ_\alpha)b
=E_\alpha b-B_\alpha Fb\in\mathcal R_1.
\tag{14}
$$

The canonical tail is

$$
\boxed{
W=(1-k)Fa\in\mathcal R_1,\qquad
L=\ell Fa\in\mathcal R_1 .
}
\tag{15}
$$

Here is a direct proof that avoids sharp output spectral projections. Write $g(t)=k(t^2)$ and use $g(Q_\alpha)a=a$. Duhamel gives, initially on the physical charge domain,

$$
(1-k)Fa
=
-\frac{i}{2\pi}\int_{\mathbb R}\widehat g(t)
\int_0^t
e^{i(t-s)T_\alpha}R_\alpha e^{isQ_\alpha}a\,ds\,dt.
\tag{16}
$$

The filter $b$ in (14) may be inserted because it is one on the support of $a$. The ordinary all-form source ensures the required domain mapping before Duhamel is applied. Equations (8)--(9) show that (16) converges in every norm
$\|\Omega_1^{p+1}(\,\cdot\,)\Omega_0^{-p}\|$.
For example its bound is at most

$$
\frac{C_{p,R_\alpha}C_{p,a}}{2\pi}
\int_{\mathbb R}|t|\,|\widehat g(t)|
(1+v|t|/R)^{|p+1|+|p|}\,dt.
\tag{17}
$$

Apply the same argument to the compact charge profile
$1-\ell(t^2)$, which is also one on the support of $a$, to obtain the assertion about $L$.

This proves a genuine weighted mapping for a smooth canonical filter. It does not promote the order in (14): the retained $B_\alpha Fb$ still contributes only one inverse radius. Spectral separation supplies finite filter constants, not an additional power of the position weight.

## 4. Complete the Gram before taking its inverse

Define on the full original physical Hilbert space

$$
X=kFa,\qquad
A=I-a^2+X^*X,\qquad
N=A^{-1/2}.
\tag{18}
$$

The exact identity is

$$
\boxed{
I-A=aDa+L^*L .
}
\tag{19}
$$

Consequently $A\le I$. Let

$$
\delta=\|aDa\|+\|L\|^2<1,\qquad a_0=1-\delta.
\tag{20}
$$

Then $a_0I\le A\le I$. Condition (20) is an ordinary unweighted, directly checkable lower-bound condition. It uses the source capture and source tail bounds at the selected frame; it is not a weighted inverse assumption. For instance, bounds
$\|\Omega_0^{3/2}aDa\|\le C_D$ and
$\|\Omega_1L\|\le C_L$ give the sufficient criterion
$C_DR^{-3/2}+C_L^2R^{-2}<1$.
Any uniformity in the external floor used to enforce this criterion must come from the corresponding retained source budgets; no new rank-growth bound for their constants is assumed here.

### A quantitative inverse lemma

For clarity, the lemma needed here is valid for any positive bounded $A$ satisfying (20) and $A\in C^\infty(\Omega_0)$. Put
$L_j=\|\operatorname{ad}_{\Omega_0}^jA\|$.
For $j\ge1$,

$$
\begin{aligned}
\|\operatorname{ad}_{\Omega_0}^jN\|
\le M_j^N
:={}&
\sum_{r=1}^j
\frac{\binom{2r}{r}}{4^r}\,
a_0^{-r-1/2}\\
&\times
\sum_{\substack{j_1+\cdots+j_r=j\\j_i\ge1}}
\frac{j!}{j_1!\cdots j_r!}
L_{j_1}\cdots L_{j_r}.
\end{aligned}
\tag{21}
$$

Also $M_0^N=a_0^{-1/2}$. In particular,

$$
\begin{aligned}
M_1^N&=\tfrac12a_0^{-3/2}L_1,\\
M_2^N&=\tfrac12a_0^{-3/2}L_2
+\tfrac34a_0^{-5/2}L_1^2,\\
M_3^N&=\tfrac12a_0^{-3/2}L_3
+\tfrac94a_0^{-5/2}L_1L_2
+\tfrac{15}{8}a_0^{-7/2}L_1^3.
\end{aligned}
\tag{22}
$$

For each integer $j\ge0$,

$$
\boxed{
\|\Omega_0^{\pm j}N\Omega_0^{\mp j}\|
\le
\sum_{r=0}^j\binom jr R^{-r}M_r^N .
}
\tag{23}
$$

Interpolation gives the corresponding real powers. Thus $N$ and
$N^{-1}=A^{1/2}$ preserve every fixed radius-weighted domain.

To prove the lemma, write

$$
N=\frac1\pi\int_0^\infty
t^{-1/2}(A+t)^{-1}\,dt .
$$

The $j$th commutator of the resolvent is the sum over the ordered compositions in (21), with $r+1$ resolvent factors and coefficient
$(-1)^rj!/(j_1!\cdots j_r!)$. The scalar integral is

$$
\frac1\pi\int_0^\infty
\frac{t^{-1/2}}{(a_0+t)^{r+1}}\,dt
=
\frac{\binom{2r}{r}}{4^r}a_0^{-r-1/2}.
\tag{24}
$$

All these integrals converge in norm. Bounded weak commutator calculus then gives $N\in C^j(\Omega_0)$ and preservation of $D(\Omega_0^j)$. The identity

$$
\Omega_0^jN\Omega_0^{-j}
=
\sum_{r=0}^j\binom jr
\operatorname{ad}_{\Omega_0}^r(N)\Omega_0^{-r}
$$

proves (23), and self-adjointness gives its negative-weight version. Spectral truncation followed by three-lines interpolation proves the fractional-domain statements. Applying the same reasoning to $(A+t)^{-1}$, or using $A^{1/2}=AN$, gives the assertion for $N^{-1}$.

In the actual application, (6), (11), and the Leibniz rule verify all commutator hypotheses for (18). Thus this argument does not need smallness of
$\|\Omega_0^p(I-A)\Omega_0^{-p}\|$.
For a completely explicit finite set of constants, if
$a_j=\|\operatorname{ad}_{\Omega_0}^ja\|$,
$k_j=\|\operatorname{ad}_{\Omega_1}^jk\|$, and
$f_j=(2m/R)^j$, one may use

$$
x_j=
\sum_{r+s+t=j}\frac{j!}{r!s!t!}k_rf_sa_t,\qquad
L_j\le\sum_{r=0}^j\binom jr
(a_ra_{j-r}+x_rx_{j-r}),\quad j\ge1.
\tag{25}
$$

The zeroth filter norms are at most one. No label-count factor appears.

From (4), (15), and (19),

$$
I-A\in\mathcal R_{3/2}.
$$

The inverse lemma and the resolvent difference formula therefore yield

$$
\boxed{N-I\in\mathcal R_{3/2}.}
\tag{26}
$$

For example insert $(I-A)$ into

$$
N-I=
\frac1\pi\int_0^\infty
\frac{t^{-1/2}}{1+t}(A+t)^{-1}(I-A)\,dt.
$$

The weighted resolvent bounds just proved justify the integral in each required $\mathcal R_{3/2}$ norm. If the available capture order is only $s>0$, the same proof gives
$N-I\in\mathcal R_{\min(s,2)}$.

## 5. The actual canonical graph leg and the small completion leg

Define

$$
J=XN=kFaN,\qquad V=cN,\qquad
\mathbb U=\begin{pmatrix}J\\V\end{pmatrix}.
\tag{27}
$$

Then, exactly,

$$
\boxed{\mathbb U^*\mathbb U=I,\qquad
J^*J=I-V^*V.}
\tag{28}
$$

The second target space in (27) is the original physical Hilbert space with its original charge. It is explicitly retained as an auxiliary leg; it is not identified with a free product or silently inserted into the old canonical coefficient family.

Let $b_{\rm in}(H_0)$ be smooth and supported strictly inside the plateau where $a=1$. Then $cb_{\rm in}=0$, and

$$
\boxed{
Vb_{\rm in}=c(N-I)b_{\rm in}\in\mathcal R_{3/2},
\qquad
b_{\rm in}(I-J^*J)b_{\rm in}\in\mathcal R_3 .
}
\tag{29}
$$

Thus on an interior physical band the canonical leg loses only the square of the explicitly weighted completion leg. For a unit vector $u$ in that band,
$\|Vu\|\le C R^{-3/2}$ and
$1-\|Ju\|^2\le C^2R^{-3}$.
These estimates do not claim a radius moment of $u$.

The weighted difference from the actual analyzed coefficient is

$$
Jb_{\rm in}-Fb_{\rm in}
=
kFa(N-I)b_{\rm in}+(k-1)Fb_{\rm in}
\in\mathcal R_1 .
\tag{30}
$$

It is the canonical filtering term, rather than the Gram inverse, which limits this conclusion to one inverse radius.

The canonical leg is a genuine graph map:
$J\mathcal H_0\subset D(H_1)$ and $H_1J$ is bounded, since the leftmost $k(H_1)$ has compact energy support. The completion leg maps $D(H_0)$ into itself. Indeed $N-I=(I-A)f(A)$ for a function $f$ smooth on $[a_0,1]$, while $I-A$ has a left factor $a(H_0)$ by (19). Hence $H_0(N-I)$ is bounded. These observations also prove the graph-domain statement on every interior band.

All maps are even and preserve the physical constraints. Their right Clifford action remains unchanged. A subsequent spatial graph gate has not been applied in this theorem. The preceding simultaneous good-inertia support is therefore not claimed for $J$.

## 6. An inverse-square tangential residual after canonical filtering

The improvement is a statement about the actual return map, not the full normal source. Define

$$
\mathbb T_\alpha=T_\alpha\oplus Q_\alpha,\qquad
\mathbb X=\begin{pmatrix}X\\c\end{pmatrix},\qquad
\mathbb E_\alpha
=\mathbb T_\alpha\mathbb X-\mathbb XQ_\alpha
=\begin{pmatrix}k(E_\alpha-B_\alpha F)a\\0\end{pmatrix}.
\tag{31}
$$

The complete first-order error satisfies
$\mathbb E_\alpha\in\mathcal R_1$.
Its tangential compression has the stronger order

$$
\boxed{
S_\alpha:=\mathbb X^*\mathbb E_\alpha
=aF^*k^2(E_\alpha-B_\alpha F)a
\in\mathcal R_2 .
}
\tag{32}
$$

The corrected-error term has order $5/2$. For the remaining term use the exact decomposition

$$
aF^*k^2B_\alpha Fa
=
aF^*B_\alpha Fa
-aF^*(1-k^2)B_\alpha Fa .
\tag{33}
$$

The first term is in $\mathcal R_{5/2}$ by the original filtered-normality theorem. Since $(1-k^2)Fa=(1+k)W\in\mathcal R_1$, the second term is in $\mathcal R_2$. Its operator order is not changed.

The charge commutator of the completed Gram is

$$
\boxed{
[Q_\alpha,A]=S_\alpha-S_\alpha^*
\in\mathcal R_2 .
}
\tag{34}
$$

It first holds on the original charge domain. The bounded right side proves domain preservation. The same resolvent formula as above, now with the bounded insertion $[Q_\alpha,A]$, gives

$$
[Q_\alpha,N]\in\mathcal R_2.
\tag{35}
$$

Consequently

$$
\mathbb T_\alpha\mathbb U-\mathbb UQ_\alpha
=
\mathbb E_\alpha N+\mathbb X[Q_\alpha,N]
\in\mathcal R_1,
\tag{36}
$$

but its exact isometric contraction is

$$
\boxed{
K_\alpha
:=\mathbb U^*\mathbb T_\alpha\mathbb U-Q_\alpha
=NS_\alpha N+A^{1/2}[Q_\alpha,N]
\in\mathcal R_2 .
}
\tag{37}
$$

The expression extends to a bounded self-adjoint operator. It uses the common ordinary input charge domain, the just-proved domain preservation of $N$, and the isometry (28). Each of the sixteen charges obeys the same statement with the same left map.

The canonical leg alone retains the useful ordered estimate

$$
\boxed{
J^*(T_\alpha J-JQ_\alpha)\in\mathcal R_2 .
}
\tag{38}
$$

Indeed subtract the completion-leg contribution
$V^*(Q_\alpha V-VQ_\alpha)
=Nc^2[Q_\alpha,N]\in\mathcal R_2$
from (37). No assertion that $J^*J$ commutes with $Q_\alpha$ is used.

The complete connection also has an inverse-square canonical compression:

$$
\boxed{J^*B_\alpha J\in\mathcal R_2.}
\tag{39}
$$

To check it directly, write $X=Fa-W$ and expand

$$
X^*B_\alpha X
=
aF^*B_\alpha Fa
-W^*B_\alpha Fa
-aF^*B_\alpha W
+W^*B_\alpha W .
$$

The four orders are $5/2,2,2,3$ respectively. Sandwiching by $N\in\mathcal R_0$ proves (39). Self-adjointness does not cancel the two order-two cross terms.

For an actual exact original multiplet,
$Q_\alpha\Psi=q\Psi\Gamma_\alpha$,
the new canonical coefficient $J\Psi$ therefore has the ordered source property

$$
\Omega_0^2
J^*(T_\alpha J\Psi-qJ\Psi\Gamma_\alpha)
\in L^2,
\tag{40}
$$

while the unreturned canonical residual is controlled only with $\Omega_1$. The constants in these statements are finite filter-dependent constants at the chosen rank and frame. They are not a rank-uniform spectral modulus, and no new leading-current transfer is inferred from (40).

## 7. The total radial Clifford primitive is a controlled exception

There is one linear primitive for which the actual kernel geometry and the original signed Ward form supply the missing intertwiner. Define, on each complete input or output configuration,

$$
Y_{i,\alpha}=i[Q_{i,\alpha},\rho_i^2/2],
\qquad Q_{0,\alpha}=Q_\alpha,\quad Q_{1,\alpha}=T_\alpha.
$$

It includes every child coordinate and every free-center coordinate, with the actual graded Clifford convention. The original normalization gives

$$
Y_{i,\alpha}^2=\rho_i^2I/2,\qquad
\|\Omega_i^{-1}Y_{i,\alpha}\|\le2^{-1/2}.
\tag{41}
$$

The canonical source result proved below is

$$
\boxed{
Y_{1,\alpha}J-JY_{0,\alpha}\in\mathcal R_0.
}
\tag{42}
$$

It is specific to this complete radial Clifford contraction. It is not a claim for a child-only, free-center-only, masked, or arbitrary linearly growing multiplier.

### 7.1 The primitive really intertwines the retained fermions

The exact source slice, including its fermions, is required here. [block-line-projection.md, equations (8)--(16)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/block-line-projection.md#exact-slice) writes $X=b+t$, $t_e=0$, with the orthogonal fast/slow color Clifford variables $\theta_f,\theta_s$. Its unitary pullback includes the scalar half-density and the actual gauge-equivariant fermion representation. The principal sliced charge contains both the missing fast momentum and the slow derivative correction. Taking its commutator with $(|b|^2+|t|^2)/2$ cancels those two extra terms exactly.

Indeed, in the notation of that source, $K_i=\operatorname{ad}(b_i)|_{\mathfrak n}$ is skew-adjoint, $w_A=-K_e^{-1}n_A$, and invariance of the trace bracket gives

$$
\left\langle n_A,-K_e^{-1}\sum_{r\ne e}K_rt_r\right\rangle
-\sum_{r\ne e}\langle[w_A,t_r],b_r\rangle=0.
\tag{43}
$$

All multiplication potentials commute with the scalar quadratic radius. Therefore the exact sliced radial primitive is

$$
U_{\rm slice}Y_{\rm in,\alpha}U_{\rm slice}^{-1}
=Y_{\rm slow,\alpha}(b)+Y_{\rm fast,\alpha}(t),
\qquad
Y_{\rm fast,\alpha}(t)^2=|t|^2I/2 .
\tag{44}
$$

The formula holds for each original charge label: the exact slice coefficients are linear in its spinor label, and no chart-dependent charge is substituted.

The actual common section is $J_{\rm fast}\eta=\chi_{\rm fast}\eta$ in the fast/slow fermion tensor decomposition. Its even fast parity is proved in [recursive-common-frame.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/recursive-common-frame.md#single-block-input-and-parity) and retained by [common-fast-band.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/common-fast-band.md). Thus its contraction intertwines the retained odd Clifford variables with their original grading. The scalar gates, phase, collar, and common spectral cutoff do not alter this identity.

For the actual local extraction in [ancestor-adapted-frame.md, equation (13)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/ancestor-adapted-frame.md#fast-extraction-and-collar), the exterior error is exactly the contraction of
$-Y_{\rm fast,\alpha}(t)$ on the original gate $|t|\le2$. The core error is zero, and unchanged spectators pass through by even parity. Hence

$$
\|Y_{\rm out,\alpha}G-GY_{\rm in,\alpha}\|\le\sqrt2 .
$$

The same gated-fiber Cauchy--Schwarz proof works with every fixed radius-weight variant. Telescoping the actual $m$ stages proves

$$
\boxed{
D_{F,\alpha}:=Y_{1,\alpha}F-FY_{0,\alpha}\in\mathcal R_0,
\qquad \|D_{F,\alpha}\|\le\sqrt2\,m .
}
\tag{45}
$$

In particular this conclusion uses the actual fermion and principal-symbol identification, not just the scalar identity for the two radii.

### 7.2 Smooth energy filters have bounded primitive commutators

For either original physical or complete canonical space, the signed Ward identity is

$$
C_\alpha:=i[H,Y_\alpha]=Q_\alpha-3M_\alpha .
\tag{46}
$$

The identity and its normalization are pinned to [stopped-soft-current-cancellation.md, equations (8) and (11)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md), and the signed charge-form extension is the one in [physical-charge-form-envelope.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/physical-charge-form-envelope.md). Summing that form estimate over the finite rank budget gives, on the whole actual canonical family as well,

$$
|C_\alpha[u,v]|
\le C_N\|(H+1)^{1/2}u\|
       \|(H+1)^{1/2}v\|.
\tag{47}
$$

Its finite constant is independent of the number of labels. No absolute-curvature form estimate is substituted for the signed one.

The form-domain statement can be proved directly. The multiplication group $e^{itY_\alpha}$ preserves the smooth compact physical core: $Y_\alpha$ is smooth and gauge invariant. For a core vector, differentiating its energy and using (47) gives

$$
q_H[e^{itY_\alpha}u]+\|u\|^2
\le e^{C_N|t|}(q_H[u]+\|u\|^2).
$$

Closure and core approximation extend the group to the form domain, strongly continuously there. Polarization of the differentiated identity proves the form $C^1(Y_\alpha)$ resolvent relation

$$
[Y_\alpha,(H-z)^{-1}]
=-i(H-z)^{-1}C_\alpha(H-z)^{-1}.
\tag{48}
$$

The central insertion is a form from $Q(H)$ to its dual. This reasoning does not require $Y_\alpha$ to preserve the Hamiltonian operator domain.

The same relation is radially weighted. On the compact core, $M_\alpha$ commutes with the scalar radius and

$$
\Omega^p C_\alpha\Omega^{-p}
=C_\alpha+K_{p,\alpha},\qquad
\|K_{p,\alpha}\|\le |p|v/R .
$$

Thus this conjugated form has the same charge-form bound, with the displayed bounded addition. All fixed weighted charge resolvents follow from (8) and their Laplace representation. Factor
$H-z=(Q_\alpha-\sqrt z)(Q_\alpha+\sqrt z)$.
On a fixed compact set of $\operatorname{Re}z$, with $0<|\operatorname{Im}z|\le1$, the resulting weighted resolvents from $L^2$ to $Q(H)$ have a polynomial bound in $|\operatorname{Im}z|^{-1}$. A safe bound, for $j=\lceil|p|\rceil$, has exponent $2(j+1)$. The adjoint bound supplies the matching map from the form dual to $L^2$ on the left of (48). Hence the weighted right side of (48) has a safe exponent $4(j+1)$.

For a smooth compact energy function, take a compact almost-analytic extension of order greater than $4(j+1)+1$ and integrate (48). The scalar Cauchy--Green identity, followed by the spectral theorem, proves the functional-calculus formula; its extra powers of $|\operatorname{Im}z|$ make the weighted integral norm convergent. This proves

$$
\boxed{
[Y_\alpha,a(H)]\in\mathcal R_0.
}
\tag{49}
$$

The argument applies independently to the physical and the ordinary canonical Hamiltonian, and also to a smooth filter equal to a constant outside a compact energy interval. It uses the original signed Ward form and its domain proof, rather than assuming an a priori primitive commutator.

### 7.3 Pass through the completed inverse and pay the special pair

Equations (45) and (49) give

$$
Y_{1,\alpha}X-XY_{0,\alpha}
=[Y_{1,\alpha},k]Fa+kD_{F,\alpha}a
+kF[Y_{0,\alpha},a]\in\mathcal R_0.
$$

Apply the same calculation to the explicit completion
$\mathbb X=(X,c)^t$. The exact Gram identity is

$$
[Y_{0,\alpha},A]
=\mathbb X^*(\mathbb Y_\alpha\mathbb X-\mathbb XY_{0,\alpha})
-(\mathbb Y_\alpha\mathbb X-\mathbb XY_{0,\alpha})^*\mathbb X,
\quad
\mathbb Y_\alpha=Y_{1,\alpha}\oplus Y_{0,\alpha}.
$$

Its right side belongs to $\mathcal R_0$. The inverse-resolvent argument from Section 4 gives $[Y_{0,\alpha},N]\in\mathcal R_0$. Thus

$$
D_{J,\alpha}:=Y_{1,\alpha}J-JY_{0,\alpha}
=(Y_{1,\alpha}X-XY_{0,\alpha})N
+X[Y_{0,\alpha},N]\in\mathcal R_0,
$$

which proves (42), including its closed-domain interpretation.

Let

$$
e_{J,\alpha}=T_\alpha J-JQ_\alpha,\qquad
s_{J,\alpha}=J^*e_{J,\alpha}.
$$

Sections 5--6 prove $e_{J,\alpha}\in\mathcal R_1$ and
$s_{J,\alpha}\in\mathcal R_2$. For arbitrary input vectors $u,v$, define the canonical linear-primitive pairing by weighted duality:

$$
\mathfrak p_\alpha[u,v]
=
\left\langle
\Omega_1^{-1}Y_{1,\alpha}Ju,\
\Omega_1e_{J,\alpha}v
\right\rangle .
$$

It is well defined even when $Y_{1,\alpha}Ju$ is not in $L^2$. On weighted-domain cores, (42) gives the exact identity

$$
\mathfrak p_\alpha[u,v]
=
\left\langle\Omega_0^{-1}Y_{0,\alpha}u,\
\Omega_0s_{J,\alpha}v\right\rangle
+\langle D_{J,\alpha}u,e_{J,\alpha}v\rangle .
$$

Both sides are bounded forms on the unweighted input Hilbert space, so the identity extends by density. In particular,

$$
\boxed{
|\mathfrak p_\alpha[u,v]|
\le
\frac{
2^{-1/2}\|\Omega_0^2s_{J,\alpha}\|
+\|D_{J,\alpha}\|\,\|\Omega_1e_{J,\alpha}\|
}{R}\,\|u\|\,\|v\|.
}
\tag{50}
$$

For an exact original multiplet, $e_{J,\alpha}\Psi$ is precisely
$(T_\alpha-q\Gamma_\alpha^R)J\Psi$.
Equation (50) therefore pays the pairing of its actual canonical residual with the complete radial linear Clifford primitive, without a position-moment assumption. It holds for all sixteen original labels and the normalized column convention. The constants remain the explicit finite constants of the chosen rank, filters, and source module; an asymptotic comparison with $q_N$ requires paying these constants in that comparison.

This does not assert that the full residual has gained a second radius weight. It also does not supply a full Hamiltonian Ward identity with a new masked primitive: no derivative of $e_{J,\alpha}$ has been taken, and no child-only or free-center-only primitive is covered by the exact cancellation (43).

### 7.4 A direct corollary for the unchanged full-root coefficient

The same argument applies before canonical smoothing and Gram completion. Set $Z=Fa(H_0)$ for the source's actual full-root map $F=F_\star$, and let $e_{Z,\alpha}=T_\alpha Z-ZQ_\alpha=(E_\alpha-B_\alpha F)a$. Then
$e_{Z,\alpha}\in\mathcal R_1$,
$Z^*e_{Z,\alpha}\in\mathcal R_{5/2}$, and
$D_{Z,\alpha}=Y_{1,\alpha}Z-ZY_{0,\alpha}
=D_{F,\alpha}a+F[Y_{0,\alpha},a]\in\mathcal R_0$.
The identical weighted-dual decomposition gives

$$
\boxed{
|\langle Y_{1,\alpha}Zu,e_{Z,\alpha}v\rangle_{\rm dual}|
\le
\left(
\frac{\|\Omega_0^{5/2}Z^*e_{Z,\alpha}\|}{\sqrt2\,R^{3/2}}
+\frac{\|D_{Z,\alpha}\|\,\|\Omega_1e_{Z,\alpha}\|}{R}
\right)\|u\|\,\|v\|.
}
\tag{51}
$$

For an exact point multiplet with $a(H_0)\Psi=\Psi$, this is the actual unchanged coefficient $\eta=F_\star\Psi$ and its original canonical residual. Replacing $e_{Z,\alpha}$ in the same decomposition by $B_\alpha Z$ is also valid, since $B_\alpha Z\in\mathcal R_1$ and $Z^*B_\alpha Z\in\mathcal R_{5/2}$. It therefore pays the special complete radial $B_\alpha\eta$ pairing itself. The map identification is essential: this corollary uses the full-root weighted module of (4), including its actual auxiliary refinement, and is not automatically a theorem for a different unrefined forest $F_N$. It does not improve the norm weight of $\Omega_1B_\alpha\eta$, or assert a new Hamiltonian Ward identity.

## 8. What is and is not closed

The original weighted source equation is

$$
(T_\alpha+B_\alpha-q\Gamma_\alpha^R)\eta=s_\alpha,
\qquad
\Omega_1^{5/2}s_\alpha\in L^2.
$$

The pinned source itself records

$$
\|\Omega_1(T_\alpha-q\Gamma_\alpha^R)\eta\|
\le R^{-3/2}\|\Omega_1^{5/2}s_\alpha\|
+\|\Omega_1B_\alpha\|\,\|\eta\|.
\tag{52}
$$

The second term is critical. The present smooth canonical functional calculus transports it correctly, and (32)--(40) improve its tangential return to order two. It does not disappear from the full residual (36).

The old compatible cutoff
$\Pi_a=Fa(H_0)^2F^*$
is a different operator from $k(H_1)$ and from the completion (18). Its existing identities

$$
B_\alpha\eta=-[T_\alpha,\Pi_a]\eta+\rho_\alpha,
\qquad
\rho_\alpha\in\Omega_1^{-5/2}L^2
$$

remain in their original order. They identify range variation, rather than make it a canonical derivative of the small reconstruction defect. Nothing in (18)--(40) commutes the ordinary canonical charge through that cutoff.

The remaining weighted interfaces can now be stated more narrowly:

1. The smooth canonical filter and the completed inverse preserve the required weighted domains. There is no longer an unproved weighted-mapping step for those particular operators.
2. The exact inverse of a Gram compressed by the original sharp physical band is a different problem. The estimates above do not insert that projection, and do not show that it preserves the radius domains.
3. The new canonical coefficient differs from the original one with one inverse radius. An order-$3/2$ reconstruction statement is not transported through the canonical filter by these estimates.
4. The full normal canonical residual and its critical connection remain of order one. The order-two returned source does not give a free-center coercive comparison, because the return is to the original physical space.
5. Section 7 pays the special complete radial Clifford primitive by its actual mixed intertwiner. An arbitrary linear canonical primitive need not have that intertwiner. In particular child-only, free-center-only, and masked primitives are not included.
6. Reinstating the preceding own-child graph gate requires its own radial weighted debit, especially in the unrestricted free-center variables. Its unweighted graph estimate alone does not supply that debit.

Thus the new result closes a smooth-filter and Gram-inverse mapping interface, and identifies a stronger tangential canonical estimate with exact operator order. It does not settle the original finite-mass positive point-spectrum question.

## Verification boundary

The proofs use general operator identities, weighted domain arguments, and the pinned analytic source inputs. No examples, matrix samples, or rank scans are used. The accompanying certificate checks only the finite commutator coefficients, the beta-integral constants, the exact completed-Gram and source identities, the primitive-intertwiner product rules, and the addition of the displayed weighted orders. It does not certify the inherited module estimates, the actual gated-kernel realization, the signed-form Gronwall and weighted resolvent arguments, or self-adjoint domain theorems by arithmetic.

