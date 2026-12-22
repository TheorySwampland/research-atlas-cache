# An exactly polarized annular range for the complete physical mass band

## Result and inherited algebra

The complete physical mass band admits an exactly isometric map into a positive canonical energy annulus that intertwines the normalized sixteen-charge Clifford representations **exactly**. Its square-root-energy, charge, and Hamiltonian intertwiners remain quantitatively small. For an actual point multiplet, the associated projection also removes the wrong joint-charge sectors with an explicit norm and charge-graph cost and preserves the leading hard current.

The simultaneous left/right projection itself is prior algebra: see [point-quadratic-ward-resonance.md, equations (14)--(17)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/point-quadratic-ward-resonance.md). The new assertions below concern its quantitative action on the **actual approximate forest source**, a whole-band polar isometry, and its use in the companion [Hamiltonian-time current theorem](hamiltonian-current-average.md).

This is a different realization from the predecessor's [good-inertia graph range](https://github.com/TheorySwampland/research-atlas-cache/blob/a8280b26460ecfacf949439fa66c53cbcd6ff647/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-compatible-range-transverse-current/work/compatible-graph-range.md). The present range has exact positive annular spectral support and exact normalized Clifford covariance. No spatial support or radial weighted mapping property of its nonlocal polarization projection is asserted.

## 1. The whole-band input

Fix $0<A<B$ and put

$$
P_N=\mathbf1_{[A/(2N),B/(2N)]}(H_N),\qquad
\mathcal E_N=\operatorname{Ran}P_N,\qquad
K=H_N|_{\mathcal E_N},
$$
$$
q_-=\sqrt{A/(2N)},\qquad q_+=\sqrt{B/(2N)},\qquad
D=\sqrt K,\qquad \kappa=q_+/q_-=\sqrt{B/A}.
\tag{1}
$$

Let $F_P=F|_{\mathcal E_N}$ be the original forest analysis map, with unchanged canonical total Hamiltonian $H$ and charges $T_\alpha$, $T_\alpha^2=H$. Retain every original pattern, center variable, and continuous label. The pinned [all-form source theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/forest-physical-current.md#all-form-source-without-a-repeated-unit-cost) and [norm-capture theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/adaptive-forest-frame.md#ordinary-graph-estimate) give

$$
(1-\delta_F)I\le F_P^*F_P\le I,\qquad
r:=\max_\alpha\|T_\alpha F_P-F_PQ_{N,\alpha}|_{\mathcal E_N}\|.
\tag{2}
$$

These are operator estimates on the entire input band. At the preceding natural-window calibration,

$$
G_N=1+2\sqrt N\max_{2\le n\le N}C_n+\mathfrak S_N+\mathfrak D_N,
\quad
C_*(N)\ge G_NN^2,\quad R=C_*(N)N^{227/14},
$$
$$
r=O_B(G_N^{-1}N^{-5}),\qquad
\delta_F=O_B(G_N^{-1}N^{-89/7}).
\tag{3}
$$

Both terms of the original source budget are retained before taking this upper bound, as in the predecessor. A larger already required floor is allowed. The original coefficient must be regenerated at the chosen floor.

Choose the positive output annulus

$$
J_N=[q_-^2/4,4q_+^2]=[A/(8N),2B/N],
\qquad \Pi_J=\mathbf1_{J_N}(H).
\tag{4}
$$

No point-state hypothesis is used in the band construction.

## 2. Joint polarization and its complete multiplicity space

Fix an irreducible complex representation $\Gamma_\alpha$ of $\mathrm{Cl}_{16}$ on $V\cong\mathbb C^{256}$. Give operators from $V$ to a physical Hilbert space the normalized column norm

$$
\|X\|_{\rm col}^2=\frac1{256}\operatorname{Tr}_V(X^*X).
$$

On the positive canonical spectral space define

$$
S_\alpha=T_\alpha H^{-1/2},\qquad
\mathsf R_\alpha X=X\Gamma_\alpha,\qquad
K_\alpha=S_\alpha\mathsf R_\alpha.
\tag{5}
$$

Set $S_\alpha=0$ on $\ker H$. On $P_+=\mathbf1_{(0,\infty)}(H)$, the $S_\alpha$ are bounded self-adjoint Clifford involutions. Left and right actions commute; the two anticommutation signs cancel in the product. Therefore the $K_\alpha$ commute and

$$
\mathscr P=P_+\prod_{\alpha=1}^{16}\frac{I+K_\alpha}{2},
\qquad E=\Pi_J\mathscr P
\tag{6}
$$

are orthogonal projections commuting with the spectral calculus of $H$. Their range condition is

$$
T_\alpha X=\sqrt H\,X\Gamma_\alpha
\quad\text{for every }\alpha.
\tag{7}
$$

The projection $\mathscr P$ need not commute with an individual right action $\mathsf R_\alpha$. No such commutation is used below. It commutes with
$\mathcal A_\alpha=T_\alpha\mathsf R_\alpha$, and on its range every $\mathcal A_\alpha$ equals $\sqrt H$.

Define the original input multiplicity space

$$
\mathcal C_N=
\{X:V\to\mathcal E_N:
Q_{N,\alpha}K^{-1/2}X=X\Gamma_\alpha\ \forall\alpha\}.
\tag{8}
$$

It is a closed subspace of normalized column space and is invariant under left $K$ and $D=\sqrt K$. It retains the complete positive spectral multiplicity. Indeed the finite matrix algebra $\mathrm{Cl}_{16}^{\mathbb C}\cong M_{256}(\mathbb C)$ acts on the positive physical band. Schur's identity gives $X^*Y=\langle X,Y\rangle_{\rm col}I_V$ for intertwiners $X,Y$, and evaluation

$$
\operatorname{ev}_N:\mathcal C_N\otimes V\longrightarrow\mathcal E_N,
\qquad X\otimes v\longmapsto Xv
\tag{9}
$$

is unitary. Surjectivity is the matrix-unit decomposition of a representation of $M_{256}(\mathbb C)$. Thus working in (8) removes only the compulsory Clifford multiplicity from the notation; it does not discard a spectral or Spin(9) sector. The same construction applies to $\operatorname{Ran}\Pi_J$ on the canonical side. Arbitrary finite right-module multiplicities can also be retained with the normalized column convention.

Write $F_{\mathcal C}$ for the columnwise restriction of $F_P$ to $\mathcal C_N$. The all-form estimate (2) gives

$$
\mathcal E_\alpha:=
\mathcal A_\alpha F_{\mathcal C}-F_{\mathcal C}D,
\qquad
\|\mathcal E_\alpha\|\le r.
\tag{10}
$$

To verify this, for $X\in\mathcal C_N$ use
$Q_{N,\alpha}X\Gamma_\alpha=DX$ and the fact that the left forest acts columnwise:

$$
\mathcal E_\alpha X
=(T_\alpha F_P-F_PQ_{N,\alpha})(X\Gamma_\alpha).
$$

The vector $X\Gamma_\alpha$ need not lie in $\mathcal C_N$, but it still lies in the full physical band, exactly where (2) is valid. This is another reason to use the all-form theorem.

## 3. Removing the wrong sectors without treating $D$ as a scalar

Let

$$
P_\alpha^-=\frac{P_+-K_\alpha}{2},
\qquad W_\alpha=P_\alpha^-F_{\mathcal C}.
$$

On this range $\mathcal A_\alpha=-\sqrt H$, so (10) gives the Sylvester equation

$$
-\sqrt H\,W_\alpha-W_\alpha D=P_\alpha^-\mathcal E_\alpha.
\tag{11}
$$

Here $D\ge q_-I$ on the input. The norm-convergent integral

$$
W_\alpha=
-\int_0^\infty e^{-t\sqrt H}
(P_\alpha^-\mathcal E_\alpha)e^{-tD}\,dt
$$

proves

$$
\|W_\alpha\|\le r/q_-,
\qquad
\|\sqrt H\,W_\alpha\|\le(1+\kappa)r.
\tag{12}
$$

The second estimate follows from (11). The integral identity is legitimate because $F_{\mathcal C}$ already maps into the charge graph and $\sqrt H F_{\mathcal C}$ is bounded. Differentiating the two semigroups around $W_\alpha$ and letting $t\to\infty$ proves it, with the input exponential supplying decay.

At the separate zero space, (10) gives

$$
P_0F_{\mathcal C}D=-P_0\mathcal E_\alpha,\qquad
\|P_0F_{\mathcal C}\|\le r/q_-.
\tag{13}
$$

Since the joint projections commute,

$$
I-\mathscr P\le P_0+\sum_{\alpha=1}^{16}P_\alpha^-.
$$

Consequently,

$$
\|(I-\mathscr P)F_{\mathcal C}\|^2\le17r^2/q_-^2,
\qquad
\|\sqrt H(I-\mathscr P)F_{\mathcal C}\|^2
\le16(1+\kappa)^2r^2.
\tag{14}
$$

This is a whole-band operator estimate. It makes no invalid replacement of the varying input $D$ by a particular point charge.

There are also two annular tails inside the correct joint sector. Set

$$
W_{\rm lo}=\mathbf1_{(0,q_-^2/4)}(H)\mathscr PF_{\mathcal C},
\qquad
W_{\rm hi}=\mathbf1_{(4q_+^2,\infty)}(H)\mathscr PF_{\mathcal C}.
$$

Their source equations are the corresponding compressions of
$\sqrt H F_{\mathcal C}-F_{\mathcal C}D$ after $\mathscr P$. On the low space
$\|\sqrt H\|\le q_-/2$, whereas $\|W_{\rm lo}D\|\ge q_-\|W_{\rm lo}\|$. On the high space
$\|\sqrt H W_{\rm hi}\|\ge2q_+\|W_{\rm hi}\|$ and $\|D\|\le q_+$. Therefore

$$
\|W_{\rm lo}\|\le2r/q_-,
\quad \|\sqrt H W_{\rm lo}\|\le r,
\qquad
\|W_{\rm hi}\|\le r/q_+,
\quad \|\sqrt H W_{\rm hi}\|\le2r.
\tag{15}
$$

The wrong-sector, low-sector, and high-sector ranges are orthogonal. With

$$
Z=EF_{\mathcal C}
$$

one obtains

$$
\boxed{
\|(I-E)F_{\mathcal C}\|^2\le22r^2/q_-^2,
\qquad
\|\sqrt H(I-E)F_{\mathcal C}\|^2
\le\bigl[16(1+\kappa)^2+5\bigr]r^2.
}
\tag{16}
$$

The constants are independent of rank and column multiplicity.

## 4. Exact isometry and exact normalized Clifford covariance

Put

$$
\delta_*=\delta_F+22r^2/q_-^2.
$$

Orthogonality of $E$ and (2), (16) give

$$
(1-\delta_*)I\le Z^*Z\le I.
\tag{17}
$$

For $\delta_*<1/2$, define on $\mathcal C_N$

$$
\mathcal V=Z(Z^*Z)^{-1/2}.
\tag{18}
$$

This is an isometry into $\operatorname{Ran}E$, with exact annular support and exact joint polarization. Equation (10), compressed by $E$, is

$$
\sqrt H Z-ZD=E\mathcal E_\alpha,\qquad
\|\sqrt H Z-ZD\|\le r.
\tag{19}
$$

The right side is independent of $\alpha$ after this compression.

For completeness, the Gram commutator calculation avoids a spurious $q_+\delta_*$ term. If $B=Z^*Z$, $E_Z=\sqrt H Z-ZD$, then

$$
[B,D]=E_Z^*Z-Z^*E_Z.
$$

The inverse-square-root resolvent formula and $B\ge aI$, $a=1-\delta_*$, give

$$
\|[B^{-1/2},D]\|
\le a^{-3/2}\|Z\|\|E_Z\|.
$$

Thus

$$
\|\sqrt H\mathcal V-\mathcal VD\|
\le(a^{-1/2}+\|Z\|^2a^{-3/2})r\le5r.
\tag{20}
$$

Both the input and output square roots are bounded on their annuli, so

$$
\|H\mathcal V-\mathcal VK\|
\le(\sqrt{4q_+^2}+q_+)5r=15q_+r.
\tag{21}
$$

Using the evaluation unitaries (9), define the map on the **entire original physical band**

$$
U_{\rm pol}=
\operatorname{ev}_{J}(\mathcal V\otimes I_V)
\operatorname{ev}_{N}^{-1}:
\mathcal E_N\longrightarrow\operatorname{Ran}\Pi_J.
\tag{22}
$$

Then

$$
\boxed{
U_{\rm pol}^*U_{\rm pol}=I,\qquad
S_\alpha U_{\rm pol}
=U_{\rm pol}Q_{N,\alpha}K^{-1/2},
}
\tag{23}
$$
$$
\boxed{
\|\sqrt H U_{\rm pol}-U_{\rm pol}\sqrt K\|\le5r,
\quad
\max_\alpha\|T_\alpha U_{\rm pol}-U_{\rm pol}Q_{N,\alpha}\|\le5r,
\quad
\|HU_{\rm pol}-U_{\rm pol}K\|\le15q_+r.
}
\tag{24}
$$

In the second inequality, exact normalized Clifford covariance reduces each charge defect to the same square-root-energy defect.

The range projection $P_{\rm pol}=U_{\rm pol}U_{\rm pol}^*$ satisfies

$$
P_{\rm pol}\le\Pi_J,\qquad [S_\alpha,P_{\rm pol}]=0,
$$
$$
\|[T_\alpha,P_{\rm pol}]\|\le10r,\qquad
\|[H,P_{\rm pol}]\|\le30q_+r.
\tag{25}
$$

The commutators denote bounded extensions from the original operator domains. In fact the range lies in the bounded spectral subspace $J_N$, so $HP_{\rm pol}$ is bounded and there is no graph-domain ambiguity.

At the natural calibration,

$$
\delta_*=O_{A,B}(G_N^{-1}N^{-89/7}+G_N^{-2}N^{-9}),
$$
$$
\|e^{-it(2NH)}U_{\rm pol}
-U_{\rm pol}e^{-it(2NK)}\|
\le C_{A,B}|t|G_N^{-1}N^{-9/2}.
\tag{26}
$$

Exact Clifford covariance is stronger than a small Clifford defect, but it is not exact Hamiltonian intertwining. The construction does not turn a physical spectral atom into an exact canonical atom.

## 5. A sharper scalar-charge projection bound for an actual source

Now let $\eta$ be an actual column source with a single positive charge $q$, not necessarily an eigenvector of $H$:

$$
r_\eta^2=\frac1{16}\sum_{\alpha=1}^{16}
\|T_\alpha\eta-q\eta\Gamma_\alpha\|_{\rm col}^2<\infty.
\tag{27}
$$

Let $\mathscr P_j$ be the positive-energy joint projection with exactly $j$ negative $K_\alpha$. The joint spectral theorem gives the exact integrated identity

$$
r_\eta^2
=q^2\|P_0\eta\|^2+
\sum_{j=0}^{16}\int_{\lambda>0}
\left[(\sqrt\lambda-q)^2+\frac j4q\sqrt\lambda\right]
\,d\|\mathscr P_j E_H(\lambda)\eta\|^2.
\tag{28}
$$

This is the same finite Clifford sector algebra as the pinned physical Ward theorem, applied here directly to the actual first-order residual. It does not assume an unweighted position moment or a physical quadratic primitive.

For $j\ge1$, write $s=\sqrt\lambda$. The bracket is at least

$$
a_1(s,q)=s^2+q^2-\frac74sq
=\left(s-\frac78q\right)^2+\frac{15}{64}q^2
=\left(q-\frac78s\right)^2+\frac{15}{64}s^2.
\tag{29}
$$

If $q\in[q_-,q_+]$, the correct-sector portions outside $J_N$ also obey
$a_0(s,q)\ge q^2/4$ and $a_0(s,q)\ge s^2/4$. Therefore for
$\xi=E\eta$ and $w=\eta-\xi$,

$$
\boxed{
\|w\|^2\le\frac{64}{15q^2}r_\eta^2,\qquad
\|\sqrt H\,w\|^2\le\frac{64}{15}r_\eta^2.
}
\tag{30}
$$

On the retained source,

$$
\boxed{
T_\alpha\xi=\sqrt H\,\xi\Gamma_\alpha,\qquad
\|(\sqrt H-q)\xi\|\le r_\eta,\qquad
\|(H-q^2)\xi\|\le(2q_++q)r_\eta.
}
\tag{31}
$$

The first equation is exact for all sixteen labels. The last equation uses only the bounded annular spectral range. In particular, no first-order error is differentiated.

For a normalized physical point multiplet $\Psi$ in the input window and $\eta=F\Psi$, (2) gives $\|\eta\|^2\ge1-\delta_F$. Consequently,

$$
\|\xi\|^2\ge1-\delta_F-\frac{64r_\eta^2}{15q^2}.
\tag{32}
$$

The normalized column $\xi/\|\xi\|$ retains the exact polarization and all the displayed estimates divided by this near-unit norm.

## 6. Current transfer and limits of the projection

The predecessor's [natural-window current transfer](https://github.com/TheorySwampland/research-atlas-cache/blob/8ba49a5d7cd510a2ccc0739afe1548b2253598a6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-normalized-source-all-radius/work/natural-mass-window-source.md) uses the fixed-rank signed charge-form envelope, summed over the real graded forest, and the bounded compact-soft correction. Its constants are

$$
\widehat C_N=2\sqrt N\max_{2\le n\le N}C_n,
\qquad \mathfrak S_N,
\qquad \widehat C_N+\mathfrak S_N\le G_N.
$$

For the actual source assume $\|\eta\|\le1$ and $r_\eta\le q$; the latter holds at (3) for all sufficiently large ranks. For $w=\eta-\xi$, (30), the source energy estimate
$\|\sqrt H\eta\|\le q\|\eta\|+r_\eta$, and that same bilinear envelope give

$$
\boxed{
\frac{|\mathcal J_{\rm hard}(\eta)-\mathcal J_{\rm hard}(\xi)|}{q}
\le C_{A,B}\left(
\widehat C_N\frac{r_\eta}{q}
+\mathfrak S_N\frac{r_\eta}{q^2}
\right).
}
\tag{33}
$$

This bound is uniform for the normalized sixteen-component current convention. An individual right Clifford action preserves norm and total energy, so its failure to commute with $\mathscr P$ causes no extra term in the bilinear difference.

At (3), the right side is $O_{A,B}(N^{-4})$. Normalization by (32) preserves the inherited leading current $q/3+o(q)$. Replacing the projected column by the isometric column $\mathcal V\Psi$ adds at most

$$
C_{A,B}\left(\widehat C_N\delta_*+
\mathfrak S_N\delta_*/q\right)
=o(N^{-4})
\tag{34}
$$

after division by $q$, because $\|\mathcal V-Z\|\le2\delta_*$ and both ranges have the same annular energy bound. Thus exact joint polarization is available without losing the actual leading-current witness.

There is no claim that $\mathscr P$, $\Pi_J$, or the Gram inverse preserve a radial weighted source space, or the spatial support of an inertia or quartic gate. Applying a smooth spatial gate afterward generally loses exact spectral support and exact polarization; applying the nonlocal projection afterward generally loses exact spatial support. The separate graph-gate theorems are not silently combined with (23).

The spectral and column constructions retain all physical multiplicities, all forest factors, and the original operator realizations. They supply a precise bridge to a bounded Hamiltonian Ward primitive on the positive annulus. They do not establish a sign for the complementary current or decide the original increasing-rank positive point-spectrum question.

