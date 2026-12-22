# A smooth Clifford-equivariant compatible range

## Result and scope

A finite average of the actual sixteen normalized charge actions gives a canonical range with **exact normalized Clifford covariance and compact positive energy support**, while retaining the radial weighted calculus needed for a completed Gram inverse. The average is performed on operators between the full physical and canonical Hilbert spaces. It does not pass through a chosen column multiplicity space or differentiate a sharp physical spectral projection.

For the stronger full-root weighted module, the returned charge and Hamiltonian residuals still gain two radial powers. The main new point is that averaging has a first-order normal defect but a second-order returned defect. A positive operator variance identity also prevents a first-order loss in the Gram estimate.

The canonical leg is nearly isometric on the interior physical band. An explicitly retained physical leg completes it to an exact isometry on the full input space. The construction does not preserve the previous spatial gates, and it does not inherit the bounded mixed intertwiner of the total radial Clifford primitive merely from scalar radial boundedness.

This is a forward derivation from the previous [smooth weighted Gram theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/65343d3ff74e0164d19970fbb393606feec16058/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-polarized-current-smooth-source/work/weighted-canonical-gram.md), [polarized-band theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/65343d3ff74e0164d19970fbb393606feec16058/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-polarized-current-smooth-source/work/polarized-band-range.md), and the pinned source's [full-root physical module](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-physical-range-current.md). Those inputs are used at their stated scopes, without another independent audit.

## 1. Actual maps, buffers, and weighted classes

Let $Q_\alpha^2=H_0$ on the original physical space and $T_\alpha^2=H_1$ on the actual canonical output, for $\alpha=1,\ldots,16$. Both charge families satisfy their original Clifford relations. All retained product labels, interacting children, free centers, phases and partial integrals remain.

Write $F$ for the actual contraction being analyzed. Choose real smooth energy functions $a,k$ with $0\le a,k\le1$ and

$$
\operatorname{supp}a|_{[0,\infty)}
\subset [u_0^2,v_0^2]\Subset(0,\infty),\qquad
\operatorname{supp}k|_{[0,\infty)}
\subset [u_1^2,v_1^2]\Subset(0,\infty).
\tag{1}
$$

The canonical function $k$ equals one on a neighborhood of the physical support of $a$. Choose the profiles with smooth complements

$$
c=(1-a^2)^{1/2},\qquad \ell=(1-k^2)^{1/2}.
\tag{2}
$$

For example the functions and their complements can be built from smooth sine/cosine transition profiles. Additional smooth buffers equal to one on these compact supports are implicit only when explicitly used to bound an unfiltered charge.

Let $\Omega_i=(R^2+\rho_i^2)^{1/2}$. As in the pinned module, $K\in\mathcal R_s$ means boundedness of each required fixed variant

$$
\Omega_{\rm out}^{p+s}K\Omega_{\rm in}^{-p}.
\tag{3}
$$

The bounds below are statements for the specified actual frame and filters. Constants in (3) need not be uniform under a change of that frame or its floor $R$. A displayed $C/R^s$ is an asymptotic rate only for a family with a separately paid uniform budget.

The basic unaveraged smooth leg is

$$
X_0=k(H_1)Fa(H_0),\qquad
e^0_\alpha=T_\alpha X_0-X_0Q_\alpha
=k(T_\alpha F-FQ_\alpha)a.
\tag{4}
$$

We use the actual radial calculus: $X_0$ and the buffered charges have order zero, $e^0_\alpha\in\mathcal R_1$, and

$$
L=\ell Fa\in\mathcal R_1,\qquad
a(I-F^*F)a\in\mathcal R_\sigma .
\tag{5}
$$

The capture exponent can be any available $\sigma>0$. For the stronger full-root map $F_\star$, $\sigma=3/2$. With only an older order-$1/2$ capture theorem, it remains $1/2$.

The stronger returned conclusions below use the additional true full-root assertion

$$
X_0^*e^0_\alpha\in\mathcal R_2.
\tag{6}
$$

For completeness, the pinned full-root inputs imply (6) in the actual order:

$$
X_0^*e^0_\alpha
=aF^*k^2E_\alpha a-aF^*k^2B_\alpha Fa.
$$

The first term has order $5/2$. In the second, the unfiltered compression $aF^*B_\alpha Fa$ has order $5/2$, while the difference
$aF^*(1-k^2)B_\alpha Fa$ is a product of the adjoint of a true order-one spectral tail and an order-one connection. It therefore has order two. This argument uses the full-root module including its specified auxiliary refinement; it is not assigned to another forest merely because both maps are called $F$.

## 2. The finite normalized-charge average

On the positive spectral spaces define

$$
S_{0,\alpha}=Q_\alpha H_0^{-1/2},\qquad
S_{1,\alpha}=T_\alpha H_1^{-1/2}.
\tag{7}
$$

They are extended by zero at the zero kernels. All operators averaged below are supported between positive compact energy intervals, so each $S_{i,\alpha}$ acts there as a self-adjoint unitary.

For such an operator $Z$ set

$$
\mathcal C_\alpha(Z)=S_{1,\alpha}ZS_{0,\alpha}.
$$

The sixteen maps $\mathcal C_\alpha$ commute and square to the identity. The two Clifford signs cancel when distinct generators are exchanged. For a subset $A\subset\{1,\ldots,16\}$, choose its increasing word and put

$$
Z_A=S_{1,A}X_0S_{0,A}^*,\qquad
X=2^{-16}\sum_A Z_A
=\prod_{\alpha=1}^{16}\frac{I+\mathcal C_\alpha}{2}(X_0).
\tag{8}
$$

The right word is the adjoint in its actual reverse order. No commutation of individual normalized charges is assumed.

The average is contractive in operator norm, and

$$
\boxed{S_{1,\alpha}X=XS_{0,\alpha}}
\quad\text{for all }\alpha.
\tag{9}
$$

It preserves the left $k$ and right $a$ energy supports. This is an average of the actual map, not a replacement of its kernels by a scalar frame.

### Quantitative sign correction

Put

$$
r\ge\max_\alpha\|e^0_\alpha\|,\qquad
g=u_0+u_1,\qquad
\Delta_\alpha=S_{1,\alpha}X_0-X_0S_{0,\alpha}.
$$

Here $r$ is an upper budget. In Section 7 it is chosen to bound the complete unfiltered forest residual on the actual input interval as well. The exact identity

$$
\sqrt{H_1}\Delta_\alpha+\Delta_\alpha\sqrt{H_0}
=e^0_\alpha-S_{1,\alpha}e^0_\alpha S_{0,\alpha}
\tag{10}
$$

has a unique bounded solution between the two compact positive intervals. Its positive Sylvester integral gives

$$
\boxed{\|\Delta_\alpha\|\le\frac{2r}{g}.}
\tag{11}
$$

The integral is also bounded in every fixed weighted class in (3). Indeed the energy-buffered semigroups have weighted bounds given by a polynomial in the integration time times a strictly decaying exponential. This follows from the already proved smooth charge calculus: derivatives of the compact charge profiles times $e^{-t|\lambda|}$ have those bounds away from zero. Integration therefore preserves $\mathcal R_s$. In particular, $\Delta_\alpha\in\mathcal R_1$.

The successive factors in (8) are norm contractions. Telescoping their differences from the identity gives

$$
\boxed{\|X-X_0\|\le8\max_\alpha\|\Delta_\alpha\|
\le\frac{16r}{g},\qquad X-X_0\in\mathcal R_1.}
\tag{12}
$$

The factors $S_{i,\alpha}$ do not spoil radial smoothness here. Each buffered factor
$S_{i,\alpha}b(H_i)$ is the smooth compact charge function
$\operatorname{sgn}(\lambda)b(\lambda^2)$ of the corresponding ordinary charge. A slightly wider buffer can be inserted for each member of a word in (8). The actual mixed radius commutators of $F$ and the smooth charge calculus thus give all finite mixed radius commutators of $X$.

## 3. A positive variance formula for capture

The full operator identity is

$$
\boxed{
\begin{aligned}
a^2-X^*X
={}&2^{-16}\sum_A
aS_{0,A}(I-F^*F)S_{0,A}^*a\\
&+2^{-16}\sum_A
aS_{0,A}F^*(1-k^2)FS_{0,A}^*a\\
&+2^{-16}\sum_A(Z_A-X)^*(Z_A-X).
\end{aligned}}
\tag{13}
$$

Every term is nonnegative. To prove it, first average $Z_A^*Z_A$ and use the unitarity of the left normalized-charge word on the range of $k$. Then subtract $X^*X$ and use the operator variance identity. Neither $F$ nor its Gram operator is commuted through a physical charge.

Set

$$
d_F=\|a(I-F^*F)a\|,\qquad \tau=\|\ell Fa\|.
$$

Two charge words differing in $d$ generators satisfy
$\|Z_A-Z_B\|\le d\max_\alpha\|\Delta_\alpha\|$.
The exact variance identity with pairwise differences and the uniform subset average give

$$
\frac12\,\mathbb E_{A,B}|A\mathbin{\triangle}B|^2
=\frac{16\cdot17}{8}=34.
$$

This is the second moment of sixteen independent binary membership differences, not a rank scan. Consequently

$$
\boxed{
0\le a^2-X^*X\le\delta I,\qquad
\delta=d_F+\tau^2+\frac{136r^2}{g^2}.
}
\tag{14}
$$

In weighted classes, the capture term in (13) has order $\sigma$, and the two remaining sums have order two. Thus

$$
a^2-X^*X\in\mathcal R_\gamma,\qquad
\gamma=\min(\sigma,2).
\tag{15}
$$

The first-order difference $X-X_0$ has not produced a first-order capture debit.

## 4. Completed Gram and exact covariance

Assume the explicit unweighted capture budget in (14) satisfies $\delta<1$. Define on the **full physical input space**

$$
A=I-a^2+X^*X,\qquad N=A^{-1/2},\qquad
J=XN,\qquad V=cN.
\tag{16}
$$

Then

$$
(1-\delta)I\le A\le I,\qquad
\boxed{J^*J+V^*V=I.}
\tag{17}
$$

The ordinary positive gap and the bounded radius commutators proved above are the hypotheses of the previous full-space inverse theorem. Hence $N,N^{-1}$ preserve every required fixed radial weighted domain, and

$$
N-I\in\mathcal R_\gamma.
\tag{18}
$$

No smallness in a weighted inverse norm is required. This is not a Gram inverse compressed by a sharp physical energy projection.

Equation (9) and its adjoint imply $[S_{0,\alpha},X^*X]=0$. Since $a,c$ are energy functions,

$$
[S_{0,\alpha},A]=[S_{0,\alpha},N]=[S_{0,\alpha},V]=0.
$$

Therefore the completed isometry $\mathbb U=(J,V)^t$ obeys

$$
\boxed{
(S_{1,\alpha}\oplus S_{0,\alpha})\mathbb U
=\mathbb U S_{0,\alpha}.
}
\tag{19}
$$

This is exact for all sixteen labels. The canonical leg has compact positive spectral support; the auxiliary leg remains the original physical Hilbert space. The latter supplies no free-center or purely canonical spectral comparison.

If $b_{\rm in}$ is supported on an interval where $a=1$, then $cb_{\rm in}=0$ and

$$
Vb_{\rm in}=c(N-I)b_{\rm in}\in\mathcal R_\gamma,\qquad
b_{\rm in}(I-J^*J)b_{\rm in}
=(Vb_{\rm in})^*Vb_{\rm in}\in\mathcal R_{2\gamma}.
\tag{20}
$$

In norm, the interior loss is bounded by
$\bigl((1-\delta)^{-1/2}-1\bigr)^2$, rather than merely by $\delta$.

## 5. True charge and Hamiltonian defects

Smooth output support permits an actual Hamiltonian residual without differentiating the unfiltered forest error. For each original label,

$$
h_0:=H_1X_0-X_0H_0
=T_\alpha e^0_\alpha+e^0_\alpha Q_\alpha.
\tag{21}
$$

Both terms are bounded: the left energy support pays $T_\alpha e^0_\alpha$, and the right compact physical buffer pays $e^0_\alpha Q_\alpha$. Thus

$$
\|h_0\|\le(v_1+v_0)r,\qquad h_0\in\mathcal R_1.
\tag{22}
$$

Since normalized charges commute with their Hamiltonians, averaging (21) gives

$$
h:=H_1X-XH_0=2^{-16}\sum_A S_{1,A}h_0S_{0,A}^*,
\qquad \|h\|\le(v_1+v_0)r.
\tag{23}
$$

Let $d=\sqrt{H_1}X-X\sqrt{H_0}$. The exact Sylvester equation
$\sqrt{H_1}d+d\sqrt{H_0}=h$ yields

$$
\|d\|\le\frac{v_1+v_0}{g}r,\qquad d\in\mathcal R_1.
\tag{24}
$$

Exact covariance is now useful: every charge residual has the same scalar-energy defect,

$$
T_\alpha X-XQ_\alpha=dS_{0,\alpha}.
\tag{25}
$$

For $a_0=1-\delta$, the inverse commutator formula and
$[H_0,A]=X^*h-h^*X$ imply

$$
\|[H_0,N]\|\le a_0^{-3/2}\|h\|.
$$

The same reasoning applies to $\sqrt{H_0}$ and $d$. Hence

$$
\boxed{
\begin{aligned}
\|H_1J-JH_0\|
&\le(a_0^{-1/2}+a_0^{-3/2})(v_1+v_0)r,\\
\|\sqrt{H_1}J-J\sqrt{H_0}\|
&\le(a_0^{-1/2}+a_0^{-3/2})
\frac{v_1+v_0}{g}r,\\
T_\alpha J-JQ_\alpha
&=(\sqrt{H_1}J-J\sqrt{H_0})S_{0,\alpha}.
\end{aligned}}
\tag{26}
$$

The canonical leg maps the full input space into $D(H_1)$ because of its left compact energy support. The completed column maps $D(H_0)$ into $D(H_1)\oplus D(H_0)$; the unfiltered auxiliary physical leg is not asserted to map every $L^2$ vector into an operator domain.

## 6. Averaging retains the stronger returned residual

This section assumes the full-root input (6). Write $s^0_\alpha=X_0^*e^0_\alpha$ and $d_0=\sqrt{H_1}X_0-X_0\sqrt{H_0}$.

First,

$$
X_0^*h_0
=Q_\alpha s^0_\alpha+s^0_\alpha Q_\alpha
+(e^0_\alpha)^*e^0_\alpha\in\mathcal R_2.
\tag{27}
$$

Both charge multiplications in (27) are paid by the actual compact physical buffers on $s^0_\alpha$. Likewise $d_0\in\mathcal R_1$ follows from (21).

Return the sign-correction equation (10) through $X_0^*$. Using
$X_0^*S_{1,\alpha}=S_{0,\alpha}X_0^*+\Delta_\alpha^*$ gives

$$
\begin{aligned}
\sqrt{H_0}(X_0^*\Delta_\alpha)
+(X_0^*\Delta_\alpha)\sqrt{H_0}
={}&s^0_\alpha-S_{0,\alpha}s^0_\alpha S_{0,\alpha}\\
&-\Delta_\alpha^*e^0_\alpha S_{0,\alpha}
-d_0^*\Delta_\alpha.
\end{aligned}
\tag{28}
$$

Every term on the right has order two. The buffered positive Sylvester inverse therefore proves

$$
\boxed{X_0^*\Delta_\alpha\in\mathcal R_2.}
\tag{29}
$$

This is the essential tangential gain.

To extend it to a word, let
$D_A=S_{1,A}X_0-X_0S_{0,A}$.
Adding one generator on the left gives

$$
X_0^*D_{\alpha A}
=S_{0,\alpha}X_0^*D_A
+\Delta_\alpha^*D_A
+(X_0^*\Delta_\alpha)S_{0,A}.
\tag{30}
$$

Induction gives $D_A\in\mathcal R_1$ and $X_0^*D_A\in\mathcal R_2$ for each word. Thus, with $W=X-X_0$,

$$
W\in\mathcal R_1,\qquad X_0^*W,\ W^*X_0\in\mathcal R_2.
\tag{31}
$$

Write $h_W=h-h_0=H_1W-WH_0\in\mathcal R_1$. Its apparently first-order returned term is actually

$$
X_0^*h_W=[H_0,X_0^*W]+h_0^*W\in\mathcal R_2.
\tag{32}
$$

The commutator is bounded in that class because $X_0^*W$ has compact physical energy buffers on both sides. Expanding $X^*h$ now proves $X^*h\in\mathcal R_2$.

Finally,

$$
\sqrt{H_0}(X^*d)+(X^*d)\sqrt{H_0}
=X^*h-d^*d
$$

implies $X^*d\in\mathcal R_2$. Consequently

$$
[H_0,N],\quad[\sqrt{H_0},N]\in\mathcal R_2.
$$

Substitution in the exact product rules for $J=XN$ proves

$$
\boxed{
\begin{gathered}
e_{J,\alpha}:=T_\alpha J-JQ_\alpha\in\mathcal R_1,\qquad
h_J:=H_1J-JH_0\in\mathcal R_1,\\
J^*e_{J,\alpha}\in\mathcal R_2,\qquad
J^*h_J\in\mathcal R_2.
\end{gathered}}
\tag{33}
$$

The connection compression has the same stronger order. Indeed
$X-Fa\in\mathcal R_1$ by (5), (12). In the four-term expansion of $X^*B_\alpha X$, the unperturbed term $aF^*B_\alpha Fa$ has order $5/2$, the two single-difference terms have order two, and the double-difference term has order three. Therefore

$$
\boxed{J^*B_\alpha J\in\mathcal R_2.}
\tag{34}
$$

Neither (33) nor (34) improves the complete normal residual beyond order one.

## 7. Natural finite-mass windows

The norm construction also applies to the preceding actual forest with its explicit all-form norm budgets. For an original physical interval $[A/(2N),B/(2N)]$, choose

$$
\operatorname{supp}a\subset[A/(4N),B/N],\qquad
a=1\text{ on the original interval},
$$
$$
\operatorname{supp}k\subset[A/(8N),2B/N],\qquad
k=1\text{ near }\operatorname{supp}a.
\tag{35}
$$

The forest is chosen for this slightly enlarged physical window from the start. Its previous natural-floor bounds give

$$
r=O_{A,B}(G_N^{-1}N^{-5}),\qquad
d_F=O_{A,B}(G_N^{-1}N^{-89/7}),\qquad
\tau=O_{A,B}(\sqrt N\,r).
\tag{36}
$$

The last estimate is the paid spectral tail across the fixed relative gap. Equations (14), (26) give

$$
\begin{aligned}
\delta&=O_{A,B}\left(G_N^{-1}N^{-89/7}
+G_N^{-2}N^{-9}\right),\\
\|e_{J,\alpha}\|&=O_{A,B}(G_N^{-1}N^{-5}),\\
\|h_J\|&=O_{A,B}(G_N^{-1}N^{-11/2}).
\end{aligned}
\tag{37}
$$

Thus exact normalized Clifford covariance, smooth annular support and radial weighted completion can be obtained without losing the prior charge/Hamiltonian norm orders. The precise weighted capture order remains the one proved for this chosen forest. The stronger full-root returned assertions (33)--(34) are not silently attached to this different map.

For an actual point multiplet in the interior interval,

$$
\|(J-F)\Psi\|
=O_{A,B}(r/q+\delta),\qquad
\|T_\alpha(J-F)\Psi\|
=O_{A,B}(r+q\delta).
\tag{38}
$$

The first follows from the spectral tail, (12), and $N-I$; the second follows from the two actual charge equations. The established signed hard-current form envelope therefore pays the same relative $O_{A,B}(N^{-4})$ transfer as in the preceding purification theorem, after retaining its actual intrinsic constants in $G_N$. In particular the leading necessary current $q/3+o(q)$ survives. No absolute multiplication estimate for $|M_\alpha|$ is used.

## 8. What this combines, and what it leaves separate

The new canonical leg has, at once, exact normalized Clifford covariance, compact positive spectral support, smooth full-space radial weighted mapping, and the displayed charge/Hamiltonian residual bounds. Its explicit completion is exactly isometric. The construction retains the entire physical input representation; it selects no Spin(9) type or fermion parity.

The earlier spatial inertia and quartic supports are still separate. Spectral functions and normalized-charge averaging are nonlocal in position.

There is a further specific limitation. The prior total radial primitive theorem proves bounded commutators $[Y_\alpha,f(H)]$ for smooth energy functions. The buffered factors in (8) also contain ordinary charges. Expanding $[Y_\alpha,T_\beta f(H)]$ produces $[Y_\alpha,T_\beta]f(H)$, which is not supplied by that theorem. Its principal differential expression includes angular first-order terms. Scalar radial weighted boundedness does not control this mixed Clifford primitive.

Accordingly no bounded identity $Y_1J-JY_0\in\mathcal R_0$ is asserted for the averaged map. The separate unaveraged smooth map in the radial Ward route retains that property and is the map used there. Combining the exact properties of those two constructions requires a new estimate, not a reordering of their operators.

The original positive point-spectrum accumulation question remains open. This construction resolves an operator compatibility issue in the research toolkit; it does not turn the approximate canonical source into an exact eigenstate or supply uniform growing-rank current exclusion.

